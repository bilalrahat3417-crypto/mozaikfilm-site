/* Mozaik Film — mozaikfilm.com.tr */
(function () {
  var COLS = ['#6A33A6', '#F0E040', '#9030B0', '#40C0C0', '#40A060', '#F07020', '#3090C0', '#E05080', '#90D030', '#2A7FB0', '#D9457A'];
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;
  var mz = document.getElementById('mz');
  var DUR = 320, SPREAD = 380;

  /* ---------- mosaic page transition ---------- */
  function build(ox, oy) {
    var w = window.innerWidth, h = window.innerHeight;
    var size = Math.max(w, h) / 12;
    var c = Math.ceil(w / size), r = Math.ceil(h / size);
    mz.style.gridTemplateColumns = 'repeat(' + c + ',1fr)';
    mz.style.gridTemplateRows = 'repeat(' + r + ',1fr)';
    var max = Math.hypot(Math.max(ox, w - ox), Math.max(oy, h - oy)) || 1;
    var html = '';
    for (var y = 0; y < r; y++) {
      for (var x = 0; x < c; x++) {
        var cx = (x + .5) * w / c, cy = (y + .5) * h / r;
        var d = Math.round(Math.hypot(cx - ox, cy - oy) / max * SPREAD + Math.random() * 90);
        html += '<i style="--tc:' + COLS[(Math.random() * COLS.length) | 0] + ';--d:' + d + 'ms"></i>';
      }
    }
    mz.innerHTML = html;
  }

  function enter() {
    if (!mz) return;
    if (reduce || !root.classList.contains('mz-in')) { root.classList.remove('mz-in'); return; }
    var p = {};
    try { p = JSON.parse(sessionStorage.getItem('mzp') || '{}'); sessionStorage.removeItem('mzp'); } catch (e) {}
    build(p.x != null ? p.x * innerWidth : innerWidth / 2, p.y != null ? p.y * innerHeight : innerHeight / 2);
    mz.classList.add('cover');
    mz.querySelectorAll('i').forEach(function (t) { t.style.transition = 'none'; });
    mz.offsetWidth; // reflow
    mz.classList.add('ready');
    mz.querySelectorAll('i').forEach(function (t) { t.style.transition = ''; });
    mz.offsetWidth;
    requestAnimationFrame(function () {
      mz.classList.remove('cover');
      setTimeout(function () { root.classList.remove('mz-in'); mz.innerHTML = ''; mz.classList.remove('ready'); }, DUR + SPREAD + 120);
    });
  }

  function leave(href, ev) {
    var x = ev && ev.clientX ? ev.clientX : innerWidth / 2, y = ev && ev.clientY ? ev.clientY : innerHeight / 2;
    build(x, y);
    mz.offsetWidth;
    mz.classList.add('cover');
    try {
      sessionStorage.setItem('mzp', JSON.stringify({ x: x / innerWidth, y: y / innerHeight }));
      sessionStorage.setItem('mz', '1');
    } catch (e) {}
    setTimeout(function () { location.href = href; }, DUR + SPREAD + 60);
  }

  document.addEventListener('click', function (e) {
    if (reduce || !mz || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest('a[href]');
    if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
    var u = new URL(a.href, location.href);
    if (u.origin !== location.origin) return;
    if (u.pathname === location.pathname && u.hash) return;
    if (/\.(jpg|png|pdf|mp4)$/i.test(u.pathname)) return;
    e.preventDefault();
    leave(u.href, e);
  });

  window.addEventListener('pageshow', function (e) {
    if (e.persisted && mz) { mz.classList.remove('cover'); mz.innerHTML = ''; root.classList.remove('mz-in'); }
  });
  enter();

  /* ---------- mobile menu ---------- */
  var menu = document.querySelector('.menu'), nav = document.getElementById('nav');
  if (menu && nav) menu.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.textContent = open ? 'Kapat' : 'Menü';
  });

  /* ---------- video lightbox (YouTube) ---------- */
  var lb = document.getElementById('lb');
  function openVideo(id, title) {
    if (!lb) return;
    lb.querySelector('.frame').innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id +
      '?autoplay=1&rel=0&modestbranding=1" title="' + (title || 'Video') +
      '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
    lb.querySelector('.cap').textContent = title || '';
    lb.showModal();
  }
  function closeVideo() { lb.close(); }
  if (lb) {
    lb.addEventListener('close', function () { lb.querySelector('.frame').innerHTML = ''; });
    lb.querySelector('.x').addEventListener('click', closeVideo);
    lb.addEventListener('click', function (e) { if (e.target === lb) closeVideo(); });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-yt]');
    if (!b) return;
    e.preventDefault();
    openVideo(b.getAttribute('data-yt'), b.getAttribute('data-title'));
  });

  /* ---------- work filters ---------- */
  var filters = document.querySelector('.filters');
  if (filters) {
    var items = document.querySelectorAll('.works .work');
    var count = document.querySelector('.count');
    filters.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      filters.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var k = b.getAttribute('data-k'), n = 0;
      items.forEach(function (it) {
        var show = k === 'all' || it.getAttribute('data-k').split(' ').indexOf(k) > -1;
        it.hidden = !show; if (show) n++;
      });
      if (count) count.textContent = n + ' iş gösteriliyor';
    });
  }

  /* ---------- lazy loops + instagram ---------- */
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (ents) {
    ents.forEach(function (en) {
      var v = en.target;
      if (v.tagName === 'VIDEO') {
        if (en.isIntersecting) {
          if (!v.src && v.dataset.src) v.src = v.dataset.src;
          if (!reduce) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        } else v.pause();
      } else if (en.isIntersecting && v.id === 'ig') {
        io.unobserve(v);
        var s = document.createElement('script');
        s.async = true; s.src = 'https://www.instagram.com/embed.js';
        document.body.appendChild(s);
      }
    });
  }, { rootMargin: '300px 0px' }) : null;
  document.querySelectorAll('video[data-src]').forEach(function (v) {
    if (io) io.observe(v); else v.src = v.dataset.src;
  });
  var ig = document.getElementById('ig');
  if (ig && io) io.observe(ig);
})();
