/* Queryous Minds game layer.
   Everything lives in this browser's localStorage. No login, no server.
   XP:   step ticked 10 · side quest 25 · quiz answered right 20 · week completed 50
   Streak: weeks in a row (Mon to Sun, IST) with at least one thing done. */
(function () {
  "use strict";
  var KEY = "qm-pbi-progress-v1";
  var XP = { step: 10, side: 25, quiz: 20, lesson: 50 };
  var LEVELS = [
    [0, "Data Newbie", "🐣"],
    [100, "Chart Cadet", "📊"],
    [250, "Slicer Scout", "🔪"],
    [500, "Measure Maker", "🧮"],
    [900, "DAX Wizard", "🧙"],
    [1400, "Dashboard Legend", "👑"],
  ];

  // ---------- storage ----------
  function load() {
    try {
      var s = JSON.parse(localStorage.getItem(KEY));
      if (s && typeof s === "object") return fill(s);
    } catch (e) {}
    return fill({});
  }
  function fill(s) {
    s.steps = s.steps || {};
    s.quizzes = s.quizzes || {};
    s.lessons = s.lessons || {};
    s.days = s.days || [];
    return s;
  }
  function save(s) {
    try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {}
  }
  var state = load();

  // ---------- dates (IST) ----------
  function istNow() { return new Date(Date.now() + 330 * 60000); }
  function ymd(d) { return d.toISOString().slice(0, 10); }
  function today() { return ymd(istNow()); }
  function weekKey(dayStr) {
    var d = new Date(dayStr + "T00:00:00Z");
    var dow = (d.getUTCDay() + 6) % 7; // Mon = 0
    d.setUTCDate(d.getUTCDate() - dow);
    return ymd(d);
  }
  function shiftWeek(wk, n) {
    var d = new Date(wk + "T00:00:00Z");
    d.setUTCDate(d.getUTCDate() + 7 * n);
    return ymd(d);
  }
  function logActivity() {
    var t = today();
    if (state.days.indexOf(t) === -1) state.days.push(t);
  }

  // ---------- scoring ----------
  function xp() {
    var total = 0;
    Object.keys(state.steps).forEach(function (k) {
      if (state.steps[k]) total += k.indexOf("-side") > -1 ? XP.side : XP.step;
    });
    Object.keys(state.quizzes).forEach(function (k) { if (state.quizzes[k]) total += XP.quiz; });
    Object.keys(state.lessons).forEach(function (k) { if (state.lessons[k]) total += XP.lesson; });
    return total;
  }
  function level(x) {
    var cur = LEVELS[0], next = null;
    for (var i = 0; i < LEVELS.length; i++) {
      if (x >= LEVELS[i][0]) { cur = LEVELS[i]; next = LEVELS[i + 1] || null; }
    }
    return { name: cur[1], icon: cur[2], floor: cur[0], next: next };
  }
  function streak() {
    var weeks = {};
    state.days.forEach(function (d) { weeks[weekKey(d)] = true; });
    var thisWk = weekKey(today());
    var activeThisWeek = !!weeks[thisWk];
    var cur = activeThisWeek ? thisWk : shiftWeek(thisWk, -1);
    var n = 0;
    while (weeks[cur]) { n++; cur = shiftWeek(cur, -1); }
    return { weeks: n, safe: activeThisWeek };
  }
  function lessonsDone() {
    var list = window.QM_LESSONS || [];
    return list.filter(function (l) { return state.lessons[l.id]; }).length;
  }
  function counts() {
    var steps = 0, sides = 0, quizzes = 0;
    Object.keys(state.steps).forEach(function (k) {
      if (state.steps[k]) { if (k.indexOf("-side") > -1) sides++; else steps++; }
    });
    Object.keys(state.quizzes).forEach(function (k) { if (state.quizzes[k]) quizzes++; });
    return { steps: steps, sides: sides, quizzes: quizzes };
  }
  function badges() {
    var c = counts(), s = streak(), done = lessonsDone(), x = xp();
    return [
      { icon: "👣", name: "First click", tip: "Tick your first step", got: c.steps >= 1 },
      { icon: "🧠", name: "Quiz whiz", tip: "Get 3 quiz questions right", got: c.quizzes >= 3 },
      { icon: "🏁", name: "Finisher", tip: "Complete a whole week", got: done >= 1 },
      { icon: "🗺️", name: "Side quester", tip: "Do a bonus side quest", got: c.sides >= 1 },
      { icon: "🔥", name: "On fire", tip: "2-week streak", got: s.weeks >= 2 },
      { icon: "🌋", name: "Unstoppable", tip: "4-week streak", got: s.weeks >= 4 },
      { icon: "💯", name: "Century", tip: "Earn 100 XP", got: x >= 100 },
    ];
  }

  // ---------- fun ----------
  function confetti() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var colors = ["#F2C811", "#3a6ff0", "#1f9d63", "#e8590c", "#c2255c"];
    var box = document.createElement("div");
    box.className = "qm-confetti";
    for (var i = 0; i < 90; i++) {
      var p = document.createElement("i");
      p.style.left = Math.random() * 100 + "vw";
      p.style.background = colors[i % colors.length];
      p.style.animationDelay = Math.random() * 0.4 + "s";
      p.style.animationDuration = 1.6 + Math.random() * 1.2 + "s";
      p.style.transform = "rotate(" + Math.random() * 360 + "deg)";
      box.appendChild(p);
    }
    document.body.appendChild(box);
    setTimeout(function () { box.remove(); }, 3200);
  }
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "qm-toast";
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(function () { t.classList.add("qm-toast--out"); }, 1800);
    setTimeout(function () { t.remove(); }, 2400);
  }
  function award(points, label) {
    var before = level(xp() - points).name;
    var after = level(xp());
    toast("+" + points + " XP · " + label);
    if (after.name !== before) {
      setTimeout(function () { toast("Level up! " + after.icon + " " + after.name); confetti(); }, 900);
    }
  }

  // ---------- components ----------
  function initSteps(root) {
    root.querySelectorAll(".qm-step[data-id]").forEach(function (el) {
      if (el.querySelector(".qm-tick")) return;
      var side = el.classList.contains("qm-side");
      var id = el.getAttribute("data-id") + (side ? "-side" : "");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "qm-tick";
      function paint() {
        var on = !!state.steps[id];
        el.classList.toggle("qm-step--done", on);
        btn.setAttribute("aria-pressed", on ? "true" : "false");
        btn.innerHTML = on
          ? "✅ Done! <small>(tap to undo)</small>"
          : (side ? "🗺️ I did this side quest <small>+" + XP.side + " XP</small>"
                  : "⬜ I did this <small>+" + XP.step + " XP</small>");
      }
      btn.addEventListener("click", function () {
        state.steps[id] = !state.steps[id];
        if (state.steps[id]) { logActivity(); award(side ? XP.side : XP.step, side ? "side quest" : "step done"); }
        save(state); paint(); refreshAll();
      });
      el.appendChild(btn);
      paint();
    });
  }

  function initQuizzes(root) {
    root.querySelectorAll(".qm-quiz[data-id]").forEach(function (q) {
      if (q.dataset.ready) return;
      q.dataset.ready = "1";
      var id = q.getAttribute("data-id");
      var buttons = q.querySelectorAll("button");
      var explain = q.querySelector(".qm-explain");
      function reveal() {
        buttons.forEach(function (b) {
          if (b.hasAttribute("data-correct")) b.classList.add("qm-right");
          b.disabled = true;
        });
        if (explain) explain.hidden = false;
        q.classList.add("qm-quiz--solved");
      }
      if (explain) explain.hidden = true;
      buttons.forEach(function (b) {
        b.type = "button";
        b.addEventListener("click", function () {
          if (b.hasAttribute("data-correct")) {
            var first = !state.quizzes[id];
            state.quizzes[id] = true;
            logActivity(); save(state); reveal();
            if (first) award(XP.quiz, "correct answer");
            refreshAll();
          } else {
            b.classList.add("qm-wrong");
            b.disabled = true;
            toast("Nope 🙈 try another one");
          }
        });
      });
      if (state.quizzes[id]) reveal();
    });
  }

  function lessonStepIds(root) {
    return Array.prototype.map.call(
      root.querySelectorAll(".qm-step[data-id]:not(.qm-side)"),
      function (el) { return el.getAttribute("data-id"); });
  }

  function initLessonBars(root) {
    root.querySelectorAll(".qm-lesson-bar[data-lesson]").forEach(function (bar) {
      var ids = lessonStepIds(document);
      var done = ids.filter(function (i) { return state.steps[i]; }).length;
      var pct = ids.length ? Math.round((done / ids.length) * 100) : 0;
      var lid = bar.getAttribute("data-lesson");
      bar.innerHTML =
        '<div class="qm-bar-label"><span>Your progress this week</span><strong>' + done + " / " + ids.length +
        " steps" + (state.lessons[lid] ? " · 🏁 completed" : "") + "</strong></div>" +
        '<div class="qm-bar"><div class="qm-bar-fill" style="width:' + pct + '%"></div></div>';
    });
  }

  function initComplete(root) {
    root.querySelectorAll(".qm-complete[data-lesson]").forEach(function (box) {
      var id = box.getAttribute("data-lesson");
      function paint() {
        var on = !!state.lessons[id];
        box.innerHTML = on
          ? '<p class="qm-complete-msg">🏁 You finished this week. Absolute legend.</p>' +
            '<button type="button" class="qm-btn qm-btn--ghost">Undo</button>'
          : '<p class="qm-complete-msg">Posted your screenshot in Discord? Claim your finish line.</p>' +
            '<button type="button" class="qm-btn">🏁 Mark this week complete <small>+' + XP.lesson + " XP</small></button>";
        box.querySelector("button").addEventListener("click", function () {
          state.lessons[id] = !state.lessons[id];
          if (state.lessons[id]) { logActivity(); award(XP.lesson, "week complete"); confetti(); }
          save(state); paint(); refreshAll();
        });
      }
      paint();
    });
  }

  function initStatus(root) {
    root.querySelectorAll(".qm-status[data-lesson]").forEach(function (el) {
      var on = !!state.lessons[el.getAttribute("data-lesson")];
      el.textContent = on ? "🏁 Done" : "⏳ Not yet";
      el.classList.toggle("qm-status--done", on);
    });
  }

  function bragLine() {
    var x = xp(), l = level(x), s = streak(), total = (window.QM_LESSONS || []).length;
    return l.icon + " " + l.name + " · " + x + " XP · 🔥 " + s.weeks + "-week streak · " +
      lessonsDone() + "/" + total + " weeks done · Queryous Minds Power BI";
  }

  function initDashboard(root) {
    var el = root.querySelector("#qm-dashboard");
    if (!el) return;
    var x = xp(), l = level(x), s = streak();
    var total = (window.QM_LESSONS || []).length, done = lessonsDone();
    var lpct = total ? Math.round((done / total) * 100) : 0;
    var nextTxt, xpct;
    if (l.next) {
      xpct = Math.round(((x - l.floor) / (l.next[0] - l.floor)) * 100);
      nextTxt = (l.next[0] - x) + " XP to " + l.next[2] + " " + l.next[1];
    } else { xpct = 100; nextTxt = "Max level. Go touch grass. 🌱"; }
    var streakTxt = s.weeks === 0
      ? "No streak yet. Tick one step this week to light the fire."
      : (s.safe ? "Safe for this week. See you next Monday."
                : "Do one thing before Sunday night or the fire goes out! 🧯");
    var b = badges().map(function (bd) {
      return '<span class="qm-badge' + (bd.got ? " qm-badge--got" : "") + '" title="' + bd.tip + '">' +
        '<span class="qm-badge-icon">' + bd.icon + "</span>" + bd.name + "</span>";
    }).join("");
    el.innerHTML =
      '<div class="qm-dash-grid">' +
        '<div class="qm-tile"><div class="qm-tile-k">Level</div><div class="qm-tile-v">' + l.icon + " " + l.name + "</div>" +
          '<div class="qm-bar"><div class="qm-bar-fill" style="width:' + xpct + '%"></div></div>' +
          '<div class="qm-tile-s">' + x + " XP · " + nextTxt + "</div></div>" +
        '<div class="qm-tile"><div class="qm-tile-k">Streak</div><div class="qm-tile-v">🔥 ' + s.weeks +
          " week" + (s.weeks === 1 ? "" : "s") + '</div><div class="qm-tile-s">' + streakTxt + "</div></div>" +
        '<div class="qm-tile"><div class="qm-tile-k">Weeks completed</div><div class="qm-tile-v">🏁 ' + done + " / " + total + "</div>" +
          '<div class="qm-bar"><div class="qm-bar-fill" style="width:' + lpct + '%"></div></div>' +
          '<div class="qm-tile-s">' + (done === total && total ? "All caught up. Show-off." : "Old weeks count too. Catch up any time.") + "</div></div>" +
      "</div>" +
      '<div class="qm-badges">' + b + "</div>" +
      '<div class="qm-dash-actions">' +
        '<button type="button" class="qm-btn" data-act="brag">📋 Copy my brag line for Discord</button>' +
        '<button type="button" class="qm-btn qm-btn--ghost" data-act="reset">Reset my progress</button>' +
      "</div>";
    el.querySelector('[data-act="brag"]').addEventListener("click", function () {
      var line = bragLine();
      if (navigator.clipboard) {
        navigator.clipboard.writeText(line).then(function () { toast("Copied! Paste it in Discord 😎"); },
          function () { window.prompt("Copy this:", line); });
      } else { window.prompt("Copy this:", line); }
    });
    el.querySelector('[data-act="reset"]').addEventListener("click", function (e) {
      var btn = e.currentTarget;
      if (btn.dataset.armed) {
        state = fill({}); save(state); window.location.reload();
      } else {
        btn.dataset.armed = "1";
        btn.textContent = "Sure? Tap again to wipe everything";
        setTimeout(function () { if (btn.isConnected) { delete btn.dataset.armed; btn.textContent = "Reset my progress"; } }, 4000);
      }
    });
  }

  function refreshAll() {
    initLessonBars(document);
    initStatus(document);
    initDashboard(document);
  }

  function boot() {
    initSteps(document);
    initQuizzes(document);
    initComplete(document);
    refreshAll();
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(boot);
  } else if (document.readyState !== "loading") {
    boot();
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
