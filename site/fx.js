/* FRONTALstudio — kleine, gedeelde effecten: scroll-reveal + equalizer die meebeweegt met typen. */
(function(){
  var d=document,h=d.documentElement; h.classList.add('js');
  var st=d.createElement('style');
  st.textContent='.js .rv{opacity:0;transform:translateY(22px);transition:opacity .7s ease,transform .8s cubic-bezier(.16,1,.3,1)}.js .rv.in{opacity:1;transform:none}'
   +'.eq{display:flex;align-items:flex-end;gap:3px;height:34px;margin:0 0 1.4rem}.eq i{display:block;flex:1;max-width:9px;height:100%;background:currentColor;transform-origin:bottom;transform:scaleY(.18);animation:eqIdle 2.2s ease-in-out infinite alternate;animation-delay:calc(var(--k)*-.19s);scale:1 1;transition:scale .14s}'
   +'.eq.party{height:70px;margin:1.4rem auto}.eq.party i{animation-name:eqParty;animation-duration:.7s}'
   +'@keyframes eqIdle{to{transform:scaleY(.42)}}@keyframes eqParty{0%{transform:scaleY(.2)}100%{transform:scaleY(1)}}'
   +'@media(prefers-reduced-motion:reduce){.js .rv{opacity:1;transform:none;transition:none}.eq i{animation:none}}';
  d.head.appendChild(st);
  var els=d.querySelectorAll('.about,.atelier,.gear,.rv');
  els.forEach(function(e){e.classList.add('rv')});
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')})}
  else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.1});els.forEach(function(e){io.observe(e)})}
  /* equalizers */
  d.querySelectorAll('.eq').forEach(function(eq){
    if(!eq.children.length){var n=eq.classList.contains('party')?28:32;for(var i=0;i<n;i++){var b=d.createElement('i');b.style.setProperty('--k',i);eq.appendChild(b)}}
  });
  var live=d.querySelector('.eq[data-live]');
  if(live){var bars=live.children,t;
    d.addEventListener('input',function(){
      for(var i=0;i<bars.length;i++){bars[i].style.scale='1 '+(1.2+Math.random()*1.9).toFixed(2)}
      clearTimeout(t);t=setTimeout(function(){for(var i=0;i<bars.length;i++)bars[i].style.scale='1 1'},150);
    });
  }
  /* succes: party-equalizer */
  window.frontalParty=function(el){var e=d.createElement('div');e.className='eq party';e.setAttribute('aria-hidden','true');for(var i=0;i<28;i++){var b=d.createElement('i');b.style.setProperty('--k',i);e.appendChild(b)}el.insertBefore(e,el.firstChild)};
})();
