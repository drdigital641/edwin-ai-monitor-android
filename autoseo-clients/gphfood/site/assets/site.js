/* LNP Pontian Flavor (gphfood) site JS, 30 Nov 2026. No libraries. Content is visible without JS. */
(function(){var d=document,R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function ready(f){d.readyState!=='loading'?f():d.addEventListener('DOMContentLoaded',f)}
ready(function(){
/* header: transparent over the hero, solid after 24px */
var bar=d.querySelector('.bar.over');if(bar){var sol=function(){bar.classList.toggle('solid',(window.scrollY||0)>24)};sol();addEventListener('scroll',sol,{passive:true})}
/* phone dock hidden while the hero buttons are on screen */
var hc=d.querySelector('.hero-cta'),dock=d.getElementById('dock');
if(hc&&dock&&'IntersectionObserver' in window){new IntersectionObserver(function(es){dock.classList.toggle('off',es[0].isIntersecting)},{threshold:0}).observe(hc)}
/* menu sheet */
var sh=d.getElementById('sheet'),op=d.getElementById('mopen'),cl=d.getElementById('mclose');
function setS(o){if(!sh)return;sh.hidden=!o;op&&op.setAttribute('aria-expanded',o?'true':'false');d.documentElement.style.overflow=o?'hidden':'';if(o&&cl)cl.focus();else if(op)op.focus()}
op&&op.addEventListener('click',function(){setS(true)});cl&&cl.addEventListener('click',function(){setS(false)});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&sh&&!sh.hidden)setS(false)});
/* reels: tap opens the full clip, uncropped, with sound */
var dl=d.getElementById('vdlg');
if(dl){var v=dl.querySelector('video');
d.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.reel');if(!b)return;
  v.poster=(b.querySelector('img')||{}).src||'';v.src=b.getAttribute('data-src');v.muted=false;
  if(dl.showModal)dl.showModal();else dl.setAttribute('open','');var p=v.play();p&&p.catch&&p.catch(function(){})});
function shut(){v.pause();v.removeAttribute('src');v.load();if(dl.close)dl.close();else dl.removeAttribute('open')}
dl.querySelector('.vclose').addEventListener('click',shut);dl.addEventListener('cancel',function(){v.pause()});
dl.addEventListener('click',function(e){if(e.target===dl)shut()})}
/* food rail: Wrapstar reference glide. Continuous autoplay, finger-draggable; vertical page scroll never pauses it;
   a hold or a sideways drag pauses it; it resumes 1.5 s after release. Still under prefers-reduced-motion. */
if(R)return;var rails=[];
[].forEach.call(d.querySelectorAll('.glide'),function(r){
  if(r.scrollWidth<=r.clientWidth+4)return;
  var kids=[].slice.call(r.children);
  kids.forEach(function(k){var c=k.cloneNode(true);c.setAttribute('aria-hidden','true');
    [].forEach.call(c.querySelectorAll('a,button'),function(a){a.setAttribute('tabindex','-1')});r.appendChild(c)});
  r.classList.add('auto');
  var o={r:r,pos:r.scrollLeft,hold:0,vis:false,half:0,speed:+(r.getAttribute('data-speed')||0.035)};
  var measure=function(){o.half=r.children[kids.length].offsetLeft-r.children[0].offsetLeft};measure();addEventListener('resize',measure);
  var resume=function(){o.hold=Date.now()+1500},sx=0,sy=0,touching=false,grab=false,tm=0;
  r.addEventListener('touchstart',function(e){var t=e.touches[0];sx=t.clientX;sy=t.clientY;touching=true;grab=false;
    clearTimeout(tm);tm=setTimeout(function(){if(touching){grab=true;o.hold=Infinity}},350)},{passive:true});
  r.addEventListener('touchmove',function(e){var t=e.touches[0],dx=Math.abs(t.clientX-sx),dy=Math.abs(t.clientY-sy);
    if(grab){if(dy>12&&dy>dx*1.5){grab=false;o.hold=0}return}
    if(dx>8&&dx>dy){grab=true;o.hold=Infinity;clearTimeout(tm)}else if(dy>8){clearTimeout(tm)}},{passive:true});
  var end=function(){touching=false;clearTimeout(tm);if(grab){grab=false;resume()}};
  r.addEventListener('touchend',end,{passive:true});r.addEventListener('touchcancel',end,{passive:true});
  r.addEventListener('mousedown',function(){o.hold=Infinity});addEventListener('mouseup',function(){if(o.hold===Infinity&&!touching)resume()});
  r.addEventListener('mouseenter',function(){o.hold=Infinity});r.addEventListener('mouseleave',resume);
  r.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)>Math.abs(e.deltaY))resume()},{passive:true});
  r.addEventListener('focusin',function(){o.hold=Infinity});r.addEventListener('focusout',resume);
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){o.vis=es[0].isIntersecting},{threshold:0}).observe(r);else o.vis=true;
  rails.push(o)});
if(!rails.length)return;var last=0;
function tick(t){var dt=last?Math.min(64,t-last):16;last=t;
  rails.forEach(function(o){var r=o.r;
    if(!o.vis||d.hidden||Date.now()<o.hold){o.pos=r.scrollLeft;if(o.half&&o.pos>=o.half){o.pos-=o.half;r.scrollLeft=o.pos}return}
    o.pos+=dt*o.speed;if(o.half&&o.pos>=o.half)o.pos-=o.half;r.scrollLeft=o.pos});
  requestAnimationFrame(tick)}
requestAnimationFrame(tick)})})();
