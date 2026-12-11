/* Travelling record on Home: hero -> Side A -> flips to Side B -> about -> closing CTA */
(function(){
const root=document.getElementById('home'); if(!root) return;
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>Array.from(c.querySelectorAll(s));
const V=(e,a=0,r=1)=>Math.min(r,Math.max(a,e)), W=e=>e<.5?4*e*e*e:1-Math.pow(-2*e+2,3)/2, H=(e,a,r)=>e+(a-e)*r;
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.body.classList.add('h-host');
/* ---- travelling record: hero -> Side A -> flips to Side B -> about -> closing CTA ---- */
const stg=$('.proto-stage',root), rec=$('.proto-stage .record',root), secA=$('#side-a',root), secB=$('#side-b',root),
  uiA=$('#side-a .hs-main',root), uiB=$('#side-b .hs-main',root), slots=[$('#side-a .hs-rec .vinyl',root),$('#side-b .hs-rec .vinyl',root),$('.hs-about .hs-rec .vinyl',root),$('.s-close .vinyl[data-vinyl]',root)],
  heroBox=$('.tabs-rec',root), heroRot=$('.tabs-rec .rot',root), heroVinyl=$('.tabs-rec .lvinyl',root)||$('.tabs-rec .vinyl',root);
if(RM||!stg||!rec||!secA||!secB||slots.some(x=>!x)) return;
document.body.appendChild(stg);
const onHome=()=>{const h=root.offsetParent!==null;stg.style.display=h?'':'none';return h};
const discs=$$('.disc',rec); let M=null;
/* Pin Side A / Side B like the live landing page: tall section + sticky inner, so the record turns slowly while you scroll */
const pins=[[secA,1.3],[secB,1.6]].map(([sec,extra])=>({sec,extra,inn:sec.querySelector('.hs-in')}));
function pinLayout(){ const vh=innerHeight, mob=innerWidth<=900;
  pins.forEach(p=>{ if(!p.inn) return;
    if(mob){ p.sec.style.height=''; p.sec.style.paddingTop=''; p.sec.style.paddingBottom=''; Object.assign(p.inn.style,{position:'',top:'',minHeight:'',alignContent:'',paddingTop:'',paddingBottom:''}); return; }
    if(p.pt==null){ const cs=getComputedStyle(p.sec); p.pt=cs.paddingTop; p.pb=cs.paddingBottom; }
    p.sec.style.paddingTop='0'; p.sec.style.paddingBottom='0';
    p.inn.style.position='sticky'; p.inn.style.minHeight=vh+'px'; p.inn.style.alignContent='center'; p.inn.style.paddingTop='88px'; p.inn.style.paddingBottom='24px';
    const h=p.inn.offsetHeight; const nt=Math.min(0,vh-h)+'px'; if(p.inn.style.top!==nt) p.inn.style.top=nt; p.stick=Math.min(0,vh-h);
    const nh=Math.round(h+p.extra*vh)+'px'; if(p.sec.style.height!==nh) p.sec.style.height=nh; }); }
function measure(){ pinLayout(); let S2,H2,S3,H3,o; const vh=innerHeight, vw=innerWidth, sy=scrollY, mob=vw<=900,
  top=e=>e.getBoundingClientRect().top+sy, mid=e=>{const r=e.getBoundingClientRect();return r.top+r.height/2+sy};
  const cA=top(secA), cB=top(secB);
  if(mob){ S2=mid(slots[0])-.5*vh; H2=S2+.1*vh; S3=mid(slots[1])-.6*vh; H3=S3+.45*vh; o=.3*vh; }
  else { S2=cA; H2=cA+secA.offsetHeight-vh; S3=cB; H3=cB+secB.offsetHeight-vh; o=(H3-S3)*.3; }
  const S4=Math.max(H3+.35*vh,mid(slots[2])-.5*vh), H4=S4+.3*vh, S5=Math.max(H4+.3*vh,mid(slots[3])-.5*vh), tabsSec=document.querySelector('#tabs'), en=Math.max(0,Math.min(cA-vh, tabsSec&&!mob?tabsSec.getBoundingClientRect().bottom+sy-vh:cA-vh));
  M={vh,vw,mob,cA,cB,S2,H2,S3,H3,S4,H4,S5,en,keys:[[en,0],[S2,0],[H2,0],[S3,1],[H3,1],[S4,2],[H4,2],[S5,3]],
     pct:[[en,14],[S2,30],[H2,48],[S3,62],[S3+o,70],[H3,88],[S4,94],[S5,100]]}; }
function at(i,pinned){ const el=slots[i], r=el.getBoundingClientRect(); let y=r.top+r.height/2;
  if(pinned&&!M.mob){ const pin=el.closest('.hs-in'); const pp=pins.find(q=>q.inn===pin); if(pp&&pp.inn.style.position==='sticky') y-=pin.getBoundingClientRect().top-(pp.stick||0); }
  return {x:r.left+r.width/2,y,size:el.offsetWidth}; }
function slide(el,start,vh){ if(!el) return; const s=V((scrollY-start)/(.6*vh)); el.style.transform=`translateX(${((1-s)*32).toFixed(1)}px)`; el.style.opacity=s.toFixed(3); }
const N={rx:0,ry:0,rz:-16,flip:0}; let raf=0, last=performance.now();
function frame(now){ raf=0; if(!M||!onHome()) return; const dt=Math.min(64,now-last); last=now; const y=Math.max(0,scrollY), vh=M.vh;
  if(y<M.en){ stg.style.opacity='0'; heroVinyl&&(heroVinyl.style.opacity='1'); }
  else if(M.mob){ stg.style.opacity=V((y-M.en)/Math.max(1,.35*vh)).toFixed(3); heroVinyl&&(heroVinyl.style.opacity='1'); }
  else { stg.style.opacity='1'; heroVinyl&&(heroVinyl.style.opacity='0'); }
  const K=M.keys; let u=0; while(u<K.length-2&&y>K[u+1][0]) u++; let a=K[u], b=K[u+1], t=b[0]>a[0]?V((y-a[0])/(b[0]-a[0])):1;
  if(y>=K[K.length-1][0]){ a=b=K[K.length-1]; t=1; } const g=W(t); let P;
  if(!M.mob&&y<=M.S2){ const e=W(V((y-M.en)/Math.max(1,M.S2-M.en))), to=at(0,true),
      hr=heroVinyl?heroVinyl.getBoundingClientRect():null,
      hx=hr?hr.left+.5*hr.width:(heroBox?heroBox.getBoundingClientRect().left+.5*heroBox.clientWidth:.5*M.vw), hy=hr?hr.top+.5*hr.height:.48*vh,
      hs=heroVinyl?heroVinyl.offsetWidth:Math.min(.44*Math.min(M.vw,vh),420);
    P={x:H(hx,to.x,e),y:H(hy,to.y,e),size:H(hs,to.size,e)}; }
  else if(!M.mob&&y<=M.H3){ if(a[1]===b[1]) P=at(a[1],true); else { const p=at(a[1],true), q=at(b[1],true); P={x:H(p.x,q.x,g),y:H(p.y,q.y,g),size:H(p.size,q.size,g)}; } }
  else { if(a[1]===b[1]) P=at(a[1],false); else { const p=at(a[1],false), q=at(b[1],false); P={x:H(p.x,q.x,g),y:H(p.y,q.y,t),size:H(p.size,q.size,g)}; } }
  const pc=(()=>{const A=M.pct; if(y<=A[0][0]) return A[0][1]; for(let r=0;r<A.length-1;r++) if(y<=A[r+1][0]) return H(A[r][1],A[r+1][1],V((y-A[r][0])/Math.max(1,A[r+1][0]-A[r][0]))); return 100})();
  const base=-16+(pc<=62?160*pc/62:pc<70?160:160+100*V((pc-70)/30));
  if(y<M.en&&heroRot){ const m=/rotate\(([-\d.]+)deg\)/.exec(heroRot.style.transform||''); frame.off=(m?+m[1]:0)-base; N.rz=base+frame.off; }
  const T={rx:0,ry:0,rz:base+(frame.off||0),flip:180*W(V((pc-62)/8))};
  const k=1-Math.exp(-dt/40); let moving=false;
  for(const key in T){ N[key]=H(N[key],T[key],k); if(Math.abs(N[key]-T[key])>.05) moving=true; }
  rec.style.transform=`translate3d(${(P.x-300).toFixed(2)}px,${(P.y-300).toFixed(2)}px,0) scale(${(P.size/600).toFixed(4)}) rotateX(${N.rx.toFixed(2)}deg) rotateY(${(N.ry+N.flip).toFixed(2)}deg)`;
  discs.forEach(d=>d.style.transform=`rotate(${N.rz.toFixed(2)}deg)`);
  slide(uiA,(M.mob?M.S2:M.cA)-.6*vh,vh); slide(uiB,(M.mob?M.S3:M.cB)-.6*vh,vh);
  if(y!==frame.ly){ frame.ly=y; moving=true; }
  if(moving) raf=requestAnimationFrame(frame); }
const kick=()=>{ if(!raf){ last=performance.now(); raf=requestAnimationFrame(frame);} }, re=()=>{ measure(); kick(); };
measure(); kick(); addEventListener('scroll',kick,{passive:true}); addEventListener('resize',re);
let roT=0, lastW=0, lastH=0; if(window.ResizeObserver) new ResizeObserver(()=>{ const w=document.body.offsetWidth, hh=document.body.offsetHeight; if(w===lastW&&Math.abs(hh-lastH)<2) return; lastW=w; lastH=hh; cancelAnimationFrame(roT); roT=requestAnimationFrame(re); }).observe(document.body);
addEventListener('load',re); addEventListener('hashchange',()=>setTimeout(re,60)); document.addEventListener('click',()=>setTimeout(()=>{onHome();re()},120));
})();
