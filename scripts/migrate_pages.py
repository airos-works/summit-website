"""Migration guides for Windows and Linux. See README for sources and captures."""

BROWSERS = {
    'edge': ('Microsoft Edge', 'Favourites, passwords and open tabs'),
    'chrome': ('Google Chrome', 'Bookmarks, logins and extensions'),
    'firefox': ('Firefox', 'Bookmarks, history and containers'),
    'safari': ('Safari', 'Bookmarks and passwords from a Mac'),
    'arc': ('Arc', 'Spaces, pinned tabs and folders'),
}


def path_for(slug):
    return f'/migrate/{slug}/'


# Short introductions also serve as the page descriptions.
INTRO = {
    'edge': 'Bring your Edge favourites into Summit as bookmarks. Import a profile on Windows or Linux, or move just the favourites you saved to a file.',
    'chrome': 'Import a local Chrome profile on Windows or Linux. You can bring your bookmarks, history and saved logins, then reinstall the extensions you use.',
    'firefox': 'Move your Firefox bookmarks and history together on Windows or Linux. Choose separately whether to bring open tabs, logins and cookies.',
    'safari': 'Export bookmarks on your Mac, then open the file in Summit on Windows or Linux. You can move saved website passwords separately.',
    'arc': 'Recover links from Arc and rebuild your sidebar in Summit. On Windows, Summit can also look for Arc profiles left on your computer.',
}

# The first three browsers share the profile picker. Safari and Arc have
# different transfer paths, including when the source app no longer runs.
PROFILE = {
    'edge': 'On Windows, Edge can lock passwords and cookies to itself. If Summit skips a password, use the CSV steps below. Sign in again where cookies were left behind.',
    'chrome': 'On Windows, Chrome can lock passwords, cookies and even open tabs to itself. Bookmark important tabs before quitting. Use the CSV steps below for skipped passwords.',
    'firefox': 'If you set a Firefox Primary Password, enter it when Summit asks to import logins. Session cookies and cookies from Firefox containers stay behind, so expect to sign in again.',
}

BOOKMARKS = {
    'edge': 'In Edge, press <strong>Ctrl+Shift+O</strong> to open Favourites. Open the three-dot menu in that panel and choose <strong>Export favourites</strong>. Save the HTML file.',
    'chrome': 'In Chrome’s menu, choose <strong>Bookmarks and lists › Bookmark manager</strong>. Open the three-dot menu inside the manager and choose <strong>Export bookmarks</strong>. Save the HTML file.',
    'firefox': 'In Firefox’s menu, choose <strong>Bookmarks › Manage bookmarks</strong>. In the Library, choose <strong>Import and Backup › Export Bookmarks to HTML…</strong>. A Firefox JSON backup needs to be restored in Firefox first.',
}

PASSWORDS = {
    'edge': 'In desktop Edge, press <strong>Alt+F</strong>, choose <strong>Passwords</strong> and open the three-dot menu. Choose <strong>Export passwords</strong> and confirm.',
    'chrome': 'In Chrome’s menu, open <strong>Passwords and autofill › Google Password Manager › Settings</strong>. Choose <strong>Download file</strong> beside Export passwords.',
    'firefox': 'Open <strong>about:logins</strong> in Firefox. In the three-dot menu, choose <strong>Export Passwords…</strong> (or <strong>Export Logins…</strong> in older versions) and confirm.',
    'safari': 'On your Mac, open the <strong>Passwords</strong> app. Choose <strong>File › Export All Passwords to File</strong> and confirm. Keep access to Apple Passwords for passkeys and verification codes.',
}

EXPORT_HELP = {
    'edge': [('Edge password export', 'https://support.microsoft.com/en-us/edge/export-passwords-in-microsoft-edge')],
    'chrome': [('Chrome bookmarks', 'https://support.google.com/chrome/answer/96816?hl=en'),
               ('Google Password Manager', 'https://support.google.com/chrome/answer/95606?hl=en')],
    'firefox': [('Firefox bookmarks', 'https://support.mozilla.org/en-US/kb/export-firefox-bookmarks-to-backup-or-transfer'),
                ('Firefox logins', 'https://support.mozilla.org/en-US/kb/export-login-data-firefox')],
    'safari': [('Safari data export', 'https://support.apple.com/guide/safari/export-browsing-data-ibrwebf10132/mac'),
               ('Apple Passwords', 'https://support.apple.com/guide/passwords/mchl35b12625/mac')],
    'arc': [('Arc sunset FAQ', 'https://resources.arc.net/hc/en-us/articles/44413577819159-Arc-Sunset-Frequently-Asked-Questions')],
}

