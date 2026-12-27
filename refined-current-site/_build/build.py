#!/usr/bin/env python3
"""Build the refined current site into refined-current-site/.

The layout follows the current mindinmotion.tv site (and the old Squarespace one): a normal top menu,
a reel hero, client logos, a work grid, services, a behind-the-scenes slideshow, testimonials and a
contact close. The look is concept D's monochrome. The copy and the work list come from concept D's
build (concept-d-title-sequence/site/_build/build.py), which went through Joshua's copy passes; every
change on top of that is logged in COPY-REVIEW.md.

No framework: this script writes plain HTML that uses site.css and site.js.

    python3 refined-current-site/_build/build.py                      the review copy, into refined-current-site/
    python3 refined-current-site/_build/build.py --launch DIR         the real site, into DIR (see LAUNCH.md)

The review copy is hidden from search engines, has no tracking, links to .html files and its forms don't send.
The launch build is the same pages with the live site's settings: index/follow, the Google tag and CallRail,
clean addresses, /images/ paths, working Netlify forms, plus netlify.toml, _redirects, sitemap.xml, robots.txt,
llms.txt, manifest.json and favicon.ico. It must never be written inside this repo: the repo is public and is
served by GitHub Pages, and tracking tags there would put review visits into the real Analytics data.
"""
import argparse
import datetime
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent           # refined-current-site/: site.css, site.js, img/ and, for the review copy, the pages

_ap = argparse.ArgumentParser(description='Build the refined MindInMotion site.')
_ap.add_argument('--launch', metavar='DIR', help='write the launch build (tracking on, clean addresses) into DIR')
_ap.add_argument('--live-repo', metavar='DIR', help='the mimwebsite checkout to take favicon.ico and the existing '
                 '/images/ files from (default: ../mimwebsite beside this repo)')
ARGS = _ap.parse_args()
LAUNCH = bool(ARGS.launch)
DEST = Path(ARGS.launch).resolve() if LAUNCH else OUT      # where the pages go
TODAY = datetime.date.today()
# Cache-busting: GitHub Pages lets browsers keep site.css and site.js for ten minutes, so a fresh page could run
# with the old stylesheet or script. The version is a hash of the file, so it only changes when the file does.
ASSET_V = {f: __import__('hashlib').md5((OUT / f).read_bytes()).hexdigest()[:8] for f in ('site.css', 'site.js')}
REPO = OUT.parent
LIVE_REPO = Path(ARGS.live_repo).resolve() if ARGS.live_repo else REPO.parent / 'mimwebsite'
if LAUNCH:
    if DEST == REPO or REPO in DEST.parents:
        sys.exit('The launch build carries the tracking tags and must not be written inside the public mim-concepts repo.')
    for _r in (REPO, LIVE_REPO):
        if DEST == _r or _r in DEST.parents or DEST in _r.parents:
            sys.exit('Choose a folder of its own for the launch build, not %s or a folder around or inside a repo.' % DEST)
    if DEST.exists() and not DEST.is_dir():
        sys.exit('%s is a file. Give --launch a folder.' % DEST)
ASSETS = REPO / 'assets' / 'img'
A = '../assets/img/'          # shared images, relative to the built pages
L = 'img/'                    # images that only this site uses
LIVE = 'https://mindinmotion.tv'
DEMO = 'https://mim18-code.github.io/mim-concepts-4269e142/refined-current-site'
e = html.escape

SERVICES = [
    ('commercial-video-production', 'Commercial'),
    ('corporate-video-production', 'Corporate'),
    ('film-production', 'Film'),
    ('post-production', 'Post-Production'),
]
SERVICE_SLUGS = [s for s, _ in SERVICES]
# A plain page kept at its live address for the searches it already ranks for. Linked only from the footer
# (Joshua, 2026-12-24), under the address rather than in Services (Victor, 2026-12-26). There is no Florida office: no Kissimmee address and no 407 number anywhere.
ORLANDO = 'orlando-commercial-video-production'


# ---------------------------------------------------------------- images
_dims = {}


def dims(src):
    """Width and height of an image we reference, read from disk."""
    if src in _dims:
        return _dims[src]
    if src.startswith(A):
        p = ASSETS / src[len(A):]
    elif src.startswith(L):
        p = OUT / src
    else:
        return (1280, 720)
    with Image.open(p) as im:
        _dims[src] = im.size
    return _dims[src]


# Stills are stored 1200 to 2500 pixels wide and shown 170 to 640 wide, so each one also gets smaller copies in
# img/t/ and the browser picks the one that fits. "sizes" says how wide the picture is drawn at each window width.
SIZES = {
    'tile': '(min-width: 1440px) 636px, (min-width: 621px) 46vw, calc(100vw - 40px)',    # work grids: two a row, one on phones
    'pair': '(min-width: 1440px) 636px, 46vw',                                           # Film page: two a row at every width
    'third': '(min-width: 1440px) 405px, (min-width: 621px) 30vw, 46vw',                 # film rows of three, two on phones
    'half': '(min-width: 1440px) 636px, (min-width: 901px) 46vw, calc(100vw - 40px)',    # a picture beside text
    # a picture beside text that is stretched to the text's height and cropped, so it is drawn wider than its column
    'tall': '(min-width: 1440px) 940px, (min-width: 901px) 92vw, calc(100vw - 40px)',
}


_variant_of = {}


def variants(src, widths=(640, 960, 1280), keep=False):
    """Smaller WebP copies of a local image, made once in img/t/. Returns [(path, width), ...], smallest first.
    The original is added at the end when it is no wider than the largest copy asked for, or when keep is set."""
    if not (src.startswith(A) or src.startswith(L)):
        return []
    if re.search(r'\s', src):
        sys.exit('Picture names must not contain spaces: %r' % src)
    w0, h0 = dims(src)
    path = ASSETS / src[len(A):] if src.startswith(A) else OUT / src
    rel = (src[len(A):] if src.startswith(A) else src[len(L):]).rsplit('.', 1)[0]
    if _variant_of.setdefault(rel, src) != src:
        sys.exit('%s and %s would share the same smaller copies in img/t/. Rename one.' % (_variant_of[rel], src))
    out = []
    for w in widths:
        if w >= w0:
            continue
        dest = OUT / 'img' / 't' / ('%s-%d.webp' % (rel, w))
        if not dest.exists():        # delete a copy to have it made again
            dest.parent.mkdir(parents=True, exist_ok=True)
            with Image.open(path) as im:
                im.convert('RGB').resize((w, round(h0 * w / w0)), Image.LANCZOS).save(dest, 'WEBP', quality=78, method=6)
        out.append(('%st/%s-%d.webp' % (L, rel, w), w))
    if out and (keep or w0 <= widths[-1]):
        out.append((src, w0))
    return out


def srcset(vs):
    return ', '.join('%s %dw' % (e(u), w) for u, w in vs)


def img(src, alt, cls='', lazy=True, pos=None, sizes=None, extra=''):
    w, h = dims(src)
    a = ['src="%s"' % e(src), 'width="%d"' % w, 'height="%d"' % h, 'alt="%s"' % e(alt)]
    vs = variants(src) if sizes else []
    if vs:
        # the plain src is the 960 copy (or the largest there is), for anything that doesn't read srcset
        a[0] = 'src="%s"' % e(([u for u, vw in vs if vw == 960] or [vs[-1][0]])[0])
        a.insert(1, 'srcset="%s" sizes="%s"' % (srcset(vs), SIZES[sizes]))
    if lazy:
        a.append('loading="lazy" decoding="async"')
    if cls:
        a.append('class="%s"' % cls)
    if pos:
        a.append('style="object-position:%s"' % pos)
    if extra:
        a.append(extra)
    return '<img %s>' % ' '.join(a)


def yt_thumb(vid):
    """A local copy of a YouTube thumbnail if we have one, otherwise YouTube's own (as the live site does)."""
    for ext in ('jpg', 'webp'):
        if (OUT / 'img' / 'thumbs' / ('%s.%s' % (vid, ext))).exists():
            return '%sthumbs/%s.%s' % (L, vid, ext)
    return 'https://img.youtube.com/vi/%s/maxresdefault.jpg' % vid


# ---------------------------------------------------------------- client logos (no links)
# Each logo is turned into a one-color white version so the row reads as one set. Files Joshua's Mac
# fetched from the organizations' own sites go in img/logos-src/ and are picked up when present.
BONE = (255, 255, 255)  # logo colour: plain white, same as the text
CLIENTS = [
    # (key, name, source file, mode, display height). Sources: ../assets/img/ for the logos the live site
    # already had; img/logos-src/ for ones fetched from each organization's own site (see SOURCES.md there).
    ('johns-hopkins', 'Johns Hopkins University', A + 'logo-johns-hopkins.png', 'sil', 36),
    ('usm', 'University System of Maryland', L + 'logos-src/usm.png', 'sil', 40),
    ('msde', 'Maryland State Department of Education', L + 'logos-src/msde.png', 'lum', 44),
    ('american-lung', 'American Lung Association', A + 'logo-american-lung.png', 'sil', 50),
    ('interpublic', 'Interpublic Group', A + 'logo-interpublic.png', 'sil', 28),
    ('aacpd', 'Anne Arundel County Police Department', A + 'logo-aacpd.png', 'badge', 68),
    ('infinite-legacy', 'Infinite Legacy', A + 'logo-infinite-legacy.png', 'sil', 54),
    ('packard', 'The Packard Center for ALS Research', A + 'logo-packard-center.png', 'sil', 60),
    ('pearlstone', 'Pearlstone', L + 'logos-src/pearlstone.png', 'sil', 50),
    ('rising-tide', 'Rising Tide Innovation Center', L + 'logos-src/rising-tide.png', 'sil', 46),
]


def make_logo(key, src, mode, height):
    """Write img/logos/<key>.png in bone, trimmed and scaled to twice the height it is shown at.
    Returns the path or None if the source is missing. Made once: delete the file to have it made again."""
    p = ASSETS / src[len(A):] if src.startswith(A) else OUT / src
    if not p.exists():
        return None
    out = OUT / 'img' / 'logos' / ('%s.png' % key)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        return L + 'logos/%s.png' % key
    im = Image.open(p).convert('RGBA')
    px = im.load()
    W, H = im.size
    res = Image.new('RGBA', (W, H), BONE + (0,))
    rp = res.load()
    if mode == 'badge':
        # a round seal on a white ground: keep only the disc, and draw its light parts in bone
        # so the dark ring falls away into the page and the lettering and badge stay readable
        ground = Image.new('L', (W, H), 0)
        gp = ground.load()
        for y in range(H):
            for x in range(W):
                rr, gg, bb, aa = px[x, y]
                if not (rr > 240 and gg > 240 and bb > 240):
                    gp[x, y] = 255
        x0, y0, x1, y1 = ground.getbbox()
        cx, cy, r = (x0 + x1) / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) / 2 - 1
    for y in range(H):
        for x in range(W):
            rr, gg, bb, aa = px[x, y]
            lum = (0.2126 * rr + 0.7152 * gg + 0.0722 * bb) / 255
            if mode == 'sil':
                rp[x, y] = BONE + (aa,)
            elif mode == 'lum':
                rp[x, y] = BONE + (int(aa * min(1.0, (1 - lum) * 1.7)),)
            else:
                if (x - cx) ** 2 + (y - cy) ** 2 > r * r:
                    continue
                rp[x, y] = BONE + (int(255 * min(1.0, max(0.0, (lum - 0.12) / 0.75)) ** 1.1),)
    bbox = res.getbbox()
    if bbox:
        res = res.crop(bbox)
    if res.height > height * 2:      # the sources run to 2300 pixels wide; the wall shows them 28 to 68 pixels high
        res = res.resize((round(res.width * height * 2 / res.height), height * 2), Image.LANCZOS)
    res.save(out, optimize=True)
    return L + 'logos/%s.png' % key


def logo_row():
    items = []
    for key, name, src, mode, h in CLIENTS:
        path = make_logo(key, src, mode, h)
        if path:
            items.append('<li style="--lh:%dpx">%s</li>' % (h, img(path, name)))
        else:
            items.append('<li><span class="word">%s</span></li>' % e(name))
    return '''
  <section class="clients" aria-labelledby="h-clients">
    <div class="wrap">
      <h2 id="h-clients" class="clients-h">Trusted by industry leaders</h2>
      <ul class="logo-row">
        %s
      </ul>
    </div>
  </section>''' % '\n        '.join(items)


