# Kalinga Raktabir - website of KHAYF

Official website of **Kalinga Humanitarian Aid Youth Federation (KHAYF), Balikuda, Odisha**.
Static site on **GitHub Pages**: fast, free, HTTPS. Part of the Kalinga Raktabir system (admin app, donor app, Supabase backend).

Live: https://manoranjan2050.github.io/KHAYF-Website/ (custom domain can be added later, see below)

## What it has
- Home with animated blood drop, **live next-camp countdown**, impact counters, how it works, camps, news, app download, community links
- **Camps** (live from the app's backend, add to calendar), **Updates** (notices posted from the admin app + `data/news.json`)
- **Gallery** (masonry, filters, full-screen viewer, swipe) and app screenshots
- **Certificate**: find your certificates (mobile number + certificate number/last donation date + captcha) and verify a QR certificate
- **Donate** (eligibility FAQ, "when can I donate again", blood-group compatibility), **Need blood?** (request message builder for WhatsApp)
- About (team from `data/team.json`), Contact (mail form), English / Odia switch, dark mode, installable PWA, SEO tags, sitemap

## How updates reach the site
| What | How |
|---|---|
| Next camps, notices, community links | Post them in the **Raktabir Admin app** - the website reads them live (no deploy needed) |
| Long news stories | Edit `data/news.json` (`[{"title","body","date":"2026-12-27"}]`) |
| Camp photos | `python tools/add_photos.py "C:/photos/camp" --album "Camp Dec 2026"` then commit + push |
| New admin app release | Update `data/admin-version.json` (`version`, `build` = the +N of pubspec) - volunteers' phones then show an update note on the home screen |
| Admin app APK for volunteers | Upload the APK as a GitHub Release asset (`gh release create admin-vX.Y.Z file.apk --repo manoranjan2050/KHAYF-Website`), then set `apk`, `version`, `build`, `sizeMb` in `data/admin-version.json` and `ADMIN_APK` in `tools/build.py`; page: `volunteer-app.html` (hidden from menu and sitemap) |
| Team | Edit `data/team.json` (`{"members":[{"name","role","photo"}]}`); the section stays hidden while empty |
| Texts, pages, translations | Edit `tools/build.py`, run `python tools/build.py`, commit the generated files |

Pushing to `main` publishes automatically (GitHub Pages, branch `main`, folder `/`).

## Develop locally
```
pip install pillow
python tools/build.py          # regenerates *.html, assets/js/i18n.js, sitemap, manifest, sw.js
python -m http.server 5173     # open http://127.0.0.1:5173/
```
Never edit the generated `*.html` by hand - change `tools/build.py` instead.

## Custom domain (later)
1. In `tools/build.py` set `SITE_URL` to `https://your-domain/`, run the build, commit.
2. Add a file `CNAME` containing just the domain, push.
3. At the DNS provider point the domain to GitHub Pages (A records `185.199.108.153`, `.109.153`, `.110.153`, `.111.153`, or a CNAME for `www` to `manoranjan2050.github.io`), then in the repo Settings -> Pages enter the domain and tick *Enforce HTTPS*.
4. Wait for the domain before printing it on certificates: if the admin app's "verify page link" is set, QR codes carry that address.

## Backend (read only, public)
Uses the public (anon) key of the Supabase project `ytuqarzvihvxbcnfhvag`: tables `camps`, `announcements`, `social_links` (public read), RPC `public_stats` (totals only) and `verify_certificate`, Edge Function `donor-api` (captcha-protected lookup). No donor data is stored in this repo. Row level security protects everything else.

The impact-counter section stays hidden until the database has at least `statsMinDonors` donors (`data/site.json`).
