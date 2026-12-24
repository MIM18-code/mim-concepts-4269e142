# Launching the refined site on mindinmotion.tv

**The redesign stays on GitHub Pages until Joshua approves a preview in `MIM18-code/mimwebsite`.** Every push to the live repository can use Netlify credits. Merging into its `main` branch publishes to mindinmotion.tv and needs separate approval.

## Pick the right build

- **Design review.** The HTML in `mim-concepts/refined-current-site/` uses demo addresses, excludes tracking and blocks indexing. Its forms display a confirmation that nothing was sent. Keep these files on GitHub Pages.
- **Release candidate.** The `--launch` command below creates `launch-build/` beside both repositories. It includes clean URLs, the production Google and CallRail snippets, the Ads conversion on the thank-you page, two Netlify forms and the Netlify configuration. Keep this output out of the public demo repo.

Before a preview, review [the copy changes](COPY-REVIEW.md) with Joshua, including the 24-hour response and revision terms. Have the SEO consultant review [the search and tracking changes](SEO-CHANGES.md). Check that the live Netlify deploy matches the commit on `mimwebsite/main`. Record its commit and deploy permalink for rollback.

## Build and check locally

Start in the folder containing both checkouts. Use Python with Pillow and the standard `tomllib` module, plus `curl`. If either checkout has changes, is on another branch or fails to update, stop and check with Joshua. Leave local work in place.

```bash
(
  set -e
  cd ~/Documents/mindinmotion-website
  for repo in mimwebsite mim-concepts; do
    git -C "$repo" status --short --branch
    test "$(git -C "$repo" branch --show-current)" = main
    test -z "$(git -C "$repo" status --porcelain)"
    git -C "$repo" pull --ff-only
    test "$(git -C "$repo" rev-parse HEAD)" = "$(git -C "$repo" rev-parse origin/main)"
    git -C "$repo" log -1 --oneline
  done
  cd mim-concepts
  python3 -c 'import PIL, tomllib'
  python3 refined-current-site/_build/checks/check_copy.py
  python3 refined-current-site/_build/build.py --launch ../launch-build
  python3 refined-current-site/_build/checks/check_copy.py ../launch-build
)
```

The generator checks a temporary folder before replacing its last output. Look for `launch build in` and verify the local font is present. A failed build can leave an older copy in place. Never ship that copy. Save the two commit IDs with the check results outside the public repository.

Start the simulator in one terminal and leave it running during the checks.

```bash
cd ~/Documents/mindinmotion-website/mim-concepts
python3 refined-current-site/_build/checks/netlify_sim.py ../launch-build 8770
```

In a second terminal run the comparison. It only accepts a local simulator URL because it includes a test POST.

```bash
cd ~/Documents/mindinmotion-website/mim-concepts
python3 refined-current-site/_build/checks/check_launch.py ../launch-build ../mimwebsite http://127.0.0.1:8770
```

Require `RESULT: all checks passed`. Compare the printed title, description and social tag differences with the SEO notes. The script reports those differences for human review. It also checks canonicals, indexing, tracking snippets, form fields, links, old bookmarks, image paths, redirects, the sitemap and supporting files. The simulator approximates trailing slashes and accepts local form posts without delivering them.

Before opening local launch pages or a Deploy Preview in a browser, block outbound Analytics, Ads and CallRail requests in the test browser. Loading `/thank-you` can record a real conversion even without a form submission. Stop the local simulator with Control-C when done.

## Prepare the live repository after preview approval

Verify the two checkouts still match the tested commits. Check the live repository remote with `git remote -v`. It must be `MIM18-code/mimwebsite`. Start from the clean live `main` checkout. The following block creates a new branch, removes only the named files from the old build and copies the generated site. If any command fails, inspect the result before proceeding.

```bash
(
  set -e
  cd ~/Documents/mindinmotion-website/mimwebsite
  test "$(git branch --show-current)" = main
  test -z "$(git status --porcelain)"
  test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)"
  grep -q '^Made by refined-current-site/_build/build.py --launch' ../launch-build/.launch-build
  git switch -c redesign-launch
  git rm -- app.js dist/output.css \
    src/app.jsx src/input.css scripts/stamp-assets.js fonts/fonts.css fonts/public-sans-latin.woff2 \
    package.json package-lock.json babel.config.json tailwind.config.js deploy.sh DEPLOY.md
  rsync -ac --exclude='.*' ../launch-build/ ./
  git add -- '*.html' images fonts site.css site.js favicon.ico netlify.toml _redirects \
    sitemap.xml robots.txt llms.txt manifest.json
  git diff --cached --stat
  git diff --cached --name-status --diff-filter=D
  git status --short --branch
)
```

