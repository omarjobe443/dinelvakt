{
// Normalvärden, skatter, priskälla och hjälpfunktioner kopieras vid bygget från tools/dag_src/app.js ("Räkna på din dag"),
// så att båda verktygen alltid räknar med samma siffror. Ändra dem där, inte här.
/*@@SHARED@@*/
/*@@T@@*/
const $=id=>document.getElementById(id),AREAS=['SE1','SE2','SE3','SE4'],Q=9e5;
const n2=v=>v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2});
const n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const kw=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:2}),ORDER=['30','40','eco','60','90',''];
const kr=v=>n2(v)+' kr',ore=v=>n1(v*100)+' öre';
const hm=t=>{const p=parts(t);return T.hm(+p.hour%24,+p.minute)};
const parseT=s=>/^\d{2}:\d{2}$/.test(s||'')?[+s.slice(0,2),+s.slice(3)]:null;
// Programtid och fördelning av energin: samma som en tvätt i "Räkna på din dag"
const DUR=(()=>{const a=parseT(DEF.tvatt.start),b=parseT(DEF.tvatt.end);return (b[0]*60+b[1])-(a[0]*60+a[1])})();
const W8=(()=>{const f=SHAPE.heatFirst,w=[];let W=0;for(let i=0;i<DUR;i++){const x=f((i+.5)/DUR);w.push(x);W+=x}return w.map(x=>x/W)})();
const WIN=CFG.flex.tvatt;
const calc0=store.get('ek_calc',{})||{};
const S={area:AREAS.includes(store.get('ek_area','SE3'))?store.get('ek_area','SE3'):'SE3',prog:'eco',start:DEF.tvatt.start,day:0,
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
S.edit=S.fee!==String(CFG.fee)||S.net!==String(CFG.net)||S.tax!=='normal';
let PR={state:'load',map:{},has:[false,false],at:null};
function days(){const now=Date.now(),p=parts(now),y=+p.year,m=+p.month,d=+p.day,out=[];
 for(let k=0;k<3;k++){const u=new Date(Date.UTC(y,m-1,d+k));out.push([u.getUTCFullYear(),u.getUTCMonth()+1,u.getUTCDate()])}return {now,ds:out}}
async function load(){const {ds}=days(),map={},has=[false,false];
 await Promise.all(AREAS.map(async a=>{const m=new Map();
  for(let k=0;k<2;k++){try{const r=await fetchDay(a,...ds[k]);if(r.length){for(const [t,v] of r)if(isFinite(v))m.set(t,v);has[k]=true}}catch(e){}}
  map[a]=m}));
 PR={state:has[0]?'ok':'none',map,has,at:Date.now()};
 if(S.day===1&&!has[1])S.day=0;
 if(S.day===0&&has[1]&&!future(0).length)S.day=1;
 render()}
const spot=(a,t)=>{const m=PR.map[a];if(!m)return null;const v=m.get(t-((t%Q)+Q)%Q);return v==null?null:v};
const fee=()=>Math.max(0,parseFloat(String(S.fee).replace(',','.'))||0)/100,net=()=>Math.max(0,parseFloat(String(S.net).replace(',','.'))||0)/100;
const tax=()=>S.tax==='north'?taxPair()[1]:taxPair()[0];
// Kostnad för en tvätt som startar vid tiden s. Samma formel som perKwh() i "Räkna på din dag", uppdelad per del.
function cost(a,s,prog){const E=CFG.wash[prog];let sp=0;for(let i=0;i<DUR;i++){const v=spot(a,s+i*6e4);if(v==null)return null;sp+=E*W8[i]*v}
 const parts_={spot:sp,fee:E*fee(),net:E*net(),tax:E*tax()},ex=parts_.spot+parts_.fee+parts_.net+parts_.tax;
 return Object.assign(parts_,{E,vat:ex*(VAT-1),tot:ex*VAT,avgSpot:sp/E})}
const t0=k=>{const d=days().ds[k];return [local(d[0],d[1],d[2],WIN[0],0),local(d[0],d[1],d[2],WIN[1],0)]};
function future(k){const [lo0,hi]=t0(k),lo=k===0?Math.max(lo0,Math.ceil(Date.now()/Q)*Q):lo0,out=[];for(let s=lo;s+DUR*6e4<=hi;s+=Q)out.push(s);return out}
function span(a,k,prog){let best=null,worst=null;for(const s of future(k)){const c=cost(a,s,prog);if(!c)continue;if(!best||c.tot<best.c.tot-1e-9)best={s,c};if(!worst||c.tot>worst.c.tot+1e-9)worst={s,c}}return {best,worst}}
function chosen(){const d=days().ds[S.day],st=parseT(S.start);return st?local(d[0],d[1],d[2],st[0],st[1]):null}
const dateTxt=k=>{const d=days().ds[k];return new Date(Date.UTC(d[0],d[1]-1,d[2],12)).toLocaleDateString(DLOC,{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'UTC'})};
const seg=(k,val,opts)=>`<div class="seg" role="group" aria-label="${opts.lab}">${opts.o.map(([v,l,dis])=>`<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(val)===String(v)}"${dis?' disabled':''}>${l}</button>`).join('')}</div>`;
const line=(l,v)=>`<div class="line"><span>${l}</span><span>${v}</span></div>`;
function render(){const box=$('wcalc');if(!box)return;
 const ok=PR.state==='ok',a=S.area,k=S.day,E=CFG.wash[S.prog],s=chosen(),c=ok&&s!=null?cost(a,s,S.prog):null,sp=ok?span(a,k,S.prog):{},b=sp.best;
 let h=`<div class="fgrid">
  <div><label>${T.area}</label>${seg('area',a,{lab:T.area,o:AREAS.map(x=>[x,x])})}</div>
  <div><label>${T.day}</label>${seg('day',k,{lab:T.day,o:[[0,T.today],[1,T.tomorrow,!PR.has[1]]]})}${!PR.has[1]&&ok?`<p class="hint">${T.tmNot}</p>`:''}</div>
  <div><label for="wprog">${T.prog}</label><select id="wprog" data-k="prog">${ORDER.map(p=>`<option value="${p}"${p===S.prog?' selected':''}>${T.progs[p]} – ${kw(CFG.wash[p])} kWh</option>`).join('')}</select></div>
  <div><label for="wstart">${T.start}</label><input type="time" id="wstart" data-k="start" step="900" value="${S.start}"${s==null?' class="bad"':''}>${s==null?`<p class="err">${T.errTime}</p>`:''}</div></div>`;
 if(PR.state==='load')h+=`<p class="note" role="status">${T.load}</p>`;
 else if(!ok)h+=`<p class="warn3">${T.none}</p>`;
 else{
  h+=`<div class="res" style="margin-top:18px"><div class="ro"><span class="lbl">${T.resL(T.progs[S.prog],kw(E),s!=null?hm(s):'–')}</span><span class="v">${c?kr(c.tot):'–'}</span>
   ${c?'':`<p>${T.noPrice}</p>`}
   ${b?`<span class="lbl" style="margin-top:10px">${T.bestL(T.hm(WIN[0],0),T.hm(WIN[1],0))}</span><span class="v2">${T.at} ${hm(b.s)} · ${kr(b.c.tot)}</span>`:`<p>${T.winGone(T.hm(WIN[0],0),T.hm(WIN[1],0))}</p>`}
   <p>${T.dateL(dateTxt(k))}</p></div>
   <div class="lines"><h3>${T.incH}</h3>${c?line(T.incSpot(ore(c.avgSpot),kw(E)),kr(c.spot))+line(T.incFee(n1(fee()*100)),kr(c.fee))+line(T.incNet(n1(net()*100)),kr(c.net))+line(T.incTax(n1(tax()*100)),kr(c.tax))+line(T.incVat,kr(c.vat))+line('<b>'+T.incTot+'</b>','<b>'+kr(c.tot)+'</b>'):`<p class="note">${T.noPrice}</p>`}
   <p class="note" style="margin:10px 0 4px">${T.fixed}</p></div></div>`;
  if(c&&b){const sv=c.tot-b.c.tot;h+=sv>=.005?`<div class="sv">${T.save(hm(b.s),hm(s),kr(sv),Math.round(sv/c.tot*100))}</div>`:`<div class="sv">${T.saveNo(T.hm(WIN[0],0),T.hm(WIN[1],0))}</div>`}
  h+=`<details class="more" id="wedit"${S.edit?' open':''}><summary>${T.editH}</summary><p class="hint">${T.editP(n1(CFG.fee),n1(CFG.net))}</p>
   <div class="fgrid"><div><label for="wfee">${T.feeL}</label><input type="number" id="wfee" data-k="fee" min="0" step="0.1" inputmode="decimal" value="${S.fee}"></div>
   <div><label for="wnet">${T.netL}</label><input type="number" id="wnet" data-k="net" min="0" step="0.1" inputmode="decimal" value="${S.net}"></div>
   <div><label for="wtax">${T.taxL}</label><select id="wtax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div></div>
   <p class="hint">${T.editSave}</p></details>`;
  // Alla elområden
  h+=`<h2 class="h3x">${T.areaH(T.progs[S.prog])}</h2><div class="tblw"><table class="wt"><thead><tr><th>${T.area}</th><th>${T.colAt(s!=null?hm(s):'–')}</th><th>${T.colBest}</th><th>${T.colWorst}</th></tr></thead><tbody>${AREAS.map(x=>{const cc=s!=null?cost(x,s,S.prog):null,q=span(x,k,S.prog);
    return `<tr${x===a?' class="me"':''}><th scope="row">${x}</th><td>${cc?kr(cc.tot):'–'}</td><td>${q.best?`${kr(q.best.c.tot)} <small>${T.at} ${hm(q.best.s)}</small>`:'–'}</td><td>${q.worst?`${kr(q.worst.c.tot)} <small>${T.at} ${hm(q.worst.s)}</small>`:'–'}</td></tr>`}).join('')}</tbody></table></div>
   <p class="note">${T.areaN(T.hm(WIN[0],0),T.hm(WIN[1],0))}</p>`;
  // Alla program
  h+=`<h2 class="h3x">${T.progH(a)}</h2><div class="tblw"><table class="wt"><thead><tr><th>${T.prog}</th><th>kWh</th><th>${T.colAt(s!=null?hm(s):'–')}</th><th>${T.colBest}</th></tr></thead><tbody>${ORDER.map(p=>{const cc=s!=null?cost(a,s,p):null,q=span(a,k,p);
    return `<tr${p===S.prog?' class="me"':''}><th scope="row">${T.progs[p]}</th><td>${kw(CFG.wash[p])}</td><td>${cc?kr(cc.tot):'–'}</td><td>${q.best?`${kr(q.best.c.tot)} <small>${T.at} ${hm(q.best.s)}</small>`:'–'}</td></tr>`}).join('')}</tbody></table></div>`;
  h+=`<p class="note">${T.src(dateTxt(k),hm(PR.at))}</p>`}
 box.innerHTML=h}
document.addEventListener('click',e=>{const b=e.target.closest('#wcalc button[data-k]');if(!b||b.disabled)return;const k=b.dataset.k;
 if(k==='area'){S.area=b.dataset.v;store.set('ek_area',S.area)}else if(k==='day')S.day=+b.dataset.v;render()});
document.addEventListener('change',e=>{const el=e.target;if(!el.closest||!el.closest('#wcalc')||!el.dataset.k)return;const k=el.dataset.k;S[k]=el.value;
 if(k==='fee'||k==='net'){const c=store.get('ek_calc',{})||{};c[k]=el.value;store.set('ek_calc',c)}if(k==='tax')store.set('ek_tax',el.value);
 render();const n=$(el.id);if(n)n.focus()});
addEventListener('toggle',e=>{if(e.target.id==='wedit')S.edit=e.target.open},true);
render();load();
}
