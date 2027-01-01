(function(){
  // FAQ search: hides questions that don't match what you type.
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
  // Open a question linked by #hash.
  if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t&&t.tagName==='DETAILS')t.open=true;}
})();
