{
// Normalvärden och hjälpfunktioner kopieras vid bygget från tools/dag_src/app.js ("Räkna på din dag").
/*@@SHARED@@*/
/*@@T@@*/
const $=id=>document.getElementById(id),AREAS=['SE1','SE2','SE3','SE4'],Q=9e5,M=6e4,MAXH=72,EXBACK=7;
const n2=v=>v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2});
const n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const n0=v=>v.toLocaleString(DLOC,{maximumFractionDigits:1});
const kr=v=>(v>=100?Math.round(v).toLocaleString(DLOC):n2(v))+' kr',ore=v=>n1(v*100)+' öre';
const hm=t=>{const p=parts(t);return T.hm(+p.hour%24,+p.minute)};
const dm=t=>{const p=parts(t);return new Date(Date.UTC(+p.year,p.month-1,+p.day,12)).toLocaleDateString(DLOC,{day:'numeric',month:'short',timeZone:'UTC'})};
const when=t=>T.when(dm(t),hm(t));
const parseT=s=>/^\d{2}:\d{2}$/.test(s||'')?[+s.slice(0,2),+s.slice(3)]:null;
const parseD=s=>/^\d{4}-\d{2}-\d{2}$/.test(s||'')?[+s.slice(0,4),+s.slice(5,7),+s.slice(8)]:null;
const dstr=(y,m,d)=>{const u=new Date(Date.UTC(y,m-1,d));return u.toISOString().slice(0,10)};
const shiftD=(s,k)=>{const d=parseD(s);return dstr(d[0],d[1],d[2]+k)};
const today=()=>{const p=parts(Date.now());return dstr(+p.year,+p.month,+p.day)};
const num=(v,lo,hi)=>{const x=parseFloat(String(v).replace(',','.'));return isFinite(x)&&x>=lo&&x<=hi?x:null};
const calc0=store.get('ek_calc',{})||{};
const S={area:AREAS.includes(store.get('ek_area','SE3'))?store.get('ek_area','SE3'):'SE3',mode:'kwh',kwh:String(DEF.elbil.kwh),mil:String(+DEF.elbil.kwh/CFG.ev.mil),kw:String(CFG.ev.kw),
 plugD:today(),plug:DEF.elbil.start,readyD:shiftD(today(),1),ready:String(CFG.evReady).padStart(2,'0')+':00',ex:false,exK:0,
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
S.edit=S.fee!==String(CFG.fee)||S.net!==String(CFG.net)||S.tax!=='normal';
// Elpriser hämtas per elområde och datum när de behövs
const PR={map:Object.fromEntries(AREAS.map(a=>[a,new Map()])),done:new Set(),busy:0,fail:0,at:null};
async function ensure(dates){const todo=[];for(const d of dates)for(const a of AREAS){const k=a+'|'+d;if(!PR.done.has(k)){PR.done.add(k);todo.push([a,d])}}
 if(!todo.length)return;PR.busy++;render();
 await Promise.all(todo.map(async([a,d])=>{try{const p=parseD(d);for(const [t,v] of await fetchDay(a,p[0],p[1],p[2]))if(isFinite(v))PR.map[a].set(t,v)}catch(e){PR.fail++}}));
 PR.busy--;PR.at=Date.now();render()}
const spot=(a,t)=>{const v=PR.map[a].get(t-((t%Q)+Q)%Q);return v==null?null:v};
const fee=()=>Math.max(0,parseFloat(String(S.fee).replace(',','.'))||0)/100,net=()=>Math.max(0,parseFloat(String(S.net).replace(',','.'))||0)/100;
const tax=()=>S.tax==='north'?taxPair()[1]:taxPair()[0];
// Indata: energi till batteriet och från elnätet (laddförluster enligt CFG.ev.eff), effekt
function inp(){const kw=num(S.kw,1,22),bat=S.mode==='mil'?(num(S.mil,1,100)!=null?num(S.mil,1,100)*CFG.ev.mil:null):num(S.kwh,1,150);
 return {kw,bat,grid:bat!=null?bat/CFG.ev.eff:null,ok:kw!=null&&bat!=null}}
// Laddfönstret: exakt datum och tid för anslutning och klar-tid. k = antal dygn bakåt (för historiskt exempel)
function win(k=0){const pd=parseD(S.plugD),rd=parseD(S.readyD),p=parseT(S.plug),r=parseT(S.ready);if(!pd||!rd||!p||!r)return {err:T.errTime};
 const s=local(pd[0],pd[1],pd[2]-k,p[0],p[1]),e=local(rd[0],rd[1],rd[2]-k,r[0],r[1]);
 if(e<=s)return {err:T.errOrder};if(e-s>MAXH*36e5)return {err:T.errLong(MAXH)};
 const dates=[];for(let d=shiftD(S.plugD,-k);d<=shiftD(S.readyD,-k);d=shiftD(d,1))dates.push(d);return {s,e,dates,k}}
const priced=(a,W)=>{for(let t=Math.floor(W.s/Q)*Q;t<W.e;t+=Q)if(spot(a,t)==null)return false;return true};
// Kostnad för el fördelad på minuter: [[t, kWh], …]. Samma formel som perKwh() i "Räkna på din dag".
function costOf(a,chunks){let sp=0,E=0;for(const [t,k] of chunks){const v=spot(a,t);if(v==null)return null;sp+=k*v;E+=k}
 const c={spot:sp,fee:E*fee(),net:E*net(),tax:E*tax(),E};const ex=c.spot+c.fee+c.net+c.tax;c.vat=ex*(VAT-1);c.tot=ex*VAT;c.avg=sp/E;return c}
function flat(s,E,kw){const out=[],per=kw/60;let left=E,t=s;while(left>1e-9){const k=Math.min(per,left);out.push([t,k]);left-=k;t+=M}return out}
function plan(a,W){const I=inp();if(!I.ok||W.err||!priced(a,W))return null;const dur=Math.ceil(I.grid/I.kw*60)*M,room=W.e-W.s;
 const fits=dur<=room,E=fits?I.grid:I.kw*room/36e5;
 const direct=costOf(a,flat(W.s,E,I.kw));
 let best=null;if(fits)for(let s=Math.ceil(W.s/Q)*Q;s+dur<=W.e;s+=Q){const c=costOf(a,flat(s,E,I.kw));if(c&&(!best||c.tot<best.c.tot-1e-9))best={s,c}}
 // Smart laddning: de billigaste kvartarna mellan anslutning och klar-tid, även om de inte ligger i följd
 const qs=[];for(let t=Math.floor(W.s/Q)*Q;t<W.e;t+=Q){const from=Math.max(t,W.s),to=Math.min(t+Q,W.e);if(to>from)qs.push({t:from,m:(to-from)/M,v:spot(a,t)})}
 qs.sort((x,y)=>x.v-y.v||x.t-y.t);let left=E;const ch=[];for(const q of qs){if(left<=1e-9)break;const k=Math.min(left,I.kw*q.m/60);ch.push([q.t,k]);left-=k}
 return {I,W,fits,E,direct,best,smart:costOf(a,ch)}}
const seg=(k,val,o,lab)=>`<div class="seg" role="group" aria-label="${lab}">${o.map(([v,l])=>`<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(val)===String(v)}">${l}</button>`).join('')}</div>`;
const line=(l,v)=>`<div class="line"><span>${l}</span><span>${v}</span></div>`;
const dt=(kd,kt,lab)=>`<div><span class="lab">${lab}</span><div class="dt"><input type="date" id="e${kd}" data-k="${kd}" value="${S[kd]}" aria-label="${lab} – ${T.date}"${parseD(S[kd])?'':' class="bad"'}><input type="time" id="e${kt}" data-k="${kt}" step="900" value="${S[kt]}" aria-label="${lab} – ${T.time}"${parseT(S[kt])?'':' class="bad"'}></div></div>`;
const nin=(id,k,lab,lo,hi,st,hint)=>{const ok=num(S[k],lo,hi)!=null;return `<div><label for="${id}">${lab}</label><input type="number" id="${id}" data-k="${k}" min="${lo}" max="${hi}" step="${st}" inputmode="decimal" value="${S[k]}"${ok?'':' class="bad"'}>${ok?'':`<p class="err">${T.errRange(lo,hi)}</p>`}${hint?`<p class="hint">${hint}</p>`:''}</div>`};
function exampleK(){const W0=win();if(W0.err)return 0;for(let k=1;k<=EXBACK;k++){const W=win(k);if(priced(S.area,W))return k}return 0}
function render(){const box=$('ecalc');if(!box)return;const a=S.area,I=inp(),W0=win();
 let h=`<div class="fgrid">
  <div><label>${T.area}</label>${seg('area',a,AREAS.map(x=>[x,x]),T.area)}</div>
  <div><label>${T.amount}</label>${seg('mode',S.mode,[['kwh','kWh'],['mil',T.milU]],T.amount)}</div>
  ${S.mode==='kwh'?nin('ekwh','kwh',T.kwhL,1,150,1,T.kwhH(n0(20/CFG.ev.mil))):nin('emil','mil',T.milL,1,100,1,T.milH(n0(CFG.ev.mil)))}
  ${nin('ekw','kw',T.kwL,1,22,0.1,T.kwH)}
  ${dt('plugD','plug',T.plugL)}${dt('readyD','ready',T.readyL)}</div>`;
 let W=W0;const has=!W0.err&&priced(a,W0);
 if(W0.err)h+=`<p class="warn3">${W0.err}</p>`;
 else if(!I.ok)h+=`<p class="warn3">${T.fix}</p>`;
 else if(PR.busy&&!has)h+=`<p class="note" role="status">${T.load}</p>`;
 else if(!has){h+=`<p class="warn3">${T.missing}</p>`;
  if(!S.ex)h+=`<div class="nav2" style="margin-top:8px"><button type="button" class="btn ghost" id="exBtn">${T.exBtn}</button></div>`;
  else{const k=exampleK();if(k){W=win(k)}else{h+=`<p class="note">${PR.busy?T.load:T.exNone}</p>`;W=null}}}
 const P=W&&!W.err&&I.ok&&(has||S.ex)?plan(a,W):null;
 if(P){const D=P.direct,Bc=P.best,Sm=P.smart,per=D?D.tot/(P.E*CFG.ev.eff/CFG.ev.mil):null,hist=W.k>0;
  h+=`${hist?`<div class="exb"><b>${T.exH}</b> ${T.exP(when(W.s),when(W.e),W.k)}</div>`:''}${P.fits?'':`<p class="warn3">${T.short(n0(P.E*CFG.ev.eff))}</p>`}
  <div class="res" style="margin-top:18px"><div class="ro"><span class="lbl">${T.resL(n0(P.E*CFG.ev.eff),n0(P.E*CFG.ev.eff/CFG.ev.mil),n0(I.kw))}</span><span class="v">${D?kr(D.tot):'–'}</span>
   ${per!=null?`<span class="lbl" style="margin-top:6px">${T.perMil(kr(per))}</span>`:''}
   ${Bc?`<span class="lbl" style="margin-top:10px">${T.bestL(when(W.e))}</span><span class="v2">${T.at} ${when(Bc.s)} · ${kr(Bc.c.tot)}</span>`:''}
   ${Sm?`<span class="lbl" style="margin-top:10px">${T.smartL(when(W.e))}</span><span class="v2">${kr(Sm.tot)}</span>`:''}
   <p><b>${hist?T.exH+' ':''}${T.period(when(W.s),when(W.e))}</b></p></div>
   <div class="lines"><h3>${T.incH}</h3>${D?line(T.incGrid(n0(P.E),n0(P.E*CFG.ev.eff)),n1(P.E)+' kWh')+line(T.incSpot(ore(D.avg)),kr(D.spot))+line(T.incFee(n1(fee()*100)),kr(D.fee))+line(T.incNet(n1(net()*100)),kr(D.net))+line(T.incTax(n1(tax()*100)),kr(D.tax))+line(T.incVat,kr(D.vat))+line('<b>'+T.incTot+'</b>','<b>'+kr(D.tot)+'</b>'):''}
   <p class="note" style="margin:10px 0 4px">${T.fixed}</p></div></div>
  <div class="info">${T.contract}</div>`;
  if(D){const sb=Bc?D.tot-Bc.c.tot:0,ss=Sm?D.tot-Sm.tot:0;h+=`<div class="sv">${sb>=.005||ss>=.005?T.save(Bc?when(Bc.s):'',kr(Math.max(0,sb)),kr(Math.max(0,ss)),Math.round(Math.max(sb,ss)/D.tot*100),!!Bc&&sb>=.005):T.saveNo}</div><p class="note" style="margin-top:6px">${T.saveNote}</p>`}
  h+=`<div class="box2"><h3>${T.effH}</h3><p>${T.effP}</p></div>`;
  h+=`<details class="more" id="eedit"${S.edit?' open':''}><summary>${T.editH}</summary><p class="hint">${T.editP(n1(CFG.fee),n1(CFG.net))}</p>
   <div class="fgrid"><div><label for="efee">${T.feeL}</label><input type="number" id="efee" data-k="fee" min="0" step="0.1" inputmode="decimal" value="${S.fee}"></div>
   <div><label for="enet">${T.netL}</label><input type="number" id="enet" data-k="net" min="0" step="0.1" inputmode="decimal" value="${S.net}"></div>
   <div><label for="etax">${T.taxL}</label><select id="etax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div></div>
   <p class="hint">${T.editSave}</p></details>`;
  h+=`<h2 class="h3x">${T.areaH(n0(P.E*CFG.ev.eff))}</h2><div class="tblw"><table class="wt"><thead><tr><th>${T.area}</th><th>${T.colDirect(when(W.s))}</th><th>${T.colBest}</th><th>${T.colSmart}</th></tr></thead><tbody>${AREAS.map(x=>{const q=plan(x,W);
    return `<tr${x===a?' class="me"':''}><th scope="row">${x}</th><td>${q&&q.direct?kr(q.direct.tot):'–'}</td><td>${q&&q.best?`${kr(q.best.c.tot)} <small>${T.at} ${when(q.best.s)}</small>`:'–'}</td><td>${q&&q.smart?kr(q.smart.tot):'–'}</td></tr>`}).join('')}</tbody></table></div>
   <p class="note">${T.areaN(when(W.e))} ${T.period(when(W.s),when(W.e))}</p>`;
  if(PR.at)h+=`<p class="note">${T.src(hm(PR.at))}</p>`}
 box.innerHTML=h}
