/* Signed-out by default: app pages need a sign-in first */
(function(){
  var root=document.currentScript.src.replace(/assets\/auth\.js.*$/,'');
  var path=location.pathname, pub=/(aijm-combined|sign-in|onboarding|style-guide|pricing|privacy|terms|support|portfolio-public)\.html$|\/$/.test(path);
  var signed=false;try{signed=localStorage.getItem('aijm_signed')==='1'}catch(e){}
  if(!signed&&!pub&&window.top===window)location.replace(root+'pages/sign-in.html');
})();
/* Real sign-in state: no prototype toggle. Avatar opens a small account menu with Sign out. */
(function(){
  var root=document.currentScript.src.replace(/assets\/auth\.js.*$/,'');
  function ready(f){document.readyState!=='loading'?f():document.addEventListener('DOMContentLoaded',f)}
  ready(function(){
    var bar=document.querySelector('.authbar');if(bar)bar.setAttribute('hidden','');
    document.querySelectorAll('.av').forEach(function(av){
      av.setAttribute('role','button');av.tabIndex=0;av.setAttribute('aria-haspopup','menu');av.setAttribute('aria-expanded','false');
      var m=document.createElement('div');m.className='acct-menu';m.setAttribute('role','menu');m.hidden=true;
      m.innerHTML='<a role="menuitem" href="'+root+'home.html">My record</a><a role="menuitem" href="'+root+'pages/profile.html">Profile</a><a role="menuitem" href="'+root+'pages/support.html">Help</a><hr><button role="menuitem" type="button" data-signout>Sign out</button>';
      av.parentNode.insertBefore(m,av.nextSibling);
      function toggle(open){m.hidden=!open;av.setAttribute('aria-expanded',open?'true':'false')}
      av.addEventListener('click',function(e){e.stopPropagation();toggle(m.hidden)});
      av.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();toggle(m.hidden)}});
      document.addEventListener('click',function(e){if(!m.contains(e.target))toggle(false)});
      document.addEventListener('keydown',function(e){if(e.key==='Escape')toggle(false)});
      m.querySelector('[data-signout]').addEventListener('click',function(){
        try{localStorage.setItem('aijm_signed','0')}catch(e){}
        location.href=root+'aijm-combined.html';
      });
    });
  });
})();
/* Strip decorative linear gradients and wide tracking left over in inline styles */
(function(){
  function clean(root){
    (root.querySelectorAll?root:document).querySelectorAll('*').forEach(function(e){
      var cs=getComputedStyle(e);
      if(cs.backgroundImage.indexOf('linear-gradient')===0&&!e.closest('[data-keep-gradient]'))e.style.setProperty('background-image','none','important');
      var bi=cs.backgroundImage;
      if(bi.indexOf('radial-gradient')===0&&bi.indexOf('repeating')<0&&!e.closest('[data-keep-gradient],.vinyl,.lb,.label,.disc,.rec,.platter')){
        var ms=bi.match(/rgba?\([^)]*\)/g)||[],c=ms.length?ms[ms.length-1]:'',a=/rgba/.test(c)?parseFloat(c.split(',')[3]):1;
        e.style.setProperty('background-image','none','important');
        if(a>=.5&&(cs.backgroundColor==='rgba(0, 0, 0, 0)'))e.style.setProperty('background-color',c,'important');
      }
      if(cs.filter&&cs.filter.indexOf('blur')>-1)e.style.setProperty('filter','none','important');
      var bt=parseFloat(cs.borderTopWidth),bb=parseFloat(cs.borderBottomWidth);if(bt>=3&&bb<=1.5&&!e.closest('[data-keep-strip]')){e.style.setProperty('border-top-width',bb?bb+'px':'0','important');if(bb)e.style.setProperty('border-top-color',cs.borderBottomColor,'important')}
      var r=e.getBoundingClientRect(),rad=parseFloat(cs.borderTopLeftRadius),bw=parseFloat(cs.borderTopWidth);
      if(r.height&&!e.closest('.ws,.pf,.canvas,[data-keep-radius]')&&cs.display!=='inline'){
        var boxed=bw>0||(cs.backgroundColor!=='rgba(0, 0, 0, 0)'&&cs.backgroundColor!=='transparent');
        if(boxed&&r.height<=44&&r.width<360&&rad>=2&&rad<20&&!/INPUT|TEXTAREA|SELECT|IMG/.test(e.tagName))e.style.setProperty('border-radius','999px','important');
        else if(boxed&&r.height>80&&rad>0&&rad!==16)e.style.setProperty('border-radius','16px','important');
      }
      var ls=parseFloat(cs.letterSpacing),fs=parseFloat(cs.fontSize);
      if(ls>0&&fs&&ls/fs>.06)e.style.setProperty('letter-spacing','.01em','important');
    });
  }
  var t;function later(){clearTimeout(t);t=setTimeout(function(){clean(document)},120)}
  function go(){clean(document);new MutationObserver(later).observe(document.body,{childList:true,subtree:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();
/* Icons on common actions so buttons read at a glance (Hugeicons) */
(function(){
  var ICON={'save':'hgi-bookmark-02','saved':'hgi-bookmark-check-02','edit':'hgi-pencil-edit-02','continue':'hgi-arrow-right-01','open':'hgi-arrow-up-right-01','copy':'hgi-copy-01','share':'hgi-share-08','download':'hgi-download-04','upload':'hgi-upload-04','delete':'hgi-delete-02','remove':'hgi-delete-02','add':'hgi-add-01','search':'hgi-search-01','apply':'hgi-sent','read the story':'hgi-book-open-01','start':'hgi-play','preview':'hgi-view','export':'hgi-file-export','retry':'hgi-refresh'};
  function deco(root){
    (root||document).querySelectorAll('button,a.btn,a[class*="btn"]').forEach(function(b){
      if(b.dataset.ic||b.closest('.ui-seg,[role=tablist],.pills')||b.querySelector('svg,[class*="hgi-"],img'))return;
      var t=(b.textContent||'').replace(/[•·+›→]/g,'').trim().toLowerCase();
      var k=ICON[t]||ICON[t.split(' ')[0]];if(!k||t.length>22)return;
      b.dataset.ic='1';
      b.childNodes.forEach(function(n){if(n.nodeType===3)n.textContent=n.textContent.replace(/^\s*[•·+]\s*/,'')});
      var i=document.createElement('span');i.className='hgi-stroke '+k+' bic';i.setAttribute('aria-hidden','true');
      if(k==='hgi-arrow-right-01'||k==='hgi-arrow-up-right-01')b.appendChild(i);else b.insertBefore(i,b.firstChild);
    });
  }
  function go(){deco();var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(deco,150)}).observe(document.body,{childList:true,subtree:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();
