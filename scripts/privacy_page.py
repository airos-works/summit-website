"""The Privacy page (/privacy/): written from Summit's docs/browser-privacy.md,
content-blocker.md, fingerprinting.md, link-and-network-privacy.md,
tor-windows.md, vpn.md, safe-browsing.md and site-permissions.md, as released
in Summit fc5d3c3 (4 December 2026). Text here is HTML: escape nothing twice."""

REVIEWED = ('fc5d3c3', '2026-12-05')

# On from the first start: (protection, default, where it is changed)
DEFAULTS = [
    ('Ad and tracker blocker', 'Standard', 'Preferences › Privacy › Trackers and ads, or per site in the shield'),
    ('Cookie notices hidden, never answered', 'On', 'Preferences › Privacy › Trackers and ads'),
    ('Trackers behind a site’s own names uncovered', 'On', 'With the blocker'),
    ('Cross-site tracking prevention', 'On', 'Preferences › Privacy, or per site in the shield'),
    ('Fingerprinting protection', 'On', 'Preferences › Privacy › Fingerprinting, or per site'),
    ('Tracking parameters removed from links', 'On', 'Preferences › Privacy › Links and network'),
    ('Tracking redirects skipped, AMP copies replaced', 'On', 'Preferences › Privacy › Links and network'),
    ('Sites that pages only bounce through forgotten', 'On', 'Preferences › Privacy › Links and network'),
    ('Global Privacy Control sent', 'On', 'Preferences › Privacy › Links and network'),
    ('Caches and connections kept apart per site', 'On', 'Preferences › Privacy › Links and network'),
    ('HTTPS tried first', 'On', 'Built in; HTTPS only per site in the shield'),
    ('Secure DNS', 'Automatic', 'Preferences › Network'),
    ('Fraudulent and malicious site warnings', 'On', 'Preferences › Security'),
]

LOADS = [  # content-blocker.md, Measurements (2 December 2026), X399
    ('theguardian.com', '2624 ms', '1834 ms', '12', '3490 ms'),
    ('edition.cnn.com', 'no load event in 25 s', '2998 ms', '39–40', '3078 ms'),
    ('bbc.com/news', '1788 ms', '578 ms', '17', '630 ms'),
    ('nytimes.com', '393 ms', '900 ms', '0', '860 ms'),
    ('reuters.com', '2456 ms', '652 ms', '0', '1462 ms'),
    ('dailymail.co.uk', '12006 ms', '4516 ms', '66–69', '3572 ms'),
    ('wikipedia.org', '736 ms', '726 ms', '0', '733 ms'),
    ('speedtest.net', '1302 ms', '1281 ms', '10', '1321 ms'),
]

FINGERPRINT = [  # fingerprinting.md, Cover Your Tracks on the X399, 2 December 2026
    ('Canvas hash', '18.39', '0.92 (randomised)'),
    ('WebGL hash', '18.39', '0.99 (randomised)'),
    ('AudioContext', '18.39', '1.4 (randomised)'),
]

