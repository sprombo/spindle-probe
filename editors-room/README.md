# The Editors' Room

A Cloudflare Worker that lets the reader talk to The Daily Spark's staff from
the Kindle browser. Pages carry a plain HTML form (no JavaScript) that posts
to `/say`; the Worker asks Claude, saves both sides, and redirects to the
conversation page.

- **Where conversations go:** the private repo `sprombo/spark-desk`, one file
  per day at `room/YYYY-MM-DD.json` (Pacific dates). Each turn has the text,
  time, the page it was sent from, and token usage / cost for replies.
- **What the room knows:** `src/brief.js` (public, no personal details) plus
  `context.md` in the desk repo (private: reader's interests, current
  decisions). Keep `context.md` current when the paper changes.
- **Morning edition run:** read `room/` files newer than the last edition
  (`gh api repos/sprombo/spark-desk/contents/room`) and act on the feedback.
- **Spend:** prepaid Claude API credits are the hard cap; the Worker also
  stops answering after `DAILY_CAP_USD` or `DAILY_MAX_MESSAGES` per day
  (messages are still saved).
- **Auth:** a passphrase typed once per device, remembered by cookie.
- **Deploy:** `.github/workflows/editors-room.yml` deploys on every push to
  `main` that touches this folder. Secrets: `CLOUDFLARE_API_TOKEN`,
  `CLOUDFLARE_ACCOUNT_ID`, `ANTHROPIC_API_KEY`, `DESK_TOKEN` (fine-grained,
  Contents read/write on spark-desk only), `ROOM_PASSPHRASE`.
- **Hook into pages:** set `ROOM_URL` in `tools/build_daily.py` to the
  Worker's URL (with trailing slash) and rebuild.

Local test: put `ANTHROPIC_API_KEY`, `DESK_TOKEN`, `ROOM_PASSPHRASE` in
`.dev.vars` (optionally `ANTHROPIC_BASE_URL` / `GITHUB_API` pointing at
mocks) and run `npx wrangler dev`.
