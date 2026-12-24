# Building the site

Every page shares one header and footer from `chrome.py`. Page content lives in `pages/`.

    python3 _build/build.py

That rewrites index, account, support, about, privacy, terms, data, community,
child-safety and delete-account. `hub.html` and `coach.html` are edited directly.
`hub.html` is also kept in the app repo at `web/hub.html`.

The look lives in `look.css` (black pages, track photos, the app's lettering), loaded after `styles.css`.
Change colors, photos and type there. `links.html` uses it too; the coach demo has its own `dashboard.css`.

GitHub Pages runs Jekyll, which skips folders starting with `_`, so this folder is never published.
