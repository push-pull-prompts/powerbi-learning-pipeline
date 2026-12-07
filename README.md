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

## Add a new week (about 10 minutes)

1. Copy `templates/week-template.md` to `docs/weeks/week-NN.md` and fill it in.
   Give every step a unique `data-id` (for example `w2-s1`) and set `data-lesson="week-NN"`.
2. Add one line to `docs/javascripts/lessons.js`.
3. Add the page to `nav` in `mkdocs.yml`.
4. Add a row to the table in `docs/weeks/index.md` and swap the "This week's challenge" row in `docs/index.md`.
5. Commit to `main`. The site rebuilds itself in about a minute.

Never rename an old `data-id`: that's how people's ticks are remembered.

## Gallery (automatic, from Discord)

`.github/workflows/gallery.yml` runs every hour. It reads one Discord channel with a bot,
copies every image into `docs/gallery/images/`, rewrites `docs/gallery/index.md`, and republishes.
Posts deleted on Discord leave the gallery on the next run. Each picture is filed under the
challenge week that was running when it was posted (from the dates in `lessons.js`).

One-time setup:

1. https://discord.com/developers/applications → **New Application** → name it → **Bot** tab →
   **Reset Token** → copy the token. On the same tab, turn on **Message Content Intent**.
2. **OAuth2 → URL Generator**: tick `bot`, then permissions **View Channels** and **Read Message History**.
   Open the generated link and add the bot to your server.
3. In Discord, give the bot access to the gallery channel only. Copy the channel ID
   (User Settings → Advanced → Developer Mode, then right-click the channel → Copy Channel ID).
4. In this repo: **Settings → Secrets and variables → Actions**.
   - **Secrets** tab → New secret `DISCORD_BOT_TOKEN` = the token.
   - **Variables** tab → New variable `DISCORD_CHANNEL_ID` = the channel ID.
5. **Actions → Sync gallery from Discord → Run workflow** to test it.

Test locally without Discord: `DISCORD_FAKE=messages.json python scripts/sync_gallery.py`.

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
