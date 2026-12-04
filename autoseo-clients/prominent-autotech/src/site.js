/* Prominent Autotech: menu sheet + click-to-load map. Pages work fully without this file. */
(function () {
  var m = document.querySelector('.menu');
  if (m) {
    m.addEventListener('toggle', function () { document.documentElement.style.overflow = m.open ? 'hidden' : ''; });
    m.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { m.open = false; }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && m.open) { m.open = false; } });
  }
  document.querySelectorAll('[data-map]').forEach(function (box) {
    var b = box.querySelector('button');
    if (!b) return;
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = box.getAttribute('data-map');
      f.title = box.getAttribute('data-title') || 'Map';
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      box.innerHTML = '';
      box.appendChild(f);
    });
  });
  var hc = document.querySelector('.hero .ctas, .phero .ctas'), dock = document.querySelector('.dock');
  if (hc && dock && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { dock.classList.toggle('away', es[0].isIntersecting); }).observe(hc);
  }
})();
