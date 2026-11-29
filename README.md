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
every six hours (to pick up new Summit releases) and on a
`repository_dispatch` of type `summit-released`. The custom domain is
`summitbrowser.works` (`CNAME` in the build output); its DNS needs GitHub
Pages' A/AAAA records on the apex and `www` as a CNAME to
`airos-works.github.io`.

## Content

| Page | Source |
| --- | --- |
| Home `/` | `scripts/build.py` `home()`; figures from `content/compatibility.json` |
| Features `/features/` | `content/features.json`: one category per section, each linking its design notes in the Summit repository; `next` lists work in development |
| Compatibility `/compatibility/` | `content/compatibility.json`, the same Interop 2026/2025 and html5test.co record airos.works shows (`content/summit.json` there). Update both when Summit is re-measured. |
| Platforms `/platforms/` | `PLATFORMS` in `build.py`; the air/OS-vs-Haiku table comes from Summit's `docs/haiku-build.md` |
| Download `/download/` | `data/releases.json`, written by `scripts/sync.py` from the `latest` (air/OS) and `latest-haiku` releases, with each package's SHA-256 from the release notes |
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

Screenshots in `static/assets/screenshots/` are real captures of Summit on
air/OS. `summit-hero.png` and `summit-update.png` were taken on the X399 on
28 November 2026 (Summit 0.1.0~git20261125.2217, a clean profile); the rest
come from airos.works and Summit's `docs/screenshots/`.
