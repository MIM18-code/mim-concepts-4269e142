# Refined current site (review copy)

The current mindinmotion.tv layout, rebuilt without Tailwind or React, with Concept D's monochrome look and the best parts of the old Squarespace site. It's a design review copy: every page has `noindex`, the canonical links point at mindinmotion.tv, there is no tracking and the forms don't send. The same script also writes the launch build, the real site for Netlify, into a folder outside this repo: see `LAUNCH.md`.

- `ASSESSMENT.md`: the side-by-side of the live site, Squarespace and Concept D, and what the demo keeps, cuts and brings back.
- `COPY-REVIEW.md`: every copy change from the approved Concept D copy, with the old line, the new line and why.
- `_build/build.py`: writes all twelve pages (the eight, the plain Orlando page, thank-you, privacy policy and 404). Run it from the repo root with `python3 refined-current-site/_build/build.py` (needs Pillow). Copy, work list, logos and slideshows all live in that file. With `--launch <folder>` it writes the launch build instead.
- `_build/launch/`: the launch build's `netlify.toml`, `_redirects`, `robots.txt`, `llms.txt` and `manifest.json`.
- `_build/checks/check_copy.py` checks search phrases, response times, portfolio coverage and quote links on the demo or launch build. See [LAUNCH.md](LAUNCH.md) for the local simulator and migration tests.
- `img/share/` contains JPEG exports of the existing service stills used for shared links. The launch build copies them to `/images/share/`.
- `SEO-CHANGES.md`: everything the SEO consultant needs to see. `LAUNCH.md`: how to launch and what was checked.
- `site.css` and `site.js`: hand-written, no framework.
- `fonts/`: Libre Franklin (Latin, one variable file for weights 400 to 700) from Google Fonts, with its licence (`OFL.txt`). While the file is there the pages use it; without it the build falls back to loading the font from Google Fonts and allows Google's font hosts in the launch security policy.
- `img/`: images only this folder uses (founder photos, generated monochrome client logos, a few crops). Everything else comes from the shared `../assets/img/`. `img/t/` holds the smaller copies of each still that the script makes (640, 960 and 1280 pixels wide; 960 and 1440 for banners and slideshow photos). They and the logos are made once: delete a file to have it made again.

Client logos are generated from the source files in `../assets/img/` (and `img/logos-src/` for ones added here) into flat bone-colored PNGs in `img/logos/`. A client with no logo file yet shows its name in type.
