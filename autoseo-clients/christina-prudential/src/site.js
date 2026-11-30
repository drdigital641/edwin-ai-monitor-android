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
/* Quote request helper (no data stored on this site): builds a message, copies it, opens Christina's Facebook.
   p1-cta.js counts the submit as cta_type "quote_form" (data-cta on the form). */
(function(){
  document.querySelectorAll('form[data-quote]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var m={};try{m=JSON.parse(f.getAttribute('data-msg'))}catch(x){}
      var v=function(n){var el=f.elements[n];return el?String(el.value||'').trim():''};
      var lines=[m.msg_hi,m.msg_cover+': '+v('cover'),m.msg_who+': '+v('who')];
      if(v('name'))lines.push(m.msg_name+': '+v('name'));
      lines.push(m.msg_time+': '+v('time'));
      if(v('note'))lines.push(m.msg_note+': '+v('note'));
      var txt=lines.join('\n'),st=f.querySelector('.status'),out=f.querySelector('.out');
      var show=function(ok){st.textContent=ok?m.done:m.fail;if(!ok){out.style.display='block';out.textContent=txt}};
      try{navigator.clipboard.writeText(txt).then(function(){show(true)},function(){show(false)})}catch(x){show(false)}
      window.open(f.getAttribute('data-fb'),'_blank','noopener');
    });
  });
})();