function refresh(){const W=win();if(!W.err)ensure(W.dates);render()}
async function loadExample(){for(let k=1;k<=EXBACK;k++){const W=win(k);if(W.err)return;await ensure(W.dates);if(priced(S.area,W))break}render()}
document.addEventListener('click',e=>{const b=e.target.closest('#ecalc button');if(!b)return;
 if(b.id==='exBtn'){S.ex=true;render();loadExample();return}
 const k=b.dataset.k;if(!k)return;if(k==='area'){S.area=b.dataset.v;store.set('ek_area',S.area);if(S.ex)loadExample()}else S[k]=b.dataset.v;render()});
document.addEventListener('change',e=>{const el=e.target;if(!el.closest||!el.closest('#ecalc')||!el.dataset.k)return;const k=el.dataset.k;S[k]=el.value;
 if(k==='fee'||k==='net'){const c=store.get('ek_calc',{})||{};c[k]=el.value;store.set('ek_calc',c)}if(k==='tax')store.set('ek_tax',el.value);
 if(['plugD','plug','readyD','ready'].includes(k)){S.ex=false;refresh()}else render();const n=$(el.id);if(n)n.focus()});
addEventListener('toggle',e=>{if(e.target.id==='eedit')S.edit=e.target.open},true);
refresh();
}
