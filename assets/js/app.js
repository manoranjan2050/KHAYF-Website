/* Kalinga Raktabir / KHAYF website - behaviour. No framework, no tracking. */
(function () {
  'use strict';
  var SB = 'https://ytuqarzvihvxbcnfhvag.supabase.co';
  // Public (anon) key: read-only by design, protected by row level security.
  var KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl0dXFhcnp2aWh2eGJjbmZodmFnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU1NTc4NjAsImV4cCI6MjExMTEzMzg2MH0.aFM96fd7vUOghUCoXYtWRlz1UTncStfvGpeXBXSH9OY';
  var PLAY = 'https://play.google.com/store/apps/details?id=in.khayf.raktabir_donor';

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var lang = localStorage.getItem('lang') || 'en';
  var I18N = window.I18N || {};

  function tr(key, fallback) {
    if (lang === 'or' && I18N[key]) return I18N[key];
    return fallback;
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function toast(msg) {
    var t = $('.toast');
    if (!t) { t = document.createElement('div'); t.className = 'toast'; document.body.appendChild(t); }
    t.textContent = msg; t.classList.add('show');
    clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove('show'); }, 2600);
  }

  /* ---------------- theme + language ---------------- */
  function applyTheme(th) {
    document.documentElement.setAttribute('data-theme', th);
    var b = $('#themeBtn'); if (b) b.textContent = th === 'dark' ? '☀️' : '🌙';
  }
  var theme = localStorage.getItem('theme') ||
    (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  applyTheme(theme);

  function applyLang() {
    document.documentElement.lang = lang === 'or' ? 'or' : 'en';
    $$('[data-i18n]').forEach(function (el) {
      if (!el.hasAttribute('data-en')) el.setAttribute('data-en', el.innerHTML);
      var k = el.getAttribute('data-i18n');
      el.innerHTML = (lang === 'or' && I18N[k]) ? I18N[k] : el.getAttribute('data-en');
    });
    $$('[data-i18n-ph]').forEach(function (el) {
      if (!el.hasAttribute('data-en-ph')) el.setAttribute('data-en-ph', el.getAttribute('placeholder') || '');
      var k = el.getAttribute('data-i18n-ph');
      el.setAttribute('placeholder', (lang === 'or' && I18N[k]) ? I18N[k] : el.getAttribute('data-en-ph'));
    });
    var lb = $('#langBtn'); if (lb) lb.textContent = lang === 'or' ? 'EN' : 'ଓଡ଼ିଆ';
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('#themeBtn,#langBtn,#burger,.nav a');
    if (!t) return;
    if (t.id === 'themeBtn') {
      theme = theme === 'dark' ? 'light' : 'dark';
      localStorage.setItem('theme', theme); applyTheme(theme);
    } else if (t.id === 'langBtn') {
      lang = lang === 'or' ? 'en' : 'or';
      localStorage.setItem('lang', lang); applyLang();
      document.dispatchEvent(new Event('langchange'));
    } else if (t.id === 'burger') {
      var n = $('.nav'); n.classList.toggle('open');
      t.setAttribute('aria-expanded', n.classList.contains('open'));
    } else {
      $('.nav').classList.remove('open');
    }
  });

  /* ---------------- reveal, counters, top button ---------------- */
  function initReveal() {
    var els = $$('.rv');
    if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { threshold: .12 });
    els.forEach(function (e) { io.observe(e); });
  }
  function countUp(el, to) {
    var dur = 1600, t0 = null;
    function step(ts) {
      if (!t0) t0 = ts;
      var p = Math.min((ts - t0) / dur, 1), v = Math.floor(to * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('en-IN') + (p === 1 && el.dataset.plus ? '+' : '');
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  function watchCounters() {
    var els = $$('[data-count]');
    if (!els.length) return;
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (x.isIntersecting) { countUp(x.target, parseInt(x.target.dataset.count, 10) || 0); io.unobserve(x.target); }
      });
    }, { threshold: .4 });
    els.forEach(function (e) { io.observe(e); });
  }
  function initTop() {
    var b = $('.to-top'); if (!b) return;
    window.addEventListener('scroll', function () { b.classList.toggle('show', window.scrollY > 600); }, { passive: true });
    b.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  }
  function dropsRain() {
    var h = $('.hero-art'); if (!h || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    for (var i = 0; i < 9; i++) {
      var d = document.createElement('img');
      d.src = 'assets/img/drop.svg'; d.alt = ''; d.className = 'fall';
      d.style.left = (Math.random() * 92) + '%';
      d.style.width = (9 + Math.random() * 14) + 'px';
      d.style.animationDuration = (5 + Math.random() * 6) + 's';
      d.style.animationDelay = (-Math.random() * 8) + 's';
      h.appendChild(d);
    }
  }

  /* ---------------- Supabase (public, read only) ---------------- */
  function rest(path) {
    return fetch(SB + '/rest/v1/' + path, { headers: { apikey: KEY, Authorization: 'Bearer ' + KEY } })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  }
  function rpc(name, body) {
    return fetch(SB + '/rest/v1/rpc/' + name, {
      method: 'POST', headers: { apikey: KEY, Authorization: 'Bearer ' + KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify(body || {})
    }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  }
  function fn(body) {
    return fetch(SB + '/functions/v1/donor-api', {
      method: 'POST', headers: { apikey: KEY, Authorization: 'Bearer ' + KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    }).then(function (r) { return r.json().then(function (j) { j._status = r.status; return j; }); });
  }
  var siteData = {};
  function loadSite() {
    return fetch('data/site.json').then(function (r) { return r.json(); }).then(function (j) { siteData = j; }).catch(function () { });
  }

  /* ---------------- camps ---------------- */
  var MON = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
  function campStart(c) {
    var d = new Date(c.camp_date + 'T00:00:00'), h = 9, mi = 0;
    var m = /(\d{1,2})(?::(\d{2}))?\s*([AaPp][Mm])?/.exec(c.start_time || '');
    if (m) {
      h = parseInt(m[1], 10); mi = parseInt(m[2] || '0', 10);
      var ap = (m[3] || '').toLowerCase();
      if (ap === 'pm' && h < 12) h += 12;
      if (ap === 'am' && h === 12) h = 0;
    }
    d.setHours(Math.min(h, 23), Math.min(mi, 59), 0, 0);
    return d;
  }
  function isUpcoming(c) {
    var d = new Date(c.camp_date + 'T23:59:59'); return d >= new Date();
  }
  function icsFor(c) {
    var s = campStart(c), e = new Date(s.getTime() + 6 * 3600 * 1000);
    function f(d) { return d.getFullYear() + ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2) + 'T' + ('0' + d.getHours()).slice(-2) + ('0' + d.getMinutes()).slice(-2) + '00'; }
    var txt = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//KHAYF//Raktabir//EN', 'BEGIN:VEVENT',
      'UID:' + c.uid + '@khayf', 'DTSTAMP:' + f(new Date()), 'DTSTART:' + f(s), 'DTEND:' + f(e),
      'SUMMARY:' + (c.title || 'Blood donation camp').replace(/[,;]/g, ' '),
      'LOCATION:' + (c.place || '').replace(/[,;]/g, ' '),
      'DESCRIPTION:Kalinga Humanitarian Aid Youth Federation blood donation camp',
      'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([txt], { type: 'text/calendar' }));
    a.download = 'blood-camp.ics'; document.body.appendChild(a); a.click(); a.remove();
  }
  function campCard(c, upcoming) {
    var d = new Date(c.camp_date + 'T00:00:00');
    var map = c.map_url ? '<a class="btn small ghost" target="_blank" rel="noopener" href="' + esc(c.map_url) + '">📍 ' + tr('t_directions', 'Directions') + '</a>' : '';
    var cal = upcoming ? '<button class="btn small" data-ics="' + esc(c.uid) + '">📅 ' + tr('t_addcal', 'Add to calendar') + '</button>' : '';
    return '<article class="card hover camp rv in"><div class="date-box"><b>' + d.getDate() + '</b><span>' + MON[d.getMonth()] + ' ' + d.getFullYear() + '</span></div><div>' +
      '<h3>' + esc(c.title) + '</h3><div class="meta">' + (c.place ? '📍 ' + esc(c.place) + '<br>' : '') + (c.start_time ? '🕘 ' + esc(c.start_time) : '') + '</div>' +
      (c.description ? '<p class="note" style="margin:8px 0 0">' + esc(c.description) + '</p>' : '') +
      '<div class="btn-row" style="margin-top:12px">' + cal + map + '</div></div></article>';
  }
  var campsCache = [];
  function renderCamps() {
    var up = campsCache.filter(isUpcoming), past = campsCache.filter(function (c) { return !isUpcoming(c); }).reverse();
    var box = $('#campsList');
    if (box) {
      var limit = parseInt(box.dataset.limit || '0', 10);
      var show = limit ? up.slice(0, limit) : up;
      box.innerHTML = show.length ? show.map(function (c) { return campCard(c, true); }).join('')
        : '<div class="empty" style="grid-column:1/-1">' + tr('t_nocamps', 'No camp announced yet. Please check back soon!') + '</div>';
    }
    var pb = $('#pastCamps');
    if (pb) pb.innerHTML = past.length ? past.map(function (c) { return campCard(c, false); }).join('') : '<div class="empty" style="grid-column:1/-1">' + tr('t_nopast', 'Past camps will appear here.') + '</div>';
    countdownTick();
  }
  var cdTimer = null;
  function countdownTick() {
    var card = $('#cdCard'); if (!card) return;
    var up = campsCache.filter(isUpcoming).sort(function (a, b) { return campStart(a) - campStart(b); })[0];
    if (!up) { card.style.display = 'none'; return; }
    card.style.display = '';
    $('#cdTitle').textContent = up.title;
    $('#cdPlace').textContent = (up.place || '') + (up.start_time ? ' • ' + up.start_time : '');
    function tick() {
      var ms = campStart(up) - new Date();
      if (ms < 0) { $('#cdD').textContent = $('#cdH').textContent = $('#cdM').textContent = $('#cdS').textContent = '00'; return; }
      var s = Math.floor(ms / 1000);
      $('#cdD').textContent = Math.floor(s / 86400);
      $('#cdH').textContent = ('0' + Math.floor(s % 86400 / 3600)).slice(-2);
      $('#cdM').textContent = ('0' + Math.floor(s % 3600 / 60)).slice(-2);
      $('#cdS').textContent = ('0' + (s % 60)).slice(-2);
    }
    tick(); clearInterval(cdTimer); cdTimer = setInterval(tick, 1000);
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-ics]'); if (!b) return;
    var c = campsCache.filter(function (x) { return x.uid === b.dataset.ics; })[0]; if (c) icsFor(c);
  });
  function loadCamps() {
    if (!$('#campsList') && !$('#cdCard') && !$('#pastCamps')) return;
    rest('camps?select=*&deleted=eq.false&order=camp_date.asc&limit=100')
      .then(function (r) { campsCache = r; renderCamps(); })
      .catch(function () {
        var b = $('#campsList'); if (b) b.innerHTML = '<div class="empty" style="grid-column:1/-1">' + tr('t_offline', 'Could not load live data. Please try again.') + '</div>';
        var c = $('#cdCard'); if (c) c.style.display = 'none';
      });
  }

  /* ---------------- news (live notices + local stories) ---------------- */
  function fmtDate(s) { var d = new Date(s); return isNaN(d) ? '' : d.getDate() + ' ' + MON[d.getMonth()] + ' ' + d.getFullYear(); }
  var newsCache = [];
  function renderNews() {
    var box = $('#newsList'); if (!box) return;
    var limit = parseInt(box.dataset.limit || '0', 10);
    var list = newsCache.slice(0, limit || 999);
    box.innerHTML = list.length ? list.map(function (n) {
      return '<article class="card hover news-card rv in">' + (n.pinned ? '<span class="tag pin">📌 ' + tr('t_pinned', 'Pinned') + '</span>' : '') +
        '<time>' + esc(fmtDate(n.date)) + '</time><h3>' + esc(n.title) + '</h3><p>' + esc(n.body) + '</p></article>';
    }).join('') : '<div class="empty" style="grid-column:1/-1">' + tr('t_nonews', 'No updates yet. Stay tuned!') + '</div>';
  }
  function loadNews() {
    if (!$('#newsList')) return;
    var local = fetch('data/news.json').then(function (r) { return r.json(); }).catch(function () { return []; });
    var live = rest('announcements?select=*&deleted=eq.false&order=pinned.desc,created_at.desc&limit=30').catch(function () { return []; });
    Promise.all([live, local]).then(function (res) {
      var a = res[0].map(function (n) { return { title: n.title, body: n.body, date: n.created_at, pinned: n.pinned }; });
      var b = (res[1] || []).map(function (n) { return { title: n.title, body: n.body, date: n.date, pinned: false }; });
      newsCache = a.concat(b).sort(function (x, y) {
        if (!!x.pinned !== !!y.pinned) return x.pinned ? -1 : 1;
        return new Date(y.date) - new Date(x.date);
      });
      renderNews();
    });
  }

  /* ---------------- stats + community links ---------------- */
  function loadStats() {
    var box = $('#statsBox'); if (!box) return;
    rpc('public_stats').then(function (s) {
      var min = siteData.statsMinDonors || 0;
      if (!s || (s.donors || 0) < min) { box.closest('section').style.display = 'none'; return; }
      var years = s.since ? Math.max(1, new Date().getFullYear() - new Date(s.since).getFullYear() + 1) : 1;
      $('#sDonors').dataset.count = s.donors; $('#sUnits').dataset.count = s.donations;
      $('#sCamps').dataset.count = s.camps || 1; $('#sYears').dataset.count = years;
      watchCounters();
    }).catch(function () { box.closest('section').style.display = 'none'; });
  }
  var LINKMETA = { whatsapp: ['WhatsApp', '💬'], telegram: ['Telegram', '✈️'], facebook: ['Facebook', '📘'], instagram: ['Instagram', '📸'], youtube: ['YouTube', '▶️'], website: ['Website', '🌐'] };
  var linksCache = {};
  function loadLinks() {
    var boxes = $$('.js-links'); var wa = $$('.js-wa');
    if (!boxes.length && !wa.length) return Promise.resolve();
    return rest('social_links?select=key,url').then(function (rows) {
      rows.forEach(function (r) { linksCache[r.key] = r.url; });
      boxes.forEach(function (b) {
        var html = Object.keys(LINKMETA).filter(function (k) { return linksCache[k]; }).map(function (k) {
          return '<a class="btn small ghost" target="_blank" rel="noopener" href="' + esc(linksCache[k]) + '">' + LINKMETA[k][1] + ' ' + LINKMETA[k][0] + '</a>';
        }).join(' ');
        b.innerHTML = html || '<span class="note">' + tr('t_nolinks', 'Community links coming soon.') + '</span>';
      });
      wa.forEach(function (a) { if (linksCache.whatsapp) { a.href = linksCache.whatsapp; a.style.display = ''; } });
    }).catch(function () { boxes.forEach(function (b) { b.innerHTML = ''; }); });
  }

  /* ---------------- gallery ---------------- */
  var galItems = [], galView = [], lbIdx = 0;
  function renderGallery() {
    var box = $('#gallery'); if (!box) return;
    box.innerHTML = galView.map(function (g, i) {
      return '<figure data-i="' + i + '"><img loading="lazy" decoding="async" src="' + esc(g.thumb || g.src) + '" alt="' + esc(g.caption || 'Photo') + '"><figcaption>' + esc(g.caption || '') + '</figcaption></figure>';
    }).join('');
  }
  function initGallery() {
    var box = $('#gallery'); if (!box) return;
    fetch('data/gallery.json').then(function (r) { return r.json(); }).catch(function () { return { items: [] }; }).then(function (j) {
      galItems = j.items || [];
      var albums = ['All'];
      galItems.forEach(function (g) { if (g.album && albums.indexOf(g.album) < 0) albums.push(g.album); });
      var chips = $('#galChips');
      if (chips && albums.length > 1) {
        chips.innerHTML = albums.map(function (a, i) { return '<button class="chip' + (i === 0 ? ' on' : '') + '" data-a="' + esc(a) + '">' + esc(a === 'All' ? tr('t_all', 'All') : a) + '</button>'; }).join('');
      }
      galView = galItems.slice(); renderGallery();
      var emp = $('#galEmpty'); if (emp) emp.style.display = galItems.length ? 'none' : '';
    });
    document.addEventListener('click', function (e) {
      var c = e.target.closest('#galChips .chip');
      if (c) {
        $$('#galChips .chip').forEach(function (x) { x.classList.remove('on'); }); c.classList.add('on');
        var a = c.dataset.a; galView = a === 'All' ? galItems.slice() : galItems.filter(function (g) { return g.album === a; }); renderGallery(); return;
      }
      var f = e.target.closest('#gallery figure');
      if (f) openLb(parseInt(f.dataset.i, 10));
    });
  }
  function openLb(i) {
    lbIdx = (i + galView.length) % galView.length;
    var g = galView[lbIdx]; var lb = $('#lightbox'); if (!g || !lb) return;
    $('#lbImg').src = g.src; $('#lbImg').alt = g.caption || ''; $('#lbCap').textContent = g.caption || '';
    lb.classList.add('open'); document.body.style.overflow = 'hidden';
  }
  function closeLb() { var lb = $('#lightbox'); if (lb) { lb.classList.remove('open'); document.body.style.overflow = ''; } }
  document.addEventListener('click', function (e) {
    if (e.target.closest('.lb-x') || e.target.id === 'lightbox') closeLb();
    else if (e.target.closest('.lb-next')) openLb(lbIdx + 1);
    else if (e.target.closest('.lb-prev')) openLb(lbIdx - 1);
  });
  document.addEventListener('keydown', function (e) {
    if (!$('#lightbox.open')) return;
    if (e.key === 'Escape') closeLb(); if (e.key === 'ArrowRight') openLb(lbIdx + 1); if (e.key === 'ArrowLeft') openLb(lbIdx - 1);
  });
  (function swipe() {
    var x0 = null;
    document.addEventListener('touchstart', function (e) { if ($('#lightbox.open')) x0 = e.touches[0].clientX; }, { passive: true });
    document.addEventListener('touchend', function (e) {
      if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) openLb(lbIdx + (dx < 0 ? 1 : -1));
    });
  })();

  /* ---------------- certificate lookup + verify ---------------- */
  var cap = null;
  function newCaptcha() {
    var q = $('#capQ'); if (!q) return;
    q.textContent = '…';
    fn({ action: 'captcha' }).then(function (j) { cap = j; q.textContent = j.question + ' = ?'; }).catch(function () { q.textContent = '?'; });
  }
  function showRes(id, cls, html) { var r = $(id); r.innerHTML = '<div class="' + cls + '">' + html + '</div>'; }
  function initCertificate() {
    var form = $('#lookupForm'); if (!form) return;
    newCaptcha();
    $('#capNew').addEventListener('click', newCaptcha);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var phone = form.phone.value.replace(/\D/g, '').slice(-10), proof = form.proof.value.trim();
      if (phone.length !== 10) return showRes('#lookupRes', 'bad', tr('t_badphone', 'Enter a 10-digit mobile number.'));
      if (proof.length < 6) return showRes('#lookupRes', 'bad', tr('t_proofreq', 'Enter your certificate number or last donation date.'));
      if (!cap) return newCaptcha();
      var btn = form.querySelector('button[type=submit]'); btn.disabled = true;
      fn({ action: 'lookup', phone: phone, proof: proof, token: cap.token, answer: form.answer.value }).then(function (j) {
        if (j._status === 429) showRes('#lookupRes', 'bad', tr('t_toomany', 'Too many tries. Please wait a while.'));
        else if (j.error === 'captcha') showRes('#lookupRes', 'bad', tr('t_wrongcap', 'Wrong answer, try the new question.'));
        else if (j.error) showRes('#lookupRes', 'bad', tr('t_proofreq', 'Enter your certificate number or last donation date.'));
        else if (!j.found) showRes('#lookupRes', 'bad', tr('t_notfound', 'No certificate found. Please check the details or ask the camp team.'));
        else {
          var items = j.certificates.map(function (c) {
            return '<div class="cert"><div class="n">#' + c.count + '</div><div><b>' + esc(c.cert_no) + '</b><br><span class="note">' + esc(fmtDate(c.date)) + (c.camp ? ' • ' + esc(c.camp) : '') + '</span></div></div>';
          }).join('');
          $('#lookupRes').innerHTML = '<div class="ok">' + tr('t_hello', 'Hello') + ', ' + esc(j.name) + '! 🩸 ' + esc(j.blood_group) + ' — ' + j.total + ' ' + tr('t_donations', 'donation(s)') + '</div>' + items +
            '<p class="note" style="margin-top:14px">' + tr('t_getimg', 'To download or share the certificate image, open it in our app.') + ' <a href="' + PLAY + '" target="_blank" rel="noopener">Google Play</a></p>';
        }
      }).catch(function () { showRes('#lookupRes', 'bad', tr('t_offline', 'Could not load live data. Please try again.')); })
        .then(function () { btn.disabled = false; form.answer.value = ''; newCaptcha(); });
    });
    var vf = $('#verifyForm');
    function verify(raw) {
      rpc('verify_certificate', { raw: raw }).then(function (j) {
        if (j.valid) {
          showRes('#verifyRes', 'ok', '✅ ' + tr('t_genuine', 'Genuine certificate') + '<br>' + esc(j.name) + ' — ' + j.count + ' ' + tr('t_donations', 'donation(s)') + '<br><span class="note">' + esc(j.cert_no) + ' • ' + esc(j.date) + (j.blood_group ? ' • ' + esc(j.blood_group) : '') + (j.camp ? ' • ' + esc(j.camp) : '') + '</span>');
        } else {
          showRes('#verifyRes', 'bad', '❌ ' + (j.reason === 'tampered' ? tr('t_tampered', 'INVALID – the certificate was altered') : tr('t_notours', 'This is not a Raktabir certificate')));
        }
      }).catch(function () { showRes('#verifyRes', 'bad', tr('t_offline', 'Could not load live data. Please try again.')); });
    }
    if (vf) vf.addEventListener('submit', function (e) { e.preventDefault(); verify(vf.raw.value.trim()); });
    var q = new URLSearchParams(location.search).get('c');
    if (q) { var t = $('[data-tab="verify"]'); if (t) t.click(); if (vf) vf.raw.value = q; verify(q); }
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('.tab'); if (!t) return;
    $$('.tab').forEach(function (x) { x.classList.toggle('on', x === t); });
    $$('.panel').forEach(function (p) { p.hidden = p.id !== 'p-' + t.dataset.tab; });
  });

  /* ---------------- eligibility helper + blood request ---------------- */
  function initEligibility() {
    var f = $('#eligForm'); if (!f) return;
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new Date(f.last.value + 'T00:00:00'); if (isNaN(d)) return;
      var days = f.gender.value === 'F' ? 120 : 90;
      var n = new Date(d.getTime() + days * 86400000), today = new Date(); today.setHours(0, 0, 0, 0);
      var s = n <= today ? '✅ ' + tr('t_cando', 'You can donate again now!') : '📅 ' + tr('t_nextdate', 'You can donate again on') + ' <b>' + n.getDate() + ' ' + MON[n.getMonth()] + ' ' + n.getFullYear() + '</b>';
      showRes('#eligRes', n <= today ? 'ok' : 'bad', s);
    });
  }
  function initRequest() {
    var f = $('#reqForm'); if (!f) return;
    function build() {
      var l = lang === 'or';
      return (l ? 'ଜରୁରୀ ରକ୍ତ ଆବଶ୍ୟକ!' : 'URGENT BLOOD NEEDED!') + '\n' +
        (l ? 'ରକ୍ତ ଗ୍ରୁପ୍: ' : 'Blood group: ') + f.group.value + '\n' +
        (l ? 'ୟୁନିଟ୍: ' : 'Units: ') + f.units.value + '\n' +
        (l ? 'ଡାକ୍ତରଖାନା: ' : 'Hospital: ') + f.hospital.value + '\n' +
        (l ? 'ସମୟ: ' : 'Needed by: ') + (f.when.value || '-') + '\n' +
        (l ? 'ଯୋଗାଯୋଗ: ' : 'Contact: ') + f.contact.value + (f.name.value ? ' (' + f.name.value + ')' : '') + '\n\n' +
        (l ? 'ଦୟାକରି ଶେୟାର କରନ୍ତୁ। – କଳିଙ୍ଗ ରକ୍ତବୀର' : 'Please share. – Kalinga Raktabir');
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var m = build(); $('#reqMsg').textContent = m; $('#reqOut').hidden = false;
      $('#reqWa').href = 'https://wa.me/?text=' + encodeURIComponent(m);
    });
    var c = $('#reqCopy');
    if (c) c.addEventListener('click', function () {
      var m = $('#reqMsg').textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(m) : Promise.reject()).then(function () { toast(tr('t_copied', 'Copied!')); }).catch(function () { toast('Select and copy the text'); });
    });
  }

  /* ---------------- boot ---------------- */
  function boot() {
    applyLang(); initReveal(); initTop(); dropsRain(); initGallery(); initEligibility(); initRequest();
    $$('a[data-play]').forEach(function (a) { a.href = PLAY; });
    loadSite().then(function () { loadStats(); });
    loadCamps(); loadNews(); loadLinks(); initCertificate();
    watchCounters();
    document.addEventListener('langchange', function () { renderCamps(); renderNews(); newCaptcha(); });
    if ('serviceWorker' in navigator && location.protocol.indexOf('http') === 0) {
      navigator.serviceWorker.register('sw.js').catch(function () { });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