# ---------------------------------------------------------------- the work
# Titles, credit lines, stills and video IDs as on the live portfolio (via concept D's build).
DIR = 'Directors: Joshua Land & Victor Fink'
MSDE = 'Client: Maryland State Department of Education'
JHAAP = 'Client: Johns Hopkins Advanced Academic Programs'
ALA = 'Client: American Lung Association'
W = {
    'reel': dict(cats='', label='Reel', title='Demo Reel', cr='MindInMotion', img=L + 'thumbs/reel-stage-lights.webp', play='vimeo:851026180', alt='A woman in a long dark gown seen from behind, facing stage lights through haze.'),
    'playground': dict(cats='commercial nonprofit', label='Commercial', title='Maryland Excels - Moms at the Playground', cr=DIR + ', DP: John Grove', img=A + 'Screen-Shot-2022-06-24-at-5.18.24-PM.webp', play='vimeo:723874620', alt='A girl in a yellow dress runs past two mothers sitting on a playground bench.'),
    'goodmom': dict(cats='commercial nonprofit', label='Commercial', title='Good Mom MD Excels TV PSA', cr=DIR + ', DP: Alex Guckert', img=A + 'Screen-Shot-2022-06-24-at-6.14.31-PM-2.webp', play='vimeo:794207449', alt='A woman stands in a dark bathroom at night, lit by cold blue light.'),
    'ghost': dict(cats='music', label='Music video', title='Juliet Lloyd - Ghost Light', cr=DIR + ', DP: Ryan Celli', img=A + 'ghost-light-thumbnail.webp', play='youtube:lxHxaH-awBM', alt='A singer at a grand piano in gold stage light and haze.'),
    'cyw': dict(cats='music', label='Music video', title='Juliet Lloyd - Call Your Wife', cr=DIR, img=A + 'call-your-wife-masks.webp', play='vimeo:1019535308', alt='A singer at a vintage microphone between two men in white masks, red-lit fog behind.'),
    'joe': dict(cats='nonprofit corporate', label='Nonprofit', title='Infinite Legacy - Joe', cr='Client: Infinite Legacy', img=A + 'Joe-ILF.webp', pos='40% 32%', play='vimeo:836987067', alt='A man in silhouette against an evening sky, his head resting in his hand.'),
    'checklist': dict(cats='commercial nonprofit', label='Commercial', title='Maryland Excels - Checklist Moments', cr=MSDE, img=A + 'vimeo-1784674291.webp', play='vimeo:904194910', alt="A small child with curly hair holds a parent's hand."),
    'eng': dict(cats='corporate', label='Corporate', title='Johns Hopkins Master of Science in Engineering Management', cr='Client: Johns Hopkins', img=A + 'eng-lab.webp', play='vimeo:953655351', alt='A man in blue gloves shows a 3D-printed part to a student beside an orange 3D-printer cover.'),
    'illegal': dict(cats='commercial nonprofit', label='Commercial', title='Maryland State Department of Education - Illegal Childcare', cr=DIR + ', DP: Alex Guckert', img=A + 'Screenshot-2024-01-18-at-2.33.57-PM.webp', play='vimeo:794249489', alt='A couple sits on a living room couch, one of them working on a laptop.'),
    'cuba': dict(cats='corporate', label='Corporate', title='Cuba, The Field Course Experience', cr=JHAAP, img=A + 'child-horse-cuba.webp', play='vimeo:376001457', alt='A boy in a yellow shirt sits on a horse beside a thatched hut under a storm sky.'),
    'pearlstone': dict(cats='nonprofit corporate', label='Nonprofit', title='Pearlstone', cr='Client: Pearlstone', img=A + 'vimeo-1458914655.webp', play='vimeo:724562331', alt='Kids in life jackets wave from a canoe on a lake.'),
    'cdspg': dict(cats='nonprofit', label='Nonprofit', title='Chesapeake Down Syndrome Parent Group - Building Friendships', cr='Client: Chesapeake Down Syndrome Parent Group', img=A + 'cdspg-building-friendships.webp', play='youtube:G42RJGRNlGY', alt='Two boys hug on a front lawn. One wears glasses and a red sweater.'),
    'residency': dict(cats='corporate', label='Corporate', title='Johns Hopkins AAP Teaching Writing - 2018 Residency', cr=JHAAP, img=A + 'residency.webp', play='youtube:gSCIClcxpMw', alt='A woman looks up in a wood-paneled library.'),
    'layne': dict(cats='corporate', label='Corporate', title='Johns Hopkins AAP Teaching Writing - Precious Layne', cr=JHAAP, img=A + 'precious-layne.webp', play='youtube:juCJhFbIsXs', alt='A young woman with braids smiles during an interview in a classroom.'),
    'packard': dict(cats='nonprofit corporate', label='Nonprofit', title='The Packard Center for ALS Research', cr='Client: The Packard Center', img=A + 'Screen-Shot-2019-12-09-at-2.15.52-PM-2-1.webp', play='vimeo:378347545?h=65f9bfe1c5', alt='Researchers at laptops in a meeting room, shot with shallow focus.'),
    'sydney': dict(cats='nonprofit corporate', label='Nonprofit', title='Sydney B. - Biomarker Testing Story', cr=ALA, yt='MkNrUkNgVfA', play='youtube:MkNrUkNgVfA', alt='A smiling couple lying on a beach towel, looking up at the camera.'),
    'ashley': dict(cats='nonprofit corporate', label='Nonprofit', title='Ashley & Dr. Reed - Patient-Provider Story', cr=ALA, img=A + 'ala-ashley-dr-reed.webp', pos='50% 22%', play='youtube:dxUx8L3rQos', alt='Dr. Reed and Ashley talk across a small round table in his office.'),
    'lungforce': dict(cats='nonprofit', label='Nonprofit', title='LUNG FORCE Advocacy Day 2025', cr=ALA, img=L + 'thumbs/lung-force-interview.webp', play='youtube:kaDZAOgjiR8', alt='A man in a teal sweater vest speaks to the camera in front of a wall lit blue.'),
    'ape': dict(cats='film', label='Feature film', title='Ape Canyon (feature film, 2021)', cr='Directors: Joshua Land & Victor Fink', img=A + 'ape-canyon.webp', link='https://www.amazon.com/gp/video/detail/B091SXZYT8', alt='Two young people lie in tall grass, alarmed.'),
    'quality': dict(cats='commercial nonprofit corporate', label='Commercial', title='Because Quality Matters', cr=MSDE, img=A + 'checklist.webp', pos='50% 38%', play='vimeo:1021087594?h=2c0add4aa6', alt='Preschoolers laugh and shape clay at a classroom table.'),
    'aacpd': dict(cats='commercial', label='Commercial', title='AACPD Recruitment', cr=DIR + ', DP: Alex Guckert', img=A + 'Screen-Shot-2022-06-24-at-5.40.56-PM.webp', play='vimeo:723880294', alt='A young woman at night, rim-lit, with red and blue police lights blurred behind her.'),
    'farmhouse': dict(cats='film', label='Short film', title='The Farmhouse (short film, 2023)', cr=DIR, img=A + 'farmhouse-thumbnail.webp', play='youtube:8oQABz68coc', alt='A young woman with a smear of blood on her cheek looks past an older man in a hat.'),
    'chelsea': dict(cats='nonprofit corporate', label='Nonprofit', title='Infinite Legacy - Chelsea', cr='Client: Infinite Legacy', img=A + 'chelsea-ilf.webp', pos='50% 24%', play='vimeo:836990393', alt='A mother holds her baby close, cheek to cheek, in warm light.'),
    'wouldnt': dict(cats='commercial nonprofit', label='Commercial', title="Maryland State Department of Education - You Wouldn't", cr=MSDE, img=A + 'Screen-Shot-2023-01-30-at-2.23.33-PM.webp', play='vimeo:794227360', alt="Seen from inside a patient's mouth: a man in a surgical mask and magnifying loupes raises a drill."),
    'finding': dict(cats='commercial nonprofit corporate', label='Commercial', title='Maryland Excels - Finding Childcare', cr=DIR + ', DP: Alex Guckert', img=L + 'thumbs/finding-childcare.webp', play='vimeo:723892095?h=bef550ce0c', alt='A woman in a black blazer speaks to the camera against a white background.'),
    'wellpoint': dict(cats='commercial', label='Commercial', title='WellPoint', cr='Client: Interpublic', img=A + 'Screen-Shot-2022-10-19-at-3.10.25-PM.webp', play='vimeo:762000615', alt='A mother and daughter read together on a bedroom floor.'),
    'ilikeme': dict(cats='film', label='Feature film', title='I Like Me (feature film, 2018)', cr='Director: Joshua Land', img=A + 'i-like-me.webp', play='youtube:RB5mmpYvsdo', alt='Two women laugh on the grass on a summer day.'),
    'hiking': dict(cats='film', label='Short film', title="Don't Go Hiking (short film, 2019)", cr=DIR, img=A + 'Screen-Shot-2022-06-24-at-6.17.35-PM-2.webp', play='vimeo:567645681', alt='A frightened young man in a backpack peers through autumn brush.'),
    'odom': dict(cats='corporate', label='Corporate', title='Teaching Writing Profile - Mike Odom', cr=JHAAP, img=A + 'mike-odom.webp', play='youtube:FTm7CsQ0ug0', alt='A man in glasses looks off camera, trees soft behind him.'),
    'tidewater': dict(cats='corporate', label='Corporate', title='Tidewater Direct', cr='Client: Tidewater Direct', img=A + 'Screenshot-2024-09-10-at-2.02.32-PM.webp', play='vimeo:967087552', alt='The Tidewater Direct warehouse, a blue building across a green lawn.'),
    'badwitch': dict(cats='film', label='Feature film', title='Bad Witch (feature film, 2021)', cr='Directors: Joshua Land & Victor Fink', img=A + 'bad-witch.webp', play='youtube:ecRv4nLSXaE', alt='A young man at dusk, lit by hard orange light against a dark forest.'),
    'lotus': dict(cats='film', label='Feature film', title='Lotus Eyes (feature film, 2016)', cr='Director: Joshua Land', img=A + 'lotus-eyes.webp', play='youtube:D4CIiTOL16c', alt='A woman and a boy at a window in soft side light.'),
    'incubation': dict(cats='film', label='Feature film', title='Incubation (teaser)', cr='Directors: Joshua Land & Victor Fink', img=A + 'incubation-teaser.webp', play='youtube:nHacNsApMkU', alt='A frame from the teaser for Incubation.'),
    'lovers': dict(cats='music', label='Music video', title='FIVES - Lovers in Lullaby', cr='Production/Post: MindInMotion', img=A + 'fives-lovers.webp', play='youtube:95TjgxYdpVo', alt='Two women at a lit makeup mirror, one in a red dress.'),
    'thunder': dict(cats='music', label='Music video', title='FIVES - Heart & Thunder', cr='Client: FIVES', img=L + 'fives-heart-thunder-169.webp', play='youtube:R_O5CnzEmoY', alt='A drummer and a singer in blue light against a red wall.'),
    'risingtide': dict(cats='corporate', label='Corporate', title='Rising Tide Innovation Center, St. Petersburg, FL', cr='Client: Rising Tide Innovation Center', img=A + 'rising-tide-tile.webp', play='vimeo:436161742', alt='A bright open office with a wave mural, a long wood table and lounge seating.'),
    'bennetts': dict(cats='commercial', label='Commercial', title="Bennett's Curse St. Patrick's Day", cr="Client: Bennett's Curse", img=L + 'bennetts-curse-st-patricks-day.webp', play='vimeo:1019980973?h=63b47d2669', alt='A rotting, green-lit zombie face in close-up.'),
}

TRI = '<svg class="tri" viewBox="0 0 10 12" aria-hidden="true"><path d="M0 0v12l10-6z"/></svg>'


def play_attrs(w):
    if w.get('link'):
        return None
    kind, ref = w['play'].split(':', 1)
    return 'data-%s="%s" data-title="%s"' % (kind, e(ref), e(w['title']))


def video_url(play):
    """The video's own page, as the live site links it: vimeo.com/ID (ID/HASH when unlisted) or youtu.be/ID."""
    kind, ref = play.split(':', 1)
    if kind == 'vimeo':
        vid, _, h = ref.partition('?h=')
        return 'https://vimeo.com/%s%s' % (vid, '/' + h if h else '')
    return 'https://youtu.be/%s' % ref


def still(w):
    if w.get('img'):
        return w['img']
    if w.get('yt'):
        return yt_thumb(w['yt'])
    return None


def frame(w, cls='tile-frame', eager=False, sizes='tile'):
    """The clickable picture: opens the player, or the film's page on Prime Video.
    It is a real link to the video on Vimeo or YouTube, as on the live site, so search engines can follow it and it
    still works without JavaScript; site.js catches a plain click and plays the video in the page instead."""
    # The project's name comes first in the picture's description, for image search (the live site's alts name it too).
    # Screen readers hear the link's own label instead.
    pic = img(still(w), '%s. %s' % (w['title'], w['alt']), lazy=not eager, pos=w.get('pos'), sizes=sizes)
    if w.get('link'):
        return '<a class="%s" href="%s" target="_blank" rel="noopener" aria-label="%s on Prime Video (opens in a new tab)">%s<span class="cue cue-txt">Prime Video</span></a>' % (
            cls, e(w['link']), e(w['title']), pic)
    return '<a class="%s" href="%s" target="_blank" rel="noopener" %s aria-label="Play %s">%s<span class="cue" aria-hidden="true">%s</span></a>' % (
        cls, video_url(w['play']), play_attrs(w), e(w['title']), pic, TRI)


def credit(cr):
    """A credit line. Its parts ("Directors: ..., DP: ...") each stay on one line, so "DP:" never ends a line alone."""
    parts = cr.split(', ')
    if len(parts) < 2:
        return e(cr)
    return ', '.join('<span class="nw">%s</span>' % e(x) for x in parts)


def fill_grid(n):
    """Class and picture sizes for a group of n films, so no row ends in a gap: five run two then three, three run
    in one row. On phones both open with one full-width still, then pairs."""
    if n == 5:
        return ' g5', ['tile', 'pair'] + ['third'] * 3
    if n == 3:
        return ' g1x3', ['tile'] + ['third'] * 2
    return '', ['pair'] * n


def tile(key, all_set=None, meta=True, title=None, cr=None, sizes='tile', desc=None):
    w = dict(W[key], title=title) if title else W[key]
    if cr:
        w = dict(w, cr=cr)
    cats = w['cats']
    attrs = ' data-cats="%s"' % cats
    if all_set is not None:
        if key in all_set:
            attrs += ' data-all'
        else:
            attrs += ' hidden'
    m = '\n            <p class="meta">%s</p>' % credit(w['cr']) if meta else ''
    if desc:
        m += '\n            <p class="tile-d">%s</p>' % desc
    return '''
        <li class="tile"%s>
          %s
          <div class="tile-cap">
            <h3 class="tile-t">%s</h3>%s
          </div>
        </li>''' % (attrs, frame(w, sizes=sizes), e(w['title']), m)


def work_grid(keys, gid, all_keys=None, filters=None, cols='', foot=None, meta=True, titles=None, descs=None, sizes='tile'):
    """A grid of work. With filters, every tile is in the page and the buttons show and hide them."""
    bar = ''
    if filters:
        btns = ''.join('<button type="button" data-cat="%s" aria-pressed="%s">%s</button>' % (c, 'true' if c == 'all' else 'false', t)
                       for c, t in filters)
        bar = '<div class="filters ui" data-filters="%s" role="group" aria-label="Filter the work">%s</div><p class="vh filter-status" role="status"></p>' % (gid, btns)
    tiles = ''.join(tile(k, all_set=set(all_keys) if all_keys else None, meta=meta, title=(titles or {}).get(k), desc=(descs or {}).get(k), sizes=sizes) for k in keys)
    f = '<div class="grid-foot">%s</div>' % foot if foot else ''
    return '%s<ul class="grid%s" id="%s">%s\n      </ul>%s' % (bar, ' ' + cols if cols else '', gid, tiles, f)


# The live Commercial and Corporate pages caption their grids with these shorter names.
SVC_TITLES = {
    'goodmom': 'Maryland Excels: Good Mom TV PSA', 'wouldnt': "Maryland Excels: You Wouldn't PSA",
    'checklist': 'Maryland Excels: Checklist Moments', 'wellpoint': 'WellPoint commercial',
    'playground': 'Maryland Excels: Moms at the Playground', 'illegal': 'MSDE: Illegal Childcare PSA',
    'eng': 'Johns Hopkins Engineering Management', 'chelsea': 'Infinite Legacy: Chelsea',
    'quality': 'Maryland Excels: Because Quality Matters', 'finding': 'Maryland Excels: Finding Childcare',
    'cuba': 'Johns Hopkins: Cuba Field Course', 'joe': 'Infinite Legacy: Joe', 'risingtide': 'Rising Tide Innovation Center',
    'packard': 'Packard Center for ALS Research', 'cdspg': 'CDSPG: Building Friendships', 'residency': 'Johns Hopkins Residency',
    'odom': 'Johns Hopkins: Teaching Writing',
}
GRIDFOOT = '<p class="grid-cta">%s</p><a class="btn" href="contact.html">Tell Us About Your Project</a>'
FILTERS = [('all', 'All'), ('commercial', 'Commercial'), ('corporate', 'Corporate'), ('film', 'Film'), ('music', 'Music Video'), ('nonprofit', 'Nonprofit')]


# ---------------------------------------------------------------- shared pieces
# The Baltimore Google Business Profile, as the live site links it.
GOOGLE_PROFILE = 'https://g.page/r/Cebm122V_KOAEAE'
# Their free Mac apps for filmmakers, a separate site (Joshua, 2026-12-24).
SOFTWARE = 'https://mindinmotionsoftware.com/'
BUSINESS = {
    '@type': ['LocalBusiness', 'ProfessionalService'],
    '@id': LIVE + '/#organization',
    'name': 'MindInMotion',
    'url': LIVE + '/',
    'logo': LIVE + '/images/mindinmotion-logo.png',
    'image': LIVE + '/images/og-share.jpg',
    'description': 'Award-winning video production company creating commercials, corporate videos, and films.',
    'telephone': '+1-443-527-5181',
    'email': 'mindinmotionpro@gmail.com',
    'foundingDate': '2012',
    'founder': [{'@type': 'Person', 'name': 'Joshua Land', 'sameAs': 'https://www.imdb.com/name/nm4644677/'},
                {'@type': 'Person', 'name': 'Victor Fink', 'sameAs': 'https://www.imdb.com/name/nm5227903/'}],
    'address': {'@type': 'PostalAddress', 'streetAddress': '3617 Chestnut Ave', 'addressLocality': 'Baltimore',
                'addressRegion': 'MD', 'postalCode': '21211', 'addressCountry': 'US'},
    'geo': {'@type': 'GeoCoordinates', 'latitude': 39.3317084, 'longitude': -76.6293025},
    'areaServed': ['Baltimore', 'Maryland', 'Washington, DC', 'Mid-Atlantic'],
    'hasMap': GOOGLE_PROFILE,
    # As on the Google Business Profile. Change both together.
    'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'opens': '10:00', 'closes': '19:00',
                                   'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']}],
    'priceRange': '$$',
    'knowsAbout': ['Video Production', 'Commercial Production', 'Corporate Video', 'Film Production', 'Post-Production'],
    'sameAs': ['https://www.instagram.com/mindinmotionpro', 'https://vimeo.com/mindinmotionpro',
               'https://www.youtube.com/@mindinmotionpro', 'https://www.facebook.com/mindinmotionpro',
               'https://www.linkedin.com/company/mindinmotion',
               # the Baltimore profile on Google Maps: the same listing GOOGLE_PROFILE opens, by its permanent number
               'https://www.google.com/maps?cid=9269530176781805286'],
}
# Search metadata for the eight selected videos, verified against their providers.
PORTFOLIO_VIDEOS = json.loads((HERE / 'portfolio-videos.json').read_text())


