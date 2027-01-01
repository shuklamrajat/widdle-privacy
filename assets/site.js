(function(){
  // Reveal sections as they scroll into view.
  var els=document.querySelectorAll('.reveal');
  // Only hide what starts below the fold, so nothing can stay hidden. ?still turns it off (used by the screenshot test).
  var still=/[?&]still\b/.test(location.search)||!('IntersectionObserver' in window);
  if(still){els.forEach(function(e){e.classList.add('in')});}
  else{
    var vh=window.innerHeight;
    els.forEach(function(e){if(e.getBoundingClientRect().top<vh)e.classList.add('in');else e.classList.add('pre');});
    setTimeout(function(){els.forEach(function(e){e.classList.add('in')})},4000);
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(e){io.observe(e)});
  }
  // FAQ search: hides questions that don't match.
  document.querySelectorAll('[data-faq-search]').forEach(function(input){
    var box=document.getElementById(input.getAttribute('data-faq-search'));
    var none=box.querySelector('.none');
    input.addEventListener('input',function(){
      var q=input.value.trim().toLowerCase(),shown=0;
      box.querySelectorAll('details').forEach(function(d){
        var hit=!q||d.textContent.toLowerCase().indexOf(q)>-1;
        d.hidden=!hit;if(hit)shown++;
        if(q&&hit)d.open=true;
      });
      none.style.display=shown?'none':'block';
    });
  });
  // Open a FAQ linked by #hash.
  if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t&&t.tagName==='DETAILS')t.open=true;}
  // Gentle tilt on app cards (pointer devices only).
  if(matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches){
    document.querySelectorAll('.appcard').forEach(function(c){
      c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        c.style.transform='translateY(-6px) rotateX('+(-y*5)+'deg) rotateY('+(x*6)+'deg)';});
      c.addEventListener('pointerleave',function(){c.style.transform='';});
    });
  }
  document.documentElement.classList.remove('noscript');
})();
