#!/usr/bin/env python3
"""Refresh data/releases.json from Summit's public GitHub releases.

`latest` holds the air/OS packages (x86_64 and arm64), `latest-haiku` the
packages for a stock Haiku R1/beta6. Uses GH_TOKEN / GITHUB_TOKEN when set,
or the signed-in `gh` CLI; without either it reads the API anonymously. When
GitHub cannot be reached the committed snapshot is kept, so the site always
builds.

`--strict` fails instead of keeping the snapshot, and `--commit SHA` also
fails unless the `latest` release was built from that commit. Summit's CI
uses both (airos-ci `summit/update-website.sh`) right after it publishes: it
commits the new snapshot here, and that push deploys the site.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPO = 'airos-works/summit'
TAGS = ['latest', 'latest-haiku']
OUT = Path(__file__).resolve().parent.parent / 'data' / 'releases.json'


def api(path):
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not token and shutil.which('gh'):
        try:
            token = subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True, check=True).stdout.strip()
        except (subprocess.CalledProcessError, OSError):
            token = None
    request = urllib.request.Request(f'https://api.github.com/{path}', headers={
        'Accept': 'application/vnd.github+json', 'User-Agent': 'summitbrowser-website'})
    if token:
        request.add_header('Authorization', f'Bearer {token}')
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def package(name):
    """summit_webkit-1.10.1.git20261127.0728-1-x86_64.hpkg -> (summit_webkit, 1.10.1..., x86_64)."""
    m = re.match(r'^(.+?)-(\d[^-]*)-(\d+)-([a-z0-9_]+)\.hpkg$', name)
    return (m.group(1), m.group(2), m.group(4)) if m else (None, None, None)


def release(tag):
    data = api(f'repos/{REPO}/releases/tags/{tag}')
    sums = {}
    for line in (data.get('body') or '').splitlines():
        m = re.match(r'^\|\s*(\S+\.hpkg)\s*\|\s*`([0-9a-f]{64})`\s*\|', line)
        if m:
            sums[m.group(1).replace('~', '.')] = m.group(2)
    commit = data.get('target_commitish') or ''
    m = re.search(r'from ([0-9a-f]{7,40})', data.get('body') or '')
    if m:
        commit = m.group(1)
    assets = []
    for asset in data.get('assets', []):
        name, version, arch = package(asset['name'])
        if not name:
            continue
        assets.append({'file': asset['name'], 'package': name, 'version': version, 'arch': arch,
                       'size': asset['size'], 'url': asset['browser_download_url'],
                       'sha256': sums.get(asset['name'])})
    assets.sort(key=lambda a: (a['arch'], a['package']))
    return {'tag': tag, 'published': data.get('published_at'), 'commit': commit[:7],
            'url': data.get('html_url'), 'assets': assets}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--strict', action='store_true', help='fail when the releases cannot be read')
    parser.add_argument('--commit', metavar='SHA', help='fail unless the latest release was built from SHA')
    args = parser.parse_args()
    try:
        releases = {tag: release(tag) for tag in TAGS}
        for tag, data in releases.items():
            if not data['assets']:
                raise RuntimeError(f'release {tag} has no packages')
    except Exception as error:  # network, rate limit, missing release
        if args.strict or args.commit:
            print(f'sync: {error}', file=sys.stderr)
            return 1
        print(f'sync: keeping the committed snapshot ({error})', file=sys.stderr)
        return 0
    built = releases['latest']['commit']
    if args.commit and not (built and args.commit.startswith(built)):
        print(f'sync: the latest release is from {built or "?"}, not {args.commit[:7]}', file=sys.stderr)
        return 1
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    if old.get('releases') == releases:
        print('sync: releases unchanged')
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({'fetched': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                               'releases': releases}, indent=1) + '\n')
    print(f'sync: wrote {OUT}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
