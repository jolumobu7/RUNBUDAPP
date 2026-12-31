"""Help pages, checked against version 2.3: help.html and one page per topic.

Each topic is (file, title, one-line summary, [(anchor, heading, html), ...]).
Wording follows the labels in the app, so check the screens when they change.
"""

TEAM = 'Open <b>Team</b>, then your team'

TOPICS = [
    ('help-staff-roles.html', 'Staff roles and permissions',
     'Give each staff member a job, then choose what they can do on your team.', [
        ('add', 'Add someone to your staff', f'''
      <ol>
        <li>{TEAM}, then <b>Settings</b>. Head coaches see the staff code there.</li>
        <li>Send the code to your coach, trainer or other staff member. They enter it in <b>Join a team</b>.</li>
        <li>Their request shows up on your team. A head coach lets them in.</li>
      </ol>
      <p>Only share the staff code with staff. Athletes join with the athlete code.</p>'''),
        ('job', 'Give them a job', f'''
      <ol>
        <li>{TEAM}, and tap the staff member.</li>
        <li>Under <b>Job on this team</b>, pick the job that fits.</li>
        <li>Pick a title too, or type your own.</li>
      </ol>
      <p>Each job starts with its own switches on. Changing someone's job puts their switches back to that job's starting point.</p>
      <div class="help-table"><table>
        <thead><tr><th scope="col">Job</th><th scope="col">Can do from the start</th></tr></thead>
        <tbody>
          <tr><th scope="row">Coach, Strength coach</th><td>Everything on the list below</td></tr>
          <tr><th scope="row">Athletic trainer, Nutritionist, Mental performance</th><td>Team calendar, meetings, to-dos, announcements, health status</td></tr>
          <tr><th scope="row">Coordinator</th><td>Team calendar, meetings, to-dos, announcements, travel and forms</td></tr>
          <tr><th scope="row">Equipment manager</th><td>Meetings, to-dos, gear</td></tr>
          <tr><th scope="row">Academic advisor</th><td>Meetings, to-dos</td></tr>
          <tr><th scope="row">Team manager</th><td>Nothing until you turn it on</td></tr>
        </tbody>
      </table></div>'''),
        ('switches', 'Change what they can do', '''
      <p>On the same screen, use the switches under <b>What they can do</b>:</p>
      <ul>
        <li><b>Workouts:</b> post and schedule workouts</li>
        <li><b>Team calendar:</b> add practices, meets and travel</li>
        <li><b>Meetings:</b> call meetings and pick who's in them. This also lets them open office hours</li>
        <li><b>To-dos:</b> give to-dos to athletes and staff</li>
        <li><b>Announcements:</b> post announcements and schedule messages</li>
        <li><b>Health status:</b> set Full go, Limited or Out</li>
        <li><b>Gear:</b> hand out and track equipment</li>
        <li><b>Travel and forms:</b> itineraries, rooming and forms</li>
        <li><b>Roster:</b> approve people joining. This works for coaches only</li>
      </ul>'''),
        ('head', 'Head-coach powers', '''
      <p>Whoever made the team is a head coach. Turn on <b>Head-coach powers</b> for another coach and they can do everything on the team: change jobs and switches, remove people, see the staff code and link a school. Only give it to coaches you'd trust with the whole team.</p>'''),
        ('private', 'What staff can see', '''
      <p>Coordinators, equipment managers, academic advisors and team managers never see training, check-ins or health data, whatever their switches say. For coaches, trainers, nutritionists and mental performance staff, each athlete chooses what to share.</p>'''),
     ]),
    ('help-meetings.html', 'Meetings',
     'Call a meeting, pick exactly who is in it, and see who is coming.', [
        ('call', 'Call a meeting', f'''
      <p>You need the Meetings switch. A head coach can turn it on for you.</p>
      <ol>
        <li>{TEAM}, then <b>Meetings</b>, and tap <b>Call a meeting</b>.</li>
        <li>Say what it's about, then set the day, start time and length.</li>
        <li>Meeting every week? Set <b>Repeat weekly</b>, up to 20 weeks. Each week is saved as its own meeting, so you can change or cancel one without touching the rest.</li>
        <li>Add a place, a video link or both. Links must start with https. There are shortcuts for apps like Zoom, Google Meet and FaceTime.</li>
        <li>Invite all athletes, all staff, a group, or people one by one.</li>
      </ol>
      <p>Not sure when everyone's free? <a href="help-find-a-time.html">Find a time that works</a>.</p>'''),
        ('see', 'Who can see it', '''
      <p>The people you invite, and head coaches. If your team is linked to a school, its administrators can see it too. Nobody else on the team sees the meeting.</p>
      <p>On a high school team, a one-on-one with an athlete needs a second adult, so the app asks you to add one.</p>'''),
        ('answer', 'Answer an invite', '''
      <p>Open the meeting and tap <b>Going</b>, <b>Maybe</b> or <b>Can't make it</b>. The organizer and head coaches see the answers.</p>'''),
        ('checkin', 'Check people in', '''
      <p>Turn on <b>Check-in</b> when you set up the meeting. People then tap <b>I'm here</b>, from 15 minutes before it starts until 30 minutes after it ends. You see who came.</p>'''),
        ('change', 'Change or cancel it', '''
      <p>Open the meeting and tap <b>Edit meeting</b>. You can add notes there afterward. Cancelling takes it off everyone's list.</p>'''),
     ]),
    ('help-find-a-time.html', 'Find a time',
     'Let RunBud suggest meeting times when the fewest people are busy.', [
        ('use', 'Find a time for a meeting', f'''
      <ol>
        <li>{TEAM}, then <b>Meetings</b>, and tap <b>Call a meeting</b>.</li>
        <li>Set how long it lasts and invite at least one person.</li>
        <li>Tap <b>Find a time that works</b>.</li>
        <li>Tap one of the times to use it. Each one says <b>all free</b> or how many people are busy.</li>
      </ol>
      <p>You get up to five ideas from the next seven days, between 7 AM and 9 PM. Times with the fewest people busy come first.</p>'''),
        ('knows', 'How it knows who is busy', '''
      <p>It checks the team calendar, the meetings you can see, exams and appointments people added, class schedules and synced calendars. It can only use what people have added. Someone who hasn't added anything can show as free when they aren't.</p>'''),
        ('add', 'Add your own busy times', f'''
      <ul>
        <li><b>Classes:</b> {TEAM}, then <b>Meetings</b>, then <b>Your class schedule</b></li>
        <li><b>Your phone's calendar:</b> on the same screen, tap <b>Calendar sync</b></li>
        <li><b>Exams and appointments:</b> {TEAM}, then <b>Away</b></li>
      </ul>'''),
        ('private', 'What others can see', '''
      <p>From your phone's calendar, RunBud shares only the times you're busy, never what the event is. Those times can be read by you and by staff who can call meetings.</p>'''),
     ]),
    ('help-office-hours.html', 'Office hours',
     'Staff open times each week, and athletes book one.', [
        ('open', 'Open your office hours', f'''
      <p>For staff with the Meetings switch.</p>
      <ol>
        <li>{TEAM}, then <b>Hours</b>.</li>
        <li>Add the days and times you're open each week.</li>
        <li>Pick how long each visit is, from 10 to 60 minutes.</li>
        <li>Add where to find you, a video link or a note, then tap <b>Save</b>.</li>
      </ol>
      <p>You can change your visit length or start times later. Times that overlap a booking are no longer offered. Everyone needs version 2.3 or newer for that, so ask your team to update.</p>'''),
        ('book', 'Book a time', f'''
      <ol>
        <li>{TEAM}, then <b>Hours</b>, and tap the person you want to see.</li>
        <li>Pick a day and a time in the next two weeks. It has to be at least 15 minutes away.</li>
        <li>Add what it's about if you like, then tap <b>Book</b>.</li>
      </ol>
      <p>Athletes on high school teams can't book office hours held over video.</p>'''),
        ('cancel', 'Cancel a booking', '''
      <p>Tap the booking on the same screen. The person who booked, the staff member and head coaches can cancel it.</p>
      <p>To stop taking bookings, staff can tap <b>Turn off</b>. Times already booked stay booked.</p>'''),
        ('private', 'Who can see a booking', '''
      <p>The two people in it, head coaches and the athlete's linked parents. The rest of the team only sees that the time is taken.</p>'''),
     ]),
    ('help-to-dos.html', 'To-dos',
     'Give athletes and staff something to do, and see who has finished.', [
        ('give', 'Give a to-do', f'''
      <p>You need the To-dos switch. A head coach can turn it on for you.</p>
      <ol>
        <li>{TEAM}, then <b>To-dos</b>, and tap <b>Give a to-do</b>.</li>
        <li>Write what needs doing.</li>
        <li>Choose once, every day or every week. For a one-time to-do, you can set when it's due.</li>
        <li>Pick all athletes, all staff, a group or certain people, then tap <b>Give it</b>.</li>
      </ol>'''),
        ('done', 'Tick one off', '''
      <p>Tap the box next to it in <b>To-dos</b>, or on the <a href="help-widgets.html">To-dos widget</a>. Everyone ticks off their own. A daily to-do comes back each morning, and a weekly one comes back on Monday.</p>'''),
        ('track', 'See who is finished', '''
      <p>Under <b>Given by you</b>, each to-do shows how many people are done and who's left. <b>Delete</b> takes it off everyone's list.</p>'''),
        ('remind', 'Reminders', '''
      <p>If you allow notifications, your phone reminds you at 8 AM on the day a to-do is due, and 15 minutes before meetings and office hours. You can turn these off in <b>Profile</b>, under <b>Reminders</b>.</p>'''),
     ]),
    ('help-widgets.html', 'Widgets',
     'See your day from your Home Screen, without opening the app.', [
        ('iphone', 'Add one on iPhone', '''
      <ol>
        <li>Open RunBud once and sign in.</li>
        <li>Touch and hold an empty part of your Home Screen, tap <b>Edit</b>, then <b>Add Widget</b>.</li>
        <li>Search for RunBud, swipe to the one you want and add it.</li>
      </ol>
      <p>For the Lock Screen, touch and hold it, tap <b>Customize</b>, then tap the area by the clock.</p>'''),
        ('android', 'Add one on Android', '''
      <p>The Android app is still in testing. If you have it, touch and hold an empty part of your Home screen, tap <b>Widgets</b>, find RunBud and drag one out. The steps can differ a little between phones. The web app at myrunbud.com/app works on any Android phone, but it doesn't have widgets.</p>'''),
        ('list', 'Which widgets there are', '''
      <div class="help-table"><table>
        <thead><tr><th scope="col">Widget</th><th scope="col">What it shows</th></tr></thead>
        <tbody>
          <tr><th scope="row">Water</th><td>Today's water. Log a bottle with one tap</td></tr>
          <tr><th scope="row">Today's workout</th><td>What's planned, and whether it's done</td></tr>
          <tr><th scope="row">Next up</th><td>Your next practices, meetings and office hours</td></tr>
          <tr><th scope="row">To-dos</th><td>To-dos that are due. Tick them off right there</td></tr>
          <tr><th scope="row">Check-in</th><td>Today's readiness, or a tap to check in</td></tr>
          <tr><th scope="row">Meet countdown</th><td>Days to your next A meet, and your events</td></tr>
          <tr><th scope="row">Staff day</th><td>For staff: today's meetings, office hours and to-dos</td></tr>
          <tr><th scope="row">Team check-in</th><td>For coaches and trainers: who checked in, who's out or limited</td></tr>
          <tr><th scope="row">Gear</th><td>For equipment staff: open requests and late returns</td></tr>
        </tbody>
      </table></div>'''),
        ('stuck', "If a widget looks out of date", '''
      <p>Open RunBud for a moment while you're online, and the widget catches up. If it still looks wrong, remove it and add it again.</p>'''),
     ]),
]

