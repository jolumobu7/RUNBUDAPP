"""Builds the explorer versions of features.html, athletes.html and coaches.html."""
import re
import pathlib
from html import escape as e
from explorer import explorer
from features_data import G

P = pathlib.Path(__file__).parent / 'pages'

# Screenshot for each feature (files in img/f/). Web ones come from the coach dashboard demo.
IMG = {
    # app screens
    'today': 'app-today', 'runbud-coach': 'app-coach', 'plan': 'app-log', 'session': 'session', 'timer': 'timer',
    'strength': 'strength', 'stretch': 'stretch', 'meets': 'meets', 'checkin': 'checkin', 'readiness': 'readiness',
    'learn': 'app-learn', 'injuries': 'injuries', 'sleep': 'sleep', 'hydration': 'app-hydration', 'widgets': 'app-hydration',
    'fueling': 'fueling', 'mental': 'mental', 'insights': 'app-insights', 'review': 'review', 'results': 'results',
    'predict': 'predict', 'tests': 'tests', 'tables': 'tables', 'watch': 'watch', 'join': 'join', 'sharing': 'join',
    'post': 'post', 'encryption': 'post', 'split-timer': 'post', 'access': 'join', 'parents': 'join', 'selfcoached': 'join',
    'goals': 'goals', 'safety': 'chats', 'school-create': 'school-create', 'school-review': 'school-review', 'guide': 'guide',
    'email': 'email', 'schools-match': 'schools-match', 'scholarships': 'scholarships', 'forum': 'forum',
    'profile': 'profile', 'notifications': 'reminders', 'reminders': 'reminders', 'backup': 'backup', 'shoes': 'shoes', 'delete': 'delete',
    # coach dashboard
    'groups': 'web-athletes', 'team-insights': 'web-dashboard', 'board': 'web-athletes', 'tools': 'web-dashboard', 'calendar': 'web-plan',
    'care': 'web-athletes', 'meetday': 'web-plan', 'leaderboards': 'web-athletes', 'roster': 'web-athletes', 'hub': 'web-dashboard',
    'chats': 'web-messages', 'report': 'web-messages',
}
# What each picture shows, for people who can't see it.
ALT = {
    'app-today': 'The Today screen: speed endurance, 3 by 300 meters and 2 by 150 meters, with a Start workout button, the week and the full workout below.',
    'app-coach': 'The RunBud Coach screen: goal 46.90 in the 400 meters, fitness now 47.80, a realistic range of 45.89 to 47.06, and the season phases.',
    'app-log': 'The Log screen on Plan: this week day by day, with tempo, runs and squats and jumps marked done.',
    'app-learn': 'The Learn tab, with a strength guide called Lift for your event and a tip for today.',
    'app-hydration': 'The Hydration screen: 64 of 127 ounces today, buttons to add 8 ounces or a bottle, and electrolyte choices.',
    'app-insights': 'The Insights screen: Ready to train, a score of 73 out of 100, what to watch today and a three-week sleep graph.',
    'session': 'The Log a session screen: the date, quick starts, and types from easy run to rest.',
    'timer': 'The rep and lap timer, ready at 0.0, with a Start rep button, two minutes of rest and a 200 meter rep distance.',
    'strength': 'Strength by event: two workouts of 45 to 60 minutes, one for lower power and one for upper body and core.',
    'stretch': 'The Stretching screen on Warm-up, with a list of dynamic stretches to tick off.',
    'meets': 'The Meets screen: Lakeside Invitational in 16 days, a check on the meet plan and the best times to race.',
    'checkin': 'The daily check-in: hours slept, then soreness, energy, mood and sleep quality from 1 to 5.',
    'readiness': 'Insights on Readiness: Ready to train, a score of 73 out of 100 and what to watch today.',
    'injuries': 'Injuries and recovery: muscle injuries such as hamstring strain and calf strain, with tabs for other kinds.',
    'sleep': 'The Sleep screen: to wake at 7:00 AM, go to sleep at 10:00 PM, 11:30 PM or 1:00 AM.',
    'fueling': 'The Fuel screen, with breakfast ideas such as a breakfast sandwich and oatmeal with fruit.',
    'mental': 'Mental training, with guided sessions such as Breath Focus and Body Scan.',
    'review': 'The weekly review: 36 percent done so far, load compared with last week and average sleep of 7.7 hours.',
    'results': 'The Add a result screen: race or time trial, the event, the mark, the place and the kind of track.',
    'predict': 'Race predictions: 47.89 for the 400 meters with medium confidence, a range and a graph of past predictions.',
    'tests': 'The Tests screen, with flying sprints, reaction, jumps and lift tests to pick from.',
    'tables': 'The Log screen on Tables: weekly totals of sessions done, planned minutes and minutes.',
    'watch': 'The Log screen on Watch, with a switch for each thing RunBud reads, such as runs, resting heart rate and sleep.',
    'join': 'The Team tab: an I coach myself switch, a team, a box for a team code, and Create a team.',
    'post': 'The Plan a workout screen: the date, quick starts and types of workout, with a Save plan button.',
    'goals': 'The Race goal screen: the event, a goal mark, which race it is for and a plan to get there.',
    'chats': 'The Messages screen, with a note that chats with a coach can be seen by all coaches and school administrators.',
    'school-create': 'The Create a school account screen, asking for the school name.',
    'school-review': 'The School administrators screen, which says what administrators can and cannot see, with a button to create a school account.',
    'guide': 'The recruiting guide, with a coach email maker, school matching, scholarships and a step-by-step plan.',
    'email': 'The first step of the coach email maker: name, graduation year, grade, email and phone.',
    'schools-match': 'Match schools, with links to school matching, NCAA performance lists and high school rankings.',
    'scholarships': 'The Scholarships screen, explaining athletic aid in Division I, Division II, NAIA and junior college.',
    'forum': 'The Health forum rules, with an I agree button.',
    'profile': 'The Look screen from Profile: three looks, a row of colors and track photos for the background.',
    'reminders': 'Reminders and team notifications in Profile, with a switch for each one.',
    'backup': 'Sync and backup in Profile, showing that the log is in sync, with a Sync now button.',
    'shoes': 'The Shoes screen: trainers at 280 of 400 miles, and a form to add a pair.',
    'delete': 'The end of the Profile tab, with Sign out and Delete account.',
}
WEB_ALT = {
    'web-athletes': 'The coach hub athletes table: each athlete with event group, sessions done, load, sleep, soreness and best mark.',
    'web-dashboard': 'The coach hub dashboard: athletes, sessions done, team minutes, check-in flags, team load, plan versus done, today\'s workout and athletes who need attention.',
    'web-messages': 'Team messages in the coach hub, with a sprints group chat and a note that school administrators can see the chat.',
    'web-plan': 'The week plan in the coach hub, with a workout for each day, the group it is for and when athletes can see it.',
}


