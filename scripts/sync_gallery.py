"""Copy dashboard screenshots from one Discord channel into the site's gallery.

Runs in GitHub Actions on a timer. It reads the channel(s) with a Discord bot and
puts a picture in the gallery when either:
  * an approver (Charan) reacted to the post with 🔥, or
  * it came from the site's "Upload yours" page (posted through our own webhook).
If the post is deleted, or the 🔥 is removed, the picture leaves on the next run.

Env vars:
  DISCORD_BOT_TOKEN       the bot's token (a GitHub secret, never commit it)
  DISCORD_CHANNEL_ID      channel(s) to read, comma separated (a GitHub variable)
  DISCORD_APPROVER_IDS    Discord user ID(s) whose 🔥 counts, comma separated (a GitHub variable)
  DISCORD_UPLOAD_WEBHOOK  the site upload webhook URL (a GitHub secret), so its posts count
  DISCORD_FAKE            optional: path to a JSON file of messages, for local testing
"""
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "docs" / "gallery"
IMG_DIR = GALLERY / "images"
LESSONS_JS = ROOT / "docs" / "javascripts" / "lessons.js"
API = "https://discord.com/api/v10"
UA = "DiscordBot (https://github.com, 1.0)"
MAX_BYTES = 8 * 1024 * 1024
MAX_MESSAGES = 1000
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
FIRE = "\U0001F525"
IMAGE_EXT = {"image/png": "png", "image/jpeg": "jpg", "image/gif": "gif", "image/webp": "webp"}


HINTS = {
    401: "The bot token is wrong or was reset. Copy a fresh one into the DISCORD_BOT_TOKEN secret.",
    403: "The bot can't see this channel. In Discord: channel settings > Permissions > add the bot with "
         "View Channel + Read Message History. Also check the channel ID is from this server.",
    404: "No channel with this ID. Re-copy it: right-click the channel > Copy Channel ID.",
}


def _retry_after(e, body):
    """Seconds Discord asks us to wait after a 429 (from the JSON body, else the header)."""
    try:
        return float(json.loads(body).get("retry_after"))
    except (ValueError, TypeError, AttributeError):
        pass
    try:
        return float(e.headers.get("Retry-After"))
    except (TypeError, ValueError):
        return 5.0


def http_get(url, token=None, tries=6):
    headers = {"User-Agent": UA}
    if token:
        headers["Authorization"] = "Bot " + token
    for attempt in range(tries):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
                # Out of calls for this route? Wait for the bucket to refill before the next one.
                if token and r.headers.get("X-RateLimit-Remaining") == "0":
                    try:
                        time.sleep(min(float(r.headers.get("X-RateLimit-Reset-After") or 0), 30))
                    except ValueError:
                        pass
                return data
        except urllib.error.HTTPError as e:
            if not token:
                raise
            body = e.read().decode("utf-8", "replace")[:300]
            if e.code == 429 and attempt < tries - 1:
                wait = min(_retry_after(e, body), 60) + 0.5
                print(f"Discord rate limit, waiting {wait:.1f}s and trying again", file=sys.stderr)
                time.sleep(wait)
                continue
            path = url.split("/api/v10", 1)[-1].split("?")[0]
            sys.exit(f"Discord said {e.code} for {path}: {body}\nHint: {HINTS.get(e.code, 'see the message above.')}")


def fetch_messages(token, channel):
    fake = os.environ.get("DISCORD_FAKE")
    if fake:
        return json.loads(Path(fake).read_text())
    out, before = [], None
    while len(out) < MAX_MESSAGES:
        url = f"{API}/channels/{channel}/messages?limit=100" + (f"&before={before}" if before else "")
        page = json.loads(http_get(url, token))
        if not page:
            break
        out.extend(page)
        before = page[-1]["id"]
    return out


def fire_users(token, channel, msg):
    """IDs of people who reacted 🔥 to this message."""
    if os.environ.get("DISCORD_FAKE"):
        return set(msg.get("_fire_users", []))
    url = (f"{API}/channels/{channel}/messages/{msg['id']}/reactions/"
           f"{urllib.parse.quote(FIRE)}?limit=100")
    return {u["id"] for u in json.loads(http_get(url, token))}


def has_fire(msg):
    return any((r.get("emoji") or {}).get("name") == FIRE and r.get("count", 0) > 0
               for r in msg.get("reactions", []))


def webhook_id(url):
    m = re.search(r"/webhooks/(\d+)/", url or "")
    return m.group(1) if m else None


def env_list(name):
    return [x.strip() for x in os.environ.get(name, "").split(",") if x.strip()]


def load_weeks():
    """Read week id, title and opening date from lessons.js."""
    text = LESSONS_JS.read_text()
    weeks = []
    for block in re.findall(r"\{[^{}]*\}", text):
        get = lambda k: (re.search(k + r':\s*"([^"]+)"', block) or [None, None])[1]
        wid, title = get("id"), get("title")
        stamp = get("opens") or get("due")
        if not (wid and title and stamp):
            continue
        day = dt.date.fromisoformat(stamp[:10])
        if not get("opens"):
            day -= dt.timedelta(days=day.weekday())  # fall back to the Monday of the due week
        weeks.append({"id": wid, "title": title, "start": day})
    weeks.sort(key=lambda w: w["start"])
    return weeks


