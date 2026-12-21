import json
import pathlib
from chrome import page, APP_STORE, V, CF_ANALYTICS_TOKEN, ANALYTICS
from explorer import SCRIPT as EX_SCRIPT
import pages_ex

SITE = pathlib.Path(__file__).resolve().parent.parent
P = pathlib.Path(__file__).parent / 'pages'
ANALYTICS_SHARE = ('<li><strong>Cloudflare Web Analytics</strong>, which counts visits to myrunbud.com: which pages were opened, '
                   'the site that sent you, and your browser, device type and country. It uses no cookies, doesn\'t track you across '
                   'other sites and doesn\'t build a profile of you. It never sees anything in the app or your account.</li>') if CF_ANALYTICS_TOKEN else ''
ANALYTICS_COOKIES = ('<li>myrunbud.com counts visits with Cloudflare Web Analytics, which uses no cookies and saves nothing in your browser. '
                     'It doesn\'t run in the app.</li>') if CF_ANALYTICS_TOKEN else ''
r = lambda n: (P / n).read_text().replace('{ANALYTICS_SHARE}', ANALYTICS_SHARE).replace('{ANALYTICS_COOKIES}', ANALYTICS_COOKIES).replace('{APP_STORE}', APP_STORE).replace('{RADAR}', (P / 'radar.svg.html').read_text()).replace('{V}', V)


def policy(name, current=None):
    title, desc = (P / f'{name}.meta').read_text().split('\n', 1)
    body = r(f'{name}.main.html')
    cls = '' if name == 'about' else ' class="policy"'
    return page(title, desc.strip(), f'  <main id="main"{cls}>{body}</main>\n\n', current)


pages = {
    'index.html': page('RunBud: a training plan built around your real week',
                       'RunBud Coach builds and adjusts track and field training from your PRs, history and how you feel. Free for athletes, coaches and schools.',
                       r('index.body.html'), scripts=r('index.script.html')),
    'account.html': page('Create an account | RunBud', 'Create your free RunBud account or sign in. One account for the app and the website.',
                         r('account.body.html'), 'signin', scripts=r('account.script.html')),
    'delete-account.html': page('Delete your account | RunBud', 'How to delete your RunBud account and the data that goes with it.',
                                r('delete.body.html'), scripts=r('delete.script.html')),
    'coaches.html': page('For coaches and schools | RunBud', 'How RunBud works for coaches, athletic trainers, nutritionists and school administrators: teams, sharing, posting workouts, the web hub and message safety.', pages_ex.coaches_body(r('coaches.body.html')), 'coaches', scripts=EX_SCRIPT),
    'athletes.html': page('For athletes | RunBud', 'How RunBud works for athletes: Today, RunBud Coach, logging, recovery, progress, teams and sharing, and privacy.', pages_ex.athletes_body(r('athletes.body.html')), 'athletes', scripts=EX_SCRIPT),
    'features.html': page('Every feature | RunBud', 'Documentation for every feature in RunBud 2.1: where to find it and what it does.', pages_ex.features_body(APP_STORE), 'features', scripts=EX_SCRIPT),
    'support.html': page('Support | RunBud', 'Get help with RunBud: report a bug, report a message, reset your password or delete your account.',
                         r('support.body.html'), 'support'),
    'pricing.html': page('Plans and pricing | RunBud', 'RunBud is free. RunBud Pro adds RunBud Coach, full race predictions, goal checks and Insights for $7.99 a month or $59.99 a year with a free week.', r('pricing.body.html'), 'pricing'),
    'about.html': policy('about', 'about'),
    'socials.html': page('Follow RunBud | RunBud', 'RunBud on Instagram, TikTok, YouTube, Threads, X, Facebook and LinkedIn, plus RunBud banners to download.', r('socials.body.html')),
    'brand.html': page('Mission and brand | RunBud', 'RunBud\'s mission, logo, colors and type, with logo files to download.', r('brand.body.html')),
}
pages['404.html'] = page('Page not found | RunBud', 'This page doesn’t exist.',
    '''  <main id="main" class="policy">
    <div class="wrap">
      <h1>Page not found</h1>
      <p class="lede">That page doesn’t exist, or it moved.</p>
      <p><a class="btn" href="/">Go to the home page</a></p>
      <p style="margin-top:1rem">Looking for the app? <a href="/app/">Open RunBud in your browser</a>.</p>
    </div>
  </main>
''',
    # Served for any unknown path, so links must start from the site root.
    # Deep links into the web app (/app/...) go back to the app with the path kept.
    extra_head='<base href="/">\n<script>if(location.pathname.indexOf("/app/")===0)location.replace("/app/?route="+encodeURIComponent(location.pathname+location.search+location.hash));</script>')