# A familiar task, its counterpart in Summit and what needs attention.
FEATURES = {
    'edge': [
        ('Favourites', 'Show the bookmarks bar with Ctrl+Shift+B and organise links in folders.',
         'Only saved links come across in HTML. Save important links from workspaces as favourites first.'),
        ('Vertical tabs and split screen', 'Switch to vertical tabs, group related pages and tile tabs side by side.',
         'Recreate groups and split layouts after opening the tabs.'),
        ('Sleeping tabs', 'Memory Saver frees memory from idle tabs and keeps their place in the tab strip.',
         'An unloaded page reloads when you return. Review Memory Saver separately from your Edge settings.'),
    ],
    'chrome': [
        ('Tab groups', 'Pin tabs, colour groups and collapse a group to get it out of the way. Summit can also nest groups.',
         'Rebuild your group names and colours. A bookmarks export contains links and folders only.'),
        ('Chrome Web Store', 'Open an extension’s store page in Summit to review its permissions and install it.',
         'Extensions and their settings stay in Chrome. Check that each extension you rely on works in Summit.'),
        ('Memory Saver', 'Summit can unload inactive tabs automatically. Tabs playing audio or holding edited forms stay loaded.',
         'Set your preferred level in Summit. Chrome’s exceptions do not transfer.'),
    ],
    'firefox': [
        ('Bookmarks and history', 'Search visited pages and organise bookmarks into folders. For both at once, use the profile or places.sqlite.',
         'HTML carries bookmarks only. Firefox’s own ranking of frequently visited pages stays in Firefox.'),
        ('Containers', 'On Linux, open a container tab to keep work and personal sign-ins separate.',
         'Set up containers again and sign in to each. Summit for Windows does not yet have containers.'),
        ('Firefox Add-ons', 'Visit an add-on’s page in Summit and review its permissions before installing.',
         'Install extensions again and check their settings. Firefox themes and dictionaries are separate from extensions.'),
    ],
    'safari': [
        ('Reader and Reading List', 'Use Reader view for an article and add pages to the Reading List with Ctrl+Alt+D.',
         'Save essential Reading List links as bookmarks before exporting. Add them to Summit’s Reading List again.'),
        ('Tab Groups', 'Keep sets of pages in named Spaces and pin frequently used tabs.',
         'Bookmark open pages first. Recreate groups and windows on the new computer.'),
        ('Extensions', 'Look for versions of your extensions on Firefox Add-ons or the Chrome Web Store.',
         'The bookmark import skips Safari extensions, Apple Pay cards and browsing history.'),
    ],
    'arc': [
        ('Spaces', 'Give each Space a name, colour and icon. Switch using the marks at the foot of the vertical tabs.',
         'An imported folder holds links. Create a Space for each set of tabs you want to switch between.'),
        ('Favourites and pins', 'Pin pages and use Move to Folder on a pinned tab to group related sites.',
         'Pinned tabs are shared across Summit Spaces. Keep a page as an ordinary tab if it belongs to just one Space.'),
        ('Split View', 'Tile tabs to read two pages side by side.',
         'Arrange the pages again after import. Notes and Easels do not transfer.'),
    ],
}

NOTES = {
    'edge': [('Tabs and Memory Saver', 'tabs-and-links.md'), ('Tab tiling', 'tab-tiling.md')],
    'chrome': [('Tab groups and Memory Saver', 'tabs-and-links.md'), ('Extension stores', 'extension-stores.md')],
    'firefox': [('Bookmarks', 'bookmarks.md'), ('Extension stores', 'extension-stores.md')],
    'safari': [('Reader view', 'reader-mode.md'), ('Spaces', 'spaces.md'), ('Extension stores', 'extension-stores.md')],
    'arc': [('Spaces', 'spaces.md'), ('Tab tiling', 'tab-tiling.md')],
}