def ld(page):
    slug = page['slug']
    url = LIVE + ('/' + slug if slug != 'index' else '/')
    graph = [BUSINESS,
             {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': page['title'],
              'description': page['desc'], 'about': {'@id': LIVE + '/#organization'}}]
    if page.get('crumbs'):
        linked = [(n, s) for n, s in page['crumbs'] if s is not None]
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': LIVE + ('/' + s if s else '/')}
            for i, (n, s) in enumerate(linked)]})
    if page.get('service'):
        graph.append({'@type': 'Service', 'name': page['service'], 'serviceType': page['service'], 'description': page['desc'],
                      'provider': {'@id': LIVE + '/#organization'}, 'areaServed': page.get('area', BUSINESS['areaServed']), 'url': url})
    if page.get('videos'):
        graph.append(page['videos'])
    if page.get('faq'):
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}}
            for q, a in page['faq']]})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, indent=1, ensure_ascii=False)


CHEV = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4"/></svg>'


def header(slug, over=False):
    def cur(s):
        return ' aria-current="page"' if s == slug else ''
    # A second click while drafting an inquiry must not reload the form.
    contact_href = '#h-page' if slug == 'contact' else 'contact.html'
    quote_href = '#h-form' if slug == 'contact' else 'contact.html'
    svc_cur = ' class="cur"' if slug in SERVICE_SLUGS else ''
    dd = ''.join('<li><a href="%s.html"%s>%s</a></li>' % (s, cur(s), t if t != 'Post-Production' else 'Post-Production') for s, t in SERVICES)
    msub = ''.join('<li class="sub"><a href="%s.html"%s>%s</a></li>' % (s, cur(s), t) for s, t in SERVICES)
    return f'''<header class="hdr{' over' if over else ''}">
  <div class="wrap">
    <a class="brand" href="index.html"{cur('index')}><img src="{A}mindinmotion-logo.png" width="30" height="30" alt="">MindInMotion</a>
    <nav aria-label="Main">
      <ul class="nav">
        <li><a href="portfolio.html"{cur('portfolio')}>Portfolio</a></li>
        <li{svc_cur}><button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-svc">Services {CHEV}</button>
          <ul class="dd-menu" id="dd-svc">{dd}</ul></li>
        <li><a href="about.html"{cur('about')}>About</a></li>
        <li><a href="{contact_href}"{cur('contact')}>Contact</a></li>
      </ul>
    </nav>
    <a class="hdr-tel" href="tel:4435275181">(443) 527-5181</a>
    <a class="btn" href="{quote_href}">Get a Quote</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav">Menu</button>
  </div>
</header>
<div class="mnav" id="mnav" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="mnav-top">
    <a class="brand" href="index.html"><img src="{A}mindinmotion-logo.png" width="30" height="30" alt="">MindInMotion</a>
    <button class="mnav-close" type="button">Close</button>
  </div>
  <ul>
    <li><a href="index.html"{cur('index')}>Home</a></li>
    <li><a href="portfolio.html"{cur('portfolio')}>Portfolio</a></li>
    <li class="mnav-label">Services</li>
    {msub}
    <li><a href="about.html"{cur('about')}>About</a></li>
    <li><a href="{contact_href}"{cur('contact')}>Contact</a></li>
  </ul>
  <div class="mnav-foot">
    <a class="btn btn-solid" href="{quote_href}">Get a Quote</a>
    <a class="tel" href="tel:4435275181">(443) 527-5181</a>
  </div>
</div>'''


FOOTER = f'''<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html"><img src="{A}mindinmotion-logo.png" width="30" height="30" alt="">MindInMotion</a>
        <p class="foot-tag">Creative Production &amp; Post</p>
      </div>
      <div>
        <p class="foot-h">Services</p>
        <ul>{''.join('<li><a href="%s.html">%s</a></li>' % (s, t) for s, t in SERVICES)}
          <li><a href="{SOFTWARE}" target="_blank" rel="noopener">Tools for Filmmakers</a></li></ul>
      </div>
      <div>
        <p class="foot-h">Contact</p>
        <address><a href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">3617 Chestnut Ave<br>Baltimore, MD 21211</a><br>
        <a href="tel:4435275181">(443) 527-5181</a><br>
        <a href="mailto:mindinmotionpro@gmail.com">mindinmotionpro@gmail.com</a></address>
        <p class="foot-area">We also work in <a href="{ORLANDO}.html">Orlando, Florida</a>.</p>
      </div>
      <div>
        <p class="foot-h">Follow</p>
        <ul>
          <li><a href="https://vimeo.com/mindinmotionpro" target="_blank" rel="noopener">Vimeo</a></li>
          <li><a href="https://www.youtube.com/@mindinmotionpro" target="_blank" rel="noopener">YouTube</a></li>
          <li><a href="https://www.instagram.com/mindinmotionpro" target="_blank" rel="noopener">Instagram</a></li>
          <li><a href="https://www.imdb.com/name/nm4644677/" target="_blank" rel="noopener">IMDb</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base">
      <p>&copy; {TODAY.year} MindInMotion. All rights reserved.</p>
      <p><a href="privacy-policy.html">Privacy</a></p>
    </div>
  </div>
</footer>'''

PLAYER = '''<dialog class="player" id="player" aria-labelledby="player-title">
  <div class="player-head"><p class="player-title ui" id="player-title" style="font-size:16px;letter-spacing:0;font-weight:700">Video</p><button class="player-close" type="button">Close</button></div>
  <div class="player-frame"></div>
</dialog>'''

# Libre Franklin. If fonts/libre-franklin-latin.woff2 is in this folder the pages use that copy (one file holds
# both weights), which is what the live site's security policy expects: it only allows fonts from mindinmotion.tv.
# Without the file the pages load the font from Google Fonts and the launch netlify.toml allows Google's two hosts.
FONT_FILE = 'fonts/libre-franklin-latin.woff2'
SELF_FONT = (OUT / FONT_FILE).exists()
if SELF_FONT:
    FONTS = ("<link rel=\"preload\" href=\"%s\" as=\"font\" type=\"font/woff2\" crossorigin>\n"
             "<style>@font-face{font-family:'Libre Franklin';font-style:normal;font-weight:400 700;font-display:swap;"
             "src:url(%s) format('woff2')}</style>") % (FONT_FILE, FONT_FILE)
else:
    FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;700&display=swap" rel="stylesheet">'''

# ---- tracking, launch build only. These are the live site's own snippets, character for character
# (mimwebsite/index.html and thank-you.html at 184e528). The review copy never carries them.
GTAG = '''  <!-- Google tag (GA4 and Google Ads) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-QKX4700C3T"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-QKX4700C3T');
    gtag('config', 'AW-11297450275');
  </script>'''
CONVERSION = '''  <!-- Event snippet for Thank You Page Load conversion -->
  <script>
    gtag('event', 'conversion', {'send_to': 'AW-11297450275/LgGdCP63vNwZEKPShYsq'});
  </script>'''
CALLRAIL = '''  <!-- CallRail Dynamic Number Insertion -->
  <script type="text/javascript" src="//cdn.callrail.com/companies/848705250/9fd1563eca623df3db7d/12/swap.js"></script>'''
# The live site's icon, manifest and llms.txt links.
ICONS = '''<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/images/mindinmotion-logo.png">
<link rel="icon" type="image/png" sizes="16x16" href="/images/mindinmotion-logo.png">
<link rel="apple-touch-icon" sizes="180x180" href="/images/mindinmotion-logo.png">
<link rel="manifest" href="/manifest.json">'''


def page_html(page, body):
    slug = page['slug']
    canon = LIVE + ('/' if slug == 'index' else '/' + slug)
    preload = ''
    if page.get('preload') and not page.get('preload_srcset'):
        vs = variants(page['preload'], widths=(960, 1440), keep=True)      # the same copies the banner <img> lists
        if vs:
            page = dict(page, preload_srcset=srcset(vs), preload_sizes=BANNER_SIZES[slug in SERVICE_SLUGS + [ORLANDO]])
    if page.get('preload'):
        preload = '<link rel="preload" as="image" href="%s"%s fetchpriority="high">\n' % (
            e(page['preload']), ' imagesrcset="%s" imagesizes="%s"' % (page['preload_srcset'], page.get('preload_sizes', '100vw')) if page.get('preload_srcset') else '')
    if LAUNCH:
        top = GTAG + '\n' + (CONVERSION + '\n' if page.get('conversion') else '')
        robots = '<meta name="robots" content="%s">' % page.get('robots', 'index, follow')
        icons = ICONS + ('\n<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM-readable info">' if slug == 'index' else '')
        tail = '\n' + CALLRAIL
    else:
        top = ''
        robots = ('<!-- Review copy: hidden from search engines and without tracking. build.py --launch writes the real pages. -->\n'
                  '<meta name="robots" content="noindex, nofollow, noarchive">')
        icons = '<link rel="icon" type="image/png" href="%smindinmotion-logo.png">' % A
        tail = ''
    extra = ''.join('<meta name="%s" content="%s">\n' % (k, e(page[k])) for k in ('keywords', 'author') if page.get(k))
    canon_tag = '<link rel="canonical" href="%s">\n' % canon if page.get('canonical', True) else ''
    social = ''
    if page.get('social', True):
        picture, width, height = LIVE + '/images/og-share.jpg', 1200, 630
        if slug in SERVICE_SLUGS:
            share = 'share/' + slug + '.jpg'
            width, height = dims(L + share)
            picture = (LIVE + '/images/' if LAUNCH else DEMO + '/img/') + share
        social = f'''<meta property="og:type" content="website">
<meta property="og:site_name" content="MindInMotion">
<meta property="og:title" content="{e(page.get('og_title', page['title']))}">
<meta property="og:description" content="{e(page.get('og_desc', page['desc']))}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{picture}">
<meta property="og:image:width" content="{width}">
<meta property="og:image:height" content="{height}">
<meta property="og:image:type" content="image/jpeg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page.get('og_title', page['title']))}">
<meta name="twitter:description" content="{e(page.get('og_desc', page['desc']))}">
<meta name="twitter:image" content="{picture}">
'''
    desc = '<meta name="description" content="%s">\n' % e(page['desc']) if page.get('desc') else ''
    hints = ''.join('<link rel="preconnect" href="%s">\n' % h for h in page.get('preconnect', []))
    ldjson = '<script type="application/ld+json">\n%s\n</script>\n' % ld(page) if page.get('ld', True) else ''
    return f'''<!doctype html>
<html lang="en"{'' if LAUNCH else ' data-review'}>
<head>
{top}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}
<title>{e(page['title'])}</title>
{desc}{extra}{canon_tag}{social}<meta name="theme-color" content="#000000">
{icons}
{FONTS}
{hints}{preload}<link rel="stylesheet" href="site.css?v={ASSET_V['site.css']}">
{ldjson}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(slug, over=(slug == 'index'))}
<main id="main">
{body}
</main>
{FOOTER}
{PLAYER}
{NEXT_PAGE}
<script src="site.js?v={ASSET_V['site.js']}"></script>{tail}
</body>
</html>
'''


# ---------------------------------------------------------------- building blocks
# Banner reels for the service pages (Victor, 2026-10-15: every service but Post; Joshua sent them 2026-10-20).
# A Vimeo ID or 'youtube:ID'; the banner plays it muted and looped behind the heading, as the homepage hero does.
SVC_REELS = {
    'commercial-video-production': 'youtube:byswLHwqo2M',
    'corporate-video-production': 'youtube:ybBa38EiM2Q',
    'film-production': 'youtube:M0txpVj2JoA',
}
# No running timecode anywhere: on the banners and then in the navigation bar it looked like a mistake (Joshua,
# 2026-10-20: "for now, that's just killing the timecode. Everywhere we put it looks stupid.")


# How wide a banner picture is drawn: it covers a box as wide as the window and up to a screen high, so at 16:9 it
# can be wider than the window. Service banners fit the width of the screen.
BANNER_SIZES = {True: '100vw', False: 'max(100vw, 178vh)'}


def phero(img_src, alt, h1, sub, ctas, crumbs=None, short=False, pos=None, bare=False, svc=False):
    """Inner-page hero. Breadcrumbs are not drawn; the page's crumbs still go out as BreadcrumbList JSON-LD.
    bare=True opens straight on the heading with no picture or buttons, as Squarespace's Portfolio and Contact did."""
    if bare:
        return f'''
  <section class="phero bare">
    <div class="wrap">
      <h1>{h1}</h1>
      <p class="lede">{sub}</p>
    </div>
  </section>'''
    b = ''.join('<a class="btn%s" href="%s"%s>%s</a>' % (' btn-solid' if solid else '', href, extra, t) for href, t, solid, extra in [
        (c[0], c[1], c[2], c[3] if len(c) > 3 else '') for c in ctas])
    svc = svc or (bool(crumbs) and len(crumbs) > 2 and crumbs[1][0] == 'Services')
    # Banner stills are 1920 to 2500 pixels wide; a phone, where the service banner is the plain 16:9 frame across
    # the screen, gets a 960 copy. The page's preload (page_html) names the same files so nothing is fetched twice.
    vs = variants(img_src, widths=(960, 1440), keep=True)
    pic = img(img_src, alt, lazy=False, pos=pos, extra='%sfetchpriority="high"' % (
        'srcset="%s" sizes="%s" ' % (srcset(vs), BANNER_SIZES[svc]) if vs else ''))
    reel = SVC_REELS.get(crumbs[-1][1]) if svc else None
    media = '<div class="hero-media" data-bg="%s">%s</div>' % (reel, pic) if reel else pic
    return f'''
  <section class="phero{' short' if short else ''}{' svc' if svc else ''}">
    {media}
    <div class="wrap">
      <h1>{h1}</h1>
      {'<p class="lede">%s</p>' % sub if sub else ''}
      <div class="btns">{b}</div>
    </div>
  </section>'''


def reel_btn(text='Watch Our Reel', solid=False):
    return '<a class="btn%s" href="https://vimeo.com/851026180" target="_blank" rel="noopener" data-vimeo="851026180" data-title="MindInMotion demo reel">%s</a>' % (' btn-solid' if solid else '', text)


def copy_split(h2, lede, paras, side, hid, alt=False, rev=False, under=''):
    if not h2:
        # Service-page intros: plain paragraphs in one column, read as running text (Victor, 2026-10-16:
        # the big first line beside smaller text "seems weird").
        ps = ''.join('<p>%s</p>' % p for p in ([lede] if lede else []) + paras)
        return f'''
  <section class="sec">
    <div class="wrap intro-text">
      <div class="prose">{ps}</div>
      <div class="intro-side">{side}</div>
    </div>
  </section>'''
    h = '<h2 id="%s" class="h2">%s</h2>' % (hid, h2) if h2 else ''
    ps = ''.join('<p>%s</p>' % p for p in paras)
    ld_ = '<p class="lede intro-lede">%s</p>' % lede if lede else ''
    return f'''
  <section class="sec"{' aria-labelledby="%s"' % hid if h2 else ''}>
    <div class="wrap split intro{' rev' if rev else ''}">
      <div>
        {h}
        {ld_}{under}
      </div>
      <div>
        <div class="prose">{ps}</div>
        <div class="intro-side">{side}</div>
      </div>
    </div>
  </section>'''


# The five apps' own icons, from the software site (MIM18-code/software, assets/), at 192px.
APPS = [('cold-open', 'Cold Open'), ('backlot', 'Backlot'), ('dumptruck', 'Dumptruck'), ('writers-block', 'Writers Block'), ('lacquer', 'Lacquer')]


