/* Christina Ang preview: header border on scroll + floating CTA shown only when the hero CTA is off screen. No content is rendered here. */
(function(){
  var hd=document.querySelector('.hd'),fl=document.querySelector('.float'),hc=document.querySelector('[data-hero-cta]');
  function onScroll(){if(hd)hd.classList.toggle('scrolled',window.scrollY>8)}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();
  if(fl){
    if(hc&&'IntersectionObserver' in window){new IntersectionObserver(function(e){fl.classList.toggle('show',!e[0].isIntersecting)}).observe(hc)}
    else{var t=function(){fl.classList.toggle('show',window.scrollY>320)};window.addEventListener('scroll',t,{passive:true});t()}
  }
  document.addEventListener('click',function(e){var m=document.querySelector('.menu[open]');if(m&&!m.contains(e.target))m.removeAttribute('open')});
})();
