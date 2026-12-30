{
// Sol- och batterikollen. Påslag, överföringsavgift, energiskatt och hjälpfunktioner kopieras vid bygget från
// tools/dag_src/app.js ("Räkna på din dag"), så att alla verktyg räknar med samma siffror.
/*@@SHARED@@*/
/*@@T@@*/
const $=id=>document.getElementById(id),AREAS=['SE1','SE2','SE3','SE4'];
// Orter: ungefärliga koordinater för orten. PVGIS-anropet avrundas till en decimal (cirka 10 km).
const ORTER=[['Malmö',55.6,13.0],['Helsingborg',56.05,12.69],['Kristianstad',56.03,14.16],['Karlskrona',56.16,15.59],['Halmstad',56.67,12.86],['Växjö',56.88,14.81],['Kalmar',56.66,16.36],['Göteborg',57.71,11.97],['Borås',57.72,12.94],['Jönköping',57.78,14.16],['Visby',57.64,18.3],['Trollhättan',58.28,12.29],['Skövde',58.39,13.85],['Linköping',58.41,15.62],['Norrköping',58.59,16.19],['Nyköping',58.75,17.01],['Karlstad',59.38,13.5],['Örebro',59.27,15.21],['Eskilstuna',59.37,16.51],['Västerås',59.61,16.55],['Stockholm',59.33,18.07],['Uppsala',59.86,17.64],['Falun',60.61,15.63],['Gävle',60.67,17.14],['Sundsvall',62.39,17.31],['Östersund',63.18,14.64],['Örnsköldsvik',63.29,18.72],['Umeå',63.83,20.26],['Skellefteå',64.75,20.95],['Luleå',65.58,22.15],['Kiruna',67.86,20.23]];
// Takets riktning i PVGIS konvention: 0 = söder, -90 = öster, 90 = väster. 'ew' = två takhalvor mot öster och väster.
const DIRS=[['s',0],['se',-45],['sw',45],['e',-90],['w',90],['ew',null],['ne',-135],['nw',135],['n',180]];
const HEAT={no:[0,0,0],half:[.5,.5,.5],two:[2/3,2/3,2/3],dk:[0,1/3,2/3]};  // [lägst, huvudfall, högst] andel uppvärmning och varmvatten
const DED={sol:.15,bat:.5,lab:.97,cap:50000};  // Skatteverket: grön teknik 15 % solceller, 50 % batteri, 97 % vid totalentreprenad, högst 50 000 kr per person och år
const n0=v=>Math.round(v).toLocaleString(DLOC),n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const kr=v=>n0(Math.round(v/100)*100)+' kr',krE=v=>n0(v)+' kr';
const num=(v,lo,hi)=>{const x=parseFloat(String(v).replace(/\s/g,'').replace(',','.'));return isFinite(x)&&x>=lo&&x<=hi?x:null};
const blank=v=>v==null||String(v).trim()==='';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const calc0=store.get('ek_calc',{})||{};
const S={ort:'',area:AREAS.includes(store.get('ek_area','SE3'))?store.get('ek_area','SE3'):'SE3',kwp:'',pan:'',panw:'',dir:'',angle:'',use:'',heat:'',
 bat:'no',bcap:'',bpow:'',beff:'',psol:'',pbat:'',pmode:'before',own:'1',nn:'',sd:'',
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
S.edit=S.fee!==String(CFG.fee)||S.net!==String(CFG.net)||S.tax!=='normal';
const SPOT={},PV={},WAIT={};let FB=false;  // svaret på frågan efter resultatet (bara räknat, ingen personuppgift)  // cache: elområde → timpriser, plats/tak → PVGIS-svar
async function getJSON(u){const c=new AbortController(),t=setTimeout(()=>c.abort(),30000);try{const r=await fetch(u,{signal:c.signal});if(!r.ok)throw new Error(r.status);const j=await r.json();if(u.startsWith('/api/pvgis')&&!(j&&j.ey>0&&j.p&&j.p.length===8760))throw new Error('data');return j}finally{clearTimeout(t)}}
function need(key,u){if(key in WAIT)return;WAIT[key]=getJSON(u).then(j=>{(key[0]==='s'?SPOT:PV)[key]=j}).catch(()=>{(key[0]==='s'?SPOT:PV)[key]=false}).then(render)}
const spotKey=a=>'s'+a,pvKey=(o,ang,asp)=>`p${Math.round(o[1]*10)/10},${Math.round(o[2]*10)/10},${ang},${asp}`;
function errs(){const e={};
 if(S.ort==='')e.ort=T.errPick;
 const k=kwp();if(k==null)e.kwp=blank(S.kwp)&&blank(S.pan)?T.errNeed:T.errRange(T.dec(.5),40);
 if(!blank(S.pan)||!blank(S.panw)){if(num(S.pan,1,120)==null)e.pan=blank(S.pan)?T.errNeed:T.errRange(1,120);if(num(S.panw,100,800)==null)e.panw=blank(S.panw)?T.errNeed:T.errRange(100,800)}
 if(S.dir==='')e.dir=T.errPick;
 if(num(S.angle,0,70)==null)e.angle=blank(S.angle)?T.errNeed:T.errRange(0,70);
 if(num(S.use,500,60000)==null)e.use=blank(S.use)?T.errNeed:T.errRange('500','60 000');
 if(S.heat==='')e.heat=T.errPick;
 if(S.bat==='yes'){if(num(S.bcap,1,60)==null)e.bcap=blank(S.bcap)?T.errNeed:T.errRange(1,60);if(num(S.bpow,.5,30)==null)e.bpow=blank(S.bpow)?T.errNeed:T.errRange(T.dec(.5),30);if(num(S.beff,60,100)==null)e.beff=blank(S.beff)?T.errNeed:T.errRange(60,100)}
 if(!blank(S.psol)&&num(S.psol,1000,2e6)==null)e.psol=T.errRange('1 000','2 000 000');
 if(S.bat==='yes'&&!blank(S.pbat)&&num(S.pbat,1000,1e6)==null)e.pbat=T.errRange('1 000','1 000 000');
 for(const x of ['nn','sd'])if(!blank(S[x])&&num(S[x],0,100)==null)e[x]=T.errRange(0,100);
 return e}
// Storlek: antal paneler × effekt per panel om båda är ifyllda, annars kWp
function kwp(){const p=num(S.pan,1,120),w=num(S.panw,100,800);if(p!=null&&w!=null){const k=p*w/1000;return k>=.5&&k<=40?k:null}return num(S.kwp,.5,40)}
const val=(k,d)=>blank(S[k])?d:num(S[k],-1e9,1e9);
const fee=()=>Math.max(0,val('fee',0))/100,net=()=>Math.max(0,val('net',0))/100,tax=()=>S.tax==='north'?taxPair()[1]:taxPair()[0];
// Timme på året (UTC, 2023) → svensk lokal timme. Sommartid 2023: 26 mars 01.00 UTC – 29 oktober 01.00 UTC.
const DST=[(31+28+25)*24+1,(304-1)*24+1];
const locH=h=>(h%24+(h>=DST[0]&&h<DST[1]?2:1))%24;
// Förenklad dygnsprofil för hushållsel (Din Elvakts antagande): lägre på natten, toppar på morgonen och kvällen
const DAYSHAPE=[.6,.55,.55,.55,.55,.6,.9,1.3,1.2,.9,.85,.85,.9,.85,.85,.9,1.1,1.4,1.6,1.5,1.3,1.1,.9,.7];
function loadProfile(temp,use,share){const H=use*(1-share),Q=use*share,w=new Float64Array(8760),d=new Float64Array(8760);let sw=0,sd=0;
 for(let h=0;h<8760;h++){const doy=Math.floor(h/24);w[h]=DAYSHAPE[locH(h)]*(1+.15*Math.cos(2*Math.PI*(doy-15)/365));sw+=w[h];d[h]=Math.max(0,17-temp[h]/10);sd+=d[h]}
 const L=new Float64Array(8760);for(let h=0;h<8760;h++)L[h]=H*w[h]/sw+(sd?Q*d[h]/sd:0);return L}
function pvProfile(sets,k,f){const P=new Float64Array(8760);for(const [j,part] of sets){const sum=j.p.reduce((a,b)=>a+b,0)/1000,sc=sum?j.ey/sum:0;for(let h=0;h<8760;h++)P[h]+=j.p[h]/1000*sc*k*part*f}return P}
// Timsimulering: solel används först i huset, sedan laddas batteriet, resten säljs. Batteriet laddas bara med egen solel.
function sim(P,L,spot,bat){const fe=fee(),ne=net(),tx=tax(),nn=Math.max(0,val('nn',0))/100,sd=Math.max(0,val('sd',0))/100;
 let o={prod:0,use:0,self:0,exp:0,imp:0,costNo:0,costW:0,inc:0,mP:new Float64Array(12),mL:new Float64Array(12),mS:new Float64Array(12)};
 const eta=bat?Math.sqrt(bat.eff):1;let soc=0;
 for(let h=0;h<8760;h++){const sp=spot[h]/1000,buy=(sp+fe+ne+tx)*VAT,sell=sp+nn-sd,p=P?P[h]:0,l=L[h];let imp,exp;
  if(p>=l){let s=p-l,c=0;if(bat){c=Math.min(s,bat.pow,(bat.cap-soc)/eta);soc+=c*eta}exp=s-c;imp=0}
  else{let d=l-p,x=0;if(bat){x=Math.min(d,bat.pow,soc*eta);soc-=x/eta}imp=d-x;exp=0}
  const m=MON[h];o.prod+=p;o.use+=l;o.imp+=imp;o.exp+=exp;o.costNo+=l*buy;o.costW+=imp*buy;o.inc+=exp*sell;o.mP[m]+=p;o.mL[m]+=l;o.mS[m]+=l-imp}
 o.self=o.use-o.imp;o.save=o.costNo-o.costW+o.inc;return o}
const MON=(()=>{const a=new Uint8Array(8760),d=[31,28,31,30,31,30,31,31,30,31,30,31];let h=0;d.forEach((n,m)=>{for(let i=0;i<n*24;i++)a[h++]=m});return a})();
function invest(){const ps=num(S.psol,1000,2e6),pb=S.bat==='yes'?num(S.pbat,1000,1e6):null,cap=DED.cap*(+S.own);
 if(ps==null)return null;
 if(S.pmode==='after')return {s:ps,sb:pb!=null?ps+pb:null,dS:0,dSB:0};
 const dS=Math.min(DED.sol*DED.lab*ps,cap),dSB=pb!=null?Math.min(DED.sol*DED.lab*ps+DED.bat*DED.lab*pb,cap):null;
 return {s:ps-dS,sb:pb!=null?ps+pb-dSB:null,dS,dSB}}
const pay=(inv,save)=>inv==null?null:save<=0?Infinity:inv/save;
const payTxt=y=>y==null?'–':y===Infinity||y>40?T.payNo:T.years(n1(y));
const rng=(a,b,f)=>Math.abs(b-a)<1e-9?f(a):T.range(f(Math.min(a,b)),f(Math.max(a,b)));
function compute(){const o=ORTERX(),k=kwp(),dir=DIRS.find(d=>d[0]===S.dir),ang=Math.round(num(S.angle,0,70));
 const keys=dir[1]===null?[[pvKey(o,ang,-90),.5],[pvKey(o,ang,90),.5]]:[[pvKey(o,ang,dir[1]),1]];
 const sp=SPOT[spotKey(S.area)];if(sp===false)return {err:T.noSpot};
 for(const [key] of keys){if(PV[key]===false)return {err:T.noPv};}
 if(!sp||keys.some(([key])=>!PV[key])){need(spotKey(S.area),`/data/spot-ar-${S.area}.json`);for(const [key] of keys){const [la,lo,an,as]=key.slice(1).split(',');need(key,`/api/pvgis?lat=${la}&lon=${lo}&angle=${an}&aspect=${as}`)}return {wait:true}}
 const sets=keys.map(([key,part])=>[PV[key],part]),ey=sets.reduce((a,[j,p])=>a+j.ey*p,0),sdy=sets.reduce((a,[j,p])=>a+j.sdy*p,0);
 const fl=ey?Math.max(0,(ey-sdy)/ey):1,fh=ey?(ey+sdy)/ey:1,use=num(S.use,500,60000),sh=HEAT[S.heat];
 const bat=S.bat==='yes'?{cap:num(S.bcap,1,60),pow:num(S.bpow,.5,30),eff:num(S.beff,60,100)/100}:null;
 const temp=sets[0][0].t,spot=sp.ore;const run=(f,share,b)=>sim(pvProfile(sets,k,f),loadProfile(temp,use,share),spot,b);
 const L1=loadProfile(temp,use,sh[1]);const none=sim(null,L1,spot,null);
 const cases=[[1,sh[1]],[fl,sh[0]],[fl,sh[2]],[fh,sh[0]],[fh,sh[2]]];
 const S1=cases.map(([f,s])=>run(f,s,null)),SB=bat?cases.map(([f,s])=>run(f,s,bat)):null;
 return {k,ey:ey*k,sdy:sdy*k,none,S1,SB,inv:invest(),bat,year:sets[0][0].year,spotFrom:dTxt(sp.from),spotTo:dTxt(sp.to)}}
const ORTERX=()=>ORTER[+S.ort];
const dTxt=s=>{const [y,m,d]=s.split('-').map(Number);return new Date(Date.UTC(y,m-1,d,12)).toLocaleDateString(DLOC,{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'})};
const mm=(arr,f)=>{const v=arr.map(f);return [Math.min(...v),Math.max(...v)]};
const sel=(id,k,lab,opts,err,hint)=>`<div><label for="${id}">${lab}</label><select id="${id}" data-k="${k}"${err&&S[k]!==''?' class="bad"':''}><option value=""${S[k]===''?' selected':''}>${T.choose}</option>${opts.map(([v,l])=>`<option value="${v}"${String(S[k])===String(v)?' selected':''}>${l}</option>`).join('')}</select>${hint?`<p class="hint">${hint}</p>`:''}</div>`;
const nin=(id,k,lab,step,hint,err,ph,full)=>{const bad=err&&err!==T.errNeed&&err!==T.errPick;return `<div${full?' class="full"':''}><label for="${id}">${lab}</label><input type="text" id="${id}" data-k="${k}" inputmode="decimal" autocomplete="off" value="${esc(S[k])}"${ph?` placeholder="${ph}"`:''}${bad?' class="bad" aria-invalid="true"':''}>${bad?`<p class="err">${err}</p>`:''}${hint?`<p class="hint">${hint}</p>`:''}</div>`};
const seg=(k,val,o,lab)=>`<div class="seg" role="group" aria-label="${lab}">${o.map(([v,l])=>`<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(val)===String(v)}">${l}</button>`).join('')}</div>`;
function chart(r){const P=r.S1[0].mP,L=r.none.mL,Sx=(r.SB?r.SB[0]:r.S1[0]).mS,mx=Math.max(...P,...L)||1,W=640,H=200,bw=W/12;
 let g='';for(let m=0;m<12;m++){const x=m*bw,hp=P[m]/mx*(H-30),hl=L[m]/mx*(H-30),hs=Sx[m]/mx*(H-30);
  g+=`<rect x="${x+bw*.12}" y="${H-20-hl}" width="${bw*.36}" height="${hl}" class="cL"/><rect x="${x+bw*.12}" y="${H-20-hs}" width="${bw*.36}" height="${hs}" class="cS"/><rect x="${x+bw*.52}" y="${H-20-hp}" width="${bw*.36}" height="${hp}" class="cP"/><text x="${x+bw/2}" y="${H-5}" text-anchor="middle">${T.mon[m]}</text>`}
 return `<figure class="solch"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${T.chartAlt}">${g}</svg><figcaption><span><i class="cL"></i>${T.chL}</span><span><i class="cS"></i>${T.chS}</span><span><i class="cP"></i>${T.chP}</span></figcaption></figure>`}
function render(){const box=$('scalc');if(!box)return;const e=errs(),ready=!Object.keys(e).length;
 let h=`<h2 class="h3x">${T.h1}</h2><div class="fgrid">
  ${sel('sort','ort',T.ortL,ORTER.map((o,i)=>[i,o[0]]),e.ort,T.ortH)}
  <div><label>${T.area}</label>${seg('area',S.area,AREAS.map(x=>[x,x]),T.area)}<p class="hint">${T.areaH}</p></div>
  ${nin('suse','use',T.useL,1,T.useH,e.use,T.ex('20 000'))}
  ${sel('sheat','heat',T.heatL,Object.keys(T.heat).map(k=>[k,T.heat[k]]),e.heat,T.heatH)}</div>
  <h2 class="h3x">${T.h2}</h2><div class="fgrid">
  ${nin('skwp','kwp',T.kwpL,.1,T.kwpH,blank(S.pan)?e.kwp:null,T.ex(T.dec(10)))}
  ${sel('sdir','dir',T.dirL,DIRS.map(d=>[d[0],T.dirs[d[0]]]),e.dir,T.dirH)}
  ${nin('sang','angle',T.angL,1,T.angH,e.angle,T.ex('27'))}</div>
  <details class="more"${!blank(S.pan)||!blank(S.panw)?' open':''}><summary>${T.panS}</summary><div class="fgrid">${nin('span','pan',T.panL,1,'',e.pan,T.ex('24'))}${nin('spanw','panw',T.panwL,1,T.panwH,e.panw,T.ex('430'))}</div>${num(S.pan,1,120)!=null&&num(S.panw,100,800)!=null?`<p class="hint">${T.panR(n1(num(S.pan,1,120)*num(S.panw,100,800)/1000))}</p>`:''}</details>
  <h2 class="h3x">${T.h3}</h2><div class="fgrid"><div class="full"><label>${T.batL}</label>${seg('bat',S.bat,[['no',T.batNo],['yes',T.batYes]],T.batL)}</div>
  ${S.bat==='yes'?nin('sbcap','bcap',T.bcapL,.1,T.bcapH,e.bcap,T.ex('10'))+nin('sbpow','bpow',T.bpowL,.1,T.bpowH,e.bpow,T.ex('5'))+nin('sbeff','beff',T.beffL,1,T.beffH,e.beff,T.ex('90')):''}</div>
  <h2 class="h3x">${T.h4}</h2><p class="hint" style="margin-top:-6px">${T.h4H}</p><div class="fgrid">
  ${nin('spsol','psol',T.psolL,1,T.psolH,e.psol,T.ex('120 000'))}
  ${S.bat==='yes'?nin('spbat','pbat',T.pbatL,1,T.pbatH,e.pbat,T.ex('80 000')):''}
  <div><label>${T.pmodeL}</label>${seg('pmode',S.pmode,[['before',T.pBefore],['after',T.pAfter]],T.pmodeL)}</div>
  ${S.pmode==='before'?`<div><label>${T.ownL}</label>${seg('own',S.own,[['1','1'],['2','2']],T.ownL)}<p class="hint">${T.ownH}</p></div>`:''}</div>`;
 h+=`<details class="more" id="sedit"${S.edit?' open':''}><summary>${T.editH}</summary><p class="hint">${T.editP(n1(CFG.fee),n1(CFG.net))}</p>
   <div class="fgrid">${nin('sfee','fee',T.feeL,.1,'',null,'')}${nin('snet','net',T.netL,.1,'',null,'')}
   <div><label for="stax">${T.taxL}</label><select id="stax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div>
   ${nin('snn','nn',T.nnL,.1,T.nnH,e.nn,'0')}${nin('ssd','sd',T.sdL,.1,T.sdH,e.sd,'0')}</div><p class="hint">${T.editSave}</p></details>`;
 if(!ready){h+=`<p class="warn3">${T.fix}</p>`;box.innerHTML=h;return}
 const r=compute();
 if(r.err){h+=`<div class="warn3" role="alert"><p>${r.err}</p><button type="button" class="retry" data-k="retry" data-v="1">${T.retry}</button></div>`;box.innerHTML=h;return}
 if(r.wait){h+=`<p class="note" role="status">${T.load}</p>`;box.innerHTML=h;return}
 const A=r.SB||r.S1,a0=A[0],inv=r.inv,invA=inv?(r.SB?inv.sb:inv.s):null;
 const sv=mm(A,o=>o.save),selfP=mm(A,o=>o.self/o.prod*100),py=invA!=null?A.map(o=>pay(invA,o.save)):null;
 h+=`<div class="sres" aria-live="polite"><h2 class="h3x">${r.SB?T.resHB:T.resH}</h2><div class="kpis">
  <div class="kpi"><span class="lbl">${T.kProd}</span><span class="v">${n0(Math.round(r.ey/10)*10)} kWh</span><span class="sm">${T.kProdR(n0(Math.round((r.ey-r.sdy)/10)*10),n0(Math.round((r.ey+r.sdy)/10)*10))}</span></div>
  <div class="kpi"><span class="lbl">${T.kSelf}</span><span class="v">${T.pct(n0(Math.round(a0.self/a0.prod*100)))}</span><span class="sm">${T.kSelfR(n0(Math.round(a0.self/10)*10),n0(Math.round(a0.exp/10)*10),rng(selfP[0],selfP[1],v=>T.pct(n0(Math.round(v)))))}</span></div>
  <div class="kpi"><span class="lbl">${T.kSave}</span><span class="v">${kr(a0.save)}</span><span class="sm">${T.kSaveR(rng(sv[0],sv[1],kr))}</span></div>
  <div class="kpi"><span class="lbl">${T.kPay}</span><span class="v">${py?payTxt(py[0]):'–'}</span><span class="sm">${py?T.kPayR(rng(Math.min(...py),Math.max(...py),y=>y===Infinity||y>40?T.payNo:n1(y)),krE(Math.round(invA))):T.kPayNeed}</span></div></div>`;
 // Är batteriet värt merkostnaden? Extra investering, extra besparing och batteriets egen återbetalningstid sida vid sida
 if(r.SB){const ex=r.SB.map((o,i)=>o.save-r.S1[i].save),extra=ex[0],exR=mm(ex,v=>v),bi=inv&&inv.sb!=null?inv.sb-inv.s:null,addSelf=r.SB[0].self-r.S1[0].self;
  const bp=bi!=null?ex.map(v=>pay(bi,v)):null,ps=inv?pay(inv.s,r.S1[0].save):null;
  const capHit=inv&&S.pmode==='before'&&bi!=null&&inv.dSB!=null&&inv.dSB<DED.sol*DED.lab*num(S.psol,1000,2e6)+DED.bat*DED.lab*num(S.pbat,1000,1e6)-.5;
  h+=`<div class="batv"><h3>${T.batH}</h3><div class="bgrid">
   <div><span class="lbl">${T.bExtraInv}</span><span class="v">${bi!=null?krE(Math.round(bi)):'–'}</span><span class="sm">${bi!=null?T.bAfterDed:T.bNeedPrice}</span></div>
   <div><span class="lbl">${T.bExtraSave}</span><span class="v">${kr(extra)}</span><span class="sm">${T.bOfTotal(kr(r.SB[0].save),rng(exR[0],exR[1],kr))}</span></div>
   <div><span class="lbl">${T.bPay}</span><span class="v">${bp?payTxt(bp[0]):'–'}</span><span class="sm">${bp?T.bPayR(rng(Math.min(...bp),Math.max(...bp),y=>y===Infinity||y>40?T.payNo:n1(y)))+(ps!=null?' '+T.bSolPay(payTxt(ps)):''):T.bNeedPrice}</span></div></div>
   <p>${T.batP(n0(Math.round(addSelf/10)*10))}</p>${capHit?`<p>${T.capHit(krE(DED.cap*(+S.own)))}</p>`:''}<p class="hint">${T.batN}</p></div>`}
 // Jämförelse: inga solceller, solceller, solceller med batteri
 const cols=[[T.cNone,null,r.none],[T.cSol,inv?inv.s:null,r.S1[0]]];if(r.SB)cols.push([T.cBat,inv?inv.sb:null,r.SB[0]]);
 const row=(l,f)=>`<tr><th scope="row">${l}</th>${cols.map(c=>`<td>${f(c)}</td>`).join('')}</tr>`;
 h+=`<h3>${T.cmpH}</h3><div class="tblw"><table class="wt"><thead><tr><th>${T.cmpC}</th>${cols.map(c=>`<th>${c[0]}</th>`).join('')}</tr></thead><tbody>
  ${row(T.rProd,c=>c[2].prod?n0(Math.round(c[2].prod/10)*10)+' kWh':'–')}
  ${row(T.rSelf,c=>c[2].prod?`${n0(Math.round(c[2].self/10)*10)} kWh <small>(${T.pct(n0(Math.round(c[2].self/c[2].prod*100)))})</small>`:'–')}
  ${row(T.rExp,c=>c[2].prod?n0(Math.round(c[2].exp/10)*10)+' kWh':'–')}
  ${row(T.rImp,c=>n0(Math.round(c[2].imp/10)*10)+' kWh')}
  ${row(T.rCost,c=>kr(c[2].costW||c[2].costNo))}
  ${row(T.rInc,c=>c[2].prod?kr(c[2].inc):'–')}
  ${row('<b>'+T.rNet+'</b>',c=>'<b>'+kr((c[2].prod?c[2].costW:c[2].costNo)-c[2].inc)+'</b>')}
  ${row(T.rSave,c=>c[2].prod?kr(c[2].save):'–')}
  ${row(T.rInv,c=>c[1]==null?'–':krE(Math.round(c[1])))}
  ${row(T.rPay,c=>c[1]==null||!c[2].prod?'–':payTxt(pay(c[1],c[2].save)))}</tbody></table></div>
  <p class="note">${T.cmpN(n0(num(S.use,500,60000)))}</p>`;
 if(inv&&S.pmode==='before')h+=`<p class="note">${T.dedN(krE(Math.round(r.SB&&inv.dSB!=null?inv.dSB:inv.dS)),+S.own)}</p>`;
 h+=chart(r);
 h+=`<details class="more"><summary>${T.howS}</summary>${T.how(r.year,r.spotFrom,r.spotTo,n1(fee()*100),n1(net()*100),n1(tax()*100))}</details>`;
 h+=`<p class="note">${T.src(r.year,r.spotFrom,r.spotTo)}</p></div>`;
 h+=`<div class="fb" id="sfb" tabindex="-1">${FB?`<p role="status"><b>${T.fbThanks}</b></p>`:`<p><b>${T.fbQ}</b></p>${seg('fb','',[['ja',T.fbYes],['delvis',T.fbPart],['nej',T.fbNo]],T.fbQ)}`}</div>`;
 box.innerHTML=h}
document.addEventListener('click',e=>{const b=e.target.closest('#scalc button[data-k]');if(!b)return;const k=b.dataset.k,v=b.dataset.v;
 if(k==='retry'){for(const x of Object.keys(WAIT)){const c=x[0]==='s'?SPOT:PV;if(c[x]===false){delete c[x];delete WAIT[x]}}render();return}
 if(k==='fb'){if(FB)return;FB=true;try{fetch('/api/feedback',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q:'sol-offert',a:v,lang:DLOC.slice(0,2),bat:S.bat==='yes'})}).catch(()=>{})}catch(x){}render();const f=$('sfb');if(f)f.focus();return}S[k]=v;if(k==='area')store.set('ek_area',v);render();const n=document.querySelector(`#scalc button[data-k="${k}"][data-v="${v}"]`);if(n)n.focus()});
document.addEventListener('change',e=>{const el=e.target;if(!el.closest||!el.closest('#scalc')||!el.dataset.k)return;const k=el.dataset.k;S[k]=el.value.trim();
 if(k==='fee'||k==='net'){const c=store.get('ek_calc',{})||{};c[k]=el.value;store.set('ek_calc',c)}if(k==='tax')store.set('ek_tax',el.value);
 render();const n=$(el.id);if(n)n.focus()});
addEventListener('toggle',e=>{if(e.target.id==='sedit')S.edit=e.target.open},true);
render();
}