Inspect the staged diff. Keep all existing image addresses. Check for unexpected deletions, untracked output and any demo files, local settings or `.launch-build` marker. Only the release files belong in the commit. The marker stays in the local output folder. If the live checkout changed since testing, compare those changes and rerun the build and checks before pushing.

## Open a pull request for the Deploy Preview

Once Joshua has authorized the preview push and pull request, run these from the live checkout on `redesign-launch`.

```bash
(
  set -e
  cd ~/Documents/mindinmotion-website/mimwebsite
  test "$(git branch --show-current)" = redesign-launch
  git commit -m "Launch the refined site"
  git push -u origin redesign-launch
  gh pr create --repo MIM18-code/mimwebsite --base main --head redesign-launch \
    --title "Review the refined site for launch" \
    --body "Review the Netlify Deploy Preview before merging. Merging publishes to mindinmotion.tv."
)
```

**Use the Deploy Preview linked to that pull request.** This project's branch settings cover only `main`, so a branch push alone doesn't establish a preview. [Netlify distinguishes branch deploys from pull request previews](https://docs.netlify.com/deploy/deploy-overview/#branch-deploys-versus-deploy-previews). Check the preview's commit against `git rev-parse HEAD`. If the preview is missing, inspect the PR checks and Netlify deploy log before trying another push. Never merge just to get a test URL.

## Check the preview before merging

- **Deploy log.** Expect the static site at the repository root, no npm build, and two detected Netlify forms named `contact` and `contact-home`. Investigate any old build command before changing shared settings.
- **Pages.** Open the homepage, each service, Portfolio, About, Contact, the privacy policy, the thank-you page and a made-up address. Check that the 404 page works even from a nested path. Verify that the preview response carries `X-Robots-Tag: noindex` and that canonical links use mindinmotion.tv.
- **Visitor paths.** Test the quote form with a draft on desktop and mobile. Verify that the header's quote link keeps the text. Rotate the reel to landscape and check both the Close button and player controls. Inspect the service banners in tablet portrait, the footer at 912 pixels wide, the homepage shortcut to All Work and the Corporate filter.
- **Browser console.** Check images, fonts, scripts and embeds. Investigate resource and Content Security Policy errors separately from tracking requests deliberately blocked in the test browser.
- **Forms.** Check that email notifications cover both form names. The existing notification appeared to cover all forms at review time. Avoid duplicate notifications. With Joshua's permission to send test inquiries, submit one labeled test per form. Check the redirect to `/thank-you`, the matching entry in Netlify Forms and delivery to the intended inbox. Record anything the preview could not verify before requesting launch approval.
- **Redirects.** Set `BASE` to the actual preview origin including `https://`, without a trailing slash, and run the loop below.

```bash
for p in /orlando /orlando-commercial-video-production /blog /our-team /commercial /about.html /about/ /nope; do
  printf '%s -> ' "$p"
  curl -sS -o /dev/null -w '%{http_code} %{redirect_url}\n' "${BASE:?Set BASE to the preview origin first}$p"
done
```

Expect a 200 for `/orlando-commercial-video-production`. Expect one 301 from `/orlando` to that page, from `/commercial` to `/commercial-video-production`, from `/blog` to `/post-production` and from `/our-team`, `/about.html` or `/about/` to `/about`. Expect a 404 for `/nope`. Verify the trailing slash on Netlify itself.

## Publish and verify

After Joshua approves the final preview for production, merge that exact pull request into `main`. This triggers the live deployment. Check Netlify's published commit and open mindinmotion.tv before reporting success.

1. Rerun the redirect loop with `BASE=https://mindinmotion.tv`. Check HTTP and www redirects to the HTTPS apex domain. Confirm the main pages are indexable and the thank-you and 404 pages still carry `noindex`.
2. With normal tracking enabled, check the CallRail swap on the visible phone number and its tap-to-call link using `?crdbg`. Verify a visit in GA4 Realtime. Coordinate any live Ads conversion test so the team can identify and account for it.
3. With permission to send, check a labeled inquiry from each form on the live domain through to inbox delivery. Keep conversion requests blocked unless measuring a planned conversion test.
4. Submit the updated sitemap in Search Console and inspect the homepage, a service page and the Orlando page. The sitemap keeps the same nine addresses.
   In the Google Business Profile, check that the hours, address, phone and website match the Contact page.
5. Update the local workspace instructions to record the live redesign, static build workflow and the plain Orlando page. Keep future design edits in the generator and rebuild before transferring approved changes.

If production fails, use the saved previous production deploy in Netlify to roll back. Verify the public site and check the auto-publishing state before another push. Reconcile the production branch with the rollback before re-enabling publication. See [Netlify's deployment controls](https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/).
