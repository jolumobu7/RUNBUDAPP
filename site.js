/* RunBud site script: theme switch and optional app screenshots. */

(function () {
  var root = document.documentElement;
  var KEY = "runbud-theme";

  function setTheme(theme) {
    root.setAttribute("data-theme", theme);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", theme === "light" ? "#f2f2f7" : "#000000");
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      var next = theme === "light" ? "dark" : "light";
      btn.setAttribute("aria-label", "Switch to " + next + " theme");
      btn.setAttribute("title", "Switch to " + next + " theme");
    }
  }

  var current = root.getAttribute("data-theme") === "light" ? "light" : "dark";
  setTheme(current);

  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var button = document.getElementById("theme-toggle");
  if (button) {
    button.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      /* New theme spreads out from the button as a circle (browsers with View Transitions only). */
      if (document.startViewTransition && !still) {
        var r = button.getBoundingClientRect();
        root.style.setProperty("--wipe-x", r.left + r.width / 2 + "px");
        root.style.setProperty("--wipe-y", r.top + r.height / 2 + "px");
        document.startViewTransition(function () { setTheme(next); });
      } else setTheme(next);
      try {
        localStorage.setItem(KEY, next);
      } catch (e) {}
    });
  }

  /* Show the screenshots section only if at least one screen image loads. */
  var shots = document.getElementById("screens");
  if (shots) {
    var figures = shots.querySelectorAll("figure");
    figures.forEach(function (fig) {
      var img = fig.querySelector("img");
      if (!img) return;
      function show() {
        fig.hidden = false;
        shots.hidden = false;
      }
      function hide() {
        fig.hidden = true;
      }
      if (img.complete) {
        if (img.naturalWidth > 0) show();
        else hide();
      } else {
        img.addEventListener("load", show);
        img.addEventListener("error", hide);
      }
    });
  }
})();

/* Social links: fill in a URL to show it in every page's footer.
   Empty ones are hidden; if all are empty the Follow column is hidden. */
(function () {
  var SOCIALS = [
    ["Instagram", ""],
    ["TikTok", ""],
    ["YouTube", ""],
    ["LinkedIn", ""],
    ["X", ""],
    ["Facebook", ""]
  ];
  var boxes = document.querySelectorAll("[data-socials]");
  var any = false;
  boxes.forEach(function (box) {
    SOCIALS.forEach(function (s) {
      if (!s[1]) return;
      any = true;
      var a = document.createElement("a");
      a.href = s[1];
      a.textContent = s[0];
      a.rel = "me noopener";
      a.target = "_blank";
      box.appendChild(a);
    });
  });
  if (!any) {
    document.querySelectorAll("[data-follow]").forEach(function (col) { col.hidden = true; });
  }
})();

/* Phone menu: open/close, close on link tap, Escape or tapping outside. */
(function () {
  var btn = document.getElementById("menu-btn");
  var links = document.getElementById("nav-links");
  if (!btn || !links) return;
  function set(open) {
    links.classList.toggle("is-open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  }
  btn.addEventListener("click", function () { set(btn.getAttribute("aria-expanded") !== "true"); });
  links.addEventListener("click", function (e) { if (e.target.closest("a")) set(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && btn.getAttribute("aria-expanded") === "true") { set(false); btn.focus(); }
  });
  document.addEventListener("click", function (e) {
    if (btn.getAttribute("aria-expanded") === "true" && !links.contains(e.target) && !btn.contains(e.target)) set(false);
  });
})();

/* Sections below the fold fade in as they scroll into view. */
(function () {
  if (!("IntersectionObserver" in window)) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var items = document.querySelectorAll(".reveal");
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.remove("pending"); io.unobserve(e.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  items.forEach(function (el) {
    if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add("pending"); io.observe(el); }
  });
})();

/* Stat numbers roll into place like an odometer when they scroll into view (screen readers get the plain text). */
(function () {
  if (!("IntersectionObserver" in window)) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var els = document.querySelectorAll(".tile-stat dd:not(.t-note)");
  els.forEach(function (el) {
    var text = el.textContent;
    if (!/^[\d:.]+$/.test(text.trim())) return; /* plain times only, e.g. 47.92 or 16:26 */
    el.setAttribute("aria-label", text);
    el.textContent = "";
    for (var i = 0; i < text.length; i++) {
      var c = text[i];
      if (/\d/.test(c)) {
        var col = document.createElement("span"); col.className = "odo"; col.setAttribute("aria-hidden", "true");
        var reel = document.createElement("span"); reel.className = "odo-reel"; reel.dataset.d = c;
        reel.textContent = "0123456789".split("").join("\n");
        col.appendChild(reel); el.appendChild(col);
      } else {
        var s = document.createElement("span"); s.setAttribute("aria-hidden", "true"); s.textContent = c; el.appendChild(s);
      }
    }
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.querySelectorAll(".odo-reel").forEach(function (reel, i) {
        reel.style.transitionDelay = i * 60 + "ms";
        reel.style.transform = "translateY(-" + reel.dataset.d + "em)";
      });
      io.unobserve(e.target);
    });
  }, { threshold: 0.4 });
  els.forEach(function (el) { io.observe(el); });
})();

