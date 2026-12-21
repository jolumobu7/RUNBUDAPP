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
   any error. Refreshes every 2 minutes while the page is open. */
(function () {
  var box = document.querySelector("[data-runbuddies]");
  if (!box || !window.fetch) return;
  var out = box.querySelector("[data-runbuddies-count]");
  var word = box.querySelector("[data-runbuddies-word]");
  var URL = "https://us-central1-runbud-26fe3.cloudfunctions.net/runBuddies";
  function load() {
    fetch(URL, { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        var n = d && Number(d.accounts);
        if (!n || n < 1) return;
        out.textContent = n.toLocaleString();
        if (word) word.textContent = n === 1 ? "RunBuddy" : "RunBuddies";
        box.hidden = false;
      })
      .catch(function () {});
  }
  load();
  setInterval(function () { if (!document.hidden) load(); }, 120000);
})();