SECTIONS = [
    {
        'id': 'blocker', 'icon': 'shield', 'title': 'A blocker built in',
        'lead': 'Summit blocks trackers and ads by itself, from the first start, in normal and private windows, containers and web apps. '
                'It reads the lists uBlock Origin and Brave use (EasyList, EasyPrivacy, uBlock Origin’s own lists and Brave’s list of '
                'trackers hidden behind sites’ own names), compiles them into WebKit content rule lists, the format of Safari’s content '
                'blockers, and matches each request in the page’s own process before it leaves. No extension, and no round trip per request.',
        'media': [('summit-shield.jpg', 'Summit’s shield panel open on allrecipes.com: 29 requests blocked on the page, listed by site with the filter list that stopped each, and buttons to forget the site or open the privacy settings')],
        'items': [
            ('Standard or Aggressive', 'Standard blocks other sites’ trackers and ads and spares a site’s own content, as Brave’s Standard Shields do. '
             'Aggressive blocks first-party requests too and applies every generic hiding rule. Off leaves your extensions alone.'),
            ('A shield for every site', 'The shield in the address field counts what was stopped. Its panel lists it by site and by the list that '
             'stopped it, takes the site’s shields down, and under Advanced sets its blocking level, cross-site cookies, scripts, '
             'fingerprinting protection and HTTPS only.'),
            ('Cosmetic filters and scriptlets', 'Element hiding, uBlock Origin’s scriptlets and procedural filters, harmless stand-ins for blocked '
             'scripts and <code>$csp</code> rules all apply, not only the network rules.'),
            ('Cookie notices hidden', 'EasyList’s cookie-notice list hides consent pop-ups without answering them. Optional lists hide social buttons, '
             'newsletter and open-in-app pop-ups, and chat widgets.'),
            ('Cloaked trackers uncovered', 'A tracker served under the site’s own name through a DNS alias (CNAME) is found from the DNS answer and '
             'blocked like the tracker it is.'),
            ('Your lists, your rules', 'Filter Lists… offers about 40 regional lists and takes lists or hosts files by address or from a file. '
             'My filters says why any line cannot apply, and Block Element… picks an element on the page and writes the rule.'),
            ('Fine beside uBlock Origin', 'Install uBlock Origin as well and Summit offers once to turn its own blocker off. Keep both if you like: '
             'a request either one blocks stays blocked.'),
            ('Light on memory', 'The compiled rules are one read-only file shared by every tab’s process. With ten Wikipedia tabs open the system '
             'used no more memory than with the blocker off; with ads on busy sites it used over a gigabyte less.'),
        ],
        'docs': [('Ad and tracker blocker', 'docs/content-blocker.md')],
        'table': 'loads',
    },
    {
        'id': 'report', 'icon': 'chart', 'title': 'The Privacy Report',
        'lead': 'History › Show Privacy Report shows what Summit’s protections did in the last 30 days: trackers and ads blocked, an estimate of '
                'the data saved, cross-site cookies refused, tracking parameters removed and pages upgraded to HTTPS, then the trackers '
                'seen most and the sites with the most of them. The start page shows the same counts in a card.',
        'media': [('summit-privacy-report.png', 'Summit’s Privacy Report after a few news and recipe sites: 127 trackers and 101 ads blocked, 3.6 MB of data saved, 4 cross-site cookies refused, and the most-seen trackers with how many sites each was on')],
        'items': [
            ('Kept on your computer', 'The counts live in your profile, in <code>privacy-stats.json</code>, and nowhere else. Nothing is sent anywhere.'),
            ('Site names only', 'Only registrable domains such as google-analytics.com or bbc.co.uk are kept: never a page’s address, path or query.'),
            ('Not for private windows', 'Only normal windows are counted.'),
            ('Cleared with history', 'Clear History removes the counts for the same time range. The start-page card can be hidden.'),
        ],
        'docs': [('Privacy statistics', 'docs/browser-privacy.md#privacy-statistics-and-the-privacy-report-342-2-december-2026')],
    },
    {
        'id': 'tracking', 'icon': 'cookie', 'title': 'Cross-site tracking prevention',
        'lead': 'Safari’s protections, from WebKit’s own Intelligent Tracking Prevention. Content from another site in a page (frames, images, '
                'scripts, fetches) neither sends nor stores its cookies, in normal and private windows and in containers.',
        'items': [
            ('Asked, not assumed', 'An embedded sign-in or comment frame can ask for its cookies with the Storage Access API after you click in it. '
             'Summit asks you, and remembers Block or Allow for that pair of sites.'),
            ('Exceptions you control', 'Sites allowed cross-site cookies, for a sign-in that breaks, and every remembered pair are listed in '
             'Preferences, where they can be changed or removed.'),
            ('Partitioned cookies still work', 'Cookies that belong to the site you are on (CHIPS) keep working in embeds that use them.'),
            ('Data that does not linger', 'As in Safari, cookies set by scripts last at most 7 days, the script-written storage of sites you have not '
             'used in 30 days of browsing is removed, and so is all data of sites classified as trackers.'),
        ],
        'docs': [('Tracking prevention', 'docs/browser-privacy.md#cross-site-tracking-prevention-141-1-november-2026')],
    },
    {
        'id': 'fingerprinting', 'icon': 'fingerprint', 'title': 'Fingerprinting protection',
        'lead': 'A page can tell one browser from another without cookies, from what the browser reports about the machine. Summit makes those '
                'reads either noisy, so the same computer answers differently on every site and in every session, or the same on every Summit. '
                'Brave’s approach for read-back, Safari’s for plain values, built on WebKit’s advanced privacy protections.',
        'items': [
            ('Noise per site and session', 'Canvas, WebGL, WebGPU and Web Audio read-back change by a few values in a thousand, keyed to the site '
             'and the session: steady across reloads and tabs, different on another site, after a restart and in a private window.'),
            ('Values every Summit shares', 'Fonts limited to the system’s Noto families, eight processor cores, the window as the screen, one '
             'language, the voices of your language, generic WebGL and WebGPU names, a fixed set of WebGL extensions, and sensor readings rounded.'),
            ('Fingerprinting scripts cut off', 'Scripts from known commercial fingerprinting services get a fixed canvas, no voices, origin-only '
             'referrers and addresses without tracking parameters. Anti-fraud and bot defence, which banks and shops rely on, are left alone.'),
            ('Pages look the same', 'The noise is below what an eye or ear can notice, framebuffers a page draws for itself read back exactly, and '
             'Speedometer 3.1 does not change. Turn it off for one site in the shield panel or in Preferences.'),
        ],
        'docs': [('Fingerprinting', 'docs/fingerprinting.md')],
        'table': 'fingerprint',
        'note': 'Summit’s own user agent says Haiku, which few browsers send, so fingerprinting tests still call it unique; a Chrome, Firefox, '
                'Safari or Edge preset in Preferences › Compatibility hides that. Your IP address, a site’s own cookies and server-side signals '
                'are not fingerprinting: a VPN or a Tor window is the tool for those.',
    },
    {
        'id': 'links', 'icon': 'link', 'title': 'Clean links',
        'lead': 'Tracking travels in addresses too. Summit takes it out before the request is sent, using Brave’s navigation, clean-URL and '
                'debounce lists, which it brings up to date every week.',
        'items': [
            ('Tracking parameters removed', 'Click identifiers such as <code>fbclid</code>, <code>gclid</code>, <code>msclkid</code> and '
             '<code>mc_eid</code> are dropped from navigations to another site: links clicked, typed or pasted, links opened from other '
             'applications, and server redirects. A site’s own links and form submissions are left alone.'),
            ('Tracking redirects skipped', 'A link through a known redirector (l.facebook.com, affiliate networks, mail trackers) goes straight to '
             'where it leads, through up to five hops. Publishers’ pages open instead of Google’s and other caches’ AMP copies.'),
            ('Bounce trackers forgotten', 'Sites that pages only bounce through, without you acting on them, lose their cookies and storage an hour '
             'later, unless you have used them in the last 45 days or keep them signed in.'),
            ('Copy Clean Link', 'Edit › Copy Clean Link (Shift+Alt+L) and the link, page and address menus copy an address without '
             '<code>utm_*</code> and the other tracking parameters. File › Share… shares the clean address too.'),
        ],
        'docs': [('Link and network privacy', 'docs/link-and-network-privacy.md')],
    },
    {
        'id': 'network', 'icon': 'globe', 'title': 'Network privacy',
        'lead': 'What a site, or anyone on the way, can learn from the connection itself.',
        'items': [
            ('Global Privacy Control', 'Tell websites not to sell or share your data: <code>Sec-GPC: 1</code> goes with every request, and '
             '<code>navigator.globalPrivacyControl</code> is true. Private windows always send it.'),
            ('Network state kept per site', 'A third party embedded on two sites gets separate connections, TLS session tickets, DNS cache, HTTP '
             'cache and HTTP/3 upgrades on each, so it cannot link your visits through them. Ordinary first-party browsing keeps its shared '
             'connections, at no cost.'),
            ('Secure DNS', 'Automatic by default: when your network’s resolver is one of the known providers, Summit asks it over HTTPS instead. '
             'Or choose Cloudflare, Quad9, Mullvad, Google, NextDNS or your own address, with no fallback to plain DNS.'),
            ('Proxies', 'The system’s settings, none, or HTTP, HTTPS and SOCKS5 proxies with name lookups through the proxy, for the profile or per '
             'container. Summit’s own requests use them too, and extensions can set them with the proxy API.'),
            ('HTTPS first', '<code>http://</code> addresses are tried over HTTPS first, falling back only when a site has no usable HTTPS. HTTPS only '
             'can be required for a site in its shield panel.'),
            ('Changes of network noticed', 'When the route changes, for a VPN or anything else, new loads never reuse a connection or a DNS answer '
             'from before.'),
        ],
        'docs': [('Link and network privacy', 'docs/link-and-network-privacy.md'), ('HTTPS-First', 'docs/web-apis.md#https-first-160')],
    },
    {
        'id': 'forgetting', 'icon': 'trash', 'title': 'Private windows and forgetting',
        'lead': 'Decide what Summit keeps, for how long, and for which sites.',
        'media': [('summit-private.png', 'A private window’s start page explaining what Summit forgets and keeps')],
        'items': [
            ('Private windows', 'Nothing you visit is added to history. Cookies, site data and caches live in memory and are gone when the last '
             'private window closes. Extensions run there only if you allow them one by one.'),
            ('Containers', 'Personal, Work, Banking and Shopping containers keep cookies and site storage apart from each other and from the '
             'profile, side by side in the same window.'),
            ('Forget This Site…', 'From the shield panel or the tab menu: the site’s cookies, storage and cache in every container, its pages in '
             'history, typed form values, permissions and protection choices go at once. Saved passwords stay.'),
            ('Forget sites when their last tab closes', 'If you choose: a site’s cookies, storage and cache go 30 seconds after its last tab '
             'closes, except for the sites you keep signed in.'),
            ('Clear when Summit quits', 'Any of history and form values, the cache, cookies and site data, and the downloads list.'),
            ('Clear by time or by site', 'The last hour, day, week, four weeks or all time; or chosen sites from a list of what each keeps, largest '
             'first. Extensions keep their own data.'),
        ],
        'docs': [('Private windows', 'docs/browser-privacy.md'), ('Forgetting', 'docs/link-and-network-privacy.md#preferences--history-and-data--forgetting-328'),
                 ('Containers', 'docs/webextensions-containers.md')],
    },
    {
        'id': 'tor', 'icon': 'onion', 'title': 'Private windows with Tor',
        'lead': 'File › New Private Window with Tor opens a private window whose traffic goes through Tor, as Brave’s do. Summit runs its own '
                'tor for these windows, downloaded the first time you open one: the <code>summit_tor</code> package of the same release, its '
                'checksum verified, installed with pkgman and updated with Summit.',
        'items': [
            ('Each site on its own circuits', 'Requests carry their top-level site to tor, so different sites travel different circuits. '
             'New Tor Connection for This Site gives the current one fresh circuits.'),
            ('Nothing outside Tor', 'Names are resolved by tor; WebRTC, WebTransport and HTTP/3 are off; no extensions run; and nothing loads '
             'until tor has connected.'),
            ('Onion sites', '<code>.onion</code> addresses load only in Tor windows, with an onion in place of the lock. Anywhere else they are '
             'refused before any lookup. Sites that publish an Onion-Location get an onion button.'),
            ('Bridges where Tor is blocked', 'Built-in obfs4, Snowflake or meek bridges, or your own bridge lines from bridges.torproject.org.'),
            ('The strictest protection', 'Fingerprinting protection whatever a site’s shields say, Safari’s user agent, and the page area rounded '
             'to steps of 200 × 100 as Tor Browser rounds its windows. Searches go to DuckDuckGo’s onion service.'),
            ('Warnings where it matters', 'Location, camera, microphone and screen-sharing prompts say that sharing can identify you, and opening a '
             'download in another program asks first.'),
        ],
        'docs': [('Tor windows', 'docs/tor-windows.md')],
        'note': 'Not a replacement for Tor Browser. A Tor window hides the sites you visit from your network and your address from the sites, '
                'but a browser not built for Tor from the ground up is easier to fingerprint. If you need strong anonymity, use Tor Browser.',
    },
    {
        'id': 'vpn', 'icon': 'lock', 'title': 'Proton VPN in the toolbar',
        'lead': 'air/OS includes Proton VPN’s native, system-wide app. Summit’s VPN button drives it: connect to the fastest server or to a '
                'country, see where you exit, and disconnect, without leaving the browser.',
        'items': [
            ('State at a glance', 'Outlined when off, amber while connecting, green with the exit country (VPN NL) when connected, red when the '
             'app could not connect.'),
            ('Told when it changes', 'Every window says when the VPN comes up or goes down, however it was switched, and new loads start afresh.'),
            ('Where the app is missing', 'On air/OS the menu installs Proton’s app; it also offers Proton’s browser extension.'),
            ('Out of the way if unused', 'Hide VPN Button, or Preferences › General › Appearance.'),
        ],
        'docs': [('Proton VPN', 'docs/vpn.md')],
    },
    {
        'id': 'safety', 'icon': 'alert', 'title': 'Safety',
        'lead': 'Warnings before harm, and the permissions and secrets in your hands.',
        'items': [
            ('Fraudulent site warnings', 'Phishing and malware lists (about 150,000 phishing domains and 110,000 malware addresses) are downloaded '
             'in the background and checked on your computer. The pages you visit are never sent anywhere to be checked.'),
            ('Certificates you can read', 'Clear warnings for broken or untrusted certificates, and connection details for every page.'),
            ('Permissions per site', 'Camera, microphone, location, notifications, devices and cross-site cookies are asked per site, and every '
             'answer can be changed or removed in Preferences › Site Permissions.'),
            ('Location, explained first', 'A site you allow to know your location gets it from BeaconDB, the open successor of Mozilla Location '
             'Service, from nearby Wi-Fi networks. The question says so before you answer.'),
            ('Passwords and passkeys', 'Saved passwords live in the system key store. Web Authentication passkeys are kept by Summit and confirmed '
             'with a fingerprint where air/OS has a reader.'),
            ('Crash reports only if you send them', 'A crashed tab offers Send Report…, which fills in a GitHub issue form; nothing is filed until '
             'you submit it.'),
        ],
        'docs': [('Site warnings', 'docs/safe-browsing.md'), ('Site permissions', 'docs/site-permissions.md'), ('Passkeys', 'docs/webauthn-passkeys.md'),
                 ('Crash reports', 'docs/crash-reports.md')],
    },
]