WINDOWS = 'docs/windows.md#import-from-another-browser'
LINUX = 'docs/linux.md#import-from-another-browser-726'
IMPORT = 'docs/bookmarks.md#passwords-cookies-and-open-tabs-from-another-browser-726'
N100 = 'docs/windows.md#building-on-windows'
MAC = 'https://kamidevs.com/blog/speedometer-m1-macbook-air'


def links(h, items):
    return '<div class="fdocs">' + ''.join(h.ext(h.doc(url), label) for label, url in items) + '</div>'


def table(headings, rows):
    head = ''.join(f'<th scope="col">{col}</th>' for col in headings)
    body = ''.join(f'<tr><th scope="row">{label}</th><td>{left}</td><td>{right}</td></tr>'
                   for label, left, right in rows)
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def performance(h, slug, name):
    if slug == 'firefox':
        return f'''<p>On 3 October 2026, Summit and Firefox took turns loading the same pages on air/OS.
The table shows how long the largest image or text block in view took to appear. Times are medians of three cold loads on the same X399 desktop. Lower is better.</p>
{table(('Page', 'Summit', 'Firefox'), [('Wikipedia', '1,396 ms', '1,649 ms'), ('Reddit', '2,048 ms', '1,178 ms'), ('YouTube', '2,948 ms', '2,616 ms')])}
<p>Summit showed the main content sooner on Wikipedia. Firefox did so on Reddit and YouTube. Network conditions and page content can change the result.</p>
{links(h, [('All six pages and warm loads', 'docs/performance.md#against-firefox-at-the-end-of-the-session')])}'''

    intro = '<p>Speedometer 3.1 measures how quickly web apps respond to actions like editing a list. Higher scores are better.</p>'
    if slug in ('safari', 'arc'):
        score = '28.18' if slug == 'safari' else '30.68'
        return f'''{intro}
<p>There’s no matched Summit and {name} test. Each of these tests included Edge on the same device as the browser it tested.
<strong>Compare within a row only.</strong> The Mac and Windows scores reflect different hardware and operating systems.</p>
{table(('Test system', 'Browser score', 'Edge on that system'), [
    ('M1 MacBook Air, macOS 26.5.2', f'{name} · {score}', '31.81'),
    ('Intel N100, Windows 10', 'Summit · about 14', 'about 15')])}
<p class="small muted">The Mac scores average three runs on 7 December 2026. The Windows scores come from Summit’s optimised local build test.</p>
{links(h, [('Kamidevs Mac results', MAC), ('Summit Windows results', N100)])}'''

    if slug == 'edge':
        row = ('Intel N100, Windows 10', 'About 14', 'About 15')
        summary = 'Edge scored slightly higher in this test of an optimised local Summit build on the same four-core PC.'
        source = N100
    else:
        row = ('OPPO Find N2, Android', '12.25', '14.54')
        summary = 'Chrome scored higher in alternating runs on the same phone on 4 December 2026. Desktop performance can differ.'
        source = 'docs/android.md#status-and-plan'
    return f'''{intro}{table(('Test system', 'Summit', name), [row])}
<p>{summary} This test doesn’t measure battery life or memory use.</p>
{links(h, [('Summit test notes', source), ('Try Speedometer 3.1', 'https://browserbench.org/Speedometer3.1/')])}'''


def picture(h, key, alt, caption):
    return f'''<figure>{h.shot(f'import-{key}.png', alt, 'frame')}
<figcaption>Summit on Linux (GNOME). {caption}</figcaption></figure>'''


