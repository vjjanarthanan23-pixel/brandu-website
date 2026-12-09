# BrandU website (brandu.co.in)

- `site/` — the live static site (Cloudflare Pages build output directory).
- `build/` — Python generator. Edit `build/pages.py`, then run `python3 build/build.py` (writes to /home/claude/site; copy into `site/`).
- Contact numbers: top of `site/assets/main.js`.

## CRM (brandu.co.in/crm)
- `functions/api/lead.js` — public endpoint the audit form posts to.
- `functions/api/login.js`, `logout.js` — password sign-in (secret `CRM_PASSWORD`, cookie signed with `SESSION_SECRET`, both set in Cloudflare Pages settings).
- `functions/api/admin/*` — lead list / create / update / delete (signed-in only).
- `site/crm/index.html` — the dashboard.
- Data: Cloudflare D1 database `brandu-crm`, table `leads`, bound as `DB`.
