# Search and tracking changes in the redesign

For Joshua's SEO consultant, to review before anything launches. Nothing here is live. The redesign is compared with the live site as it stands on 2026-12-03 (the live repo's `main` at `184e528`, which is what mindinmotion.tv serves). Anything not listed stays exactly as it is now.

There are two builds of the same pages:

- **The review copy** (this folder, on GitHub Pages). Hidden from search engines, no tracking, forms that don't send.
- **The launch build** (`python3 refined-current-site/_build/build.py --launch <folder>`). The same pages with the live site's settings, plus every file Netlify and search engines read. This document describes the launch build. [LAUNCH.md](LAUNCH.md) has the steps and the checks that were run.

The wording on the pages is the live site's, with a short list of exceptions. The line-by-line list is in [COPY-REVIEW.md](COPY-REVIEW.md).

## Questions for the consultant

These are the three places where the redesign could cost something in search. Each has a one-line fix if he wants it.

1. **"Video production" in visible text.** The homepage, Film, Post-Production and Contact no longer contain the phrase "video production" in text a visitor sees (it is still in the title, description and structured data). On live, the footers of the inner pages read "Video production for clients who care about quality. Based in Baltimore and Orlando." or "Video production based in Baltimore and Orlando.", and the homepage's hidden first-load copy has the phrase five times. The redesign uses the live homepage's footer line, "Creative Production & Post", on every page. Fix if wanted: the footer line becomes "Video production based in Baltimore." on every page.
2. **Portfolio has about half the text.** 916 visible words on live, 482 in the redesign. The four Featured write-ups (Maryland Excels Campaign, Organ Donation Testimonials, Cuba Field Course Documentary, Lung Cancer Patient Stories) were replaced by six title-only tiles, so "Johns Hopkins" appears 3 times, down from 10. Post-Production is about 17% shorter (453 to 376 words). Commercial, Corporate and Film have more text than live. Fix if wanted: a one- or two-sentence caption under each of the six Featured tiles, taken from the live write-ups.
3. **Three H1s were renamed** (About, Post-Production, Contact; table below). If any of them was his call, it goes back.

## What stays the same

- **Page addresses.** All eight stay: `/`, `/commercial-video-production`, `/corporate-video-production`, `/film-production`, `/post-production`, `/about`, `/portfolio`, `/contact`. So do `/thank-you`, `/privacy-policy` and the 404 page, which now exist in the new design. Canonical tags are unchanged. Internal links use the clean addresses, so none goes through a redirect.
- **Tracking.** The launch build puts the live site's own snippets on every page, character for character:
  - The Google tag (GA4 `G-QKX4700C3T` and Google Ads `AW-11297450275`), first thing in `<head>`, as now.
  - The CallRail number swap (`swap.js`, company 848705250), last thing in `<body>`, as now. The phone number appears as `(443) 527-5181` with `tel:+14435275181` links, which is the number CallRail's script looks for. One difference: the privacy policy page now carries CallRail too, because the new header and footer show the phone number there.
  - The Ads conversion `AW-11297450275/LgGdCP63vNwZEKPShYsq` on `/thank-you`, after the Google tag, as now.
  - Search Console: the live site has no verification tag or file in its pages, so verification is through DNS or the Google tag. Both carry over untouched.
