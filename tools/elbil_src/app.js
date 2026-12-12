{
// Normalvärden och hjälpfunktioner kopieras vid bygget från tools/dag_src/app.js ("Räkna på din dag").
/*@@SHARED@@*/
/*@@T@@*/
const $=id=>document.getElementById(id),AREAS=['SE1','SE2','SE3','SE4'],Q=9e5,M=6e4;
const n2=v=>v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2});
const n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const n0=v=>v.toLocaleString(DLOC,{maximumFractionDigits:1});
const kr=v=>(v>=100?Math.round(v).toLocaleString(DLOC):n2(v))+' kr',ore=v=>n1(v*100)+' öre';
const hm=t=>{const p=parts(t);return T.hm(+p.hour%24,+p.minute)};
const parseT=s=>/^\d{2}:\d{2}$/.test(s||'')?[+s.slice(0,2),+s.slice(3)]:null;
const num=(v,lo,hi)=>{const x=parseFloat(String(v).replace(',','.'));return isFinite(x)&&x>=lo&&x<=hi?x:null};
const calc0=store.get('ek_calc',{})||{};
const S={area:AREAS.includes(store.get('ek_area','SE3'))?store.get('ek_area','SE3'):'SE3',mode:'kwh',kwh:String(DEF.elbil.kwh),mil:String(+DEF.elbil.kwh/CFG.ev.mil),kw:String(CFG.ev.kw),
 plug:DEF.elbil.start,ready:String(CFG.evReady).padStart(2,'0')+':00',night:0,
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
S.edit=S.fee!==String(CFG.fee)||S.net!==String(CFG.net)||S.tax!=='normal';
let PR={state:'load',map:{},at:null},auto=true;
// Dagar: [i går, i dag, i morgon]
function days(){const p=parts(Date.now()),y=+p.year,m=+p.month,d=+p.day,out=[];for(let k=-1;k<2;k++){const u=new Date(Date.UTC(y,m-1,d+k));out.push([u.getUTCFullYear(),u.getUTCMonth()+1,u.getUTCDate()])}return out}
async function load(){const ds=days(),map={};
 await Promise.all(AREAS.map(async a=>{const m=new Map();for(const d of ds){try{for(const [t,v] of await fetchDay(a,...d))if(isFinite(v))m.set(t,v)}catch(e){}}map[a]=m}));
 PR={state:Object.values(map).some(m=>m.size)?'ok':'none',map,at:Date.now()};
 if(auto&&!win(S.area).priced)S.night=-1;render()}
const spot=(a,t)=>{const m=PR.map[a];if(!m)return null;const v=m.get(t-((t%Q)+Q)%Q);return v==null?null:v};
const fee=()=>Math.max(0,parseFloat(String(S.fee).replace(',','.'))||0)/100,net=()=>Math.max(0,parseFloat(String(S.net).replace(',','.'))||0)/100;
const tax=()=>S.tax==='north'?taxPair()[1]:taxPair()[0];
// Indata: energi till batteriet och från elnätet (laddförluster enligt CFG.ev.eff), effekt
function inp(){const kw=num(S.kw,1,22),bat=S.mode==='mil'?(num(S.mil,1,100)!=null?num(S.mil,1,100)*CFG.ev.mil:null):num(S.kwh,1,150);
 return {kw,bat,grid:bat!=null?bat/CFG.ev.eff:null,ok:kw!=null&&bat!=null}}
// Laddfönstret: från anslutning till "klar senast", natten som valts (0 = i kväll, -1 = förra natten)
function win(a){const ds=days(),d0=ds[1+S.night],d1=ds[2+S.night],p=parseT(S.plug),r=parseT(S.ready);if(!p||!r)return {bad:true};
 const s=local(d0[0],d0[1],d0[2],p[0],p[1]),e0=local(d0[0],d0[1],d0[2],r[0],r[1]),e=e0>s?e0:local(d1[0],d1[1],d1[2],r[0],r[1]);
 let priced=true;for(let t=s;t<e;t+=Q)if(spot(a||S.area,t)==null){priced=false;break}return {s,e,priced}}
// Kostnad för en mängd el fördelad på minuter: [[t, kWh], …]. Samma formel som perKwh() i "Räkna på din dag".
function costOf(a,chunks){let sp=0,E=0;for(const [t,k] of chunks){const v=spot(a,t);if(v==null)return null;sp+=k*v;E+=k}
 const c={spot:sp,fee:E*fee(),net:E*net(),tax:E*tax(),E};const ex=c.spot+c.fee+c.net+c.tax;c.vat=ex*(VAT-1);c.tot=ex*VAT;c.avg=sp/E;return c}
function flat(s,E,kw){const out=[],per=kw/60;let left=E,t=s;while(left>1e-9){const k=Math.min(per,left);out.push([t,k]);left-=k;t+=M}return out}
function plan(a){const I=inp(),W=win(a);if(!I.ok||W.bad)return null;const dur=Math.ceil(I.grid/I.kw*60)*M,room=W.e-W.s;
 const fits=dur<=room,E=fits?I.grid:I.kw*room/36e5;
 const direct=costOf(a,flat(W.s,E,I.kw));
 let best=null;if(fits)for(let s=Math.ceil(W.s/Q)*Q;s+dur<=W.e;s+=Q){const c=costOf(a,flat(s,E,I.kw));if(c&&(!best||c.tot<best.c.tot-1e-9))best={s,c}}
 // Smart laddning: de billigaste kvartarna mellan anslutning och klar-tid
 let smart=null;{const qs=[];for(let t=Math.floor(W.s/Q)*Q;t<W.e;t+=Q){const from=Math.max(t,W.s),to=Math.min(t+Q,W.e);if(to>from)qs.push({t:from,m:(to-from)/M,v:spot(a,t)})}
  if(qs.every(q=>q.v!=null)){qs.sort((x,y)=>x.v-y.v||x.t-y.t);let left=E;const ch=[];const used=[];for(const q of qs){if(left<=1e-9)break;const k=Math.min(left,I.kw*q.m/60);ch.push([q.t,k]);used.push(q.t);left-=k}
   smart={c:costOf(a,ch),first:Math.min(...used),last:Math.max(...used),n:used.length}}}
 return {I,W,dur,fits,E,direct,best,smart}}
const seg=(k,val,o,lab)=>`<div class="seg" role="group" aria-label="${lab}">${o.map(([v,l])=>`<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(val)===String(v)}">${l}</button>`).join('')}</div>`;
const line=(l,v)=>`<div class="line"><span>${l}</span><span>${v}</span></div>`;
const tin=(id,k,lab)=>`<div><label for="${id}">${lab}</label><input type="time" id="${id}" data-k="${k}" step="900" value="${S[k]}"${parseT(S[k])?'':' class="bad"'}>${parseT(S[k])?'':`<p class="err">${T.errTime}</p>`}</div>`;
const nin=(id,k,lab,lo,hi,st,hint)=>{const ok=num(S[k],lo,hi)!=null;return `<div><label for="${id}">${lab}</label><input type="number" id="${id}" data-k="${k}" min="${lo}" max="${hi}" step="${st}" inputmode="decimal" value="${S[k]}"${ok?'':' class="bad"'}>${ok?'':`<p class="err">${T.errRange(lo,hi)}</p>`}${hint?`<p class="hint">${hint}</p>`:''}</div>`};
function render(){const box=$('ecalc');if(!box)return;const a=S.area,ok=PR.state==='ok',P=ok?plan(a):null,I=inp(),W=win(a);
 let h=`<div class="fgrid">
  <div><label>${T.area}</label>${seg('area',a,AREAS.map(x=>[x,x]),T.area)}</div>
  <div><label>${T.amount}</label>${seg('mode',S.mode,[['kwh','kWh'],['mil',T.milU]],T.amount)}</div>
  ${S.mode==='kwh'?nin('ekwh','kwh',T.kwhL,1,150,1,T.kwhH(n0(20/CFG.ev.mil))):nin('emil','mil',T.milL,1,100,1,T.milH(n0(CFG.ev.mil)))}
  ${nin('ekw','kw',T.kwL,1,22,0.1,T.kwH)}
  ${tin('eplug','plug',T.plugL)}${tin('eready','ready',T.readyL)}
  <div><label>${T.nightL}</label>${seg('night',S.night,[[0,T.tonight],[-1,T.lastNight]],T.nightL)}</div></div>`;
 if(PR.state==='load')h+=`<p class="note" role="status">${T.load}</p>`;
 else if(!ok)h+=`<p class="warn3">${T.none}</p>`;
 else if(!P)h+=`<p class="warn3">${T.fix}</p>`;
 else if(!W.priced&&S.night===0)h+=`<p class="warn3">${T.noTomorrow}</p>`;
 else{const D=P.direct,Bc=P.best,Sm=P.smart&&P.smart.c,per=D?D.tot/(P.E*CFG.ev.eff/CFG.ev.mil):null;
  h+=`${auto&&S.night===-1?`<p class="note">${T.autoN}</p>`:''}${P.fits?'':`<p class="warn3">${T.short(n0(P.E*CFG.ev.eff))}</p>`}
  <div class="res" style="margin-top:18px"><div class="ro"><span class="lbl">${T.resL(n0(P.E*CFG.ev.eff),n0(P.E*CFG.ev.eff/CFG.ev.mil),n0(I.kw),hm(P.W.s))}</span><span class="v">${D?kr(D.tot):'–'}</span>
   ${per!=null?`<span class="lbl" style="margin-top:6px">${T.perMil(kr(per))}</span>`:''}
   ${Bc?`<span class="lbl" style="margin-top:10px">${T.bestL(hm(P.W.e))}</span><span class="v2">${T.at} ${hm(Bc.s)} · ${kr(Bc.c.tot)}</span>`:''}
   ${Sm?`<span class="lbl" style="margin-top:10px">${T.smartL(hm(P.W.e))}</span><span class="v2">${kr(Sm.tot)}</span>`:''}
   <p>${T.dateL(hm(P.W.s),hm(P.W.e),S.night===0?T.tonight.toLowerCase():T.lastNight.toLowerCase())}</p></div>
   <div class="lines"><h3>${T.incH}</h3>${D?line(T.incGrid(n0(P.E),n0(P.E*CFG.ev.eff)),n1(P.E)+' kWh')+line(T.incSpot(ore(D.avg)),kr(D.spot))+line(T.incFee(n1(fee()*100)),kr(D.fee))+line(T.incNet(n1(net()*100)),kr(D.net))+line(T.incTax(n1(tax()*100)),kr(D.tax))+line(T.incVat,kr(D.vat))+line('<b>'+T.incTot+'</b>','<b>'+kr(D.tot)+'</b>'):''}
   <p class="note" style="margin:10px 0 4px">${T.fixed}</p></div></div>`;
  if(D&&(Bc||Sm)){const sb=Bc?D.tot-Bc.c.tot:0,ss=Sm?D.tot-Sm.tot:0;h+=`<div class="sv">${sb>=.005||ss>=.005?T.save(Bc?hm(Bc.s):'',kr(Math.max(0,sb)),kr(Math.max(0,ss)),Math.round(Math.max(sb,ss)/D.tot*100),!!Bc):T.saveNo}</div>`}
  h+=`<div class="box2"><h3>${T.effH}</h3><p>${T.effP}</p></div>`;
  h+=`<details class="more" id="eedit"${S.edit?' open':''}><summary>${T.editH}</summary><p class="hint">${T.editP(n1(CFG.fee),n1(CFG.net))}</p>
   <div class="fgrid"><div><label for="efee">${T.feeL}</label><input type="number" id="efee" data-k="fee" min="0" step="0.1" inputmode="decimal" value="${S.fee}"></div>
   <div><label for="enet">${T.netL}</label><input type="number" id="enet" data-k="net" min="0" step="0.1" inputmode="decimal" value="${S.net}"></div>
   <div><label for="etax">${T.taxL}</label><select id="etax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div></div>
   <p class="hint">${T.editSave}</p></details>`;
  h+=`<h2 class="h3x">${T.areaH(n0(P.E*CFG.ev.eff))}</h2><div class="tblw"><table class="wt"><thead><tr><th>${T.area}</th><th>${T.colDirect(hm(P.W.s))}</th><th>${T.colBest}</th><th>${T.colSmart}</th></tr></thead><tbody>${AREAS.map(x=>{const q=plan(x);
    return `<tr${x===a?' class="me"':''}><th scope="row">${x}</th><td>${q&&q.direct?kr(q.direct.tot):'–'}</td><td>${q&&q.best?`${kr(q.best.c.tot)} <small>${T.at} ${hm(q.best.s)}</small>`:'–'}</td><td>${q&&q.smart&&q.smart.c?kr(q.smart.c.tot):'–'}</td></tr>`}).join('')}</tbody></table></div>
   <p class="note">${T.areaN(hm(P.W.e))}</p>`;
  h+=`<p class="note">${T.src(hm(PR.at))}</p>`}
 box.innerHTML=h}
document.addEventListener('click',e=>{const b=e.target.closest('#ecalc button[data-k]');if(!b)return;const k=b.dataset.k;
 if(k==='area'){S.area=b.dataset.v;store.set('ek_area',S.area)}else if(k==='night'){S.night=+b.dataset.v;auto=false}else S[k]=b.dataset.v;render()});
document.addEventListener('change',e=>{const el=e.target;if(!el.closest||!el.closest('#ecalc')||!el.dataset.k)return;const k=el.dataset.k;S[k]=el.value;
 if(k==='fee'||k==='net'){const c=store.get('ek_calc',{})||{};c[k]=el.value;store.set('ek_calc',c)}if(k==='tax')store.set('ek_tax',el.value);
 render();const n=$(el.id);if(n)n.focus()});
addEventListener('toggle',e=>{if(e.target.id==='eedit')S.edit=e.target.open},true);
render();load();
}
