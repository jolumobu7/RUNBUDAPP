import json
import pathlib
import re
from chrome import page, APP_STORE, V, ANALYTICS
from explorer import SCRIPT as EX_SCRIPT
import help_pages
import found_pages
import topic_pages
import pages_ex

SITE = pathlib.Path(__file__).resolve().parent.parent
P = pathlib.Path(__file__).parent / 'pages'
r = lambda n: (P / n).read_text().replace('{APP_STORE}', APP_STORE).replace('{RADAR}', (P / 'radar.svg.html').read_text()).replace('{V}', V)


def policy(name, current=None):
    title, desc = (P / f'{name}.meta').read_text().split('\n', 1)
    body = r(f'{name}.main.html')
    cls = '' if name == 'about' else ' class="policy"'
    return page(title, desc.strip(), f'  <main id="main"{cls}>{body}</main>\n\n', current)


pages = {
    'index.html': page('RunBud: track and field training app for sprints and every event',
                       'Train to run faster in the 100m, 200m, 400m and every track event. Free training log, meets and team tools. RunBud Pro adds a plan built for you.',
                       r('index.body.html'), scripts=r('index.script.html')),
    'account.html': page('Create an account | RunBud', 'Create your free RunBud account or sign in. One account for the app and the website.',
                         r('account.body.html'), 'signin', scripts=r('account.script.html')),
    'delete-account.html': page('Delete your account | RunBud', 'How to delete your RunBud account and the data that goes with it.',
                                r('delete.body.html'), scripts=r('delete.script.html')),
    'coaches.html': page('Track and field team app for coaches and schools | RunBud', 'How RunBud works for coaches, athletic trainers, nutritionists and school administrators: teams, sharing, posting workouts, the web hub and message safety.', pages_ex.coaches_body(r('coaches.body.html')), 'coaches', scripts=EX_SCRIPT),
    'athletes.html': page('For athletes | RunBud', 'How RunBud works for athletes: Today, RunBud Coach, logging, recovery, progress, teams and sharing, and privacy.', pages_ex.athletes_body(r('athletes.body.html')), 'athletes', scripts=EX_SCRIPT),
    'features.html': page('Every feature | RunBud', 'Documentation for every feature in RunBud: where to find it and what it does.', pages_ex.features_body(APP_STORE), 'features', scripts=EX_SCRIPT),
    'support.html': page('Support | RunBud', 'Get help with RunBud: report a bug, report a message, reset your password or delete your account.',
                         r('support.body.html'), 'support'),
    'pricing.html': page('Plans and pricing | RunBud', 'RunBud is free. RunBud Pro adds RunBud Coach, full race predictions, goal checks and Insights for $7.99 a month or $59.99 a year with a free week.', r('pricing.body.html'), 'pricing', scripts=r('pricing.script.html')),
    'about.html': policy('about', 'about'),
    'community.html': page('The RunBud community', 'See how many RunBuddies are training with RunBud and how many people follow along on each social account.', r('community.body.html'), 'community', scripts=r('community.script.html')),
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


# ---------- free tools: each one matches a video format that did well ----------
def tool(name, ct, cta_title, cta_body):
    cta = r('cta.html').replace('{CTA_TITLE}', cta_title).replace('{CTA_BODY}', cta_body).replace('{CT}', ct)
    return r(f'{name}.body.html').replace('{TOOL_CSS}', r('tool.css.html')).replace('{CTA}', cta)


pages['400-runner-quiz.html'] = page('Which 400m runner are you? Free quiz | RunBud', 'Rabbit, closer, metronome, converted sprinter or grinder? Answer five questions and get your 400m type, a race plan and a workout.',
    tool('quiz', 'site-quiz400', 'Train for how you race', 'Log your 400s in RunBud and see your PRs, progress and predicted times in one place. Free for athletes.'), scripts=r('quiz.script.html'))
pages['pace-calculator.html'] = page('Sprint pace calculator for 100m, 200m, 400m and 800m | RunBud', 'Turn one race time into training times for tempo, speed endurance and 400m race pace, plus what it is worth at other sprint distances.',
    tool('pace', 'site-pace', 'Let RunBud do this every day', 'RunBud keeps your PRs, times your reps and saves the splits to your log. Free for athletes.'), scripts=r('pace.script.html'))
pages['giveaway.html'] = page('2027 PR Giveaway: win a year of RunBud Pro | RunBud', 'Enter free from Dec 27, 2026 to Jan 3, 2027 on Instagram or with the form. Three winners get a year of RunBud Pro, and one also gets a $25 running store gift card. Official rules inside.',
    tool('giveaway', 'site-giveaway', 'Chase that PR with RunBud', 'Plan and log every session for free. RunBud Pro adds RunBud Coach, race predictions and goal checks.'), scripts=r('giveaway.script.html'))
pages['winter-sprint-week.html'] = page('Winter training week for sprinters | RunBud', 'A free 7-day winter sprint training week: acceleration, tempo, top speed, speed endurance and recovery. Save it as a picture or print it.',
    tool('week', 'site-week', 'Want this built around your week?', 'Plan and log every session in RunBud for free. RunBud Coach, part of RunBud Pro, builds the plan around your event, goal meet and practice days.'), scripts=r('week.script.html'))

# ---------- answers to what athletes and coaches search for ----------
for n, (title, desc, h1, answer, body, src, ct, cta_title, cta_body) in found_pages.PAGES.items():
    cta = r('cta.html').replace('{CTA_TITLE}', cta_title).replace('{CTA_BODY}', cta_body).replace('{CT}', ct)
    pages[n] = page(title, desc, found_pages.build(n, h1, answer, body, src).replace('{TOOL_CSS}', r('tool.css.html')).replace('{CTA}', cta))

# ---------- one page per thing to work on; videos link here by DM ----------
for n, (title, desc, body, ct, cta_title, cta_body, js) in topic_pages.pages().items():
    cta = r('cta.html').replace('{CTA_TITLE}', cta_title).replace('{CTA_BODY}', cta_body).replace('{CT}', ct)
    pages[n] = page(title, desc, body.replace('{TOOL_CSS}', r('tool.css.html')).replace('{CTA}', cta), scripts=js)

# ---------- help for the 2.2 team tools ----------
pages['help.html'] = page('Help | RunBud', 'How to use staff roles, meetings, office hours, to-dos and widgets in RunBud.', help_pages.hub_body(), 'support')
for t in help_pages.TOPICS:
    pages[t[0]] = page(f'{t[1]} | RunBud help', t[2], help_pages.topic_body(t), 'support')

for n in ['guidelines', 'data', 'privacy', 'terms', 'child-safety']:
    pages[f'{n}.html'] = policy(n)

BASE = 'https://www.myrunbud.com/'
url = lambda name: BASE + ('' if name == 'index.html' else name)
ORG = {'@type': 'Organization', '@id': BASE + '#org', 'name': 'RunBud', 'url': BASE, 'logo': BASE + 'RunBudAppLogo.png', 'email': 'support@myrunbud.com',
       'sameAs': ['https://www.instagram.com/myrunbud', 'https://www.tiktok.com/@myrunbud', 'https://www.youtube.com/@myrunbud', 'https://www.linkedin.com/company/146885547']}
APP = {'@type': 'MobileApplication', 'name': 'RunBud: Track & Field Training', 'operatingSystem': 'iOS, Web browser', 'applicationCategory': 'SportsApplication', 'url': BASE,
       'description': 'Track and field training app for sprints, hurdles, jumps, throws and distance. Training log, meets, race predictions and team tools. Free to use, with an optional RunBud Pro subscription.',
       'featureList': 'Training plans for the 100m, 200m, 400m and every track event; training log; rep and lap timer; race predictions; meets; team roster, workouts, messages and attendance', 'installUrl': APP_STORE,
       'publisher': {'@id': BASE + '#org'}, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}

def two_part(html):
    """Support, delete-account and policy pages: title, summary and contents on the left, the text on the right."""
    m = re.search(r'<main id="main" class="policy">\s*<div class="wrap">', html)
    if not m or '<h2' not in html[m.end():html.index('</main>')]:
        return html
    end = html.rindex('</div>', m.end(), html.index('</main>'))
    body = html[m.end():end]
    summary = body.find('<div class="policy-summary">')
    start = body.index('</div>', summary) if summary >= 0 else 0
    cut = body.index('<h2', start)
    return (html[:m.end()].replace('<div class="wrap">', '<div class="wrap doc-two">') + '<div class="doc-side">' + body[:cut].rstrip()
            + '\n      </div>\n      <div class="doc-main">\n      ' + body[cut:].rstrip() + '\n      </div>\n    ' + html[end:])


for name, html in pages.items():
    html = two_part(html)
    if name == '404.html':
        extra = '  <meta name="robots" content="noindex">\n'
    else:
        extra = f'  <link rel="canonical" href="{url(name)}">\n  <meta property="og:url" content="{url(name)}">\n  <meta property="og:type" content="website">\n  <meta name="twitter:card" content="summary_large_image">\n'
        # Safari on iPhone shows Apple's own "Open in the App Store" bar.
        extra += '  <meta name="apple-itunes-app" content="app-id=6748336230">\n'
    if name == 'index.html':
        extra += '  <script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': [ORG, APP]}) + '</script>\n'
    html = html.replace('  <link rel="icon"', extra + '  <link rel="icon"', 1)
    html = re.sub(r'(src="/?img/(?:app-|f/)[\w-]+\.webp)"', rf'\1?v={V}"', html)
    (SITE / name).write_text(html)
    print('wrote', name)

# What search engines should list. Sign-in, delete-account and the dashboards stay out.
LISTED = [n for n in pages if n not in ('404.html', 'account.html', 'delete-account.html')] + ['links.html']
(SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{url(n)}</loc></url>\n' for n in LISTED) + '</urlset>\n')
(SITE / 'robots.txt').write_text(f'User-agent: *\nDisallow: /admin/\nDisallow: /_build/\n\nSitemap: {BASE}sitemap.xml\n')
print('wrote sitemap.xml, robots.txt')

# Hand-edited pages get the same analytics tag.
for hand in ['links.html', 'coach.html']:
    f = SITE / hand
    t = re.sub(r'\n[ ]*<script defer src="https://static.cloudflareinsights.com/beacon.min.js"[^\n]*</script>', '', f.read_text())
    f.write_text(t.replace('\n</head>', ANALYTICS + '\n</head>', 1))