/* RunBuddies counter: the number of RunBud accounts, from a small public
   function that returns only that number. Hidden until a number arrives, and on
   any error. Refreshes every 2 minutes while the page is open. The globe beside
   it is decoration: it shows land, never where anyone is. */
(function () {
  var box = document.querySelector("[data-runbuddies]");
  if (!box || !window.fetch) return;
  var out = box.querySelector("[data-runbuddies-count]");
  var word = box.querySelector("[data-runbuddies-word]");
  var started = false;
  function load() {
    fetch("https://us-central1-runbud-26fe3.cloudfunctions.net/runBuddies", { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        var n = d && Number(d.accounts);
        if (!n || n < 1) return;
        out.textContent = n.toLocaleString();
        word.textContent = n === 1 ? "RunBuddy" : "RunBuddies";
        box.hidden = false;
        if (!started) { started = true; globe(box.querySelector("canvas")); }
      })
      .catch(function () {});
  }
  load();
  setInterval(function () { if (!document.hidden) load(); }, 120000);

  // Land on an even grid, one row every 5 degrees from 55 S to 80 N, as hex bits.
  var LAND = "00080000000 000400000000 0001000000004 0000c000000002 0000300000000c0 00001c0030001f80 00000f001e8007f00 000007c00fa000fc0 00000fe007e8001800 00000ff003e0000000 00000ff803f0000980 00000fc003f800a000 000007c037fc019000 000006007ffc008000 00006000fff8632000 00031001ffb8cc000 00060003ffe7fe000 000f0007fefff000 003f800e1fffb00 007f0030effe00 00ff806f7ff80 01fc01ffff80 03ec05fff20 2fb017ffa ff94fffc 79627f0 0b0a0 1c00".split(" ");
  function globe(cv) {
    var ctx = cv.getContext("2d");
    if (!ctx) return;
    var pts = [], D = Math.PI / 180;
    LAND.forEach(function (hex, row) {
      var lat = (-55 + row * 5) * D, n = Math.max(6, Math.round(72 * Math.cos(lat)));
      for (var i = 0; i < n; i++) {
        if (parseInt(hex[i >> 2], 16) & (8 >> (i & 3))) pts.push([Math.sin(lat), Math.cos(lat), (-180 + 360 * (i + 0.5) / n) * D]);
      }
    });
    var tilt = 18 * D, st = Math.sin(tilt), ct = Math.cos(tilt), c = cv.width / 2, R = c * 0.97;
    function draw(spin) {
      ctx.clearRect(0, 0, cv.width, cv.height);
      ctx.fillStyle = getComputedStyle(box).getPropertyValue("--track").trim() || "#007aff";
      ctx.globalAlpha = 0.13;
      ctx.beginPath(); ctx.arc(c, c, R, 0, 7); ctx.fill();
      pts.forEach(function (p) {
        var l = p[2] + spin, x = p[1] * Math.sin(l), z0 = p[1] * Math.cos(l);
        var y = p[0] * ct - z0 * st, z = p[0] * st + z0 * ct;
        if (z < 0.04) return;
        ctx.globalAlpha = 0.35 + 0.65 * z;
        ctx.beginPath(); ctx.arc(c + R * x, c - R * y, 1.5 + 2.1 * z, 0, 7); ctx.fill();
      });
    }
    var START = 80 * D, still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");
    var seen = true, last = 0;
    draw(START);
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[e.length - 1].isIntersecting; }).observe(cv);
    (function tick(t) {
      // About 30 frames a second, one turn every 40 seconds, and only while it can be seen.
      if (t - last > 32 && seen) { last = t; draw(START + (still && still.matches ? 0 : t / 40000 * 2 * Math.PI)); }
      requestAnimationFrame(tick);
    })(0);
  }
})();
