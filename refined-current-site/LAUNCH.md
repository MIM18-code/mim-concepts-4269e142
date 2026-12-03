# Launching the refined site on mindinmotion.tv

Nothing in this file has been done. It is the procedure for when Joshua says go. Until then the redesign stays here, and nothing goes to the `mimwebsite` repo.

## What the launch build is

```bash
python3 refined-current-site/_build/build.py --launch ../launch-build
```

Run from the root of this repo, with the live-site checkout (`mimwebsite`) beside it. It writes a complete Netlify site into `../launch-build`, outside this repo:

- the eleven pages (the eight, plus thank-you, privacy policy and 404) with clean addresses, `index, follow`, the Google tag, CallRail and, on thank-you, the Ads conversion;
- `site.css`, `site.js`;
- `images/`: every picture mindinmotion.tv serves today, plus the new ones;
- `netlify.toml` (security headers, caching, `.html` redirects), `_redirects` (old Squarespace and Orlando addresses), `sitemap.xml`, `robots.txt`, `llms.txt`, `manifest.json`, `favicon.ico`.

The script refuses to write inside this repo, because the repo is public and served by GitHub Pages, and tracking tags there would count review visits in the real Analytics. It also checks its own output and stops if a page lacks the tracking tags, has a `.html` link, points at a missing picture or has the wrong robots setting.

## Before launch

1. **The SEO consultant reads [SEO-CHANGES.md](SEO-CHANGES.md)**, especially the three questions at the top.
2. **Joshua answers the open copy questions** at the end of [COPY-REVIEW.md](COPY-REVIEW.md), or leaves them as they are.
3. **Font.** Decide whether to serve Libre Franklin from mindinmotion.tv (put `libre-franklin-latin.woff2` in `refined-current-site/fonts/` and rebuild) or keep loading it from Google Fonts (works as built).
4. **Netlify form notifications.** In Netlify, Forms, check that email notifications are set for all forms, or add one for `contact-home` (the new homepage form). A notification tied to `contact` alone would miss it.
5. Rebuild, so the sitemap dates and the footer year are current.

## Launch steps

All in the `mimwebsite` checkout. One push; it deploys to the public.

```bash
cd ~/Documents/mindinmotion-website/mimwebsite
git checkout main && git pull
git checkout -b redesign-launch
# Remove the old site's files. Keep .git, images/ (the launch build's images/ is a superset) and DEPLOY.md.
git rm -r -q --ignore-unmatch *.html app.js site.js dist src scripts fonts package.json package-lock.json \
  babel.config.json tailwind.config.js deploy.sh netlify.toml _redirects robots.txt sitemap.xml llms.txt manifest.json favicon.ico
cp -R ../launch-build/. .
rm .launch-build
git add -A && git status
```

Look at `git status`: it should show the eleven new pages, the new `site.css`/`site.js`, the config files and the added pictures, and the old app's files deleted. Then:

```bash
git commit -m "Launch the refined site"
git push -u origin redesign-launch      # Netlify builds a preview for the branch (one paid build)
```

Check the preview (list below). When it is right, merge to `main` (one more build) and the site is live.

`DEPLOY.md` and `deploy.sh` describe the old build (npm, Tailwind, esbuild). After launch there is no build step: Netlify publishes the folder as it is. Update or remove them then.

## Checks on the preview, before merging

Things that can only be tested on Netlify itself:

- **Forms.** Netlify's deploy log lists the forms it found: both `contact` and `contact-home` should be there. Send one test from each. Each should land on `/thank-you` and show up in Netlify, Forms. (On a preview address the Ads conversion fires too: use a browser with tracking blocked, or accept one test conversion.)
- **Console.** Open the homepage, a service page and `/thank-you` with the browser console open. There should be no "Content Security Policy" errors. (Checked locally with the tracking scripts requested; Netlify is the real test.)
- **CallRail.** Open a page with `?crdbg` on the end and confirm the number swap runs.
- **Analytics.** In GA4 Realtime, see your own visit after merging to `main`.

## After launch

- In Search Console: submit `https://mindinmotion.tv/sitemap.xml` again, and inspect `/` and one service page to see the new HTML.
- Run the redirect list once against the live site:

```bash
for p in /orlando /orlando-commercial-video-production /blog /our-team /commercial /about.html /about/ /nope; do
  echo "$p -> $(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://mindinmotion.tv$p)"; done
```

  Expected: the Orlando addresses 301 to `/commercial-video-production`, `/blog` to `/post-production`, `/our-team` and `/about.html` and `/about/` to `/about`, `/commercial` to `/commercial-video-production`, and `/nope` 404.
- Rolling back: Netlify keeps every deploy. Deploys, pick the previous one, "Publish deploy".

## What was checked on 2026-12-03

On the launch build, served locally by a stand-in for Netlify that applies `netlify.toml` and `_redirects`:

- Titles, descriptions, canonicals and social tags against the live pages: the only differences are the ones listed in SEO-CHANGES.md.
- The Google tag, CallRail and conversion snippets against the live pages: identical text, same positions, once per page.
- Contact form against the live form: same name, method, action, honeypot, field names, types, required flags and option values. A test post from each form reached `/thank-you` with the right `form-name`.
- 59 addresses (pages, old Squarespace addresses, Orlando addresses, `.html` and trailing-slash forms, files that must not be served): each answers as the live site does today, apart from Orlando.
- All 119 picture addresses the live site's pages reference are still served.
- Every page in a browser at desktop and phone width with the security headers on: no policy violations, no failed requests, no broken pictures, no sideways scroll, every internal link answers 200 without a redirect.

Not checked, because it needs the real services: a real Netlify deploy, real form delivery and notifications, the conversion reaching Google Ads, the CallRail swap, and GA4 receiving hits.
