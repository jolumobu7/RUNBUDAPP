"""Pages that answer what athletes and coaches search for. Facts are linked to their source. No prices here: pricing.html has them."""
import html as H
UP = 'January 1, 2027'
S = {
 'sprint': ('Haugen and others, 2019, a review of sprint training', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6872694/'),
 'strength': ('Nicholson and others, 2022, a review of sprint studies in football, soccer and rugby players', 'https://link.springer.com/article/10.1007/s40279-021-01552-4'),
 'sleep': ('American Academy of Sleep Medicine, 2016', 'https://doi.org/10.5664/jcsm.5866'),
 'mah': ('Mah and others, 2011, sleep study with 11 college basketball players', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3119836'),
 'ham': ('van Dyk and others, 2019, a review of 15 studies and 8,459 athletes', 'https://doi.org/10.1136/bjsports-2018-100045'),
 'e400': ('Energy use in 400 m and 800 m racing, 2005, with 16 trained 400 m runners', 'https://pubmed.ncbi.nlm.nih.gov/15966348/'),
}
CSS = '''    <style>
      .ans { border-left: 4px solid var(--link); padding: .2rem 0 .2rem 1.1rem; font-size: 1.15rem; max-width: 62ch; margin: 1.4rem 0; }
      .found p, .found li { max-width: 68ch; }
      .found ol li, .found ul li { margin-bottom: .6rem; }
      .found h3 { margin: 1.6rem 0 .3rem; font-size: 1.2rem; }
      @media (max-width: 700px) {
        .found .scroll thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
        .found .scroll table, .found .scroll tbody, .found .scroll tr, .found .scroll td { display: block; }
        .found .scroll tr { padding: .9rem 0; border-bottom: 1px solid var(--line); }
        .found .scroll td { border: 0; padding: .1rem 0; }
        .found .scroll td:first-child { color: var(--ink-2); font-size: .92rem; }
        .found .scroll td:nth-child(2) { font-size: 1.15rem; }
      }
      .found .src { font-size: .92rem; color: var(--ink-2); }
      .found .more { display: flex; flex-wrap: wrap; gap: .4rem 1.4rem; margin-top: 1.6rem; }
    </style>
'''
MORE = [('get-faster.html', 'How to get faster'), ('training.html', 'What to work on'), ('get-faster-100m.html', '100m'), ('get-faster-200m.html', '200m'), ('get-faster-400m.html', '400m'),
        ('winter-sprint-week.html', 'Free sprint week'), ('pace-calculator.html', 'Pace calculator'), ('best-track-apps.html', 'Best track apps')]
SAFE = '<h2>Before you start</h2>\n      <p><b>On a team?</b> Use this to understand your training. Don\'t add these sessions on top of practice.</p>\n      <p><b>New to sprinting?</b> Start with one or two short sprint days, warm up well, and build up over a few weeks.</p>\n      <p>This is general advice, not a plan made for you. Pain that changes how you run means stop, and tell a coach, athletic trainer or doctor. If you have a coach, their plan comes first.</p>'


def build(name, h1, answer, body, src=()):
    s = ''.join(f'<li><a href="{S[k][1]}">{H.escape(S[k][0])}</a></li>' for k in src)
    s = f'<h2>Where this comes from</h2>\n      <ul class="src">{s}</ul>' if s else ''
    more = ''.join(f'<a href="{u}">{t}</a>' for u, t in MORE if u != name)
    return f'''{{TOOL_CSS}}
{CSS}  <main id="main" class="tool found">
    <div class="wrap">
      <h1>{h1}</h1>
      <p class="ans">{answer}</p>
{body}
{{CTA}}
      {s}
      <p class="src">Updated {UP}. By RunBud, a track and field training app.</p>
      <nav class="more" aria-label="More guides">{more}</nav>
    </div>
  </main>
'''

GENERAL = '''      <h2>What to do each week</h2>
      <ol>
        <li><b>Sprint fast, 2 or 3 days a week.</b> That suits many trained sprinters. If you're new, start with 1 or 2. Keep fast days truly fast, around 95% or more, and easy days easy.</li>
        <li><b>Rest all the way between reps.</b> Many sprint coaches use a rule of thumb: 1 to 2 minutes for every second of all-out sprinting. So a 4-second sprint gets 4 to 8 minutes.</li>
        <li><b>Leave about 48 hours between hard sprint days.</b> Hard lifting, jumping and meets count too, so look at your whole week.</li>
        <li><b>Lift and jump.</b> Strength work, jumps and pulling a light sled all helped athletes sprint faster in a review of many studies. No single one was best. Most of those athletes played football, soccer or rugby.</li>
        <li><b>Look after your hamstrings.</b> In a review across many sports, programs that included Nordic curls had about half the hamstring injuries. Start with a few and build up slowly.</li>
        <li><b>Sleep 8 to 10 hours if you're 13 to 18.</b> Sleep may help speed too. In a small study of 11 college basketball players, sprint times improved after weeks of extra sleep.</li>
      </ol>
      <h2>What slows people down</h2>
      <ul>
        <li>Turning every practice into conditioning</li>
        <li>Cutting rest short so sprints turn into jogging</li>
        <li>Going hard the day before another hard day</li>
        <li>Never timing anything, so you can't tell what's working</li>
      </ul>
      <h2>How long does it take?</h2>
      <p>It depends on your age, how long you've trained and how steady you are. Time the same short sprint every 3 or 4 weeks, rested, on the same surface. Don't trust anyone who promises you an exact drop.</p>
'''
G100 = '''      <h2>The three parts of a faster 100m</h2>
      <h3>1. Get out and build speed</h3>
      <p>Sprints of 10 to 30 meters, from blocks or a standing start. Push back hard, and let your body rise little by little.</p>
      <h3>2. Raise your top speed</h3>
      <p>Flying sprints: build up for 20 to 30 meters, then run 10 to 20 meters as fast as you can while staying loose.</p>
      <h3>3. Hold it to the line</h3>
      <p>Everyone slows down near the end of a 100. The goal is to slow down less. Coaches train that with a few longer sprints of 7 to 15 seconds, close to full speed, with full rest. Learn to run the short ones well first.</p>
      <h2>An example week</h2>
      <p>This is for someone who already trains and doesn't have a coach's plan.</p>
      <ul>
        <li><b>Day 1:</b> short starts, then lift</li>
        <li><b>Day 2:</b> flying sprints, then lift</li>
        <li><b>Day 3:</b> a few longer sprints with long rest</li>
        <li><b>Between them:</b> easy running, mobility or a day off</li>
      </ul>
      <p>Want it with reps and distances? Use the <a href="winter-sprint-week.html">free 7-day sprint week</a>.</p>
'''
G200 = '''      <h2>What makes a faster 200m</h2>
      <h3>1. More top speed</h3>
      <p>The faster your 100, the easier a fast 200 gets. Keep short starts and flying sprints in your week.</p>
      <h3>2. A better curve</h3>
      <p>Half the race is a turn. Do some starts and sprints on the curve. Let your whole body lean a little into the turn, stay relaxed, and run smoothly in your own lane.</p>
      <h3>3. Speed that lasts</h3>
      <p>As an example, a trained sprinter might run 2 to 4 times 120 to 150 meters, fast and relaxed, with 8 minutes or more between. Stop when you can't hold your time or your form.</p>
      <h2>How to run the race</h2>
      <ol>
        <li>Drive hard out of the blocks</li>
        <li>Stay tall and relaxed through the curve</li>
        <li>Come off the turn fast without forcing it</li>
        <li>Keep your arms moving when your legs get heavy</li>
      </ol>
      <p>Put your 200 time in the <a href="pace-calculator.html">sprint pace calculator</a> to get practice times.</p>
'''
G400 = '''      <h2>Why the 400m is different</h2>
      <p>In one study of trained 400 runners, about 41% of the energy for men and 45% for women came from the aerobic system, which uses oxygen. The rest came from the systems you use in all-out sprints. So you need real speed and some fitness under it.</p>
      <h2>What to work on</h2>
      <h3>1. Speed first</h3>
      <p>A faster 200 makes your first half of the 400 feel easier. Keep one short, fast day every week.</p>
      <h3>2. Speed that lasts</h3>
      <p>A few fast runs of 150 to 300 meters, often with 8 minutes or more of rest. This is hard training for athletes who've built up to it, so once a week is plenty for most people. If you're new, stay at 150 and do fewer.</p>
      <h3>3. Easy running</h3>
      <p>Relaxed tempo on grass is one way to build fitness without wearing you out. You should be able to talk.</p>
      <h2>One way to run the race</h2>
      <p>Everyone's best 400 is a little different. Practice this, then adjust it with your coach.</p>
      <ol>
        <li><b>First 50:</b> get out hard</li>
        <li><b>Backstretch:</b> settle and float. Fast, but loose</li>
        <li><b>Second curve:</b> pick your effort back up. This is where most people slow down</li>
        <li><b>Last 100:</b> stay tall, and keep your arms going</li>
      </ol>
      <p>Not sure how you should race it? Take the <a href="400-runner-quiz.html">400m runner quiz</a>, then get practice times from the <a href="pace-calculator.html">pace calculator</a>.</p>
'''
APPS = '''      <p>We make RunBud, so read this with that in mind. We compared what each app says on its App Store page on January 1, 2027. We haven't tested them, so this is what they say they do. Apps and prices change. Most are free to download and charge for plans, so check the price before you start a trial.</p>
      <h2>Pick by what you need</h2>
      <div class="scroll"><table>
        <thead><tr><th scope="col">You want</th><th scope="col">Look at</th><th scope="col">Why</th></tr></thead>
        <tbody>
          <tr><td>One app for every track event, your log, your meets and your team</td><td><b>RunBud</b></td><td>Sprints, hurdles, jumps, throws and distance. Logging and team tools are free. Plans built for you are in RunBud Pro</td></tr>
          <tr><td>A program made mostly for sprinters</td><td><b><a href="https://apps.apple.com/us/app/sprint-u-speed-mastery/id6773935990">Sprint U</a></b></td><td>Made with a professional sprinter. Plans change with your schedule and how recovered you are</td></tr>
          <tr><td>To start sprinting for fitness</td><td><b><a href="https://apps.apple.com/us/app/3ak-sprinting/id6756290066">3AK Sprinting</a></b></td><td>Builds you a plan, checks your technique with AI and has thousands of ratings. Most features need a subscription</td></tr>
          <tr><td>To time a sprint with your camera</td><td><b><a href="https://apps.apple.com/us/app/metric-sprint-speed-testing/id6789405870">Metric Sprint</a></b>, <b><a href="https://apps.apple.com/us/app/sprintlab-sprint-training/id6795292333">SprintLab</a></b> or <b>RunBud</b></td><td>Metric Sprint times you automatically. In SprintLab and RunBud, you film a sprint and mark the start and finish. RunBud's Sprint film also gives your speed, steps and ground contact</td></tr>
          <tr><td>To turn a photo of a workout into a log</td><td><b><a href="https://apps.apple.com/us/app/stridebuddy-track-field/id6760190939">StrideBuddy</a></b></td><td>Uses AI to read workouts you type, say or photograph. Rated 18+ on the App Store</td></tr>
          <tr><td>A simple track log</td><td><b><a href="https://apps.apple.com/us/app/tracknote-track-field-log/id6754860468">TrackNote</a></b> or <b><a href="https://apps.apple.com/us/app/sprint-companion/id6825773301">Sprint Companion</a></b></td><td>TrackNote also logs meets and form videos. Sprint Companion logs reps and PRs, and is rated 18+</td></tr>
          <tr><td>Distance plans and GPS watches</td><td><b><a href="https://apps.apple.com/us/app/v-o2-running-coach/id977666802">V.O2</a></b> or <b><a href="https://apps.apple.com/us/app/final-surge/id929796646">Final Surge</a></b></td><td>Strong watch connections and made with distance runners in mind</td></tr>
        </tbody>
      </table></div>
      <h2>Where RunBud is a good fit</h2>
      <ul>
        <li>You do more than one event, or an event most running apps skip</li>
        <li>You want your training, meets, PRs and team in one place</li>
        <li>You want a plan that isn't written by AI</li>
        <li>You want to log for free</li>
        <li>You want to time a sprint from a slow-motion video</li>
      </ul>
      <h2>Where another app may fit better</h2>
      <ul>
        <li>You want automatic timing, or AI to study your form from video. In RunBud you mark the video yourself</li>
        <li>You want an Apple Watch app today. Ours is still coming</li>
        <li>You want an app with years of reviews. RunBud is new, with a small number of ratings</li>
        <li>You want an Android app today. RunBud is on the web at <a href="app/">myrunbud.com/app</a> while the Android app is in testing</li>
      </ul>
      <h2>Before you pay for any app</h2>
      <ol>
        <li>Check that it has your event, not only "running"</li>
        <li>See what stays free after the trial</li>
        <li>Log one real workout. If it's annoying the first time, you won't keep doing it</li>
        <li>If you're under 18, ask a parent before starting a trial</li>
      </ol>
      <p>Make one of these apps and see a mistake? Email <a href="mailto:support@myrunbud.com">support@myrunbud.com</a> and we'll fix it.</p>
'''
TEAM = '''      <h2>What you can run from one place</h2>
      <ul>
        <li><b>Roster and groups:</b> sprints, hurdles, jumps, throws, distance, or any group you make</li>
        <li><b>Workouts:</b> post to the whole team, a group or a mix, and see who finished</li>
        <li><b>Targets for each athlete:</b> write "6 × 200 at 85%" and everyone sees their own time, from their PRs</li>
        <li><b>Check-ins:</b> see who is hurt, sick or worn out before practice</li>
        <li><b>Messages:</b> team and group chats. Any chat with a coach in it can be seen by every staff member</li>
        <li><b>Calendar and attendance:</b> practices, meets and bus times, with one tap per athlete</li>
        <li><b>Meets:</b> entries, relays and results</li>
      </ul>
      <h2>How to organize track workouts for a whole team</h2>
      <ol>
        <li>Put athletes in event groups first</li>
        <li>Write the warm-up once for everyone</li>
        <li>Give each group its own main set</li>
        <li>Use percentages, so each athlete gets a time that fits them</li>
        <li>Look at check-ins before practice and change what you need to</li>
      </ol>
      <h2>Questions coaches ask</h2>
      <h3>Can I use it now?</h3>
      <p>Yes. Any coach can make an account, create a team and invite athletes today.</p>
      <h3>Does it cost anything?</h3>
      <p>Team tools are free for coaches and athletes. RunBud Pro for the whole team is optional. See <a href="pricing.html">plans and pricing</a>.</p>
      <h3>Does RunBud replace my training?</h3>
      <p>No. On days you post a workout, yours is the one athletes see.</p>
      <h3>Do my athletes need iPhones?</h3>
      <p>No. Anyone can use RunBud in a browser at <a href="app/">myrunbud.com/app</a>. The Android app is in testing.</p>
      <h3>When is another tool better?</h3>
      <p>If your team is mostly distance runners on GPS watches, look at Final Surge. If you only need weight room programs, look at TeamBuildr. To run a meet, you'll still need meet software.</p>
      <p>See <a href="coaches.html">everything RunBud does for coaches</a>, or <a href="coach.html">try the coach dashboard demo</a>.</p>
'''
# file: title, description, h1, answer, body, sources, cta tag, cta title, cta body
PAGES = {
 'get-faster.html': ('How to get faster at sprinting: a simple guide | RunBud', 'How to run faster: sprint at full speed 2 or 3 days a week, rest fully, lift, jump and sleep. A short guide for track athletes, with sources.',
   'How to get faster', 'To get faster, sprint at close to full speed 2 or 3 days a week, rest fully between reps, lift and jump, sleep enough, and leave about 48 hours between hard days.',
   GENERAL + '''      <h2>Pick your event</h2>
      <p><a href="get-faster-100m.html">How to run a faster 100m</a>, <a href="get-faster-200m.html">200m</a> or <a href="get-faster-400m.html">400m</a>.</p>
      ''' + SAFE, ('sprint', 'strength', 'ham', 'sleep', 'mah'), 'site-faster', 'Know what to run next', 'Log your sprints in RunBud for free and see if you\'re getting faster. RunBud Coach, part of RunBud Pro, builds your plan around your event and your meets.'),
 'get-faster-100m.html': ('How to get faster in the 100m | RunBud', 'How to drop your 100m time: better starts, more top speed and slowing down less at the end. A simple week you can follow, with sources.',
   'How to get faster in the 100m', 'A faster 100m comes from three things: building speed longer out of the blocks, a higher top speed, and slowing down less at the end. Train each one fresh, with full rest.',
   G100 + '      ' + SAFE, ('sprint', 'strength'), 'site-100m', 'Get a 100m plan that fits your week', 'Log your starts and flying sprints for free. RunBud Coach, part of RunBud Pro, builds the plan around your goal meet.'),
 'get-faster-200m.html': ('How to get faster in the 200m | RunBud', 'How to drop your 200m time: top speed, running the curve and speed that lasts. Simple workouts and a race plan, with sources.',
   'How to get faster in the 200m', 'To run a faster 200m, raise your top speed, practice sprinting on the curve, and do a few fast, longer sprints with plenty of rest.',
   G200 + '      ' + SAFE, ('sprint', 'strength'), 'site-200m', 'Get a 200m plan that fits your week', 'Log every rep for free and watch your times. RunBud Coach, part of RunBud Pro, builds the plan around your goal meet.'),
 'get-faster-400m.html': ('How to get faster in the 400m | RunBud', 'How to drop your 400m time: speed first, then speed that lasts, plus easy running. Includes a simple race plan, with sources.',
   'How to get faster in the 400m', 'To run a faster 400m, get faster over 200 first, build up to one hard day of longer sprints each week, and keep some easy running so you can hold on at the end.',
   G400 + '      ' + SAFE, ('e400', 'sprint'), 'site-400m', 'Get a 400m plan that fits your week', 'Log your 400 work for free. RunBud Coach, part of RunBud Pro, builds the plan around your goal meet.'),
 'best-track-apps.html': ('Best apps for sprinters and track athletes, compared (2027) | RunBud', 'Which app should a sprinter or track athlete use? RunBud, Sprint U, 3AK, SprintLab, StrideBuddy and more, compared by what you need.',
   'Best apps for sprinters and track athletes', 'For one app that covers every track event, your log and your team, try RunBud. For plans made mostly for sprinters, look at Sprint U. To have your camera time you automatically, look at Metric Sprint.',
   APPS, (), 'site-apps', 'See if RunBud fits you', 'Look around first with no account, or start logging for free.'),
 'track-team-app.html': ('Track and field team management app for coaches | RunBud', 'Manage a high school, college or club track team in one app: roster, event groups, workouts, attendance, messages and meets. Team tools are free.',
   'Track and field team management app', 'RunBud is a track and field team app for high school, college and club coaches. It keeps your roster, workouts, attendance, messages and meets in one place, and the team tools are free.',
   TEAM, (), 'site-team', 'Set up your team', 'Make a team, share the code, and post your first workout.'),
}
