// Turntable: small scripts for every page. No libraries.
// theme toggle, progress (localStorage 'bl-done'), world map and progress bars, copy buttons,
// quizzes, click-to-load YouTube videos, and the little 3D viewport in the home page hero.
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  // theme
  var tg = $('#theme');
  function setLabel() {
    var dark = document.documentElement.dataset.theme === 'dark';
    if (tg) tg.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
  }
  setLabel();
  if (tg) tg.addEventListener('click', function () {
    var t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = t;
    store.set('bl-theme', t);
    var m = $('meta[name=theme-color]'); if (m) m.content = t === 'dark' ? '#242528' : '#ece4d8';
    setLabel();
  });

  // progress
  function done() { try { return JSON.parse(store.get('bl-done', '[]')) || []; } catch (e) { return []; } }
  function saveDone(a) { store.set('bl-done', JSON.stringify(a)); }
  function paint() {
    var d = done();
    var tot = $('#tot');
    if (tot) tot.textContent = d.length + ' / ' + tot.dataset.total + ' done';
    $$('.mod').forEach(function (el) { el.classList.toggle('done', d.indexOf(el.id.slice(2)) >= 0); });
    $$('.map .mn').forEach(function (el) { el.classList.toggle('done', d.indexOf(el.dataset.m) >= 0); });
    $$('.world').forEach(function (w) {
      var mods = $$('.mod', w), n = mods.filter(function (m) { return m.classList.contains('done'); }).length;
      var bar = $('.prog .bar i', w), cnt = $('.prog .cnt', w);
      if (bar) bar.style.width = (mods.length ? 100 * n / mods.length : 0) + '%';
      if (cnt) cnt.textContent = n + ' of ' + mods.length + ' complete';
    });
    $$('.done[data-m]').forEach(function (b) {
      var on = d.indexOf(b.dataset.m) >= 0;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? 'Shot complete ✓' : 'Mark shot complete';
    });
  }
  $$('.done[data-m]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = done(), i = d.indexOf(b.dataset.m);
      if (i >= 0) d.splice(i, 1); else d.push(b.dataset.m);
      saveDone(d); paint();
    });
  });
  paint();
  // repaint when progress changes in another tab or arrives from the learner's account
  window.addEventListener('storage', function (e) { if (e.key === 'bl-done') paint(); });

  // search: every word typed must appear in a module's title, topics, intro, headings or script names
  var find = $('#find'), out = $('#findResults'), fc = $('#findCount');
  if (find && out) {
    var mods = $$('.mod[data-find]');
    var run = function () {
      var words = find.value.toLowerCase().split(/\s+/).filter(Boolean);
      out.innerHTML = '';
      if (!words.length) { out.hidden = true; fc.textContent = ''; return; }
      var hits = mods.filter(function (m) {
        var h = m.dataset.find;
        return words.every(function (w) { return h.indexOf(w) >= 0; });
      });
      // lessons whose title has the words come first
      var inTitle = function (m) { var t = m.dataset.title.toLowerCase(); return words.every(function (w) { return t.indexOf(w) >= 0; }) ? 0 : 1; };
      hits.sort(function (a, b) { return inTitle(a) - inTitle(b); });
      hits.slice(0, 12).forEach(function (m) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = m.dataset.href;
        a.textContent = m.dataset.title;
        var p = $('.topics', m);
        if (p) { var s = document.createElement('span'); s.textContent = p.textContent; a.appendChild(s); }
        li.appendChild(a); out.appendChild(li);
      });
      out.hidden = hits.length === 0;
      fc.textContent = hits.length === 0 ? 'No lessons match' : hits.length === 1 ? '1 lesson' : (hits.length > 12 ? 'Showing 12 of ' : '') + hits.length + ' lessons';
    };
    find.addEventListener('input', run);
    find.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { var a = $('a', out); if (a) { e.preventDefault(); location.href = a.href; } }
      if (e.key === 'Escape') { find.value = ''; run(); }
    });
  }

  // copy buttons on code blocks
  $$('pre.astro-code').forEach(function (pre) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'cpy'; b.textContent = 'Copy';
    b.addEventListener('click', function () {
      var text = pre.querySelector('code') ? pre.querySelector('code').innerText : pre.innerText;
      var ok = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1400); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(ok, function () { b.textContent = 'Select and copy'; });
      else b.textContent = 'Select and copy';
    });
    pre.appendChild(b);
  });

  // quizzes: <div class="quiz" data-json='[{"q":..,"o":[..],"a":1,"w":".."}]'>
  $$('.quiz').forEach(function (el) {
    var qs; try { qs = JSON.parse(el.dataset.json || '[]'); } catch (e) { return; }
    var right = 0, answered = 0;
    var score = document.createElement('p'); score.className = 'qscore';
    function upd() { score.textContent = answered < qs.length ? answered + ' of ' + qs.length + ' answered' : 'Score: ' + right + ' of ' + qs.length; }
    qs.forEach(function (q, qi) {
      var box = document.createElement('div'); box.className = 'qq';
      var p = document.createElement('p'); p.textContent = (qi + 1) + '. ' + q.q; box.appendChild(p);
      var opts = document.createElement('div'); opts.className = 'qo'; box.appendChild(opts);
      var why = document.createElement('p'); why.className = 'qw'; why.hidden = true;
      q.o.forEach(function (o, oi) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = o;
        b.addEventListener('click', function () {
          $$('button', opts).forEach(function (x, xi) { x.disabled = true; if (xi === q.a) x.classList.add('right'); });
          if (oi !== q.a) b.classList.add('wrong'); else right++;
          answered++;
          why.textContent = (oi === q.a ? 'Right. ' : 'Not quite. ') + q.w; why.hidden = false; upd();
        });
        opts.appendChild(b);
      });
      box.appendChild(why); el.appendChild(box);
    });
    upd(); el.appendChild(score);
  });

  // YouTube: load the player only when asked
  $$('.video[data-yt]').forEach(function (v) {
    var btn = $('.yt-face', v); if (!btn) return;
    btn.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube.com/embed/' + encodeURIComponent(v.dataset.yt) + '?autoplay=1&rel=0';
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.title = btn.getAttribute('aria-label').replace(/^Play the video: /, '');
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen = true;
      btn.replaceWith(f);
    });
  });

  // the little viewport in the hero: a cube with a Subdivision Surface modifier, drawn on a canvas.
  // Drag to orbit. The level buttons run real Catmull-Clark subdivision on the cube's eight vertices.
  var cv = $('#vpCanvas');
  if (cv && cv.getContext) {
    var ctx = cv.getContext('2d');
    var CUBE = { v: [[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],
                 f: [[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]] };
    var add = function (a, b) { return [a[0]+b[0], a[1]+b[1], a[2]+b[2]]; };
    var mul = function (a, k) { return [a[0]*k, a[1]*k, a[2]*k]; };
    function avg(list) { var s = [0,0,0]; list.forEach(function (p) { s = add(s, p); }); return mul(s, 1 / list.length); }
    function subdivide(m) {   // one Catmull-Clark step on a closed quad mesh
      var V = m.v, F = m.f, fp = F.map(function (f) { return avg(f.map(function (i) { return V[i]; })); });
      var edges = {}, key = function (a, b) { return a < b ? a + '_' + b : b + '_' + a; };
      F.forEach(function (f, fi) { f.forEach(function (a, k) { var b = f[(k + 1) % f.length], kk = key(a, b);
        (edges[kk] = edges[kk] || { a: a, b: b, faces: [] }).faces.push(fi); }); });
      var nv = [], ep = {}, vf = V.map(function () { return []; }), ve = V.map(function () { return []; });
      Object.keys(edges).forEach(function (k) { var e = edges[k];
        var p = avg([V[e.a], V[e.b]].concat(e.faces.map(function (fi) { return fp[fi]; })));
        ep[k] = nv.length; nv.push(p);
        var mid = avg([V[e.a], V[e.b]]); ve[e.a].push(mid); ve[e.b].push(mid); });
      F.forEach(function (f, fi) { f.forEach(function (i) { vf[i].push(fp[fi]); }); });
      var vbase = nv.length;
      V.forEach(function (p, i) { var n = vf[i].length;
        nv.push(mul(add(add(avg(vf[i]), mul(avg(ve[i]), 2)), mul(p, n - 3)), 1 / n)); });
      var fbase = nv.length; fp.forEach(function (p) { nv.push(p); });
      var nf = [];
      F.forEach(function (f, fi) { var n = f.length; f.forEach(function (a, k) {
        var b = f[(k + 1) % n], z = f[(k + n - 1) % n];
        nf.push([vbase + a, ep[key(a, b)], fbase + fi, ep[key(z, a)]]); }); });
      return { v: nv, f: nf };
    }
    var levels = [CUBE]; for (var L = 1; L <= 3; L++) levels.push(subdivide(levels[L - 1]));
    var lv = 0, mode = 0, yaw = 0.65, pitch = 0.45, dragging = false, lastX = 0, lastY = 0, spin = true;
    var modes = ['Solid', 'Smooth', 'Wire'];
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    function css(n) { return getComputedStyle(document.documentElement).getPropertyValue(n).trim(); }
    function proj(p) {
      var cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
      var x = p[0] * cy - p[1] * sy, y = p[0] * sy + p[1] * cy, z = p[2];       // spin about Blender's Z (up)
      var y2 = y * cp - z * sp, z2 = y * sp + z * cp;                            // tilt toward the viewer
      var d = 6 / (6 + y2), W = cv.width, H = cv.height, s = H * 0.27;
      return [W / 2 + x * s * d, H * 0.54 - z2 * s * d, y2];
    }
    function draw() {
      var W = cv.width, H = cv.height, ink = css('--ink'), line = css('--line2'), acc = css('--acc');
      ctx.clearRect(0, 0, W, H);
      ctx.lineWidth = 1; ctx.strokeStyle = css('--line');        // the floor grid
      for (var g = -4; g <= 4; g++) {
        var a = proj([g, -4, -1.6]), b = proj([g, 4, -1.6]), c = proj([-4, g, -1.6]), d = proj([4, g, -1.6]);
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.moveTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); ctx.stroke();
      }
      [[css('--x'), [-4.5, 0, -1.6], [4.5, 0, -1.6]], [css('--y'), [0, -4.5, -1.6], [0, 4.5, -1.6]]].forEach(function (ax) {
        var a = proj(ax[1]), b = proj(ax[2]); ctx.strokeStyle = ax[0]; ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); });
      var m = levels[lv], P = m.v.map(proj), light = [-0.4, -0.55, 0.75];
      var faces = m.f.map(function (f) {
        var q = f.map(function (i) { return m.v[i]; });
        var u = add(q[1], mul(q[0], -1)), v = add(q[3], mul(q[0], -1));
        var n = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]], ln = Math.hypot(n[0], n[1], n[2]) || 1;
        return { f: f, depth: f.reduce(function (s, i) { return s + P[i][2]; }, 0) / f.length,
                 lit: Math.max(0, (n[0]*light[0] + n[1]*light[1] + n[2]*light[2]) / ln) };
      }).sort(function (a, b) { return b.depth - a.depth; });
      var clay = document.documentElement.dataset.theme === 'dark' ? [190, 190, 186] : [205, 160, 120];
      faces.forEach(function (o) {
        var pts = o.f.map(function (i) { return P[i]; });
        var area = 0; for (var k = 0; k < pts.length; k++) { var p1 = pts[k], p2 = pts[(k + 1) % pts.length]; area += p1[0] * p2[1] - p2[0] * p1[1]; }
        if (mode !== 2 && area > 0) return;              // back face: hidden in solid modes
        ctx.beginPath(); pts.forEach(function (p, k) { k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.closePath();
        if (mode !== 2) { var sh = 0.32 + 0.68 * o.lit;
          ctx.fillStyle = 'rgb(' + clay.map(function (c) { return Math.round(c * sh); }).join(',') + ')'; ctx.fill(); }
        if (mode === 0 || mode === 2) { ctx.strokeStyle = mode === 2 ? ink : 'rgba(0,0,0,.35)'; ctx.lineWidth = 0.8; ctx.stroke(); }
      });
      if (lv > 0) {                                      // the cage: the eight real vertices you edit in Blender
        ctx.strokeStyle = acc; ctx.lineWidth = 1.4; ctx.setLineDash([5, 4]);
        CUBE.f.forEach(function (f) { ctx.beginPath(); f.forEach(function (i, k) { var p = proj(CUBE.v[i]); k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.closePath(); ctx.stroke(); });
        ctx.setLineDash([]); ctx.fillStyle = acc;
        CUBE.v.forEach(function (v) { var p = proj(v); ctx.fillRect(p[0] - 3, p[1] - 3, 6, 6); });
      }
      var st = $('#vpStats'); if (st) st.textContent = 'Verts ' + m.v.length + ' · Faces ' + m.f.length + (lv ? ' · cage: 8 verts' : '');
    }
    $$('#vp [data-lv]').forEach(function (b) { b.addEventListener('click', function () {
      lv = +b.dataset.lv; $$('#vp [data-lv]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); draw(); }); });
    var sb = $('#vpShade');
    if (sb) sb.addEventListener('click', function () { mode = (mode + 1) % 3; sb.textContent = modes[mode]; draw(); });
    if (sb) sb.textContent = modes[mode];
    cv.addEventListener('pointerdown', function (e) { dragging = true; spin = false; lastX = e.clientX; lastY = e.clientY; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', function (e) { if (!dragging) return;
      yaw += (e.clientX - lastX) * 0.01; pitch = Math.max(-1.2, Math.min(1.2, pitch + (e.clientY - lastY) * 0.01));
      lastX = e.clientX; lastY = e.clientY; draw(); });
    cv.addEventListener('pointerup', function () { dragging = false; });
    if (tg) tg.addEventListener('click', function () { setTimeout(draw, 0); });
    draw();
    if (!reduce) (function tick() { if (spin) { yaw += 0.004; draw(); } requestAnimationFrame(tick); })();
  }
})();
