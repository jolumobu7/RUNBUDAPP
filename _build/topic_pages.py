"""One short page per thing an athlete can work on: what to do in practice, what to do outside it, and the sources.
Videos send people here by DM, so file names stay short (myrunbud.com/top-speed). No coach names. Facts link to their source."""
import html as H
import found_pages as F
UP = 'January 2, 2027'
S = dict(F.S)
S.update({
 'speed400': ('Top speed and 400 m bests in 18 sprinters, 2024, a conference summary with women and men together', 'https://lida.sport-iat.de/dlv/Record/4093828?lng=en'),
 'rule400': ('The "double your 200" guide, a coaching rule of thumb and not a study', 'https://speedendurance.com/2022/01/02/top-400m-predictor-workouts-favourite/'),
 'hipflex': ('Deane and others, 2005, hip flexor training with 48 active people who were new to lifting', 'https://pubmed.ncbi.nlm.nih.gov/16095411/'),
 'hipmodel': ('Dorn and others, 2012, which muscles work harder as you run faster, with 9 runners', 'https://pubmed.ncbi.nlm.nih.gov/22573774/'),
 'fatigue': ('Hirvonen and others, 1992, what happens in the muscles during a 400, with 6 runners', 'https://pubmed.ncbi.nlm.nih.gov/1324108/'),
 'acid': ('Hanon and others, 2010, the last 100 of a 400, with 10 trained runners', 'https://link.springer.com/article/10.1007/s00421-009-1339-4'),
 'food': ('Slater and others, 2019, a review of food for sprinters', 'https://pubmed.ncbi.nlm.nih.gov/30943814/'),
 'banana': ('Nieman and others, 2012, bananas and sports drink with 14 cyclists. Dole paid for it', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3355124'),
 'cramp': ('Miller, 2012, bananas and potassium after exercise', 'https://pubmed.ncbi.nlm.nih.gov/23182013/'),
 'lanes': ('Delecluse and others, 1998, indoor lanes on one track, with two small groups of sprinters', 'https://ojs.ub.uni-konstanz.de/cpa/article/view/959'),
})
CSS = F.CSS.replace('</style>', '''  .found .two { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(min(100%, 20rem), 1fr)); margin: 1.6rem 0; }
      .found .side { background: var(--surface); border: 1px solid var(--line); border-radius: var(--r-lg); padding: clamp(1.1rem, 3vw, 1.6rem); }
      .found .side h2 { margin: 0 0 .8rem; font-size: clamp(1.5rem, 3vw, 1.9rem); }
      .found .side ul { margin: 0; padding-left: 1.1rem; }
      .found .pick { list-style: none; padding: 0; margin: 1.2rem 0 0; display: grid; gap: .8rem; grid-template-columns: repeat(auto-fit, minmax(min(100%, 19rem), 1fr)); }
      .found .pick li { margin: 0; max-width: none; }
      .found .pick a { display: block; height: 100%; background: var(--surface); border: 1px solid var(--line); border-radius: var(--r-md); padding: 1rem 1.1rem; text-decoration: none; color: var(--ink-2); }
      .found .pick a:hover { border-color: var(--link); }
      .found .pick b { display: block; color: var(--ink); font-size: 1.1rem; margin-bottom: .2rem; }
      .gap { background: var(--surface); border: 1px solid var(--line); border-radius: var(--r-lg); padding: clamp(1.1rem, 3vw, 1.6rem); margin: 1.6rem 0; }
      .found .gap h2 { margin: 0 0 .5rem; }
      .gap .row { display: grid; grid-template-columns: 1fr 1fr; gap: .8rem; max-width: 26rem; margin: 1rem 0; }
      .gap label { display: block; font-weight: 600; margin-bottom: .3rem; }
      .gap input { width: 100%; min-height: 52px; padding: .6rem .8rem; font: 600 1.25rem/1.2 var(--font-body); color: var(--ink); background: var(--paper); border: 1px solid var(--line); border-radius: var(--r-sm); }
      .gap .out { min-height: 3.2em; margin: .8rem 0; font-size: 1.1rem; }
      .found .gap .src { margin-bottom: 0; }
    </style>''')

# file: short name, title, description, h1, answer, why, in practice, outside practice, note, sources, cta
T = {
 'top-speed.html': ('Top speed', 'How to get a higher top speed for sprinters | RunBud', 'What to do in practice and outside of it to raise your top speed, with full rest, hip work, lifting and sleep. With sources.',
  'How to raise your top speed',
  'Top speed gets better when you sprint as fast as you can, fresh, for a very short distance. It isn\'t conditioning. If you\'re out of breath, it\'s a different workout.',
  '<p>A higher top speed makes every other pace feel easier. In one small group of 18 sprinters, the ones with more top speed also had faster 400s. That doesn\'t prove one causes the other, but it\'s a good reason not to skip speed work if you run the 400.</p>',
  ['<b>Flying sprints:</b> build up for 20 to 30 meters, then run 10 to 20 meters as fast as you can while staying loose. Two to four is plenty to start with.',
   '<b>Rest 4 minutes or more.</b> The goal is to be just as fast on the last one.',
   '<b>Stop when you slow down</b> or your form falls apart. Extra slow reps don\'t build top speed.',
   '<b>Leave 48 hours or more</b> before your next hard sprint day.'],
  ['<b>Hips:</b> strong hips help bring your leg through faster. See <a href="hips.html">hip work</a>.',
   '<b>Lift and jump:</b> see <a href="strength.html">strength and jumps</a>.',
   '<b>Hamstrings:</b> fast running asks a lot of them. See <a href="hamstrings.html">hamstring work</a>.',
   '<b>Sleep:</b> speed work goes best when you\'re fresh. See <a href="sleep.html">sleep and recovery</a>.'],
  '', ('sprint', 'speed400', 'hipmodel'), 'site-topspeed', 'See if your top speed is moving', 'Log your flying sprints in RunBud for free. Test the same one every 3 or 4 weeks, rested, and watch the time.'),
 'last-100.html': ('The last 100', 'How to stop dying in the last 100 of a 400 | RunBud', 'Why you slow down at the end of a 400, and what to do about it in practice and outside of it. Speed endurance, easy running and food, with sources.',
  'How to stop dying in the last 100',
  'Everybody slows down at the end of a 400. To slow down less, build up to one day a week of longer fast sprints with long rest, keep some easy running, and show up fed and rested.',
  '<p>In a small study, runners were already slowing down after 200 meters. Your fast fuel runs low while acid builds up in your legs. Coaches call training for this <b>speed endurance</b>: holding speed when your body wants to slow down.</p>',
  ['<b>Longer fast sprints:</b> for a trained sprinter, 2 to 4 runs of 120 to 150 meters, close to full speed. Newer runners can start with 2 runs of 80 to 100.',
   '<b>Long rest:</b> 8 minutes or more between them. Short rest turns it into a different workout.',
   '<b>Practice the finish:</b> stay tall, keep your arms going, and keep your face and shoulders loose.',
   '<b>Once a week is enough</b> for most people. Leave 48 to 72 hours before another hard day.'],
  ['<b>Easy running:</b> relaxed runs on grass, slow enough to talk. In one study the system that uses oxygen gave about 41% of the energy for men in a 400 and 45% for women.',
   '<b>Eat before you train:</b> bananas, rice, oats and bread give you carbs for hard days. They won\'t fix your last 100 alone. See <a href="food.html">food for sprinters</a>.',
   '<b>Strength:</b> it can help you keep your form when you\'re tired. See <a href="strength.html">strength and jumps</a>.',
   '<b>Pacing:</b> if the first 200 is too fast, no workout will save the last 100. Get your splits from the <a href="pace-calculator.html">pace calculator</a>.'],
  '', ('fatigue', 'acid', 'e400', 'sprint', 'food'), 'site-last100', 'Track your last 100', 'Log your long sprints and your 400s in RunBud for free, and see if the gap is closing.'),
 'hips.html': ('Hips', 'Hip work for sprinters: what to do and why | RunBud', 'Simple hip flexor and hip strength work for sprinters, when to do it, and what the research really says.',
  'Hip work for sprinters',
  'Your hips pull your leg forward and drive it back down. Strengthen the front and the back of them 2 or 3 times a week, and keep sprinting fast.',
  '<p>A lot of programs skip the muscles that lift your knee. Research using 9 runners and a computer model found that near top speed, the hips do more of the work of moving your legs faster. In another study, people did 8 weeks of hip flexor strength work and ran the 40-yard dash about 3.8% faster. They were active but new to lifting, so a trained sprinter should expect less.</p>',
  ['<b>In your warm-up:</b> A-marches, then A-skips. Tall body, quick foot back down. 2 sets of 15 to 20 meters.',
   '<b>Leg swings:</b> front to back and side to side, easy and controlled.',
   '<b>Then sprint.</b> Hip work helps you get ready for fast running. It doesn\'t replace it.'],
  ['<b>Band knee drives:</b> band around your feet, drive one knee to hip height. 2 or 3 sets of 8 each leg.',
   '<b>Hanging or lying knee raises:</b> slow on the way down. 2 or 3 sets of 8.',
   '<b>Split squats and hip thrusts:</b> these train the back of the hip, which pushes you forward.',
   '<b>Side planks:</b> so your hips stay level when you\'re on one foot.'],
  '<p>These exercises are common choices, not the exact ones from the studies. Keep hard hip work away from the day before a race or a top speed day. A pinch or sharp pain in the front of your hip means stop and get it looked at.</p>',
  ('hipmodel', 'hipflex'), 'site-hips', 'Keep your hip work going', 'Log hip work next to your sprints in RunBud for free, so you can see how often you really do it.'),
 'starts.html': ('Starts', 'How to get a better sprint start | RunBud', 'How to get out faster in the 60, 100 and 200: short sprints, full rest and strength work, with sources.',
  'How to get a better start',
  'A good start is a hard push followed by a slow rise. Practice it fresh, over 10 to 30 meters, with full rest.',
  '<p>A start isn\'t only how fast you react. It\'s how well you push, step after step, until you\'re upright and moving fast.</p>',
  ['<b>Short sprints:</b> 4 to 6 of 10 to 30 meters, all out. Start from a crouch or 3-point stance before you worry about blocks.',
   '<b>Rest 2 to 4 minutes,</b> and longer when you go farther.',
   '<b>Light sled or hill sprints:</b> 10 to 20 meters. Research on sleds shows they help. It doesn\'t show they beat normal sprints, so use both.',
   '<b>Think "push":</b> push the ground behind you and let your chest come up on its own.'],
  ['<b>Leg strength:</b> squats, split squats and deadlifts with good form.',
   '<b>Jumps:</b> broad jumps and box jumps, a few at a time. See <a href="strength.html">strength and jumps</a>.',
   '<b>Film it:</b> record from the side and check your first three steps.',
   '<b>Ankles and calves:</b> calf raises, so your foot stays stiff when you push.'],
  '', ('sprint', 'strength'), 'site-starts', 'Time your start', 'Film a start in RunBud, mark the first move and the 10 meter line, and save the time.'),
 'strength.html': ('Strength and jumps', 'Strength and jumps for sprinters | RunBud', 'How lifting and jumping can help you sprint faster, where to put them in your week, and how to start. With sources.',
  'Strength and jumps for sprinters',
  'Lifting and jumping can help you sprint faster when you still sprint. Two days a week is enough for most athletes.',
  '<p>A review of many studies found that strength work, jumps and sled sprints all helped athletes run faster over short distances. No single one was best. Most of those athletes played football, soccer or rugby.</p>',
  ['<b>Jump when you\'re fresh:</b> after your warm-up and before you\'re tired.',
   '<b>Start small:</b> 3 sets of 3 to 5 broad jumps or hops, with a soft landing you can hold.',
   '<b>Put hard things together:</b> lift on the same day as sprints, after them, so your easy days stay easy.'],
  ['<b>Push:</b> squat or split squat',
   '<b>Hinge:</b> deadlift or Romanian deadlift',
   '<b>One leg:</b> step-ups or lunges',
   '<b>Trunk:</b> planks and carries',
   '<b>How much:</b> 2 or 3 sets of 3 to 6 once your form is good. New lifters should go lighter for 8 to 10 and have someone check their form.'],
  '<p>If you\'re in high school, learn to lift with a coach or trainer in the room.</p>',
  ('strength', 'sprint'), 'site-strength', 'Put lifts and sprints in one place', 'Log your lifts, jumps and sprints together in RunBud for free.'),
 'hamstrings.html': ('Hamstrings', 'Hamstring work for sprinters | RunBud', 'How to get your hamstrings ready for fast running: Nordic curls, regular sprinting and a slow build. With sources.',
  'Hamstring work for sprinters',
  'Train your hamstrings all year, build up slowly, and sprint often enough that fast running is never a surprise.',
  '<p>In a review of 15 studies and 8,459 athletes across many sports, programs that included Nordic curls had about half the hamstring injuries. Nothing takes the risk away completely.</p>',
  ['<b>Warm up all the way:</b> end with 2 or 3 runs that each get a little faster.',
   '<b>Keep some fast running every week</b> in season. Long breaks followed by all-out sprints are a bad mix.',
   '<b>Build up after time off:</b> start below full speed and add a little each session.'],
  ['<b>Nordic curls:</b> kneel, have someone hold your ankles, and lower yourself slowly. Start with 2 sets of 3, once a week.',
   '<b>Romanian deadlifts:</b> feel the stretch, keep your back flat.',
   '<b>Hip thrusts or bridges:</b> two legs first, then one.',
   '<b>Timing:</b> Nordic curls can make you sore, so don\'t do them the day before you sprint or race.'],
  '<p>A sudden pull, a pop or bruising means stop and see an athletic trainer or doctor. Don\'t use this page to come back from an injury.</p>',
  ('ham', 'sprint'), 'site-hamstrings', 'Spot a problem early', 'Use the daily check-in in RunBud to keep track of what feels tight or sore.'),
 'sleep.html': ('Sleep and recovery', 'Sleep and recovery for track athletes | RunBud', 'How much sleep athletes need, how far apart to keep hard days, and simple ways to recover better. With sources.',
  'Sleep and recovery',
  'If you\'re 13 to 18, aim for 8 to 10 hours of sleep. Keep hard sprint days about 48 hours apart, and make your easy days easy.',
  '<p>In a study of 11 college basketball players, extra sleep for 5 to 7 weeks came with faster sprints: 16.2 seconds down to 15.5 on their sprint drill. It was small and had no comparison group, so don\'t expect the same drop. Sleep is still one of the cheapest things you can fix.</p>',
  ['<b>48 hours between hard days:</b> sprints, hard lifts, jumps and meets all count.',
   '<b>Say when you\'re worn out.</b> Tell your coach before practice, not after.',
   '<b>Cut it early</b> if your times drop off and you can\'t get them back with more rest.'],
  ['<b>Same bedtime</b> most nights, weekends too',
   '<b>Phone away</b> for the last part of the night',
   '<b>Add 20 to 30 minutes</b> this week if you\'re short. It\'s easier than a big jump',
   '<b>Eat after hard days:</b> carbs and protein. See <a href="food.html">food for sprinters</a>'],
  '', ('sleep', 'mah', 'sprint'), 'site-sleep', 'See how sleep lines up with your times', 'Log your sleep and your sprints in RunBud for free and look at them together.'),
 'food.html': ('Food', 'What sprinters should eat, and do bananas help? | RunBud', 'Simple food advice for sprinters before practice, after practice and on meet day, and what bananas can and can\'t do. With sources.',
  'Food for sprinters',
  'Eat enough, put carbs around your hard days, and get protein at every meal. Bananas are a great snack. They aren\'t a shortcut.',
  '<p><b>So do bananas help?</b> They\'re quick carbs that are easy to eat. In a long cycling test, bananas worked about as well as a sports drink. A banana company paid for that study, and a 47-mile ride isn\'t a 400. As for cramps, another study found bananas barely changed potassium in the blood, and its author said they\'re unlikely to stop a cramp.</p>',
  ['<b>2 to 4 hours before:</b> a normal meal you know sits well, like rice, pasta or oats with some protein',
   '<b>30 to 60 minutes before:</b> a small snack if you\'re hungry, like a banana, toast or dry cereal',
   '<b>During:</b> water. Sip, don\'t chug',
   '<b>Meet day:</b> nothing new. Pack food you\'ve already tried at practice'],
  ['<b>Protein every 3 to 5 hours:</b> eggs, chicken, fish, beans, yogurt or milk',
   '<b>More carbs on hard days,</b> a little less on rest days. You don\'t need to count',
   '<b>Fruit and vegetables</b> through the day',
   '<b>Don\'t skip meals to get lighter.</b> Not eating enough makes it harder to train and recover'],
  '<p>This is general advice. If you have allergies, a health condition or a hard time with food, talk to a doctor or a sports dietitian.</p>',
  ('food', 'banana', 'cramp'), 'site-food', 'Keep an eye on the basics', 'Track water, sleep and training together in RunBud for free.'),
 'why-400-hurts.html': ('Why the 400 hurts', 'Why does the 400m hurt so much? | RunBud', 'What happens in your legs during a 400, why the last 100 feels so heavy, and what you can do about it. With sources.',
  'Why the 400 hurts so much',
  'You\'re sprinting for longer than your fastest fuel can last. Your body makes up the difference in a way that builds up acid in your legs, and the last 100 is where you feel it.',
  '<p>Scientists tested 6 runners at 100, 200, 300 and 400 meters. By the end, their fastest fuel was down 89%, and lactate in the muscle was about twice what it was at 200. In another study of 10 trained runners, the ones with more acid in their blood at 300 meters slowed down more in the last 100. Lactate gets blamed for the pain, but it mostly tells you how hard your body is working.</p>',
  ['<b>Get faster first,</b> so the first 200 costs you less. See <a href="top-speed.html">top speed</a>.',
   '<b>Train the end:</b> longer sprints with long rest. See <a href="last-100.html">the last 100</a>.',
   '<b>Practice your first 200:</b> fast but loose, and the same every time.'],
  ['<b>Easy running</b> to build the system that uses oxygen',
   '<b>Show up rested and fed.</b> See <a href="sleep.html">sleep</a> and <a href="food.html">food</a>',
   '<b>After the race:</b> walk. Don\'t drop straight to the ground. Feeling sick for a few minutes can happen after an all-out 400'],
  '<p>Chest pain, fainting or trouble breathing that doesn\'t settle isn\'t normal. Get help right away.</p>',
  ('fatigue', 'acid', 'e400'), 'site-why400', 'Make the next one hurt less', 'Log your 400s and your splits in RunBud for free and see where you slow down.'),
 'indoor-lanes.html': ('Indoor lanes', 'Which lane is fastest in an indoor 200? | RunBud', 'Why outside lanes are often faster in an indoor 200, and how to practice tight turns. With the study behind it.',
  'Which indoor lane is fastest?',
  'In an indoor 200, the outside lanes are usually better because their turns are wider. You can\'t always pick your lane, but you can get better at running turns.',
  '<p>In a study on one indoor track, lane 6 worked out about 0.23 seconds faster than lane 2 over 200 meters, and 0.10 faster than lane 4. It used two small groups of sprinters, and every track is different, so treat those numbers as a guide.</p>',
  ['<b>Sprint on the turn:</b> 3 or 4 runs of 30 to 60 meters, with full rest',
   '<b>Lean with your whole body,</b> not only your shoulders',
   '<b>Practice the inside lanes too,</b> so lane 1 or 2 doesn\'t shake you',
   '<b>Run out of the turn:</b> stay patient, then let it go on the straight'],
  ['<b>Calves and ankles:</b> one-leg calf raises, both sides',
   '<b>Side hip strength:</b> side planks and band walks',
   '<b>Single-leg work:</b> split squats and step-ups, so each leg can hold you on a lean'],
  '<p>Build up turn running slowly. Tight turns are hard on your lower legs.</p>',
  ('lanes', 'sprint'), 'site-lanes', 'Keep your indoor and outdoor times apart', 'Log your meets in RunBud for free and see every result in one place.'),
}
HUB = ('What to work on', 'What to work on to run faster: top speed, last 100, hips and more | RunBud', 'Find what is slowing you down, then get simple things to do in practice and outside of it. Every page links to its sources.',
  'What should you work on?')
PICK = [('top-speed.html', 'I can hold my speed, but I\'m not fast enough'), ('last-100.html', 'I go out fast and fall apart at the end'), ('hips.html', 'My knees don\'t come up when I run fast'),
        ('starts.html', 'Everyone beats me out of the blocks'), ('strength.html', 'I don\'t lift, or I don\'t know what to do'), ('hamstrings.html', 'My hamstrings always feel tight'),
        ('sleep.html', 'I\'m always tired'), ('food.html', 'I don\'t know what to eat before I run'), ('why-400-hurts.html', 'What is going on in my legs?'), ('indoor-lanes.html', 'I got a bad lane indoors')]
GAP = '''      <section class="gap" aria-labelledby="gap-h">
        <h2 id="gap-h">400 runners: check your gap</h2>
        <p>Double your 200 time, then see how far off your 400 is.</p>
        <div class="row">
          <div><label for="g2">200 time</label><input id="g2" type="text" inputmode="decimal" autocomplete="off" placeholder="24.5"></div>
          <div><label for="g4">400 time</label><input id="g4" type="text" inputmode="decimal" autocomplete="off" placeholder="53.0"></div>
        </div>
        <p class="out" id="gap-out" role="status">Put both times in and we'll tell you where to start.</p>
        <p class="src">This is a coaching rule of thumb, not a test. Use times from the same season. Nothing you type leaves this page.</p>
      </section>
'''
GAP_JS = '''<script>
(function () {
  var a = document.getElementById('g2'), b = document.getElementById('g4'), out = document.getElementById('gap-out');
  function sec(v) {
    v = v.trim().replace(',', '.');
    var m = v.match(/^(?:(\\d):)?(\\d{1,3}(?:\\.\\d{1,2})?)$/);
    return m ? (m[1] ? m[1] * 60 : 0) + parseFloat(m[2]) : NaN;
  }
  function run() {
    if (!a.value.trim() || !b.value.trim()) { out.textContent = "Put both times in and we'll tell you where to start."; return; }
    var x = sec(a.value), y = sec(b.value), g = Math.round((y - 2 * x) * 100) / 100;
    if (!(x >= 18 && x <= 60) || !(y >= 40 && y <= 150)) { out.textContent = 'Check those times. Write them in seconds, like 24.5 and 53.0.'; return; }
    if (g < 0) { out.textContent = "Your 400 is faster than your 200 doubled, so your 200 time is probably old. Run a new one and try again."; return; }
    var t = 'Your gap is ' + g.toFixed(2).replace(/0$/, '') + ' seconds. ';
    if (g <= 4) out.innerHTML = t + 'You hold your speed well, so go get more of it. Start with <a href="top-speed.html">top speed</a>.';
    else if (g >= 5) out.innerHTML = t + 'You have the speed. Now make it last. Start with <a href="last-100.html">the last 100</a>.';
    else out.innerHTML = t + 'You are right in the middle. Work on <a href="top-speed.html">top speed</a> and <a href="last-100.html">the last 100</a>.';
  }
  a.addEventListener('input', run); b.addEventListener('input', run);
})();
</script>'''


def wrap(h1, answer, body, src, name):
    s = ''.join(f'<li><a href="{S[k][1]}">{H.escape(S[k][0])}</a></li>' for k in src)
    more = ('' if name == 'training.html' else '<a href="training.html">What to work on</a>') + ''.join(f'<a href="{u}">{t[0]}</a>' for u, t in T.items() if u != name)
    return f'''{{TOOL_CSS}}
{CSS}  <main id="main" class="tool found">
    <div class="wrap">
      <h1>{h1}</h1>
      <p class="ans">{answer}</p>
{body}
      {F.SAFE}
{{CTA}}
      <h2>Where this comes from</h2>
      <p class="src">The numbers and study results come from these. Exercise picks and cues are common coaching advice.</p>
      <ul class="src">{s}</ul>
      <p class="src">Updated {UP}. By RunBud, a track and field training app.</p>
      <nav class="more" aria-label="More to work on">{more}</nav>
    </div>
  </main>
'''


def pages():
    """name -> (title, description, html, cta tag, cta title, cta body, script)"""
    out = {}
    cards = ''.join(f'<li><a href="{u}"><b>{T[u][0]}</b>{line}</a></li>' for u, line in PICK)
    body = f'''{GAP}      <h2>Or pick what sounds like you</h2>
      <ul class="pick">{cards}</ul>
      <p style="margin-top:1.4rem">Want your event instead? Read <a href="get-faster-100m.html">100m</a>, <a href="get-faster-200m.html">200m</a> or <a href="get-faster-400m.html">400m</a>.</p>
'''
    out['training.html'] = (HUB[1], HUB[2], wrap(HUB[3], 'Find what\'s slowing you down, then work on it in practice and outside of it. Each page is short and links to its sources.', body, ('rule400', 'speed400', 'sprint'), 'training.html'),
        'site-training', 'Work on it, then check it', 'Log your training and your times in RunBud for free, and see what\'s changing.', GAP_JS)
    for n, (short, title, desc, h1, ans, why, inn, outp, note, src, ct, ch, cb) in T.items():
        li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
        body = f'''      {why}
      <div class="two">
        <section class="side"><h2>In practice</h2><ul>{li(inn)}</ul></section>
        <section class="side"><h2>Outside practice</h2><ul>{li(outp)}</ul></section>
      </div>
      {note}'''
        out[n] = (title, desc, wrap(h1, ans, body, src, n), ct, ch, cb, '')
    return out
