"""Copy dashboard screenshots from one Discord channel into the site's gallery.

Runs in GitHub Actions on a timer. It reads the channel with a Discord bot,
downloads every image, and rewrites docs/gallery/index.md.
If someone deletes their Discord post, their picture leaves the gallery on the next run.

Env vars:
  DISCORD_BOT_TOKEN   the bot's token (a GitHub secret, never commit it)
  DISCORD_CHANNEL_ID  the channel to read (a GitHub variable or secret)
  DISCORD_FAKE        optional: path to a JSON file of messages, for local testing
"""
import datetime as dt
import html
import json
import os
import re
import sys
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
IMAGE_EXT = {"image/png": "png", "image/jpeg": "jpg", "image/gif": "gif", "image/webp": "webp"}


def http_get(url, token=None):
    headers = {"User-Agent": UA}
    if token:
        headers["Authorization"] = "Bot " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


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


def load_weeks():
    """Read week id, title and due date from lessons.js."""
    text = LESSONS_JS.read_text()
    weeks = []
    for m in re.finditer(r'id:\s*"([^"]+)",\s*title:\s*"([^"]+)",\s*due:\s*"(\d{4}-\d{2}-\d{2})"', text):
        due = dt.date.fromisoformat(m.group(3))
        start = due - dt.timedelta(days=due.weekday())  # Monday of the due week
        weeks.append({"id": m.group(1), "title": m.group(2), "start": start})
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
    channel = os.environ.get("DISCORD_CHANNEL_ID", "").strip()
    if not os.environ.get("DISCORD_FAKE") and not (token and channel):
        print("No Discord bot set up yet (DISCORD_BOT_TOKEN / DISCORD_CHANNEL_ID). Nothing to do.")
        return 0

    weeks = load_weeks()
    messages = fetch_messages(token, channel)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    keep, entries = set(), []

    for msg in messages:
        if msg.get("author", {}).get("bot"):
            continue
        author = msg.get("author", {})
        name = author.get("global_name") or author.get("username") or "Someone"
        when = dt.datetime.fromisoformat(msg["timestamp"].replace("Z", "+00:00")).astimezone(IST)
        for i, att in enumerate(msg.get("attachments", [])):
            ext = IMAGE_EXT.get((att.get("content_type") or "").split(";")[0])
            if not ext or att.get("size", 0) > MAX_BYTES:
                continue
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
                            "caption": clean_caption(msg.get("content")),
                            "week": week_for(when.date(), weeks)})

    for f in IMG_DIR.iterdir():  # posts deleted on Discord leave the gallery too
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
        "The wall of fame. Post a screenshot of your dashboard in our Discord gallery channel and it shows up here",
        "by itself within about an hour. Messy first tries welcome: progress beats pretty. Delete your Discord post",
        "and it disappears from here too.",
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
