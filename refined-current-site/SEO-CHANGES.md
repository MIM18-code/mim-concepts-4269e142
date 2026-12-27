# Search and tracking changes in the redesign

For Joshua's SEO consultant, to review before anything launches. None of this is live. The redesign is compared with the live site as it stands on 2026-12-24 (the live repo's `main` at `184e528`, which is what mindinmotion.tv serves). Anything not listed stays exactly as it is now.

There are two builds of the same pages:

- **The review copy** (this folder, on GitHub Pages). Hidden from search engines, no tracking, forms that don't send.
- **The launch build** (`python3 refined-current-site/_build/build.py --launch <folder>`). The same pages with the live site's settings, plus every file Netlify and search engines read. This document describes the launch build. [LAUNCH.md](LAUNCH.md) has the steps and the checks that were run.

The wording on the pages is the live site's, with a short list of exceptions. The line-by-line list is in [COPY-REVIEW.md](COPY-REVIEW.md).

## December 26 changes

Victor reviewed the demo. Old and new wording is in [COPY-REVIEW.md](COPY-REVIEW.md#december-26-2026). Page addresses, titles, meta descriptions, form fields and tracking are unchanged. These entries replace earlier ones for the same items.

- **The live wording is back** on the homepage (services and about), About, the four service pages and the Portfolio intro, with a few corrections. Page text is longer than on December 24 on every page except Corporate and Contact.
- **About's H1 is the live one again:** "Film School Friends. Business Partners." Its H2s "How We Think About Work" and "Let's Make Something Together", and the three H3s under the first, are the live ones too. The homepage about H2 is the live "Film School Friends. Production Partners." Post-Production and Contact keep their new H1s.
- **Footer.** The line is the live homepage's "Creative Production & Post". The address column is headed "Contact". The Orlando page is linked from there ("We also work in Orlando, Florida") instead of the Services list. "Tools for Filmmakers" in the Services list links to mindinmotionsoftware.com. The LinkedIn, Facebook and Google links are gone from the footer; the street address still opens the Google listing, and all the profiles stay in the structured data.
- **Fewer repeats of "Baltimore" and "video production".** The footer changes take two mentions of "Baltimore" and one of "video production" off every page. Outside the footer, both hold or rise on every page except Portfolio.
- **Portfolio's four write-ups are back.** Featured Projects has the live page's four projects, titles (H3s), text and deliverables again, less one sentence. The captions they replace go. Counting the footer, "Johns Hopkins" is 5 (6 on December 24, 10 on live), "commercial" 5 (the live count) and "Baltimore" 1, in the footer address (4 on live). Home's Featured Projects is four tiles: Good Mom, AACPD Recruitment, Infinite Legacy - Chelsea, Moms at the Playground.
- **Corporate:** "training" goes from 3 to 2, the live count.
- **Contact.** "What Happens Next" is its own section under the form. The form's fields are in two labelled groups, with the same names, order and values. The consent line under both forms is gone; the privacy policy is linked in the footer of every page.

## December 24 changes

- **The Orlando page stays** (see "The Orlando page stays" below). Earlier versions of this document said it would redirect to the Commercial page.
- **Google Business Profile.** The profile link the live site uses (`g.page/r/Cebm122V_KOAEAE`) opens the Baltimore listing, and the site's address, phone and website match it. New: the business entry in the structured data carries the listing's opening hours (Monday to Friday, 10 AM to 7 PM) and its permanent Google Maps address in `sameAs`. Contact shows the hours and links the street address to the listing, and the footer's Follow list has a "Google" link. If the hours change on the profile, change them in `build.py` too.
- **A link to mindinmotionsoftware.com**, the company's free Mac apps for filmmakers (Joshua, 2026-12-24): a short section on About with a new H2, "Free Software for Filmmakers", and a footer link on every page. Plain links, opening in a new tab.
- **Copy pass.** About 20 lines were made plainer. No title, H1 or existing H2 changed, and no tracked phrase fell. The table is in [COPY-REVIEW.md](COPY-REVIEW.md#december-24-2026). Contact's FAQPage data changes with its first and third answers.
- **About's meta description** loses "film school friends" (they met in a class at Johns Hopkins): "Meet Josh & Victor, college film classmates turned production partners since 2012. Feature films and clients including Johns Hopkins."
- **Image alt text.** The project stills' alt text now starts with the project's name, as the live site's names it, followed by the description of the picture ("Good Mom MD Excels TV PSA. A woman stands in a dark bathroom at night, lit by cold blue light.").
- **Privacy policy.** The list of form details now includes "how you heard about us", which the form has always asked. Its "Last updated" date is December 24, 2026.
- **New stills for three videos.** The Demo Reel, LUNG FORCE Advocacy Day 2025 and Finding Childcare thumbnails on the portfolio pages are now frames from the videos. Their alt text describes the new pictures. The video data and links are unchanged.
- **Founder photos.** Josh has a new on-set portrait on About.
- **Slideshows.** Six photos from the set of "Incubation" join Film's Behind the Scenes and two interview setups join Corporate's, with alt text.

## December 11 changes

- Clients receive a reply within 24 hours. We send a quote once we agree on the scope. The homepage meta description and WebPage description, hero button, shared closing line, Contact and Thank-you now agree. The Contact FAQ answers on pricing and revisions also changed in the page and FAQPage data. There are no changes to form fields, destinations or tracking.
- Home keeps four of the seven original testimonials. About retains all seven. The Film introduction is shorter, and two Portfolio captions now explain how clients used the videos. See [the old and new text](COPY-REVIEW.md#december-11-2026).
- Four existing bookmarks still land on the appropriate sections. The old IDs are `/#work`, `/#about`, `/portfolio#featured-projects` and `/portfolio#portfolio-grid`. No redirects are needed for fragments. The homepage shortcut points to `/portfolio#h-all`. About now links to `/film-production#short-films` and `/commercial-video-production#h-work`. On Contact, the header and menu stay on the page to preserve drafts.
- The Corporate filter now includes all 12 corporate samples. The first four All Work thumbnails differ from the six featured items. The project links and the featured selection are unchanged.
- Open Graph and Twitter image tags on the four service pages use distinct JPEGs under `/images/share/<page-slug>.jpg`. Commercial uses the Maryland spot, Corporate uses the Hopkins lab, Film uses Bad Witch and Post uses the grading panel. The original `/images/og-share.jpg` remains at the same address and on other main pages. The demo points to its own copies of the four new files until launch.
- The video metadata corrections below change search data only. Page titles and main headings remain as they were on December 3.

## Questions for the consultant

Please review these eight points and the December changes before launch.

1. **Five page titles gain "Baltimore"** (Joshua, 2026-12-03). On live, Commercial, Corporate, Post-Production, Portfolio and Contact don't name the city in the title. The new ones are in the table under "Titles and descriptions". If he chose the live titles on purpose, they go back.
2. **Service-page intros** are close to the live wording again since December 26, so what follows is history. They were edited earlier (Joshua, 2026-12-03: remove the filler "without hurting keywords"). Slogan lines came out ("not just look good in a conference room", "work we take seriously", "To say we love making films is an understatement", "across the finish line" and the like) and plain statements went in. No tracked phrase fell in frequency between the December 3 and December 11 demos. The table under "Body text" has the counts. Old and new wording, line by line, is in COPY-REVIEW.md.
3. **Two H1s were renamed** (Post-Production, Contact; table below). About's went back to the live one on December 26. If any of them was his call, it goes back.
4. **The footer line** on every page is now "Creative Production & Post" (Victor, 2026-12-26; it was "Baltimore video production and post-production since 2012." in earlier demos). On live it is "Creative Production & Post" on the homepage and two Orlando lines on the inner pages.
5. **Breadcrumbs and FAQ.** Seven pages carry breadcrumb structured data although no breadcrumb is drawn on the page, and Contact's five questions are FAQ structured data but no longer headings. Google rarely shows FAQ results for sites like this one. His choice: draw a breadcrumb line or drop that data, and make the questions H3s again or leave them.
6. **Privacy policy and the sitemap.** As on live, the privacy policy is indexable but not in the sitemap. Add it, or mark it noindex?
7. **CallRail and the Google profile.** Read on 2026-12-24, the site's CallRail script swaps (443) 527-5181, the number the new pages use, so dropping the 407 number doesn't break it. It only swaps for visitors it recognizes as coming from the Google Business Profile, by "google_my" or "google_business" in the referral. Does the website link on the profile carry the tag CallRail looks for, and should other sources, such as Ads, be tracked too?
8. **The Orlando page.** Is the plain version enough to hold its rankings, and is anything else still pointing at a Florida office: the Orlando Google profiles, directory listings, or Ads targeting?

## What stays the same

- **Page addresses.** All nine stay: `/`, `/commercial-video-production`, `/corporate-video-production`, `/film-production`, `/post-production`, `/orlando-commercial-video-production`, `/about`, `/portfolio`, `/contact`. So do `/thank-you`, `/privacy-policy` and the 404 page, which now exist in the new design. Canonical tags are unchanged. Internal links use the clean addresses, so none goes through a redirect.
- **Tracking.** The launch build puts the live site's own snippets on every page, character for character:
  - The Google tag (GA4 `G-QKX4700C3T` and Google Ads `AW-11297450275`), first thing in `<head>`, as now.
  - The CallRail number swap (`swap.js`, company 848705250), last thing in `<body>`, as now. The phone number is written as on live: `(443) 527-5181` in text and `tel:4435275181` in links. One difference: the privacy policy page now carries CallRail too, because the new header and footer show the phone number there. The swap itself can only be confirmed on the real domain (LAUNCH.md).
  - The Ads conversion `AW-11297450275/LgGdCP63vNwZEKPShYsq` on `/thank-you`, after the Google tag, as now.
  - Search Console: the live site has no verification tag or file in its pages, so verification is through DNS or the Google tag. Both carry over untouched.
- **Contact form and conversion.** Same Netlify form name (`contact`), the same field names, the same required fields and the same option values. It posts to `/thank-you`, which fires the Ads conversion. Three small differences: "How did you hear about us?" sits before the message box instead of after it; the project-type label "Testimonial / Case Study" reads "Testimonial" (the value sent, `testimonial`, is the same); and the form sits beside the heading, as Squarespace's did, so it is in the first screen.
- **New: a second form on the homepage.** The homepage ends with a short quote form (name, email, phone, project), as Squarespace's did. It is a separate Netlify form named `contact-home` and posts to the same `/thank-you` page, so the Ads conversion fires for it too. At launch, check that Netlify's form notifications cover it (a notification set to one form by name won't), and add it anywhere submissions are tracked by form name.
- **Redirects.** Every redirect the live site answers today still answers the same way: the `.html` to clean-address 301s, the old Squarespace 301s (`/blog`, `/blog/*`, `/our-team`, `/commercial`, `/corporate`, `/film`, `/nonprofit`, `/post-services`, with and without a trailing slash), trailing-slash 301s (`/about/` to `/about`), and `www` and `http` to `https://mindinmotion.tv` (those two are Netlify domain settings, not files).
- **robots.txt.** Identical to live, byte for byte.
- **Picture addresses.** Everything the live site serves under `/images/` is still there at the same address (282 files), so pictures already in Google Images or linked from elsewhere keep working. The new pictures are added beside them.
- **Security headers.** The live site's own (`X-Frame-Options`, `nosniff`, `Referrer-Policy`, `Permissions-Policy`, and the rest). The Content-Security-Policy is the live one with the hosts only the old pages used taken out and one added: `https://www.google.com` as a script source, which Google's own guide lists for Ads conversion tags. It was tested in a browser on every page with the real Google tag loaded and its outgoing calls stopped before they were sent: the tag made its Analytics, conversion and remarketing calls and the policy blocked none. The same test with the live site's script rules also blocked nothing, so nothing is wrong on live today.

## The Orlando page stays

Joshua dropped Orlando on 2026-10-07, then chose on 2026-12-24 to keep a plain Orlando page, so the address keeps its place in search:

- `/orlando-commercial-video-production` stays at its address, in the new design. Same title, meta description, keywords tag, social tags and H1 ("Orlando Video Production"). The H2 "What We Do in Orlando" and its five H3s stay.
- It now says the company is based in Baltimore and travels to Florida. The office, the Kissimmee address, the 407 number, the price table, the view count and the sales lines are gone.
- The structured data was a LocalBusiness at the Kissimmee address. It is now a Service offered by the Baltimore business, with Orlando, Tampa, Central Florida, Florida and the Southeast as the area served, plus breadcrumbs and FAQPage data for the page's three questions.
- The only links to it are in the footer of every page ("Orlando, Florida"). On live it is in the header, the menu and the footer.
- All four old Orlando redirects and the `.html` one still point to it, as on live. `sitemap.xml` has the same 9 addresses in the same order.
- `llms.txt` lists the page and says Orlando, Central Florida and the Southeast are served from Baltimore. The live file's "Baltimore & Orlando" lines, the Kissimmee address and the 407 number are gone, and "selected work and case studies" reads "selected work".
- `manifest.json`'s description reads "serving Baltimore and the Mid-Atlantic".

## Titles and descriptions

Of the nine main page titles, About and Orlando stay the same. Five gain Baltimore. Home and Film drop Orlando. The homepage description also reflects the 24-hour reply policy.

| Page | Title | Meta description | Social (og) title and description |
|---|---|---|---|
| Home | "Video Production Baltimore & Orlando \| MindInMotion" becomes "Video Production Baltimore \| MindInMotion" | Drops "& Orlando". The last line becomes "Request a free quote. We reply within 24 hours." | Both drop Orlando |
| Commercial | "Commercial Video Production \| MindInMotion" becomes "Commercial Video Production Baltimore \| MindInMotion" | Drops "that convert" and "& Orlando" | Title as the page title. Description drops Orlando and "Cinematic storytelling that moves audiences." |
| Corporate | "Corporate Video Production \| MindInMotion" becomes "Corporate Video Production Baltimore \| MindInMotion" | Drops "& Orlando" | Title as the page title. Description drops Orlando and "Elevate your brand." |
| Film | "Film Production Baltimore & Orlando \| MindInMotion" becomes "Film Production Baltimore \| MindInMotion" | "6 features screened at festivals worldwide" becomes "Our features have screened at festivals worldwide"; drops "& Orlando" | Title as the page title; description "6 feature films" becomes "Feature films" |
| Post-Production | "Post-Production Services \| MindInMotion" becomes "Post-Production Services Baltimore \| MindInMotion" | Drops "& Orlando" | Title as the page title. Description drops "Where the magic actually happens." |
| About | Same | "6 feature films, 100+ clients including Johns Hopkins. Let's create together." becomes "Feature films and clients including Johns Hopkins." The first sentence changed on 2026-12-24 (above). | Title drops "& Orlando" |
| Portfolio | "Our Work \| MindInMotion Video Production" becomes "Our Work \| Baltimore Video Production \| MindInMotion" | Drops "See what we can create for you." | Title as the page title |
| Contact | "Contact Us \| MindInMotion Video Production" becomes "Contact Us \| Baltimore Video Production \| MindInMotion" | Drops "Orlando," | Same |
| Thank-you, Privacy, 404 | Same | Same (none) | Same (none) |

All titles are 54 characters or fewer. Meta descriptions are otherwise word for word.

"Award-winning" stays wherever the live site has it.

Other head tags:

- **Keywords and author.** The live homepage and Portfolio have a keywords tag and the homepage an author tag. Both carry over, minus "Orlando video production". (Google ignores keywords.)
- **Twitter description.** Now the same text as the social (og) description on every page. On live, Home, Commercial, Corporate and Film had a slightly different Twitter line.
- **Added:** `og:site_name` on the eight main pages; the manifest link and `theme-color` on the pages that lacked them (live has them on the homepage only). **Unchanged:** `og:url`, `twitter:card`, the favicon and icon links, the `llms.txt` link on the homepage.
- **Loading hints** (no effect on search): the old font preload and the Vimeo and YouTube `dns-prefetch` lines are gone; each page with a banner preloads its banner picture; the new font file is preloaded from the site. The viewport tag reads `initial-scale=1` for `initial-scale=1.0`.
- **Robots.** `index, follow` on the eight pages and the privacy policy; `noindex, nofollow` on thank-you and 404. Same effect as live (live's Portfolio and privacy policy have no robots tag, which means the same thing).

## Headings

**H1s.** Two change. Joshua renamed these on 2026-10-14 because they were slogans. If any of them were the SEO consultant's call, tell Joshua and they go back.

| Page | Live H1 | New H1 |
|---|---|---|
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

The table compares live to the current redesign. The live figures are the original audit baseline. Redesign words count whitespace-separated tokens in the generated body. Phrase counts are case-insensitive substring matches including navigation, forms and FAQs. These counts measure how often the phrases appear.

Run `python3 refined-current-site/_build/checks/check_copy.py` from the repo root to check against the December 3 demo. Of 45 page and phrase combinations, 44 stayed the same and Contact’s “quote” increased from 9 to 10. The script accepts a launch directory as an optional argument.

| Page | Words | Phrases |
|---|---|---|
| Home | 419, 585 | "video production" 5, 2 (live's five are in its hidden first-load copy); "Baltimore" 6, 4; "commercials" 1, 1; "corporate videos" 1, 1 |
| Commercial | 292, 358 | "commercial video production" 1, 1; "commercial" 7, 8; "broadcast" 2, 2; "YouTube pre-roll" 1, 1; "ad agencies" 1, 1; "campaign" 3, 3; "Baltimore" 4, 2 |
| Corporate | 282, 374 | "corporate video production" 1, 1; "corporate video" 2, 2; "training" 2, 2; "recruitment videos" 1, 1; "internal communications" 1, 1; "nonprofits" 2, 2; "Johns Hopkins" 1, 4; "Mid-Atlantic" 2, 2; "Baltimore" 4, 3 |
| Film | 383, 426 | "film production company" 1, 1; "film production companies in Baltimore" 1, 1; "Maryland" 1, 1; "feature films" 2, 4; "East Coast" 1, 1; "Baltimore" 7, 3 |
| Post-Production | 455, 484 | "post-production" 7, 9; "editing" 3, 4; "color grading" 1, 5; "VFX" 3, 5; "motion graphics" 2, 3; "DaVinci Resolve" 3, 3; "Baltimore" 6, 3 |
| About | 652, 933 | "video production company" 1, 1; "Johns Hopkins" 4, 5; "Baltimore" 9, 6 |
| Portfolio | 917, 867 | "video production" 1, 1; "commercial" 5, 5; "Johns Hopkins" 10, 5; "Maryland" 13, 13; "Baltimore" 4, 1 |
| Contact | 494, 434 | "video production" 1, 1; "quote" 9, 10; "Mid-Atlantic" 2, 2; "Baltimore" 7, 4 |

  Where "Baltimore" is lower, the missing ones are the "Baltimore and Orlando" footer and header lines.
- **Homepage Featured Projects.** (Four since December 26, listed at the top.) Six projects with no filter tabs, as on the Squarespace site: Maryland Excels - Moms at the Playground, AACPD Recruitment, Infinite Legacy - Chelsea, I Like Me, the Cuba Field Course and the Packard Center (Joshua, 2026-10-20). The live homepage shows eight plus the reel behind its filters. Every project is still on Portfolio and the service pages.
- **Portfolio.** (The write-ups are back since December 26, listed at the top.) The four long Featured write-ups on live were replaced by the same six tiles as the homepage (Victor, 2026-11-02). Each of the six now has one or two sentences under it saying what the project is, who it was for and what it was used for, so the page keeps its client names and project types. It has 637 words against the live baseline of 917.
- **Five videos removed from the site (Victor, confirmed by Joshua, 2026-11-02).** Johns Hopkins AAP 2018 Residency, Precious Layne, Mike Odom, CDSPG Building Friendships and FIVES Heart & Thunder are off Portfolio and the service pages. None of them was in the structured-data video list, so that list is unchanged.
- **Homepage services.** The sentence "From initial concept to final delivery, we handle every aspect of your video production with expertise built since 2012." is cut (Victor, 2026-10-15). The H2 "Full-Service Production" stays. Three of the four service descriptions change by a few words so they carry the page's phrases ("TV commercials, PSAs, and social media ads", "Corporate videos for recruitment, training, testimonials, and internal communications", "Video editing, color grading, and VFX"). The About paragraph now says "a video production company".
- **Footer line.** "Creative Production & Post" on every page (question 4 at the top).
- **Removed site-wide.** Orlando outside its own page and the footer link, the stats row (100+ clients, 1.8M+ video views, 6 feature films) and the feature-film counts.
- **Added.** The client logo wall, a client testimonial on Commercial, Corporate, Film and About (verbatim from the homepage), and the phone number in every closing section, where CallRail can swap it.
- **Video links.** Each video still is a normal link to the video on Vimeo or YouTube (`vimeo.com/ID`, `youtu.be/ID`), as on the live service pages, so crawlers can follow them. A click plays the video in the page.
- **Privacy policy.** The live text, with two changes: "contact form" reads "contact forms" (there are two now), and the sentence about embedded video says the homepage and the Commercial, Corporate and Film pages load a muted background video when the page opens (the live policy says video companies receive data only when a visitor plays a video, which was already not true of the homepage). The "Last updated" date changes.

## How the pages are built

The live pages are a JavaScript app. Before the script runs, crawlers see a separate, simpler copy of each page. On the homepage, for example, that copy has an "Award-Winning Video Production Company" heading and a "Featured Clients" paragraph. The new pages are plain HTML, so every crawler sees the same text visitors see, and the simpler copy goes away.

The new homepage meta description starts with "Award-winning video production in Baltimore." The full phrase "award-winning video production company" appears in the social description and structured data. The client names it listed are now the logo wall.

Speed. The pages no longer load the 195 KB app script or the Tailwind stylesheet. Stills come in three sizes so phones fetch small files (on a phone, Portfolio's pictures drop from about 2.3 MB to 0.7 MB and the homepage's from 2.0 MB to 0.8 MB), the logo wall is a quarter of its earlier weight, pictures below the first screen load only when they are near, and the banner reels pause when they are off screen.

## Structured data (JSON-LD)

On the nine main pages. Thank-you, privacy policy and 404 have none, as live.

- **Business.** Same name, Baltimore address, phone, email and founding year, and the same ID (`https://mindinmotion.tv/#organization`). The type is LocalBusiness and ProfessionalService. Changes from live:
  - The Kissimmee address and the 407 number are removed. The Orlando and Florida service areas move from the business entry to the Orlando page's own Service entry.
  - The opening hours and the Google Maps address of the listing are added (2026-12-24).
  - The map link and map coordinates move from the homepage's separate Baltimore location entry (`#baltimore`, now gone) into the business entry.
  - Both founders are listed with their IMDb pages, so the two IMDb links move from the business's `sameAs` to the founders. The five social profiles stay in `sameAs`, with the Google Maps listing added.
  - `image` is the share picture (`og-share.jpg`); on live it is the logo. `logo` is unchanged.
  - `telephone` is one number, not a list of two.
  - The business entry is the same on every page. On live, the service pages and Contact each give the business a page-specific description. That text now sits on each page's own entries (next two lines).
- **Each page.** A WebPage entry carrying the page's title and meta description. Every page except the homepage also has breadcrumbs, which exist only in the structured data and are not drawn on the page (question 5 at the top).
- **Service pages.** A Service entry with the service name, the page's meta description, the provider and the area served.
- **Contact.** FAQPage for the five questions. The text matches the page word for word.
- **Portfolio.** Keep the eight videos and their player URLs, including the unlisted Vimeo hash. Omit `contentUrl` because the old values were watch pages. [Google’s video guidance](https://developers.google.com/search/docs/appearance/structured-data/video) reserves that field for a direct media resource. The five Vimeo dates and durations match the providers. Three YouTube records were corrected using the public upload dates and runtimes.

| Video | Previous date and runtime | Corrected date and runtime |
|---|---|---|
| [Sydney B.](https://www.youtube.com/watch?v=MkNrUkNgVfA) | 2024-06-01, 4:00 | 2025-08-08, 3:36 |
| [Ashley and Dr. Reed](https://www.youtube.com/watch?v=dxUx8L3rQos) | 2024-06-01, 5:00 | 2025-10-29, 3:42 |
| [LUNG FORCE](https://www.youtube.com/watch?v=kaDZAOgjiR8) | 2025-01-01, 3:31 | 2025-11-10, 3:31 |

- **About.** Business, page and breadcrumb entries. The live About page has no structured data.

All of it parses as valid JSON and every ID reference resolves.

## Fonts

The new design uses Libre Franklin, served from mindinmotion.tv itself (`/fonts/libre-franklin-latin.woff2`, one 29 KB file for both weights), as the live site serves its own font. The pages make no request to Google Fonts, so the security policy keeps the live rule that fonts come only from the site, and the privacy policy needs no line about it. The font is open source (SIL Open Font License; the licence text is beside the file).

## What the launch build changes from the review copy

| | Review copy | Launch build |
|---|---|---|
| Search engines | `noindex, nofollow, noarchive` | `index, follow` (thank-you and 404: `noindex, nofollow`) |
| Tracking | None, so test visits stay out of the real data | Google tag, CallRail, Ads conversion |
| Links | `.html` files (GitHub Pages) | Clean addresses |
| Forms | Check the fields and say they didn't send | Plain Netlify forms posting to `/thank-you`. The review-only script block is left out of the shipped `site.js`. |
| Pictures | `../assets/img/` and `img/` | `/images/` |
| Extra files | None | `netlify.toml`, `_redirects`, `sitemap.xml`, `robots.txt`, `llms.txt`, `manifest.json`, `favicon.ico` |

The launch build is assembled in a temporary folder and checked there. If any page lacks the whole Google tag or the CallRail script, has the conversion where it shouldn't be, has a `.html` link, points at a picture that isn't there, has a form that doesn't post to `/thank-you`, or carries the wrong robots setting, the build stops and writes nothing.
