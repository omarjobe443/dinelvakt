{
// Normalvärden och hjälpfunktioner kopieras vid bygget från tools/dag_src/app.js ("Räkna på din dag").
/*@@SHARED@@*/
/*@@T@@*/
/*@@APPS@@*/
const $=id=>document.getElementById(id),AREAS=['SE1','SE2','SE3','SE4'],Q=9e5,M=6e4,KETTLE=4.186*90/3600;
const n2=v=>v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2});
const n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const nk=v=>v.toLocaleString(DLOC,{maximumFractionDigits:v<1?3:v<10?2:1});
const kr=v=>(v>=100?Math.round(v).toLocaleString(DLOC):n2(v))+' kr',ore=v=>n1(v*100)+' öre';
const hm=t=>{const p=parts(t);return T.hm(+p.hour%24,+p.minute)};
const dm=t=>{const p=parts(t);return new Date(Date.UTC(+p.year,p.month-1,+p.day,12)).toLocaleDateString(DLOC,{day:'numeric',month:'short',timeZone:'UTC'})};
const when=t=>T.when(dm(t),hm(t));
const parseT=s=>/^\d{2}:\d{2}$/.test(s||'')?[+s.slice(0,2),+s.slice(3)]:null;
const parseD=s=>/^\d{4}-\d{2}-\d{2}$/.test(s||'')?[+s.slice(0,4),+s.slice(5,7),+s.slice(8)]:null;
const dstr=(y,m,d)=>new Date(Date.UTC(y,m-1,d)).toISOString().slice(0,10);
const shiftD=(s,k)=>{const d=parseD(s);return dstr(d[0],d[1],d[2]+k)};
const today=()=>{const p=parts(Date.now());return dstr(+p.year,+p.month,+p.day)};
const num=(v,lo,hi)=>{const x=parseFloat(String(v).replace(',','.'));return isFinite(x)&&x>=lo&&x<=hi?x:null};
const blank=v=>v==null||String(v).trim()==='';
const PERD={d:1,w:7,m:365/12};
const LIM={w:[1,20000],kwh:[0.01,20],yr:[1,5000],L:[0.1,3],n:[1,100],share:[1,100],h:[0.05,24],min:[1,1440]};
const calc0=store.get('ek_calc',{})||{};
const S={area:AREAS.includes(store.get('ek_area','SE3'))?store.get('ek_area','SE3'):'SE3',mode:'app',app:APPS[0].id,v:APPS[0].v[0].id,
 pm:'avg',d:today(),tm:'19:00',
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
S.edit=S.fee!==String(CFG.fee)||S.net!==String(CFG.net)||S.tax!=='normal';
const OWN={id:'own',m:'w',w:null,t:1,u:'h',cnt:1,per:'d',ex:true};
const app=()=>APPS.find(a=>a.id===S.app)||APPS[0];
const vr=()=>S.mode==='own'?OWN:(app().v.find(x=>x.id===S.v)||app().v[0]);
// Fyll fälten med apparatens normalvärden (tomma fält där det saknas ett tillförlitligt värde)
function reset(){const V=vr();S.w=V.w!=null?String(V.w):'';S.kwh=V.kwh!=null?String(V.kwh):'';S.yr=V.yr!=null?String(V.yr):'';
 S.L=V.L!=null?String(V.L):'';S.per=V.per||'d';S.share='';
 // Apparater utan tillförlitligt normalvärde: tid och antal visas bara som exempel i fälten tills användaren fyller i dem
 S.t=V.ex||V.t==null?'':String(V.t);S.n=V.ex?'':String(V.cnt||1);if(V.m==='yr')S.pm='avg'}
// Läs apparat ur #-adressen (t.ex. #tv, #frys, #egna). Returnerar true om valet ändrades.
function fromHash(){const h=decodeURIComponent(location.hash.slice(1));const was=S.mode+'|'+S.app+'|'+S.v;
 if(!h){S.mode='app';S.app=APPS[0].id;S.v=APPS[0].v[0].id}else if(h==='egna'||h==='own')S.mode='own';else{const a=APPS.find(x=>x.id===h||x.v.some(v=>v.id===h));if(!a)return false;S.mode='app';S.app=a.id;const v=a.v.find(v=>v.id===h);S.v=v?v.id:a.v[0].id}
 return was!==S.mode+'|'+S.app+'|'+S.v}
fromHash();
reset();
// Nytt val ger en ny post i historiken, så att bakåt- och framåtknapparna fungerar
function setHash(){const h='#'+(S.mode==='own'?T.ownHash:(app().v.length>1?S.v:S.app));if(location.hash===h)return;try{history.pushState(null,'',h)}catch(e){}}
// Elpriser: kvartspriser per elområde och datum
const PR={map:Object.fromEntries(AREAS.map(a=>[a,new Map()])),done:new Set(),busy:0,fail:new Set(),at:null};
async function ensure(a,dates){const todo=dates.filter(d=>!PR.done.has(a+'|'+d));if(!todo.length)return;todo.forEach(d=>PR.done.add(a+'|'+d));PR.busy++;render();
 await Promise.all(todo.map(async d=>{try{const p=parseD(d);for(const [t,v] of await fetchDay(a,p[0],p[1],p[2]))if(isFinite(v))PR.map[a].set(t,v)}catch(e){PR.fail.add(a+'|'+d)}}));
 PR.busy--;PR.at=Date.now();render()}
const spot=(a,t)=>{const v=PR.map[a].get(t-((t%Q)+Q)%Q);return v==null?null:v};
// Månadens medelpris hittills: enkelt medelvärde av alla kvartspriser från den 1:a till nu.
// Den 1:a i månaden används hela föregående månad, eftersom det annars finns för få priser.
function monSpan(){const p=parts(Date.now()),y=+p.year,m=+p.month,d=+p.day;
 if(d===1){const pm=m===1?12:m-1,py=m===1?y-1:y,last=new Date(Date.UTC(py,pm,0)).getUTCDate();return {from:dstr(py,pm,1),to:dstr(py,pm,last),end:local(y,m,1,0,0),prev:true}}
 return {from:dstr(y,m,1),to:dstr(y,m,d),end:Math.floor(Date.now()/Q)*Q+Q,prev:false}}
function monDates(){const s=monSpan(),out=[];for(let d=s.from;d<=s.to;d=shiftD(d,1))out.push(d);return out}
function monAvg(a){const s=monSpan(),f=parseD(s.from),t0=local(f[0],f[1],f[2],0,0);let sum=0,n=0,miss=0;
 for(let t=t0;t<s.end;t+=Q){const v=spot(a,t);if(v==null)miss++;else{sum+=v;n++}}
 return n&&miss<=8?{avg:sum/n,n,miss,from:t0,to:s.end,prev:s.prev}:null}
const fee=()=>Math.max(0,parseFloat(String(S.fee).replace(',','.'))||0)/100,net=()=>Math.max(0,parseFloat(String(S.net).replace(',','.'))||0)/100;
const tax=()=>S.tax==='north'?taxPair()[1]:taxPair()[0];
function split(E,sp){const c={spot:sp,fee:E*fee(),net:E*net(),tax:E*tax(),E};const ex=c.spot+c.fee+c.net+c.tax;c.vat=ex*(VAT-1);c.tot=ex*VAT;c.avg=E?sp/E:0;return c}
const atAvg=(E,avg)=>split(E,E*avg);
function costOf(a,s,dur,E){let sp=0;const per=E/(dur/M);for(let t=s;t<s+dur;t+=M){const v=spot(a,t);if(v==null)return null;sp+=per*v}return split(E,sp)}
// Indata → energi per användning (kWh), tid per användning (ms), användningar per dag
function inp(){const V=vr(),e={},g=(k,L)=>{const x=num(S[k],L[0],L[1]);if(x==null)e[k]=blank(S[k])?T.errNeed:T.errRange(L[0],L[1]);return x};
 let E=null,dur=null,upper=false,full=false,perDay=1,h=null;
 if(V.m!=='yr'){const tt=g('t',V.u==='min'?LIM.min:LIM.h);if(tt!=null)h=V.u==='min'?tt/60:tt;const n=g('n',LIM.n);if(n!=null)perDay=n/PERD[S.per]||1}
 if(V.m==='w'||V.m==='thermo'){const w=g('w',LIM.w);let sh=1;if(!blank(S.share)){const x=num(S.share,1,100);if(x==null)e.share=T.errRange(1,100);else sh=x/100}else if(V.m==='thermo')upper=true;else if(S.mode==='own')full=true;
  if(w!=null&&h!=null){E=w/1000*h*sh;dur=h*36e5}}
 else if(V.m==='run'){const k=g('kwh',LIM.kwh);if(k!=null&&h!=null){E=k;dur=h*36e5}}
 else if(V.m==='kettle'){const L=g('L',LIM.L);if(L!=null&&h!=null){E=L*KETTLE;dur=h*36e5}}
 else if(V.m==='yr'){const y=g('yr',LIM.yr);if(y!=null){E=y/365;dur=864e5;perDay=1}}
 const ok=!Object.keys(e).length&&E!=null;return {ok,e,E,dur,perDay,upper,full,V,cont:V.m==='yr'}}
function win(I){if(S.pm!=='at'||I.cont)return null;const d=parseD(S.d);if(!d)return {err:T.errTime};
 if(I.cont)return {s:local(d[0],d[1],d[2],0,0),e:local(d[0],d[1],d[2]+1,0,0)};
 const t=parseT(S.tm);if(!t)return {err:T.errTime};const s=local(d[0],d[1],d[2],t[0],t[1]);return {s,e:s+I.dur}}
function winDates(W){const out=[];for(let d=ymd(W.s);d<=ymd(W.e-1);d=shiftD(d,1))out.push(d);return out}
const seg=(k,val,o,lab)=>`<div class="seg" role="group" aria-label="${lab}">${o.map(([v,l])=>`<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(val)===String(v)}">${l}</button>`).join('')}</div>`;
const line=(l,v)=>`<div class="line"><span>${l}</span><span>${v}</span></div>`;
const nin=(k,lab,step,hint,err,ph)=>{const bad=err&&err!==T.errNeed;return `<div><label for="a_${k}">${lab}</label><input type="number" id="a_${k}" data-k="${k}" min="0" step="${step}" inputmode="decimal" value="${S[k]}"${ph!=null?` placeholder="${T.ex(ph)}"`:''}${bad?' class="bad" aria-invalid="true"':''}>${bad?`<p class="err">${err}</p>`:''}${hint?`<p class="hint">${hint}</p>`:''}</div>`};
function fields(I){const V=I.V,e=I.e,h=[];
 if(V.m==='w'||V.m==='thermo')h.push(nin('w',T.wL,1,S.mode==='own'?T.wOwnH:(V.w!=null?T.defH(V):T.wNeedH(V)),e.w));
 if(V.m==='run')h.push(nin('kwh',T.kwhL,0.01,V.kwh!=null?T.defH(V):T.kwhNeedH(V),e.kwh));
 if(V.m==='yr')h.push(nin('yr',T.yrL,1,T.defH(V),e.yr));
 if(V.m==='kettle')h.push(nin('L',T.LL,0.1,T.LH(n2(KETTLE)),e.L));
 if(V.m!=='yr'){h.push(nin('t',V.u==='min'?T.tMin(V.m):T.tH(V.m),V.u==='min'?1:0.25,V.m==='run'?T.runTH:'',e.t,V.ex&&V.t!=null?String(V.t).replace('.',DLOC==='sv-SE'?',':'.'):null));
  h.push(`<div><label for="a_n">${T.nL}</label><div class="dt nper"><input type="number" id="a_n" data-k="n" min="1" step="1" inputmode="numeric" value="${S.n}"${V.ex?` placeholder="${T.ex(V.cnt||1)}"`:''}${e.n&&e.n!==T.errNeed?' class="bad"':''}><select id="a_per" data-k="per" aria-label="${T.perL}">${[['d',T.perD(S.n)],['w',T.perW(S.n)],['m',T.perM(S.n)]].map(([v,l])=>`<option value="${v}"${S.per===v?' selected':''}>${l}</option>`).join('')}</select></div>${e.n&&e.n!==T.errNeed?`<p class="err">${e.n}</p>`:''}</div>`)}
 if(V.m==='thermo'||S.mode==='own')h.push(nin('share',T.shL,1,S.mode==='own'?T.shOwnH:T.shH,e.share));
 return h.join('')}
