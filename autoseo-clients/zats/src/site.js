/* ZATS preview site.js: board map tabs, video facades, hero loop, sticky dock, glide rails (Wrapstar behaviour). */
(function(){var d=document,RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
d.documentElement.classList.add('js');
function ready(f){d.readyState!=='loading'?f():d.addEventListener('DOMContentLoaded',f)}
ready(function(){
/* board map: tabs; without JS every panel shows */
[].forEach.call(d.querySelectorAll('[data-board]'),function(b){var pads=b.querySelectorAll('[role=tab]');
  function sel(p){[].forEach.call(pads,function(x){var on=x===p;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;var pn=d.getElementById(x.getAttribute('aria-controls'));if(pn)pn.hidden=!on})}
  [].forEach.call(pads,function(p,i){p.addEventListener('click',function(){sel(p)});
    p.addEventListener('keydown',function(e){var k=e.key,n=null;if(k==='ArrowRight'||k==='ArrowDown')n=pads[(i+1)%pads.length];if(k==='ArrowLeft'||k==='ArrowUp')n=pads[(i+pads.length-1)%pads.length];if(n){e.preventDefault();n.focus();sel(n)}})});
  if(pads.length)sel(pads[0])});
/* video facades: poster + play icon, real video only after a tap */
[].forEach.call(d.querySelectorAll('[data-video]'),function(btn){btn.addEventListener('click',function(){var box=btn.parentNode,v=d.createElement('video');
  v.src=btn.getAttribute('data-video');v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.poster=btn.getAttribute('data-poster')||'';
  box.querySelectorAll('img').forEach?box.querySelectorAll('img').forEach(function(i){i.remove()}):0;btn.remove();box.appendChild(v);var p=v.play();if(p&&p.catch)p.catch(function(){})})});
/* hero loop: muted, starts only when on screen, never under reduced motion */
var hv=d.querySelector('video[data-loop]');
if(hv){if(RM){hv.removeAttribute('autoplay')}else if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){hv.preload='auto';var p=hv.play();if(p&&p.catch)p.catch(function(){})}else hv.pause()})},{threshold:.25}).observe(hv)}}
/* sticky dock hides while the page's own hero buttons are on screen */
var dock=d.querySelector('.dock'),hc=d.querySelector('[data-hero-cta]');
if(dock&&hc&&'IntersectionObserver' in window){new IntersectionObserver(function(es){dock.classList.toggle('off',es[0].isIntersecting)},{threshold:0}).observe(hc)}
/* rail arrows */
[].forEach.call(d.querySelectorAll('[data-rail-ctl]'),function(c){var r=d.getElementById(c.getAttribute('data-rail-ctl'));if(!r)return;
  function go(dir){var card=r.children[0],w=card?card.getBoundingClientRect().width+14:280;r.__hold&&r.__hold();r.scrollBy({left:dir*w,behavior:RM?'auto':'smooth'})}
  c.querySelector('.prev').addEventListener('click',function(){go(-1)});c.querySelector('.next').addEventListener('click',function(){go(1)})});
});})();
/* continuous glide on carousels (Wrapstar reference): loops with cloned children; vertical page scroll never pauses it;
   only a ~350ms hold or a horizontal drag (dx>8 and dx>dy) pauses; resumes 1.5s after release; no hover pause on touch. */
(function(){var d=document;if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
function ready(f){d.readyState!=='loading'?f():d.addEventListener('DOMContentLoaded',f)}
ready(function(){var rails=[];
[].forEach.call(d.querySelectorAll('.glide'),function(r){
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
