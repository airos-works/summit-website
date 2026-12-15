# summitbrowser.works: notes for agents

- Build and check before every push: `python3 scripts/build.py && python3 scripts/check.py`.
  Pushing to `main` deploys the live site.
- Claims about Summit must come from its README or `docs/` (airos-works/summit). Released
  features only; test-build work goes in `next` in `content/features.json`. Link the design note.
- Android is available once CI has published its rolling `latest-android` release (the
  `ANDROID` switch in `scripts/build.py` follows `data/releases.json`); Linux (`latest-linux`)
  and Windows (`latest-windows`) likewise. A platform without a release is "coming soon" with
  no dates. Do not promise dates.
- `data/releases.json` is written by `scripts/sync.py`; Summit's CI pushes it after every
  release it publishes (air/OS and Haiku from the air/OS build, Android, Linux and Windows from their own builds).
- Keep it static: no frameworks, no third-party scripts, fonts or analytics (`check.py` fails
  on anything loaded from another site).
- The compatibility numbers mirror airos.works' `content/summit.json`; update both together.
