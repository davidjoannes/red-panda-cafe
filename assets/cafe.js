// Red Panda Café: language, open-now, menu switcher and search, specials expiry, gallery, lightbox.
(function () {
  var root = document.documentElement;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  // ---- language
  var lang = store('rp-lang') || ((navigator.language || '').toLowerCase().indexOf('th') === 0 ? 'th' : 'en');
  function applyLang(l) {
    lang = l; root.setAttribute('data-lang', l); root.setAttribute('lang', l);
    document.querySelectorAll('.lang-btn').forEach(function (b) {
      b.textContent = l === 'en' ? 'ไทย' : 'EN';
      b.setAttribute('aria-label', l === 'en' ? 'เปลี่ยนเป็นภาษาไทย' : 'Switch to English');
    });
    paintOpen();
  }
  document.addEventListener('click', function (e) {
    if (e.target.closest('.lang-btn')) { var n = lang === 'en' ? 'th' : 'en'; store('rp-lang', n); applyLang(n); }
  });

  // ---- mobile nav
  var hdr = document.querySelector('.hdr'), mb = document.querySelector('.menu-btn');
  if (mb) mb.addEventListener('click', function () {
    var o = hdr.classList.toggle('open'); mb.setAttribute('aria-expanded', o ? 'true' : 'false');
    mb.setAttribute('aria-label', o ? 'Close menu' : 'Open menu');
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && hdr.classList.contains('open')) mb.click(); });

  // ---- open now (Chiang Mai time)
  function bkk() {
    var parts = new Intl.DateTimeFormat('en-US', { timeZone: 'Asia/Bangkok', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
    var o = {}; parts.forEach(function (p) { o[p.type] = p.value; });
    var d = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(o.weekday);
    return { d: d, m: (parseInt(o.hour, 10) % 24) * 60 + parseInt(o.minute, 10) };
  }
  function mins(s) { var p = s.split(':'); return +p[0] * 60 + +p[1]; }
  function fmt(s) {
    if (lang === 'th') return s + ' น.';
    var h = +s.split(':')[0], m = +s.split(':')[1], ap = h < 12 ? 'AM' : 'PM'; h = h % 12 || 12;
    return h + (m ? ':' + (m < 10 ? '0' : '') + m : '') + ' ' + ap;
  }
  var DAYS = { en: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], th: ['วันจันทร์', 'วันอังคาร', 'วันพุธ', 'วันพฤหัสบดี', 'วันศุกร์', 'วันเสาร์', 'วันอาทิตย์'] };
  function paintOpen() {
    var now = bkk();
    document.querySelectorAll('.open-badge').forEach(function (el) {
      var hrs = JSON.parse(el.getAttribute('data-hours')), sp = JSON.parse(el.getAttribute('data-special') || '{}'), txt, open = false;
      function dayH(i) {
        var key = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Bangkok' }).format(new Date(Date.now() + i * 864e5));
        return Object.prototype.hasOwnProperty.call(sp, key) ? sp[key] : hrs[(now.d + i) % 7];
      }
      var today = dayH(0);
      if (today && now.m >= mins(today[0]) && now.m < mins(today[1])) {
        open = true; txt = lang === 'th' ? 'เปิดอยู่ · ปิด ' + fmt(today[1]) : 'Open now · until ' + fmt(today[1]);
      } else {
        if (today && now.m < mins(today[0])) txt = (lang === 'th' ? 'ปิดอยู่ · เปิด ' : 'Closed · opens ') + fmt(today[0]);
        else {
          for (var i = 1; i <= 14; i++) {
            var d = (now.d + i) % 7, h = dayH(i);
            if (h) { txt = (lang === 'th' ? 'ปิดอยู่ · เปิด' + (i === 1 ? 'พรุ่งนี้ ' : DAYS.th[d] + ' ') : 'Closed · opens ' + (i === 1 ? 'tomorrow ' : DAYS.en[d] + ' ')) + fmt(h[0]); break; }
          }
          if (!txt) txt = lang === 'th' ? 'ปิดชั่วคราว' : 'Temporarily closed';
        }
      }
      el.classList.toggle('is-open', open); el.classList.toggle('is-closed', !open);
      var t = el.querySelector('.ob-t'); t.textContent = txt; t.removeAttribute('lang');
    });
  }
  applyLang(lang);
  setInterval(paintOpen, 60000);

  // ---- highlighter sweep
  var hls = document.querySelectorAll('mark.hl');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('on'); io.unobserve(en.target); } }); }, { threshold: .7 });
    hls.forEach(function (h) { io.observe(h); });
  } else hls.forEach(function (h) { h.classList.add('on'); });

  // ---- hero slideshow
  var allSlides = document.querySelectorAll('.hero-slides picture');
  if (allSlides.length > 1 && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var si = 0;
    setInterval(function () {
      var phone = matchMedia('(max-width:700px)').matches;
      var slides = Array.prototype.filter.call(allSlides, function (p) { return phone ? !p.hasAttribute('data-desk-only') : !p.hasAttribute('data-phone-only'); });
      allSlides.forEach(function (p) { p.classList.remove('on'); });
      si = (si + 1) % slides.length; slides[si].classList.add('on');
    }, 5500);
  }

  // ---- specials that have ended hide themselves
  var today = new Date(new Date().toLocaleString('en-US', { timeZone: 'Asia/Bangkok' })); today.setHours(0, 0, 0, 0);
  document.querySelectorAll('.pr[data-until]').forEach(function (p) {
    var u = p.getAttribute('data-until'); if (u && new Date(u + 'T23:59:59') < today) p.hidden = true;
  });

  // ---- menu: branch switcher, section tabs, search
  var panes = document.querySelectorAll('.mpane');
  if (panes.length) {
    var btabs = document.querySelectorAll('.btab'), q = document.querySelector('.msearch input'), empty = document.querySelector('.mempty');
    var want = new URLSearchParams(location.search).get('b') || store('rp-branch') || panes[0].getAttribute('data-b');
    function showBranch(id) {
      var found = false;
      panes.forEach(function (p) { var on = p.getAttribute('data-b') === id; p.hidden = !on; if (on) found = true; });
      if (!found) return showBranch(panes[0].getAttribute('data-b'));
      btabs.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-b') === id ? 'true' : 'false'); });
      store('rp-branch', id); filter();
    }
    function filter() {
      var term = (q.value || '').trim().toLowerCase(), any = false;
      var pane = document.querySelector('.mpane:not([hidden])');
      pane.querySelectorAll('.mcat').forEach(function (c) {
        var shown = 0;
        c.querySelectorAll('.mi').forEach(function (m) { var ok = !term || m.getAttribute('data-s').indexOf(term) > -1; m.hidden = !ok; if (ok) shown++; });
        c.hidden = !shown; if (shown) any = true;
      });
      empty.hidden = any;
    }
    btabs.forEach(function (b) { b.addEventListener('click', function () { showBranch(b.getAttribute('data-b')); }); });
    q.addEventListener('input', filter);
    showBranch(want);
    if (location.hash) { var tgt = document.querySelector('.mpane:not([hidden]) ' + location.hash); if (tgt) setTimeout(function () { tgt.scrollIntoView(); }, 50); }
    // highlight the section tab you're reading
    if ('IntersectionObserver' in window) {
      var cio = new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          if (!en.isIntersecting) return;
          var id = en.target.id, pane = en.target.closest('.mpane');
          pane.querySelectorAll('.ctab').forEach(function (a) {
            var on = a.getAttribute('href') === '#' + id; a.classList.toggle('on', on);
            if (on) a.parentNode.scrollTo({ left: a.offsetLeft - 24, behavior: 'smooth' });
          });
        });
      }, { rootMargin: '-150px 0px -65% 0px' });
      document.querySelectorAll('.mcat').forEach(function (c) { cio.observe(c); });
    }
    document.querySelectorAll('.ctab').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault(); var el = a.closest('.mpane').querySelector(a.getAttribute('href'));
        if (el) el.scrollIntoView({ behavior: 'smooth' });
      });
    });
  }

  // ---- gallery filter
  document.querySelectorAll('.pill').forEach(function (p) {
    p.addEventListener('click', function () {
      var f = p.getAttribute('data-f');
      document.querySelectorAll('.pill').forEach(function (x) { x.setAttribute('aria-pressed', x === p ? 'true' : 'false'); });
      document.querySelectorAll('.gal a').forEach(function (a) { a.hidden = !(f === 'all' || a.getAttribute('data-c') === f); });
    });
  });

  // ---- lightbox
  var lb = document.querySelector('.lb'), lbImg = lb && lb.querySelector('img'), set = [], idx = 0, last = null;
  function openLb(a) {
    var g = a.getAttribute('data-lb');
    set = [].slice.call(document.querySelectorAll('[data-lb="' + g + '"]')).filter(function (x) { return !x.hidden; });
    idx = set.indexOf(a); last = a; showLb(); lb.hidden = false; lb.querySelector('.lb-x').focus();
  }
  function showLb() { var a = set[idx]; lbImg.src = a.getAttribute('href'); lbImg.alt = a.querySelector('img').alt; }
  function closeLb() { lb.hidden = true; lbImg.src = ''; if (last) last.focus(); }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-lb]'); if (a) { e.preventDefault(); openLb(a); return; }
    if (!lb || lb.hidden) return;
    if (e.target.closest('.lb-x') || e.target === lb) closeLb();
    if (e.target.closest('.lb-next')) { idx = (idx + 1) % set.length; showLb(); }
    if (e.target.closest('.lb-prev')) { idx = (idx - 1 + set.length) % set.length; showLb(); }
  });
  document.addEventListener('keydown', function (e) {
    if (!lb || lb.hidden) return;
    if (e.key === 'Escape') closeLb();
    if (e.key === 'ArrowRight') { idx = (idx + 1) % set.length; showLb(); }
    if (e.key === 'ArrowLeft') { idx = (idx - 1 + set.length) % set.length; showLb(); }
  });
})();
