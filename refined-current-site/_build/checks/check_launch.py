#!/usr/bin/env python3
"""Checks of the launch build against the live site repo and the way the live site answers today.

Serve the launch build with netlify_sim.py first (a stand-in for Netlify that applies netlify.toml and _redirects):

    python3 refined-current-site/_build/checks/netlify_sim.py ../launch-build 8770 &
    python3 refined-current-site/_build/checks/check_launch.py ../launch-build ../mimwebsite http://127.0.0.1:8770

It compares head tags, tracking snippets and the contact form with the live pages, probes about sixty addresses
(pages, old Squarespace and Orlando addresses, .html and trailing-slash forms, files that must not be served),
and checks the pictures, sitemap, robots.txt, llms.txt and manifest. It contacts nothing but the local stand-in.
The stand-in imitates Netlify's trailing-slash redirect and form handling; the real thing still needs checking on
a Netlify preview (see LAUNCH.md)."""
import html, json, os, re, subprocess, sys
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit

LAUNCH, LIVE, BASE = sys.argv[1], sys.argv[2], sys.argv[3].rstrip('/')
if not re.fullmatch(r'http://127\.0\.0\.1:[0-9]+', BASE):
    sys.exit('Use http://127.0.0.1:PORT for the local simulator. This check includes a test POST.')
PAGES = ['index', 'commercial-video-production', 'corporate-video-production', 'film-production', 'post-production',
         'orlando-commercial-video-production', 'about', 'portfolio', 'contact', 'thank-you', 'privacy-policy', '404']
ORIGIN = 'https://mindinmotion.tv'
bad = []


def note(ok, msg):
    print(('  ok   ' if ok else '  FAIL ') + msg)
    if not ok:
        bad.append(msg)


def head(doc):
    h = doc.split('</head>')[0]
    g = lambda pat: (re.search(pat, h, re.S) or [None, None])[1]
    return dict(
        title=html.unescape(g(r'<title>(.*?)</title>') or ''),
        desc=html.unescape(g(r'<meta name="description" content="([^"]*)"') or ''),
        canonical=g(r'<link rel="canonical" href="([^"]*)"'),
        robots=g(r'<meta name="robots" content="([^"]*)"'),
        og_title=html.unescape(g(r'<meta property="og:title" content="([^"]*)"') or ''),
        og_desc=html.unescape(g(r'<meta property="og:description" content="([^"]*)"') or ''),
        og_url=g(r'<meta property="og:url" content="([^"]*)"'),
        og_image=g(r'<meta property="og:image" content="([^"]*)"'),
        twitter_image=g(r'<meta name="twitter:image" content="([^"]*)"'),
    )


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids[a['id']] += 1
        if tag == 'a' and 'href' in a:
            self.hrefs.append(a['href'] or '')


print('== head tags, launch vs live')
pages = {}
for p in PAGES:
    doc = open(f'{LAUNCH}/{p}.html').read()
    new = head(doc)
    old = head(open(f'{LIVE}/{p}.html').read())
    diffs = {k: (old[k], new[k]) for k in new if (old[k] or '') != (new[k] or '')}
    print(' ', p, '-', 'identical' if not diffs else '')
    for k, (o, n) in diffs.items():
        print(f'      {k}:\n         live:   {o}\n         launch: {n}')
    route = '/' if p == 'index' else '/' + p
    page = pages[route] = Links()
    page.feed(doc)
    note(new['canonical'] == (None if p == '404' else ORIGIN + route), f'{p}: production canonical')
    robots = 'noindex, nofollow' if p in ('thank-you', '404') else 'index, follow'
    note(new['robots'] == robots and 'data-review' not in doc, f'{p}: launch indexing and no demo flag')
    if p not in ('thank-you', 'privacy-policy', '404'):
        image = new['og_image'] or ''
        note(new['og_url'] == ORIGIN + route and image == new['twitter_image']
             and image.startswith(ORIGIN + '/images/') and os.path.isfile(LAUNCH + urlsplit(image).path),
             f'{p}: production social URL and shared image present')