def app_icons():
    return '\n        <ul class="apps">%s</ul>' % ''.join(
        '<li><img src="%sapps/%s.webp" width="192" height="192" alt="" loading="lazy" decoding="async"><span>%s</span></li>' % (L, k, n) for k, n in APPS)


def feature(w_key, client, title, sub=None, kind=None, desc=None, alt_override=None, body=None, deliv=None, eager=False):
    w = dict(W[w_key])
    if alt_override:
        w['alt'] = alt_override
    t = e(title) + (' &ndash; %s' % e(sub) if sub else '')
    k = '<p class="meta">%s</p>' % (kind or e(client)) if (kind or client) else ''
    dsc = '<p class="d">%s</p>' % desc if desc else ''
    bd = '<div class="prose">%s</div>' % ''.join('<p>%s</p>' % p for p in body) if body else ''
    dl = '<dl><dt>Deliverables</dt><dd>%s</dd></dl>' % deliv if deliv else ''
    return f'''
      <article class="feat">
        <div>{frame(w, eager=eager)}</div>
        <div class="feat-body">
          <h3>{t}</h3>
          {k}{dsc}{bd}{dl}
        </div>
      </article>'''


def feature_sec(h2, hid, items, alt=False, lede=None):
    ld_ = '<p class="lede">%s</p>' % lede if lede else ''
    return f'''
  <section class="sec{' alt' if alt else ''}" aria-labelledby="{hid}">
    <div class="wrap">
      <div class="sec-head{' solo' if not lede else ''}"><h2 id="{hid}" class="h2">{h2}</h2>{ld_}</div>
      {''.join(items)}
    </div>
  </section>'''


def quote_block(q, who, role, alt=False):
    return f'''
  <section class="sec{' alt' if alt else ''}" aria-label="What a client said">
    <div class="wrap">
      <figure class="quote solo">
        <blockquote><p>&ldquo;{q}&rdquo;</p></blockquote>
        <figcaption><b>{who}</b><span>{role}</span></figcaption>
      </figure>
    </div>
  </section>'''


TESTIMONIALS = [
    ('Not only are Josh and Victor an amazing creative team with a TON of knowledge on every facet of filmmaking, they&#39;re just great people.', 'Chris Perillo', 'Director'),
    ('MindInMotion are terrifically talented. Easy to work with. And really care about the quality of their work.', 'Matthew White', 'FIVES'),
    ('They go the extra mile to create the best content and offer helpful input on ways to create the most appealing video for our audience.', 'Patrick Moody', 'Director of Marketing, Johns Hopkins AAP'),
    ('Super professional, a lot of fun to work with and always on schedule. Would recommend them for virtually any project!', 'Nate Lanzino', 'Entrepreneur'),
]


# Newest Google reviews, word for word (Joshua picked them 2026-10-16; full text from Google Maps 2026-10-19).
NEW_REVIEWS = [
    # Victor, 2026-11-02: no "Google review" labels, Cara's title and organization, and every review about the same
    # length as the older quotes. Each is one or two whole sentences from the Google review, word for word.
    ("They make thoughtful recommendations and we can always count on them to provide the highest quality service.", 'Infinite Legacy', ''),
    ("Our organization has partnered with them on roughly 10 video projects over the past five to six years, and they have delivered exceptional work on every one.", 'Cara McCandless', 'Senior Marketing and Brand Manager, University System of Maryland'),
    ("Victor and the MindInMotion team are top notch. Not only are they technically gifted videographers, but they're also great communicators and project managers.", 'Gabe Medina', 'Schmidt Sciences'),
]


def quotes_sec(alt=False, hid='h-words', home=False):
    qs = ''.join('''
        <figure class="quote">
          <blockquote><p>&ldquo;%s&rdquo;</p></blockquote>
          <figcaption><b>%s</b>%s</figcaption>
        </figure>''' % (e(q), w, '<span>%s</span>' % r if r else '') for q, w, r in NEW_REVIEWS)
    # Keep the three newest reviews and the Johns Hopkins client on Home.
    selected = [t for t in TESTIMONIALS if t[1] == 'Patrick Moody'] if home else TESTIMONIALS
    qs += ''.join('''
        <figure class="quote">
          <blockquote><p>&ldquo;%s&rdquo;</p></blockquote>
          <figcaption><b>%s</b><span>%s</span></figcaption>
        </figure>''' % t for t in selected)
    return f'''
  <section class="sec{' alt' if alt else ''}" aria-labelledby="{hid}">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="{hid}" class="h2">What Our Clients Say</h2></div>
      <div class="quotes">{qs}
      </div>
    </div>
  </section>'''


PX = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='


# The slideshows crop to a wide frame, a little above the middle. These photos need another part of the picture kept,
# so that no head is cut off and the person stays in the shot.
BTS_POS = {'river-valley': '50% 100%', 'building-entrance': '50% 100%', 'teal-set': '50% 42%',
           'doctor-scene': '50% 0%', 'forest-camera': '50% 5%', 'woods-camera': '50% 5%',
           'incubation-interrogation': '50% 6%', 'incubation-bat-scene': '50% 12%',
           'incubation-between-takes': '50% 0%', 'incubation-camera-build': '50% 5%'}


def slideshow(hid, title, folder_or_list, intro=None, interval=3000):
    """Behind-the-scenes photos that advance on their own, edge to edge like the banners (Joshua, 2026-10-20). Pauses on hover, keyboard focus, when off screen,
    and for visitors who ask for reduced motion. The first two load when the slideshow is near, the rest one step ahead."""
    figs = []
    for k, (src, alt) in enumerate(folder_or_list):
        w, h = dims(src)
        pos = BTS_POS.get(src.rsplit('/', 1)[1][3:-5])
        pos = ' style="object-position:%s"' % pos if pos else ''
        # The photos are 2000 pixels wide and run edge to edge, so phones and small windows get a 960 or 1440 copy.
        vs = variants(src, widths=(960, 1440), keep=True)
        if k < 2:
            # in the page from the start, but fetched only when the slideshow is near (it sits far down every page)
            im = '<img src="%s"%s width="%d" height="%d" alt="%s"%s decoding="async" loading="lazy">' % (
                e(src), ' srcset="%s" sizes="100vw"' % srcset(vs) if vs else '', w, h, e(alt), pos)
        else:
            # the rest are fetched one step ahead by site.js; the 1-pixel placeholder keeps the markup valid
            im = '<img src="%s" data-src="%s"%s width="%d" height="%d" alt="%s"%s decoding="async" loading="lazy">' % (
                PX, e(src), ' data-srcset="%s" sizes="100vw"' % srcset(vs) if vs else '', w, h, e(alt), pos)
        cls = ' '.join(c for c in ('on' if k == 0 else '', 'tall' if h > w else '') if c)
        figs.append('<figure%s>%s</figure>' % (' class="%s"' % cls if cls else '', im))
    head = ''
    if title:
        it = '<p class="lede">%s</p>' % intro if intro else ''
        head = f'''
    <div class="wrap show-head">
      <div class="sec-head{' solo' if not intro else ''}" style="margin-bottom:0"><h2 id="{hid}" class="h2">{title}</h2>{it}</div>
    </div>'''
    return f'''
  <section aria-labelledby="{hid}" class="show-sec">{head}
    <div class="show" data-interval="{interval}" role="region" aria-roledescription="carousel" aria-label="{e(title or 'Behind the scenes')} photos">
      <div class="show-stage">
        {''.join(figs)}
      </div>
      <div class="show-bar">
        <div class="show-ctl">
          <button class="prev" type="button" aria-label="Previous photo"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M9 2L4 7l5 5"/></svg></button>
          <button class="next" type="button" aria-label="Next photo"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M5 2l5 5-5 5"/></svg></button>
        </div>
      </div>
    </div>
  </section>'''


def bts(folder, items):
    return [(A + 'bts/%s/%s' % (folder, f), alt) for f, alt in items]


BTS_COMMERCIAL = bts('commercial', [
    ('01-dolly-track.webp', 'Camera operator on dolly track filming alongside lighting setup outdoors'),
    ('02-living-room-crew.webp', 'Film crew shooting a family scene on a living room set'),
    ('03-living-room-monitor.webp', 'Monitor showing the family scene being filmed in a living room'),
    ('04-park-shoot.webp', 'Crew filming an actor in a park under tall trees'),
    ('05-park-boom.webp', 'Boom operator and camera operator filming an actor in a park'),
    ('06-assistant-director.webp', 'Assistant director with radio and clipboard on an outdoor set'),
    ('07-crew-monitor-outdoors.webp', 'Crew gathered around a camera monitor during an outdoor shoot'),
    ('08-building-entrance.webp', 'Crew filming a scene outside a glass office building'),
    ('09-doctor-scene.webp', 'Actor in a white coat on set between takes'),
    ('10-bedroom-monitor.webp', "Two crew members smiling behind a camera monitor in a child's bedroom"),
    ('11-couch-scene.webp', 'Actors reading papers on a couch during a scene'),
    ('12-laptop-scene.webp', 'Camera framing an actor with a laptop on a living room couch'),
    ('13-studio-officers.webp', 'Crew filming a uniformed officer on a dark studio set'),
    ('14-officer-smiling.webp', 'Smiling officer on a black studio set during a recruitment shoot'),
])
BTS_CORPORATE = bts('corporate', [
    ('01-studio-teleprompter.webp', 'Woman filmed in studio with lighting rig, teleprompter and monitors'),
    ('02-white-studio.webp', 'Wide view of a white studio set up for an interview'),
    ('03-monitor-interview.webp', 'Camera crew with a monitor showing a woman being interviewed'),
    ('04-narrow-room-interview.webp', 'Woman seated for an interview with camera and lights in a narrow room'),
    ('05-studio-interview.webp', 'Woman standing for interview shoot in front of green screen'),
    ('06-ballroom-interview.webp', 'Multi-camera interview setup with a woman seated in a hotel ballroom'),
    ('07-gallery-interview.webp', 'Camera filming a man in a suit in front of a wall of blue paintings'),
    ('08-window-interview.webp', 'Man in a red shirt being interviewed by tall windows, with a camera monitor in front'),
])
# Incubation, the newest feature, is spread through the list so its dark interiors don't run together.
BTS_FILM = bts('film', [
    ('19-incubation-fireplace.webp', 'Boom operator and camera operator filming a cabin scene by a stone fireplace on Incubation'),
    ('01-gravel-road-scene.webp', 'Crew filming an actor with stage blood on a gravel road'),
    ('02-forest-scene.webp', 'Camera operator filming two actors sitting in a palmetto forest'),
    ('18-incubation-interrogation.webp', 'Camera operator filming an actor in a mask and an actor tied to a chair on Incubation'),
    ('03-palmetto-forest.webp', 'Crew holding reflector and camera rig in palmetto forest location'),
    ('04-forest-floor.webp', 'Actors in a scene on a forest floor with crew behind them'),
    ('05-monitor-closeup.webp', 'On-camera monitor showing an actor on the forest floor'),
    ('06-tunnel-scene.webp', 'Crew filming a scene in a graffiti-covered tunnel'),
    ('21-incubation-between-takes.webp', 'Actor and camera operator talking on a couch between takes on Incubation'),
    ('07-guitar-field.webp', 'Crew filming a woman playing guitar in a grassy field'),
    ('08-car-scene.webp', 'Camera monitor framing actors gathered behind an open car hatch'),
    ('20-incubation-bat-scene.webp', 'Actors rehearsing a scene with a baseball bat in a log cabin on Incubation'),
    ('09-teal-set.webp', 'Crew filming with camera rig in a teal-lit bathroom set'),
    ('10-festival-stage.webp', 'Joshua Land and Victor Fink on stage at a festival screening'),
    ('11-hillside-camera.webp', 'Camera operator filming from a foggy hillside'),
    ('12-lakeside-camera.webp', 'Two filmmakers checking a shot beside a lake'),
    ('22-incubation-camera-build.webp', 'Crew member fitting a lens to a cinema camera in a log cabin on Incubation'),
    ('13-river-valley.webp', 'Camera operator setting up on a riverbank in a pine valley'),
    ('14-cabin-scene.webp', 'Crew filming outside a weathered wooden cabin'),
    ('15-forest-camera.webp', 'Two crew members checking a camera rig at the edge of a forest'),
    ('23-incubation-monitor.webp', 'Crew member watching a camera monitor in a dark cabin on Incubation'),
    ('16-woods-camera.webp', 'Camera operator and crew member in the woods between takes'),
    ('17-night-shoot.webp', 'Two camera operators on a night shoot under a large light'),
])
# The homepage uses the 17 photos the live site and Squarespace show there, in the live order.
BTS_HOME = bts('home', [
    ('01-crew-monitor-outdoors.webp', 'Crew gathered around a camera monitor during an outdoor shoot'),
    ('02-dolly-track.webp', 'Camera operator on dolly track filming alongside lighting setup outdoors'),
    ('03-hillside-boom.webp', 'Film crew hiking foggy hillside with boom mic in black-and-white'),
    ('04-living-room-monitor.webp', 'Video monitor showing family scene being filmed in a living room'),
    ('05-living-room-crew.webp', 'Film crew shooting family scene on couch in living room set'),
    ('06-teal-set.webp', 'Crew filming with camera rig in a teal-lit bathroom set'),
    ('07-bedroom-monitor.webp', "Two crew members smiling behind camera monitor in a child's bedroom"),
    ('08-house-porch.webp', 'Film crew with boom mic capturing scene on a house porch'),
    ('09-studio-teleprompter.webp', 'Woman filmed in studio with lighting rig, teleprompter and monitors'),
    ('10-studio-interview.webp', 'Woman standing for interview shoot in front of green screen'),
    ('11-forest-camera.webp', 'Two crew members checking a camera rig at the edge of a forest'),
    ('12-color-suite.webp', 'Close-up of color grading control panel and monitors in edit suite'),
    ('13-hotel-interview.webp', 'Woman seated for on-camera interview in a conference room setup'),
    ('14-field-interview.webp', 'Interview set up with lights and camera in an open field'),
    ('15-palmetto-forest.webp', 'Crew holding reflector and camera rig in palmetto forest location'),
    ('16-wooded-set-boom.webp', 'Boom operator and crew filming an actor outdoors on a wooded set'),
    ('17-gravel-road-scene.webp', 'Crew filming an actor with stage blood on a gravel road'),
])

SVC_COPY = {
    'commercial-video-production': ('Commercial', 'TV spots, social media ads, and branded content. We&#39;ve created campaigns for clients like the Maryland State Department of Education that reach millions of viewers across broadcast and digital.', A + 'Screen-Shot-2022-06-24-at-6.14.31-PM-2.webp', 'A woman in a dark bathroom at night, from the Maryland Excels "Good Mom" spot.'),
    'corporate-video-production': ('Corporate', 'Recruitment videos, training content, testimonials, and internal communications. Trusted by Johns Hopkins, Anne Arundel County Police, and Interpublic for professional corporate storytelling.', A + 'eng-lab.webp', 'A man in blue gloves shows a 3D-printed part to a student beside an orange 3D-printer cover.'),
    'film-production': ('Film', 'Feature films, documentaries, music videos, and narrative projects. Our films "I&nbsp;Like&nbsp;Me" and "Bad&nbsp;Witch" have screened at festivals worldwide and stream on major VOD platforms.', A + 'bad-witch.webp', 'A young man at dusk in hard orange light, from Bad Witch.'),
    'post-production': ('Post-Production', 'Expert editing, color grading, and VFX using Final Cut Pro, Premiere, Avid, and DaVinci Resolve.', A + '011A1257-2.webp', 'A color grading panel and keyboard on a wooden desk, seen from above.'),
}