def week_for(day, weeks):
    """The latest challenge that had started by this day (or the first one)."""
    pick = weeks[0] if weeks else None
    for w in weeks:
        if w["start"] <= day:
            pick = w
    return pick


def clean_caption(text):
    text = re.sub(r"<[@#:&!][^>]*>", "", text or "")  # drop Discord mentions/emoji codes
    text = " ".join(text.split())
    if len(text) > 160:
        text = text[:157].rstrip() + "…"
    return html.escape(text)


def main():
    token = os.environ.get("DISCORD_BOT_TOKEN", "").strip()
    channels = env_list("DISCORD_CHANNEL_ID")
    approvers = set(env_list("DISCORD_APPROVER_IDS"))
    upload_hook = webhook_id(os.environ.get("DISCORD_UPLOAD_WEBHOOK"))
    fake = os.environ.get("DISCORD_FAKE")
    if not fake and not (token and channels):
        print("No Discord bot set up yet (DISCORD_BOT_TOKEN / DISCORD_CHANNEL_ID). Nothing to do.")
        return 0
    if fake:
        channels = channels or ["fake"]
    print(f"Reading {len(channels)} channel(s); {len(approvers)} approver(s) set.")
    if not approvers:
        print("Warning: DISCORD_APPROVER_IDS is empty, so no 🔥 reaction will count.", file=sys.stderr)

    weeks = load_weeks()
    week_ids = {w["id"]: w for w in weeks}
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    keep, entries = set(), []

    for channel in channels:
        for msg in fetch_messages(token, channel):
            images = [(i, a) for i, a in enumerate(msg.get("attachments", []))
                      if IMAGE_EXT.get((a.get("content_type") or "").split(";")[0])
                      and a.get("size", 0) <= MAX_BYTES]
            if not images:
                continue
            author = msg.get("author", {})
            from_site = bool(upload_hook) and msg.get("webhook_id") == upload_hook
            if from_site:
                approved = True
            elif author.get("bot") or msg.get("webhook_id"):
                continue
            else:
                approved = has_fire(msg) and bool(approvers & fire_users(token, channel, msg))
            if not approved:
                continue

            name = author.get("global_name") or author.get("username") or "Someone"
            content = msg.get("content") or ""
            if from_site:
                name = re.sub(r"^\W+", "", name).strip() or "Someone"
            tag = re.search(r"\b(?:task|week)-\d+\b", content)
            content = re.sub(r"(?m)^-# .*$", "", content)  # drop the site's small tag line
            when = dt.datetime.fromisoformat(msg["timestamp"].replace("Z", "+00:00")).astimezone(IST)
            week = week_ids.get(tag.group(0)) if tag else None
            week = week or week_for(when.date(), weeks)

            for i, att in images:
                ext = IMAGE_EXT[(att.get("content_type") or "").split(";")[0]]
                fname = f"{msg['id']}_{i}.{ext}"
                path = IMG_DIR / fname
                if not path.exists():
                    try:
                        path.write_bytes(http_get(att["url"]))
                        print("saved", fname)
                    except Exception as e:  # one bad image shouldn't stop the rest
                        print("skip", fname, e, file=sys.stderr)
                        continue
                keep.add(fname)
                entries.append({"file": fname, "name": html.escape(name), "when": when,
                                "caption": clean_caption(content), "week": week})

    for f in IMG_DIR.iterdir():  # deleted or un-🔥'd posts leave the gallery too
        if f.is_file() and not f.name.startswith(".") and f.name not in keep:
            f.unlink()
            print("removed", f.name)

    write_page(entries, weeks)
    print(f"{len(entries)} picture(s) in the gallery")
    return 0


def write_page(entries, weeks):
    lines = [
        "# Dashboard gallery 🖼️",
        "",
        "The wall of fame.",
        "",
        "Post your screenshot in **#weekly-challenge** on Discord and it shows up here automatically",
        "within about an hour.",
        "",
        "Messy first tries welcome. Progress beats pretty.",
        "",
    ]
    if not entries:
        lines += ["!!! tip \"Empty wall alert\"",
                  "    Nobody's up here yet. The first person to post gets the best spot. No pressure. (Some pressure.)", ""]
    by_week = {}
    for e in entries:
        key = e["week"]["id"] if e["week"] else "other"
        by_week.setdefault(key, []).append(e)
    order = [w for w in reversed(weeks) if w["id"] in by_week]
    for w in order + ([{"id": "other", "title": "Other"}] if "other" in by_week else []):
        items = sorted(by_week[w["id"]], key=lambda e: e["when"])
        lines += [f"## {w['title']}", "", f"<p class=\"qm-gallery-count\">🏆 {len(items)} dashboard"
                  f"{'s' if len(items) != 1 else ''} posted</p>", "", '<div class="qm-gallery">']
        for e in items:
            cap = f"<span>{e['caption']}</span>" if e["caption"] else ""
            lines.append(
                f'<figure><a href="images/{e["file"]}" target="_blank" rel="noopener">'
                f'<img src="images/{e["file"]}" alt="Dashboard by {e["name"]}" loading="lazy"></a>'
                f'<figcaption><strong>{e["name"]}</strong> · {e["when"]:%d %b}{cap}</figcaption></figure>')
        lines += ["</div>", ""]
    (GALLERY / "index.md").write_text("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