def alt_for(img, title):
    return WEB_ALT.get(img) or ALT.get(img, f'The {title} screen in RunBud.')


def features_body(APP_STORE):
    items = []
    total = 0
    for gid, gname, gintro, feats in G:
        for fid, name, where, desc, bul in feats:
            total += 1
            lis = ''.join(f'<li>{e(b)}</li>' for b in bul)
            html = (f'<p class="ex-kicker">{e(gname)}</p><h2 id="f-{fid}-h">{e(name)}</h2>'
                    f'<p class="where">Where: {e(where)}</p><p class="ex-lede">{e(desc)}</p>'
                    + (f'<ul class="ticks">{lis}</ul>' if bul else ''))
            img = IMG.get(fid)
            items.append({'id': f'f-{fid}', 'label': name, 'group': gname, 'html': html, 'img': img, 'alt': alt_for(img, name)})
    ex = explorer(items, 'All features', search=True, total_word='features')
    return f'''  <main id="main">
    <section class="page-hero" aria-labelledby="page-title">
      <div class="wrap">
        <div class="hero-card hero-slim">
          <div>
            <p class="eyebrow">Documentation</p>
            <h1 id="page-title">Every feature in RunBud</h1>
            <p class="lede">All {total} features in RunBud. Pick one on the left to see the screen, where to find it and what it does.</p>
          </div>
        </div>
      </div>
    </section>
    <div class="wrap ex-wrap">{ex}</div>
  </main>

'''


