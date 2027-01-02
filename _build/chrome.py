"""Shared head, header and footer for every page of myrunbud.com."""

V = "20261231e"
APP_STORE = "https://apps.apple.com/us/app/runbudapp/id6748336230"

# Cloudflare Web Analytics (free, no cookies). Empty the token to take it off every page.
CF_ANALYTICS_TOKEN = "22840dc8ac9743a88f283e2435dbbda0"
ANALYTICS = ("\n  <script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" data-cf-beacon='{\"token\": \"%s\"}'></script>" % CF_ANALYTICS_TOKEN) if CF_ANALYTICS_TOKEN else ""

HEAD = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#000000">
  <script>
    (function () {{
      var t = null;
      try {{ t = localStorage.getItem("runbud-theme"); }} catch (e) {{}}
      if (t !== "light") t = "dark";
      document.documentElement.setAttribute("data-theme", t);
    }})();
  </script>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="https://www.myrunbud.com/img/brand/og.png">
  <link rel="icon" href="RunBudAppLogo.png">
  <link rel="apple-touch-icon" href="RunBudAppLogo.png">
  <link rel="preload" href="fonts/rb-night.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="styles.css?v={v}">
  <link rel="stylesheet" href="look.css?v={v}">
  <script src="site.js?v={v}" defer></script>{analytics}{extra}
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
"""

NAV = [
    ("athletes.html", "Athletes", "athletes"),
    ("coaches.html", "Coaches", "coaches"),
    ("features.html", "Features", "features"),
    ("pricing.html", "Pricing", "pricing"),
    ("community.html", "Community", "community"),
    ("about.html", "About", "about"),
    ("support.html", "Support", "support"),
    ("account.html", "Sign in", "signin"),
]

HEADER = """  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="index.html">
        <img class="logo-light" src="img/brand/logo-ink.webp" alt="RunBud" width="88" height="34">
        <img class="logo-dark" src="img/brand/logo-white.webp" alt="" width="88" height="34">
      </a>
      <nav class="nav-links" id="nav-links" aria-label="Main">
{links}
      </nav>
      <div class="nav-end">
        <a class="nav-signin" href="account.html"{signin}>Sign in</a>
        <a class="btn nav-cta" href="account.html?new=1">Create account</a>
        <button class="theme-toggle" id="theme-toggle" type="button" aria-label="Switch to dark theme">
          <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
          <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a6.6 6.6 0 0 0 9.8 9.8z"/></svg>
        </button>
        <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu">
          <svg class="icon-menu" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
          <svg class="icon-close" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
        </button>
      </div>
    </div>
  </header>
"""

FOOTER = """  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-top">
        <a class="brand" href="index.html"><img src="img/brand/logo-white.webp" alt="RunBud" width="104" height="40"></a>
        <a class="btn btn-lane" href="account.html?new=1">Create a free account</a>
      </div>
      <div class="footer-cols">
        <div>
          <h2>Product</h2>
          <ul>
            <li><a href="athletes.html">For athletes</a></li>
            <li><a href="coaches.html">For coaches and schools</a></li>
            <li><a href="features.html">Every feature</a></li>
            <li><a href="get-faster.html">How to get faster</a></li>
            <li><a href="training.html">What to work on</a></li>
            <li><a href="best-track-apps.html">Best track apps</a></li>
            <li><a href="track-team-app.html">Track team app</a></li>
            <li><a href="400-runner-quiz.html">400m runner quiz</a></li>
            <li><a href="pace-calculator.html">Sprint pace calculator</a></li>
            <li><a href="winter-sprint-week.html">Winter sprint week</a></li>
            <li><a href="account.html?new=1">Create an account</a></li>
            <li><a href="app/">RunBud in your browser</a></li>
            <li><a href="hub.html">My progress and coach hub</a></li>
            <li><a href="coach.html">Coach dashboard demo</a></li>
            <li><a href="{app_store}">RunBud on the App Store</a></li>
          </ul>
        </div>
        <div>
          <h2>Company</h2>
          <ul>
            <li><a href="pricing.html">Plans and pricing</a></li>
            <li><a href="about.html">About</a></li>
            <li><a href="community.html">Community</a></li>
            <li><a href="brand.html">Mission and brand</a></li>
            <li><a href="support.html">Support</a></li>
            <li><a href="help.html">Help</a></li>
            <li><a href="mailto:support@myrunbud.com">support@myrunbud.com</a></li>
          </ul>
        </div>
        <div>
          <h2>Follow RunBud</h2>
          <ul>
            <li><a href="https://www.instagram.com/myrunbud" rel="me">Instagram</a></li>
            <li><a href="https://www.tiktok.com/@myrunbud" rel="me">TikTok</a></li>
            <li><a href="https://www.youtube.com/@myrunbud" rel="me">YouTube</a></li>
            <li><a href="links.html">Every RunBud link</a></li>
          </ul>
        </div>
        <div>
          <h2>Legal</h2>
          <ul>
            <li><a href="privacy.html">Privacy policy</a></li>
            <li><a href="terms.html">Terms of use</a></li>
            <li><a href="data.html">Data we collect</a></li>
            <li><a href="guidelines.html">Community guidelines</a></li>
            <li><a href="child-safety.html">Child safety standards</a></li>
            <li><a href="delete-account.html">Delete your account</a></li>
          </ul>
        </div>
        <div data-follow>
          <h2>Follow</h2>
          <div class="socials" data-socials></div>
        </div>
      </div>
      <p>&copy; 2026 RunBud. RunBud gives general training information. It isn't a medical device and doesn't replace advice from a doctor or athletic trainer.</p>
    </div>
  </footer>
{scripts}</body>
</html>
"""


def page(title, desc, body, current=None, extra_head="", scripts=""):
    links = "\n".join(
        f'        <a href="{href}"' + (' class="nav-in-menu"' if key == "signin" else "") + (' aria-current="page"' if key == current else "") + f">{label}</a>"
        for href, label, key in NAV
    )
    return (
        HEAD.format(title=title, desc=desc, v=V, extra=extra_head, analytics=ANALYTICS)
        + HEADER.format(links=links, signin=' aria-current="page"' if current == "signin" else "")
        + body
        + FOOTER.format(app_store=APP_STORE, scripts=scripts)
    )
