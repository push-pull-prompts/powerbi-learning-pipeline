# Power BI Weekly Learning

Weekly Power BI challenges for the study group, as a small game:
step ticks, quizzes, XP, levels, badges and a weekly streak. Progress is saved in each
visitor's own browser (localStorage). No logins, no server, no database.

Live site: https://push-pull-prompts.github.io/powerbi-learning-pipeline/

Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/), published by GitHub Pages.

## Privacy

The site is **unlisted**: public if you have the link, but it asks search engines not to
index it (`robots.txt` plus a `noindex` tag). Anyone with the link can open it, so keep
real or work data out of it.

## Add a new task (about 10 minutes)

1. Copy `templates/task-template.md` to `docs/tasks/task-NN.md` and fill it in.
   Give every step a unique `data-id` (for example `t2-s1`) and set `data-lesson="task-NN"`.
2. Add an entry to `docs/javascripts/lessons.js` with `opens` and `due` (IST). Set the deadline per
   challenge: a 10 to 15 minute task gets about 3 days. After `due` the week closes by itself: it counts
   as done for everyone, stays open for practice, and gives no more XP.
3. Add the page to `nav` in `mkdocs.yml`.
4. Add a row to the table in `docs/tasks/index.md`. The home page picks up the live challenge and its countdown by itself.
5. Commit to `main`. The site rebuilds itself in about a minute.

Never rename an old `data-id`: that's how people's ticks are remembered.

## Gallery (automatic, organiser 🔥)

Members post screenshots on Discord. When an approver (the organiser) reacts with 🔥, the picture
goes on the gallery wall. Remove the 🔥 or delete the post and it leaves on the next run.
Each picture is filed under the challenge week that was running when it was posted
(dates from `lessons.js`).

`.github/workflows/gallery.yml` runs every hour: it reads the watched channel(s) with a bot, copies
pictures into `docs/gallery/images/`, rewrites `docs/gallery/index.md`, and republishes.

One-time setup:

1. https://discord.com/developers/applications → **New Application** → **Bot** tab →
   **Reset Token**, copy it. On the same tab switch on **Message Content Intent**.
2. **OAuth2 → URL Generator**: tick `bot`, then **View Channels** and **Read Message History**.
   Open the link and add the bot to your server, with access only to the channels it should watch.
3. Discord **User Settings → Advanced → Developer Mode** on. Right-click each channel → **Copy Channel ID**.
   Right-click your own name → **Copy User ID**.
4. Repo **Settings → Secrets and variables → Actions**:
   - Secret: `DISCORD_BOT_TOKEN`
   - Variables: `DISCORD_CHANNEL_ID` (comma separated if several), `DISCORD_APPROVER_IDS` (your user ID)
5. **Actions → Sync gallery from Discord → Run workflow** to test it.

### "Where we are now" message

`scripts/status_post.py` (same hourly workflow) keeps one pinned message in a Discord channel
up to date from `lessons.js`: the live task and deadline, finished tasks, catch-up note, site link.
It only posts when the variable `DISCORD_STATUS_CHANNEL_ID` is set. Optional `DISCORD_ORGANISER_ID`
(defaults to the first approver). The bot needs **Send Messages** and **Pin Messages** in that channel.
Preview the text: `STATUS_DRY_RUN=1 python scripts/status_post.py`.

A site upload page is built on the `upload-page` branch but not switched on.

Test locally: `DISCORD_FAKE=messages.json DISCORD_APPROVER_IDS=1 python scripts/sync_gallery.py`.

## Preview on your own computer

```bash
pip install -r requirements.txt
mkdocs serve
```

Then open http://127.0.0.1:8000.

## Ideas for later

- **Shared leaderboard:** needs a tiny backend (for example a Cloudflare Worker plus a small database).
- **Locked site:** move hosting to Cloudflare Pages and put Cloudflare Access in front
  (email one-time code, guest list, free for small groups, about 15 minutes to set up).