def services_sec(alt=False, exclude=None, h2='Full-Service Production', lede=None, hid='h-svc'):
    cards = []
    for s, _ in SERVICES:
        if s == exclude:
            continue
        t, d, im, alt_ = SVC_COPY[s]
        cards.append(f'''
        <li class="svc">
          <a class="svc-img" href="{s}.html" tabindex="-1" aria-hidden="true">{img(im, '', sizes='tile')}</a>
          <h3><a href="{s}.html">{t}</a></h3>
          <p>{d}</p>
        </li>''')
    ld_ = '<p class="lede">%s</p>' % lede if lede else ''
    return f'''
  <section class="sec{' alt' if alt else ''}" aria-labelledby="{hid}">
    <div class="wrap">
      <div class="sec-head{' solo' if not lede else ''}"><h2 id="{hid}" class="h2">{h2}</h2>{ld_}</div>
      <ul class="svcs">{''.join(cards)}
      </ul>
    </div>
  </section>'''


def related(this):
    links = []
    for s, t in SERVICES:
        if s == this:
            continue
        links.append('<a href="%s.html"><b>%s</b><span>%s</span></a>' % (s, t, SVC_COPY[s][1]))
    return f'''
  <section class="sec" aria-labelledby="h-related">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-related" class="h2">Production and post</h2></div>
      <nav class="related" aria-labelledby="h-related">{''.join(links)}</nav>
    </div>
  </section>'''


def closing(h2='Tell us about your project', lede="We'll reply within 24 hours to discuss your quote.", btn='Get Your Free Quote', alt=True, second=None):
    two = second or '<a class="btn" href="tel:4435275181">(443) 527-5181</a>'
    return f'''
  <section class="sec" aria-labelledby="h-close">
    <div class="wrap">
      <div class="close-sec">
        <h2 id="h-close">{h2}</h2>
        <p class="lede">{lede}</p>
        <div class="btns"><a class="btn btn-solid" href="contact.html">{btn}</a>{two}</div>
      </div>
    </div>
  </section>'''


def closing_form():
    """The homepage ends with a short quote form beside the closing heading, as Squarespace's did.
    It is its own Netlify form (contact-home) and posts to the same thank-you page as the Contact form."""
    return f'''
  <section class="sec" aria-labelledby="h-close">
    <div class="wrap close-form">
      <div class="close-sec">
        <h2 id="h-close">Tell us about your project</h2>
        <p class="lede">We're a Baltimore video production company making commercials, corporate videos and films. We'll reply within 24 hours to discuss your quote.</p>
        <div class="btns"><a class="btn" href="tel:4435275181">(443) 527-5181</a></div>
      </div>
      <form class="form form-short" name="contact-home" method="POST" action="thank-you.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact-home">
        <p class="hp" aria-hidden="true"><label>Don't fill this out: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <div class="field full"><label for="q-name">Your Name<span aria-hidden="true"> *</span></label><input id="q-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="q-email">Email Address<span aria-hidden="true"> *</span></label><input id="q-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="q-phone">Phone Number</label><input id="q-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field full"><label for="q-msg">Tell Us About Your Project<span aria-hidden="true"> *</span></label><textarea id="q-msg" name="message" required placeholder="What are you making, who is it for, and when do you need it?"></textarea></div>
        <button class="btn btn-solid full" type="submit">Get My Free Quote</button>
        <p class="form-status full" role="status" tabindex="-1" hidden></p>
      </form>
    </div>
  </section>'''


def grid_sec(h2, hid, lede, grid_html, alt=False, legacy_id=None):
    bookmark = f' id="{legacy_id}"' if legacy_id else ''
    ld_ = '<p class="lede">%s</p>' % lede if lede else ''
    return f'''
  <section class="sec{' alt' if alt else ''}" aria-labelledby="{hid}">
    <div class="wrap"{bookmark}>
      <div class="sec-head{' solo' if not lede else ''}"><h2 id="{hid}" class="h2">{h2}</h2>{ld_}</div>
      {grid_html}
    </div>
  </section>'''


# ================================================================ PAGES
PAGES = []
ALL_WORK = ['quality', 'joe', 'cuba', 'ashley', 'aacpd', 'wellpoint', 'eng', 'packard', 'chelsea',
            'goodmom', 'wouldnt', 'checklist', 'playground', 'illegal', 'bennetts',
            'tidewater', 'risingtide',
            'sydney', 'lungforce', 'pearlstone', 'finding',
            'lotus', 'ilikeme', 'badwitch', 'ape', 'incubation', 'farmhouse', 'hiking',
            'ghost', 'cyw', 'lovers']
# Match the four featured projects on both pages. Open All Work with different samples.
HOME_ALL = ['goodmom', 'aacpd', 'chelsea', 'playground']      # Victor, 2026-12-26
PORTFOLIO_OPEN = ['reel', 'cuba', 'ghost', 'ilikeme']
_rest = [k for k in ALL_WORK if k not in PORTFOLIO_OPEN + HOME_ALL]
PORTFOLIO_ORDER = PORTFOLIO_OPEN + _rest[:_rest.index('lotus')] + HOME_ALL + _rest[_rest.index('lotus'):]
HOME_TITLES = {'cuba': 'Cuba Field Course Experience'}
# Portfolio only: what each Featured project is, in a sentence or two. The live Portfolio had four long write-ups
# here; tiles replaced them (Victor, 2026-11-02) and took about half the page's text with them, so these
# put the plain facts back for visitors and for search (Joshua, 2026-12-03). Facts only, from the live write-ups
# and the credits.
FEATURED_NOTES = {
    'goodmom': "We produced this TV PSA for the Maryland State Department of Education's Maryland Excels campaign, which aired statewide to encourage parents to choose licensed, quality childcare.",
    'aacpd': 'The Anne Arundel County Police Department used this recruitment commercial on its careers page and at recruiting events.',
    'chelsea': "We produced this testimonial film for Infinite Legacy, the organ donation nonprofit. It's part of a series of donor-family and recipient stories used at fundraising galas, with hospital partners, and in awareness campaigns.",
    'playground': 'Another TV commercial from the Maryland Excels campaign, made for the Maryland State Department of Education.',
}

# ---------------------------------------------------------------- home
# The hero picture covers a box as tall as the screen, so on a phone it is drawn far wider than the screen
# (16:9 at full height). Saying so lets the phone pick the 1920 poster instead of a soft 960 one.
HERO_SIZES = 'max(100vw, 178vh)'
HOME_BODY = f'''
  <section class="hero" aria-labelledby="h-hero">
    <div class="hero-media" data-bg="848454220">
      <img src="{L}hero-poster-1920.webp" srcset="{L}hero-poster-960.webp 960w, {L}hero-poster-1920.webp 1920w" sizes="{HERO_SIZES}" width="1920" height="1080" alt="" fetchpriority="high">
    </div>
    <div class="wrap hero-body">
      <h1 id="h-hero">We are MindInMotion</h1>
      <p class="lede">We Create, Produce, Direct, Film, and Edit.<br>Let&#39;s Create Something Amazing Together.</p>
      <div class="btns">{reel_btn(solid=True)}<a class="btn" href="contact.html">Get a Quote</a></div>
    </div>
  </section>
{logo_row()}
{grid_sec('Featured Projects', 'h-work', None,
          work_grid(HOME_ALL, 'home-grid', meta=False, titles=HOME_TITLES,
                    foot='<a class="text-link" href="portfolio.html#h-all">View All Projects</a>'), legacy_id='work')}
{services_sec(lede='From initial concept to final delivery, we handle every aspect of your video production with expertise built since 2012.')}
{slideshow('h-bts', 'Behind the Scenes', BTS_HOME)}
  <section class="sec" aria-labelledby="h-about">
    <div class="wrap" id="about">
      <div class="sec-head solo"><h2 id="h-about" class="h2">Film School Friends.<br>Production Partners.</h2></div>
      <div class="split pair">
      <div>
        <div class="prose">
          <p>MindInMotion was founded by Baltimore native Joshua Land and Boston transplant Victor Fink in 2012. We met in a 16mm filmmaking class in college and quickly bonded over being obsessed with movies and wanting to spend as much time outside of school working on film projects as possible.</p>
          <p>Since then we've made six feature films together, and grown a company making film and video for a wide range of clients. Our work spans the realms of documentary and fiction, and has taken us everywhere from Baltimore, Washington DC, and Orlando, Florida to the mountains of Washington state and the rainforests of Cuba.</p>
          <p>Our feature films "I&nbsp;Like&nbsp;Me" and "Bad&nbsp;Witch" have screened at festivals across the world and are available to view on all major VOD platforms. When we're not working for clients, we're working on our own projects. Our new feature film, "Incubation", is now screening at festivals.</p>
        </div>
        <p style="margin-top:24px"><a class="text-link" href="about.html">Read Our Full Story</a></p>
      </div>
      <figure>
        {img(A + 'DSCF2928.webp', 'Josh, left, and Victor on a wooded set. Victor holds a cinema camera with a monitor on top.', sizes='tall')}
        <figcaption class="meta cap">Josh (left) and Victor on set</figcaption>
      </figure>
      </div>
    </div>
  </section>
{quotes_sec(home=True)}
{closing_form()}'''

PAGES.append(dict(
    slug='index',
    title='Video Production Baltimore | MindInMotion',
    desc='Award-winning video production in Baltimore. Commercials, corporate videos & films since 2012. Request a free quote. We reply within 24 hours.',
    og_title='MindInMotion - Video Production Baltimore',
    og_desc='Award-winning video production company creating commercials, corporate videos, and films. Serving Baltimore and the Mid-Atlantic since 2012.',
    preload=L + 'hero-poster-1920.webp',
    preload_srcset=L + 'hero-poster-960.webp 960w, ' + L + 'hero-poster-1920.webp 1920w',
    preload_sizes=HERO_SIZES,
    preconnect=['https://player.vimeo.com'],
    # the live homepage's keywords and author tags, minus "Orlando video production"
    keywords='video production, Baltimore video production, corporate video, commercial production, film production, documentary, marketing video',
    author='MindInMotion',
    body=HOME_BODY))

# ---------------------------------------------------------------- commercial
PAGES.append(dict(
    slug='commercial-video-production',
    preconnect=['https://www.youtube-nocookie.com'],
    title='Commercial Video Production Baltimore | MindInMotion',
    desc='TV commercials, digital ads & brand videos. Award-winning commercial video production in Baltimore. Request a free quote today.',
    og_desc='TV commercials, digital ads, and brand videos in Baltimore.',
    crumbs=[('Home', ''), ('Services', None), ('Commercial', 'commercial-video-production')],
    service='Commercial video production',
    preload=A + 'Screenshot-2024-01-18-at-2.56.49-PM.webp',
    body=''.join([
        # Header stills are frames that aren't in the page's own grid, as Squarespace's header footage wasn't.
        phero(A + 'Screenshot-2024-01-18-at-2.56.49-PM.webp', 'Two young girls play in a purple and yellow toy car outdoors.',
              'Commercial Video Production', None,
              [('contact.html', 'Tell Us About Your Project', True)],
              crumbs=[('Home', ''), ('Services', None), ('Commercial', 'commercial-video-production')], pos='50% 18%'),
        copy_split(None,
                   # The live site's copy (Victor, 2026-12-26). COPY-REVIEW.md lists the few words that differ.
                   "Commercials live or die in the first three seconds. We get that. Our Baltimore team has spent years crafting spots that grab attention and hold it, for broadcast TV, streaming platforms, YouTube pre-roll, and social feeds. We've partnered with ad agencies and brands directly to produce campaigns that actually perform, not just look good in a conference room.",
                   ["What sets us apart is our background in narrative filmmaking. Every commercial we produce has intention behind every frame: motivated lighting, purposeful camera movement, performances that feel real. Whether it's a 15-second social cut or a 60-second broadcast spot, we approach it with the same discipline we bring to feature films. That's how you make something memorable when you're competing with a skip button.",
                    'We work fast when you need it. From concept through final delivery, we handle production, editing and color under one roof, which means fewer handoffs, tighter timelines, and creative that stays consistent from first frame to last. If you\'ve got a campaign coming up, <a href="contact.html">let\'s talk</a>.'],
                   '<div class="btns">%s</div>' % reel_btn(), 'h-intro'),
        grid_sec('Selected Work', 'h-work', 'A few of the commercials we\'ve produced.',
                 work_grid(['goodmom', 'aacpd', 'wouldnt', 'checklist', 'wellpoint', 'playground', 'illegal', 'bennetts'], 'work-grid', meta=False,
                           titles=SVC_TITLES, foot=GRIDFOOT % 'Have a campaign in mind?')),
        quote_block('Super professional, a lot of fun to work with and always on schedule. Would recommend them for virtually any project!', 'Nate Lanzino', 'Entrepreneur'),
        slideshow('h-bts', 'Behind the Scenes', BTS_COMMERCIAL),
        closing(),
    ])))

# ---------------------------------------------------------------- corporate
PAGES.append(dict(
    slug='corporate-video-production',
    preconnect=['https://www.youtube-nocookie.com'],
    title='Corporate Video Production Baltimore | MindInMotion',
    desc='Training videos, testimonials & internal communications. Corporate video production in Baltimore trusted by Johns Hopkins. Get a free quote.',
    og_desc='Training videos, testimonials, and corporate communications in Baltimore.',
    crumbs=[('Home', ''), ('Services', None), ('Corporate', 'corporate-video-production')],
    service='Corporate and nonprofit video production',
    preload=A + 'Screen-Shot-2019-12-11-at-3.34.02-PM-copy.webp',
    body=''.join([
        phero(A + 'Screen-Shot-2019-12-11-at-3.34.02-PM-copy.webp', 'From the Cuba field course film: two hikers with backpacks below green mountains.',
              'Corporate Video Production', None,
              [('contact.html', 'Tell Us About Your Project', True)],
              crumbs=[('Home', ''), ('Services', None), ('Corporate', 'corporate-video-production')], pos='62% 30%'),
        copy_split(None,
                   # The live site's copy (Victor, 2026-12-26). COPY-REVIEW.md lists the few words that differ.
                   "Not every video needs to sell something. Sometimes you need to train a team, share a patient's story, or help donors understand where their money goes. That's corporate video, and it's work we take seriously. Our Baltimore team has produced training modules for hospital systems, testimonial campaigns for nonprofits, recruitment videos for universities, and internal communications for organizations that actually want their employees to watch.",
                   ['Our approach comes from documentary filmmaking. We set up interviews that feel like conversations, not depositions. We capture b-roll that shows your organization as it actually is, not a stock-photo version of it. The result is content people connect with because it feels honest.',
                    'We\'ve worked with Johns Hopkins, the Maryland State Department of Education, healthcare systems, and dozens of nonprofits and foundations in Baltimore and across the Mid-Atlantic and Florida. If you need video that informs, inspires, or moves people to action without feeling like a commercial, <a href="contact.html">we should talk</a>.'],
                   '<div class="btns">%s</div>' % reel_btn(), 'h-intro'),
        grid_sec('Selected Work', 'h-work', 'Recruitment, training, and brand films for organizations across the Mid-Atlantic.',
                 work_grid(['eng', 'chelsea', 'quality', 'finding', 'tidewater', 'cuba', 'joe', 'pearlstone', 'risingtide', 'packard', 'ashley', 'sydney'], 'work-grid', meta=False,
                           titles=SVC_TITLES, foot=GRIDFOOT % 'Have a project in mind?')),
        quote_block('They go the extra mile to create the best content and offer helpful input on ways to create the most appealing video for our audience.', 'Patrick Moody', 'Director of Marketing, Johns Hopkins AAP'),
        slideshow('h-bts', 'Behind the Scenes', BTS_CORPORATE),
        closing(),
    ])))

# ---------------------------------------------------------------- film
FILM_GROUPS = [
    ('Feature films', [('incubation', 'Incubation (teaser)'), ('ape', 'Ape Canyon'), ('badwitch', 'Bad Witch'),
                       ('ilikeme', 'I Like Me'), ('lotus', 'Lotus Eyes')]),   # newest first
    ('Short films', [('farmhouse', 'The Farmhouse'), ('hiking', "Don't Go Hiking")]),
    ('Music videos', [('ghost', 'Juliet Lloyd - Ghost Light'), ('cyw', 'Juliet Lloyd - Call Your Wife'),
                      ('lovers', 'FIVES - Lovers in Lullaby')]),
]


