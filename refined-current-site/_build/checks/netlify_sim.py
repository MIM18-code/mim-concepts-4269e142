#!/usr/bin/env python3
"""A small stand-in for Netlify, to check a publish folder locally: pretty URLs, _redirects, netlify.toml
redirects and headers, trailing-slash 301s and the 404 page. usage: netlify_sim.py <folder> <port>"""
import fnmatch, os, re, sys, tomllib
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, unquote

ROOT, PORT = os.path.abspath(sys.argv[1]), int(sys.argv[2])
rules = []      # (from, to, status)
for line in open(os.path.join(ROOT, '_redirects')):
    line = line.split('#')[0].split()
    if len(line) >= 3:
        rules.append((line[0], line[1], int(line[2].rstrip('!'))))
toml = tomllib.load(open(os.path.join(ROOT, 'netlify.toml'), 'rb'))
for r in toml.get('redirects', []):
    rules.append((r['from'], r['to'], r['status']))
headers = [(h['for'], h['values']) for h in toml.get('headers', [])]


def match(pat, path):
    if pat.endswith('/*'):
        return path == pat[:-2] or path.startswith(pat[:-1])
    return path == pat


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def log_message(self, *a):
        pass

    def extra(self, path):
        for pat, vals in headers:
            if fnmatch.fnmatchcase(path, pat) or (pat == '/*'):
                for k, v in vals.items():
                    self.send_header(k, v)

    def end_headers(self):
        self.extra(self._path)
        super().end_headers()

    def serve(self, rel, status=200):
        full = os.path.join(ROOT, rel)
        data = open(full, 'rb').read()
        self.send_response(status)
        self.send_header('Content-Type', self.guess_type(full))
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(data)

    def do_POST(self):
        # Netlify accepts a form post at any path and then serves that path
        self.rfile.read(int(self.headers.get('Content-Length', 0)))
        self.do_GET()

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        self._path = path
        for frm, to, st in rules:
            if match(frm, path):
                if st in (301, 302):
                    self.send_response(st); self.send_header('Location', to); self.send_header('Content-Length', '0'); self.end_headers(); return
                if st == 404:
                    return self.serve('404.html', 404)
        if path != '/' and path.endswith('/') and os.path.isfile(os.path.join(ROOT, path.strip('/') + '.html')):
            self.send_response(301); self.send_header('Location', path.rstrip('/')); self.send_header('Content-Length', '0'); self.end_headers(); return
        rel = path.lstrip('/')
        for cand in ([rel] if rel else []) + [rel + '.html' if rel else 'index.html', os.path.join(rel, 'index.html')]:
            if os.path.isfile(os.path.join(ROOT, cand)) and not os.path.basename(cand).startswith(('_', '.')) and cand != 'netlify.toml':
                return self.serve(cand)
        self.serve('404.html', 404)


ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
