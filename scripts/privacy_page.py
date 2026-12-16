"""The Privacy page (/privacy/): written from Summit's docs/browser-privacy.md,
content-blocker.md, fingerprinting.md, link-and-network-privacy.md,
certificate-warnings.md, off-the-record.md, tor-windows.md, vpn.md,
saved-passwords.md, webauthn-passkeys.md, sync.md, extensions.md,
safe-browsing.md, site-permissions.md, modern-downloads.md, hardening.md,
clipboard-and-drag.md, page-translation.md, updates.md and webgpu.md, and from
src/core/OwnConnections.h, as released in Summit e08b7c77 (16 December 2026,
the "latest" air/OS and Haiku packages). The Summit for Android section is from
docs/android.md, content-blocker.md and fingerprinting.md as released in the
Android build of b309b64c (14 December 2026, "latest-android"); work merged
since then is named in its note, not described as released. The Summit for
Linux section is from docs/linux.md, tor-windows.md and
link-and-network-privacy.md as released in the Linux build of a24b863a
(16 December 2026, "latest-linux"). The Windows preview has no privacy notes
of its own and is not described. Text here is HTML: escape nothing twice."""

REVIEWED = ('e08b7c7', '2026-12-16')
ANDROID_REVIEWED = 'b309b64'
LINUX_REVIEWED = 'a24b863'