def films_sec(hid='h-films', h2='Feature films, shorts and music videos', alt=False):
    groups = []
    for gname, rows in FILM_GROUPS:
        group_id = gname.lower().replace(' ', '-')
        tiles = []
        cols, sizes = fill_grid(len(rows))
        for (key, t), size in zip(rows, sizes):
            w = W[key]
            tiles.append('''
          <li class="tile">
            %s
            <div class="tile-cap">
              <h4 class="tile-t">%s</h4>
            </div>
          </li>''' % (frame(w, sizes=size), t))
        groups.append('''
      <div class="film-group">
        <h3 id="%s">%s</h3>
        <ul class="grid%s">%s
        </ul>
      </div>''' % (group_id, gname, cols, ''.join(tiles)))
    return f'''
  <section class="sec{' alt' if alt else ''}" id="films" aria-labelledby="{hid}">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="{hid}" class="h2">{h2}</h2></div>
      {''.join(groups)}
    </div>
  </section>'''


PAGES.append(dict(
    slug='film-production',
    preconnect=['https://www.youtube-nocookie.com'],
    title='Film Production Baltimore | MindInMotion',
    desc='Feature films, documentaries & narrative projects from award-winning filmmakers. Our features have screened at festivals worldwide. Baltimore production.',
    og_desc='Full service film production. Feature films, shorts, and documentaries screened at festivals worldwide.',
    crumbs=[('Home', ''), ('Services', None), ('Film', 'film-production')],
    service='Film production',
    preload=A + 'hero-film.webp',
    body=''.join([
        phero(A + 'hero-film.webp', 'A woman plays a grand piano on a dark stage, lit by beams of light.',
              'Film Production', 'Production and post-production support for features, shorts, documentaries, and music videos.',
              [('contact.html', 'Tell Us About Your Project', True)],
              crumbs=[('Home', ''), ('Services', None), ('Film', 'film-production')], pos='50% 8%'),
        copy_split(None,
                   # The live site's copy (Victor, 2026-12-26). COPY-REVIEW.md lists the few words that differ.
                   'MindInMotion is a full-service film production company in Maryland based in Baltimore. We have extensive experience with the entire process of producing and finishing shorts and feature films, and to date our company has produced six feature films that have screened at festivals across the globe, most with worldwide distribution.',
                   ["If you're looking to get your next film project started and you don't know where to begin, you're not alone. We've been there. Making a film is rarely a simple, easy, or straightforward process. Every project is different, but our years of experience on film projects in various capacities have helped us learn how to make the process simpler and more manageable.",
                    'To say we love making films is an understatement. It\'s a difficult process, but it\'s always rewarding. We continuously strive to be one of the best film production companies in Baltimore, as well as up and down the East Coast, and we try to improve with each project. We promise to always be upfront and honest about every step of the process of completing the film, and to help you determine what is possible and how the most can be achieved for any budget. If you\'re looking for help getting your next film off the ground, or you\'re looking to fill specific production roles, <a href="contact.html">fill out the contact form</a> and we\'ll let you know how we can help.'],
                   '<div class="btns">%s</div>' % reel_btn(), 'h-intro'),
        films_sec(),
        quote_block('Not only are Josh and Victor an amazing creative team with a TON of knowledge on every facet of filmmaking, they&#39;re just great people.', 'Chris Perillo', 'Director'),
        slideshow('h-bts', 'Behind the Scenes', BTS_FILM),
        closing(),
    ])))

# ---------------------------------------------------------------- post
POST_ROWS = [
    ('Editing', "Story-driven editing from editors who've cut features, commercials, and everything in between. We work in DaVinci Resolve, Final Cut Pro, Premiere, and Avid, whatever your workflow requires."),
    ('Color Grading', 'Professional color work in DaVinci Resolve. From technical corrections to establishing a cinematic look, we handle everything from LOG footage to final delivery.'),
    ('Sound Mixing', 'We work with sound-mixing partners for the final mix.'),
    ('VFX &amp; Motion Graphics', 'Compositing, cleanup, and motion graphics. We partner with trusted specialists for complex VFX work while handling standard effects in-house.'),
    ('Delivery &amp; Mastering', "Final files in any format: broadcast specs, streaming platforms, social media, or theatrical DCPs. We handle the technical so you don't have to."),
    ('Project Rescue', 'Stalled project? Previous editor unavailable? We regularly take over in-progress work and get it to the finish line.'),
]
PAGES.append(dict(
    slug='post-production',
    title='Post-Production Services Baltimore | MindInMotion',
    desc='Video editing, color grading & VFX in DaVinci Resolve, Premiere & Final Cut Pro. Post-production services in Baltimore. Get a quote.',
    og_desc='Editing, color grading, motion graphics, and VFX in Baltimore.',
    crumbs=[('Home', ''), ('Services', None), ('Post-Production', 'post-production')],
    service='Video post-production',
    preload=A + '011A5550.webp',
    body=''.join([
        phero(A + '011A5550.webp', 'A colorist at a grading desk in a dark edit suite, three monitors glowing in front of him.',
              'Post-Production', 'Editing, color grading, VFX and motion graphics for films, commercials and corporate video.',
              [('contact.html', 'Get a Quote', True), ('#h-work', 'See Our Work', False)],
              crumbs=[('Home', ''), ('Services', None), ('Post-Production', 'post-production')], pos='50% 45%'),
        f'''
  <section class="sec" aria-labelledby="h-post">
    <div class="wrap split">
      <div>
        <h2 id="h-post" class="h2">Our Services</h2>
        <p class="lede" style="margin-bottom:32px">Post-production is where everything comes together. Based in Baltimore, we've built our editing and color grading capabilities over a decade of feature films and commercial work. Whether you need a full post-production workflow or help with a specific piece, like color grading or VFX, we can take your project across the finish line.</p>
      </div>
      <figure>{img(A + '011A1266.webp', 'A color grading panel and monitors in a dark edit suite.', sizes='half')}</figure>
    </div>
    <div class="wrap" style="margin-top:clamp(32px,4vw,56px)">
      <ul class="rows">{''.join('<li><h3>%s</h3><p>%s</p></li>' % r for r in POST_ROWS)}</ul>
    </div>
  </section>''',
        grid_sec('Edited and Colored In-House', 'h-work', 'Every project on this site was edited and colored by us. A few pieces that show the range.',
                 '<ul class="grid" id="post-grid">%s</ul>' % ''.join([
                     tile('goodmom', title='Maryland Excels "Good Mom"', cr='Commercial spot'),
                     tile('ghost', title='Ghost Light', cr='Music video'),
                     tile('cuba', title='Cuba Field Course', cr='Documentary'),
                     tile('checklist', title='Maryland Excels PSA', cr='PSA campaign')])),
        f'''
  <section class="sec" aria-labelledby="h-editor">
    <div class="wrap">
      <h2 id="h-editor" class="h2" style="margin-bottom:24px">Working With Your Editor</h2>
      <div class="prose">
        <p>We've built our post-production process around collaboration. You'll have direct access to your editor throughout the project. We share cuts early and often, incorporate feedback quickly, and keep you in the loop at every stage.</p>
        <p>Our workflow is built for revision. We know that the best work comes from iteration, so we've structured our process to make changes easy rather than painful.</p>
        <p>Whether you're in Baltimore or across the country, we use secure remote review tools that make collaboration simple. Watch cuts together in real-time, leave timestamped notes, and approve final versions, all without shipping hard drives.</p>
      </div>
      <dl class="contact-list" style="margin-top:32px">
        <div><dt>Tools We Work With</dt><dd>DaVinci Resolve, Final Cut Pro, Premiere Pro, Avid Media Composer, After Effects, Fusion, Frame.io</dd></div>
      </dl>
    </div>
  </section>''',
        closing(h2='Need <span class="nw">Post-Production</span> Help?', lede="Tell us about your project. Whether you need a full post-production workflow, color grading, VFX, or just help getting across the finish line, we'd love to hear from you.", btn='Get in Touch', second=''),
    ])))

# ---------------------------------------------------------------- orlando
# The live page's title, description, keywords, H1 and service headings, with the facts put right: the company is in
# Baltimore and travels. The pricing table, the view count and the office are gone.
ORLANDO_ROWS = [
    ('Commercials', 'TV spots, YouTube pre-roll and social ads.'),
    ('Corporate Video', 'Recruitment, training, testimonials and internal communications. Our clients include Johns Hopkins and the Maryland State Department of Education.'),
    ('Film Production', 'Feature films, documentaries and music videos.'),
    ('Event Coverage', 'Conferences, launches and galas, with several cameras and live switching if you need it.'),
    ('Post-Production', "Editing, color grading and motion graphics, for a shoot we've done or footage you already have."),
]
ORLANDO_FAQ = [
    ('Do you travel to Orlando?', "Yes. We're based in Baltimore and travel to Orlando, Tampa and the rest of Florida. Travel costs are included in project quotes."),
    ('Do you bring equipment and crew?', "Yes. We have our own cinema cameras, lighting, and audio gear. You don't need to provide anything."),
    ('How long does a project take?', 'It depends on the scope. A testimonial might be done in a week or two. A commercial campaign usually takes 4-8 weeks from start to finish.'),
]


def faq_sec(faq):
    return f'''
  <section class="sec" aria-labelledby="h-faq">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-faq" class="h2">Common Questions</h2></div>
      <div class="faq">
        {''.join('<details><summary>%s</summary><div class="a">%s</div></details>' % (e(q), a) for q, a in faq)}
      </div>
    </div>
  </section>'''


PAGES.append(dict(
    slug=ORLANDO,
    title='Orlando Commercial Video Production | MindInMotion',
    desc='Orlando video production serving Central Florida & the Southeast. Commercials, corporate videos & films. Request a free quote online.',
    og_desc='Video production company serving Central Florida and the Southeast. Commercial, corporate, and film production.',
    keywords='Orlando video production, Central Florida video production, Orlando commercial video, Orlando corporate video, video production company Orlando',
    crumbs=[('Home', ''), ('Orlando', ORLANDO)],
    service='Orlando video production',
    area=['Orlando', 'Tampa', 'Central Florida', 'Florida', 'Southeast'],
    faq=ORLANDO_FAQ,
    preload=A + 'Orlando-2-2.webp',
    body=''.join([
        phero(A + 'Orlando-2-2.webp', 'Three crew members outdoors, two of them watching a monitor beside a cinema camera.',
              'Orlando Video Production', 'Commercials, corporate videos and films in Orlando, Central Florida and the Southeast.',
              [('contact.html', 'Tell Us About Your Project', True)],
              crumbs=[('Home', ''), ('Orlando', ORLANDO)], pos='100% 0%', svc=True),
        copy_split(None,
                   "We're a video production company based in Baltimore, and we travel to Orlando and the rest of Florida for work. "
                   'We\'ve made <a href="https://youtu.be/8M1UTdox_2c" target="_blank" rel="noopener" data-youtube="8M1UTdox_2c" data-title="Orlando car wash commercial">a commercial for an Orlando car wash</a> '
                   'and a video for the Rising Tide Innovation Center in St. Petersburg.',
                   ['Orlando projects get the same crew as the rest of our work, and we edit and color grade them ourselves. '
                    'If you have a video coming up in Central Florida, <a href="contact.html">tell us what you need</a>.'],
                   '<div class="btns">%s</div>' % reel_btn(), 'h-intro'),
        f'''
  <section class="sec" aria-labelledby="h-orl">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-orl" class="h2">What We Do in Orlando</h2></div>
      <ul class="rows">{''.join('<li><h3>%s</h3><p>%s</p></li>' % r for r in ORLANDO_ROWS)}</ul>
    </div>
  </section>''',
        grid_sec('Selected Work', 'h-work', None,
                 work_grid(['risingtide', 'goodmom', 'joe', 'eng'], 'work-grid', meta=False,
                           titles=dict(SVC_TITLES, risingtide='Rising Tide Innovation Center, St. Petersburg'),
                           foot='<a class="text-link" href="portfolio.html">View All Projects</a>')),
        faq_sec(ORLANDO_FAQ),
        closing(),
    ])))

# ---------------------------------------------------------------- about
# Five features, newest first. The Summer Before counts but isn't shown (Joshua, 2026-10-15).
ABOUT_FILMS = [('incubation', 'Incubation', 'Now screening at festivals'), ('ape', 'Ape Canyon', '2021'),
               ('badwitch', 'Bad Witch', '2021'), ('ilikeme', 'I Like Me', '2018'), ('lotus', 'Lotus Eyes', '2016')]
POSTERS = [('still-lotus-eyes.webp', 'Lotus Eyes feature film — two leads against an industrial skyline', 'Lotus Eyes', 'Feature'),
           ('poster-i-like-me.webp', 'I Like Me feature film poster', 'I Like Me', 'Feature'),
           ('poster-ape-canyon.webp', 'Ape Canyon feature film poster', 'Ape Canyon', 'Feature'),
           ('still-bad-witch.webp', 'Bad Witch feature film — profile of a bloodied young man at dusk', 'Bad Witch', 'Feature'),
           ('poster-incubation.webp', 'Incubation feature film poster', 'Incubation', 'At Festivals')]

