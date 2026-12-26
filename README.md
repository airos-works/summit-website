# summitbrowser.works

The website of [Summit](https://github.com/airos-works/summit), the native
WebKit browser from the [air/OS](https://airos.works) project. Static HTML,
CSS and a little progressive JavaScript, hosted by GitHub Pages. No framework,
third-party fonts, analytics or trackers; every page works without JavaScript.

## Run locally

Python 3.12 or newer. The committed release snapshot lets the site build
without network access.

```sh
python3 scripts/sync.py     # optional: refresh data/releases.json from GitHub
python3 scripts/build.py    # writes dist/
python3 scripts/check.py    # links, anchors, alt text, nothing loaded off-site
python3 -m http.server 8790 --directory dist
```

`BASE_PATH=/summit-website` builds for a GitHub project URL (no `CNAME` is
written then). `SITE_URL` sets the canonical URL, sitemap and social metadata;
the Pages workflow takes both from the repository's Pages settings.

## Deployment

`.github/workflows/pages.yml` builds and deploys on every push to `main`,
on a `repository_dispatch` of type `summit-released`, and every six hours
as a fallback (GitHub runs that schedule late, often only twice a day). The
custom domain is
`summitbrowser.works` (`CNAME` in the build output); its DNS needs GitHub
Pages' A/AAAA records on the apex and `www` as a CNAME to
`airos-works.github.io`.

### Download links follow Summit's CI

Summit's CI recreates the rolling `latest` and `latest-haiku` releases on
every air/OS build, and `latest-android` on every Android build, and the package file names carry the build's date, so the links
of the build before stop working the moment a new one is published. The
Summit build therefore updates this site itself: after publishing, its
workflow (airos-ci `.github/workflows/summit.yml`, `summit/update-website.sh`)
clones this repository, runs `scripts/sync.py --strict --commit <built
commit>`, builds and checks the site, and pushes `data/releases.json` as
"Downloads: Summit <commit>" by air/OS CI. That push deploys the site, about
a minute after the release. Summit's Android workflow (`.github/workflows/android.yml`)
does the same for `latest-android` with `WEBSITE_RELEASE=latest-android`
(`sync.py --release latest-android`), committing "Downloads: Summit for
Android <commit>". Until the first Android release exists the site leaves
Android out and lists it as coming soon.

The Windows workflow (`.github/workflows/windows.yml`) uses
`WEBSITE_RELEASE=latest-windows`. The Windows card appears when CI publishes
the first x64 installer. Its filename includes the build and attempt numbers.
The release keeps earlier executables so cached links keep working. The site
selects only the installer named in the release notes and checks its download URL
and digest against the release API. Run `python3 scripts/test_windows.py`
to test the download page before and after a release.

The Linux workflow (`.github/workflows/linux.yml`) uses
`WEBSITE_RELEASE=latest-linux` and commits "Downloads: Summit for Linux
<commit>". `latest-linux` holds the `.deb` (Ubuntu, Debian) and `.rpm`
(Fedora) packages for x86-64 and ARM64: `summit-browser` (the browser and
engine) and the two interfaces, `summit-browser-gnome` and
`summit-browser-kde`. The Linux card appears once that release exists. Its
notes carry no checksums (they are in the release's signed `SHA256SUMS`), so
`sync.py` takes each package's SHA-256 from GitHub's asset digest. The card's
apt and dnf repository commands and key fingerprint follow Summit's
`docs/linux.md` ("Package repositories"); they were run in Ubuntu 24.04 and
Fedora 42 containers against the live release on 16 December 2026. Run
`python3 scripts/test_linux.py` to test the download page with and without it.

It pushes with a deploy key of this repository ("Summit CI: download
links", write access), whose private half is the secret
`SUMMIT_WEBSITE_DEPLOY_KEY` of airos-works/summit; nothing else has it. A
failed update fails the Summit run ("Update the website's download links").
To repair the links by hand, run this workflow (`gh workflow run pages.yml`):
the build reads the releases again.

## Content

| Page | Source |
| --- | --- |
| Home `/` | `scripts/build.py` `home()`; figures from `content/compatibility.json` |
| Features `/features/` | `content/features.json`: one category per section, each linking its design notes in the Summit repository; `next` lists work in development |
| Privacy `/privacy/` | `scripts/privacy_page.py`: the defaults table, one section per protection, the blocker's page-load and Cover Your Tracks measurements, Summit's own connections and the open privacy issues; written from Summit's `browser-privacy.md`, `content-blocker.md`, `fingerprinting.md`, `link-and-network-privacy.md`, `tor-windows.md`, `vpn.md` and `safe-browsing.md`, reviewed against Summit `fc5d3c3` on 5 December 2026 (`REVIEWED`). The Features page's privacy category links to it. |
| Compatibility `/compatibility/` | `content/compatibility.json`, the same Interop 2026/2025 and html5test.co record airos.works shows (`content/summit.json` there). Update both when Summit is re-measured. |
| Platforms `/platforms/` | `PLATFORMS` in `build.py`; the air/OS-vs-Haiku table comes from Summit's `docs/haiku-build.md` |
| Migrate `/migrate/` | `scripts/migrate_pages.py` builds the overview, menu entries and guides for Edge, Chrome, Firefox, Safari and Arc. Check import support in Summit’s `docs/bookmarks.md`, `docs/linux.md` and `docs/windows.md`. The guides link to vendor export instructions and the measurements. Compare scores only on the same device. |
| Download `/download/` | `data/releases.json`, written by `scripts/sync.py` from the `latest` (air/OS), `latest-haiku` (Haiku x86_64 and arm64) and `latest-android` (APKs) releases, with each file's SHA-256 from the release notes |
| Video codecs on Linux `/linux-codecs/` | `scripts/codecs_page.py`. Summit for Linux links here from videos it has no decoder for and from Preferences (`HelpPage` in its `src/core/VideoCodecHelp.cpp`): keep the path and the ids `fedora`, `fedora-atomic`, `debian-ubuntu` and `appimage`. Its commands were run in containers of each system. |
| Developers `/developers/` | `developers()` in `build.py`: developer tools, MCP server, WebDriver, extension APIs, building |

Feature text is written from Summit's README and `docs/` and was reviewed
against Summit `5cc3c7a` on 28 November 2026 (`reviewed` and
`source_commit` in `features.json`). Keep claims to what the design notes
show as shipped; put test-build work under `next`. When a port ships, change
its `status` in `PLATFORMS` to `available` and give it a download section.

## Design

Summit's own look within the air/OS family: the airos.works palette (night
teal, sky blue, sunrise amber, warm paper for the light theme) in a
dark-first product site, taking cues from nestjs.com and nuxt.com: a sticky
blurred header with a features mega-menu, a big gradient headline over a
glowing background, a platform strip, a stats band, a grid of feature cards
with a pointer-following glow, numbered showcase blocks, a roadmap and a
closing call to action.

- The hero and closing band are always night; the rest follows the
  visitor's system theme, with a toggle (remembered in `localStorage`).
- `static/assets/contours.svg` is a topographic map of an imaginary peak,
  drawn by `scripts/make_art.py` (marching squares, no packages).
- Eyebrow labels carry a small amber peak instead of airos.works' square.
- The logo is Summit's own icon, `resources/artwork/app.svg` in the Summit
  repository; PNG sizes and `favicon.ico` come from `docs/summit-icon.png`.
- `static/assets/og.png` is rendered from `scripts/og/og.html` with headless
  Chromium at 1200×630.
- Fonts are the visitor's system fonts (Inter where installed).
- Platform logos in `static/assets/logos/`, used only to name the platforms
  Summit runs on or will run on: `airos.svg` is the air/OS mark (airos.works'
  `favicon.svg`); `haiku.svg` is the green leaf cut from Haiku's own
  `data/artwork/HAIKU logo - black.svg` (the HAIKU logo is a registered
  trademark of Haiku, Inc.); `linux.svg` is Tux by Larry Ewing
  (lewing@isc.tamu.edu) made with The GIMP, from Wikimedia Commons'
  `Tux.svg`, used with that acknowledgement; `windows.svg` is the four-pane
  Windows logo (a trademark of Microsoft), drawn as plain squares;
  `android.svg` is the Android robot by Google (CC BY 3.0), the geometry of
  Wikimedia Commons' `Android_robot.svg` with its white separators made
  transparent so it works on dark backgrounds.
- Every "air/OS" in running text links to airos.works and every "Haiku" to
  haiku-os.org (`link_names()` in `build.py`, both with the `airos-link`
  style); buttons, links, code and anything marked `data-nolink` are left
  alone. "Haiku" is linked in headings and table headings as well, "air/OS"
  is not. The download page's "You seem to be on…" line in `site.js` carries
  the same two links.

The five `import-*.png` screenshots in `static/assets/screenshots/` show Summit
for GNOME on Ubuntu 24.04, release `0.1.0.git20261226.2106`. They were taken
on 27 December 2026 in an isolated session with sample browser profiles.
The bookmarks page shows an HTML import with two example links. The Arc
guide shows how to create a Space after recovering the links.

The other screenshots in that folder show Summit on air/OS. `summit-hero.png` and `summit-update.png` were taken on the X399 on
28 November 2026 (Summit 0.1.0~git20261125.2217, a clean profile).
`summit-shield.jpg` (the shield panel on allrecipes.com) and
`summit-privacy-report.png` were taken on the X399 on 5 December 2026 with a
Summit test build of main of 3 December (shields, blocker, link and network
privacy) and a throwaway profile that visited only allrecipes.com and a
few news, speed-test and weather sites; the rest
come from airos.works and Summit's `docs/screenshots/`.