# On from the first start: (protection, default, where it is changed)
DEFAULTS = [
    ('Ad and tracker blocker', 'Standard', 'Preferences › Privacy › Trackers and ads, or per site in the shield'),
    ('Cookie notices hidden, never answered', 'On', 'Preferences › Privacy › Trackers and ads'),
    ('Trackers behind a site’s own names uncovered', 'On', 'With the blocker'),
    ('Social and video embeds held until you click', 'On', 'Preferences › Privacy, or Always for this site on the placeholder'),
    ('Cross-site tracking prevention', 'On', 'Preferences › Privacy, or per site in the shield'),
    ('Fingerprinting protection', 'On', 'Preferences › Privacy › Fingerprinting, or per site'),
    ('Tracking parameters removed from links', 'On', 'Preferences › Privacy › Links and network'),
    ('Tracking redirects skipped, AMP copies replaced', 'On', 'Preferences › Privacy › Links and network'),
    ('Sites that pages only bounce through forgotten', 'On', 'Preferences › Privacy › Links and network'),
    ('Referrers to other sites cut to the origin', 'On', 'Built in'),
    ('Link pings and ad attribution reports', 'Never sent', 'Built in'),
    ('Global Privacy Control sent', 'On', 'Preferences › Privacy › Links and network'),
    ('Caches and connections kept apart per site', 'On', 'Preferences › Privacy › Links and network'),
    ('WebRTC on the main connection only, local addresses hidden', 'On', 'Preferences › Privacy › WebRTC may use'),
    ('Asked before a site reaches your local network or this computer', 'On', 'Preferences › Site Permissions'),
    ('HTTPS tried first', 'On', 'Preferences › Privacy › Always use HTTPS, or per site in the shield'),
    ('Sites that require HTTPS never loaded over http (HSTS, with a preload list)', 'On', 'Built in'),
    ('Certificate Transparency and TLS 1.2 or later required', 'On', 'Built in'),
    ('The site’s name encrypted in the TLS hello (ECH), where the site offers it', 'With secure DNS', 'Preferences › Network'),
    ('Certificate exceptions expire after a week', 'On', 'Built in; Forget This Site removes them sooner'),
    ('Camera, microphone and location answers last this visit', 'This visit', 'The question’s Remember menu, or Preferences › Site Permissions'),
    ('Private windows keep every protection up', 'On', 'Built in'),
    ('Private and Tor windows locked when the screen saver starts', 'On', 'Preferences › History and Data'),
    ('Secure DNS', 'Automatic', 'Preferences › Network'),
    ('Fraudulent and malicious site warnings, for pages, frames and downloads', 'On', 'Preferences › Security'),
    ('A page’s second automatic download held until you allow it', 'On', 'Built in'),
    ('Saved passwords, cards and passkeys encrypted', 'On', 'A primary password in Preferences › Browsing › Passwords'),
    ('Filter, site warning and link privacy lists checked against Summit’s signature', 'On', 'Built in'),
    ('Extensions only with their store’s signature', 'On', 'Extension developer mode in Preferences › Developer'),
    ('Known malicious extensions turned off', 'On', 'The Extensions window'),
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
             'stopped it, shows what scripts read to tell machines apart, takes the site’s shields down, turns on hardened mode, and under Advanced sets its '
             'blocking level, cross-site cookies, scripts, fingerprinting protection and HTTPS only.'),
            ('Cosmetic filters and scriptlets', 'Element hiding, uBlock Origin’s scriptlets and procedural filters, harmless stand-ins for blocked '
             'scripts and <code>$csp</code> rules all apply, not only the network rules.'),
            ('Cookie notices hidden', 'EasyList’s cookie-notice list hides consent pop-ups without answering them. Optional lists hide social buttons, '
             'newsletter and open-in-app pop-ups, and chat widgets.'),
            ('Click to load embeds', 'Other sites’ YouTube and Vimeo players and X, Facebook, Instagram and TikTok posts tell those companies, '
             'with their cookies, which pages you read. Summit puts a placeholder in their place that names them: Load brings in that one (a '
             'YouTube player from youtube-nocookie.com), Always for this site brings in all of the site’s embeds.'),
            ('Cloaked trackers uncovered', 'A tracker served under the site’s own name through a DNS alias (CNAME) is found from the DNS answer, '
             'also when names go over secure DNS, and blocked like the tracker it is. A cookie the site’s own page gets through such an alias lasts '
             'a week at most.'),
            ('Your lists, your rules', 'Filter Lists… offers about 40 regional lists and takes lists or hosts files by address or from a file. '
             'My filters says why any line cannot apply, and Block Element… picks an element on the page and writes the rule.'),
            ('Fine beside uBlock Origin', 'Install uBlock Origin as well and Summit offers once to turn its own blocker off. Keep both if you like: '
             'a request either one blocks stays blocked.'),
            ('Light on memory', 'The compiled rules are one read-only file shared by every tab’s process. With ten Wikipedia tabs open the system '
             'used no more memory than with the blocker off; with ads on busy sites it used over a gigabyte less.'),
        ],
        'docs': [('Ad and tracker blocker', 'docs/content-blocker.md'), ('Click to load', 'docs/content-blocker.md#click-to-load-embeds-469')],
        'table': 'loads',
    },
    {
        'id': 'report', 'icon': 'chart', 'title': 'The Privacy Report',
        'lead': 'History › Show Privacy Report shows what Summit’s protections did in the last 30 days: trackers and ads blocked, an estimate of '
                'the data saved, cross-site cookies refused, tracking parameters removed, pages upgraded to HTTPS, dangerous pages and downloads '
                'stopped and fingerprinting attempts seen, then the trackers seen most and the sites with the most of them. The start page shows '
                'the same counts in a card.',
        'media': [('summit-privacy-report.png', 'Summit’s Privacy Report after a few news and recipe sites: 127 trackers and 101 ads blocked, 3.6 MB of data saved, 4 cross-site cookies refused, and the most-seen trackers with how many sites each was on')],
        'items': [
            ('Kept on your computer', 'The counts live in your profile, in <code>privacy-stats.json</code>, and nowhere else. Nothing is sent anywhere.'),
            ('Site names only', 'Only registrable domains such as google-analytics.com or bbc.co.uk are kept: never a page’s address, path or query.'),
            ('Not for private windows', 'Only normal windows are counted.'),
            ('Cleared with history', 'Clear History removes the counts for the same time range. The start-page card can be hidden.'),
            ('Test it yourself', 'Type <code>summit:privacy-test</code> in the address field. Summit serves two test sites from this computer, with no '
             'third-party test site, and checks Global Privacy Control, link cleaning, referrers, third-party cookies, storage and cache '
             'partitioning, fingerprinting and WebRTC addresses, then shows what a site sees. Every release runs it too, in normal and private '
             'windows on a fresh Haiku system, and is not published unless every default protection passes.'),
        ],
        'docs': [('Privacy statistics', 'docs/browser-privacy.md#privacy-statistics-and-the-privacy-report-342-2-december-2026'),
                 ('Privacy self-test', 'docs/browser-privacy.md#privacy-self-test-473-6-december-2026')],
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
            ('Visited links per site', 'Within a tab, each site sees only the links visited while you were on it, so a page cannot test where you '
             'went before.'),
        ],
        'docs': [('Tracking prevention', 'docs/browser-privacy.md#cross-site-tracking-prevention-141-1-november-2026')],
    },
    {
        'id': 'fingerprinting', 'icon': 'fingerprint', 'title': 'Fingerprinting protection',
        'lead': 'A page can tell one browser from another without cookies, from what the browser reports about the machine. Summit makes those '
                'reads either noisy, so the same computer answers differently on every site and in every session, or the same on every Summit. '
                'Brave’s approach for read-back, Safari’s for plain values, built on WebKit’s advanced privacy protections.',
        'items': [
            ('Noise per site and session', 'Canvas, WebGL, WebGPU and Web Audio read-back change by a few values in a thousand, and text '
             'measurements by a 64th of a pixel or two, keyed to the site and the session: steady across reloads and tabs, different on another '
             'site, after a restart and in a private window. Every way of reading back gets it, in any WebGL format or buffer and any WebGPU texture format, and the page’s '
             'dedicated, shared and service workers read the same values as the page.'),
            ('Values every Summit shares', 'Fonts limited to the system’s Noto families and three Liberation families that come with Summit: '
             'Arial and Helvetica are drawn in Liberation Sans, Times New Roman in Liberation Serif and Courier New in Liberation Mono, other '
             'common names in the Noto family they look like, and system fonts at their defaults whatever you chose in Appearance. Also eight '
             'processor cores, the window as the screen (in frames too), one language, the voices of your language, generic WebGL and WebGPU '
             'names, a fixed set of WebGL extensions, WebGL and WebGPU limits rounded to common values, a 48 kHz audio rate and one audio '
             'latency, sensor readings rounded, and clocks in steps of 2 ms.'),
            ('Less to read in the first place', 'No camera or microphone is listed before a site may use one, the length of a tab’s history '
             'counts only the pages of the current site, and the Media Capabilities API no longer says whether a video would play in hardware.'),
            ('Fingerprinting scripts cut off', 'Scripts from known commercial fingerprinting services get a fixed canvas, no voices, origin-only '
             'referrers and addresses without tracking parameters. Anti-fraud and bot defence, which banks and shops rely on, are left alone.'),
            ('What scripts read, in the shield', 'The shield panel lists which script sites read the canvas, WebGL, audio, voices or the processor '
             'count, and marks one that reads three or more “like fingerprinting”. The Privacy Report counts them.'),
            ('Blend in', 'Off by default, under the protection switch: protected pages get Safari’s user agent on macOS instead of Summit’s, which '
             'names Haiku, every page sees English (en-US) as the only language, as in Tor windows, and, as in Safari, pages find no WebUSB, '
             'WebHID, Web Bluetooth or motion sensors. Haiku’s keys reach a page that is told “Mac” as a Mac’s. Tor windows always blend in.'),
            ('Your VPN’s time zone, your language back', 'Two choices that go with Blend in, both off by default: protected pages take the time '
             'zone of your VPN’s or proxy’s exit, worked out on your computer from the country (and the city, where the VPN app gives one), and '
             'pages sent in English can be translated back into your language, on your computer.'),
            ('Pages look the same', 'The noise is below what an eye or ear can notice, small reads a page makes of its own drawing (picking under '
             'the pointer) come back exact, and Speedometer 3.1 does not change. Turn it off for one site in the shield panel or in Preferences.'),
        ],
        'docs': [('Fingerprinting', 'docs/fingerprinting.md')],
        'table': 'fingerprint',
        'note': 'Summit’s own user agent says Haiku, which few browsers send, so fingerprinting tests still call it unique; Blend in, or a '
                'Chrome, Firefox, Safari or Edge preset in Preferences › Compatibility, hides that. Your IP address, a site’s own cookies and '
                'server-side signals are not fingerprinting: a VPN or a Tor window is the tool for those.',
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
            ('Referrers cut to the origin', 'A request to another site, navigations included, says at most which site you came from, never the '
             'page, whatever the page asks for. Firefox and Safari do the same.'),
            ('No pings, no ad attribution', '<code>&lt;a ping&gt;</code> click reports are never sent, and WebKit’s Private Click Measurement, '
             'which reports ad clicks to advertisers later, is off.'),
            ('Copy Clean Link', 'Edit › Copy Clean Link (Shift+Alt+L) and the link, page and address menus copy an address without '
             '<code>utm_*</code> and the other tracking parameters. File › Share… shares the clean address too.'),
        ],
        'docs': [('Link and network privacy', 'docs/link-and-network-privacy.md'),
                 ('Referrers and ad attribution', 'docs/link-and-network-privacy.md#referrers-ad-attribution-devices-webrtc-and-visited-466-468-470-339')],
    },
    {
        'id': 'network', 'icon': 'globe', 'title': 'Network privacy',
        'lead': 'What a site, or anyone on the way, can learn from the connection itself.',
        'items': [
            ('Global Privacy Control', 'Tell websites not to sell or share your data: <code>Sec-GPC: 1</code> goes with every request, and '
             '<code>navigator.globalPrivacyControl</code> is true. Private windows always send it.'),
            ('Network state kept per site', 'A third party embedded on two sites gets separate connections, TLS session tickets, DNS cache, HTTP '
             'cache and HTTP/3 upgrades on each, so it cannot link your visits through them. Private, Tor and container sessions keep their own, '
             'forgotten with them. Ordinary first-party browsing keeps its shared connections, at no cost.'),
            ('Secure DNS', 'Automatic by default: when your network’s resolver is one of the known providers, Summit asks it over HTTPS instead. '
             'Or choose Cloudflare, Quad9, Mullvad, Google, NextDNS or your own address, with no fallback to plain DNS.'),
            ('Proxies', 'The system’s settings, none, HTTP, HTTPS and SOCKS5 proxies with name lookups through the proxy, or a proxy '
             'auto-configuration (PAC) script, with WPAD if you ask for it; for the profile or per container. WebRTC and name lookups follow '
             'it too, WebTransport is refused rather than go around it, and extensions can set it with the proxy API, for every request or one at a time.'),
            ('WebRTC without your addresses', 'By default calls use the main connection only, and this computer’s local addresses hide behind '
             'random names until a page has the camera or microphone. Only the public address, or only relay servers, hide more. Behind a proxy, '
             'calls go through relays over the proxy, so the relay sees the proxy’s address.'),
            ('Your local network asked about', 'A public site that connects to a device on your local network, or to a program on this computer, '
             'is held until you answer, and the answer is kept per site. The check uses the address actually reached, so a public name that '
             'points to a local address does not get round it, and nothing is sent before you answer, WebSockets included. A public site’s '
             'service workers and shared workers reach it only if the site already may, since a worker has no page to ask in.'),
            ('Preloading on your terms', 'One switch in Preferences › Privacy, Preload pages and connect to sites ahead of time, covers prefetching, preconnecting, DNS '
             'prefetching and speculation rules. Private windows and Aggressive blocking never preload.'),
            ('Changes of network noticed', 'When the route changes, for a VPN or anything else, new loads never reuse a connection or a DNS answer '
             'from before.'),
        ],
        'docs': [('Link and network privacy', 'docs/link-and-network-privacy.md'),
                 ('WebRTC and devices', 'docs/link-and-network-privacy.md#referrers-ad-attribution-devices-webrtc-and-visited-466-468-470-339')],
    },
    {
        'id': 'https', 'icon': 'lock', 'title': 'Secure connections',
        'lead': 'Summit tries HTTPS everywhere, says plainly when a page is not secure, and checks certificates as Chrome and Firefox do.',
        'items': [
            ('HTTPS first, or HTTPS only', '<code>http://</code> addresses are tried over HTTPS first, falling back only when a site has no usable '
             'HTTPS. Turn on Preferences › Privacy › Always use HTTPS, or HTTPS only for one site in its shield, and a site without HTTPS shows a '
             'warning first, with Go Back or Continue to the http site. Addresses on your own network are exempt; Tor windows always use it.'),
            ('“Not secure”, said plainly', 'An http page is marked Not secure in the address field, forms and downloads over http are warned '
             'about, and passwords are never saved or filled there.'),
            ('Sites that require HTTPS', 'Chromium’s preload list of sites that require HTTPS ships with Summit, and a site’s own '
             'Strict-Transport-Security header is honoured: those sites never load over http, and their certificate errors cannot be passed. '
             'Only the site you are on can set it, so a third party cannot use it to recognise you, and every container and private session '
             'keeps its own.'),
            ('Certificate Transparency', 'A certificate must have been publicly logged, as Chrome requires. The log list ships with Summit and is '
             'never fetched. TLS 1.2 or later is required, RSA key exchange and CBC-SHA1 suites are refused, and a stapled answer saying a certificate was revoked '
             'stops the connection. Summit never asks a certificate authority about the sites you visit.'),
            ('The site’s name encrypted', 'With secure DNS, a site that publishes an Encrypted Client Hello key gets the name of the site only '
             'inside the encrypted hello, so your network sees the hosting provider’s public name instead. Other sites get a stand-in ECH '
             'extension, as Chrome and Firefox send, so that real ECH does not stand out. Not with your network’s own DNS, nor in Tor windows, '
             'where the Tor exit looks names up.'),
            ('Exceptions that expire', 'Visit Anyway trusts that one certificate for a week, and in a private or Tor window only until the window '
             'closes. Forget This Site removes it sooner.'),
            ('An address you can read', 'Clear warnings for broken or untrusted certificates and connection details for every page. The address '
             'field hides user names written into addresses, emphasises the real site and keeps it in view.'),
            ('Sign-in pages on public Wi-Fi', 'When pages fail to load, Summit checks for a hotel or café sign-in page (at captive.apple.com, as '
             'Safari does) and opens it in a tab of its own.'),
        ],
        'docs': [('Certificate warnings', 'docs/certificate-warnings.md'), ('HSTS, TLS and Certificate Transparency', 'docs/link-and-network-privacy.md'),
                 ('HTTPS-First', 'docs/web-apis.md#https-first-160')],
    },
    {
        'id': 'forgetting', 'icon': 'trash', 'title': 'Private windows and forgetting',
        'lead': 'Decide what Summit keeps, for how long, and for which sites.',
        'media': [('summit-private.png', 'A private window’s start page explaining what Summit forgets and keeps')],
        'items': [
            ('Private windows', 'Nothing you visit is added to history. Cookies, site data, caches and the videos you play live in memory and are '
             'gone when the last private window closes. Extensions run there only if you allow them one by one.'),
            ('Stricter in private', 'Tracking prevention, fingerprinting protection and the blocker (Standard at least) stay on for every site, '
             'whatever was turned down in normal windows. Of the saved permissions only refusals carry over, saved zoom levels do not, and '
             'nothing is connected to ahead of time.'),
            ('Locked when you step away', 'Window › Lock Private Windows, the screen saver, or a time without input that you choose hides every '
             'private and Tor window, pauses their media and gives them a title that names nothing. Unlocking takes your fingerprint where air/OS '
             'has a reader, or the primary password; with neither, the lock hides the windows from a glance but keeps nobody out. If you choose, '
             'they close by themselves after hours without input.'),
            ('Off-the-record visits', 'Some sites, such as help lines for domestic violence, ask for it (Request-OTR), and a list from Brave names '
             'more: Summit offers to visit them off the record, in one tab of a normal window, in a session of their own. Nothing about the '
             'visit is recorded, and its cookies and data go when the tab leaves the site or closes. Reload Off the Record does it for any site.'),
            ('Containers', 'Personal, Work, Banking and Shopping containers keep cookies and site storage apart from each other and from the '
             'profile, side by side in the same window.'),
            ('Forget This Site…', 'From the shield panel or the tab menu: the site’s cookies, storage and cache in every container, its pages in '
             'history, typed form values, permissions, protection choices, zoom, certificate exceptions, icons and downloads list entries go '
             'at once, from the profile’s backup copies too. Saved passwords and bookmarks stay.'),
            ('Forget sites when their last tab closes', 'If you choose: a site’s cookies, storage and cache go 30 seconds after its last tab '
             'closes, except for the sites you keep signed in.'),
            ('Clear when Summit quits', 'Any of history and form values, the cache, cookies and site data, and the downloads list.'),
            ('Clear by time or by site', 'The last hour, day, week, four weeks or all time; or chosen sites from a list of what each keeps, largest '
             'first. Cleared history leaves the profile’s backup copies as well. Extensions keep their own data.'),
        ],
        'docs': [('Private windows', 'docs/browser-privacy.md'), ('Off the record', 'docs/off-the-record.md'),
                 ('Forgetting', 'docs/link-and-network-privacy.md#preferences--history-and-data--forgetting-328'),
                 ('Containers', 'docs/webextensions-containers.md')],
    },
    {
        'id': 'tor', 'icon': 'onion', 'title': 'Private windows with Tor',
        'lead': 'File › New Private Window with Tor opens a private window whose traffic goes through Tor, as Brave’s do. Summit runs its own '
                'tor for these windows, downloaded the first time you open one: the <code>summit_tor</code> package of the same release, its '
                'signature and checksum verified, installed with pkgman and updated with Summit. Summit for Linux has Tor windows too, with the system’s tor, and Summit for Android '
                'has Tor tabs.',
        'items': [
            ('Each site on its own circuits', 'Requests carry their top-level site to tor, so different sites travel different circuits. '
             'New Tor Connection for This Site gives the current one fresh circuits.'),
            ('Nothing outside Tor', 'Names are resolved by tor; WebRTC, WebTransport and HTTP/3 are off; no extensions run; helpers that would use '
             'the ordinary connection (feeds, translation, the store card) are off; and nothing loads until tor has connected.'),
            ('Nothing from your everyday profile', 'No saved permissions, zoom levels or turned-down protections: each site asks again, answers '
             'last until the Tor windows close, and location is refused outright.'),
            ('Onion sites', '<code>.onion</code> addresses load only in Tor windows, with an onion in place of the lock. Anywhere else they are '
             'refused before any lookup. Sites that publish an Onion-Location get an onion button.'),
            ('Bridges where Tor is blocked', 'Built-in obfs4, Snowflake or meek bridges, or your own bridge lines from bridges.torproject.org.'),
            ('The strictest protection', 'Fingerprinting protection and hardened mode whatever a site’s shields say, Safari’s user agent, UTC as '
             'the time zone, English as the only language, timers in steps of 100 ms, and the page area rounded to steps of 200 × 100 as Tor '
             'Browser rounds its windows. Searches go to DuckDuckGo’s onion service.'),
            ('Lists and updates over Tor', 'If you choose (Preferences › Privacy › Tor), Summit’s lists, update checks, its packages and '
             'extension downloads go through Tor too, the update checks on circuits of their own, and never around it. Off by default.'),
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
            ('Network lock', 'If you choose (Stop loading pages when Proton VPN disconnects), pages stop loading when the VPN goes down, until it '
             'is back or you pick Load Without VPN. Summit asks the app at intervals, so the app’s own kill switch is still what stops every '
             'packet at once.'),
            ('The exit’s time zone', 'With Blend in, protected pages can take the time zone of the country you exit in (see Fingerprinting '
             'protection). For a manual proxy, enter the country or zone yourself, or have Summit ask Proton’s location service once, through '
             'the proxy.'),
            ('Where the app is missing', 'On air/OS the menu installs Proton’s app; it also offers Proton’s browser extension.'),
            ('Out of the way if unused', 'Hide VPN Button, or Preferences › General › Appearance.'),
        ],
        'docs': [('Proton VPN', 'docs/vpn.md')],
    },
    {
        'id': 'passwords', 'icon': 'key', 'title': 'Passwords and passkeys',
        'lead': 'Saved passwords, payment cards and passkeys live in the system key store, encrypted by Summit before they get there.',
        'items': [
            ('Encrypted on disk', 'Each secret is sealed (AES-256-GCM) under a key of Summit’s own and tied to its site, so a copy of the key store '
             'shows only site and user names. Set a primary password and that key is locked with one derived from it (Argon2id): a copied '
             'database is then useless without the password.'),
            ('Asked before they are shown', 'Showing or exporting a password, filling a card, and filling while locked take your fingerprint '
             'where air/OS has a reader, or the primary password; with neither, nothing is asked. A confirmation lasts '
             'five minutes.'),
            ('Filled only when you pick', 'Saved accounts are offered in Summit’s own AutoFill list, which page scripts cannot see or answer, and '
             'never on http pages.'),
            ('Password health', 'Check Passwords… finds weak and reused passwords on your computer. Only if you ask, it checks them against Have I '
             'Been Pwned, sending the first five characters of each password’s SHA-1 and nothing more.'),
            ('Look-alike sites', 'Going to a site one letter or look-alike character away from one you have visited three times or more brings a notice offering the '
             'real one. It is worked out from your history, on your computer.'),
            ('Passkeys', 'Web Authentication passkeys are kept by Summit and sealed like passwords. A site is told you were verified only after a '
             'fingerprint; a click proves presence, nothing more.'),
            ('Synced only to your own drive', 'Summit Sync can keep passwords and passkeys in one encrypted vault on your own Google Drive, '
             'Proton Drive, WebDAV server or Nextcloud. Both start off, payment cards never leave the computer, and the vault has a sync '
             'password of its own: Summit has no account server and no copy of it.'),
        ],
        'docs': [('Saved passwords', 'docs/saved-passwords.md'), ('Passkeys', 'docs/webauthn-passkeys.md')],
    },
    {
        'id': 'extensions', 'icon': 'puzzle', 'title': 'Extensions',
        'lead': 'Chrome and Firefox extensions run in Summit. Which sites each may read is up to you, and known bad ones are turned off.',
        'items': [
            ('Site access you choose', 'The Extensions window says in plain words what each extension can do and which sites it may read and '
             'change: when you click it, on sites you list (for good or for a day), or everywhere it asks. An update never widens what you '
             'allowed.'),
            ('Signed packages', 'Extensions from the Chrome Web Store and Firefox Add-ons install only with the store’s signature. A package '
             'neither store signed needs extension developer mode.'),
            ('Malicious extensions turned off', 'A daily list of known malicious extensions, and the stores’ own removals, turn a listed '
             'extension off with the reason shown.'),
            ('Protections they cannot quietly lower', 'An extension that would turn tracker blocking, fingerprinting protection or tracking '
             'prevention off is asked about once and named beside the setting; turning it off or removing it puts your settings back.'),
            ('Hidden from websites', 'Probes for an extension’s private files fail exactly as for one that is not installed, and files it offers '
             'to pages under a changing address (<code>use_dynamic_url</code>) cannot be probed either.'),
        ],
        'docs': [('Extensions', 'docs/extensions.md')],
    },
    {
        'id': 'safety', 'icon': 'alert', 'title': 'Safety',
        'lead': 'Warnings before harm, and the permissions in your hands.',
        'items': [
            ('Fraudulent site warnings', 'Phishing and malware lists (about 150,000 phishing domains and 110,000 malware addresses) are brought up '
             'to date every hour and checked on your computer, for pages, frames and downloads. The pages you visit are never sent anywhere to '
             'be checked.'),
            ('Permissions per site', 'Camera, microphone, location, notifications, devices and cross-site cookies are asked per site, for this '
             'visit, a day, a week or always; camera, microphone and location start at this visit. Every answer can be changed or removed in '
             'Preferences › Site Permissions.'),
            ('Prompts a page cannot answer', 'Permission prompts take no click or key in their first 0.7 seconds, so a click a page timed to land '
             'there is not an answer, and none has a default button. A page that opens dialog after dialog can be stopped from opening more.'),
            ('What is in use, shown', 'Icons in the address field and a bar over the page say when a tab uses the camera, microphone or screen, '
             'with Pause and Stop, and a Deskbar icon lists every tab that uses them. Full screen names the site.'),
            ('Downloads checked', 'A page’s second download without a click waits until you allow it, a program or script asks before it opens, '
             'names that hide their real ending are cleaned, and each file records where it came from (Preferences › Browsing › Downloads).'),
            ('Hardened mode', 'For sites you choose in the shield, for unfamiliar sites (not bookmarked and not visited on two different days), '
             'or for every site: pages run without the JIT, WebAssembly, WebGL, WebGPU, Web Audio, WebRTC and more, as in Safari’s Lockdown '
             'Mode, and a downloaded font loads only if it is one of some 800 well-known ones. Tor windows always have it. WebGPU is off for '
             'every site anyway: pages would drive the graphics driver directly.'),
            ('USB, HID and Bluetooth', 'Preferences › Privacy can take WebUSB, WebHID and Web Bluetooth away from websites altogether. In private '
             'windows pages see them as in a normal window, so their absence does not give the window away, but reach no device; Tor windows '
             'never have them.'),
            ('The clipboard kept from pages', 'Web pages never open the system clipboard themselves. Summit hands a page’s process what you '
             'copied only for a few seconds after you typed, clicked or chose Paste in one of its pages, so even a page that took over its process '
             'cannot read a password you copied elsewhere while you are not using it.'),
            ('Location, explained first', 'A site you allow to know your location gets it from BeaconDB, the open successor of Mozilla Location '
             'Service, from nearby Wi-Fi networks. The question says so before you answer.'),
            ('Built hardened', 'Summit is built with stack protection, read-only relocations and stacks that cannot run code, and its air/OS '
             'packages with checked string and memory functions as well. The release build refuses a package that lacks them.'),
            ('Crash reports only if you send them', 'A crashed tab offers Send Report…, which fills in a GitHub issue form; nothing is filed until '
             'you submit it. Addresses of private and Tor pages never reach the logs or a report.'),
        ],
        'docs': [('Site warnings', 'docs/safe-browsing.md'), ('Site permissions', 'docs/site-permissions.md'), ('Downloads', 'docs/modern-downloads.md'),
                 ('Hardened mode', 'docs/hardening.md#hardened-mode-456'),
                 ('Clipboard', 'docs/clipboard-and-drag.md#the-clipboard-belongs-to-the-ui-process-453'), ('Crash reports', 'docs/crash-reports.md')],
    },
    {
        'id': 'android', 'icon': 'phone', 'title': 'Summit for Android',
        'lead': 'Summit for Android has the same blocker and fingerprinting protection as air/OS, from the same code, and Tor tabs. Its '
                'other protections:',
        'items': [
            ('The blocker and the shield', 'The same lists and levels, click-to-load placeholders and trackers behind a site’s own names '
             'uncovered. The shield in the address field shows what was stopped, and per site turns fingerprinting protection, link cleaning, '
             'scripts and hardened mode on or off, sets Only HTTPS and Stay signed in, and forgets the site.'),
            ('Stricter private tabs', 'Tracking prevention, fingerprinting protection and the blocker (Standard at least) stay on whatever a '
             'site’s choices, and of the saved permissions only refusals apply. No screenshots and no picture in Recents, a keyboard asked not '
             'to learn, and if you choose, the device’s unlock before they show again after you leave Summit.'),
            ('Hardened mode', 'For one site from its shield, or for every site in Settings › Privacy: pages run without the JIT, WebAssembly, '
             'WebGL, Web Audio and the rest, as on air/OS.'),
            ('Clean links and HTTPS', 'Tracking parameters removed and tracking redirects and AMP pages skipped, with Brave’s lists; Copy Clean '
             'Link and Share give the clean address. Settings › Always use HTTPS, or Only HTTPS for one site. Global Privacy Control is sent.'),
            ('Forgetting', 'Clear Browsing Data for the last hour up to all time, clearing when Summit quits (Quit in the menu, or swiping it out '
             'of the recent apps), sites that pages only bounce through forgotten an hour later, and Forget This Site….'),
            ('Permissions and preloading', 'Camera, microphone and location answers last this visit unless you choose a day, a week or always, '
             'and Settings › Site Permissions lists every answer. One switch turns preloading off; private tabs never preload, and link pings '
             'are never sent.'),
            ('Privacy Report', 'Trackers and ads blocked, cross-site cookies refused, HTTPS upgrades and tracking parameters removed, for 30 days, '
             'kept on the phone, with a card on new tabs.'),
            ('Off the record', 'A site on Brave’s Request-OTR list, such as a help line, offers to open in a private tab instead.'),
            ('Tor tabs apart', 'Tor tabs have a network process of their own, which starts with the first Tor tab and ends with the last, so '
             'their connections never meet your other tabs’.'),
            ('The connection', 'Secure DNS as on air/OS, and the network’s proxy or your own (HTTP, HTTPS or SOCKS 5). A third party embedded '
             'on two sites gets separate connections on each, no TLS session is resumed, so a session ticket cannot link your visits, and '
             'WebRTC hides the phone’s local addresses. Pages trust the authorities Android trusts, not ones you installed unless you say so.'),
            ('Passwords by your autofill service', '1Password, Bitwarden, Google Password Manager or another autofill service fills and saves '
             'sign-ins, and page scripts cannot see what it fills. Nothing typed in private and Tor tabs is offered for saving.'),
        ],
        'docs': [('Android privacy', 'docs/android.md#privacy-and-security-december-2026-audit'),
                 ('Blocker on Android', 'docs/content-blocker.md#on-android-346'), ('Fingerprinting on Android', 'docs/fingerprinting.md#android-350')],
        'note': 'Finished since this build and coming with the next Android release: Blend in with your VPN’s time zone, containers and '
                'profiles, Block Element, off-the-record visits in a session of their own, the question before a site reaches your local '
                'network, the WebRTC address setting, what scripts read in the shield, cookies cleared by time range, stapled revocation '
                'answers and Certificate Transparency from the TLS handshake, hardened mode’s font limit, and passkeys kept by Summit beside '
                'Credential Manager.',
    },
    {
        'id': 'linux', 'icon': 'terminal', 'title': 'Summit for Linux',
        'lead': 'Summit for Linux has air/OS’s protections on its WebKit engine, from the same code: the blocker and the shield, click to load, '
                'fingerprinting protection and Blend in, clean links, Global Privacy Control, hardened mode, HTTPS-Only, Certificate '
                'Transparency, bounce tracking protection, fraudulent site warnings, the Privacy Report and the privacy self-test. What differs:',
        'items': [
            ('Tor windows', 'New Private Window with Tor runs the system’s tor (install the <code>tor</code> package), with onion sites, bridges '
             'and a new connection per site as on air/OS. Tor windows have a network process of their own, which ends with the last one.'),
            ('Off the record, containers, locking', 'Off-the-record visits for sites that ask, Personal, Work, Banking and Shopping containers '
             'with their own cookies, storage, cache and HSTS, and private windows locked after a time without input or when the screen saver '
             'starts.'),
            ('The connection', 'Secure DNS, and a third party’s connections, DNS answers and TLS sessions kept apart per site, as on air/OS. '
             'A public site is asked about before it reaches your local network, WebRTC keeps to the main connection, and certificate '
             'exceptions last a week.'),
            ('Passwords in your keyring', 'Saved passwords and passkeys go to the desktop’s keyring (GNOME Keyring or KWallet), which encrypts '
             'them; there is no primary password of Summit’s own. Where fprintd knows your finger, showing a password, using a passkey and unlocking '
             'private windows take it. Security keys work too.'),
            ('Any VPN', 'The VPN button follows NetworkManager, so it shows Proton VPN or any other VPN or WireGuard connection, and pages can stop '
             'loading when the VPN goes down.'),
            ('Sandboxed', 'Web content runs in bubblewrap sandboxes that see only the system files they need, the network process is confined '
             'as well, and WebGL runs in a sandboxed GPU process where the display allows it.'),
            ('No server of Summit’s for location', 'Sites you allow get your location from the system’s own location service, and Summit makes '
             'no captive portal check. Preferences › Privacy lists Summit’s own connections.'),
        ],
        'docs': [('Linux privacy', 'docs/linux.md#privacy'), ('Tor windows on Linux', 'docs/linux.md#tor-windows'),
                 ('Linux sandbox', 'docs/linux.md#sandbox')],
        'note': 'Summit for Linux has no WebUSB, WebHID or Web Bluetooth at all, so it has no switch for them.',
    },
]

