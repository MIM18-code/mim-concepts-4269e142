#!/usr/bin/env python3
"""Check the generated demo (default) or a --launch output directory. No network requests."""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# Counts in the December 3 demo at 5e4e973, using the phrases in SEO-CHANGES.md, lowered on December 26 where
# Victor's notes took words out: the footer's tagline and "Baltimore" label (every page), the live wording that came
# back on Corporate, and the four featured projects and live intro on Portfolio.
# Count substrings, so e.g. "commercial" includes "commercials" as in the consultant's table.
MINIMUMS = {
    'index': {'video production': 2, 'Baltimore': 4, 'commercials': 1, 'corporate videos': 1},
    'commercial-video-production': {'commercial video production': 1, 'commercial': 8, 'broadcast': 2,
                                    'YouTube pre-roll': 1, 'ad agencies': 1, 'campaign': 3, 'Baltimore': 2},
    'corporate-video-production': {'corporate video production': 1, 'corporate video': 2, 'training': 2,
                                   'recruitment videos': 1, 'internal communications': 1, 'nonprofits': 2,
                                   'Johns Hopkins': 4, 'Mid-Atlantic': 2, 'Baltimore': 3},
    'film-production': {'film production company': 1, 'film production companies in Baltimore': 1,
                        'Maryland': 1, 'feature films': 3, 'East Coast': 1, 'Baltimore': 3},
    'post-production': {'post-production': 8, 'editing': 3, 'color grading': 5, 'VFX': 5,
                        'motion graphics': 3, 'DaVinci Resolve': 3, 'Baltimore': 3},
    'orlando-commercial-video-production': {'Orlando': 8, 'Orlando video production': 1, 'Central Florida': 2, 'commercial': 5,
                                            'corporate video': 2, 'Baltimore': 3},
    'about': {'video production company': 1, 'Johns Hopkins': 5, 'Baltimore': 6},
    'portfolio': {'video production': 1, 'commercial': 5, 'Johns Hopkins': 5, 'Maryland': 12, 'Baltimore': 1},
    'contact': {'video production': 1, 'quote': 9, 'Mid-Atlantic': 2, 'Baltimore': 4},
}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.source = path.read_text(encoding='utf-8')
        self.text = []
        self.links = []
        self.grids = {}
        self.features = []
        self.current_grid = None
        self.categories = set()
        self.feed(self.source.split('<body>', 1)[1].split('</body>', 1)[0])
        self.body = ' '.join(' '.join(self.text).split())

    def handle_data(self, data):
        self.text.append(data)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'ul' and 'grid' in a.get('class', '').split():
            self.current_grid = a.get('id')
            if self.current_grid:
                self.grids[self.current_grid] = {}
        if tag == 'li':
            self.categories = set(a.get('data-cats', '').split())
        if tag == 'a':
            href = a['href']
            self.links.append(href)
            if not self.current_grid and 'tile-frame' in a.get('class', '').split():
                self.features.append(href)
            if self.current_grid and 'tile-frame' in a.get('class', '').split():
                self.grids[self.current_grid][href] = self.categories

    def handle_endtag(self, tag):
        if tag == 'ul':
            self.current_grid = None


def check(folder):
    failures = []

    def require(condition, label):
        if not condition:
            failures.append(label)

    pages = {name: Page(folder / (name + '.html')) for name in [*MINIMUMS, 'thank-you']}
    for name, page in pages.items():
        counts = []
        for phrase, minimum in MINIMUMS.get(name, {}).items():
            hits = page.body.casefold().count(phrase.casefold())
            require(hits >= minimum, f'{name}: "{phrase}" fell from {minimum} to {hits}')
            counts.append(f'{phrase} {hits}')
        if counts:
            print(f'{name} ({len(page.body.split())} words): ' + ', '.join(counts))
        require(not re.search(r'quote (?:in|within) 24 hours', page.source, re.I),
                f'{name}: promises a quote in 24 hours')
        if name in ('index', 'contact', 'thank-you', 'film-production', 'commercial-video-production',
                    'corporate-video-production', 'orlando-commercial-video-production', 'portfolio'):
            require('reply within 24 hours' in page.body, f'{name}: missing reply time')

    home, work = pages['index'], pages['portfolio']
    require(len(home.grids['home-grid']) == 4, 'Home should feature four projects')
    require(len(work.features) == 4, 'Portfolio should have the four live write-ups')
    featured = [*home.grids['home-grid'], *work.features]
    all_work = work.grids['all-grid']
    require(set(featured) <= all_work.keys(), 'All Work is missing a featured project')
    require(any(h in ('portfolio.html#h-all', '/portfolio#h-all') for h in home.links),
            'Missing All Work shortcut')
    require(pages['contact'].links.count('#h-form') == 2, 'Both quote links must stay on Contact')
    for category in ('corporate', 'commercial'):
        samples = pages[category + '-video-production'].grids['work-grid']
        for url in samples:
            require(category in all_work.get(url, set()), f'Missing from {category} filter: {url}')

    schema = json.loads(work.source.split('<script type="application/ld+json">')[1].split('</script>')[0])
    videos = next(obj for obj in schema['@graph'] if obj['@type'] == 'ItemList')['itemListElement']
    require(len(videos) == 8, 'Expected eight videos in Portfolio structured data')
    for video in videos:
        require(video.get('embedUrl') and 'contentUrl' not in video, f'Check video URLs for {video["name"]}')
    if failures:
        sys.exit('Failed checks:\n' + '\n'.join(failures))
    print(f'Passed {sum(map(len, MINIMUMS.values()))} phrase checks and the quote, link and portfolio checks.')


if __name__ == '__main__':
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2])
