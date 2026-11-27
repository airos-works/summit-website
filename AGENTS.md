# summitbrowser.works: notes for agents

- Build and check before every push: `python3 scripts/build.py && python3 scripts/check.py`.
  Pushing to `main` deploys the live site.
- Claims about Summit must come from its README or `docs/` (airos-works/summit). Released
  features only; test-build work goes in `next` in `content/features.json`. Link the design note.
- Android, Linux and Windows are "coming soon" with no dates. Do not promise dates.
- Keep it static: no frameworks, no third-party scripts, fonts or analytics (`check.py` fails
  on anything loaded from another site).
- The compatibility numbers mirror airos.works' `content/summit.json`; update both together.