# src/core/OwnConnections.h of the reviewed release (Preferences › Privacy shows the same list).
OWN_CONNECTIONS = [
    ('Summit updates', 'api.github.com, then github.com for the download: 2 to 60 minutes after starting, then once a day. A release is '
     'installed only if it carries the signature of Summit’s release key, which is not kept on GitHub. Off in Preferences › General.'),
    ('Extension updates', 'clients2.google.com and addons.mozilla.org, one request per extension with its id only (Summit compares the '
     'versions itself): 2 to 60 minutes after starting if one is due, then once a day. Off per extension (Update automatically).'),
    ('Malicious extension list', 'github.com (Summit’s signed lists), raw.githubusercontent.com only as a fallback: once a day while '
     'extensions are installed.'),
    ('Site warning lists', 'github.com (Summit’s signed hashes), with phishing.army, malware-filter.gitlab.io or curbengh.github.io: every '
     'hour. The pages you visit are checked against them on your computer.'),
    ('Filter lists', 'github.com (Summit’s signed lists); a list’s own publisher only for lists Summit keeps no copy of, lists you added '
     'and fallbacks: as often as each list asks, every 4 hours to 14 days.'),
    ('Link privacy lists', 'github.com (Summit’s signed lists), raw.githubusercontent.com only as a fallback: a few minutes after starting, '
     'then once a week.'),
    ('Translation models', 'firefox-settings-attachments.cdn.mozilla.net, once for a pair of languages, the first time you translate a page; '
     'translation itself runs on your computer.'),
    ('Location', 'api.beacondb.net, with nearby Wi-Fi networks, only when a site you allowed asks where you are.'),
    ('Captive portal check', 'captive.apple.com, only after a page failed to load, at most every 20 seconds.'),
    ('Feeds', 'The site of each feed you follow, as often as the feed is set to (hourly by default).'),
    ('Secure DNS', 'The provider chosen in Preferences › Network, for the names Summit looks up.'),
    ('Proxy time zone', 'vpn-api.proton.me, through the proxy you set, only when you choose Check with Proton for it.'),
    ('Sync', 'The storage you connect your Summit Sync vault to, while sync is connected.'),
    ('Tor', 'The Tor network, while a Tor window is open or you use Tor for lists and updates.'),
]

