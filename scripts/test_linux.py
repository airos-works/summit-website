"""The Linux packages of the rolling latest-linux release, and both states of the download page."""
import json
import re
from fnmatch import fnmatch
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sync

VERSION = '0.1.0.git20261215.1531'
FILES = [f'summit-browser{p}_{VERSION}-1_{a}.deb' for p in ('', '-gnome', '-kde') for a in ('amd64', 'arm64')] + \
        [f'summit-browser{p}-{VERSION}-1.{a}.rpm' for p in ('', '-gnome', '-kde') for a in ('x86_64', 'aarch64')] + \
        [f'Summit-{VERSION}-{a}.AppImage' for a in ('x86_64', 'aarch64')]
# Files of the release that are not packages to offer: the debug information, the AppImages'
# update files and the apt repository.
OTHER = [f'summit-browser-debug-{VERSION}-x86_64.tar.xz', f'Summit-{VERSION}-x86_64.AppImage.zsync',
         f'Summit-{VERSION}-aarch64.AppImage.zsync', 'InRelease', 'Packages.xz', 'Release.gpg',
         'SHA256SUMS', 'SHA256SUMS.minisig', 'summit-browser.asc', 'summit-browser.gpg']


def release_data():
    assets = [{'name': name, 'size': 1048576 * (i + 1), 'digest': 'sha256:' + f'{i:x}' * 64,
               'browser_download_url': f'https://github.com/{sync.REPO}/releases/download/latest-linux/{name}'}
              for i, name in enumerate(FILES + OTHER)]
    return {'body': 'Built by CI from abcdef1 on 2026-12-15.\n', 'target_commitish': 'main', 'published_at': '2026-12-15T19:48:02Z',
            'html_url': f'https://github.com/{sync.REPO}/releases/tag/latest-linux', 'assets': assets}


class LinuxRelease(unittest.TestCase):
    def test_package_names(self):
        self.assertEqual(sync.package(f'summit-browser-gnome_{VERSION}-1_amd64.deb'), ('summit-browser-gnome', VERSION, 'x86_64'))
        self.assertEqual(sync.package(f'summit-browser-{VERSION}-1.aarch64.rpm'), ('summit-browser', VERSION, 'arm64'))
        self.assertEqual(sync.package(f'Summit-{VERSION}-aarch64.AppImage'), ('summit-appimage', VERSION, 'arm64'))
        self.assertEqual(sync.package(f'Summit-{VERSION}-x86_64.AppImage'), ('summit-appimage', VERSION, 'x86_64'))
        for name in OTHER:
            self.assertEqual(sync.package(name), (None, None, None), name)

    def test_release(self):
        with patch.object(sync, 'api', return_value=release_data()):
            release = sync.release('latest-linux')
        self.assertEqual(release['commit'], 'abcdef1')
        self.assertEqual(sorted(a['file'] for a in release['assets']), sorted(FILES))
        self.assertTrue(all(len(a['sha256']) == 64 for a in release['assets']))
        self.assertEqual({a['arch'] for a in release['assets']}, {'x86_64', 'arm64'})

    def test_site(self):
        with patch.object(sync, 'api', return_value=release_data()):
            linux = sync.release('latest-linux')
        source = sync.OUT.parents[1]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for folder in ('scripts', 'data', 'content', 'static'):
                shutil.copytree(source / folder, root / folder)
            snapshot = root / 'data/releases.json'
            data = json.loads(snapshot.read_text())
            data['releases'].pop('latest-linux', None)
            for available in (False, True):
                if available:
                    data['releases']['latest-linux'] = linux
                snapshot.write_text(json.dumps(data))
                for script in ('build.py', 'check.py'):
                    subprocess.run([sys.executable, root / 'scripts' / script], cwd=root, check=True)
                page = (root / 'dist/download/index.html').read_text()
                self.assertEqual(page.count('id="linux"'), 1)
                self.assertEqual('class="dl-card" id="linux"' in page, available)
                self.assertEqual(page.count('id="appimage"'), int(available))
                if available:
                    buttons = re.findall(r'<strong>([^<]+)</strong><div class="cmd">.*?data-copy="(sudo (?:dnf|apt) install [^"]+)"', page)
                    self.assertEqual(len(buttons), 12)
                    for label, command in buttons:
                        names = ['summit-browser']
                        if label in ('GNOME', 'Both interfaces'):
                            names.append('summit-browser-gnome')
                        if label in ('KDE Plasma', 'Both interfaces'):
                            names.append('summit-browser-kde')
                        packages = command.split()[3:]
                        if packages[0].startswith('./'):
                            fmt = 'rpm' if command.startswith('sudo dnf') else 'deb'
                            for arch in ('x86_64', 'arm64'):
                                matches = [a['package'] for pattern in packages for a in linux['assets']
                                           if a['arch'] == arch and a['file'].endswith('.' + fmt)
                                           and fnmatch('./' + a['file'], pattern)]
                                self.assertEqual(matches, names, command)
                        else:
                            self.assertEqual(packages, names, command)
                for name in FILES:
                    self.assertEqual(page.count(f'/latest-linux/{name}"'), int(available), name)
                self.assertNotIn('debug', page.split('id="linux"')[1].split('</section>')[0])


if __name__ == '__main__':
    unittest.main()
