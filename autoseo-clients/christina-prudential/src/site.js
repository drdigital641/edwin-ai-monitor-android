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
/* Lead form (Edwin 30 Nov 2026 11:35pm): name, phone, need, preferred language -> opens WhatsApp with the message ready.
   Nothing is stored on this site. p1-cta.js counts the submit as cta_type "form_submit" (data-cta on the form). */
(function(){
  document.querySelectorAll('form[data-quote]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var m={};try{m=JSON.parse(f.getAttribute('data-msg'))}catch(x){}
      var v=function(n){var el=f.elements[n];return el?String(el.value||'').trim():''};
      var st=f.querySelector('.status');
      if(!v('name')){st.textContent=m.need_name;f.elements.name.focus();return}
      var lines=[m.msg_hi,m.msg_name+': '+v('name')];
      if(v('phone'))lines.push(m.msg_phone+': '+v('phone'));
      lines.push(m.msg_need+': '+v('need'),m.msg_lang+': '+v('lang'));
      var url='https://wa.me/'+f.getAttribute('data-wa')+'?text='+encodeURIComponent(lines.join('\n'));
      st.textContent=m.done;
      var w=window.open(url,'_blank','noopener');if(!w)location.href=url;
    });
  });
})();
