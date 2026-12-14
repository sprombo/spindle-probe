# The Daily Spark Worker (paper + Editors' Room)

One Cloudflare Worker serves the whole paper and runs the Editors' Room.

- **The paper:** `npm run site` copies an allowlist (`daily/`, `brand/`) into
  `_site/`, which is bundled as static assets. `/` redirects to `/daily/`.
  With `LOCK_SITE = "true"` every page needs the passphrase cookie, so the
  paper is private. Nothing outside the allowlist (desk notes, tools) is served.
- **The Editors' Room:** `/room/` (today's conversation), `/room/day?d=DATE`,
  and `POST /room/say`. Every page of the paper has a plain HTML form (no
  JavaScript) that posts to `/room/say` with the page's path; the Worker reads
  that page from its own assets, asks Claude, saves both sides and redirects
  to the room.
- **Where conversations go:** `desk/room/YYYY-MM-DD.json` in this repo
  (Pacific dates), committed through the GitHub API. Each turn has the text,
  time, page, and token usage / cost for replies. The morning edition run
  reads new files there and acts on the feedback. Because the Worker commits
  to `main`, any run that pushes should pull/rebase first.
- **What the room knows:** `src/brief.js` plus `desk/context.md` (private
  briefing). Keep `context.md` current when the paper changes.
- **Spend:** prepaid Claude API credits are the hard cap; the Worker also
  stops answering after `DAILY_CAP_USD` or `DAILY_MAX_MESSAGES` per day
  (messages are still saved).
- **Deploy:** `.github/workflows/editors-room.yml` deploys on every push to
  `main` touching `daily/`, `brand/` or this folder. Repo secrets:
  `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `ANTHROPIC_API_KEY`,
  `DESK_TOKEN` (fine-grained, Contents read/write on this repo only),
  `ROOM_PASSPHRASE`.
- **Pages:** `tools/build_daily.py` has `ROOM_URL = "/room/"`.

Local test: put `ANTHROPIC_API_KEY`, `DESK_TOKEN`, `ROOM_PASSPHRASE` in
`.dev.vars` (optionally `ANTHROPIC_BASE_URL` / `GITHUB_API` pointing at
mocks) and run `npm run dev`.