CSS = '''
      <style>
        .help-table { overflow-x: auto; margin: 0 0 1rem; }
        .help-table table { width: 100%; border-collapse: collapse; }
        .help-table th, .help-table td { text-align: left; vertical-align: top; padding: .7rem .9rem .7rem 0; border-bottom: 1px solid var(--line); }
        .help-table tbody th { font-weight: 600; width: 42%; }
        .policy .help-list { list-style: none; padding: 0; max-width: none; }
        .policy .help-list li { margin: 0; border-bottom: 1px solid var(--line); }
        .help-list a { display: block; padding: 1.1rem 0; text-decoration: none; color: inherit; }
        .help-list b { display: block; font-size: 1.25rem; text-decoration: underline; text-underline-offset: .2em; text-decoration-thickness: 1px; }
        .help-list a:hover b { text-decoration-thickness: 2px; }
        .help-list a:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }
      </style>'''


def _wrap(inner):
    return f'''  <main id="main" class="policy">
    <div class="wrap">{CSS}
{inner}
    </div>
  </main>

'''


def topic_body(topic):
    file, title, lead, parts = topic
    toc = ''.join(f'<li><a href="#{a}">{h}</a></li>' for a, h, _ in parts)
    text = '\n'.join(f'      <h2 id="{a}">{h}</h2>{body}' for a, h, body in parts)
    others = ''.join(f'<li><a href="{f}">{t}</a></li>' for f, t, _, _ in TOPICS if f != file)
    return _wrap(f'''      <p><a href="help.html">All help</a></p>
      <h1>{title}</h1>
      <p class="lede">{lead}</p>
      <ul class="toc">{toc}</ul>
{text}
      <h2 id="more">More help</h2>
      <ul>{others}</ul>
      <p>Still stuck? Email <a href="mailto:support@myrunbud.com">support@myrunbud.com</a>.</p>''')


def hub_body():
    items = ''.join(f'<li><a href="{f}"><b>{t}</b>{lead}</a></li>' for f, t, lead, _ in TOPICS)
    return _wrap(f'''      <h1>Help</h1>
      <p class="lede">How to use the team tools and widgets in RunBud. Don't see something? Update the app first.</p>
      <p>Need a person? <a href="support.html">Contact support</a>.</p>
      <h2 id="topics">Pick a topic</h2>
      <ul class="help-list">{items}</ul>''')
