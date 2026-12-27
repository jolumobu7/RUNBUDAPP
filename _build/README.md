# Building the site

Every page shares one header and footer from `chrome.py`. Page content lives in `pages/`.

    python3 _build/build.py

That rewrites index, account, support, about, privacy, terms, data, community,
child-safety and delete-account. `hub.html` and `coach.html` are edited directly.
`hub.html` is also kept in the app repo at `web/hub.html`.

The look lives in `look.css` (black pages, track photos, the app's lettering), loaded after `styles.css`.
Change colors, photos and type there. `links.html` uses it too; the coach demo has its own `dashboard.css`.

GitHub Pages runs Jekyll, which skips folders starting with `_`, so this folder is never published.

Phone pictures (`img/app-*.webp`, `img/f/*.webp`, 800x1658) already hold the whole iPhone and are see-through
around it, so the CSS adds only size and a shadow. They are made outside this repo from app captures.
`img/f/web-*.webp` are pictures of `coach.html`. Which picture goes with which feature, and its alt text, is in
`pages_ex.py`. After new pictures, bump `V` in `chrome.py` and build.

## 2027 PR Giveaway (Dec 27, 2026 to Jan 3, 2027)

`giveaway.html` is built from `pages/giveaway.body.html` and `pages/giveaway.script.html`: entry steps with buttons for
Instagram, TikTok, YouTube and the form, the free entry form (saved to Firestore `giveawayEntries`, rule in the app
repo's `firestore.rules`) and the official rules. The Instagram post is up (Dec 27, not pinned): its link is in `POST_URL` in the script and in the Instagram button's href.
The home page banner (`index.body.html`, `#gw-banner`) and the form both switch themselves off after Jan 3, 11:59 PM ET.