for n in ['community', 'data', 'privacy', 'terms', 'child-safety']:
    pages[f'{n}.html'] = policy(n)

BASE = 'https://www.myrunbud.com/'
SOCIAL_URLS = [
    'https://www.instagram.com/myrunbud', 'https://www.tiktok.com/@myrunbud',
    'https://www.youtube.com/@myrunbud', 'https://www.threads.com/@myrunbud',
    'https://x.com/myRunBud', 'https://www.facebook.com/profile.php?id=61597832638063',
    'https://www.linkedin.com/company/runbud',
]
ORG_LD = json.dumps({
    '@context': 'https://schema.org', '@type': 'Organization', 'name': 'RunBud',
    'url': BASE, 'logo': BASE + 'img/brand/app-icon.png', 'sameAs': SOCIAL_URLS,
})
APP_LD = json.dumps({
    '@context': 'https://schema.org', '@type': 'MobileApplication', 'name': 'RunBud',
    'operatingSystem': 'iOS, web', 'applicationCategory': 'HealthApplication',
    'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
    'downloadUrl': APP_STORE, 'url': BASE,
})


def seo(name, html):
    """Canonical URL, share-card tags and, on the home page, structured data."""
    url = BASE if name == 'index.html' else BASE + name
    tags = ['<meta property="og:type" content="website">',
            '<meta property="og:site_name" content="RunBud">',
            '<meta name="twitter:card" content="summary_large_image">',
            '<meta name="twitter:site" content="@myRunBud">',
            '<link rel="manifest" href="site.webmanifest">']
    if name == '404.html':
        tags.append('<meta name="robots" content="noindex">')
    else:
        tags += [f'<link rel="canonical" href="{url}">', f'<meta property="og:url" content="{url}">']
    if name == 'index.html':
        tags += [f'<script type="application/ld+json">{ORG_LD}</script>',
                 f'<script type="application/ld+json">{APP_LD}</script>']
    anchor = '<meta property="og:image" content="https://www.myrunbud.com/img/brand/og.png">'
    assert anchor in html, name
    return html.replace(anchor, anchor + ''.join('\n  ' + t for t in tags), 1)


for name, html in pages.items():
    (SITE / name).write_text(seo(name, html))
    print('wrote', name)

# Pages that search engines should list. 404 and sign-in-only pages are left out.
SITEMAP_SKIP = {'404.html', 'account.html', 'hub.html', 'google049a2564e109ebe8.html'}
listed = sorted(set(pages) | {'links.html', 'coach.html'}) 
listed = [n for n in listed if n not in SITEMAP_SKIP]
listed.sort(key=lambda n: (n != 'index.html', n))
(SITE / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{BASE if n == "index.html" else BASE + n}</loc></url>\n' for n in listed)
    + '  <url><loc>' + BASE + 'app/</loc></url>\n</urlset>\n')
print('wrote sitemap.xml')

# Hand-edited pages get the same analytics tag (added or removed with the token).
import re as _re
for hand in ['links.html', 'coach.html']:
    f = SITE / hand
    t = _re.sub(r'\n[ ]*<script defer src="https://static.cloudflareinsights.com/beacon.min.js"[^\n]*</script>', '', f.read_text())
    if ANALYTICS:
        t = t.replace('</head>', '  ' + ANALYTICS.strip() + '\n</head>', 1) if '</head>' in t else t
    f.write_text(t)
