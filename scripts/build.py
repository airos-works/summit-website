#!/usr/bin/env python3
"""Build summitbrowser.works into dist/.

Static HTML from content/*.json and data/releases.json. No framework, no
third-party fonts or scripts; the small site.js only adds the theme switch,
tabs and copy buttons, and every page works without it.

BASE_PATH (for a GitHub project URL such as /summit-website) prefixes every
internal link; SITE_URL sets the canonical URL, sitemap and social metadata.
"""
import html
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codecs_page  # noqa: E402
import migrate_pages  # noqa: E402
import privacy_page  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
BASE = os.environ.get('BASE_PATH', '').rstrip('/')
SITE_URL = (os.environ.get('SITE_URL') or 'https://summitbrowser.works').rstrip('/')
# Pages reports http:// until HTTPS is enforced; the site is always served over HTTPS.
SITE_URL = re.sub(r'^http://', 'https://', SITE_URL)
DOMAIN = 'summitbrowser.works'

REPO = 'https://github.com/airos-works/summit'
DOCS = REPO + '/blob/main/'
ISSUES = REPO + '/issues'
AIROS = 'https://airos.works'
HAIKU = 'https://www.haiku-os.org'
REDDIT = 'https://www.reddit.com/r/air_os/'

FEATURES = json.loads((ROOT / 'content' / 'features.json').read_text())
COMPAT = json.loads((ROOT / 'content' / 'compatibility.json').read_text())
RELEASES = json.loads((ROOT / 'data' / 'releases.json').read_text())['releases']
CATS = FEATURES['categories']
CAT = {c['id']: c for c in CATS}

e = html.escape


def u(path):
    """Internal link, with the base path."""
    return BASE + path


def asset(name):
    return u('/assets/' + name)


def doc(path):
    return path if path.startswith('http') else DOCS + path


def day(iso):
    d = datetime.strptime(iso[:10], '%Y-%m-%d')
    return f'{d.day} {d:%B %Y}'


# ---------------------------------------------------------------- icons

ICONS = {
    'tabs': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M3 11h18M7 7V5.5A1.5 1.5 0 0 1 8.5 4h3A1.5 1.5 0 0 1 13 5.5V7"/>',
    'puzzle': '<path d="M9.5 4.5a2 2 0 1 1 4 0V6H17a1 1 0 0 1 1 1v3.5h-.5a2 2 0 1 0 0 4h.5V18a1 1 0 0 1-1 1h-3.5v-.5a2 2 0 1 0-4 0v.5H6a1 1 0 0 1-1-1v-3.5h.5a2 2 0 1 0 0-4H5V7a1 1 0 0 1 1-1h3.5z"/>',
    'shield': '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.3-7.5 9.5-4.3-1.2-7.5-4.9-7.5-9.5V6z"/><path d="M9 12l2.2 2.2L15.5 10"/>',
    'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.3-6 6.5-6s5.9 2.4 6.5 6"/><path d="M16 4.7a3.5 3.5 0 0 1 0 6.6M18 14.4c1.9.9 3.1 2.9 3.5 5.6"/>',
    'book': '<path d="M12 6.5C10 5 7 4.5 3.5 4.5v13c3.5 0 6.5.5 8.5 2 2-1.5 5-2 8.5-2v-13C17 4.5 14 5 12 6.5z"/><path d="M12 6.5v13"/>',
    'play': '<rect x="2.5" y="5" width="19" height="14" rx="3"/><path d="M10 9.2v5.6l4.8-2.8z"/>',
    'cube': '<path d="M12 2.8l8 4.6v9.2l-8 4.6-8-4.6V7.4z"/><path d="M4 7.4l8 4.6 8-4.6M12 12v9.2"/>',
    'usb': '<path d="M12 21V4M9.5 6.5L12 3l2.5 3.5"/><path d="M12 15.5l-5-2.5V10M12 13l5-2.5V8"/><circle cx="7" cy="9" r="1.3"/><rect x="15.7" y="5.7" width="2.6" height="2.6"/>',
    'code': '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4.5l-3 15"/>',
    'refresh': '<path d="M20 11.5A8 8 0 0 0 6 6.6L4 8.5M4 4v4.5h4.5M4 12.5a8 8 0 0 0 14 4.9l2-1.9M20 20v-4.5h-4.5"/>',
    'phone': '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    'monitor': '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    'leaf': '<path d="M4.5 19.5C4.5 11 9.5 5 20 4c-.8 10.5-6.8 15.5-15.5 15.5z"/><path d="M4.5 19.5l8.5-8.5"/>',
    'terminal': '<rect x="2.5" y="4" width="19" height="16" rx="2"/><path d="M6.5 9l3 3-3 3M12.5 15h5"/>',
    'window': '<rect x="2.5" y="4" width="19" height="16" rx="2"/><path d="M2.5 8.5h19M5.7 6.25h.01M8.2 6.25h.01M10.7 6.25h.01"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'external': '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'download': '<path d="M12 4v11M7 10.5l5 5 5-5M5 19.5h14"/>',
    'chip': '<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9.5 9.5h5v5h-5zM9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
    'gauge': '<path d="M4.2 17.5a9 9 0 1 1 15.6 0"/><path d="M12 13.5l4-5"/><circle cx="12" cy="14" r="1.2"/>',
    'peak': '<path d="M2.5 20l7-12 3.5 5.5 2.5-3.5 6 10z"/><path d="M9.5 8V3.5l3.5 1.4-3.5 1.4"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"/>',
    'moon': '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
    'copy': '<rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5V6a1.5 1.5 0 0 0-1.5-1.5H6A1.5 1.5 0 0 0 4.5 6v8A1.5 1.5 0 0 0 6 15.5h2.5"/>',
    'spark': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
    'link': '<path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/>',
    'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.6 3.5 5.4 3.5 8.5s-1.1 5.9-3.5 8.5c-2.4-2.6-3.5-5.4-3.5-8.5s1.1-5.9 3.5-8.5z"/>',
    'fingerprint': '<path d="M6.5 18.5c1-1.8 1.5-4 1.5-6.5a4 4 0 0 1 8 0c0 1.5-.1 3-.4 4.4"/><path d="M12 12c0 3.4-.8 6.3-2.3 8.5"/><path d="M4.5 9.5A8 8 0 0 1 19.6 9M19.9 13c-.1 2.6-.6 5-1.5 7"/>',
    'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
    'key': '<circle cx="8" cy="12" r="4"/><path d="M12 12h8.5M17.5 12v3M20.5 12v2.5"/>',
    'trash': '<path d="M4.5 7h15M9.5 7V4.5h5V7M6.5 7l1 13h9l1-13M10 11v5.5M14 11v5.5"/>',
    'onion': '<path d="M12 3.5c-1 2.4-6.5 5-6.5 10a6.5 6.5 0 0 0 13 0c0-5-5.5-7.6-6.5-10z"/><path d="M12 8c-.8 1.6-3.5 3.5-3.5 6a3.5 3.5 0 0 0 7 0c0-2.5-2.7-4.4-3.5-6z"/>',
    'cloud': '<path d="M7 18.5h10.5a4 4 0 0 0 .7-7.94A6 6 0 0 0 6.7 9.06 4.75 4.75 0 0 0 7 18.5z"/><path d="M9.5 14.5h5M12.5 12.5l2 2-2 2"/>',
    'chart': '<path d="M4 20V11M10 20V5M16 20v-7M2.5 20.5h19"/>',
    'cookie': '<path d="M20.5 12.5A8.5 8.5 0 1 1 11.5 3.5a3 3 0 0 0 4 4 3 3 0 0 0 5 5z"/><circle cx="9" cy="10" r=".9"/><circle cx="14.5" cy="15" r=".9"/><circle cx="8.5" cy="15.5" r=".9"/>',
    'alert': '<path d="M12 3.5l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>',
}

GITHUB = ('<svg class="gh" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
          '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 '
          '2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 '
          '2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 '
          '1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')


def icon(name, cls='icon'):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def ext(url, text, cls='text-link'):
    return f'<a class="{cls}" href="{e(url)}">{text}<span class="sr"> (opens GitHub)</span></a>' if 'github.com' in url else f'<a class="{cls}" href="{e(url)}">{text}</a>'


def eyebrow(text, tag='p'):
    return f'<{tag} class="eyebrow"><span class="peak-mark" aria-hidden="true"></span>{text}</{tag}>'


# ---------------------------------------------------------------- platforms