function render(){const box=$('acalc');if(!box)return;const a=S.area,I=inp(),A=app(),V=I.V;
 let h=`<div class="fgrid"><div class="full"><label>${T.modeL}</label>${seg('mode',S.mode,[['app',T.modeApp],['own',T.modeOwn]],T.modeL)}</div>`;
 if(S.mode==='app'){h+=`<div class="full"><label for="a_app">${T.appL}</label><select id="a_app" data-k="app">${APPS.map(x=>`<option value="${x.id}"${x.id===A.id?' selected':''}>${x.n}</option>`).join('')}</select><p class="hint">${T.deep}</p></div>`;
  if(A.v.length>1)h+=`<div class="full"><label>${T.varL}</label>${seg('v',V.id,A.v.map(x=>[x.id,x.n]),T.varL)}</div>`}
 h+=fields(I);
 h+=`<div class="full"><label>${T.area}</label>${seg('area',a,AREAS.map(x=>[x,x]),T.area)}</div>
  ${I.cont?'':`<div class="full"><label>${T.pmL}</label>${seg('pm',S.pm,[['avg',monSpan().prev?T.pmPrev:T.pmAvg],['at',T.pmAt]],T.pmL)}</div>`}`;
 if(S.pm==='at'&&!I.cont)h+=`<div class="full"><span class="lab">${T.startL}</span><div class="dt"><input type="date" id="a_d" data-k="d" value="${S.d}" aria-label="${T.date}"${parseD(S.d)?'':' class="bad"'}><input type="time" id="a_tm" data-k="tm" step="900" value="${S.tm}" aria-label="${T.time}"${parseT(S.tm)?'':' class="bad"'}></div></div>`;
 h+=`</div>`;
 if(V.note)h+=`<p class="info">${V.note}</p>`;
 const mon=monAvg(a);let W=null,at=null,wmiss=false;
 if(I.ok&&S.pm==='at'&&!I.cont){W=win(I);if(!W.err){if(W.e-W.s>864e5)W={err:T.errLong};else{at=costOf(a,W.s,W.e-W.s,I.E);wmiss=!at}}}
 if(!I.ok)h+=`<p class="warn3">${T.fix}</p>`;
 else if(W&&W.err)h+=`<p class="warn3">${W.err}</p>`;
 else if(!mon&&PR.busy)h+=`<p class="note" role="status">${T.load}</p>`;
 else if(!mon)h+=`<p class="warn3">${T.noMon}</p>`;
 else{const u=at||atAvg(I.E,mon.avg),day=I.E*I.perDay,ca=atAvg(day,mon.avg),yr=ca.tot*365,mo=yr/12,up=I.upper?T.upTo+' ':'';
  const perL=I.cont?T.perDayL:T.perUseL;
  if(wmiss)h+=`<p class="warn3">${PR.busy?T.load:T.missing}</p>`;
  h+=`<div class="res" style="margin-top:18px"><div class="ro"><span class="lbl">${perL(at?T.atTime(when(W.s),hm(W.e)):T.atAvgL(mon.prev))}</span><span class="v">${up}${kr(u.tot)}</span>
   <span class="lbl" style="margin-top:6px">${up}${nk(I.E)} kWh</span>
   ${I.upper||I.full?`<p class="note" style="margin-top:8px">${I.full?T.upOwn:T.upNote}</p>`:''}</div>
   <div class="lines"><h3>${at?T.sumAt(mon.prev):T.sumH(I.cont)}</h3><div class="tblw"><table class="wt"><thead><tr><th></th><th>kWh</th><th>${T.cost}</th></tr></thead><tbody>
    ${I.cont?'':`<tr><th scope="row">${T.rUse}</th><td>${up}${nk(I.E)}</td><td>${up}${kr(atAvg(I.E,mon.avg).tot)}</td></tr>`}
    <tr><th scope="row">${T.rDay}</th><td>${up}${nk(day)}</td><td>${up}${kr(ca.tot)}</td></tr>
    <tr><th scope="row">${T.rMon}</th><td>${up}${nk(day*365/12)}</td><td>${up}${kr(mo)}</td></tr>
    <tr><th scope="row">${T.rYr}</th><td>${up}${nk(day*365)}</td><td>${up}${kr(yr)}</td></tr></tbody></table></div>
   <p class="note">${T.tblNote(I.cont?'':T.usage(S.n,S.per),ore(mon.avg),T.span(dm(mon.from),dm(mon.to-1),mon.prev),mon.prev)}</p>
   <h3 style="margin-top:18px">${T.incH(I.cont)}</h3>${line(T.incE,(up+nk(I.E))+' kWh')+line(T.incSpot(ore(u.avg)),kr(u.spot))+line(T.incFee(n1(fee()*100)),kr(u.fee))+line(T.incNet(n1(net()*100)),kr(u.net))+line(T.incTax(n1(tax()*100)),kr(u.tax))+line(T.incVat,kr(u.vat))+line('<b>'+T.incTot+'</b>','<b>'+up+kr(u.tot)+'</b>')}
   <p class="note" style="margin:10px 0 4px">${T.fixed}</p></div></div>`;
  h+=`<div class="info"><b>${T.perH}</b> ${at?T.perAt(`${when(W.s)}–${hm(W.e)}`,ore(at.avg),mon.prev):T.perAvg(T.span(dm(mon.from),dm(mon.to-1),mon.prev),ore(mon.avg),mon.prev)}</div>`;
  h+=`<div class="box2"><h3>${T.assH}</h3><ul>${T.ass(I,S.mode).map(x=>`<li>${x}</li>`).join('')}</ul></div>`}
 h+=`<details class="more" id="aedit"${S.edit?' open':''}><summary>${T.editH}</summary><p class="hint">${T.editP(n1(CFG.fee),n1(CFG.net))}</p>
   <div class="fgrid"><div><label for="afee">${T.feeL}</label><input type="number" id="afee" data-k="fee" min="0" step="0.1" inputmode="decimal" value="${S.fee}"></div>
   <div><label for="anet">${T.netL}</label><input type="number" id="anet" data-k="net" min="0" step="0.1" inputmode="decimal" value="${S.net}"></div>
   <div><label for="atax">${T.taxL}</label><select id="atax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div></div>
   <p class="hint">${T.editSave}</p></details>`;
 if(PR.at)h+=`<p class="note">${T.src(hm(PR.at))}</p>`;
 box.innerHTML=h}
