window.__aijmNoise=function(ms){for(var i=0;i<ms.length;i++){var m=ms[i],e=m.target.nodeType===1?m.target:m.target.parentElement;if(m.type==='characterData')continue;if(!e||!e.closest||!e.closest('#tabs,.proto-stage,.hs-rec,#hRail,.scene,.ajm-dot,.ajm-ring'))return false}return true};
/* Signed-out by default: app pages need a sign-in first */
(function(){
  var root=document.currentScript.src.replace(/assets\/js\/auth\.js.*$/,'');
  var path=location.pathname, pub=/(home|landing|sign-in|onboarding|style-guide|pricing|privacy|terms|support|portfolio-public)\.html$|\/$/.test(path);
  var signed=false;try{signed=localStorage.getItem('aijm_signed')==='1'}catch(e){}
  if(!signed&&!pub&&window.top===window)location.replace(root+'pages/sign-in.html');
})();
/* Real sign-in state: no prototype toggle. Avatar opens a small account menu with Sign out. */
(function(){
  var root=document.currentScript.src.replace(/assets\/js\/auth\.js.*$/,'');
  function ready(f){document.readyState!=='loading'?f():document.addEventListener('DOMContentLoaded',f)}
  ready(function(){
    var bar=document.querySelector('.authbar');if(bar)bar.setAttribute('hidden','');
    document.querySelectorAll('.av, .topbar .avatar').forEach(function(av){
      av.setAttribute('role','button');av.tabIndex=0;av.setAttribute('aria-haspopup','menu');av.setAttribute('aria-expanded','false');
      var m=document.createElement('div');m.className='acct-menu';m.setAttribute('role','menu');m.hidden=true;
      m.innerHTML='<a role="menuitem" href="'+root+'home.html#my-record">My record</a><a role="menuitem" href="'+root+'pages/profile.html">Profile</a><a role="menuitem" href="'+root+'pages/faq.html">FAQ</a><hr><button role="menuitem" type="button" data-signout>Sign out</button>';
      av.parentNode.insertBefore(m,av.nextSibling);
      function toggle(open){m.hidden=!open;av.setAttribute('aria-expanded',open?'true':'false')}
      av.addEventListener('click',function(e){e.stopPropagation();toggle(m.hidden)});
      av.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();toggle(m.hidden)}});
      document.addEventListener('click',function(e){if(!m.contains(e.target))toggle(false)});
      document.addEventListener('keydown',function(e){if(e.key==='Escape')toggle(false)});
      m.querySelector('[data-signout]').addEventListener('click',function(){
        try{localStorage.setItem('aijm_signed','0')}catch(e){}
        location.href=root+"home.html";
      });
    });
  });
})();
/* Strip decorative linear gradients and wide tracking left over in inline styles */
(function(){
  function clean(root){
    (root.querySelectorAll?root:document).querySelectorAll('*').forEach(function(e){
      var cs=getComputedStyle(e);
      if(cs.backgroundImage.indexOf('linear-gradient')===0&&!e.closest('[data-keep-gradient],.room'))e.style.setProperty('background-image','none','important');
      var bi=cs.backgroundImage;
      if(bi.indexOf('radial-gradient')===0&&bi.indexOf('repeating')<0&&!e.closest('[data-keep-gradient],.vinyl,.lb,.label,.disc,.rec,.platter,.room')){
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
      if(ls>0&&fs&&ls/fs>.06&&!e.closest('svg'))e.style.setProperty('letter-spacing','.01em','important');
    });
  }
  var t;function later(){clearTimeout(t);t=setTimeout(function(){clean(document)},120)}
  function go(){clean(document);document.documentElement.classList.add('aijm-ready');new MutationObserver(function(ms){if(window.__aijmNoise&&__aijmNoise(ms))return;later()}).observe(document.body,{childList:true,subtree:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();
/* Icons on common actions so buttons read at a glance (Hugeicons) */
(function(){
  var ICON={'save':'hgi-bookmark-02','saved':'hgi-bookmark-check-02','edit':'hgi-pencil-edit-02','continue':'hgi-arrow-right-01','open':'hgi-arrow-up-right-01','copy':'hgi-copy-01','share':'hgi-share-08','download':'hgi-download-04','upload':'hgi-upload-04','delete':'hgi-delete-02','remove':'hgi-delete-02','add':'hgi-add-01','search':'hgi-search-01','apply':'hgi-sent','read the story':'hgi-book-open-01','preview':'hgi-view','export':'hgi-file-export','retry':'hgi-refresh'};
  function deco(root){
    (root||document).querySelectorAll('button,a.btn,a[class*="btn"]').forEach(function(b){
      if(b.dataset.ic||b.closest('.ui-seg,[role=tablist],.pills')||b.querySelector('svg,[class*="hgi-"],img'))return;
      var t=(b.textContent||'').replace(/[•·+›→]/g,'').trim().toLowerCase();
      var fw=t.split(' ')[0];var k=ICON[t]||(['save','edit','copy','share','download','upload','delete','remove','add','search','preview','export','retry','open','continue'].indexOf(fw)>-1&&t.indexOf('open to')!==0?ICON[fw]:null);if(!k||t.length>22)return;
      b.dataset.ic='1';
      b.childNodes.forEach(function(n){if(n.nodeType===3)n.textContent=n.textContent.replace(/^\s*[•·+]\s*/,'').replace(/\s*[→›↗]\s*$/,'')});
      var i=document.createElement('span');i.className='hgi-stroke '+k+' bic';i.setAttribute('aria-hidden','true');
      if(k==='hgi-arrow-right-01'||k==='hgi-arrow-up-right-01')b.appendChild(i);else b.insertBefore(i,b.firstChild);
    });
  }
  function go(){deco();var t;new MutationObserver(function(ms){if(window.__aijmNoise&&__aijmNoise(ms))return;clearTimeout(t);t=setTimeout(deco,150)}).observe(document.body,{childList:true,subtree:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();

/* App pages: text links that act as actions become real buttons */
(function(){
  var path=location.pathname;
  if(/landing|aijm-combined|portfolio-public|sign-in|index\.html$|\/$/.test(path)&&!/home\.html/.test(path))return;
  document.documentElement.classList.add('app');
  var SKIP='.sidebar,nav,header,footer,.topbar,.crumb,.crumbs,.breadcrumb,.ptabs,.ui-tabs,.ui-seg,[role=tablist],.pf,.canvas,.livelink,[data-keep-link]';
  function conv(){
    document.querySelectorAll('main a, .ws a, .wrap a').forEach(function(a){
      if(a.dataset.btnd||a.closest(SKIP))return;
      var c=a.className||'';if(/ui-btn|btn|cta|card|tile|chip|pill|wm|logo|tab|route-card/.test(c))return;
      if(a.querySelector('div,h1,h2,h3,h4,img,svg:not(.bic),p'))return;
      var t=(a.textContent||'').trim();if(t.length<2||t.length>34)return;
      var p=a.parentElement;if(!p)return;
      var rest=(p.textContent||'').replace(a.textContent,'').trim();
      var arrow=/[→›↗]$/.test(t);
      if(p.tagName==='P'&&rest.length>3&&!arrow)return;
      if(/^(LI)$/.test(p.tagName)&&rest.length>3&&!arrow)return;
      a.dataset.btnd='1';a.classList.add('ui-btn','ui-btn--secondary','ui-btn--sm');
      a.childNodes.forEach(function(n){if(n.nodeType===3)n.textContent=n.textContent.replace(/\s*[→›↗]\s*$/,'')});
      if(!a.querySelector('[class*="hgi-"]')){var i=document.createElement('span');i.className='hgi-stroke '+(a.target==='_blank'||/^https?:/.test(a.getAttribute('href')||'')?'hgi-arrow-up-right-01':'hgi-arrow-right-01')+' bic';i.setAttribute('aria-hidden','true');a.appendChild(i)}
    });
    document.querySelectorAll('button.textbtn,button.link,.ui-btn--quiet').forEach(function(b){if(!b.closest(SKIP)){b.classList.remove('ui-btn--quiet','textbtn','link');b.classList.add('ui-btn','ui-btn--secondary','ui-btn--sm')}});
  }
  function go(){conv();var t;new MutationObserver(function(ms){if(window.__aijmNoise&&__aijmNoise(ms))return;clearTimeout(t);t=setTimeout(conv,160)}).observe(document.body,{childList:true,subtree:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();

/* Section reveal: each top-level section eases in once when it scrolls into view */
(function(){
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  function go(){
    var els=document.querySelectorAll('main > section, .home-view > section, .wrap > section, footer');
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.06});
    els.forEach(function(el){var r=el.getBoundingClientRect();if(r.top<innerHeight)return;el.classList.add('aijm-rv');io.observe(el)});
  }
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();

/* One arrow family: any text arrow left in the UI becomes the matching Hugeicon */
(function(){
  var MAP={'→':'hgi-arrow-right-01','›':'hgi-arrow-right-01','←':'hgi-arrow-left-01','‹':'hgi-arrow-left-01','↗':'hgi-arrow-up-right-01'};
  var RE=/[→›←‹↗]/;
  function fix(root){
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
      if(!RE.test(n.nodeValue))return 2;var p=n.parentNode;if(!p||/^(SCRIPT|STYLE|TEXTAREA|INPUT|TITLE|text|textPath|tspan)$/i.test(p.nodeName)||p.isContentEditable)return 2;return 1}});
    var list=[];while(w.nextNode())list.push(w.currentNode);
    list.forEach(function(n){
      var frag=document.createDocumentFragment();
      n.nodeValue.split(/([→›←‹↗])/).forEach(function(part){
        if(MAP[part]){var s=document.createElement('span');s.className='hgi-stroke '+MAP[part]+' aijm-arr';s.setAttribute('aria-hidden','true');frag.appendChild(s)}
        else if(part)frag.appendChild(document.createTextNode(part));
      });
      n.parentNode.replaceChild(frag,n);
    });
  }
  function go(){fix(document.body);var t;new MutationObserver(function(ms){if(window.__aijmNoise&&__aijmNoise(ms))return;clearTimeout(t);t=setTimeout(function(){fix(document.body)},120)}).observe(document.body,{childList:true,subtree:true,characterData:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();

/* Minimum readable size: text under 13px is lifted to 14px (record art keeps its own sizes) */
(function(){
  var SKIP='.vinyl,.lb,.label,.disc,.rec,.platter,.room,.proto-stage,.lvinyl,svg,.tcard-art,.pf-photo,.sleeve,.mini,.qr,.st .mgrid,.st .tpl,[data-keep-size]';
  function lift(){document.querySelectorAll('body *').forEach(function(e){
    if(!e.firstChild||e.children.length>3||e.closest(SKIP))return;
    var has=false;e.childNodes.forEach(function(n){if(n.nodeType===3&&n.textContent.trim())has=true});if(!has)return;
    var fs=parseFloat(getComputedStyle(e).fontSize);if(fs&&fs<12)e.style.setProperty('font-size','12px','important');
  })}
  var t;function go(){lift();new MutationObserver(function(ms){if(window.__aijmNoise&&__aijmNoise(ms))return;clearTimeout(t);t=setTimeout(lift,200)}).observe(document.body,{childList:true,subtree:true})}
  document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go);
})();

/* Sidebar keeps the open/collapsed state the person chose, across pages */
(function(){
  if (/home\.html/.test(location.pathname)) return;
  function apply(){
    var on = false; try { on = localStorage.getItem('aijm_rail') === '1'; } catch (e) {}
    if (!document.body) return;
    document.body.classList.toggle('rail', on);
    var cb = document.getElementById('collapseBtn'); if (cb) cb.setAttribute('aria-pressed', String(on));
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply); else apply();
  document.addEventListener('click', function(e){
    var b = e.target.closest && e.target.closest('#collapseBtn'); if (!b) return;
    setTimeout(function(){ try { localStorage.setItem('aijm_rail', document.body.classList.contains('rail') ? '1' : '0'); } catch (e) {} }, 0);
  });
})();

(function(){if(!matchMedia('(hover:hover) and (pointer:fine)').matches)return;function go(){var d=document.createElement('div'),r=document.createElement('div');d.className='ajm-dot';r.className='ajm-ring';document.body.append(d,r);document.documentElement.classList.add('ajm-cur');var x=-99,y=-99,rx=-99,ry=-99;addEventListener('mousemove',function(e){x=e.clientX;y=e.clientY;d.style.transform='translate('+x+'px,'+y+'px)';var t=e.target.closest&&e.target.closest('a,button,[role=button],label,select,summary,input,textarea');r.classList.toggle('on',!!t)},{passive:true});(function f(){rx+=(x-rx)*.2;ry+=(y-ry)*.2;r.style.transform='translate('+rx+'px,'+ry+'px)';requestAnimationFrame(f)})();document.addEventListener('mouseleave',function(){x=y=-99})}document.readyState!=='loading'?go():document.addEventListener('DOMContentLoaded',go)})();

/* ===== One navigation: same menu + top bar on every signed-in page ===== */
(function(){
  var signed=false;try{signed=localStorage.getItem('aijm_signed')==='1'}catch(e){}
  if(!signed)return;
  var me=document.querySelector('script[src*="assets/js/auth.js"]');if(!me)return;
  var root=me.src.replace(/assets\/js\/auth\.js.*$/,'');
  var P=root+'pages/',H=root+'home.html';
  var MENU=[
    {g:'Home',k:'',items:[['Home',H+'#home','home-01'],['Quick overview',P+'overview.html','dashboard-square-02'],['Progress',P+'progress.html','chart-increase']]},
    {g:'Get hired',k:'A',items:[['Find jobs',H+'#find','job-search'],['CV & letters',H+'#improve','file-edit'],['Applications',H+'#my-record','check-list'],['Interview prep',H+'#interview','bubble-chat'],['Offer & salary',H+'#salary','dollar-circle'],['Remote jobs',P+'remote-jobs.html','globe-02'],['Talent marketplace',P+'marketplace.html','store-01']]},
    {g:'Build identity',k:'B',items:[['Profile',P+'profile.html','user'],['LinkedIn',P+'linkedin.html','linkedin-01'],['Portfolio Studio',P+'studio.html','album-02'],['Portfolios',P+'portfolios.html','image-02']]},
    {g:'Learning',k:'L',items:[['Courses',P+'courses.html','mortarboard-02'],['Career news',P+'career-news.html','news']]},
    {g:'Account and support',k:'',items:[['Pricing',P+'pricing.html','credit-card'],['Purchase history',P+'purchases.html','invoice-01'],['Settings',P+'settings.html','settings-02'],['Contact us',P+'contact.html','mail-01'],['FAQ',P+'faq.html','help-square']]}
  ];
  var here=location.pathname.split('/').pop()||'home.html',hash=location.hash;
  function isHere(u){var a=document.createElement('a');a.href=u;var f=a.pathname.split('/').pop();if(f!==here)return false;return f!=='home.html'||a.hash===(hash||'#home')}
  var cur=null;MENU.forEach(function(g){g.items.forEach(function(it){if(!cur&&isHere(it[1]))cur={g:g.g,t:it[0]}})});
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
  function run(){
    var page=here.replace('.html','');
    if(page==='portfolio-public'||page==='sign-in'||page==='onboarding'||page==='home'||page==='quiz')return;
    if(document.getElementById('sidebar'))return; /* page already has the shared sidebar + top bar */
    /* drawer */
    var html='<div class="uni-head"><a class="uni-wm" href="'+H+'"><img src="'+root+'assets/images/logo-mark.svg" alt="" width="28" height="28"><span>AI Job <em>Mixer</em></span></a><button class="uni-x" type="button" aria-label="Close menu"><span class="hgi-stroke hgi-cancel-01" aria-hidden="true"></span></button></div>'+
      '<a class="uni-rec" href="'+H+'#my-record"><span class="uni-disc" aria-hidden="true"></span><span><b>My record</b><small>Your listening room</small></span></a>';
    MENU.forEach(function(g){html+='<nav aria-label="'+esc(g.g)+'"><p>'+(g.k?'<i>'+g.k+'</i>':'')+esc(g.g)+'</p><ul>';g.items.forEach(function(it){html+='<li><a href="'+it[1]+'"'+(cur&&cur.t===it[0]?' aria-current="page"':'')+'><span class="hgi-stroke hgi-'+it[2]+'" aria-hidden="true"></span>'+esc(it[0])+'</a></li>'});html+='</ul></nav>'});
    var dr=document.createElement('aside');dr.className='uni-drawer';dr.id='uniDrawer';dr.setAttribute('aria-label','Menu');dr.innerHTML=html;
    var sc=document.createElement('div');sc.className='uni-scrim';
    document.body.append(dr,sc);
    var btn;
    var st=document.querySelector('.st-top');
    if(st){ /* Portfolio Studio: menu button replaces the back arrow */
      var back=st.querySelector('.back');btn=document.createElement('button');btn.className='uni-menu';btn.type='button';btn.setAttribute('aria-label','Open menu');btn.innerHTML='<span class="hgi-stroke hgi-menu-01" aria-hidden="true"></span>';
      if(back)back.replaceWith(btn);else st.prepend(btn);
    }else{
      var nav=document.querySelector('header.nav');
      var bar=document.createElement('header');bar.className='uni-top';
      bar.innerHTML='<button class="uni-menu" type="button" aria-label="Open menu"><span class="hgi-stroke hgi-menu-01" aria-hidden="true"></span></button><p class="uni-crumbs">'+(cur?esc(cur.g)+' / <b>'+esc(cur.t)+'</b>':'<b>'+esc(document.title.split('·')[0].trim())+'</b>')+'</p><a class="uni-av" href="'+P+'settings.html" aria-label="Account settings">MV</a>';
      if(nav){nav.replaceWith(bar)}else document.body.prepend(bar);
      btn=bar.querySelector('.uni-menu');
      document.body.classList.add('uni-has-top');
    }
    var last=null;
    function open(){last=document.activeElement;dr.classList.add('open');sc.classList.add('open');document.body.classList.add('uni-open');btn.setAttribute('aria-expanded','true');setTimeout(function(){var a=dr.querySelector('[aria-current]')||dr.querySelector('a');a&&a.focus()},50)}
    function close(){dr.classList.remove('open');sc.classList.remove('open');document.body.classList.remove('uni-open');btn.setAttribute('aria-expanded','false');last&&last.focus&&last.focus()}
    btn.addEventListener('click',open);sc.addEventListener('click',close);dr.querySelector('.uni-x').addEventListener('click',close);
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&dr.classList.contains('open'))close()});
  }
  document.readyState!=='loading'?run():document.addEventListener('DOMContentLoaded',run);
})();