PLATFORMS = [
    {'id': 'airos', 'name': 'air/OS', 'icon': 'monitor', 'logo': 'airos.svg', 'status': 'available', 'arch': 'x86-64 · ARM64',
     'text': 'The full experience: Summit is the default browser in every air/OS image, with GPU rendering, high-density screens, hardware video decoding and Web Bluetooth.'},
    {'id': 'haiku', 'name': 'Haiku', 'icon': 'leaf', 'logo': 'haiku.svg', 'status': 'available', 'arch': 'R1/beta6 x86-64 · ARM64 nightly',
     'text': 'The same browser for a stock Haiku installation: R1/beta6 on x86-64, the nightly on ARM64. Pages are drawn on the CPU, since stock Haiku has no 3D drivers.'},
    {'id': 'android', 'name': 'Android', 'icon': 'phone', 'logo': 'android.svg', 'status': 'next',
     'text': 'The first port. Summit’s touch layouts for phones and tablets already run on air/OS Mobile.'},
    {'id': 'linux', 'name': 'Linux', 'icon': 'terminal', 'logo': 'linux.svg', 'status': 'soon',
     'text': 'A desktop port to follow Android. Summit’s portable core is already built and tested on Linux.'},
    {'id': 'windows', 'name': 'Windows', 'icon': 'window', 'logo': 'windows.svg', 'status': 'soon',
     'text': 'A native desktop version for 64-bit Windows.'},
]
PLAT = {p['id']: p for p in PLATFORMS}
# Android is available from its first published build (the rolling latest-android
# release, data/releases.json); until then it stays the next port.
ANDROID = RELEASES.get('latest-android')
if ANDROID:
    PLAT['android'].update(status='available', arch='Android 13 or later · ARM64 · x86-64',
                           text='Summit for phones, tablets and foldables: the same WebKit engine, extensions and blocker as on air/OS, under a native Android interface.')
    PLAT['linux']['status'] = 'next'
WINDOWS = RELEASES.get('latest-windows')
if WINDOWS:
    PLAT['windows'].update(status='available', arch='Windows 10 and 11 · x86-64',
                           text='A native Windows desktop preview with an offline installer and automatic updates.')
# Linux is available from its first published build (the rolling latest-linux
# release: .deb and .rpm packages, which CI also serves as an apt and a dnf
# repository, and AppImages for the other distributions).
LINUX = RELEASES.get('latest-linux')
if LINUX:
    linux_systems = 'Ubuntu · Debian · Fedora' + (' · AppImage' if any(a['package'] == 'summit-appimage' for a in LINUX['assets']) else '')
    PLAT['linux'].update(status='available', arch=f'{linux_systems} · x86-64 · ARM64',
                         text='Summit for the Linux desktop: the same WebKit engine and browser core under a native GNOME (GTK 4) or KDE Plasma (Qt 6) interface, with GPU rendering and hardware video decoding.')
PLATFORMS.sort(key=lambda platform: platform['status'] != 'available')


def platform_names(names):
    if len(names) < 2:
        return ''.join(names)
    return ', '.join(names[:-1]) + ' and ' + names[-1]


AVAILABLE = [p['name'] for p in PLATFORMS if p['status'] == 'available']
ALL_AVAILABLE = len(AVAILABLE) == len(PLATFORMS)
UPCOMING = [p['name'] for p in PLATFORMS if p['status'] != 'available']
TODAY = platform_names(AVAILABLE)
COMING = platform_names(UPCOMING)
NEXT = f'{COMING} {"is" if len(UPCOMING) == 1 else "are"} coming soon.' if UPCOMING else ''


def plogo(p, cls=''):
    """The platform's own logo."""
    if isinstance(p, str):
        p = PLAT[p]
    if not p.get('logo'):
        return icon(p['icon'], ('icon ' + cls).strip())
    return f'<img class="plogo logo-{p["id"]} {cls}" src="{asset("logos/" + p["logo"])}" alt="" loading="lazy">'


STATUS = {'available': 'Available', 'next': 'Coming soon · next', 'soon': 'Coming soon'}


def platform_strip():
    chips = []
    for p in PLATFORMS:
        live = p['status'] == 'available'
        label = 'Available' if live else 'Coming soon'
        chips.append(f'<li class="pchip {"live" if live else "soon"}"><a href="{u("/platforms/")}#{p["id"]}">{plogo(p)}'
                     f'<span class="pname">{p["name"]}</span><span class="pstatus">{label}</span></a></li>')
    return f'<ul class="platform-strip" aria-label="Platforms">{"".join(chips)}</ul>'


# ---------------------------------------------------------------- layout

NAV = [('/features/', 'Features'), ('/privacy/', 'Privacy'), ('/compatibility/', 'Compatibility'), ('/platforms/', 'Platforms'), ('/migrate/', 'Migrate'), ('/developers/', 'Developers')]

PRIV_MENU = [
    ('/privacy/#blocker', 'Ad and tracker blocker', 'Built in, with shields for every site'),
    ('/privacy/#fingerprinting', 'Fingerprinting protection', 'The same machine, a different answer per site'),
    ('/privacy/#links', 'Clean links and network', 'Tracking parameters, GPC, secure DNS'),
    ('/privacy/#tor', 'Private windows with Tor', 'Onion sites, bridges, circuits per site'),
]

DEV_MENU = [
    ('/developers/#inspector', 'Developer tools', 'Elements, Console, Network, Storage'),
    ('/developers/#mcp', 'MCP server', 'Let AI debugging tools look inside'),
    ('/developers/#webdriver', 'WebDriver', 'Automate Summit with summitdriver'),
    ('/developers/#source', 'Build from source', 'The browser, the engine and tests'),
]


def header(active):
    mega = ''.join(
        f'<a href="{u("/features/")}#{c["id"]}"><span class="mi">{icon(c["icon"])}</span>'
        f'<span><strong>{e(c["title"])}</strong><small>{e(c["menu"])}</small></span></a>' for c in CATS)
    dev = ''.join(f'<a href="{u(p)}"><span><strong>{t}</strong><small>{s}</small></span></a>' for p, t, s in DEV_MENU)
    priv = ''.join(f'<a href="{u(p)}"><span><strong>{t}</strong><small>{s}</small></span></a>' for p, t, s in PRIV_MENU)
    priv += f'<a href="{u("/privacy/")}"><span><strong>Everything Summit protects {icon("arrow", "icon tiny")}</strong><small>Defaults, measurements, what is next</small></span></a>'
    dev += f'<a href="{REPO}/tree/main/docs"><span><strong>Documentation {icon("external", "icon tiny")}</strong><small>Design notes on GitHub</small></span></a>'

    def item(path, label):
        cls = ' class="active" aria-current="page"' if active == path else ''
        return f'<a href="{u(path)}"{cls}>{label}</a>'

    guides = ''.join(item(migrate_pages.path_for(slug), name)
                     for slug, (name, _) in migrate_pages.BROWSERS.items())
    migrate = item('/migrate/', 'Migrate')
    if active and active.startswith('/migrate/') and active != '/migrate/':
        migrate = f'<a href="{u("/migrate/")}" class="active" aria-current="location">Migrate</a>'

    nav = (f'<div class="nav-menu">{item("/features/", "Features")}<div class="dropdown mega" role="group" aria-label="Features">'
           f'<div class="mega-grid">{mega}</div><a class="mega-all" href="{u("/features/")}">Every feature {icon("arrow", "icon tiny")}</a></div></div>'
           + f'<div class="nav-menu">{item("/privacy/", "Privacy")}<div class="dropdown" role="group" aria-label="Privacy">{priv}</div></div>'
           + item('/compatibility/', 'Compatibility') + item('/platforms/', 'Platforms')
           + f'<div class="nav-menu">{migrate}<div class="dropdown migrate-menu" role="group" aria-label="Migrate from">{guides}</div></div>'
           + f'<div class="nav-menu">{item("/developers/", "Developers")}<div class="dropdown" role="group" aria-label="Developers">{dev}</div></div>')
    mobile = ''.join(
        f'<details><summary>Migrate</summary>{item(p, "All migration guides")}{guides}</details>'
        if p == '/migrate/' else item(p, t) for p, t in NAV + [('/download/', 'Download')])
    mobile += f'<a href="{REPO}">GitHub {icon("external", "icon tiny")}</a>'
    return f'''<header class="site-header"><div class="wrap header-inner">
<a class="brand" href="{u('/')}" aria-label="Summit home"><img src="{asset('summit.svg')}" alt="" width="36" height="36"><span>Summit</span></a>
<nav class="main-nav" aria-label="Main">{nav}</nav>
<div class="header-actions">
<a class="icon-btn" href="{REPO}" aria-label="Summit on GitHub">{GITHUB}</a>
<button class="icon-btn theme-toggle" type="button" aria-label="Switch between light and dark" hidden>{icon('sun', 'icon sun')}{icon('moon', 'icon moon')}</button>
<a class="btn primary small{' current' if active == '/download/' else ''}" href="{u('/download/')}">Download</a>
<details class="mobile-nav"><summary aria-label="Menu">{icon('menu', 'icon open')}{icon('close', 'icon shut')}</summary><div class="mobile-panel">{mobile}</div></details>
</div></div></header>'''


