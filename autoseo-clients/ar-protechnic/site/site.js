/* AR Protechnic site script: menu sheet, floating bar, quote carousel. Content is readable with JS off. */
(function () {
  var d = document, reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // menu sheet
  var burger = d.querySelector('.burger'), sheet = d.getElementById('sheet');
  if (burger && sheet) {
    var x = sheet.querySelector('.sheet-x');
    var open = function (o) { sheet.hidden = !o; burger.setAttribute('aria-expanded', o ? 'true' : 'false'); d.body.style.overflow = o ? 'hidden' : ''; if (o && x) x.focus(); };
    burger.addEventListener('click', function () { open(true); });
    if (x) x.addEventListener('click', function () { open(false); burger.focus(); });
    sheet.addEventListener('click', function (e) { if (e.target === sheet) open(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sheet.hidden) open(false); });
  }
  // floating bar hides while the hero buttons are on screen
  var bar = d.querySelector('.bar'), heroCta = d.querySelector('[data-hero-cta]');
  if (bar && heroCta && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { bar.classList.toggle('off', es[0].isIntersecting); }).observe(heroCta);
  }
  // quote carousel: auto-slide, pause on hover/touch/focus, resume 1.5s after release, dots + arrows, swipe via scroll-snap
  d.querySelectorAll('[data-carousel]').forEach(function (c) {
    var track = c.querySelector('.q-track'), cards = [].slice.call(track.children), dots = [].slice.call(c.querySelectorAll('.dot'));
    var i = 0, timer = null, held = false, resumeT = null;
    function go(n, smooth) {
      i = (n + cards.length) % cards.length;
      track.scrollTo({ left: cards[i].offsetLeft - track.offsetLeft, behavior: smooth === false || reduce ? 'auto' : 'smooth' });
      mark();
    }
    function mark() { dots.forEach(function (b, k) { b.setAttribute('aria-current', k === i ? 'true' : 'false'); }); }
    function stop() { clearInterval(timer); timer = null; }
    function start() { if (reduce || held || timer) return; timer = setInterval(function () { go(i + 1); }, 6000); }
    function hold() { held = true; stop(); clearTimeout(resumeT); }
    function release() { held = false; clearTimeout(resumeT); resumeT = setTimeout(start, 1500); }
    dots.forEach(function (b, k) { b.addEventListener('click', function () { go(k); }); });
    c.querySelector('.q-prev').addEventListener('click', function () { go(i - 1); });
    c.querySelector('.q-next').addEventListener('click', function () { go(i + 1); });
    c.addEventListener('mouseenter', hold); c.addEventListener('mouseleave', release);
    track.addEventListener('touchstart', hold, { passive: true }); track.addEventListener('touchend', release, { passive: true });
    c.addEventListener('focusin', hold); c.addEventListener('focusout', release);
    var st = null;
    track.addEventListener('scroll', function () {
      clearTimeout(st);
      st = setTimeout(function () {
        var best = 0, bd = 1e9;
        cards.forEach(function (el, k) { var dd = Math.abs(el.offsetLeft - track.offsetLeft - track.scrollLeft); if (dd < bd) { bd = dd; best = k; } });
        i = best; mark();
      }, 80);
    }, { passive: true });
    mark();
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { if (es[0].isIntersecting) start(); else stop(); }).observe(c);
    } else start();
  });
})();
