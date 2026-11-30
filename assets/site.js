/* Mozaik Film — mozaikfilm.com.tr */
(function () {
  var COLS = ['#6A33A6', '#F0E040', '#9030B0', '#40C0C0', '#40A060', '#F07020', '#3090C0', '#E05080', '#90D030', '#2A7FB0', '#D9457A'];
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;
  var mz = document.getElementById('mz');

  /* ---------- page transition: colour bars flowing left to right without stopping ---------- */
  function phase() { root.style.setProperty('--mzph', -(Date.now() % 900) + 'ms'); }

  function enter() {
    if (!mz) return;
    if (reduce || !root.classList.contains('mz-in')) { root.classList.remove('mz-in'); return; }
    requestAnimationFrame(function () {
      mz.classList.add('out');
      setTimeout(function () { root.classList.remove('mz-in'); mz.classList.remove('out'); }, 650);
    });
  }

  function leave(href) {
    phase();
    mz.offsetWidth;
    mz.classList.add('in');
    try { sessionStorage.setItem('mz', '1'); } catch (e) {}
    setTimeout(function () { location.href = href; }, 480);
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
    leave(u.href);
  });

  window.addEventListener('pageshow', function (e) {
    if (e.persisted && mz) { mz.classList.remove('in', 'out'); root.classList.remove('mz-in'); }
  });
  enter();

  /* ---------- mobile menu ---------- */
  var menu = document.querySelector('.menu'), nav = document.getElementById('nav');
  if (menu && nav) menu.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.textContent = open ? (root.dataset.close || 'Kapat') : (root.dataset.menu || 'Menü');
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
      if (count) count.textContent = (root.dataset.count || '{n} iş gösteriliyor').replace('{n}', n);
    });
  }

  /* ---------- hero mosaic: hover a stone to see the frame inside ---------- */
  var hero = document.querySelector('.mz-hero');
  if (hero) {
    var himg = hero.querySelector('img'), lens = hero.querySelector('.mz-lens');
    var maps = {}, cur = null, hideT;
    function mapFor(src) {
      var u = src.split('?')[0].replace(/\.jpg$/, '.json');
      if (maps[u]) return maps[u];
      maps[u] = { loading: true };
      fetch(u).then(function (r) { return r.json(); }).then(function (d) { d.cells = d.grid.split(','); maps[u] = d; }).catch(function () {});
      return maps[u];
    }
    function at(ev) {
      var m = mapFor(himg.currentSrc || himg.src);
      if (!m || !m.cells) return null;
      var r = himg.getBoundingClientRect();
      var c = Math.floor((ev.clientX - r.left) / r.width * m.cols), w = Math.floor((ev.clientY - r.top) / r.height * m.rows);
      if (c < 0 || w < 0 || c >= m.cols || w >= m.rows) return null;
      var k = m.cells[w * m.cols + c];
      if (k === '' || k == null) return null;
      var p = m.pool[parseInt(k, 16)];
      var hr = hero.getBoundingClientRect();
      return { key: w * m.cols + c, vid: p[0], fx: p[1], name: p[2],
        x: r.left - hr.left + (c + .5) * r.width / m.cols, y: r.top - hr.top + (w + .5) * r.height / m.rows };
    }
    function show(t) {
      clearTimeout(hideT);
      if (cur && cur.key === t.key) return;
      cur = t;
      lens.classList.remove('on');
      lens.style.left = Math.min(Math.max(t.x, 90), hero.clientWidth - 90) + 'px';
      lens.style.top = Math.min(Math.max(t.y, 85), hero.clientHeight - 110) + 'px';
      var i = lens.querySelector('i');
      i.style.backgroundImage = 'url(' + (himg.currentSrc || himg.src).replace(/img\/mozaik-hero[^/]*$/, 'work/') + t.vid + '.jpg)';
      i.style.backgroundPosition = (t.fx * 100) + '% 0';
      lens.querySelector('span').textContent = t.name;
      lens.setAttribute('data-yt', t.vid);
      lens.setAttribute('data-title', t.name);
      lens.setAttribute('aria-label', (root.dataset.play || '{t} videosunu oynat').replace('{t}', t.name));
      lens.hidden = false;
      lens.offsetWidth;
      lens.classList.add('on');
    }
    function hide() { hideT = setTimeout(function () { cur = null; lens.classList.remove('on'); }, 120); }
    himg.addEventListener('mousemove', function (e) { var t = at(e); if (t) show(t); else hide(); });
    himg.addEventListener('mouseleave', function (e) { if (e.relatedTarget !== lens && !lens.contains(e.relatedTarget)) hide(); });
    lens.addEventListener('mouseleave', hide);
    lens.addEventListener('mouseenter', function () { clearTimeout(hideT); });
    himg.addEventListener('click', function (e) { var t = at(e); if (t) { show(t); } });
    mapFor(himg.currentSrc || himg.src);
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

(function(){var a=document.querySelector('.snav a[aria-current=page]');if(!a)return;var w=a.parentNode;if(w.scrollWidth>w.clientWidth){w.scrollLeft=a.offsetLeft-(w.clientWidth-a.offsetWidth)/2;}})();