# Open user-facing privacy issues, worded as features (not the tracker #406, nor build or infrastructure issues).
NOT_YET = [
    ((408,), 'Revocation lists pushed to the browser, as Firefox’s CRLite, and a root store of Summit’s own'),
    ((435,), 'Fraudulent site warnings for single pages on shared hosts (address-level Safe Browsing)'),
    ((522, 523, 524, 525), 'Web content in a sandbox on air/OS: its own user, a kernel restriction per process, and fonts, graphics, media, '
     'camera and microphone handed in from outside'),
    ((455,), 'Each site in its own process, frames from other sites included'),
    ((475,), 'A GPU process on air/OS, so that web content no longer drives the graphics driver'),
    ((486,), 'Linux: web processes without the camera, microphone and graphics devices'),
    ((477,), 'Android: web content in isolated processes'),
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
    nxt = ''.join('<li>' + ' '.join(f'<a href="{h.ISSUES}/{n}">#{n}</a>' for n in ns) + f' {t}</li>' for ns, t in NOT_YET)
    commit, reviewed = REVIEWED
    body = f'''<section class="page-hero"><div class="wrap">
{h.eyebrow('Privacy')}<h1>Your browsing, <span class="grad">kept to yourself.</span></h1>
<p class="lead">Summit blocks trackers and ads, blurs its fingerprint, cleans tracking out of links, insists on HTTPS where it can and keeps each site’s network state apart, from the first start and without an extension. What it learns about your browsing stays on your computer, and every protection can be turned down for a site that needs it.</p>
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
<p class="lead">Besides the pages you open, Summit connects for these, and Preferences › Privacy lists them too. Each sends one generic Safari user agent, the same for every Summit, uses TLS 1.2 or later, and goes through your proxy (manual, the system’s, or a proxy auto-configuration script) and secure DNS, or through Tor if you choose that for lists and updates. Tor windows never carry them. The lists come from a release Summit signs with a key of its own and are checked before use; only when that copy cannot be had or has expired are they fetched from their publishers. Lists you add yourself come from their own sites.</p></div></div>
<ul class="fitems">{own}</ul></section>
<section class="fsection" id="next"><div class="fsection-head"><span class="ficon">{h.icon('spark')}</span><div><h2>Not done yet</h2>
<p class="lead">Open issues on GitHub, with no dates. Follow them, or add your own.</p></div></div>
<ul class="issue-list">{nxt}</ul></section>
<p class="small muted">Written from Summit’s design notes and reviewed against Summit {commit} on {h.day(reviewed)}: everything above is in the air/OS and Haiku packages of that build, except the sections on Summit for Android and Summit for Linux, which describe their builds of {ANDROID_REVIEWED} and {LINUX_REVIEWED}. Proton VPN’s app is part of air/OS, and so is support for fingerprint readers.</p>
</div></div>
{h.closing()}'''
    h.page('/privacy/', 'Privacy',
           'Summit’s privacy protections: a built-in ad and tracker blocker with per-site shields, fingerprinting protection, clean links, '
           'Global Privacy Control, network partitioning, secure DNS, HTTPS-Only, encrypted passwords, off-the-record visits, private windows with Tor '
           'and a Privacy Report kept on your computer.',
           body, '/privacy/')