SEC = re.compile(r'<section class="doc-sec" id="([^"]+)" aria-labelledby="([^"]+)">\s*<div class="wrap[^"]*">(.*?)</div>\s*</section>', re.S)
PHONE_RE = re.compile(r'\s*<div class="phone"><img [^>]*></div>')


def convert(body, label, img_map, labels):
    """Turn a page's doc-sec sections into explorer panels. Keeps the hero and finish."""
    hero_end = body.index('<nav class="subnav"')
    nav_end = body.index('</nav>', hero_end) + len('</nav>')
    first = body.index('<section class="doc-sec"')
    last_m = list(SEC.finditer(body))[-1]
    items = []
    for m in SEC.finditer(body):
        sid, hid, inner = m.group(1), m.group(2), m.group(3)
        inner = PHONE_RE.sub('', inner)
        inner = inner.replace('<div class="split">', '<div>').replace(f'id="{hid}"', f'id="{sid}-h"')
        inner = re.sub(r'^\s*<div>\s*', '', inner) if inner.lstrip().startswith('<div>') and 'media-row' not in m.group(0) and False else inner
        img = img_map.get(sid)
        items.append({'id': sid, 'label': labels.get(sid, sid), 'html': inner, 'img': img, 'alt': alt_for(img, labels.get(sid, sid))})
    ex = explorer(items, label)
    return body[:hero_end] + f'<div class="wrap ex-wrap">{ex}</div>\n' + body[last_m.end():]


def athletes_body(src):
    return convert(src, 'For athletes', {
        'today': 'app-today', 'ways': 'join', 'runbud-coach': 'app-coach', 'log': 'session', 'recovery': 'checkin',
        'progress': 'app-insights', 'sharing': 'join', 'more': 'guide', 'privacy': 'watch',
    }, {
        'today': 'Your day', 'ways': 'With or without a coach', 'runbud-coach': 'RunBud Coach', 'science': 'The science', 'log': 'Logging',
        'recovery': 'Recovery', 'progress': 'Progress', 'sharing': 'Teams and sharing', 'more': 'Learn and recruiting', 'privacy': 'Privacy',
    })


def coaches_body(src):
    return convert(src, 'For coaches and schools', {
        'setup': 'web-dashboard', 'roles': 'join', 'see': 'web-athletes', 'insights': 'web-dashboard', 'groups': 'web-athletes', 'post': 'web-plan', 'hub': 'web-dashboard',
        'messages': 'web-messages', 'board': 'web-athletes', 'tools': 'web-dashboard', 'calendar': 'web-plan', 'care': 'web-athletes', 'parents': 'join', 'meetday': 'web-plan', 'leaderboards': 'web-athletes', 'access': 'join', 'encryption': 'web-plan', 'admins': 'school-review', 'coach-faq': 'post',
    }, {
        'setup': 'Set up a team', 'roles': 'Roles', 'see': 'What you see', 'insights': 'Insights', 'groups': 'Groups', 'post': 'Posting workouts', 'hub': 'The hub on the web',
        'messages': 'Messages and safety', 'board': 'Athlete boards', 'tools': 'Pick your tools', 'calendar': 'Calendar and attendance', 'care': 'Looking after athletes', 'parents': 'Parents and guardians', 'meetday': 'Meets and relays', 'leaderboards': 'Leaderboards and records', 'access': 'Who’s on the team', 'encryption': 'Encryption', 'admins': 'Administrators', 'coach-faq': 'Questions',
    })