- **Contact form and conversion.** Same Netlify form name (`contact`), the same field names, the same required fields and the same option values. It posts to `/thank-you`, which fires the Ads conversion. Three small differences: "How did you hear about us?" sits before the message box instead of after it; the project-type label "Testimonial / Case Study" reads "Testimonial" (the value sent, `testimonial`, is the same); and the form sits beside the heading, as Squarespace's did, so it is in the first screen.
- **New: a second form on the homepage.** The homepage ends with a short quote form (name, email, phone, project), as Squarespace's did. It is a separate Netlify form named `contact-home` and posts to the same `/thank-you` page, so the Ads conversion fires for it too. At launch, check that Netlify's form notifications cover it (a notification set to one form by name won't), and add it anywhere submissions are tracked by form name.
- **Redirects.** Every redirect the live site answers today still answers the same way, apart from the Orlando ones below: the `.html` to clean-address 301s, the old Squarespace 301s (`/blog`, `/blog/*`, `/our-team`, `/commercial`, `/corporate`, `/film`, `/nonprofit`, `/post-services`, with and without a trailing slash), trailing-slash 301s (`/about/` to `/about`), and `www` and `http` to `https://mindinmotion.tv` (those two are Netlify domain settings, not files).
- **robots.txt.** Identical to live, byte for byte.
- **Page titles.** Six of the eight are word for word the same. The other two only lose "& Orlando" (below).
- **Picture addresses.** Everything the live site serves under `/images/` is still there at the same address (282 files), so pictures already in Google Images or linked from elsewhere keep working. The new pictures are added beside them.
- **Security headers.** The live site's own (`X-Frame-Options`, `nosniff`, `Referrer-Policy`, `Permissions-Policy`, and the rest). The Content-Security-Policy is the live one with the hosts only the old pages used taken out. It was tested in a browser against every page with the tracking scripts requested: no violations.

## The one address change: the Orlando page

Joshua dropped Orlando on 2026-10-07, so `/orlando-commercial-video-production` goes away. The launch build does all of this:

- 301 `/orlando-commercial-video-production` (with and without a trailing slash, and its `.html`) to `/commercial-video-production`.
- The four old Orlando redirects (`/orlando`, `/orlando/`, `/orlando-video-production`, `/orlando-video-production/`) point straight at `/commercial-video-production`, so there are no redirect chains.
- `sitemap.xml` lists 8 addresses, down from 9, in the live order with the live priorities. Their `lastmod` is the build date.
- `llms.txt` has no Orlando (the live file mentions it 8 times, plus the Kissimmee address and the 407 number), and "selected work and case studies" reads "selected work".
- `manifest.json`'s description reads "serving Baltimore and the Mid-Atlantic".
- The (407) 584-8891 number and the Kissimmee address come off the header, footer, contact page, thank-you page, 404 page and structured data.
- He'll know whether anything else points at Orlando: a Google Business Profile for the Kissimmee address, listings that cite it, a CallRail number for 407, or Ads targeting.

## Titles and descriptions

Only Orlando, the film and client counts, and a few slogan endings come out. Everything else is word for word.

| Page | Title | Meta description | Social (og) title and description |
|---|---|---|---|
| Home | "Video Production Baltimore & Orlando \| MindInMotion" becomes "Video Production Baltimore \| MindInMotion" | Drops "& Orlando" | Both drop Orlando |
| Commercial | Same | Drops "that convert" and "& Orlando" | Description drops Orlando and "Cinematic storytelling that moves audiences." |
| Corporate | Same | Drops "& Orlando" | Description drops Orlando and "Elevate your brand." |
| Film | "Film Production Baltimore & Orlando \| MindInMotion" becomes "Film Production Baltimore \| MindInMotion" | "6 features screened at festivals worldwide" becomes "Our features have screened at festivals worldwide"; drops "& Orlando" | Title as the page title; description "6 feature films" becomes "Feature films" |
| Post-Production | Same | Drops "& Orlando" | Description drops "Where the magic actually happens." |
| About | Same | "6 feature films, 100+ clients including Johns Hopkins. Let's create together." becomes "Feature films and clients including Johns Hopkins." | Title drops "& Orlando" |
| Portfolio | Same | Drops "See what we can create for you." | Same |
| Contact | Same | Drops "Orlando," | Same |
| Thank-you, Privacy, 404 | Same | Same (none) | Same (none) |

"Award-winning" stays wherever the live site has it.

Other head tags:

- **Keywords and author.** The live homepage and Portfolio have a keywords tag and the homepage an author tag. Both carry over, minus "Orlando video production". (Google ignores keywords.)
- **Twitter description.** Now the same text as the social (og) description on every page. On live, Home and Film had a slightly different Twitter line.
- **Added:** `og:site_name` on every page. **Unchanged:** `og:image` (the same `og-share.jpg`), `og:url`, `twitter:card`, the favicon, the icon and manifest links, the `llms.txt` link on the homepage, `theme-color`.
- **Robots.** `index, follow` on the eight pages and the privacy policy; `noindex, nofollow` on thank-you and 404. As live.

## Headings

**H1s.** Three change. Joshua renamed these on 2026-10-14 because they were slogans. If any of them were the SEO consultant's call, tell Joshua and they go back.

| Page | Live H1 | New H1 |
|---|---|---|
| About | Film School Friends. Business Partners. | About MindInMotion |
| Post-Production | Where the Magic Actually Happens | Post-Production |
| Contact | Let's Create Something Amazing | Contact Us |

The H1s on Home ("We are MindInMotion"), Commercial, Corporate, Film and Portfolio don't change. The 404 page's H1 is "Page Not Found" (live has "404" as the H1 and "Page Not Found" under it).

**H2s and H3s.**

- Home: "Film School Friends. Production Partners." becomes "About MindInMotion". The closing "Ready to Bring Your Vision to Life?" becomes "Tell us about your project".
- About: "How We Think About Work" becomes "How We Work", and its three H3s ("Story First", "Collaboration", "Craft Matters") become "Documentary Interviews", "Working With Josh and Victor" and "Post-Production" (it was "In-House Post-Production" until 2026-10-15; they also use sound-mixing partners). New H2s are "Our Story" and "What Our Clients Say" (the homepage testimonials, shown here too). The closing "Let's Make Something Together" becomes "Tell us about your project".
- Post-Production: the H2 over the four example videos is "Edited and Colored In-House" (the live wording was "Finished In-House"; changed 2026-10-16 because the sound mix is done with partners). "Collaboration Is the Point" becomes "Working With Your Editor". The "Tools We Work With" label stays, with the same tool names, but is no longer a heading.
- Portfolio: the closing "Ready to Create Something Amazing?" becomes "Tell us about your project", and "All Work" is added over the full grid.
- Film: the films are grouped under the new H2 "Feature films, shorts and music videos", with H3s "Feature films", "Short films" and "Music videos". The film titles become H4s.
- Commercial, Corporate and Film gain a closing section with the H2 "Tell us about your project", the quote button and the phone number. Live, these pages end after Behind the Scenes.
- Contact: "Get Your Free Quote" and "What happens next?" move up from H3 to H2. The five FAQ questions are still on the page but are no longer headings. They are now marked up as FAQ structured data instead.
- Video titles in each work grid are H3s.
- The homepage and About gain a client logo wall under the visible H2 "Trusted by industry leaders" (the live homepage's own label for its logo row; it was a hidden "Clients include" until 2026-10-15). Each logo's alt text is the client's name.
- About: the "Our Feature Films" titles are H3s, as before; their labels are now release years. The films are the playable stills used on the Film page instead of the posters.
- Footer labels ("Services", "Baltimore", "Follow") are plain text, not headings, as on the live site.
- Post-Production: the services list gains an H3, "Sound Mixing", with one line saying MindInMotion works with sound-mixing partners.
- Home: the closing "Tell us about your project" section gains the short form above. Its field labels are not headings.

Every page has exactly one H1 and no skipped heading levels. (The live Film page jumps from H1 to H3.)

## Body text

- **Service-page intros.** Back to the live wording (Joshua, 2026-10-20: "Longer wording please"), so the longer intros on Commercial, Corporate, Film and Post-Production read as on the live site, keywords included. The differences: Commercial drops its opening line ("Commercials live or die in the first three seconds. We get that.") and says "production, editing and color under one roof" instead of "production and post under one roof" (the final sound mix is done with partners); Film drops the feature-film count ("six feature films", now "our own features have screened at festivals across the globe; most are on major VOD platforms") and "in locations like Orlando", and reads "full-service" and "East Coast" (spelling only). Commercial, Corporate and Post-Production also gain one short line under the H1 ("TV spots, PSAs, recruitment ads and social cuts." / "Videos to train a team, tell a patient's story, or show donors where their money goes." / "Editing, color grading, VFX and motion graphics for films, commercials and corporate video.").
- **Every phrase from each live service page's title, H1 and intro is still in that page's text**, at the same count or higher ("commercial video production", "corporate video production", "film production company", "Maryland", "Baltimore", "editing", "color grading", "VFX", "DaVinci Resolve" and so on).
- **Homepage Featured Projects.** Six projects with no filter tabs, as on the Squarespace site: Maryland Excels - Moms at the Playground, AACPD Recruitment, Infinite Legacy - Chelsea, I Like Me, the Cuba Field Course and the Packard Center (Joshua, 2026-10-20). The live homepage shows eight plus the reel behind its filters. Every project is still on Portfolio and the service pages.
- **Five videos removed from the site (Victor, confirmed by Joshua, 2026-11-02).** Johns Hopkins AAP 2018 Residency, Precious Layne, Mike Odom, CDSPG Building Friendships and FIVES Heart & Thunder are off Portfolio and the service pages. None of them was in the structured-data video list, so that list is unchanged. Portfolio's Featured Projects now shows the homepage's six instead of four write-ups (see the question about text volume at the top).
- **Homepage services intro.** The sentence "From initial concept to final delivery, we handle every aspect of your video production with expertise built since 2012." is cut (Victor, 2026-10-15). The H2 "Full-Service Production" and the four service descriptions stay word for word.
- **Footer line.** "Creative Production & Post" on every page (the live homepage's line). See the first question at the top.
- **Removed site-wide.** Orlando, the stats row (100+ clients, 1.8M+ video views, 6 feature films) and the feature-film counts.
- **Added.** The client logo wall, a client testimonial on Commercial, Corporate, Film and About (verbatim from the homepage), and the phone number in every closing section, where CallRail can swap it.
- **Video links.** Each video still is a normal link to the video on Vimeo or YouTube (`vimeo.com/ID`, `youtu.be/ID`), as on the live service pages, so crawlers can follow them. A click plays the video in the page.
- **Privacy policy.** The live text, with two changes: "contact form" reads "contact forms" (there are two now), and the sentence about embedded video says the homepage and the Commercial, Corporate and Film pages load a muted background video when the page opens (the live policy says video companies receive data only when a visitor plays a video, which was already not true of the homepage). The "Last updated" date changes.

## How the pages are built

The live pages are a JavaScript app. Before the script runs, crawlers see a separate, simpler copy of each page. On the homepage, for example, that copy has an "Award-Winning Video Production Company" heading and a "Featured Clients" paragraph. The new pages are plain HTML, so every crawler sees the same text visitors see, and the simpler copy goes away.

On the new homepage, "award-winning video production company" appears in the description, social description and structured data rather than in a heading. The client names it listed are now the logo wall.

Speed: the pages no longer load the 195 KB app script or the Tailwind stylesheet. Stills come in three sizes so phones fetch small files (on a phone, Portfolio's pictures drop from about 2.3 MB to 0.7 MB and the homepage's from 2.0 MB to 0.8 MB), the logo wall is a quarter of its earlier weight, pictures below the first screen load only when they are near, and the banner reels pause when they are off screen.

## Structured data (JSON-LD)

- **Business.** Same name, Baltimore address, phone, email and founding year, and the same ID (`https://mindinmotion.tv/#organization`). The Kissimmee address, the 407 number and the Orlando and Florida service areas are removed. Added: map link, map coordinates, and both founders with their IMDb pages (inside the business entry, on every page). The type is LocalBusiness and ProfessionalService.
- **Every page.** A WebPage entry. Every page except the homepage also has breadcrumbs. Breadcrumbs exist only in the structured data and are not shown on the page.
- **Service pages.** A Service entry.
- **Contact.** FAQPage for the five questions.
- **Portfolio.** The list of eight videos, as on live, field for field. One addition: each video also gives its player address (`embedUrl`), which is the field Google reads for embedded video. The watch-page address stays as it was.
- **About.** Business, page and breadcrumb entries. The live About page has no structured data.
- **Thank-you, Privacy, 404.** None, as live.

All of it parses as valid JSON and every ID reference resolves.

## Fonts

The new design uses Libre Franklin. The review copy and, for now, the launch build load it from Google Fonts, so the launch security policy allows Google's two font hosts and the privacy policy says so. The live site serves its font from mindinmotion.tv. To do the same, put the font file at `refined-current-site/fonts/libre-franklin-latin.woff2` and rebuild: the pages, the security policy and the privacy policy all switch over on their own.

## What the launch build changes from the review copy

| | Review copy | Launch build |
|---|---|---|
| Search engines | `noindex, nofollow, noarchive` | `index, follow` (thank-you and 404: `noindex, nofollow`) |
| Tracking | None, so test visits stay out of the real data | Google tag, CallRail, Ads conversion |
| Links | `.html` files (GitHub Pages) | Clean addresses |
| Forms | Check the fields and say they didn't send | Plain Netlify forms posting to `/thank-you` |
| Pictures | `../assets/img/` and `img/` | `/images/` |
| Extra files | None | `netlify.toml`, `_redirects`, `sitemap.xml`, `robots.txt`, `llms.txt`, `manifest.json`, `favicon.ico` |

The launch build checks itself before it finishes and stops if any page lacks the tracking tags, has a `.html` link, points at a picture that isn't there, or carries the wrong robots setting.
