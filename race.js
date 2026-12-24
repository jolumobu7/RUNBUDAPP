/* Race the founder: one lap, two lanes, your 400 against a real 47.92. */
(() => {
  const root = document.getElementById('race');
  if (!root) return;
  const REF = 47.92, HALF = 84.39 / 2, NS = 'http://www.w3.org/2000/svg';
  const $ = (s) => root.querySelector(s);
  const svg = $('.race-track'), form = $('form'), input = $('#race-time'), err = $('#race-err');
  const clock = $('.race-clock'), out = $('.race-out'), go = $('.race-go');
  const r = (lane) => 38 + 3 * lane;
  const len = (lane) => 4 * HALF + 2 * Math.PI * r(lane);
  // Distance s runs counterclockwise from the finish line, all the way round to it again.
  const point = (R, s) => {
    const arc = Math.PI * R, straight = 2 * HALF;
    if (s < arc) return [HALF + R * Math.sin(s / R), R * Math.cos(s / R)];
    s -= arc;
    if (s < straight) return [HALF - s, -R];
    s -= straight;
    if (s < arc) return [-HALF - R * Math.sin(s / R), -R * Math.cos(s / R)];
    return [Math.min(HALF, -HALF + s - arc), R];
  };
  const loop = (R) => `M${HALF} ${R}A${R} ${R} 0 0 0 ${HALF} ${-R}H${-HALF}A${R} ${R} 0 0 0 ${-HALF} ${R}Z`;
  const add = (tag, attrs, cls) => {
    const el = document.createElementNS(NS, tag);
    for (const k in attrs) el.setAttribute(k, attrs[k]);
    if (cls) el.setAttribute('class', cls);
    svg.append(el);
    return el;
  };
  for (let i = 0; i < 6; i++) add('path', { d: loop(r(i)) }, 'rt-lane');
  for (let i = 0; i <= 6; i++) add('path', { d: loop(36.5 + 3 * i) }, 'rt-line');
  add('line', { x1: HALF, x2: HALF, y1: 36.5, y2: 54.5 }, 'rt-finish');
  const runners = [{ lane: 2, cls: 'rt-ref' }, { lane: 3, cls: 'rt-you' }].map(({ lane, cls }) => {
    const R = r(lane), from = len(lane) - 400;
    const [sx, sy] = point(R, from), [bx, by] = point(R, from + 0.1);
    const a = Math.atan2(by - sy, bx - sx) + Math.PI / 2;
    add('line', { x1: sx - 1.5 * Math.cos(a), y1: sy - 1.5 * Math.sin(a), x2: sx + 1.5 * Math.cos(a), y2: sy + 1.5 * Math.sin(a) }, 'rt-start');
    return { R, from, trail: add('path', { d: loop(R) }, 'rt-trail ' + cls), dot: add('circle', { r: 2.3 }, 'rt-dot ' + cls) };
  });
  const place = (i, metres) => {
    const { R, from, trail, dot } = runners[i], d = Math.max(0, Math.min(400, metres));
    const [x, y] = point(R, from + d);
    dot.setAttribute('cx', x); dot.setAttribute('cy', y);
    trail.setAttribute('stroke-dasharray', `0 ${from} ${d} 2000`);
  };
  // Where the second runner was when the first one finished.
  const flag = add('line', {}, 'rt-flag');
  const mark = (t) => {
    const i = t < REF ? 0 : 1, { R, from } = runners[i], s = from + 400 * Math.min(t, REF) / Math.max(t, REF);
    const [x, y] = point(R, s);
    const [nx, ny] = point(R, s - 0.1), a = Math.atan2(y - ny, x - nx) + Math.PI / 2;
    const w = 1.5;
    for (const [k, v] of Object.entries({ x1: x - w * Math.cos(a), y1: y - w * Math.sin(a), x2: x + w * Math.cos(a), y2: y + w * Math.sin(a) })) flag.setAttribute(k, v);
    flag.style.display = '';
  };
  place(0, 0); place(1, 0);

  const show = (t) => t < 60 ? t.toFixed(2) : `${Math.floor(t / 60)}:${(t % 60).toFixed(2).padStart(5, '0')}`;
  const parse = (v) => {
    const m = v.trim().replace(',', '.').match(/^(?:(\d):)?(\d{1,3}(?:\.\d{1,2})?)$/);
    return m ? (Number(m[1] || 0) * 60 + Number(m[2])) : NaN;
  };
  const marks = [120, 110, 100, 90, 80, 75, 70, 65, 60, 58, 56, 54, 52, 51, 50, 49, 48, 47, 46, 45, 44];
  const result = (t) => {
    const gap = Math.abs(t - REF);
    const metres = Math.round(400 - 400 * Math.min(t, REF) / Math.max(t, REF));
    const m = metres < 1 ? 'less than a metre' : `about ${metres} m`;
    const next = marks.find((x) => x < t);
    const target = next ? `Next target: under ${next < 60 ? next : show(next).replace('.00', '')}. That's ${(next / 4).toFixed(1)} per 100 m.` : '';
    if (gap < 0.005) return { head: 'Dead heat.', sub: 'Same time, to the hundredth.', target };
    const goal = next && (next < 60 ? next : show(next).replace('.00', ''));
    if (gap > 12) return { head: `Next up: under ${goal}.`, sub: `That's ${(next / 4).toFixed(1)} per 100 m.`, target: `${gap.toFixed(2)} s from 47.92 today.` };
    if (t < REF) return { head: `You're ${gap.toFixed(2)} s ahead.`, sub: `You cross first, ${m} clear.`, target };
    return { head: `${gap.toFixed(2)} s to close.`, sub: `That's ${m} at the line.`, target };
  };

  let frame = 0, last = 0;
  const finish = (t) => {
    const res = result(t);
    last = t;
    mark(t);
    place(0, 400); place(1, 400);
    clock.textContent = show(t);
    $('.race-head').textContent = res.head;
    $('.race-sub').textContent = res.sub;
    $('.race-target').textContent = res.target;
    $('.race-paces').href = `pace-calculator.html?ev=400&t=${show(t)}`;
    out.hidden = false;
    go.textContent = 'Race again';
  };
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const t = parse(input.value);
    if (!(t >= 43 && t <= 130)) {
      err.textContent = 'Type a 400 m time like 58.4 or 1:04.2.';
      input.setAttribute('aria-invalid', 'true');
      input.focus();
      return;
    }
    err.textContent = '';
    input.removeAttribute('aria-invalid');
    cancelAnimationFrame(frame);
    out.hidden = true;
    flag.style.display = 'none';
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return finish(t);
    input.blur();
    if (innerWidth <= 860) svg.scrollIntoView({ block: 'center', behavior: 'smooth' });
    const total = Math.max(t, REF), speed = Math.max(6, total / 12);
    let begin;
    const step = (now) => {
      begin ??= now;
      const race = (now - begin) / 1000 * speed;
      if (race >= total) return finish(t);
      place(0, 400 * race / REF); place(1, 400 * race / t);
      clock.textContent = show(race);
      frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
  });

  // The share picture is drawn on the phone. Nothing is sent to RunBud.
  $('.race-share').addEventListener('click', async () => {
    const photo = new Image();
    photo.src = 'img/looks/track-phone.webp';
    await Promise.all([photo.decode().catch(() => 0), document.fonts.load('80px "RB Night"').catch(() => 0)]);
    const c = document.createElement('canvas'), x = c.getContext('2d');
    c.width = 1080; c.height = 1350;
    x.fillStyle = '#071a38'; x.fillRect(0, 0, 1080, 1350);
    if (photo.width) { const h = 1080 * photo.height / photo.width; x.drawImage(photo, 0, 0, 1080, h); }
    const g = x.createLinearGradient(0, 0, 0, 1350);
    g.addColorStop(0, 'rgba(0,0,0,.35)'); g.addColorStop(.55, 'rgba(0,0,0,.72)'); g.addColorStop(1, '#000');
    x.fillStyle = g; x.fillRect(0, 0, 1080, 1350);
    const text = (s, y, size, color = '#fff', font = '"RB Night"') => {
      x.fillStyle = color; x.font = `${size}px ${font}, Arial, sans-serif`;
      while (x.measureText(s).width > 920) x.font = `${size -= 4}px ${font}, Arial, sans-serif`;
      x.fillText(s, 80, y);
    };
    const res = result(last), body = '"RB Inter"';
    text('My 400 m', 520, 48, '#a9c4ea', body);
    text(show(last), 720, 230);
    text('Against 47.92', 830, 48, '#a9c4ea', body);
    text(res.head, 950, 84);
    text('Can you beat it?', 1170, 60);
    text('Race at myrunbud.com', 1250, 44, '#a9c4ea', body);
    const blob = await new Promise((ok) => c.toBlob(ok, 'image/png'));
    const file = new File([blob], 'my-400.png', { type: 'image/png' });
    if (navigator.canShare?.({ files: [file] })) return navigator.share({ files: [file] }).catch(() => {});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = file.name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  });
})();