OWN_CONNECTIONS = [
    ('Updates', 'Checking for new Summit builds and extension updates.'),
    ('Filter lists', 'The blocker’s lists and Brave’s link lists, kept up to date in the background.'),
    ('Site warning lists', 'Downloaded every few hours; the pages you visit are checked against them on your computer.'),
    ('Extension stores', 'When you open the Chrome Web Store or Firefox Add-ons, or an extension updates.'),
    ('Translation models', 'Downloaded once for a pair of languages; translation itself runs on your computer.'),
    ('Location', 'BeaconDB, only for a site you allowed to know your location.'),
]

NOT_YET = [
    (339, 'WebRTC IP handling: no local or real address leaking from calls'),
    (340, 'Asking before a website connects to localhost or the local network'),
    (343, 'HTTPS-Only mode: a warning before any page loads over http'),
    (344, 'Site permissions that expire: this visit, a day, a week'),
    (345, 'Off-the-record visits for sensitive sites'),
    (352, 'Proxy auto-configuration (PAC and WPAD)'),
    (353, 'Encrypted Client Hello, and uncovering cloaked trackers under secure DNS'),
    (357, 'Tor windows on Linux and Android'),
]


def build(h):
    """h: the build module (helpers u, icon, eyebrow, shot, doc, day, page, closing, REPO, ISSUES)."""
    defaults = ''.join(f'<tr><th scope="row">{p}</th><td>{d}</td><td>{w}</td></tr>' for p, d, w in DEFAULTS)
    loads = ''.join(f'<tr><th scope="row">{s}</th><td>{off}</td><td>{std} <span class="muted">({n})</span></td><td>{ubo}</td></tr>'
                    for s, off, std, n, ubo in LOADS)
    tables = {
        'loads': f'''<h3 class="ptable-title">Page loads with and without the blocker</h3>
<div class="table-wrap"><table class="ptable"><thead><tr><th>Site</th><th>Blocker off</th><th>Standard (requests blocked)</th><th>uBlock Origin</th></tr></thead>
<tbody>{loads}<tr class="sum"><th scope="row">All eight</th><td>21.3 s</td><td>13.5 s</td><td>15.1 s</td></tr></tbody></table></div>
<p class="small muted">Load event, mean of two runs, on the X399 (Threadripper 1950X) on 2 December 2026, with an engine built without profile-guided optimisation. Speedometer 3.1: blocker off 10.23, Standard 10.23, uBlock Origin alone 9.90.</p>''',
        'fingerprint': f'''<h3 class="ptable-title">Cover Your Tracks, bits of identifying information</h3>
<div class="table-wrap"><table class="ptable"><thead><tr><th>Value</th><th>Protection off</th><th>Protection on</th></tr></thead>
<tbody>{''.join(f'<tr><th scope="row">{v}</th><td>{a}</td><td>{b}</td></tr>' for v, a, b in FINGERPRINT)}</tbody></table></div>
<p class="small muted">The X399, 2 December 2026. 18.39 bits is the most the test gives: no other browser in its sample matched. With protection on, the three hashes are different on every site and in every session, so they no longer follow you; the Raspberry Pi 4 gave the same figures.</p>''',
    }

    toc = ''.join(f'<li><a href="#{s["id"]}">{h.icon(s["icon"], "icon tiny")}{s["title"]}</a></li>' for s in SECTIONS)
    sections = []
    for s in SECTIONS:
        items = ''.join(f'<li><h4>{t}</h4><p>{d}</p></li>' for t, d in s['items'])
        media = ''.join(h.shot(name, alt, 'frame') for name, alt in s.get('media', []))
        note = f'<p class="note">{s["note"]}</p>' if s.get('note') else ''
        docs = ' '.join(f'<a href="{h.doc(p)}">{t}</a>' for t, p in s['docs'])
        sections.append(f'''<section class="fsection{' has-media' if media else ''}" id="{s['id']}">
<div class="fsection-head"><span class="ficon">{h.icon(s['icon'])}</span><div><h2>{s['title']}</h2><p class="lead">{s['lead']}</p></div></div>
{f'<div class="fmedia">{media}</div>' if media else ''}
<ul class="fitems">{items}</ul>{note}{tables.get(s.get('table'), '')}
<p class="fdocs"><span>Design notes</span>{docs}</p></section>''')

    own = ''.join(f'<li><h4>{t}</h4><p>{d}</p></li>' for t, d in OWN_CONNECTIONS)
    nxt = ''.join(f'<li><a href="{h.ISSUES}/{n}">#{n}</a> {t}</li>' for n, t in NOT_YET)
    commit, reviewed = REVIEWED
    body = f'''<section class="page-hero"><div class="wrap">
{h.eyebrow('Privacy')}<h1>Your browsing, <span class="grad">kept to yourself.</span></h1>
<p class="lead">Summit blocks trackers and ads, blurs its fingerprint, cleans tracking out of links and keeps each site’s network state apart, from the first start and without an extension. What it learns about your browsing stays on your computer, and every protection can be turned down for a site that needs it.</p>
<div class="actions"><a class="btn primary" href="{h.u('/download/')}">{h.icon('download')} Download Summit</a><a class="btn ghost" href="{h.doc('docs/browser-privacy.md')}">Privacy design notes {h.icon('external', 'icon tiny')}</a></div></div></section>

<section class="wrap section stats-section">
<dl class="stats">
<div><dt>protections on from the first start, with nothing to set up</dt><dd><span class="grad">{len(DEFAULTS)}</span></dd></div>
<div><dt>less time to load eight busy news sites with the blocker on: 21.3 s down to 13.5 s</dt><dd>37<small>%</small></dd></div>
<div><dt>Speedometer 3.1 cost of the built-in blocker; uBlock Origin’s round trips cost about 3 %</dt><dd>0<small>%</small></dd></div>
<div><dt>bits of identity in Summit’s canvas for Cover Your Tracks with protection on, down from 18.39</dt><dd>0.92</dd></div>
</dl></section>

<section class="wrap section defaults-section" id="defaults">
<div class="section-head">{h.eyebrow('Defaults')}<h2>On from the first start.<br><span class="muted">Change any of it, for every site or just one.</span></h2></div>
<div class="table-wrap"><table class="ptable defaults"><thead><tr><th>Protection</th><th>Default</th><th>Where to change it</th></tr></thead><tbody>{defaults}</tbody></table></div>
</section>

<div class="wrap features-layout">
<nav class="toc" aria-label="Privacy topics"><p class="toc-title">On this page</p><ul>{toc}<li><a href="#own">{h.icon('globe', 'icon tiny')}Summit’s own connections</a></li><li><a href="#next">{h.icon('spark', 'icon tiny')}Not done yet</a></li></ul></nav>
<div class="features-main">{''.join(sections)}
<section class="fsection" id="own"><div class="fsection-head"><span class="ficon">{h.icon('globe')}</span><div><h2>Summit’s own connections</h2>
<p class="lead">Besides the pages you open, Summit connects for these, each through your proxy when you have one. Tor windows never carry them.</p></div></div>
<ul class="fitems">{own}</ul></section>
<section class="fsection" id="next"><div class="fsection-head"><span class="ficon">{h.icon('spark')}</span><div><h2>Not done yet</h2>
<p class="lead">Open issues on GitHub, with no dates. Follow them, or add your own.</p></div></div>
<ul class="issue-list">{nxt}</ul></section>
<p class="small muted">Written from Summit’s design notes and reviewed against Summit {commit} on {h.day(reviewed)}: everything above is in the air/OS and Haiku packages of that build. Proton VPN’s app is part of air/OS.</p>
</div></div>
{h.closing()}'''
    h.page('/privacy/', 'Privacy',
           'Summit’s privacy protections: a built-in ad and tracker blocker with per-site shields, fingerprinting protection, clean links, '
           'Global Privacy Control, network partitioning, secure DNS, private windows with Tor and a Privacy Report kept on your computer.',
           body, '/privacy/')
