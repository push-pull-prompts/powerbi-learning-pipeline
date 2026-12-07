# Queryous Minds · Power BI

Weekly Power BI challenges for the Queryous Minds study group, as a small game:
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

## Add a gallery entry

Put the screenshot in `docs/gallery/week-NN/` and add a card to `docs/gallery/index.md`.
Ask the member first and use their Discord name.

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
