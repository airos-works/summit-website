"""Exercise the rolling Windows release and its download page."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import sync


def installer(version):
    name = 'Summit-' + version + '-x64-Setup.exe'
    return {'name': name, 'state': 'uploaded', 'created_at': '2026-12-11T00:00:00Z',
            'size': 1048576, 'digest': 'sha256:' + 'a' * 64,
            'browser_download_url': f'https://github.com/{sync.REPO}/releases/download/latest-windows/{name}'}


class WindowsRelease(unittest.TestCase):
    signed = 'The installer has a timestamped Authenticode signature from **Test & Co.**.\r\n'

    def setUp(self):
        self.current = installer('0.1.23.1')
        self.data = {
            'body': 'Built from ' + 'b' * 40 + ' for Windows.\r\n| ' +
                    self.current['name'] + ' | `' + 'a' * 64 + '` |\r\n',
            'assets': [installer('0.1.22.1'), self.current, installer('0.1.24.1')],
        }

    def test_only_announced_build(self):
        release = sync.windows_release(self.data)
        self.assertEqual(release['commit'], 'bbbbbbb')
        self.assertEqual(release['published'], self.current['created_at'])
        self.assertEqual([a['file'] for a in release['assets']], [self.current['name']])

    def test_bad_metadata(self):
        for key, value in [('state', 'new'), ('size', 0), ('digest', 'sha256:' + 'f' * 64),
                           ('browser_download_url', 'https://example.org/installer.exe')]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                sync.windows_release(dict(self.data, assets=[dict(self.current, **{key: value})]))
        for body in ('', self.data['body'] * 2, self.data['body'].replace('23', '023')):
            with self.assertRaises(ValueError):
                sync.windows_release(dict(self.data, body=body))

    def test_rerun_of_same_commit(self):
        with patch.dict(os.environ, SUMMIT_WINDOWS_VERSION='0.1.23.2'):
            with self.assertRaisesRegex(ValueError, 'waiting for'):
                sync.windows_release(self.data)
            self.data['body'] = self.data['body'].replace('0.1.23.1', '0.1.23.2')
            self.data['assets'].append(installer('0.1.23.2'))
            release = sync.windows_release(self.data)
            self.assertEqual(release['assets'][0]['version'], '0.1.23.2')

    def test_tested_publisher_and_digest(self):
        signed = dict(self.data, body=self.data['body'] + self.signed)
        with patch.dict(os.environ, SUMMIT_TESTED_INSTALLER_SHA256='a'*64, SUMMIT_TESTED_PUBLISHER='Test & Co.'):
            self.assertEqual(sync.windows_release(signed)['assets'][0]['publisher'], 'Test & Co.')
            with self.assertRaises(ValueError):
                sync.windows_release(self.data)
            for suffix in (self.signed * 2, self.signed.replace('Test', 'Other'), self.signed.replace('Test', '<i>')):
                with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                    sync.windows_release(dict(self.data, body=self.data['body'] + suffix))
        with patch.dict(os.environ, SUMMIT_TESTED_INSTALLER_SHA256='d'*64):
            with self.assertRaises(ValueError):
                sync.windows_release(signed)
        with self.assertRaises(ValueError):
            sync.windows_release(dict(signed, assets=[dict(self.current, digest=None)]))

    def test_site(self):
        source = sync.OUT.parents[1]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for folder in ('scripts', 'data', 'content', 'static'):
                shutil.copytree(source / folder, root / folder)
            snapshot = root / 'data/releases.json'
            data = json.loads(snapshot.read_text())
            data['releases'].pop('latest-windows', None)
            for available, signed in ((False, False), (True, False), (True, True)):
                if signed:
                    self.data['body'] += self.signed
                if available:
                    data['releases']['latest-windows'] = sync.windows_release(self.data)
                snapshot.write_text(json.dumps(data))
                for script in ('build.py', 'check.py'):
                    subprocess.run([sys.executable, root / 'scripts' / script], cwd=root, check=True)
                page = (root / 'dist/download/index.html').read_text()
                for html in (page, (root / 'dist/index.html').read_text()):
                    self.assertIn('docs/windows.md#code-signing-policy">Code signing policy</a>', html)
                self.assertEqual('subject to approval' in page, available and not signed)
                self.assertEqual('Digital Signatures' in page, signed)
                self.assertEqual(page.count('id="windows"'), 1)
                self.assertEqual(page.count(self.current['browser_download_url']), int(available))
                self.assertEqual('a' * 64 in page, available)
                self.assertEqual('unknown publisher' in page, available and not signed)
                self.assertEqual('Test &amp; Co.' in page, signed)
                self.assertEqual('SmartScreen' in page, signed)
                self.assertNotIn('Summit-0.1.24.1', page)


if __name__ == '__main__':
    unittest.main()
