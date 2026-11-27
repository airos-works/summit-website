#!/usr/bin/env python3
"""Check dist/: every internal link and anchor resolves, every image and
stylesheet exists, images have alt text, and nothing is loaded from another
site (links out are fine; scripts, styles, fonts and images are not)."""
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

DIST = Path(__file__).resolve().parent.parent / 'dist'
BASE = os.environ.get('BASE_PATH', '').rstrip('/')


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.problems = set(), [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids:
                self.problems.append(f'duplicate id {a["id"]}')
            self.ids.add(a['id'])
        if tag == 'a' and a.get('href'):
            self.refs.append(('link', a['href']))
        if tag in ('img', 'script') and a.get('src'):
            self.refs.append(('load', a['src']))
        if tag == 'link' and a.get('href') and a.get('rel') in ('stylesheet', 'icon', 'apple-touch-icon'):
            self.refs.append(('load', a['href']))
        if tag == 'img' and a.get('alt') is None:
            self.problems.append(f'image without alt: {a.get("src")}')


def target(url, page_path):
    parts = urlsplit(url)
    path = parts.path
    if not path:
        return page_path, parts.fragment
    if not path.startswith('/'):
        path = str((page_path.parent / path).resolve().relative_to(DIST.resolve()))
        path = '/' + path
    if BASE and path.startswith(BASE):
        path = path[len(BASE):] or '/'
    file = DIST / path.lstrip('/')
    if path.endswith('/'):
        file = file / 'index.html'
    return file, parts.fragment


def main():
    pages = {}
    for f in DIST.rglob('*.html'):
        p = Page()
        p.feed(f.read_text())
        pages[f.resolve()] = p
    problems = []
    for f, p in pages.items():
        rel = f.relative_to(DIST.resolve())
        problems += [f'{rel}: {x}' for x in p.problems]
        for kind, url in p.refs:
            if url.startswith(('mailto:', 'data:')):
                continue
            if re.match(r'^[a-z]+://', url):
                if kind == 'load':
                    problems.append(f'{rel}: loads from another site: {url}')
                continue
            file, fragment = target(url, f)
            file = file.resolve()
            if not file.exists():
                problems.append(f'{rel}: missing {url}')
            elif fragment and file.suffix == '.html' and fragment not in pages[file].ids:
                problems.append(f'{rel}: missing anchor {url}')
    for p in problems:
        print(p)
    print(f'checked {len(pages)} pages: {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