def transfer(h, slug, name):
    if slug == 'arc':
        steps = '''<h2>Save your Arc links</h2>
<p>Arc for Mac and Windows stopped working on 22 December 2026. Keep the app and its local data until you’ve checked your links.</p>
<ol>
<li>Open Arc and use the export option on its signed-out screen. Save the list of links. If you’re changing computers, copy it to the new one.</li>
<li>On Windows, try <strong>Summit menu › Bookmarks › Import from another browser…</strong>. If Arc appears, select it. Choose <strong>Bookmarks and history</strong> for favourites, pins and folders by Space. Add <strong>Open tabs</strong> for the other pages, then choose <strong>Import</strong>.</li>
<li>Check the results against your list. On Linux, or if Summit misses a page, open its address from the list and press <strong>Ctrl+D</strong> to bookmark it. The link list is not a bookmarks HTML file.</li>
</ol>'''
        image = picture(h, 'spaces', 'Summit’s New Space dialog with Reading entered as the name',
                        'Create a Space for each set of links you want to keep together.')
        extra = '''<h3>Rebuild the sidebar</h3>
<p>Press <strong>Ctrl+Alt+V</strong> for vertical tabs. On Windows, open <strong>Spaces</strong> in the Summit menu. On Linux, choose <strong>View › Spaces</strong>. Choose <strong>New Space…</strong>, name it and open the links from the corresponding folder or list.</p>
<p class="note">Summit’s Windows sidebar importer still needs verification with a real Arc profile. Check each Space before removing Arc. The link list contains no passwords. If Summit skips encrypted sign-ins, you’ll need another copy of your passwords or the sites’ account recovery options.</p>'''
    elif slug == 'safari':
        steps = '''<h2>Move your bookmarks</h2>
<ol>
<li>On the Mac, bookmark open tabs and Reading List items you want to keep. In Safari, choose <strong>File › Export Browsing Data to File</strong>.</li>
<li>Select only <strong>Bookmarks</strong>, click <strong>Download</strong> and save. Double-click the ZIP to expand it. Older versions of Safari can export bookmarks directly to HTML.</li>
<li>Copy the bookmarks <strong>HTML</strong> file to the Windows or Linux computer. In Summit press <strong>Ctrl+Shift+O</strong> and choose <strong>Import…</strong>. On Windows, choose <strong>Import from a file…</strong> in the next window. Select the HTML file.</li>
<li>Expand the new folder in <strong>Other Bookmarks</strong>. Open a few links and drag your favourites to the bookmarks bar.</li>
</ol>'''
        image = picture(h, 'bookmarks', 'Summit’s Bookmarks page with Import above an expanded Imported from Bookmarks.html folder',
                        'A sample HTML import with two links in a Favourites folder.')
        extra = ''
    else:
        steps = f'''<h2>Import from this computer</h2>
<ol>
<li>Save any work in open tabs, then quit {name}. Open Summit under the same computer account.</li>
<li>Choose <strong>Import from Another Browser…</strong> in Summit.
<ul><li><strong>Windows</strong> · Summit menu › Bookmarks</li>
<li><strong>Linux, GNOME</strong> · Menu › More Tools</li>
<li><strong>Linux, KDE</strong> · File menu</li></ul></li>
<li>Choose your {name} profile. <strong>Bookmarks and history</strong> is on by default. Select open tabs, passwords or cookies if you want them and they’re available.</li>
<li>Press <strong>Import</strong> and check the summary for skipped items. Press <strong>Ctrl+Shift+O</strong> to check your bookmarks.</li>
</ol>'''
        image = picture(h, slug, f'Summit’s import dialog with {name} selected and only Bookmarks and history enabled',
                        'Only bookmarks and history are selected to start with.')
        extra = f'''<p class="note">{PROFILE[slug]}</p>
<h3>Moving to another computer?</h3>
<p>{BOOKMARKS[slug]} Copy it to the new computer. In Summit, open <strong>Import from Another Browser… › Import from a File…</strong> and select it. This brings over bookmarks without history or logins.</p>'''
        if slug == 'firefox':
            extra += '''<p>For history too, open <strong>about:support</strong> in Firefox and find the profile folder. Quit Firefox, copy <strong>places.sqlite</strong> from that folder and select that copy instead of HTML.</p>'''

    if slug in PASSWORDS:
        headers = ''
        if slug == 'safari':
            headers = (' For Linux, check the first line in an offline text editor. '
                       'Change just the column headings <code>URL</code>, <code>Username</code> and <code>Password</code> '
                       'to <code>url</code>, <code>username</code> and <code>password</code> if needed. Leave the data rows unchanged.')
        extra += f'''<h3>Move saved passwords by CSV</h3>
<p class="note"><strong>Anyone who can open the CSV can read your passwords.</strong> Save it in a private folder outside cloud sync. Use encrypted storage if you move it. Never email it or upload it to a converter.</p>
<ol><li>{PASSWORDS[slug]} Save the CSV.{headers}</li>
<li>Choose the import command for your system and select the CSV.
<ul><li><strong>Windows</strong> · Summit menu › Bookmarks › Import from another browser… › Import from a file…</li>
<li><strong>Linux</strong> · Open <strong>Preferences</strong> on GNOME or <strong>Settings › Configure Summit</strong> on KDE. Choose <strong>Passwords and AutoFill › Passwords › Import…</strong>. Unlock the desktop keyring if asked.</li></ul></li>
<li>Check a saved login, then delete all copies of the CSV, including any in the trash.</li></ol>'''

    sources = EXPORT_HELP[slug] + [('Summit on Windows', WINDOWS), ('Summit on Linux', LINUX), ('What Summit imports', IMPORT)]
    return f'''<div class="move-grid"><div>{steps}</div>{image}</div>{extra}{links(h, sources)}'''


