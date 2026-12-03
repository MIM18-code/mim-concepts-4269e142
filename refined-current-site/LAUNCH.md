# Launching the refined site on mindinmotion.tv

None of this has been done yet. It is the procedure for when Joshua says go. Until then the redesign stays here, and nothing goes to the `mimwebsite` repo.

## What the launch build is

```bash
python3 refined-current-site/_build/build.py --launch ../launch-build
```

Run from the root of this repo, with the live-site checkout (`mimwebsite`) beside it. Needs Python 3 and Pillow (`pip3 install Pillow`). It writes a complete Netlify site into `../launch-build`, outside this repo:

- the eleven pages (the eight, plus thank-you, privacy policy and 404) with clean addresses, `index, follow`, the Google tag, CallRail and, on thank-you, the Ads conversion;
- `site.css`, `site.js`, and `fonts/` with the Libre Franklin font file and its licence;
- `images/`, with every picture mindinmotion.tv serves today plus the new ones;
- `netlify.toml` (security headers, caching, `.html` redirects), `_redirects` (old Squarespace and Orlando addresses), `sitemap.xml`, `robots.txt`, `llms.txt`, `manifest.json`, `favicon.ico`.

The build must end with a line that starts `launch build in`. If it prints `Launch build has problems`, stop: nothing was written, and the message says what is wrong. The script assembles the site in a temporary folder and only replaces `../launch-build` when every page has the whole Google tag and CallRail script, the conversion is on thank-you and nowhere else, both forms post to `/thank-you`, no link ends in `.html`, every picture exists and the robots settings are right.

The script refuses to write inside either repo. This repo is public and served by GitHub Pages, and tracking tags there would count review visits in the real Analytics.

## Before launch

1. **The SEO consultant reads [SEO-CHANGES.md](SEO-CHANGES.md)**, starting with the six questions at the top.
2. **Joshua looks at the copy changes** in [COPY-REVIEW.md](COPY-REVIEW.md) ("Copy pass, 2026-12-03") and the short list left for him at the end.
3. **Netlify form notifications.** In Netlify, under Forms, check that email notifications are set for all forms, or add one for `contact-home` (the new homepage form). A notification tied to `contact` alone would miss it.

## Launch steps

Two pushes and two paid Netlify builds: the branch (a preview) and the merge to `main` (live). That is one more than the usual "push once" rule, because forms, redirects and the security headers can only be tested on Netlify itself. Joshua confirms before each push.

First make sure the live checkout is the real live site, then build:

```bash
cd ~/Documents/mindinmotion-website/mimwebsite
git checkout main && git pull
git status          # must say "nothing to commit, working tree clean"
git log -1 --oneline
```

The last line should start with `184e528`. If it shows a newer commit, the live site has changed since the checks below were run. Tell whoever is doing the launch to rerun them (next section) before going on.

```bash
cd ~/Documents/mindinmotion-website/mim-concepts
git checkout main && git pull
python3 refined-current-site/_build/build.py --launch ../launch-build
```

Then, in the live checkout:

```bash
cd ~/Documents/mindinmotion-website/mimwebsite
git checkout -b redesign-launch
# Remove the old site's files. images/ stays: the launch build's images/ holds all of it and more.
git rm -r -q --ignore-unmatch -- '*.html' app.js site.js dist src scripts fonts package.json package-lock.json \
  babel.config.json tailwind.config.js deploy.sh DEPLOY.md netlify.toml _redirects robots.txt sitemap.xml llms.txt manifest.json favicon.ico
cp -R ../launch-build/. .
rm .launch-build
git add -A && git status --short | cut -c1-2 | sort | uniq -c
```

`.launch-build` is the marker that tells the build script a folder is its own and may be replaced. It must not stay in the repo.

The last command counts the changes. Expect about 17 modified (the eleven pages, `site.js`, `netlify.toml`, `_redirects`, `sitemap.xml`, `llms.txt`, `manifest.json`), about 240 added (`site.css`, the new font and its licence, and the new pictures), and 14 deleted: the Orlando page, the old app (`app.js`, `src/`, `dist/`, `scripts/`, the package files, `babel.config.json`, `tailwind.config.js`), the old font, `deploy.sh` and `DEPLOY.md`. Nothing under `images/` should be deleted. Then:

```bash
git commit -m "Launch the refined site"
git push -u origin redesign-launch
```

Netlify builds a preview of the branch. Find its address in Netlify under Deploys (the `redesign-launch` branch deploy). Run the preview checks below. When they pass, merge `redesign-launch` into `main` and push. The site is live a minute later.