ABOUT_BODY = ''.join([
    phero(A + '11698893_10205059638871667_6520616449341988197_o-1.webp', 'A small crew films two actors in a graffiti-covered tunnel, a boom pole overhead.',
          'Film School Friends.<br>Business Partners.', "We met in a 16mm filmmaking class at Johns Hopkins. Fourteen years and six feature films later, we're still making movies and videos.",
          [],
          crumbs=[('Home', ''), ('About', 'about')], pos='50% 18%'),
    f'''
  <section class="sec" aria-labelledby="h-story">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-story" class="h2">Our Story</h2></div>
      <div class="split pair">
      <div>
        <div class="prose">
          <p>Joshua Land and Victor Fink met in a 16mm filmmaking class at Johns Hopkins University and have been collaborating ever since. Josh grew up in Baltimore; Victor in Boston. Together they co-founded MindInMotion, a video production company based in Baltimore.</p>
          <p>Over the past decade-plus, they've produced features, shorts, music videos, and commercials together. Their narrative work includes "Lotus&nbsp;Eyes" and "I&nbsp;Like&nbsp;Me," with Victor shooting and Josh directing, before they stepped into co-directing with "Ape&nbsp;Canyon" and "Bad&nbsp;Witch." "Incubation" is their latest feature as a directing team.</p>
          <p>The company has grown beyond their personal film projects to serve a wide range of clients. Their work spans documentary and fiction, and has taken them everywhere from Baltimore, Washington DC, and Orlando to the mountains of Washington state and the rainforests of Cuba.</p>
          <p>Their feature films have screened at festivals across the world, and most are available on all major VOD platforms. When they're not working for clients, they're working on their own projects. "Incubation" is currently screening at festivals.</p>
        </div>
      </div>
      <figure>
        {img(A + 'Joshua-and-Victor-on-stage-1.webp', 'Josh, holding a microphone, and Victor on stage at a screening Q&A, both wearing festival lanyards.', sizes='tall')}
        <figcaption class="meta cap">Josh (with the microphone) and Victor at a screening Q&amp;A</figcaption>
      </figure>
      </div>
    </div>
  </section>
  <section class="sec" aria-labelledby="h-how">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-how" class="h2">How We Think About Work</h2></div>
      <div class="split pair">
      <div>
        <ul class="rows">
          <li style="grid-template-columns:minmax(0,1fr)"><h3>Story First</h3><p>Every video, whether it's a 30-second spot or a feature film, tells a story. We're passionate about finding the narrative heart of every project, even when the subject is a police recruitment drive or a graduate program.</p></li>
          <li style="grid-template-columns:minmax(0,1fr)"><h3>Collaboration</h3><p>The best work happens when everyone's invested. We don't just take orders. We ask questions, offer ideas, and push back when something could be better. Your project benefits from our experience, and we learn something new every time.</p></li>
          <li style="grid-template-columns:minmax(0,1fr)"><h3>Craft Matters</h3><p>We sweat the details because they add up. The right lens choice, the perfect color grade, a music cue that lands just right: these are the things that separate forgettable videos from work that actually moves people.</p></li>
        </ul>
      </div>
      <figure>{img(A + 'crew-hike-bw.webp', 'Black-and-white photo of a small crew hiking up a foggy hillside with a camera and a boom pole.', sizes='tall')}</figure>
      </div>
    </div>
  </section>
  <section class="sec" aria-labelledby="h-team">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-team" class="h2">Meet Josh &amp; Victor</h2></div>
      <div class="team">
        <article class="bio">
          <div class="bio-photo">{img(L + 'josh-on-set.webp', 'Joshua Land smiling on set, holding a cinema camera on a camera saddle.', sizes='half')}</div>
          <h3>Joshua Land</h3>
          <p class="label">Co-Founder / Director / Cinematographer / Editor</p>
          <p>Josh grew up in Baltimore and studied Film &amp; Media Studies at Johns Hopkins. He's directed features including "Lotus&nbsp;Eyes" and "I&nbsp;Like&nbsp;Me," which have screened at festivals worldwide and stream on major VOD platforms.</p>
          <p>With "Ape&nbsp;Canyon" and "Bad&nbsp;Witch," he and Victor stepped into co-directing. "Incubation," now screening at festivals, is their latest feature as a directing team. As lead editor and colorist, Josh brings a meticulous post-production eye to every project.</p>
          <a class="text-link" href="https://www.imdb.com/name/nm4644677/" target="_blank" rel="noopener">IMDb<span class="vh"> (Joshua Land)</span></a>
        </article>
        <article class="bio">
          <div class="bio-photo">{img(L + 'team-victor-fink.webp', 'Victor Fink on set, looking down at a camera monitor.')}</div>
          <h3>Victor Fink</h3>
          <p class="label">Co-Founder / Cinematographer / Producer</p>
          <p>Victor grew up in Boston and met Josh in that 16mm filmmaking class at Johns Hopkins. They've been collaborating ever since. As cinematographers, he and Josh have defined the look of MindInMotion's features and dozens of commercial and corporate projects.</p>
          <p>He shot "Lotus&nbsp;Eyes" and "I&nbsp;Like&nbsp;Me" while Josh directed, then they moved into co-directing together on "Ape&nbsp;Canyon" and "Bad&nbsp;Witch." He and Josh share production logistics and client relationships, keeping shoots running smoothly whether they're in Baltimore, Orlando, or Cuba.</p>
          <a class="text-link" href="https://www.imdb.com/name/nm5227903/" target="_blank" rel="noopener">IMDb<span class="vh"> (Victor Fink)</span></a>
        </article>
      </div>
    </div>
  </section>
  <section class="sec" aria-labelledby="h-features">
    <div class="wrap">
      <div class="sec-head"><h2 id="h-features" class="h2">Our Feature Films</h2><p class="lede">Six features and counting, most available on all major VOD platforms.</p></div>
      <ul class="grid{fill_grid(len(ABOUT_FILMS))[0]}">{''.join('<li class="tile">%s<div class="tile-cap"><h3 class="tile-t">%s</h3><p class="meta">%s</p></div></li>' % (frame(W[k], sizes=size), t, y) for (k, t, y), size in zip(ABOUT_FILMS, fill_grid(len(ABOUT_FILMS))[1]))}
      </ul>
      <p class="grid-foot"><a class="text-link" href="film-production.html#short-films">Short films and music videos</a>
        <a class="text-link" href="commercial-video-production.html#h-work">Commercials</a></p>
    </div>
  </section>''',
    copy_split('Free Software for Filmmakers', None, [
        "We've also started making free software for filmmakers, most of it open source. The apps run on Apple Silicon Macs.",
        'Cold Open is for writing scripts. Backlot does budgets, schedules and call sheets. Dumptruck copies camera cards to several drives and checks the copies. Writers Block types scenes into Final Draft as you dictate, and Lacquer puts a finished film on Blu-ray.'],
        '<a class="text-link" href="%s" target="_blank" rel="noopener">MindInMotion Software</a>' % SOFTWARE, 'h-software', under=app_icons()),
    quotes_sec(),
    logo_row().replace('h-clients', 'h-clients-about'),
    closing(h2="Let's Make Something Together", lede="We'd love to hear about your project. Get in touch and let's see if we're a good fit.", btn='Start a Conversation', second='<a class="btn" href="portfolio.html">View Our Work</a>'),
])
PAGES.append(dict(
    slug='about',
    title='About MindInMotion | Baltimore Video Production',
    desc='Meet Josh & Victor, college film classmates turned production partners since 2012. Feature films and clients including Johns Hopkins.',
    og_title='About MindInMotion | Baltimore Video Production',
    og_desc='Meet Joshua Land and Victor Fink, the filmmakers behind MindInMotion. Founded in 2012.',
    crumbs=[('Home', ''), ('About', 'about')],
    preload=A + '11698893_10205059638871667_6520616449341988197_o-1.webp',
    body=ABOUT_BODY))

# ---------------------------------------------------------------- portfolio
CASES = [
    dict(key='quality', client='Maryland State Department of Education', title='Maryland Excels Campaign',
         alt='From Because Quality Matters: preschoolers laugh and shape clay at a classroom table.',
         text=['The Maryland State Department of Education needed videos that would reach parents across the state and convince them to choose licensed, quality childcare, without sounding like government ads.',
               'We took a documentary approach and filmed families at childcare centers around Maryland instead of casting actors. We followed parents through their daily routines. The result was a multi-video campaign that aired statewide and drove traffic to the Maryland Excels program.'],
         deliv='TV spots, digital campaign, social cuts'),
    dict(key='chelsea', client='Infinite Legacy', title='Organ Donation Testimonials',
         alt='From Infinite Legacy: a mother holds her baby close, cheek to cheek, in warm light.',
         text=['Infinite Legacy asked us to film donor families and organ recipients talking about loss, grief and hope, without exploiting their stories.',
               "We filmed each interview with a small crew and no time limit. These videos have been used at fundraising galas, in hospital partner communications, and across the organization's awareness campaigns."],
         deliv='Testimonial series, gala content, awareness campaign'),
    dict(key='cuba', client='Johns Hopkins Advanced Academic Programs', title='Cuba Field Course Documentary',
         alt='From the Cuba field course film: a boy in a yellow shirt on a horse beside a thatched hut, under a storm sky.',
         text=['Johns Hopkins Advanced Academic Programs needed to capture their Cuba field course for program recruitment. The logistics were complicated: international travel, limited crew, working around academic schedules, and navigating Cuban filming restrictions.',
               'We traveled with the students for the whole course. With a small crew we could film classroom discussions and street interviews without disrupting the program. Hopkins has used the documentary for years to recruit students into its international programs.'],
         deliv='Documentary, recruitment content, program materials'),
    dict(key='ashley', client='American Lung Association', title='Lung Cancer Patient Stories',
         alt='From the Ashley and Dr. Reed film: Dr. Reed and Ashley talk across a small round table in his office.',
         text=['The American Lung Association asked us to tell the stories of lung cancer patients and their healthcare providers, and to explain biomarker testing along the way.',
               "Sydney's story shows how biomarker testing changed her prognosis. Ashley and Dr. Reed talk about the patient-provider relationship during diagnosis. The American Lung Association has used the series nationally for patient education and advocacy."],
         deliv='Patient testimonial series, provider education content, advocacy campaign'),
]
PAGES.append(dict(
    slug='portfolio',
    # the live Portfolio's keywords tag, minus "Orlando video production"
    keywords='video portfolio, video production samples, commercial reel, corporate video examples, Baltimore video production',
    title='Our Work | Baltimore Video Production | MindInMotion',
    desc='Watch our award-winning commercials, corporate videos & films. Work for Johns Hopkins, MSDE & more.',
    og_desc='Watch our portfolio of commercials, corporate videos, films, and documentaries.',
    crumbs=[('Home', ''), ('Portfolio', 'portfolio')],
    videos=PORTFOLIO_VIDEOS,
    body=''.join([
        phero(None, None,
              'Our Work', 'From commercials to feature films, explore our diverse portfolio of video production work for clients across industries.',
              [], bare=True),
        # Same four as the homepage (Victor, 2026-11-02: different featured projects on the two pages was a problem).
        grid_sec('Featured Projects', 'h-cases', None,
                 work_grid(HOME_ALL, 'feat-grid', meta=False, titles=HOME_TITLES, descs=FEATURED_NOTES), legacy_id='featured-projects'),
        grid_sec('All Work', 'h-all', None,
                 work_grid(PORTFOLIO_ORDER, 'all-grid', all_keys=PORTFOLIO_ORDER, filters=FILTERS, cols='two', sizes='pair'), legacy_id='portfolio-grid'),
        closing(btn='Start Your Project'),
    ])))

# ---------------------------------------------------------------- contact
FAQ = [
    ('How long does a typical project take?', 'It depends on the scope. A simple testimonial video might take 1-2 weeks, while a full commercial campaign usually takes 4-8 weeks from start to finish.'),
    ('Do you travel for productions?', "Yes. We're based in Baltimore, and we regularly travel throughout the Mid-Atlantic, Southeast, and beyond. Travel costs are included in project quotes."),
    ("What's included in the quoted price?", "Your quote lists everything the price covers. For a shoot, that can mean planning, crew and equipment. For post-production, it says which editing, color grading, sound and motion graphics work you're getting."),
    ('How do revisions work?', "Your quote tells you how many rounds of revisions are included. If you need another round, we'll discuss timing and cost before we start."),
    ('Can you match our existing brand guidelines?', 'Yes. We work with your brand assets, color palettes, fonts, and style guides so the videos match the rest of your marketing.'),
]


def opt(pairs, placeholder, required=True):
    """Options for a select. An optional one keeps a plain empty first choice, as on the live form, so a visitor
    who skips it still sends the field (empty) and can go back to "no answer"."""
    first = '<option value="" disabled selected>%s</option>' if required else '<option value="">%s</option>'
    return first % placeholder + ''.join('<option value="%s">%s</option>' % (e(v), e(l)) for v, l in pairs)


# Laid out like Squarespace's Contact page: heading and details on the left, the form on the right,
# so the form is in the first screen. Same form name, fields and option values as the live form.
CONTACT_BODY = ''.join([
    f'''
  <section class="contact-top" aria-labelledby="h-page">
    <div class="wrap contact-grid">
      <div class="contact-intro">
        <h1 id="h-page" tabindex="-1">Contact Us</h1>
        <p class="lede">Tell us about your video production project. We'll reply within 24 hours to discuss your quote.</p>
      </div>
      <div class="contact-form">
        <h2 id="h-form" tabindex="-1" class="form-h">Get Your Free Quote</h2>
        <form class="form" name="contact" method="POST" action="thank-you.html" data-netlify="true" netlify-honeypot="bot-field">
          <input type="hidden" name="form-name" value="contact">
          <p class="hp" aria-hidden="true"><label>Don't fill this out: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
          <fieldset><legend>About you</legend>
          <div class="field"><label for="f-name">Your Name<span aria-hidden="true"> *</span></label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="f-org">Company / Organization</label><input id="f-org" name="company" autocomplete="organization"></div>
          <div class="field"><label for="f-email">Email Address<span aria-hidden="true"> *</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone Number</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          </fieldset>
          <fieldset><legend>About your project</legend>
          <div class="field"><label for="f-type">Project Type<span aria-hidden="true"> *</span></label><select id="f-type" name="project-type" required>{opt([('commercial', 'Commercial / Advertising'), ('corporate', 'Corporate Video'), ('recruitment', 'Recruitment / HR Video'), ('testimonial', 'Testimonial'), ('documentary', 'Documentary'), ('film', 'Film / Narrative'), ('music-video', 'Music Video'), ('post-production', 'Post-Production Only'), ('other', 'Other')], 'Select a project type')}</select></div>
          <div class="field"><label for="f-budget">Budget Range<span aria-hidden="true"> *</span></label><select id="f-budget" name="budget" required>{opt([('under-2.5k', 'Under $2,500'), ('2.5-5k', '$2,500 - $5,000'), ('5-10k', '$5,000 - $10,000'), ('10-20k', '$10,000 - $20,000'), ('20k+', '$20,000+'), ('not-sure', 'Not sure yet')], 'Select your budget')}</select></div>
          <div class="field"><label for="f-when">Timeline</label><select id="f-when" name="timeline">{opt([('asap', 'As soon as possible'), ('1-month', 'Within 1 month'), ('1-3-months', '1-3 months'), ('3-6-months', '3-6 months'), ('flexible', 'Flexible / Not urgent')], 'When do you need this?', required=False)}</select></div>
          <div class="field"><label for="f-how">How did you hear about us?</label><select id="f-how" name="how-found">{opt([('google', 'Google Search'), ('referral', 'Referral'), ('social', 'Social Media'), ('vimeo', 'Vimeo'), ('previous-client', 'Previous Client'), ('other', 'Other')], 'Select an option', required=False)}</select></div>
          <div class="field full"><label for="f-msg">Tell Us About Your Project<span aria-hidden="true"> *</span></label><textarea id="f-msg" name="message" required placeholder="What are you making, who is it for, and when do you need it?"></textarea></div>
          </fieldset>
          <button class="btn btn-solid full" type="submit">Get My Free Quote</button>
          <p class="form-status full" role="status" tabindex="-1" hidden></p>
        </form>
      </div>
      <aside class="side" aria-labelledby="h-touch">
        <h2 id="h-touch" class="vh">Get in Touch</h2>
        <p class="side-main"><a href="tel:4435275181">(443) 527-5181</a><br><a href="mailto:mindinmotionpro@gmail.com">mindinmotionpro@gmail.com</a></p>
        <dl class="contact-list">
          <div><dt>Address</dt><dd><a href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">3617 Chestnut Ave<br>Baltimore, MD 21211</a></dd></div>
          <div><dt>Hours</dt><dd>Monday to Friday<br>10 AM to 7 PM</dd></div>
          <div><dt>Service area</dt><dd>Baltimore, Maryland, DC &amp; the <span class="nw">Mid-Atlantic</span></dd></div>
        </dl>
      </aside>
    </div>
  </section>
  <section class="sec" aria-labelledby="h-next">
    <div class="wrap">
      <div class="sec-head solo"><h2 id="h-next" class="h2">What Happens Next</h2></div>
      <ol class="steps">
        <li>We'll review your project and set up a call.</li>
        <li>We'll go over your goals, schedule and budget.</li>
        <li>We'll send you a quote listing the deliverables and prices.</li>
      </ol>
    </div>
  </section>''',
    faq_sec(FAQ),
])
PAGES.append(dict(
    slug='contact',
    title='Contact Us | Baltimore Video Production | MindInMotion',
    desc='Contact MindInMotion for a free video production quote. We serve Baltimore and the Mid-Atlantic region. Get a response within 24 hours.',
    og_title='Contact MindInMotion | Get a Free Quote',
    og_desc='Get a free video production quote. We respond within 24 hours.',
    crumbs=[('Home', ''), ('Contact', 'contact')],
    faq=FAQ,
    body=CONTACT_BODY))


# ---------------------------------------------------------------- thank-you, privacy policy, 404
# The three pages the live site has besides the nine. The wording is the live pages' own, without the Florida office.
PAGES.append(dict(
    slug='thank-you',
    title='Thanks! | MindInMotion',
    robots='noindex, nofollow', social=False, ld=False, sitemap=False,
    conversion=True,        # the Google Ads "Thank You Page Load" conversion, launch build only
    body=f'''
  <section class="phero bare">
    <div class="wrap">
      <h1>Thanks for Reaching Out!</h1>
      <p class="lede">We've received your message. We'll reply within 24 hours and send a quote once we've agreed on the scope.</p>
    </div>
  </section>
  <section class="sec">
    <div class="wrap">
      <div class="prose"><p>If your project is urgent, give us a call. You can also watch more of our work while you wait.</p></div>
      <div class="btns" style="margin-top:28px"><a class="btn btn-solid" href="portfolio.html">View Our Portfolio</a><a class="btn" href="tel:4435275181">(443) 527-5181</a></div>
    </div>
  </section>'''))

