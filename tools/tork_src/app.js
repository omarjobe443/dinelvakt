{
// Normalvärden, skatter, priskälla och hjälpfunktioner kopieras vid bygget från tools/dag_src/app.js ("Räkna på din dag"),
// så att alla verktyg räknar med samma siffror. Ändra dem där, inte här.
/*@@SHARED@@*/
/*@@T@@*/
const $=id=>document.getElementById(id),AREAS=['SE1','SE2','SE3','SE4'],Q=9e5,M=6e4,PROGS=['new','old','own'];
const n2=v=>v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2});
const n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const kw=v=>v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2});
const kr=v=>n2(v)+' kr',ore=v=>n1(v*100)+' öre';
const hm=t=>{const p=parts(t);return T.hm(+p.hour%24,+p.minute)};
const parseT=s=>/^\d{2}:\d{2}$/.test(s||'')?[+s.slice(0,2),+s.slice(3)]:null;
const num=(v,lo,hi)=>{const x=parseFloat(String(v).replace(',','.'));return isFinite(x)&&x>=lo&&x<=hi?x:null};
const blank=v=>v==null||String(v).trim()==='';
const WIN=CFG.flex.tork;   // start tidigast kl. 08, klar senast kl. 21 (samma regel som i Räkna på din dag)
const calc0=store.get('ek_calc',{})||{};
const S={area:AREAS.includes(store.get('ek_area','SE3'))?store.get('ek_area','SE3'):'SE3',prog:'new',nw:'',old:'',own:'',dh:'',dm:'',start:DEF.tork.start,day:0,
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
S.edit=S.fee!==String(CFG.fee)||S.net!==String(CFG.net)||S.tax!=='normal';
let PR={state:'load',map:{},has:[false,false],at:null};
function days(){const now=Date.now(),p=parts(now),y=+p.year,m=+p.month,d=+p.day,out=[];
 for(let k=0;k<3;k++){const u=new Date(Date.UTC(y,m-1,d+k));out.push([u.getUTCFullYear(),u.getUTCMonth()+1,u.getUTCDate()])}return {now,ds:out}}
async function load(){const {ds}=days(),map={},has=[false,false,false];
 await Promise.all(AREAS.map(async a=>{const m=new Map();
  for(let k=0;k<3;k++){try{const r=await fetchDay(a,...ds[k]);if(r.length){for(const [t,v] of r)if(isFinite(v))m.set(t,v);has[k]=true}}catch(e){}}
  map[a]=m}));
 PR={state:has[0]?'ok':'none',map,has,at:Date.now()};
 if(S.day===1&&!has[1])S.day=0;
 render()}
const spot=(a,t)=>{const m=PR.map[a];if(!m)return null;const v=m.get(t-((t%Q)+Q)%Q);return v==null?null:v};
const fee=()=>Math.max(0,parseFloat(String(S.fee).replace(',','.'))||0)/100,net=()=>Math.max(0,parseFloat(String(S.net).replace(',','.'))||0)/100;
const tax=()=>S.tax==='north'?taxPair()[1]:taxPair()[0];
// Indata: energi per disk för varje program och programtid i minuter
// Ny märkning (A–G): kWh per 100 torkningar ÷ 100. Äldre märkning (A+++–D): kWh per år ÷ 160 torkningar, en uppskattning.
function energy(p){if(p==='new'){const x=num(S.nw,10,800);return x==null?null:x/100}if(p==='old'){const x=num(S.old,30,1200);return x==null?null:x/160}return num(S.own,.1,8)}
function errs(){const e={};
 if(S.prog==='new'&&num(S.nw,10,800)==null)e.nw=blank(S.nw)?T.errNeed:T.errRange(10,800);
 if(S.prog==='old'&&num(S.old,30,1200)==null)e.old=blank(S.old)?T.errNeed:T.errRange(30,1200);
 if(S.prog==='own'&&num(S.own,.1,8)==null)e.own=blank(S.own)?T.errNeed:T.errRange(T.dec(.1),8);
 const h=blank(S.dh)?0:num(S.dh,0,6),m=blank(S.dm)?0:num(S.dm,0,59);
 if(blank(S.dh)&&blank(S.dm))e.dur=T.errNeed;else if(h==null||m==null||h*60+m<15||h*60+m>360)e.dur=T.errDur;
 return e}
const dur=()=>{const h=blank(S.dh)?0:num(S.dh,0,6),m=blank(S.dm)?0:num(S.dm,0,59);return h==null||m==null?null:h*60+m};
// Kostnad för en disk som startar vid s: elen fördelas jämnt över hela programtiden och varje minut får sitt kvartspris
function cost(a,s,E,D){if(E==null||!D)return null;const per=E/D;let sp=0;for(let i=0;i<D;i++){const v=spot(a,s+i*M);if(v==null)return null;sp+=per*v}
 const c={spot:sp,fee:E*fee(),net:E*net(),tax:E*tax(),E},ex=c.spot+c.fee+c.net+c.tax;c.vat=ex*(VAT-1);c.tot=ex*VAT;c.avgSpot=sp/E;return c}
const win=k=>{const d=days().ds[k];return [local(d[0],d[1],d[2],WIN[0],0),local(d[0],d[1],d[2],WIN[1],0)]};
function starts(k,D){const [lo0,hi]=win(k),lo=k===0?Math.max(lo0,Math.ceil(Date.now()/Q)*Q):lo0,out=[];for(let s=lo;s+D*M<=hi;s+=Q)out.push(s);return out}
function span(a,k,E,D){let best=null,worst=null;if(E==null||!D)return {};for(const s of starts(k,D)){const c=cost(a,s,E,D);if(!c)continue;if(!best||c.tot<best.c.tot-1e-9)best={s,c};if(!worst||c.tot>worst.c.tot+1e-9)worst={s,c}}return {best,worst}}
function chosen(){const d=days().ds[S.day],st=parseT(S.start);return st?local(d[0],d[1],d[2],st[0],st[1]):null}
const dateTxt=k=>{const d=days().ds[k];return new Date(Date.UTC(d[0],d[1]-1,d[2],12)).toLocaleDateString(DLOC,{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'UTC'})};
const seg=(k,val,o,lab)=>`<div class="seg" role="group" aria-label="${lab}">${o.map(([v,l,dis])=>`<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(val)===String(v)}"${dis?' disabled':''}>${l}</button>`).join('')}</div>`;
const line=(l,v)=>`<div class="line"><span>${l}</span><span>${v}</span></div>`;
const nin=(id,k,lab,step,hint,err,ph)=>{const bad=err&&err!==T.errNeed;return `<div><label for="${id}">${lab}</label><input type="number" id="${id}" data-k="${k}" min="0" step="${step}" inputmode="decimal" value="${S[k]}"${ph?` placeholder="${ph}"`:''}${bad?' class="bad" aria-invalid="true"':''}>${bad?`<p class="err">${err}</p>`:''}${hint?`<p class="hint">${hint}</p>`:''}</div>`};
const durTxt=D=>T.dur(Math.floor(D/60),D%60);
function render(){const box=$('tcalc');if(!box)return;
 const ok=PR.state==='ok',a=S.area,k=S.day,e=errs(),D=dur(),E=energy(S.prog),ready=!Object.keys(e).length,s=chosen();
 const c=ok&&ready&&s!=null?cost(a,s,E,D):null,sp=ok&&ready?span(a,k,E,D):{},b=sp.best,late=ready&&s!=null&&s+D*M>win(k)[1];
 let h=`<div class="fgrid">
  <div class="full"><label>${T.area}</label>${seg('area',a,AREAS.map(x=>[x,x]),T.area)}</div>
  <div class="full"><label>${T.prog}</label>${seg('prog',S.prog,PROGS.map(p=>[p,T.progs[p]]),T.prog)}<p class="hint">${T.progH[S.prog]}</p></div>`;
 if(S.prog==='new')h+=nin('tnew','nw',T.newL,1,T.newH,e.nw,'');
 if(S.prog==='old')h+=nin('told','old',T.oldL,1,T.oldH,e.old,'');
 if(S.prog==='own')h+=nin('town','own',T.ownL,.01,T.ownH,e.own,'');
 const dBad=e.dur&&e.dur!==T.errNeed;
 h+=`<div class="full"><span class="lab">${T.durL}</span><div class="dt"><div class="u"><input type="number" id="tdh" data-k="dh" min="0" max="6" step="1" inputmode="numeric" value="${S.dh}" aria-label="${T.durL} – ${T.hU}"${dBad?' class="bad"':''}><span aria-hidden="true">${T.hU}</span></div><div class="u"><input type="number" id="tdm" data-k="dm" min="0" max="59" step="1" inputmode="numeric" value="${S.dm}" aria-label="${T.durL} – ${T.mU}"${dBad?' class="bad"':''}><span aria-hidden="true">${T.mU}</span></div></div>${dBad?`<p class="err">${e.dur}</p>`:''}<p class="hint">${T.durH}</p></div>
  <div><label>${T.day}</label>${seg('day',k,[[0,T.today],[1,T.tomorrow,!PR.has[1]]],T.day)}${!PR.has[1]&&ok?`<p class="hint">${T.tmNot}</p>`:''}</div>
  <div><label for="tstart">${T.start}</label><input type="time" id="tstart" data-k="start" step="900" value="${S.start}"${s==null?' class="bad"':''}>${s==null?`<p class="err">${T.errTime}</p>`:''}</div></div>`;
 if(PR.state==='load')h+=`<p class="note" role="status">${T.load}</p>`;
 else if(!ok)h+=`<p class="warn3">${T.none}</p>`;
 else if(!ready)h+=`<p class="warn3">${T.fix}</p>`;
 else{const end=s!=null?s+D*M:null;
  h+=`<div class="res" style="margin-top:18px"><div class="ro"><span class="lbl">${T.resL(T.progs[S.prog],kw(E),s!=null?hm(s):'–',end!=null?hm(end):'–',durTxt(D))}</span><span class="v">${c?kr(c.tot):'–'}</span>
   ${S.prog==='old'?`<p>${T.oldNote}</p>`:''}${c?'':`<p>${T.noPrice}</p>`}${late?`<p>${T.late(T.hm(WIN[1],0))}</p>`:''}
   ${b?`<span class="lbl" style="margin-top:10px">${T.bestL(T.hm(WIN[0],0),T.hm(WIN[1],0))}</span><span class="v2">${kr(b.c.tot)}</span><span class="lbl">${T.at} ${hm(b.s)}–${hm(b.s+D*M)}</span>`:`<p>${T.winGone(T.hm(WIN[1],0))}</p>`}
   <p>${T.dateL(dateTxt(k))}</p></div>
   <div class="lines"><h3>${T.incH}</h3>${c?line(T.incSpot(ore(c.avgSpot),kw(E)),kr(c.spot))+line(T.incFee(n1(fee()*100)),kr(c.fee))+line(T.incNet(n1(net()*100)),kr(c.net))+line(T.incTax(n1(tax()*100)),kr(c.tax))+line(T.incVat,kr(c.vat))+line('<b>'+T.incTot+'</b>','<b>'+kr(c.tot)+'</b>'):`<p class="note">${T.noPrice}</p>`}
   <p class="note" style="margin:10px 0 4px">${T.fixed}</p></div></div>`;
  if(c&&b){const sv=c.tot-b.c.tot;h+=`<div class="sv">${sv>=.005?T.save(hm(b.s),hm(s),kr(sv),Math.round(sv/c.tot*100)):T.saveNo(T.hm(WIN[1],0))}</div>`}
  h+=`<div class="info">${T.contract}</div><div class="box2"><h3>${T.tipH}</h3><p>${T.tip}</p></div>`;
  h+=`<h2 class="h3x">${T.areaH(T.progs[S.prog],durTxt(D))}</h2><div class="tblw"><table class="wt"><thead><tr><th>${T.area}</th><th>${T.colAt(s!=null?hm(s):'–')}</th><th>${T.colBest}</th><th>${T.colWorst}</th></tr></thead><tbody>${AREAS.map(x=>{const cc=s!=null?cost(x,s,E,D):null,q=span(x,k,E,D);
    return `<tr${x===a?' class="me"':''}><th scope="row">${x}</th><td>${cc?kr(cc.tot):'–'}</td><td>${q.best?`${kr(q.best.c.tot)} <small>${T.at} ${hm(q.best.s)}</small>`:'–'}</td><td>${q.worst?`${kr(q.worst.c.tot)} <small>${T.at} ${hm(q.worst.s)}</small>`:'–'}</td></tr>`}).join('')}</tbody></table></div>
   <p class="note">${T.areaN(T.hm(WIN[0],0),T.hm(WIN[1],0))}</p>`;
  const ps=PROGS.filter(p=>energy(p)!=null);
  h+=`<h2 class="h3x">${T.progTH(a,durTxt(D))}</h2><div class="tblw"><table class="wt"><thead><tr><th>${T.prog}</th><th>kWh</th><th>${T.colAt(s!=null?hm(s):'–')}</th><th>${T.colBest}</th></tr></thead><tbody>${ps.map(p=>{const Ep=energy(p),cc=s!=null?cost(a,s,Ep,D):null,q=span(a,k,Ep,D);
    return `<tr${p===S.prog?' class="me"':''}><th scope="row">${T.progs[p]}</th><td>${kw(Ep)}</td><td>${cc?kr(cc.tot):'–'}</td><td>${q.best?`${kr(q.best.c.tot)} <small>${T.at} ${hm(q.best.s)}</small>`:'–'}</td></tr>`}).join('')}</tbody></table></div>
   <p class="note">${T.progN}</p>`;
  h+=`<details class="more" id="tedit"${S.edit?' open':''}><summary>${T.editH}</summary><p class="hint">${T.editP(n1(CFG.fee),n1(CFG.net))}</p>
   <div class="fgrid"><div><label for="tfee">${T.feeL}</label><input type="number" id="tfee" data-k="fee" min="0" step="0.1" inputmode="decimal" value="${S.fee}"></div>
   <div><label for="tnet">${T.netL}</label><input type="number" id="tnet" data-k="net" min="0" step="0.1" inputmode="decimal" value="${S.net}"></div>
   <div><label for="ttax">${T.taxL}</label><select id="ttax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div></div>
   <p class="hint">${T.editSave}</p></details>`;
  h+=`<p class="note">${T.src(dateTxt(k),hm(PR.at))}</p>`}
 box.innerHTML=h}
document.addEventListener('click',e=>{const b=e.target.closest('#tcalc button[data-k]');if(!b||b.disabled)return;const k=b.dataset.k,v=b.dataset.v;
 if(k==='area'){S.area=v;store.set('ek_area',v)}else if(k==='day')S.day=+v;else S[k]=v;render();const n=document.querySelector(`#tcalc button[data-k="${k}"][data-v="${v}"]`);if(n)n.focus()});
document.addEventListener('change',e=>{const el=e.target;if(!el.closest||!el.closest('#tcalc')||!el.dataset.k)return;const k=el.dataset.k;S[k]=el.value;
 if(k==='fee'||k==='net'){const c=store.get('ek_calc',{})||{};c[k]=el.value;store.set('ek_calc',c)}if(k==='tax')store.set('ek_tax',el.value);
 render();const n=$(el.id);if(n)n.focus()});
addEventListener('toggle',e=>{if(e.target.id==='tedit')S.edit=e.target.open},true);
render();load();
}
