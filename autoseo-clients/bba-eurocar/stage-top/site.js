(function(){
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // menu: close when a link is chosen or Escape pressed
  var m = document.querySelector('.menu');
  if (m) {
    m.addEventListener('click', function(e){ if (e.target.closest('a')) m.removeAttribute('open'); });
    document.addEventListener('keydown', function(e){ if (e.key === 'Escape') m.removeAttribute('open'); });
  }
  // rails: arrows, dots, swipe (native scroll), auto-slide that pauses on hover/touch/focus, still under reduced motion
  document.querySelectorAll('[data-rail]').forEach(function(r){
    var t = r.querySelector('.rail-track'), items = t ? t.children : [], dots = r.querySelector('.dots');
    if (!t || items.length < 2) return;
    var idx = 0, paused = false, timer = null;
    function step(){ return items[0].getBoundingClientRect().width + 12; }
    function per(){ return Math.max(1, Math.round(t.clientWidth / step())); }
    function pages(){ return Math.max(1, items.length - per() + 1); }
    function go(i){ idx = (i + pages()) % pages(); t.scrollTo({left: idx * step(), behavior: reduce ? 'auto' : 'smooth'}); mark(); }
    function mark(){ if (!dots) return; [].forEach.call(dots.children, function(d, k){ d.setAttribute('aria-current', k === idx ? 'true' : 'false'); }); }
    function build(){
      if (!dots) return; dots.innerHTML = '';
      for (var k = 0; k < pages(); k++) { var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', (r.dataset.slideLabel || 'Slide') + ' ' + (k + 1)); (function(k){ b.addEventListener('click', function(){ go(k); }); })(k); dots.appendChild(b); }
      mark();
    }
    var p = r.querySelector('.prev'), n = r.querySelector('.next');
    p && p.addEventListener('click', function(){ go(idx - 1); });
    n && n.addEventListener('click', function(){ go(idx + 1); });
    var st; t.addEventListener('scroll', function(){ clearTimeout(st); st = setTimeout(function(){ idx = Math.min(pages() - 1, Math.round(t.scrollLeft / step())); mark(); }, 80); }, {passive: true});
    ['mouseenter', 'touchstart', 'focusin', 'pointerdown'].forEach(function(ev){ r.addEventListener(ev, function(){ paused = true; }, {passive: true}); });
    r.addEventListener('mouseleave', function(){ paused = false; });
    build(); window.addEventListener('resize', build);
    if (!reduce) timer = setInterval(function(){ if (!paused && !document.hidden) go(idx + 1); }, 4800);
  });
})();
