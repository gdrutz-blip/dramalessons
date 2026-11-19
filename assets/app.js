(function(){
  var d=document,b=d.body;
  function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  var tn=d.getElementById('tn'),tr=d.getElementById('tr'),notes=d.getElementById('notes'),panel=d.getElementById('rpanel'),frame=d.getElementById('rframe');
  if(!tn)return;
  function setNotes(on){notes.hidden=!on;tn.setAttribute('aria-pressed',on);set('dl-notes',on?'1':'0');}
  function setRand(on){
    b.classList.toggle('split',on);panel.hidden=!on;tr.setAttribute('aria-pressed',on);set('dl-rand',on?'1':'0');
    if(on&&!frame.src)frame.src=frame.getAttribute('data-src');
  }
  tn.onclick=function(){setNotes(notes.hidden)};
  tr.onclick=function(){setRand(!b.classList.contains('split'))};
  setNotes(get('dl-notes')==='1');setRand(get('dl-rand')==='1');
  d.querySelectorAll('.copy').forEach(function(c){c.onclick=function(){
    var t=c.getAttribute('data-copy');
    (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).catch(function(){
      var a=d.createElement('textarea');a.value=t;d.body.appendChild(a);a.select();try{d.execCommand('copy')}catch(e){}a.remove();
    }).then(function(){var o=c.textContent;c.textContent='Copied!';setTimeout(function(){c.textContent=o},1200)});
  }});
  d.addEventListener('keydown',function(e){
    if(e.target.tagName==='INPUT'||e.target.tagName==='TEXTAREA'||e.metaKey||e.ctrlKey||e.altKey)return;
    var k=e.key,l=d.querySelectorAll('.bar a.btn');
    if(k==='n'||k==='N')tn.click();
    else if(k==='r'||k==='R')tr.click();
    else if(k==='ArrowLeft'&&l[0]&&l[0].textContent.indexOf('Prev')>-1)location=l[0].href;
    else if(k==='ArrowRight'){var nx=[].filter.call(l,function(a){return a.textContent.indexOf('Next')>-1})[0];if(nx)location=nx.href}
  });
})();
