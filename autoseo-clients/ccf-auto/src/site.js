/* CCF Auto preview: map facade, sticky dock, menu close. No carousel (no rails on this site). */
(function(){var d=document;d.documentElement.classList.add('js');
function ready(f){d.readyState!=='loading'?f():d.addEventListener('DOMContentLoaded',f)}
ready(function(){
[].forEach.call(d.querySelectorAll('[data-map]'),function(m){function load(){if(m.__l)return;m.__l=1;var f=d.createElement('iframe');f.src=m.getAttribute('data-map');f.title=m.getAttribute('data-title')||'Map';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';m.insertBefore(f,m.firstChild)}
  if('IntersectionObserver' in window){new IntersectionObserver(function(es,o){if(es[0].isIntersecting){load();o.disconnect()}},{rootMargin:'300px'}).observe(m)}else load()});
var dock=d.querySelector('.dock'),hc=d.querySelector('[data-hero-cta]');
if(dock&&hc&&'IntersectionObserver' in window){new IntersectionObserver(function(es){dock.classList.toggle('off',es[0].isIntersecting)},{threshold:0}).observe(hc)}
[].forEach.call(d.querySelectorAll('.drawer a'),function(a){a.addEventListener('click',function(){var m=a.closest('details');if(m)m.open=false})});
});})();