def footer():
    cols = [
        ('Product', [(u('/features/'), 'Features'), (u('/privacy/'), 'Privacy'), (u('/compatibility/'), 'Compatibility'), (u('/platforms/'), 'Platforms'), (u('/migrate/'), 'Migrate'), (u('/download/'), 'Download')]),
        ('Developers', [(u('/developers/'), 'Developer tools'), (REPO, 'Source code'), (REPO + '/tree/main/docs', 'Documentation'), (REPO + '/releases', 'Releases'), (DOCS + 'docs/windows.md#code-signing-policy', 'Code signing policy')]),
        ('Community', [(ISSUES, 'Report an issue'), (REDDIT, 'r/air_os on Reddit'), (AIROS, 'airos.works')]),
    ]
    links = ''.join(f'<div><h2>{h}</h2><ul>{"".join(f"<li><a href={chr(34)}{e(href)}{chr(34)}>{t}</a></li>" for href, t in items)}</ul></div>' for h, items in cols)
    return f'''<footer class="site-footer"><div class="wrap">
<div class="footer-top">
<div class="footer-brand"><a class="brand" href="{u('/')}"><img src="{asset('summit.svg')}" alt="" width="36" height="36"><span>Summit</span></a>
<p>A native WebKit browser from the <a href="{AIROS}">air/OS</a> project. Available for {TODAY.replace('Haiku', f'<a href="{HAIKU}">Haiku</a>')}. {NEXT}</p>
<a class="btn ghost small" href="{REPO}">{GITHUB} airos-works/summit</a></div>
<div class="footer-links">{links}</div></div>
<div class="footer-bottom"><p>Summit’s application code is MIT licensed. WebKit and bundled components keep their own licenses.</p>
<p>Built on <a href="https://webkit.org/">WebKit</a> · Part of <a href="{AIROS}">air/OS</a></p></div>
</div></footer>'''


VOID = {'img', 'br', 'meta', 'link', 'input', 'hr', 'source', 'wbr', 'path', 'circle', 'rect', 'stop'}
NOLINK = {'a', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'th', 'button', 'summary', 'code', 'pre', 'script', 'style',
          'title', 'label', 'svg', 'nav'}
HEADINGS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'th'}


HAIKU_WORD = re.compile(r'\bHaiku\b')  # not HaikuPorts