## Checks on the preview, before merging

- **Deploy log.** It should show no `npm install` and no build step, and it should list two forms, `contact` and `contact-home`. If it still runs `npm run build`, clear the build command in Netlify under Site configuration, Build and deploy.
- **Pages.** Open the homepage, each service page, Portfolio, About, Contact, `/thank-you`, `/privacy-policy` and a made-up address (which should show the Page Not Found page).
- **Console.** With the browser console open on the homepage, a service page and `/thank-you`, there should be no "Content Security Policy" errors.
- **Redirects.** Replace PREVIEW with the preview address:

```bash
for p in /orlando /orlando-commercial-video-production /blog /our-team /commercial /about.html /about/ /nope; do echo "$p -> $(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://PREVIEW$p)"; done
```

  Expected: the Orlando addresses 301 to `/commercial-video-production`, `/blog` to `/post-production`, `/our-team`, `/about.html` and `/about/` to `/about`, `/commercial` to `/commercial-video-production`, and `/nope` 404. The `/about/` one depends on Netlify's Pretty URLs setting, which is on for the live site today.
- **Forms.** Send one test from each form. Each should land on `/thank-you` and show up in Netlify under Forms. The thank-you page fires the Ads conversion even on a preview. Block tracking in your browser for the test, or accept one test conversion. If a test does not show up under Forms on the preview, repeat it right after merging.

## Right after merging

- **CallRail.** Open a page with `?crdbg` on the end and confirm the number swap runs on both the visible number and the phone links. CallRail only swaps on mindinmotion.tv, so this cannot be tested on the preview.
- **Analytics.** In GA4 Realtime, see your own visit.
- **Forms.** One real test from each form, and check that the notification email arrives for both.
- **Domain.** `curl -I http://www.mindinmotion.tv` and `curl -I http://mindinmotion.tv` should both redirect to `https://mindinmotion.tv`. These are Netlify domain settings, not files, so they should be unchanged.
- **Redirects.** Run the loop above against `mindinmotion.tv`.
- **Search Console.** Submit `https://mindinmotion.tv/sitemap.xml` again, and inspect `/` and one service page to see the new HTML.
- **Notes for the next person.** Update `AGENTS.md` (sections 1, 3 and 5) to say the refined site is live, that `mimwebsite` has no build step and is written by this repo's build script, and that Orlando is redirected. `DEPLOY.md` and `deploy.sh` described the old npm build and are deleted by the steps above.

To roll back, open Deploys in Netlify, pick the previous deploy and choose "Publish deploy". That also stops new pushes from going live until you click "Start auto publishing" again.

## Rerunning the checks

The checks that compare the launch build with the live site are in `_build/checks/`. They contact nothing but a local stand-in for Netlify.

```bash
cd ~/Documents/mindinmotion-website/mim-concepts
python3 refined-current-site/_build/checks/netlify_sim.py ../launch-build 8770 &
python3 refined-current-site/_build/checks/check_launch.py ../launch-build ../mimwebsite http://127.0.0.1:8770
kill %1
```

The last line should read `RESULT: all checks passed`.

## What was checked on 2026-12-03

On the launch build, served locally by the stand-in, which applies `netlify.toml` and `_redirects`:

- Titles, descriptions, canonicals and social tags against the live pages. The only differences are the ones listed in SEO-CHANGES.md.
- The Google tag, CallRail and conversion snippets against the live pages. Identical text, same positions, once per page.
- Contact form against the live form. Same name, method, action, honeypot, field names, types, required flags and option values. A test post from each form reached `/thank-you` with the right `form-name`.
- 59 addresses (pages, old Squarespace addresses, Orlando addresses, `.html` and trailing-slash forms, files that must not be served). Each answers as the live site does today, apart from Orlando.
- All 119 picture addresses the live site's pages reference are still served.
- Every page in a browser at desktop and phone width with the security headers on. No policy violations, no failed requests, no broken pictures, no sideways scroll, and every internal link answers 200 without a redirect. The font loads from the site on every page, and no page asks Google Fonts for anything (the YouTube player on the three banner pages fetches its own font inside its own frame).
- The real Google tag loaded on the homepage and thank-you page, with its outgoing calls stopped before they were sent. It made its Analytics, conversion and remarketing calls and the security policy blocked none.
- The launch steps above, run on copies of both repos up to the commit, with no push.

Not checked, because it needs the real services: a real Netlify deploy and its build settings, form detection, delivery and notifications, the trailing-slash redirect (the stand-in imitates it), the conversion reaching Google Ads, the CallRail swap, and GA4 receiving hits.