def build(h):
    choices = ''.join(f'''<a href="{h.u(path_for(slug))}"><span><strong>{name}</strong>
<small>{subtitle}</small></span>{h.icon('arrow')}</a>''' for slug, (name, subtitle) in BROWSERS.items())
    body = f'''<section class="page-hero"><div class="wrap">
{h.eyebrow('Migration guides')}<h1>Move to <span class="grad">Summit</span></h1>
<p class="lead">Choose the browser you’re leaving. See which features you’ll recognise, how performance compares and what you can bring with you.</p>
</div></section>
<div class="wrap move-grid move-index">
<nav aria-label="Migrate from">{choices}</nav>
<div><h2>Before you switch</h2>
<p>Keep your current browser and its data until you’ve tried your usual sites in Summit. If you’re moving to another computer, save a copy of the bookmarks first.</p>
<p>These guides cover Windows and Linux. To import a bookmarks HTML file on another system, use the menu at the top of the Bookmarks list on <a href="{h.doc('docs/android.md')}">Android</a>. On air/OS and Haiku, choose <a href="{h.doc('docs/bookmarks.md')}">File › Import Bookmarks and History… › Choose File…</a></p>
<div class="actions"><a class="btn primary" href="{h.u('/download/')}">{h.icon('download')} Download Summit</a></div></div></div>'''
    h.page('/migrate/', 'Migrate to Summit', 'Switch to Summit from Microsoft Edge, Google Chrome, Firefox, Safari or Arc. Compare features and performance and move your data.', body, active='/migrate/', cls='migrate')

    for slug, (name, _) in BROWSERS.items():
        path = path_for(slug)
        body = f'''<section class="page-hero"><div class="wrap">
{h.eyebrow(f'<a href="{h.u("/migrate/")}">All migration guides</a>')}
<h1>Migrate from <span class="grad">{name}</span></h1>
<p class="lead">{INTRO[slug]}</p>
<nav class="dl-jump" aria-label="On this page">
<a class="btn small" href="#import">{h.icon('download')} Move your data</a>
<a class="btn small" href="#features">{h.icon('tabs')} Features and gaps</a>
<a class="btn small" href="#performance">{h.icon('gauge')} Performance</a></nav>
</div></section>
<div class="wrap move-guide">
<section id="import">{transfer(h, slug, name)}</section>
<section id="features"><h2>What changes in Summit?</h2>
{table((name, 'In Summit', 'What changes'), FEATURES[slug])}
<p><strong>Sync is separate.</strong> To sync across devices, create a Summit Sync vault on Google Drive, Proton Drive, a WebDAV server or Nextcloud. Your existing browser account won’t sync changes with Summit.</p>
{links(h, [(label, 'docs/' + file) for label, file in NOTES[slug]] + [('Summit Sync', 'docs/sync.md')])}</section>
<section id="performance"><h2>Performance</h2>{performance(h, slug, name)}</section>
<div class="actions"><a class="btn primary" href="{h.u('/download/')}">{h.icon('download')} Download Summit</a>
<a class="text-link" href="{h.u('/migrate/')}">All migration guides {h.icon('arrow')}</a></div>
</div>'''
        h.page(path, f'Migrate from {name} to Summit', INTRO[slug], body, active=path, cls='migrate')