print('== internal links and existing bookmarks')
for route, page in pages.items():
    duplicates = [key for key, count in page.ids.items() if count > 1]
    note(not duplicates, f'{route}: duplicate IDs {duplicates}')
    broken = []
    for href in page.hrefs:
        url = urlsplit(href)
        if (url.scheme or url.netloc) and url.netloc != 'mindinmotion.tv':
            continue
        target = pages.get(url.path or route)
        if not href or not target or (url.fragment and url.fragment not in target.ids):
            broken.append(href)
    note(not broken, f'{route}: broken internal links {broken}')
for route, anchors in [('/', ('work', 'about')), ('/portfolio', ('featured-projects', 'portfolio-grid'))]:
    for anchor in anchors:
        note(anchor in pages[route].ids, f'old bookmark {route}#{anchor} still resolves')
for f in ('fonts/libre-franklin-latin.woff2', 'fonts/OFL.txt'):
    note(os.path.isfile(f'{LAUNCH}/{f}'), f'self-hosted font and license: {f}')

print('== tracking snippets identical to live')
norm = lambda t: re.sub(r'\s+', ' ', t).strip()
live_idx = open(f'{LIVE}/index.html').read()
live_ty = open(f'{LIVE}/thank-you.html').read()
gtag_live = norm(re.search(r'<!-- Google tag.*?</script>\s*<script>.*?</script>', live_idx, re.S).group(0))
conv_live = norm(re.search(r'<!-- Event snippet.*?</script>', live_ty, re.S).group(0))
call_live = norm(re.search(r'<!-- CallRail.*?</script>', live_idx, re.S).group(0))
for p in PAGES:
    d = open(f'{LAUNCH}/{p}.html').read()
    hd = d.split('<meta charset')[0]
    note(gtag_live in norm(hd), f'{p}: Google tag block is first in <head> and matches live')
    note(norm(d).count(call_live) == 1 and norm(d).rstrip().endswith('</script> </body> </html>'), f'{p}: CallRail swap.js once, last thing in <body>')
    note((conv_live in norm(d)) == (p == 'thank-you'), f'{p}: Ads conversion {"present" if p == "thank-you" else "absent"}')
    if p == 'thank-you':
        note(norm(d).index(gtag_live) < norm(d).index(conv_live), 'thank-you: conversion comes after the Google tag')

print('== forms')


class Forms(HTMLParser):
    def __init__(self):
        super().__init__(); self.forms = []; self.cur = None; self.sel = None
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == 'form':
            self.cur = dict(attrs=a, fields=[]); self.forms.append(self.cur)
        elif self.cur is not None and tag in ('input', 'select', 'textarea') and a.get('name'):
            f = dict(name=a['name'], tag=tag, type=a.get('type', ''), value=a.get('value'), required='required' in a, options=[])
            self.cur['fields'].append(f)
            if tag == 'select': self.sel = f
        elif tag == 'option' and self.sel is not None:
            self.sel['options'].append(a.get('value'))
    def handle_endtag(self, tag):
        if tag == 'form': self.cur = None
        if tag == 'select': self.sel = None


def forms(path):
    f = Forms(); f.feed(open(path).read()); return f.forms

lf = forms(f'{LIVE}/contact.html')[0]
contact_forms = forms(f'{LAUNCH}/contact.html')
if not contact_forms:
    sys.exit('FAIL: the contact form is missing from contact.html')
nf = contact_forms[0]
for k in ('name', 'method', 'action', 'data-netlify', 'netlify-honeypot'):
    note(lf['attrs'].get(k) == nf['attrs'].get(k), f'contact form {k}: {nf["attrs"].get(k)!r} (live {lf["attrs"].get(k)!r})')