def link_names(markup):
    """Link every "air/OS" in running text to airos.works and every "Haiku" to haiku-os.org: not
    inside links, buttons, code or anything marked data-nolink. "Haiku" is linked in headings and
    table headings too; "air/OS" is not."""
    out, stack = [], []
    for tok in re.split(r'(<[^>]+>)', markup):
        if tok.startswith('<') and not tok.startswith('<!'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', tok)
            if m:
                name = m.group(2).lower()
                if m.group(1):
                    for i in range(len(stack) - 1, -1, -1):
                        if stack[i][0] == name:
                            del stack[i:]
                            break
                elif name not in VOID and not tok.endswith('/>'):
                    skip = name in NOLINK or 'data-nolink' in tok
                    stack.append((name, skip, skip and name not in HEADINGS))
        elif not any(hard for _, _, hard in stack):
            if not any(skip for _, skip, _ in stack):
                tok = tok.replace('air/OS', f'<a class="airos-link" href="{AIROS}">air/OS</a>')
            tok = HAIKU_WORD.sub(f'<a class="airos-link" href="{HAIKU}">Haiku</a>', tok)
        out.append(tok)
    return ''.join(out)


THEME_BOOT = ("<script>try{var t=localStorage.getItem('summit-theme');if(t)document.documentElement.dataset.theme=t}catch(_){}</script>")


def page(path, title, description, body, active=None, cls=''):
    full = title if title.startswith('Summit') else f'{title} · Summit browser'
    canonical = SITE_URL + path
    doc_html = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0b1413">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Summit">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{asset('summit.svg')}" type="image/svg+xml">
<link rel="icon" href="{u('/favicon.ico')}" sizes="48x48">
<link rel="apple-touch-icon" href="{asset('apple-touch-icon.png')}">
<link rel="stylesheet" href="{asset('site.css')}">
{THEME_BOOT}
<script src="{asset('site.js')}" defer></script>
</head>
<body class="{cls}">
<a class="skip" href="#main">Skip to content</a>
{header(active)}
<main id="main">
{link_names(body)}
</main>
{footer()}
</body>
</html>
'''
    out = DIST / path.lstrip('/') / 'index.html' if path.endswith('/') else DIST / path.lstrip('/')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc_html)
    PAGES.append(path)


PAGES = []


# ---------------------------------------------------------------- shared blocks

def interop(year):
    return next(y for y in COMPAT['interop']['years'] if y['year'] == year)


def bars(year, compact=False):
    y = interop(year)
    rows = [{'name': 'Summit', 'score': y['summit'], 'kind': 'summit'}] + y['browsers']
    rows.sort(key=lambda r: -r['score'])
    lo = 70.0
    out = []
    for r in rows:
        width = max(2.0, (r['score'] - lo) / (100 - lo) * 100)
        kind = {'summit': 'Shipped build', 'experimental': 'Development build', 'stable': 'Released'}[r['kind']]
        out.append(f'<li class="bar {r["kind"]}"><span class="bname">{e(r["name"])}<small>{kind}</small></span>'
                   f'<span class="btrack"><span class="bfill" style="--w:{width:.1f}%"></span></span>'
                   f'<span class="bscore">{r["score"]:.2f}%</span></li>')
    axis = '<li class="axis" aria-hidden="true"><span></span><span class="ticks"><span>70%</span><span>80%</span><span>90%</span><span>100%</span></span><span></span></li>'
    return f'<ol class="bars{" compact" if compact else ""}" aria-label="Interop {year} scores">{"".join(out)}{axis}</ol>'


def architecture():
    natives = ''.join(f'<span class="layer-chip {"live" if p["status"] == "available" else "soon"}">{plogo(p, "tiny")}{p["name"]}'
                      f'{"" if p["status"] == "available" else "<em>soon</em>"}</span>' for p in PLATFORMS)
    return f'''<div class="stack" data-nolink role="img" aria-label="Summit's layers: a native interface per platform over a portable core, over the WebKit engine">
<div class="layer l1"><div class="layer-head"><strong>Native interface</strong><span>One per platform: native windows, menus, dialogs and touch layouts</span></div><div class="layer-chips">{natives}</div></div>
<div class="layer l2"><div class="layer-head"><strong>Summit core</strong><span>Portable C++, built and tested on Linux today</span></div>
<div class="layer-chips"><span class="layer-chip">Profiles</span><span class="layer-chip">Bookmarks &amp; history</span><span class="layer-chip">Extensions</span><span class="layer-chip">Developer tools</span><span class="layer-chip">MCP server</span><span class="layer-chip">Downloads</span></div></div>
<div class="layer l3"><div class="layer-head"><strong>WebKit</strong><span>Multiprocess engine: separate web content and network processes</span></div>
<div class="layer-chips"><span class="layer-chip">JavaScriptCore</span><span class="layer-chip">GPU compositing</span><span class="layer-chip">WebGL</span><span class="layer-chip">Media &amp; WebRTC</span></div></div>
</div>'''


def closing():
    return f'''<section class="closing"><div class="closing-art" aria-hidden="true"></div>
<div class="wrap closing-inner">{eyebrow('Get Summit')}
<h2>Reach the whole web.</h2>
<p>Summit comes with every air/OS image. Download it for {platform_names(AVAILABLE[1:])}. {NEXT}</p>
<div class="actions"><a class="btn primary" href="{u('/download/')}">{icon('download')} Download</a>
<a class="btn ghost" href="{REPO}">{GITHUB} Star on GitHub</a></div></div></section>'''


def shot(name, alt, cls='shot'):
    return f'<a class="{cls}" href="{asset("screenshots/" + name)}"><img src="{asset("screenshots/" + name)}" alt="{e(alt)}" loading="lazy"></a>'


ALTS = {
    'summit-firefox-addon.png': 'Summit on Firefox Add-ons, with its install card for Bitwarden at the top of the page',
    'summit-extensions.png': 'Summit’s extensions manager listing 1Password, uBlock Origin, SponsorBlock and JSON Viewer Pro',
    'summit-private.png': 'A private window’s start page explaining what Summit forgets and keeps',
    'summit-shield.jpg': 'Summit’s shield panel open on allrecipes.com: 29 requests blocked on the page, listed by site with the filter list that stopped each',
    'summit-privacy-report.png': 'Summit’s Privacy Report: trackers and ads blocked, data saved and the most-seen trackers of the last 30 days',
    'summit-reader.png': 'An article in Summit’s Reader mode',
    'picture-in-picture.jpg': 'A video playing in Summit’s floating Picture in Picture window, with its controller',
    'summit-webgl.jpg': 'The WebGL Aquarium demo running in Summit',
    'summit-devtools.png': 'Summit’s developer tools: the Network panel with requests and a formatted JSON response',
    'summit-html5test.png': 'html5test.co giving Summit 565 out of 588 points',
    'summit-update.png': 'Summit’s update window naming the new build and listing what changed, with Later and Install and Restart buttons',
}


# ---------------------------------------------------------------- home

def home():
    y26, h5 = interop(2026), COMPAT['html5test']
    summit_h5 = next(r['score'] for r in h5['results'] if r.get('summit'))
    cards = ''.join(f'''<a class="fcard" href="{u(c['page']) if c.get('page') else u('/features/') + '#' + c['id']}"><span class="ficon">{icon(c['icon'])}</span>
<h3>{e(c['title'])}</h3><p>{e(c['text'].split('. ')[0].rstrip('.'))}.</p><span class="more">Learn more {icon('arrow', 'icon tiny')}</span></a>''' for c in CATS if c['id'] not in ('profiles', 'sync', 'updates', 'touch'))
    cards += f'''<a class="fcard all" href="{u('/features/')}"><span class="ficon">{icon('spark')}</span><h3>And much more</h3>
<p>Sync through your own drive, profiles and containers, touch layouts, in-browser updates, colour emoji, caret browsing…</p><span class="more">Every feature {icon('arrow', 'icon tiny')}</span></a>'''

    def showcase(n, cat, title, text, points, image, extra=''):
        more = u(CAT[cat]['page']) if CAT[cat].get('page') else f"{u('/features/')}#{cat}"
        items = ''.join(f'<li>{icon("check", "icon tiny")}<span>{p}</span></li>' for p in points)
        return f'''<article class="showcase">
<div class="showcase-text"><p class="count">({n:02d}/03)</p><h3>{title}</h3><p>{text}</p><ul class="checks">{items}</ul>{extra}
<a class="text-link" href="{more}">Learn more {icon('arrow', 'icon tiny')}</a></div>
<div class="showcase-media">{shot(image, ALTS[image], 'frame')}</div></article>'''

    body = f'''<section class="hero">
<div class="hero-bg" aria-hidden="true"><div class="hero-glow"></div><div class="hero-contours"></div><div class="hero-grid"></div></div>
<div class="wrap hero-inner">
<a class="announce" href="{u('/compatibility/')}"><span class="dot"></span><span>Interop 2026: <strong>{y26['summit']:.2f}%</strong></span><span class="announce-cta">See the results {icon('arrow', 'icon tiny')}</span></a>
<h1>The modern web,<br><span class="grad">natively.</span></h1>
<p class="lead">Summit is a fast, multiprocess WebKit browser built natively for {TODAY}. On air/OS it includes Chrome and Firefox extensions, GPU rendering, built-in tracker blocking and developer tools. {NEXT}</p>
<div class="actions"><a class="btn primary" href="{u('/download/')}">{icon('download')} Download Summit</a>
<a class="btn ghost" href="{REPO}">{GITHUB} View on GitHub</a></div>
<p class="hero-note">Free and open source · Included in every air/OS image</p>
<div class="hero-shot">
<div class="hero-frame"><img src="{asset('screenshots/summit-hero.png')}" alt="Summit on air/OS showing the airos.works home page" width="1442" height="904" fetchpriority="high"></div>
<div class="float f1">{icon('puzzle', 'icon tiny')} uBlock Origin <span class="ok">verified</span></div>
<div class="float f2">{icon('gauge', 'icon tiny')} Interop 2026 <strong>{y26['summit']:.2f}%</strong></div>
<div class="float f3">{icon('cube', 'icon tiny')} WebGL 2 on the GPU</div>
</div></div></section>

<section class="platforms-band"><div class="wrap">
<p class="band-label">Runs on</p>{platform_strip()}</div></section>

<section class="wrap section stats-section">
<div class="section-head center">{eyebrow('By the numbers')}<h2>Standards first. <span class="muted">Measured, not promised.</span></h2></div>
<dl class="stats">
<div><dt>Interop 2026 score, across {y26['tests']:,} labelled tests</dt><dd><span class="grad">{y26['summit']:.2f}%</span></dd></div>
<div><dt>html5test.co points, of {h5['maximum']}</dt><dd>{summit_h5}</dd></div>
<div><dt>Extension stores: Chrome Web Store and Firefox Add-ons</dt><dd>2</dd></div>
<div><dt>Available for {TODAY}. {NEXT}</dt><dd>{len(AVAILABLE)}{f'<small>+{len(UPCOMING)}</small>' if UPCOMING else ''}</dd></div>
</dl></section>

<section class="wrap section">
<div class="section-head">{eyebrow('Features')}<h2>Everything you expect from a browser.<br><span class="muted">Built natively, down to the menus.</span></h2></div>
<div class="fgrid">{cards}</div></section>

<section class="wrap section">
<div class="section-head">{eyebrow('A closer look')}<h2>Bring your tools. Keep your privacy.<br><span class="muted">See what every page is doing.</span></h2></div>
{showcase(1, 'extensions', 'Your extensions, from both stores', 'Open an add-on on the Chrome Web Store or Firefox Add-ons and Summit offers to install it right on the page, after showing exactly what it may access.',
          ['uBlock Origin and Dark Reader pass native runtime suites', '1Password sign-in, inline filling and passkeys verified', 'Toolbar buttons, badges and popups, restored across restarts'], 'summit-firefox-addon.png')}
{showcase(2, 'privacy', 'Private by default, from the first start', 'A built-in ad and tracker blocker, fingerprinting protection and clean links are on before you change a setting. The shield shows what every page tried, and the Privacy Report what was stopped, kept on your own machine.',
          ['EasyList and EasyPrivacy built in, with shields for every site', 'Fingerprinting noise per site; tracking parameters stripped from links', 'Private windows, and private windows with Tor'], 'summit-shield.jpg')}
{showcase(3, 'developers', 'Developer tools that go deep', 'A full inspector, WebDriver automation, and a built-in MCP server so AI debugging tools can look at tabs, processes, memory and rendering.',
          ['Elements, Console, Network and Storage panels', 'summitdriver for Selenium and WebdriverIO', 'MCP server for tools such as Claude Code, off by default'], 'summit-devtools.png',
          f'<pre class="code"><code><span class="c"># automate Summit like Safari</span>\nsummitdriver --port=4444</code></pre>')}
</section>

<section class="wrap section compat-teaser">
<div class="compat-copy">{eyebrow('Compatibility')}<h2>Near the top of every chart.</h2>
<p>Interop measures how consistently browsers implement the features web developers ask for most. In the {y26['tests']:,} tests of Interop 2026, Summit scores {y26['summit']:.2f}%: {e(y26['summary'][0].lower() + y26['summary'][1:])}</p>
<p class="small muted"><em>Summit run on {day(COMPAT['interop']['run'])}; other browsers from wpt.fyi {e(y26['wptfyi_note'])}.</em></p>
<a class="btn ghost" href="{u('/compatibility/')}">Full results {icon('arrow', 'icon tiny')}</a></div>
<div class="compat-chart card">{bars(2026, True)}</div></section>

<section class="wrap section">
<div class="section-head">{eyebrow('Built to travel')}<h2>One browser core.<br><span class="muted">A native interface for every platform.</span></h2>
<p class="lead">Summit shares its C++ browser logic and WebKit engine across platforms. Each system has its own native interface.</p></div>
{architecture()}</section>

<section class="wrap section roadmap-section">
<div class="section-head">{eyebrow('Roadmap')}<h2>Today {TODAY}.<br><span class="muted">Tomorrow, everywhere you browse.</span></h2></div>
{roadmap()}
<p class="center small muted">{'Every port has a build to download. Watch' if ALL_AVAILABLE else 'No dates yet. Watch'} <a href="{REPO}">airos-works/summit</a> on GitHub for news of each port.</p></section>
{closing()}'''
    page('/', 'Summit: the modern web, natively',
         f'Summit is a fast, native WebKit browser for {TODAY} with a {y26["summit"]:.2f}% Interop 2026 score. {NEXT}',
         body, cls='home')


def roadmap():
    steps = []
    for p in PLATFORMS:
        state = {'available': 'Available now', 'next': 'Next', 'soon': 'Coming soon'}[p['status']]
        steps.append(f'''<li class="step {p['status']}" id="road-{p['id']}"><span class="node">{icon('check' if p['status'] == 'available' else 'clock', 'icon tiny')}</span>
<div class="step-card"><div class="step-top">{plogo(p)}<span class="badge {p['status']}">{state}</span></div>
<h3>{p['name']}</h3><p>{e(p['text'])}</p></div></li>''')
    # The finished part of the line runs to just before the first platform not yet available,
    # and through the end once every one is (the line spans 4% to 96% of the row).
    done = sum(p['status'] == 'available' for p in PLATFORMS)
    pct = 100 if done == len(PLATFORMS) else max(0, round((done * 100 / len(PLATFORMS) - 5) / 0.92))
    return f'<ol class="roadmap" style="--done:{pct}%">{"".join(steps)}</ol>'


# ---------------------------------------------------------------- features

def features():
    toc = ''.join(f'<li><a href="#{c["id"]}">{icon(c["icon"], "icon tiny")}{e(c["title"])}</a></li>' for c in CATS)
    sections = []
    for c in CATS:
        items = ''.join(f'<li><h4>{e(t)}</h4><p>{e(d)}</p></li>' for t, d in c['items'])
        shots = c.get('screenshots') or ([c['screenshot']] if c.get('screenshot') else [])
        media = ''.join(shot(s, ALTS[s], 'frame') for s in shots)
        note = f'<p class="note">{e(c["note"])}</p>' if c.get('note') else ''
        docs = ' '.join(f'<a href="{doc(p)}">{e(t)}</a>' for t, p in c['docs'])
        more = f'<p class="fmore"><a class="text-link" href="{u(c["page"])}">Everything about {e(c["title"].split(" ")[0].lower())} in Summit {icon("arrow", "icon tiny")}</a></p>' if c.get('page') else ''
        sections.append(f'''<section class="fsection{' has-media' if media else ''}" id="{c['id']}">
<div class="fsection-head"><span class="ficon">{icon(c['icon'])}</span><div><h2>{e(c['title'])}</h2><p class="lead">{e(c['text'])}</p></div></div>
{f'<div class="fmedia{" two" if len(shots) > 1 else ""}">{media}</div>' if media else ''}
<ul class="fitems">{items}</ul>{note}{more}
<p class="fdocs"><span>Design notes</span>{docs}</p></section>''')
    nxt = ''.join(f'<li><h4>{e(t)}</h4><p>{e(d)}</p></li>' for t, d in FEATURES['next'])
    body = f'''<section class="page-hero"><div class="wrap">
{eyebrow('Features', 'p')}<h1>Every feature, <span class="grad">at a glance.</span></h1>
<p class="lead">What Summit does today on air/OS and Haiku, written from its source and test notes. Each section links to the design notes on GitHub that describe how it works and how it was checked.</p></div></section>
<div class="wrap features-layout">
<nav class="toc" aria-label="Feature categories"><p class="toc-title">On this page</p><ul>{toc}<li><a href="#next">{icon('spark', 'icon tiny')}In development</a></li></ul></nav>
<div class="features-main">{''.join(sections)}
<section class="fsection" id="next"><div class="fsection-head"><span class="ficon">{icon('spark')}</span><div><h2>In development</h2>
<p class="lead">Working in test builds or waiting on packaging, and not in the released browser yet.</p></div></div><ul class="fitems">{nxt}</ul></section>
<p class="small muted">Features reviewed against Summit {FEATURES['source_commit']} on {day(FEATURES['reviewed'])}. Some work better on air/OS than on stock Haiku; see <a href="{u('/platforms/')}">Platforms</a>.</p>
</div></div>
{closing()}'''
    page('/features/', 'Features', 'Tabs, Chrome and Firefox extensions, privacy, profiles, sync, reader mode, translation, streaming video, WebGL, devices and developer tools in the Summit browser.', body, '/features/')


# ---------------------------------------------------------------- compatibility

def compatibility():
    it, h5 = COMPAT['interop'], COMPAT['html5test']
    panels, tabs = [], []
    for k, y in enumerate(it['years']):
        rows = ''.join(
            f'<tr><th scope="row">{e(a["name"])}</th>' + ''.join(
                f'<td class="{"full" if v >= 1000 else ("low" if v < 900 else "")}"><span class="mini" style="--w:{v / 10:.1f}%"></span>{v / 10:.1f}</td>'
                for v in (a['summit'], a['stp'], a['safari'])) + '</tr>'
            for a in y['areas'])
        tabs.append(f'<button type="button" role="tab" id="tab-{y["year"]}" aria-controls="year-{y["year"]}" aria-selected="{"true" if k == 0 else "false"}">Interop {y["year"]}</button>')
        panels.append(f'''<section class="year" id="year-{y['year']}" role="tabpanel" aria-labelledby="tab-{y['year']}">
<div class="year-head"><div><h2>Interop {y['year']}</h2><p>{e(y['detail'])}</p></div>
<div class="score-card"><span class="big grad">{y['summit']:.2f}%</span><span>{y['tests']:,} tests · {y['as_run']:.2f}% on the first run</span></div></div>
<div class="card">{bars(y['year'])}<p class="small muted">Other browsers: wpt.fyi, {e(y['wptfyi_note'])}. <a href="{y['wptfyi_url']}">wpt.fyi dashboard</a></p></div>
<h3>Focus areas</h3>
<div class="table-wrap"><table class="areas"><thead><tr><th scope="col">Area</th><th scope="col">Summit</th><th scope="col">{e(y['stp_label'])}</th><th scope="col">{e(y['safari_label'])}</th></tr></thead><tbody>{rows}</tbody></table></div>
</section>''')
    h5rows = ''.join(f'<li class="{"me" if r.get("summit") else ""}"><span>{e(r["browser"])}</span><strong>{r["score"]}</strong></li>' for r in h5['results'])
    missing = ''.join(f'<li>{e(m)}</li>' for m in h5['missing'])
    body = f'''<section class="page-hero"><div class="wrap">
{eyebrow('Compatibility')}<h1>Built to the <span class="grad">standards.</span></h1>
<p class="lead">Summit is measured with the same public tests as every other browser: the Interop project’s web-platform-tests and html5test.co. Here are the results, with what is still missing.</p></div></section>
<div class="wrap compat-page">
<div class="tabs" role="tablist" aria-label="Interop year" hidden>{''.join(tabs)}</div>
{''.join(panels)}
<section class="h5" id="html5test"><div class="h5-copy"><h2>html5test.co</h2>
<p>html5test.co awards points for each web feature a browser offers, from forms and media to storage, devices and graphics. Run on {day(h5['run'])} with {e(h5['build'])}.</p>
<ol class="h5-scores">{h5rows}</ol>
<h3>The {h5['maximum'] - next(r['score'] for r in h5['results'] if r.get('summit'))} points Summit misses</h3><ul class="missing">{missing}</ul>
<a class="text-link" href="{h5['source']}">Every missing row {icon('arrow', 'icon tiny')}</a></div>
<div class="h5-media">{shot(h5['screenshot'] + '.png', ALTS['summit-html5test.png'], 'frame')}</div></section>
<section class="method card"><h2>How Summit was tested</h2>
<p>Interop: Summit run on {day(it['run'])}, {e(it['build'])}, on {e(it['machine'])}. {e(it['method'])}</p>
<p>{ext(it['source'], 'Results and open work')} · {ext(it['kit'], 'How the tests are run')}</p></section>
</div>
{closing()}'''
    page('/compatibility/', 'Compatibility', f'Summit scores {interop(2026)["summit"]:.2f}% in Interop 2026 and {next(r["score"] for r in h5["results"] if r.get("summit"))} on html5test.co. Results by focus area, compared with Chrome, Firefox, Edge and Safari.', body, '/compatibility/')


# ---------------------------------------------------------------- platforms

def platforms():
    cards = []
    for p in PLATFORMS:
        live = p['status'] == 'available'
        action = (f'<a class="btn primary small" href="{u("/download/")}#{p["id"]}">{icon("download", "icon tiny")} Download</a>' if live
                  else f'<a class="btn ghost small" href="{REPO}">{GITHUB} Follow on GitHub</a>')
        arch = f'<p class="arch">{p["arch"]}</p>' if p.get('arch') else ''
        cards.append(f'''<article class="pcard {p['status']}" id="{p['id']}"><div class="pcard-top"><span class="ficon">{plogo(p)}</span>
<span class="badge {p['status']}">{STATUS[p['status']]}</span></div><h2>{p['name']}</h2>{arch}<p>{e(p['text'])}</p>{action}</article>''')
    diff = [
        ('Page rendering', 'GL compositing on the GPU: NVIDIA, Panfrost on the ROCK 5, V3D on the Raspberry Pi', 'On the CPU'),
        ('WebGL', 'On the GPU', 'On the CPU (llvmpipe): works, but slowly'),
        ('High-density screens', 'Pages at the monitor’s density, such as 200%', '100%, with Haiku’s font scaling'),
        ('Video decoding', 'Hardware decoders where the machine has them: NVDEC, AMD UVD, Rockchip MPP, Raspberry Pi MMAL', 'Software, through FFmpeg'),
        ('Web Bluetooth', 'Through the air/OS Bluetooth LE stack', 'Not available: Haiku’s stack has no LE connections'),
        ('Everything else', 'Same browser: tabs, extensions, privacy, developer tools, updates', 'Same browser'),
        ('Architectures', 'x86-64 and ARM64', 'x86-64 on R1/beta6; ARM64 on the nightly (Haiku has no ARM64 release)'),
    ]
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in diff)
    body = f'''<section class="page-hero"><div class="wrap">
{eyebrow('Platforms')}<h1>Native today.<br><span class="grad">Everywhere next.</span></h1>
<p class="lead">Summit started on air/OS and Haiku. Today it runs on {TODAY}, with a native interface for each system. {NEXT}</p></div></section>
<div class="wrap">
<div class="pgrid">{''.join(cards)}</div>
<section class="section"><div class="section-head">{eyebrow('air/OS and Haiku')}<h2>Two builds of every release.</h2>
<p class="lead">The air/OS build uses air/OS’s GPU drivers, display server and video decoders. The Haiku build is the same browser for a stock R1/beta6 installation, without those system changes.</p></div>
<div class="table-wrap"><table class="compare"><thead><tr><th scope="col"></th><th scope="col">air/OS</th><th scope="col">Haiku R1/beta6</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small muted">From <a href="{DOCS}docs/haiku-build.md">Summit for air/OS and for Haiku</a>.</p></section>
<section class="section"><div class="section-head">{eyebrow('How the ports work')}<h2>Built to travel.</h2>
<p class="lead">Summit’s browser logic (profiles, bookmarks, history, extensions, developer tools, the MCP server) is portable C++ that already builds and runs its tests on Linux. Each platform gets its own native interface on top, and WebKit underneath.</p></div>
{architecture()}
<div class="callout"><span class="ficon">{icon('phone')}</span><div><h3>Ready for touch</h3><p>Summit has phone and tablet layouts, a tab grid and a share sheet on air/OS Mobile{', and a native interface for phones, tablets and foldables on Android' if ANDROID else ': the groundwork for Android'}. <a href="{u('/features/')}#touch">Touch and mobile layout</a></p></div></div></section>
<section class="section roadmap-section"><div class="section-head">{eyebrow('Roadmap')}<h2>{'Available on every port.' if ALL_AVAILABLE else 'Available and upcoming ports.'}</h2></div>{roadmap()}
<p class="center small muted">{'Every build is on the' if ALL_AVAILABLE else 'There are no release dates yet. New platforms will appear on the'} <a href="{u('/download/')}">download page</a> and in <a href="{REPO}/releases">GitHub releases</a>.</p></section>
</div>
{closing()}'''
    page('/platforms/', 'Platforms', f'Summit runs on {TODAY}. {NEXT}', body, '/platforms/')


# ---------------------------------------------------------------- download

def size(n):
    return f'{n / 1048576:.1f} MB' if n >= 1048576 else f'{max(1, n // 1024)} KB'


ROLE = {'summit': 'The browser', 'summit_webkit': 'Its WebKit engine', 'summit_webkitlegacy': 'Optional: the BWebView API for other apps', 'summit_tor': 'Optional: Tor for private windows with Tor (Summit installs it when one is first opened)'}


def package_table(rel, arch):
    rows = []
    for a in rel['assets']:
        if a['arch'] != arch:
            continue
        sha = f'<details class="sha"><summary>SHA-256</summary><code>{a["sha256"]}</code></details>' if a.get('sha256') else ''
        rows.append(f'<tr><td><a href="{e(a["url"])}">{icon("download", "icon tiny")}<span>{e(a["file"])}</span></a>{sha}</td>'
                    f'<td>{ROLE.get(a["package"], "")}</td><td class="num">{size(a["size"])}</td></tr>')
    return f'<div class="table-wrap"><table class="pkgs"><thead><tr><th scope="col">Package</th><th scope="col">Contains</th><th scope="col">Size</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def version(rel):
    a = next(x for x in rel['assets'] if x['package'] in ('summit', 'summit-android'))
    return a['version']


APK_FOR = {'universal': 'Every Android 13+ device: phones, tablets, foldables', 'arm64-v8a': 'ARM64 phones and tablets: nearly every device',
           'x86_64': 'x86-64: emulators and Chromebooks'}


def android_card(rel):
    apks = {a['arch']: a for a in rel['assets'] if a['package'] == 'summit-android'}
    uni = apks.get('universal')
    if not uni:
        return ''
    sha = f'<details class="sha"><summary>SHA-256</summary><code>{uni["sha256"]}</code></details>' if uni.get('sha256') else ''
    rows = ''.join(
        f'<tr><td><a href="{e(a["url"])}">{icon("download", "icon tiny")}<span>{e(a["file"])}</span></a>'
        + (f'<details class="sha"><summary>SHA-256</summary><code>{a["sha256"]}</code></details>' if a.get('sha256') else '')
        + f'</td><td>{APK_FOR.get(abi, abi)}</td><td class="num">{size(a["size"])}</td></tr>'
        for abi, a in sorted(apks.items()) if abi != 'universal')
    table = (f'<div class="table-wrap"><table class="pkgs"><thead><tr><th scope="col">APK</th><th scope="col">For</th><th scope="col">Size</th></tr></thead>'
             f'<tbody>{rows}</tbody></table></div>') if rows else ''
    cmd = f'adb install {uni["file"]}'
    return f'''<section class="dl-card" id="android">
<div class="dl-head"><span class="ficon">{plogo('android')}</span><div><h2>Android</h2><p class="arch">Android 13 or later · ARM64 · x86-64</p></div><span class="badge available">Available</span></div>
<p>One APK for every phone, tablet and foldable with Android 13 or later. Open it on the device and let the app you opened it from install apps when Android asks. Each new build installs over the one before and keeps your tabs, settings and extensions.</p>
<p><a class="btn primary" href="{e(uni['url'])}">{icon('download')} Download the APK</a> <span class="small muted">{e(uni['file'])} · {size(uni['size'])}</span></p>{sha}
<details class="manual"><summary>Smaller APKs for one kind of processor, and installing with adb</summary>
<p>The universal APK carries the engine for both kinds of processor. These hold one each; most phones and tablets are ARM64.</p>
{table}<p>From a computer, with USB debugging on:</p>
<div class="cmd"><pre><code>{e(cmd)}</code></pre><button class="copy" type="button" data-copy="{e(cmd)}" aria-label="Copy the command" hidden>{icon('copy', 'icon tiny')}</button></div></details>
<p class="small muted">Version {e(version(rel))}, built by CI from <a href="{REPO}/commit/{rel['commit']}"><code>{rel['commit']}</code></a> on {day(rel['published'])} and signed with Summit’s key. <a href="{rel['url']}">All files of this release</a></p></section>
'''


def windows_card(rel):
    installer, = rel['assets']
    if publisher := installer.get('publisher'):
        signature = ('Before running Setup, open Properties → Digital Signatures → Details. '
                     f'Check that the signature is valid, has a timestamp and names <strong>{e(publisher)}</strong> as the publisher. '
                     'A SmartScreen reputation warning can still appear for a signed download.')
    else:
        signature = ('Windows may show an unknown publisher warning because this installer has no Authenticode signature. '
                     'Summit plans to use SignPath Foundation for Windows signing, subject to approval.')
    return f'''<section class="dl-card" id="windows">
<div class="dl-head"><span class="ficon">{plogo('windows')}</span><div><h2>Windows</h2><p class="arch">{PLAT['windows']['arch']}</p></div><span class="badge available">Preview</span></div>
<p>Run the installer to add Summit to your Start menu. It includes the browser and its WebKit engine and installs for your account without administrator rights.</p>
<p><a class="btn primary" href="{e(installer['url'])}">{icon('download')} Download for Windows</a> <span class="small muted">{e(installer['file'])} · {size(installer['size'])}</span></p>
<details class="sha"><summary>SHA-256</summary><code>{e(installer['sha256'])}</code></details>
<p>{signature} Summit checks for updates automatically and verifies each update with its release key. Changes take effect the next time you open the browser.</p>
<p class="small muted">Version {e(installer['version'])}, built by CI from <a href="{REPO}/commit/{rel['commit']}"><code>{rel['commit']}</code></a> on {day(rel['published'])}. <a href="{DOCS}docs/windows.md">Windows features and limitations</a> · <a href="{rel['url']}">Release files and signed checksums</a></p></section>
'''


def command(text):
    return f'<div class="cmd"><pre><code>{e(text)}</code></pre><button class="copy" type="button" data-copy="{e(text)}" aria-label="Copy the command" hidden>{icon("copy", "icon tiny")}</button></div>'


LINUX_ROLE = {'summit-browser': 'The browser and its WebKit engine: needed with either interface',
              'summit-browser-gnome': 'The GNOME interface (GTK 4 and libadwaita)',
              'summit-browser-kde': 'The KDE Plasma interface (Qt 6)',
              'summit-appimage': 'The browser, its engine and both interfaces in one file'}
# docs/linux.md, "Package repositories": the key the packages and both repositories are signed with.
LINUX_KEY = 'EA93 3DAB BCC2 0A07 9F3A 13D2 33E7 7FEF F242 1CEF'
LINUX_FILES = 'https://github.com/airos-works/summit/releases/download/latest-linux/'
APT_REPO = f"""sudo curl -fsSLo /usr/share/keyrings/summit-browser.gpg \\
    {LINUX_FILES}summit-browser.gpg
sudo tee /etc/apt/sources.list.d/summit-browser.sources <<'EOF'
Types: deb
URIs: {LINUX_FILES}
Suites: ./
Signed-By: /usr/share/keyrings/summit-browser.gpg
EOF
sudo apt update"""
DNF_REPO = f"""sudo curl -fsSLo /etc/pki/rpm-gpg/RPM-GPG-KEY-summit-browser \\
    {LINUX_FILES}summit-browser.asc
sudo curl -fsSLo /etc/yum.repos.d/summit-browser.repo \\
    https://raw.githubusercontent.com/airos-works/summit/main/linux/data/summit-browser.repo"""


def linux_commands(fmt, local):
    manager = 'apt' if fmt == 'deb' else 'dnf'

    def package(suffix):
        name = 'summit-browser' + suffix
        if not local:
            return name
        if fmt == 'deb':
            return f'./{name}_*.deb'
        return f'./{name}-*.rpm' if suffix else './summit-browser-[0-9]*.rpm'

    commands = []
    for label, interfaces in (('GNOME', ['-gnome']), ('KDE Plasma', ['-kde']), ('Both interfaces', ['-gnome', '-kde'])):
        packages = ' '.join(package(suffix) for suffix in ['', *interfaces])
        commands.append(f'<strong>{label}</strong>' + command(f'sudo {manager} install {packages}'))
    return ''.join(commands)


def linux_table(rel, fmt, arch):
    rows = []
    for a in rel['assets']:
        if a['arch'] != arch or not a['file'].endswith('.' + fmt):
            continue
        sha = f'<details class="sha"><summary>SHA-256</summary><code>{a["sha256"]}</code></details>' if a.get('sha256') else ''
        rows.append(f'<tr><td><a href="{e(a["url"])}">{icon("download", "icon tiny")}<span>{e(a["file"])}</span></a>{sha}</td>'
                    f'<td>{LINUX_ROLE.get(a["package"], "")}</td><td class="num">{size(a["size"])}</td></tr>')
    if not rows:
        return ''
    return (f'<h4>{"x86-64" if arch == "x86_64" else "ARM64"}</h4><div class="table-wrap"><table class="pkgs"><thead><tr><th scope="col">Package</th>'
            f'<th scope="col">Contains</th><th scope="col">Size</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def linux_card(rel):
    arches = sorted({a['arch'] for a in rel['assets']}, reverse=True)
    ver = next((a['version'] for a in rel['assets'] if a['package'] == 'summit-browser'), '')
    systems = [('deb', 'ubuntu', 'Ubuntu and Debian', 'Ubuntu 24.04 and later, Debian 13 and later.'),
               ('rpm', 'fedora', 'Fedora', 'Fedora 42 and later.')]
    parts = ''.join(f'<h3 class="dl-os" id="{id_}">{name} <span>.{fmt}</span></h3><p class="small muted">{note} '
                    'Download the browser and your choice of interfaces for one architecture into an empty folder. '
                    'Open a terminal there and run the matching command.</p>'
                    + linux_commands(fmt, local=True) + ''.join(linux_table(rel, fmt, a) for a in arches)
                    for fmt, id_, name, note in systems)
    # The AppImages, for the distributions without .deb or .rpm packages (docs/linux.md, "AppImage").
    if any(a['package'] == 'summit-appimage' for a in rel['assets']):
        parts += ('<h3 class="dl-os" id="appimage">Other distributions <span>.AppImage</span></h3><p class="small muted">Arch, openSUSE and other distributions with glibc 2.39 or later. '
                  'One file holds the browser, its engine and both interfaces: make it executable and start it, no installation needed. '
                  'It needs FUSE 3 to run (or start it with <code>--appimage-extract-and-run</code>), and AppImageUpdate or Gear Lever can update it. '
                  'On Ubuntu, use the .deb instead: the AppImage’s web page sandbox needs user namespaces Ubuntu allows only to installed programs.</p>'
                  + command('chmod +x Summit-*-x86_64.AppImage && ./Summit-*-x86_64.AppImage')
                  + ''.join(linux_table(rel, 'AppImage', a) for a in arches))
    return f"""<section class="dl-card" id="linux">
<div class="dl-head"><span class="ficon">{plogo('linux')}</span><div><h2>Linux</h2><p class="arch">{PLAT['linux']['arch']}</p></div><span class="badge available">Preview</span></div>
<p>The same WebKit engine and browser as on air/OS, with a native interface for each desktop: GNOME (GTK 4 and libadwaita) or KDE Plasma (Qt 6). Fedora Workstation uses GNOME. If you install both interfaces, <code>summit</code> opens KDE on Plasma and LXQt and GNOME elsewhere. If you install just one, Summit always uses it.</p>
<p>Pages, canvases and WebGL render on the GPU (Mesa’s drivers for Intel, AMD, NVIDIA and ARM graphics, or NVIDIA’s own driver), and video decodes in hardware through VA-API, NVDEC or V4L2 where the machine can. Without a GPU, pages render on the CPU. If a video stays black, see <a href="{u('/linux-codecs/')}">Video codecs on Linux</a>.</p>
{parts}
<details class="manual"><summary>Updates: Summit’s signed apt and dnf repository</summary>
<p>Installing <code>summit-browser</code> adds Summit’s signed package repository and its key, so Summit updates with the rest of the system: <code>apt upgrade</code>, <code>dnf upgrade</code>, GNOME Software or Discover. To install directly from the repository, run the setup command for your distribution, then choose one install command.</p>
<h4>Ubuntu and Debian</h4>{command(APT_REPO)}{linux_commands('deb', local=False)}
<h4>Fedora</h4>{command(DNF_REPO)}{linux_commands('rpm', local=False)}
<p class="small muted">The packages and both repositories are signed with the key <code>{LINUX_KEY}</code> (RSA 4096, “Summit Browser Linux packages”). The repository holds the latest build only.</p></details>
<p class="small muted">Version {e(ver)}, built by CI from <a href="{REPO}/commit/{rel['commit']}"><code>{rel['commit']}</code></a> on {day(rel['published'])}. <a href="{DOCS}docs/linux.md">Summit for Linux: features and requirements</a> · <a href="{rel['url']}">All files of this release, with signed checksums</a></p></section>
"""


SOON_BLOCK = '''<h2 class="soon-title">Coming soon</h2>
<div class="dl-soon-list">{soon}</div>
<p class="small muted center">Want to help or follow along? The ports will be developed in the open at <a href="{repo}">airos-works/summit</a>.</p>'''


def download():
    air, hk = RELEASES['latest'], RELEASES['latest-haiku']
    hk_arches = sorted({a['arch'] for a in hk['assets']}, reverse=True)
    hk_note = {'x86_64': 'For Haiku R1/beta6 or later.',
               'arm64': 'Haiku has no ARM64 release: these are for its ARM64 nightly, and need nothing from HaikuPorts.'}
    hk_tabs = ''.join(f'<h4>{"x86-64" if a == "x86_64" else "ARM64"}</h4><p class="small muted">{hk_note.get(a, "")}</p>{package_table(hk, a)}' for a in hk_arches)
    hk_arch = ' · '.join('x86-64' if a == 'x86_64' else 'ARM64' for a in hk_arches)
    arches = sorted({a['arch'] for a in air['assets']}, reverse=True)
    air_tabs = ''.join(f'<h4>{"x86-64" if a == "x86_64" else "ARM64"}</h4>{package_table(air, a)}' for a in arches)
    soon = ''.join(f'''<article class="dl-soon" id="{p['id']}"><span class="ficon">{plogo(p)}</span><div><h3>{p['name']}</h3>
<p>{e(p['text'])}</p></div><span class="badge {p['status']}">{STATUS[p['status']]}</span></article>''' for p in PLATFORMS if p['status'] != 'available')
    cmd = 'pkgman install ./summit_webkit-*.hpkg ./summit-*.hpkg'
    # Packages can be newer than the newest image: say so before the download.
    air_needs = (f'<p>These packages need air/OS <strong>{e(air["needs"])}</strong> or newer. If yours is older, they will not install: '
                 'update air/OS first with the System Updater app. When it finds nothing newer yet, keep the Summit you have until it does.</p>\n' if air.get('needs') else '')
    # Shortcuts to each platform's card (or its "coming soon" entry), in a fixed order.
    jump = ''.join(f'<a class="btn ghost small" href="#{pid}">{plogo(pid)}{PLAT[pid]["name"]}'
                   + ('' if PLAT[pid]['status'] == 'available' else ' <span class="muted">(soon)</span>') + '</a>'
                   for pid in ('airos', 'haiku', 'android', 'linux', 'windows'))
    body = f'''<section class="page-hero"><div class="wrap">
{eyebrow('Download')}<h1>Get <span class="grad">Summit.</span></h1>
<p class="lead">Summit {e(version(air))}, built by air/OS CI from <a href="{REPO}/commit/{air['commit']}"><code>{air['commit']}</code></a> on {day(air['published'])}. Development preview: web compatibility and extension support are still growing.</p>
<nav class="dl-jump" aria-label="Go to the download for your system">{jump}</nav>
<p class="detected" hidden></p></div></section>
<div class="wrap download-page">
<section class="dl-card featured" id="airos">
<div class="dl-head"><span class="ficon">{plogo('airos')}</span><div><h2>air/OS</h2><p class="arch">x86-64 · ARM64</p></div><span class="badge available">Included</span></div>
<p>Summit is already the default browser in every <a href="{AIROS}">air/OS image</a>. It updates itself: <strong>File › Check for Updates…</strong> finds the newest build, shows what changed and restarts into it with your tabs.</p>
<details class="manual"><summary>Install or reinstall the packages by hand</summary>
<p>Download the browser and its engine for your machine and install them together with <code>pkgman install</code>.</p>
{air_needs}{air_tabs}<p class="small muted"><a href="{air['url']}">All files of this release</a></p></details></section>

<section class="dl-card" id="haiku">
<div class="dl-head"><span class="ficon">{plogo('haiku')}</span><div><h2>Haiku R1/beta6</h2><p class="arch">{hk_arch}</p></div><span class="badge available">Available</span></div>
<p>For a stock Haiku installation without air/OS’s changes. Download both packages for your machine into one folder and install them together; on x86-64, pkgman fetches what they need from HaikuPorts.</p>
<p>The packages need Haiku R1/beta6 or later (<code>haiku &gt;= r1~beta6</code>), not one particular revision, so they also install on Haiku’s nightlies and on other systems built on Haiku.</p>
<div class="cmd"><pre><code>{e(cmd)}</code></pre><button class="copy" type="button" data-copy="{e(cmd)}" aria-label="Copy the command" hidden>{icon('copy', 'icon tiny')}</button></div>
{hk_tabs}
<p class="small muted">Built from <code>{hk['commit']}</code> on {day(hk['published'])} against the Haiku SDKs. <a href="{hk['url']}">All files of this release</a></p></section>

{android_card(ANDROID) if ANDROID else ''}
{linux_card(LINUX) if LINUX else ''}
{windows_card(WINDOWS) if WINDOWS else ''}
{SOON_BLOCK.format(soon=soon, repo=REPO) if soon else ''}

<section class="section dl-extra">
<div class="card"><h3>{icon('code', 'icon tiny')} Build from source</h3><p>The browser, its WebKit engine patches and its tests are on GitHub, with the build scripts CI uses.</p><a class="text-link" href="{u('/developers/')}#source">Build instructions {icon('arrow', 'icon tiny')}</a></div>
<div class="card"><h3>{icon('shield', 'icon tiny')} Check your download</h3><p>Every package lists its SHA-256 above; compare it with <code>sha256sum</code>. Packages are built only by Summit’s CI from public commits.</p></div>
<div class="card"><h3>{icon('spark', 'icon tiny')} Found a problem?</h3><p>Report it with your operating system, Summit version and steps to reproduce, and crash reports if there are any.</p><a class="text-link" href="{ISSUES}">Open an issue {icon('arrow', 'icon tiny')}</a></div>
</section></div>'''
    page('/download/', 'Download', f'Download the Summit browser for {TODAY}. {NEXT}', body, '/download/')


# ---------------------------------------------------------------- developers

def developers():
    selenium = '''summitdriver --port=4444 &

S=$(curl -s -XPOST localhost:4444/session -d '{"capabilities":{}}' | jq -r .value.sessionId)
curl -s -XPOST localhost:4444/session/$S/url -d '{"url":"https://example.com"}'
curl -s localhost:4444/session/$S/title
curl -s -XDELETE localhost:4444/session/$S'''
    mcp = 'claude mcp add --transport http summit http://127.0.0.1:7790/mcp \\\n    --header "Authorization: Bearer <token>"'
    build = '''git clone https://github.com/airos-works/summit.git && cd summit

# The browser against an installed engine (on air/OS or Haiku)
pkgman install gcc make
make -j6 WEBKIT_PREFIX=/path/to/engine/staging
make check

# The portable core's tests, on Linux
cmake -S . -B build-host -DCMAKE_BUILD_TYPE=Debug
cmake --build build-host -j6
ctest --test-dir build-host --output-on-failure'''

    def block(id_, ic, title, text, code=None, lang='', links=(), shot_name=None, aside=''):
        if code:
            aside = (f'<div class="cmd"><pre><code class="{lang}">{e(code)}</code></pre><button class="copy" type="button" '
                     f'data-copy="{e(code)}" aria-label="Copy" hidden>{icon("copy", "icon tiny")}</button></div>')
        if shot_name:
            aside = shot(shot_name, ALTS[shot_name], 'frame')
        ls = ' '.join(f'<a class="text-link" href="{doc(p)}">{t} {icon("arrow", "icon tiny")}</a>' for t, p in links)
        return (f'<section class="dev-block" id="{id_}"><div class="dev-text"><span class="ficon">{icon(ic)}</span><h2>{title}</h2>{text}'
                f'<p class="links">{ls}</p></div><div class="dev-media">{aside}</div></section>')

    apis = ['runtime', 'tabs', 'windows', 'storage', 'scripting', 'declarativeNetRequest', 'webRequest', 'webNavigation', 'menus',
            'commands', 'action', 'sidePanel', 'sidebarAction', 'cookies', 'contextualIdentities', 'identity', 'history', 'bookmarks', 'downloads',
            'sessions', 'tabGroups', 'i18n', 'debugger', 'devtools', 'userScripts']
    api_list = '<ul class="api-list">' + ''.join(f'<li><code>{a}</code></li>' for a in apis) + '</ul>'

    body = f'''<section class="page-hero"><div class="wrap">
{eyebrow('Developers')}<h1>Look inside <span class="grad">every page.</span></h1>
<p class="lead">Summit has the tools web developers expect, automation for testing, and a built-in MCP server for AI-assisted debugging. All of it is open source.</p>
<div class="actions"><a class="btn primary" href="{REPO}">{GITHUB} airos-works/summit</a><a class="btn ghost" href="{REPO}/tree/main/docs">Design notes {icon('external', 'icon tiny')}</a></div></div></section>
<div class="wrap dev-page">
{block('inspector', 'code', 'Developer tools', '<p>Open them from the page’s menu with <strong>Inspect Element</strong>, or the View menu. <strong>Elements</strong> shows the live DOM, matched and computed styles and the box model, with an element picker. <strong>Console</strong> shows JavaScript output, <strong>Network</strong> every request with headers and formatted responses, and <strong>Storage</strong> what the site keeps. <strong>View › View Page Source</strong> (Alt+U) shows the HTML as the server sent it.</p>', links=[('Developer tools', 'docs/developer-tools.md')], shot_name='summit-devtools.png')}
{block('mcp', 'spark', 'Built-in MCP server', '<p>Summit can run its own <a href="https://modelcontextprotocol.io">Model Context Protocol</a> server so a client such as Claude Code can inspect the running browser: tabs and pages through the Web Inspector protocol, the engine’s processes, JavaScript heap, caches, media players, compositors, logs and a sampling profiler.</p><p>It is off until you turn it on in <strong>Preferences › Developer</strong>, which also offers <strong>Copy Client Configuration</strong>. Requests need a random access token, and browser requests are refused.</p>', mcp, 'sh', [('MCP server', 'docs/mcp.md')])}
{block('webdriver', 'terminal', 'WebDriver', '<p><code>summitdriver</code> is WebKit’s WebDriver service, shipped with Summit as <code>safaridriver</code> is with Safari. Selenium, WebdriverIO or plain HTTP clients start a session; Summit opens an automated window with an orange address field. A session over plain HTTP:</p>', selenium, 'sh', [('WebDriver', 'docs/webdriver.md')])}
{block('extensions-api', 'puzzle', 'Extension APIs', '<p>Summit runs Chrome and Firefox WebExtensions natively: background scripts, content scripts, messaging, storage, tabs and windows, declarativeNetRequest and blocking webRequest, menus, commands, sidebars, cookies, containers, identity and more. Each API has its own design note and test record.</p>', links=[('WebExtension notes', REPO + '/tree/main/docs'), ('Extension stores', 'docs/extension-stores.md')], aside=api_list)}
{block('source', 'chip', 'Build from source', '<p>Summit’s application is C++ with native interfaces; the engine is WebKit with Summit’s patches in <code>engine/patches</code>. CI builds the air/OS and Haiku packages; for UI work, build against an engine staging directory. The portable core’s tests also run on Linux.</p>', build, 'sh', [('README', 'README.md'), ('Engine notes', 'engine/README.md')])}
<section class="contribute card"><div><h2>Report a problem or help out</h2><p>Bug reports with steps to reproduce, your air/OS or Haiku release and any crash report are the most useful thing you can send. Pull requests are welcome.</p></div>
<div class="actions"><a class="btn primary" href="{ISSUES}">Open an issue</a><a class="btn ghost" href="{REPO}/pulls">Pull requests</a></div></section>
</div>
{closing()}'''
    page('/developers/', 'Developers', 'Summit’s developer tools, built-in MCP server for AI debugging, WebDriver automation with summitdriver, WebExtension APIs and building from source.', body, '/developers/')


# ---------------------------------------------------------------- 404, sitemap

def not_found():
    body = f'''<section class="page-hero notfound"><div class="wrap">{eyebrow('404')}<h1>Off the map.</h1>
<p class="lead">This page is not on summitbrowser.works. It may have moved.</p>
<div class="actions"><a class="btn primary" href="{u('/')}">Back to base camp</a><a class="btn ghost" href="{u('/features/')}">Features</a></div></div></section>'''
    page('/404.html', 'Page not found', 'This page is not on summitbrowser.works.', body)
    PAGES.remove('/404.html')


def sitemap():
    urls = ''.join(f'<url><loc>{SITE_URL}{p}</loc></url>' for p in PAGES)
    (DIST / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (DIST / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / 'static', DIST)
    if not os.environ.get('BASE_PATH'):
        (DIST / 'CNAME').write_text(DOMAIN + '\n')
    (DIST / '.nojekyll').write_text('')
    home()
    features()
    compatibility()
    platforms()
    download()
    developers()
    migrate_pages.build(sys.modules[__name__])
    codecs_page.build(sys.modules[__name__])
    privacy_page.build(sys.modules[__name__])
    not_found()
    sitemap()
    print(f'built {len(PAGES) + 1} pages into {DIST}')


if __name__ == '__main__':
    main()