function load(){const I=inp();ensure(S.area,monDates());if(S.pm==='at'&&I.ok){const W=win(I);if(W&&!W.err&&W.e-W.s<=864e5)ensure(S.area,winDates(W))}render()}
document.addEventListener('click',e=>{const b=e.target.closest('#acalc button');if(!b)return;const k=b.dataset.k;if(!k)return;const v=b.dataset.v;
 if(k==='area'){S.area=v;store.set('ek_area',v)}else S[k]=v;
 if(k==='mode'||k==='v'){reset();setHash()}
 load();const n=document.querySelector(`#acalc button[data-k="${k}"][data-v="${v}"]`);if(n)n.focus()});
document.addEventListener('change',e=>{const el=e.target;if(!el.closest||!el.closest('#acalc')||!el.dataset.k)return;const k=el.dataset.k;S[k]=el.value;
 if(k==='app'){S.v=app().v[0].id;reset();setHash()}
 if(k==='fee'||k==='net'){const c=store.get('ek_calc',{})||{};c[k]=el.value;store.set('ek_calc',c)}if(k==='tax')store.set('ek_tax',el.value);
 load();const n=$(el.id);if(n)n.focus()});
const onHash=()=>{if(fromHash()){reset();load()}};addEventListener('hashchange',onHash);addEventListener('popstate',onHash);
addEventListener('toggle',e=>{if(e.target.id==='aedit')S.edit=e.target.open},true);
load();
}
