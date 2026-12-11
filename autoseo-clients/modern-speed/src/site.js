/* Modern Speed preview site.js: map facade, sticky dock, reel arrows + dots, auto-glide reels (pause on touch/hover, still under reduced motion). */
(function(){var d=document,RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
d.documentElement.classList.add('js');
function ready(f){d.readyState!=='loading'?f():d.addEventListener('DOMContentLoaded',f)}
ready(function(){
/* map: iframe only when the block scrolls near (keeps first load light); the link card stays for no-JS */
[].forEach.call(d.querySelectorAll('[data-map]'),function(m){function load(){if(m.__l)return;m.__l=1;var f=d.createElement('iframe');f.src=m.getAttribute('data-map');f.title=m.getAttribute('data-title')||'Map';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';m.insertBefore(f,m.firstChild)}
  if('IntersectionObserver' in window){new IntersectionObserver(function(es,o){if(es[0].isIntersecting){load();o.disconnect()}},{rootMargin:'300px'}).observe(m)}else load()});
/* sticky dock hides while the page's own hero buttons are on screen */
var dock=d.querySelector('.dock'),hc=d.querySelector('[data-hero-cta]');
if(dock&&hc&&'IntersectionObserver' in window){new IntersectionObserver(function(es){dock.classList.toggle('off',es[0].isIntersecting)},{threshold:0}).observe(hc)}
/* close the menu sheet after a tap on a link */
[].forEach.call(d.querySelectorAll('.menu .sheet a'),function(a){a.addEventListener('click',function(){var m=a.closest('details');if(m)m.open=false})});
/* reel arrows + dots */
[].forEach.call(d.querySelectorAll('[data-reel-ctl]'),function(c){var r=d.getElementById(c.getAttribute('data-reel-ctl'));if(!r)return;
  var n=r.children.length,dots=c.querySelector('.dots');for(var i=0;i<n;i++){dots.appendChild(d.createElement('i'))}
  function mark(){var w=r.children[0]?r.children[0].getBoundingClientRect().width+14:300,k=Math.round(r.scrollLeft/w)%n;[].forEach.call(dots.children,function(x,j){x.className=j===k?'on':''})}
  r.addEventListener('scroll',function(){requestAnimationFrame(mark)},{passive:true});mark();
  function go(dir){var card=r.children[0],w=card?card.getBoundingClientRect().width+14:280;r.__hold&&r.__hold();r.scrollBy({left:dir*w,behavior:RM?'auto':'smooth'})}
  c.querySelector('.prev').addEventListener('click',function(){go(-1)});c.querySelector('.next').addEventListener('click',function(){go(1)})});
});})();
/* continuous glide on carousels: loops with cloned children; vertical page scroll never pauses it;
   only a ~350ms hold or a horizontal drag (dx>8 and dx>dy) pauses; resumes 1.5s after release; no hover pause on touch. */
(function(){var d=document;if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
function ready(f){d.readyState!=='loading'?f():d.addEventListener('DOMContentLoaded',f)}
ready(function(){var rails=[];
[].forEach.call(d.querySelectorAll('.reel'),function(r){
  if(r.scrollWidth<=r.clientWidth+4)return;
  var kids=[].slice.call(r.children);
  kids.forEach(function(k){var c=k.cloneNode(true);c.setAttribute('aria-hidden','true');c.setAttribute('tabindex','-1');c.removeAttribute('id');
    [].forEach.call(c.querySelectorAll('a,button'),function(a){a.setAttribute('tabindex','-1')});r.appendChild(c)});
  r.classList.add('auto');
  var o={r:r,pos:r.scrollLeft,hold:0,vis:false,half:0,speed:+(r.getAttribute('data-speed')||0.035)};
  var measure=function(){o.half=r.children[kids.length].offsetLeft-r.children[0].offsetLeft};measure();addEventListener('resize',measure);
  var hold=function(){o.hold=Date.now()+1500},sx=0,sy=0,touching=false,grab=false,tm=0;r.__hold=function(){o.hold=Date.now()+2500};
  r.addEventListener('touchstart',function(e){var t=e.touches[0];sx=t.clientX;sy=t.clientY;touching=true;grab=false;
    clearTimeout(tm);tm=setTimeout(function(){if(touching){grab=true;o.hold=Infinity}},350)},{passive:true});
  r.addEventListener('touchmove',function(e){var t=e.touches[0],dx=Math.abs(t.clientX-sx),dy=Math.abs(t.clientY-sy);
    if(grab){if(dy>12&&dy>dx*1.5){grab=false;o.hold=0}return}
    if(dx>8&&dx>dy){grab=true;o.hold=Infinity;clearTimeout(tm)}else if(dy>8){clearTimeout(tm)}},{passive:true});
  var end=function(){touching=false;clearTimeout(tm);if(grab){grab=false;hold()}};
  r.addEventListener('touchend',end,{passive:true});r.addEventListener('touchcancel',end,{passive:true});
  r.addEventListener('mousedown',function(){o.hold=Infinity});addEventListener('mouseup',function(){if(o.hold===Infinity&&!touching)hold()});
  if(window.matchMedia&&matchMedia('(hover: hover) and (pointer: fine)').matches){r.addEventListener('mouseenter',function(){o.hold=Infinity});r.addEventListener('mouseleave',function(){hold()})}
  r.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)>Math.abs(e.deltaY))hold()},{passive:true});
  r.addEventListener('focusin',function(){o.hold=Date.now()+4000});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){o.vis=es[0].isIntersecting},{threshold:0}).observe(r);else o.vis=true;
  rails.push(o)});
if(!rails.length)return;
var last=0;
function tick(t){var dt=last?Math.min(64,t-last):16;last=t;
  rails.forEach(function(o){var r=o.r;
    if(!o.vis||d.hidden||Date.now()<o.hold){o.pos=r.scrollLeft;return}
    o.pos+=dt*o.speed;
    if(o.half&&o.pos>=o.half)o.pos-=o.half;
    r.scrollLeft=o.pos});
  requestAnimationFrame(tick)}
requestAnimationFrame(tick)})})();
