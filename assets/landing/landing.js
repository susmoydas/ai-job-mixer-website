/* Vanilla port of the original landing animations (scenes, ten tabs -> one record, travelling record). */
(function(){
const root=document.querySelector('.aijm-home'); if(!root) return;
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>Array.from(c.querySelectorAll(s));
const V=(e,a=0,r=1)=>Math.min(r,Math.max(a,e)), W=e=>e<.5?4*e*e*e:1-Math.pow(-2*e+2,3)/2, G=(e,a,r)=>V((e-a)/(r-a)), H=(e,a,r)=>e+(a-e)*r;
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---- scenes: hero/tabs progress, tabs fly into the record ---- */
const scenes=$$('[data-scene]',root), rings=$$('.tabs-rec .ring',root), stage=$('#tabsStage',root), tabs=$$('#tabsStage .tab',root), count=$('.tabs-count',root);
if(RM){ $$('.ring',root).forEach(r=>r.style.strokeDashoffset='0'); }
let s1=0;
function scenesTick(){ s1=0; const vh=innerHeight;
  for(const sc of scenes){ const b=sc.getBoundingClientRect(); if(b.bottom<-vh||b.top>2*vh) continue;
    const p=V(-b.top/Math.max(1,b.height-vh)); sc.style.setProperty('--p',p.toFixed(4));
    if(sc.dataset.scene!=='tabs'||!stage) continue;
    const sb=stage.getBoundingClientRect(), cx=sb.width/2, cy=.48*sb.height; let open=0;
    tabs.forEach((t,i)=>{ const drift=(1-G(p,0,.3))*18, o=W(G(p,.26+.042*i,.26+.042*i+.14));
      const x=(cx-(t.offsetLeft+t.offsetWidth/2))*o, y=(cy-(t.offsetTop+t.offsetHeight/2))*o+Math.sin(1.7*i)*drift;
      t.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${(1-.85*o).toFixed(3)}) rotate(${(o*(i%2?40:-40)).toFixed(1)}deg)`;
      const op=1-G(o,.75,1); t.style.opacity=op.toFixed(3); t.style.pointerEvents=op<=.05?'none':'auto'; if(o<1) open++;
      if(rings[i]) rings[i].style.strokeDashoffset=(1-G(o,.8,1)).toFixed(3); });
    if(count) count.textContent=open?`${open} tab${open>1?'s':''} open`:'1 record';
    const c=G(p,.72,.82);
    $$('[data-in]',sc).forEach(e=>{e.style.opacity=String(1-c);e.style.transform=`translateY(${-(20*c)}px)`});
    $$('[data-out]',sc).forEach(e=>{e.style.opacity=String(c);e.style.transform=`translateY(${(1-c)*20}px)`});
    const tr=$('.tabs-rec',sc); tr&&tr.style.setProperty('--rs',(.86+.14*W(G(p,.25,.85))).toFixed(3));
    const rot=$('.tabs-rec .rot',sc); rot&&(rot.style.transform=`rotate(${(260*p).toFixed(1)}deg)`);
  } }
if(!RM){ const q=()=>{ if(!s1) s1=requestAnimationFrame(scenesTick) }; addEventListener('scroll',q,{passive:true}); addEventListener('resize',q); scenesTick(); }

/* ---- travelling record: hero -> Side A -> flips to Side B -> about -> closing CTA ---- */
const stg=$('.proto-stage',root), rec=$('.proto-stage .record',root), secA=$('#side-a',root), secB=$('#side-b',root),
  uiA=$('#side-a .side-main',root), uiB=$('#side-b .side-main',root), slots=[2,3,4,5].map(n=>$('.record-slot.slot-'+n,root)),
  heroBox=$('.hero-rec',root), heroVinyl=$('.hero-rec .vinyl',root);
if(RM||!stg||!rec||!secA||!secB||slots.some(x=>!x)) return;
const discs=$$('.disc',rec); let M=null;
function measure(){ let S2,H2,S3,H3,o; const vh=innerHeight, vw=innerWidth, sy=scrollY, mob=vw<=900,
  top=e=>e.getBoundingClientRect().top+sy, mid=e=>{const r=e.getBoundingClientRect();return r.top+r.height/2+sy};
  const cA=top(secA), cB=top(secB);
  if(mob){ S2=mid(slots[0])-.5*vh; H2=S2+.1*vh; S3=mid(slots[1])-.6*vh; H3=S3+.45*vh; o=.3*vh; }
  else { S2=cA; H2=cA+secA.offsetHeight-vh; S3=cB; H3=cB+secB.offsetHeight-vh; o=(H3-S3)*.3; }
  const S4=Math.max(H3+.35*vh,mid(slots[2])-.5*vh), H4=S4+.3*vh, S5=Math.max(H4+.3*vh,mid(slots[3])-.5*vh), en=Math.max(0,cA-vh);
  M={vh,vw,mob,cA,cB,S2,H2,S3,H3,S4,H4,S5,en,keys:[[en,0],[S2,0],[H2,0],[S3,1],[H3,1],[S4,2],[H4,2],[S5,3]],
     pct:[[en,14],[S2,30],[H2,48],[S3,62],[S3+o,70],[H3,88],[S4,94],[S5,100]]}; }
function at(i,pinned){ const el=slots[i], r=el.getBoundingClientRect(); let y=r.top+r.height/2;
  if(pinned&&!M.mob){ const pin=el.closest('.pin'); if(pin) y-=pin.getBoundingClientRect().top; }
  return {x:r.left+r.width/2,y,size:el.offsetWidth}; }
function slide(el,start,vh){ if(!el) return; const s=V((scrollY-start)/(.6*vh)); el.style.transform=`translateX(${((1-s)*32).toFixed(1)}px)`; el.style.opacity=s.toFixed(3); }
const N={rx:0,ry:0,rz:-16,flip:0}; let raf=0, last=performance.now();
function frame(now){ raf=0; if(!M) return; const dt=Math.min(64,now-last); last=now; const y=Math.max(0,scrollY), vh=M.vh;
  if(y<M.en){ stg.style.opacity='0'; heroVinyl&&(heroVinyl.style.opacity='1'); }
  else if(M.mob){ stg.style.opacity=V((y-M.en)/Math.max(1,.35*vh)).toFixed(3); heroVinyl&&(heroVinyl.style.opacity='1'); }
  else { stg.style.opacity='1'; heroVinyl&&(heroVinyl.style.opacity='0'); }
  const K=M.keys; let u=0; while(u<K.length-2&&y>K[u+1][0]) u++; let a=K[u], b=K[u+1], t=b[0]>a[0]?V((y-a[0])/(b[0]-a[0])):1;
  if(y>=K[K.length-1][0]){ a=b=K[K.length-1]; t=1; } const g=W(t); let P;
  if(!M.mob&&y<=M.S2){ const e=W(V((y-M.en)/Math.max(1,M.S2-M.en))), to=at(0,true),
      hx=heroBox?heroBox.getBoundingClientRect().left+.5*heroBox.clientWidth:.5*M.vw, hy=.48*vh,
      hs=heroVinyl?heroVinyl.offsetWidth:Math.min(.44*Math.min(M.vw,vh),420);
    P={x:H(hx,to.x,e),y:H(hy,to.y,e),size:H(hs,to.size,e)}; }
  else if(!M.mob&&y<=M.H3){ if(a[1]===b[1]) P=at(a[1],true); else { const p=at(a[1],true), q=at(b[1],true); P={x:H(p.x,q.x,g),y:H(p.y,q.y,g),size:H(p.size,q.size,g)}; } }
  else { if(a[1]===b[1]) P=at(a[1],false); else { const p=at(a[1],false), q=at(b[1],false); P={x:H(p.x,q.x,g),y:H(p.y,q.y,t),size:H(p.size,q.size,g)}; } }
  const pc=(()=>{const A=M.pct; if(y<=A[0][0]) return A[0][1]; for(let r=0;r<A.length-1;r++) if(y<=A[r+1][0]) return H(A[r][1],A[r+1][1],V((y-A[r][0])/Math.max(1,A[r+1][0]-A[r][0]))); return 100})();
  const T={rx:0,ry:0,rz:-16+(pc<=62?160*pc/62:pc<70?160:160+100*V((pc-70)/30)),flip:180*W(V((pc-62)/8))};
  const k=1-Math.exp(-dt/40); let moving=false;
  for(const key in T){ N[key]=H(N[key],T[key],k); if(Math.abs(N[key]-T[key])>.05) moving=true; }
  rec.style.transform=`translate3d(${(P.x-300).toFixed(2)}px,${(P.y-300).toFixed(2)}px,0) scale(${(P.size/600).toFixed(4)}) rotateX(${N.rx.toFixed(2)}deg) rotateY(${(N.ry+N.flip).toFixed(2)}deg)`;
  discs.forEach(d=>d.style.transform=`rotate(${N.rz.toFixed(2)}deg)`);
  slide(uiA,(M.mob?M.S2:M.cA)-.6*vh,vh); slide(uiB,(M.mob?M.S3:M.cB)-.6*vh,vh);
  if(moving) raf=requestAnimationFrame(frame); }
const kick=()=>{ if(!raf){ last=performance.now(); raf=requestAnimationFrame(frame);} }, re=()=>{ measure(); kick(); };
measure(); kick(); addEventListener('scroll',kick,{passive:true}); addEventListener('resize',re);
if(window.ResizeObserver) new ResizeObserver(re).observe(document.body);
addEventListener('load',re);
})();

/* ---- small interactions that were React state ---- */
(function(){
const root=document.querySelector('.aijm-home'); if(!root) return;
root.querySelectorAll('[role="tablist"]').forEach(list=>{ const tabs=[...list.querySelectorAll('[role="tab"]')];
  tabs.forEach(t=>t.addEventListener('click',()=>tabs.forEach(x=>{ const on=x===t; x.setAttribute('aria-selected',String(on)); x.tabIndex=on?0:-1;
    const p=document.getElementById(x.getAttribute('aria-controls')); if(p) p.hidden=!on; }))); });
root.querySelectorAll('[data-filter]').forEach(b=>b.addEventListener('click',()=>{ const f=b.dataset.filter;
  root.querySelectorAll('[data-filter]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  root.querySelectorAll('.tools [data-g]').forEach(c=>c.hidden=!(f==='all'||c.dataset.g===f)); }));
const n=root.querySelector('.count-n[data-to]'); if(n&&'IntersectionObserver' in window){ const to=+n.dataset.to, f=v=>v.toLocaleString('en-US')+'+';
  const io=new IntersectionObserver(([e])=>{ if(!e.isIntersecting) return; io.disconnect(); const t0=performance.now();
    const st=now=>{ const t=Math.min(1,(now-t0)/900); n.textContent=f(100*Math.round(to*(1-Math.pow(1-t,3))/100)); if(t<1) requestAnimationFrame(st); }; requestAnimationFrame(st); },{threshold:.6});
  io.observe(n); }
})();