PRIVACY_UPDATED = 'December 24, 2026'      # change this when the policy text changes
PAGES.append(dict(
    slug='privacy-policy',
    title='Privacy Policy | MindInMotion',
    social=False, ld=False, sitemap=False,      # as live: no description, social tags or structured data, not in the sitemap
    body=f'''
  <section class="phero bare">
    <div class="wrap">
      <h1>Privacy Policy</h1>
      <p class="lede">Last updated: {PRIVACY_UPDATED}</p>
    </div>
  </section>
  <section class="sec">
    <div class="wrap">
      <div class="prose legal">
        <h2>About this policy</h2>
        <p>This policy explains what information MindInMotion collects through mindinmotion.tv, why we use it, and which companies help us operate the site.</p>
        <h2>Information we collect</h2>
        <p>The site collects:</p>
        <ul>
          <li>The name, company, email address, phone number, project type, budget range, timeline, how you heard about us, and the message you choose to submit through our contact forms.</li>
          <li>Technical and usage information such as your IP address, browser, device, referring page, pages viewed, and interactions with the site.</li>
          <li>Call details such as the number dialed, caller number, call time, duration, and the marketing source connected to the call.</li>
        </ul>
        <h2>How we use information</h2>
        <p>We use this information to:</p>
        <ul>
          <li>Respond to inquiries and prepare project estimates.</li>
          <li>Measure site traffic and advertising results.</li>
          <li>Maintain, secure, and improve the website.</li>
          <li>Meet legal and accounting requirements.</li>
        </ul>
        <h2>Companies that process information for us</h2>
        <ul>
          <li><a href="https://www.netlify.com/privacy/" target="_blank" rel="noopener">Netlify</a> hosts the website and processes contact-form submissions.</li>
          <li><a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google</a> provides Google Analytics and Google Ads measurement. These services use cookies and similar identifiers to measure visits, site activity, and advertising results. The <a href="https://support.google.com/analytics/answer/181881" target="_blank" rel="noopener">Google Analytics opt-out browser add-on</a> can prevent Analytics measurement.{'' if SELF_FONT else " The site's typeface is loaded from Google Fonts, which receives your IP address when a page loads."}</li>
          <li><a href="https://www.callrail.com/privacy" target="_blank" rel="noopener">CallRail</a> provides call tracking and may process call details when you call a tracked phone number on the site.</li>
          <li><a href="https://vimeo.com/privacy" target="_blank" rel="noopener">Vimeo</a> and <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">YouTube</a> provide embedded video players. The homepage and the Commercial, Corporate and Film pages load a muted background video from one of them when the page opens, and every other video loads when you play it. Those companies may receive technical and usage information when a player loads. YouTube videos use its privacy-enhanced player.</li>
        </ul>
        <h2>Security</h2>
        <p>We take reasonable steps to protect the information submitted through this site. No internet transmission or storage system can guarantee complete security.</p>
        <h2>Your choices and requests</h2>
        <p>You can block or delete cookies through your browser settings. To ask what contact information we have about you, or to request a correction or deletion, email us at the address below. We will respond as required by applicable law.</p>
        <h2>Changes to this policy</h2>
        <p>If we change this policy, we will post the revised version here and update the date at the top of the page.</p>
        <h2>Contact us</h2>
        <p>If you have questions about this Privacy Policy, please contact us at:</p>
        <p>MindInMotion<br>3617 Chestnut Ave<br>Baltimore, MD 21211<br><a href="mailto:mindinmotionpro@gmail.com">mindinmotionpro@gmail.com</a></p>
      </div>
    </div>
  </section>'''))

PAGES.append(dict(
    slug='404',
    title='Page Not Found | MindInMotion',
    robots='noindex, nofollow', social=False, ld=False, sitemap=False, canonical=False,
    body=f'''
  <section class="phero bare">
    <div class="wrap">
      <h1>Page Not Found</h1>
      <p class="lede">The page you're looking for doesn't exist or has been moved.</p>
      <div class="btns" style="margin-top:28px"><a class="btn btn-solid" href="index.html">Go Home</a><a class="btn" href="portfolio.html">View Our Work</a></div>
    </div>
  </section>'''))


# ---------------------------------------------------------------- write everything
def build_docs():
    docs = {}
    for p in PAGES:
        name = 'index.html' if p['slug'] == 'index' else p['slug'] + '.html'
        docs[name] = re.sub(r'\n{3,}', '\n\n', page_html(p, p['body']))
    return docs


# ---- launch build: the same pages at the live site's addresses, plus the files Netlify and search engines read
IMG_REF = r'[^"\'\s,)<>]+\.(?:webp|png|jpe?g|gif|svg|ico)'
MARK = '.launch-build'       # dropped in the output folder so a later run knows it may replace it
MARK_TEXT = 'Made by refined-current-site/_build/build.py --launch'


def launch_doc(doc):
    """Review-copy addresses to live ones: /images/ pictures, clean page addresses, root-relative everything
    (the 404 page is served at any depth, so nothing may be relative)."""
    doc = doc.replace(A, '/images/')
    doc = re.sub(r'(?<=["\s,(])' + re.escape(L), '/images/', doc)
    doc = re.sub(r'(href|action)="index\.html(#[^"]*)?"', lambda m: '%s="/%s"' % (m.group(1), m.group(2) or ''), doc)
    doc = re.sub(r'(href|action)="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: '%s="/%s%s"' % (m.group(1), m.group(2), m.group(3) or ''), doc)
    doc = doc.replace('href="site.css?v=', 'href="/site.css?v=').replace('src="site.js?v=', 'src="/site.js?v=')
    doc = doc.replace(FONT_FILE, '/' + FONT_FILE)
    return doc


def site_date():
    """The date the site's source last changed (its last commit), for the sitemap. A rebuild of unchanged pages
    keeps the same date, so search engines can trust it. Falls back to today outside a git checkout."""
    try:
        import subprocess
        d = subprocess.run(['git', '-C', str(REPO), 'log', '-1', '--format=%cs', '--', 'refined-current-site'],
                           capture_output=True, text=True, timeout=20).stdout.strip()
        dirty = subprocess.run(['git', '-C', str(REPO), 'status', '--porcelain', '--', 'refined-current-site'],
                               capture_output=True, text=True, timeout=20).stdout.strip()
        if re.fullmatch(r'\d{4}-\d\d-\d\d', d) and not dirty:
            return d
    except Exception:
        pass
    return TODAY.isoformat()


# Fetch a page as soon as the pointer rests on its link, so it opens at once. Prefetch, not prerender: nothing on the next
# page runs early, so Analytics, Ads and CallRail count only pages that are really opened.
NEXT_PAGE = ('<script type="speculationrules">{"prefetch":[{"where":{"and":[{"href_matches":"/*"},'
             '{"not":{"href_matches":"/thank-you*"}}]},"eagerness":"moderate"}]}</script>')


def launch_js():
    """site.js for the real site: the same file without the block that only the review copy uses."""
    js = (OUT / 'site.js').read_text()
    cut = re.sub(r'\n[ \t]*/\* review-only:start \*/.*?/\* review-only:end \*/[ \t]*\n', '\n', js, flags=re.S)
    if cut == js or 'review copy' in cut:
        sys.exit('site.js: the review-only block is not marked the way the launch build expects.')
    return cut


def ours(folder):
    m = folder / MARK
    return m.is_file() and m.read_text().startswith(MARK_TEXT) and not (folder / '.git').exists()


def write_launch(docs):
    if not (LIVE_REPO / 'favicon.ico').exists() or not (LIVE_REPO / 'images').is_dir():
        sys.exit('No live-site checkout at %s (needed for favicon.ico and the existing images). Pass --live-repo.' % LIVE_REPO)
    if (LIVE_REPO / 'site.css').exists():
        print('WARNING: %s already holds the refined site, so "pictures the site already served" below counts the new ones too.' % LIVE_REPO)
    if DEST.exists() and any(DEST.iterdir()) and not ours(DEST):
        sys.exit('%s is not empty and was not made by this script. Choose an empty or new folder.' % DEST)
    # Everything is written to a folder beside the target and checked there. Only a build that passes replaces the
    # last one, so a failed run never leaves a half-made or wrong site where the launch steps would pick it up.
    stage = DEST.parent / ('.%s.building' % DEST.name)
    if stage.exists():
        if not ours(stage):
            sys.exit('%s is in the way and was not made by this script.' % stage)
        shutil.rmtree(stage)
    (stage / 'images').mkdir(parents=True)
    (stage / MARK).write_text(MARK_TEXT + '. Safe to delete; a rebuild replaces this whole folder.\n')

    def fail(msg):
        shutil.rmtree(stage)
        sys.exit(msg)

    # 1. Pictures. Start from what mindinmotion.tv already serves under /images/, so every picture address that
    #    Google or another site already points at keeps working, then add the ones the new pages use.
    shutil.copytree(LIVE_REPO / 'images', stage / 'images', dirs_exist_ok=True)
    kept = sum(1 for f in (stage / 'images').rglob('*') if f.is_file())
    # Social images use absolute URLs, unlike page-local images.
    used = {f'share/{slug}.jpg': {OUT / 'img' / 'share' / (slug + '.jpg')} for slug in SERVICE_SLUGS}
    for doc in docs.values():
        for sub in re.findall(re.escape(A) + '(' + IMG_REF + ')', doc):
            used.setdefault(sub, set()).add(ASSETS / sub)
        for sub in re.findall(r'(?<=["\s,(])' + re.escape(L) + '(' + IMG_REF + ')', doc):
            used.setdefault(sub, set()).add(OUT / 'img' / sub)
    added = replaced = 0
    for sub, srcs in sorted(used.items()):
        gone = [str(f) for f in srcs if not f.is_file()]
        if gone:
            fail('A page points at a picture that is not there: %s' % ', '.join(gone))
        if len({f.read_bytes() for f in srcs}) > 1:
            fail('Two different pictures would both become /images/%s: %s' % (sub, ', '.join(map(str, srcs))))
        src, dst = sorted(srcs)[0], stage / 'images' / sub
        if dst.exists():
            if dst.read_bytes() == src.read_bytes():
                continue
            replaced += 1
        else:
            added += 1
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)

    # 2. Pages, stylesheet, script, font. The script is the review copy's minus its review-only block, so its
    #    version stamp is taken from what is actually shipped.
    js = launch_js()
    js_v = __import__('hashlib').md5(js.encode()).hexdigest()[:8]
    (stage / 'site.js').write_text(js)
    shutil.copyfile(OUT / 'site.css', stage / 'site.css')
    for name, doc in docs.items():
        (stage / name).write_text(launch_doc(doc).replace('/site.js?v=' + ASSET_V['site.js'], '/site.js?v=' + js_v))
    if SELF_FONT:
        (stage / 'fonts').mkdir()
        shutil.copyfile(OUT / FONT_FILE, stage / FONT_FILE)
        if (OUT / 'fonts' / 'OFL.txt').exists():      # the font's licence travels with it
            shutil.copyfile(OUT / 'fonts' / 'OFL.txt', stage / 'fonts' / 'OFL.txt')

    # 3. The files Netlify and crawlers read.
    for f in ('_redirects', 'robots.txt', 'llms.txt', 'manifest.json'):
        shutil.copyfile(HERE / 'launch' / f, stage / f)
    toml = (HERE / 'launch' / 'netlify.toml').read_text()
    toml = (toml.replace('{{STYLE_SRC}}', '' if SELF_FONT else ' https://fonts.googleapis.com')
                .replace('{{FONT_SRC}}', '' if SELF_FONT else ' https://fonts.gstatic.com')
                .replace('{{FONT_NOTE}}', 'The font is served from this site.' if SELF_FONT else
                         'The font comes from Google Fonts, so its two hosts are allowed for styles and fonts.'))
    (stage / 'netlify.toml').write_text(toml)
    shutil.copyfile(LIVE_REPO / 'favicon.ico', stage / 'favicon.ico')
    # the live sitemap's order, priorities and change frequencies
    smap = [('index', '1.0', 'monthly'), ('about', '0.8', 'monthly'), ('portfolio', '0.9', 'weekly'),
            ('commercial-video-production', '0.9', 'monthly'), ('corporate-video-production', '0.9', 'monthly'),
            ('film-production', '0.9', 'monthly'), ('post-production', '0.8', 'monthly'),
            (ORLANDO, '0.8', 'monthly'), ('contact', '0.7', 'monthly')]
    assert sorted(x[0] for x in smap) == sorted(p['slug'] for p in PAGES if p.get('sitemap', True))
    lastmod = site_date()
    urls = ''.join('  <url>\n    <loc>%s/%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>\n'
                   % (LIVE, '' if slug == 'index' else slug, lastmod, freq, pri) for slug, pri, freq in smap)
    (stage / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)

    # 4. Refuse to finish if anything a visitor, a crawler or the tracking would notice is off.
    problems = []
    flat = lambda t: re.sub(r'\s+', ' ', t)
    for name in docs:
        doc = (stage / name).read_text()
        refs = set(re.findall(r'(?<=["\s,(])/images/' + IMG_REF, doc)) | set(re.findall(re.escape(LIVE) + '(/images/' + IMG_REF + ')', doc))
        for ref in refs:
            if not (stage / ref.lstrip('/')).is_file():
                problems.append('%s: missing %s' % (name, ref))
        if re.search(r'(href|src|action)="(?!https?:|/|#|tel:|mailto:|data:)', doc):
            problems.append('%s: a relative address is left' % name)
        if re.search(r'href="[^"#?]*\.html', doc):
            problems.append('%s: a .html link is left' % name)
        f = flat(doc)
        if f.count(flat(GTAG)) != 1 or not doc.split('<meta charset')[0].rstrip().endswith('</script>') or doc.count('googletagmanager.com/gtag/js') != 1:
            problems.append('%s: the Google tag is not there exactly once, whole, at the top of <head>' % name)
        if f.count(flat(CALLRAIL)) != 1 or doc.count('cdn.callrail.com') != 1:
            problems.append('%s: the CallRail script is not there exactly once, as the live site has it' % name)
        if f.count(flat(CONVERSION)) != (1 if name == 'thank-you.html' else 0) or (doc.count("'conversion'") > 0) != (name == 'thank-you.html'):
            problems.append('%s: the Ads conversion must be on thank-you.html once and nowhere else' % name)
        if ('noindex' in doc) != (name in ('thank-you.html', '404.html')) or 'data-review' in doc:
            problems.append('%s: wrong robots or review setting' % name)
        if doc.count('<form') != doc.count('action="/thank-you"') or doc.count('<form') != doc.count('data-netlify="true"'):
            problems.append('%s: a form does not post to /thank-you as a Netlify form' % name)
        if '/site.js?v=' + js_v not in doc:
            problems.append('%s: does not link the shipped site.js' % name)
    if problems:
        fail('Launch build has problems, nothing was written:\n  ' + '\n  '.join(problems))
    if DEST.exists():
        shutil.rmtree(DEST) if any(DEST.iterdir()) else DEST.rmdir()
    stage.rename(DEST)
    print('launch build in %s: %d pages, %d pictures the site already served, %d added, %d replaced, font %s, sitemap dated %s'
          % (DEST, len(docs), kept, added, replaced, 'from this site' if SELF_FONT else 'from Google Fonts', lastmod))


def main():
    docs = build_docs()
    if LAUNCH:
        write_launch(docs)
        return
    for name, doc in docs.items():
        (OUT / name).write_text(doc)
        print('wrote', name)


if __name__ == '__main__':
    main()
