# CLAUDE.md - KHAYF website (GitHub Pages)

Read `README.md` first. This repo is the **public website** of Kalinga Humanitarian Aid Youth Federation (KHAYF), Balikuda, Odisha.
It is the fifth part of the Kalinga Raktabir system: admin app (`Kalinga-Raktabir-Admin`), donor app (`Kalinga-Raktabir-Donor`), Supabase backend (`ytuqarzvihvxbcnfhvag`, see the admin repo `supabase/`), mtpcode.com app pages, and this site.

## Architecture
- Plain HTML/CSS/JS, no framework, no tracking. All pages are **generated** by `tools/build.py` (layout, nav, footer, translations). Output files sit in the repo root because GitHub Pages serves `main` / `/`.
- `assets/js/app.js` = all behaviour: theme, EN/Odia switch (`data-i18n` + `assets/js/i18n.js`, generated), reveal animations, counters, Supabase REST (anon key, read only), camps countdown + ICS, news, gallery lightbox, certificate lookup (`donor-api` Edge Function) and verify (`verify_certificate` RPC), eligibility helper, blood-request message builder.
- `data/*.json` hold local content (news, gallery, team, site settings). `tools/add_photos.py` adds gallery photos (resizes to WebP).
- Links are relative so the site works under `/KHAYF-Website/` and at a custom domain root.
- `sw.js` (network first, offline fallback) and `manifest.webmanifest` make it an installable PWA; bump `VERSION` in `build.py` to refresh caches.

## Gotchas
- CSS class `.in` is the reveal-animation state; form fields use `.fi`. Do not reuse `.in` for inputs.
- The service worker does not register in the Claude preview pane (harmless console error); it works in normal browsers.
- The public Supabase anon key in `app.js` is meant to be public. Never add the service-role key or any secret to this repo (it is public).
- The Odia strings in `build.py` were written by the assistant, not a native speaker; have them reviewed.
- Demo notices from the Supabase sample data ("Thank you, blood heroes!" etc.) show on the site until deleted in the admin app.
- Counters hide themselves until `public_stats().donors >= data/site.json statsMinDonors`.
- QR "verify page" link in the admin app (`Prefs.verifyBase`) must wait for the final domain.

## Working rules (from the owner, Manoranjan Das)
- GitHub account `manoranjan2050`; default `gh` account is `ElectroIoT`, so push with `GH_TOKEN=$(gh auth token --user manoranjan2050) git push`.
- **Never add Co-Authored-By: Claude or any Claude attribution** to commits. Commit after each finished step.
- Secrets never go in git. The owner reads English; the site is English + Odia.