key = lambda f: (f['name'], f['tag'], f['type'] or ('text' if f['tag'] == 'input' else ''), f['required'], tuple(f['options']))
lset, nset = sorted(map(key, lf['fields'])), sorted(map(key, nf['fields']))
note(lset == nset, 'contact form: same field names, types, required flags and option values as live')
if lset != nset:
    for a in lset:
        if a not in nset: print('      live only  :', a)
    for a in nset:
        if a not in lset: print('      launch only:', a)
print('      field order live  :', [f['name'] for f in lf['fields']])
print('      field order launch:', [f['name'] for f in nf['fields']])
hf = forms(f'{LAUNCH}/index.html')
for name, found in [('contact-home', hf), ('contact', contact_forms)]:
    note(len(found) == 1, f'{name}: exactly one form on the page')
    for form in found:
        attrs = form['attrs']
        hidden = [f['value'] for f in form['fields'] if f['type'] == 'hidden' and f['name'] == 'form-name']
        note(attrs.get('name') == name and hidden == [name] and attrs.get('action') == '/thank-you'
             and attrs.get('method', '').upper() == 'POST' and attrs.get('data-netlify') == 'true',
             f'{name}: Netlify form posts to /thank-you with matching form-name')
js = open(f'{LAUNCH}/site.js').read()
note('data-review' not in js and 'review copy' not in js, 'site.js: the review-copy form block is not in the shipped script')
note(all(f'/site.js?v=' in open(f'{LAUNCH}/{p}.html').read() for p in PAGES), 'every page links the versioned site.js')
tels = set(re.findall(r'href="(tel:[^"]*)"', ''.join(open(f'{LAUNCH}/{p}.html').read() for p in PAGES)))
live_tels = set(re.findall(r'href="(tel:[^"]*)"', open(f'{LIVE}/contact.html').read())) - {'tel:4075848891'}
note(tels == live_tels, f'phone links are written as on live: {sorted(tels)} (live {sorted(live_tels)})')

print('== redirects and status codes (local Netlify stand-in), expected from live behaviour')


def get(path, method='GET'):
    r = subprocess.run(['curl', '-q', '--noproxy', '*', '--max-time', '5', '-sS', '-o', '/dev/null',
                        '-X', method, '-w', '%{http_code} %{redirect_url}', BASE + path],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'Local simulator request failed for {path}: {r.stderr.strip()}')
    code, _, loc = r.stdout.partition(' ')
    return int(code), loc.replace(BASE, '')

C = '/commercial-video-production'
O = '/orlando-commercial-video-production'
expect = {
    '/': (200, ''), '/about': (200, ''), '/portfolio': (200, ''), C: (200, ''), '/corporate-video-production': (200, ''),
    '/film-production': (200, ''), '/post-production': (200, ''), '/contact': (200, ''), '/thank-you': (200, ''),
    '/privacy-policy': (200, ''), '/nope-404-test': (404, ''), '/deep/er/nope': (404, ''),
    '/robots.txt': (200, ''), '/sitemap.xml': (200, ''), '/llms.txt': (200, ''), '/manifest.json': (200, ''),
    '/favicon.ico': (200, ''), '/images/og-share.jpg': (200, ''), '/images/mindinmotion-logo.png': (200, ''),
    '/index.html': (301, '/'), '/about.html': (301, '/about'), '/contact.html': (301, '/contact'),
    '/portfolio.html': (301, '/portfolio'), '/commercial-video-production.html': (301, C),
    '/corporate-video-production.html': (301, '/corporate-video-production'), '/film-production.html': (301, '/film-production'),
    '/post-production.html': (301, '/post-production'), '/privacy-policy.html': (301, '/privacy-policy'), '/thank-you.html': (301, '/thank-you'),
    O: (200, ''), O + '/': (301, O), O + '.html': (301, O),
    '/orlando': (301, O), '/orlando/': (301, O), '/orlando-video-production': (301, O), '/orlando-video-production/': (301, O),
    '/blog': (301, '/post-production'), '/blog/x': (301, '/post-production'),
    '/blog/how-to-start-up-your-own-post-production-companies': (301, '/post-production'),
    '/our-team': (301, '/about'), '/our-team/': (301, '/about'), '/commercial': (301, C), '/commercial/': (301, C),
    '/corporate': (301, '/corporate-video-production'), '/film': (301, '/film-production'), '/film/': (301, '/film-production'),
    '/nonprofit': (301, '/portfolio'), '/post-services': (301, '/post-production'), '/post-services/': (301, '/post-production'),
    '/about/': (301, '/about'), '/contact/': (301, '/contact'), '/portfolio/': (301, '/portfolio'),
    '/netlify.toml': (404, ''), '/_redirects': (404, ''), '/.launch-build': (404, ''), '/README.md': (404, ''), '/_build/build.py': (404, ''),
    '/site.css': (200, ''), '/site.js': (200, ''),
}
for path, want in expect.items():
    got = get(path)
    note(got == want, f'{path} -> {got[0]} {got[1]}' + ('' if got == want else f'   (wanted {want[0]} {want[1]})'))
