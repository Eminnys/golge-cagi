window.__sim=(ra,rb,round,n,opt={})=>{autoUlt=true;let w=0,l=0,d=0,tt=0;
  const gen=r=>{for(let i=0;i<60;i++){const e=genEnemy(round,null,false);if(e.race===r)return e}};
  for(let i=0;i<n;i++){const A=gen(ra),Bq=gen(rb);
    B={boss:null,elite:false,f:[fighter('A',ra,round,A.list,A.M),fighter('B',rb,round,Bq.list,Bq.M)],t:0,tick:0,fat:0,over:false,done:true,fast:true,log:[],lv:0,lr:-1,fx:[],vfx:[],fl:[],sh:new Set(),uf:new Set(),ev:[]};
    let k=0;while(!B.over&&k++<40000)step(.05);if(!B.over)B.res=B.f[0].hp>=B.f[1].hp?'win':'loss';
    if(B.res==='win')w++;else if(B.res==='loss')l++;else d++;tt+=B.t}
  B=null;return{w,l,d,t:+(tt/n).toFixed(1)}};
window.__set=o=>{for(const r in o)Object.assign(RACES[r],o[r])};
window.__pets=(round,n)=>{let c=0;for(let i=0;i<n;i++){const e=genEnemy(round,null,false);if(e.list.some(o=>I[o.key].pet))c++}return c};
window.__I=()=>Object.entries(I).map(([k,b])=>({k,q:b.q,r:b.r||'',t:b.t,c:b.c,craft:!!b.craft,fate:!!b.fate,bm:!!b.bm,pet:!!b.pet,set:b.set||''}));
window.__RW=r=>RW(r);
window.__shopdist=(round,lv,n)=>{const c=[0,0,0,0,0,0],f={};for(let i=0;i<n;i++){const it=pick('human',round+SHOP_B[lv],null,false,lv);c[it.q-1]++;if(it.t.includes('food'))f[it.n]=(f[it.n]||0)+1}return{c,f}};
window.__league=(p,round,n)=>{autoUlt=true;const mk=pp=>{S={mode:'rank',items:[],dark:0,tr:3,race:'human',lvl:1,gold:0};META.rk={p:pp,best:0,runs:0};const e=genEnemy(round,null,false);S=null;return e};
 let q=0,lv=0,cnt=0,sets=0,runes=0,w=0;
 for(let i=0;i<n;i++){const B1=mk(p),A0=mk(0);for(const o of B1.list){q+=I[o.key].q;lv+=(o.lv||1);cnt++;if(o.ru)runes++}
   if(uyumCount(B1.list).some(x=>Object.values(I).some(b=>b.set===x.u.id)&&x.l>1))sets++;
   B={boss:null,elite:false,f:[fighter('A',B1.race,round,B1.list,B1.M),fighter('B',A0.race,round,A0.list,A0.M)],t:0,tick:0,fat:0,over:false,done:true,fast:true,log:[],lv:0,lr:-1,fx:[],vfx:[],fl:[],sh:new Set(),uf:new Set(),ev:[]};
   let k=0;while(!B.over&&k++<40000)step(.05);if(B.res==='win')w++}
 B=null;return{q:+(q/cnt).toFixed(2),lv:+(lv/cnt).toFixed(2),items:+(cnt/n).toFixed(1),setFull:Math.round(sets/n*100),runes:+(runes/n).toFixed(2),win:Math.round(w/n*100)}};
window.__egg=(lv,n)=>{S={items:[],shopLv:lv,race:'human'};let c=0;for(let i=0;i<n;i++){const it=pick('human',8+SHOP_B[lv],null,false,lv);if(it.k==='egg')c++}S=null;return c};
