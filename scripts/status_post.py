"""Keep one "📍 Where we are now" message in a Discord channel up to date.

Runs hourly in GitHub Actions (gallery workflow). It builds the text from
docs/javascripts/lessons.js, then edits the bot's existing message in the channel
(or posts a new one and pins it the first time). Nothing changes if the text is the same.

Env vars:
  DISCORD_BOT_TOKEN          the bot's token (secret)
  DISCORD_STATUS_CHANNEL_ID  channel for the status message (variable)
  DISCORD_ORGANISER_ID       user ID to @mention for questions (variable, optional;
                             falls back to the first DISCORD_APPROVER_IDS entry)
  STATUS_DRY_RUN=1           print the message instead of posting
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS_JS = ROOT / "docs" / "javascripts" / "lessons.js"
SITE = "https://push-pull-prompts.github.io/powerbi-learning-pipeline/"
API = "https://discord.com/api/v10"
UA = "DiscordBot (https://github.com, 1.0)"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
MARKER = "📍 **Where we are now**"
CATCH_UP_DAYS = 14


def load_tasks():
    text = LESSONS_JS.read_text()
    tasks = []
    for block in re.findall(r"\{[^{}]*\}", text):
        get = lambda k: (re.search(k + r':\s*"([^"]+)"', block) or [None, None])[1]
        if not (get("id") and get("title") and get("due")):
            continue
        tasks.append({"title": get("title"), "page": get("page") or "",
                      "opens": dt.datetime.fromisoformat(get("opens") or get("due")),
                      "due": dt.datetime.fromisoformat(get("due"))})
    tasks.sort(key=lambda t: t["opens"])
    return tasks


def fmt(d):
    d = d.astimezone(IST)
    return d.strftime("%a %d %b, %I:%M %p IST").replace(" 0", " ")


def build_message(tasks, organiser, gallery_channel=None, now=None):
    now = now or dt.datetime.now(IST)
    live = [t for t in tasks if t["opens"] <= now <= t["due"]]
    done = [t for t in tasks if t["due"] < now]
    lines = [MARKER, ""]
    if live:
        for t in live:
            lines.append(f"🟢 **Live now: {t['title']}**")
            lines.append(f"⏳ Due **{fmt(t['due'])}**  ·  <{SITE}{t['page']}>")
    else:
        lines.append("🍳 **Next task is cooking.** Watch this channel for the drop.")
    if done:
        lines += ["", "✅ **Already done by the group** (you can still do them):"]
        lines += [f"• {t['title']}  ·  <{SITE}{t['page']}>" for t in done]
        lines += ["", f"🆕 **Just joined?** Old tasks stay open for you, XP included, for "
                      f"{CATCH_UP_DAYS} days after your first visit to the site. Start with Task 1 "
                      "if you're new to Power BI, or jump straight into the live one."]
    where = f"<#{gallery_channel}>" if gallery_channel else "#weekly-challenge"
    lines += ["", f"📸 Finished? Post a screenshot in {where}. It shows up on the site's gallery.",
              f"🌐 Site: <{SITE}>"]
    if organiser:
        lines.append(f"❓ Questions, or need more time on an old task? Ping <@{organiser}>.")
    lines += ["", "-# This message updates by itself."]
    return "\n".join(lines)


def call(method, path, token, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "User-Agent": UA, "Authorization": "Bot " + token, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        hint = {403: "The bot needs View Channel, Send Messages, Read Message History and Pin Messages "
                     "(or Manage Messages) in the status channel."}.get(e.code, "")
        sys.exit(f"Discord said {e.code} for {method} {path}: {e.read().decode('utf-8', 'replace')[:300]}\n{hint}")


def strip_time(text):
    return text.strip()


def main():
    token = os.environ.get("DISCORD_BOT_TOKEN", "").strip()
    channel = os.environ.get("DISCORD_STATUS_CHANNEL_ID", "").strip()
    organiser = (os.environ.get("DISCORD_ORGANISER_ID", "").strip()
                 or (os.environ.get("DISCORD_APPROVER_IDS", "").split(",")[0].strip()))
    gallery = (os.environ.get("DISCORD_CHANNEL_ID", "").split(",")[0].strip()) or None
    text = build_message(load_tasks(), organiser, gallery)
    if os.environ.get("STATUS_DRY_RUN"):
        print(text)
        return 0
    if not (token and channel):
        print("No status channel set (DISCORD_STATUS_CHANNEL_ID). Skipping the status message.")
        return 0

    me = call("GET", "/users/@me", token)["id"]
    mine = None
    for m in call("GET", f"/channels/{channel}/pins", token) or []:
        if m["author"]["id"] == me and m.get("content", "").startswith(MARKER):
            mine = m
            break
    if not mine:
        for m in call("GET", f"/channels/{channel}/messages?limit=50", token) or []:
            if m["author"]["id"] == me and m.get("content", "").startswith(MARKER):
                mine = m
                break

    body = {"content": text, "allowed_mentions": {"parse": []}}
    if mine:
        if strip_time(mine["content"]) == strip_time(text):
            print("Status message unchanged.")
            return 0
        call("PATCH", f"/channels/{channel}/messages/{mine['id']}", token, body)
        print("Status message updated.")
    else:
        msg = call("POST", f"/channels/{channel}/messages", token, body)
        call("PUT", f"/channels/{channel}/pins/{msg['id']}", token)
        print("Status message posted and pinned.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