note(get('/thank-you', 'POST')[0] == 200, 'POST /thank-you (what a form submission does) -> 200')

print('== every old live image address still answers')
live_imgs = set()
for root, _, files in os.walk(LIVE):
    if any(x in root for x in ('node_modules', '.git', '.netlify')): continue
    for f in files:
        if f.endswith(('.html', '.jsx', '.json', '.xml', '.txt')) and 'package' not in f:
            live_imgs |= set(re.findall(r'/?images/([A-Za-z0-9_.\-/]+\.(?:webp|png|jpe?g|svg|gif))', open(os.path.join(root, f), errors='ignore').read()))
missing = [i for i in sorted(live_imgs) if not os.path.isfile(f'{LAUNCH}/images/{i}')]
note(not missing, f'{len(live_imgs)} image paths referenced by the live site: {len(missing)} missing from the launch build {missing[:5]}')

print('== sitemap, robots, llms, manifest')
# The Orlando page stays, but there is no Florida office (Joshua, 2026-12-24).
FLORIDA_OFFICE = ('kissimmee', 'bonfire beach', '34746', '584-8891', '4075848891', 'baltimore and orlando', 'baltimore &amp; orlando', 'baltimore & orlando')
sm = open(f'{LAUNCH}/sitemap.xml').read()
locs = re.findall(r'<loc>(.*?)</loc>', sm)
live_locs = re.findall(r'<loc>(.*?)</loc>', open(f'{LIVE}/sitemap.xml').read())
note(locs == live_locs, f'sitemap: the live list, same order ({len(locs)} addresses)')
note(open(f'{LAUNCH}/robots.txt').read() == open(f'{LIVE}/robots.txt').read(), 'robots.txt identical to live')
for f in ('llms.txt', 'manifest.json', 'sitemap.xml', '_redirects', 'netlify.toml'):
    t = open(f'{LAUNCH}/{f}').read().lower()
    left = [w for w in FLORIDA_OFFICE + ('case stud',) if w in t]
    note(not left, f'{f}: no Florida office or "case study" {left}')
json.load(open(f'{LAUNCH}/manifest.json'))
for p in PAGES:
    t = open(f'{LAUNCH}/{p}.html').read()
    vis = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', t, flags=re.S).lower()
    left = [w for w in FLORIDA_OFFICE if w in t.lower()] + [w for w in ('case stud',) if w in vis]
    note(not left, f'{p}: no Florida office or "case study" {left}')
    page_links = re.findall(r'<a [^>]*href="' + O + '"', t)
    note(len(page_links) == 1 and page_links[0] in t.split('<footer', 1)[1], f'{p}: the Orlando page is linked once, from the footer')
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        json.loads(m)

print('\nRESULT:', 'all checks passed' if not bad else f'{len(bad)} FAILED')
for b in bad:
    print('  -', b)
sys.exit(1 if bad else 0)
