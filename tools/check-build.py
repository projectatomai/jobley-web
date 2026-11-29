#!/usr/bin/env python3
"""Check a fresh static Jobley build; does not contact external services."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

out = Path(__file__).resolve().parents[1] / 'dist'

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        assert tag != 'form', 'The source preview must not render submission forms'
        for key in ('src', 'href'):
            v = a.get(key)
            if v and (v.startswith('/') and not v.startswith('//') or v.startswith('#')):
                self.refs.append(urlsplit(v))

def file_for(path):
    file = out / path.lstrip('/')
    return file / 'index.html' if file.is_dir() else file

pages = {}
for file in sorted(out.rglob('*.html')):
    p = Page()
    p.feed(file.read_text(encoding='utf-8'))
    pages[file] = p
for file, page in pages.items():
    for url in page.refs:
        dest = file_for(url.path) if url.path else file
        assert dest.is_file(), f'{file.relative_to(out)}: missing {url.geturl()}'
        if url.fragment and dest in pages:
            assert url.fragment in pages[dest].ids, f'{file.relative_to(out)}: broken anchor {url.geturl()}'

for route in ('/', '/volunteer/', '/careers/', '/help/'):
    assert file_for(route) in pages, f'Missing public route: {route}'
assert len(json.loads((out/'assets/career-directory.json').read_text())['careers']) == 848
assert not (out/'api').exists() and not (out/'moderators').exists()
print(f'Checked {len(pages):,} HTML pages and their internal links; 848 career entries; no submission forms or admin routes.')
