{
// ===== Normalvärden och antaganden (granska och ändra här) =====
// Alla energivärden i kWh. Effekter i kW. Ändra värdena här så slår de igenom i hela verktyget och i "Så har vi räknat".
const CFG={
 base:{ // grundförbrukning per dygn
  fridge:{apt:.9,villa:1.4,pp:.1},   // kyl och frys: grundvärde + per person
  router:{all:.35,pp:.05},           // router, laddare och standby
  vent:{apt:.25,villa:1.1},          // ventilation (fläktar)
  small:{pp:.35},                    // mindre hushållsapparater: vattenkokare, kaffebryggare, brödrost m.m.
  light:{all:.15,m2:.003}            // grundbelysning, används bara om ingen belysning lagts till i steg 2
 },
 heat:{ // uppvärmning via elräkningen, kWh per m² och år [med värmepump, med direktverkande el]
  villa:[40,110],apt:[30,90],
  month:[.16,.14,.12,.08,.04,.01,0,0,.03,.08,.12,.15], // andel av årets uppvärmning per månad, normaliseras
  area:{SE1:1.3,SE2:1.15,SE3:1,SE4:.9}                // klimatfaktor per elområde
 },
 hw:{pp:.8},ins:{new:.75,mid:1,old:1.3}, // husets skick: nyare eller renoverat, normalt, äldre
          // varmvatten utöver dusch, kWh per person och dygn (disk för hand, handtvätt m.m.)
 showerMin:.28,       // kWh per duschminut med elvärmt varmvatten. Energimyndigheten: 1,25–1,50 kWh för 5 minuter vid 10 liter/minut
 wash:{eco:.75,'30':.5,'40':.7,'60':1.2,'90':1.9,'':.8},     // kWh per tvätt beroende på program
 dry:2.25,dish:.75,    // kWh per körning: torktumlare, diskmaskin (eco)
 kw:{ugn:1.1,mikro:.9,tv:.1,dator:.2,laptop:.05,damm:1.0}, // genomsnittlig effekt under användning
 heater:{duty:.7,kw:1},          // portabel värmare: termostaten är på ungefär 70 % av tiden
 ev:{kw:7,eff:.9,mil:2},       // elbil: standardeffekt laddbox, 90 % av elen hamnar i batteriet, kWh i batteriet per mil
 rooms:{vard:[5,7],kok:[4,7],sov:[2,6],bad:[2,6],hall:[2,5],ovr:[3,7]}, // antal lampor och watt per lampa (LED)
 unc:{floorU:[.5,1.5],floorK:[.8,1.2],base:[.8,1.2],mach:[.75,1.25],light:[.6,1.5],elec:[.6,1.4],shower:[.75,1.25],ev:[.97,1.03],heater:[.6,1.1],cook:[.7,1.3],heat:[1,1],hw:[.7,1.3]},
 fee:6,net:30,   // öre/kWh exkl. moms om du inte fyllt i egna värden
 flex:{tvatt:[7,22],tork:[8,21],disk:[7,22],elbil:[0,24]}, // praktiska tider (samma som Dagens elpris); elbilen ska vara klar kl. 07
 evReady:7,minSave:.5,
 floor:{wm2:100,duty:.35,m2:{bad:5,hall:6,kok:10,vard:15,sov:12,ovr:10}}, // golvvärme i ett rum: W per m², andel av tiden termostaten är på, standardyta per rum
 hdirect:['rad','floor','combo','boiler'] // direktverkande el, samma beräkningsmodell
};
const SHAPE={flat:u=>1,heatFirst:u=>u<.25?2.8:.4,twoPeaks:u=>(u<.2||(u>.55&&u<.75))?2.1:.4,preheat:u=>u<.2?1.8:.8,reheat:u=>1-u*.6};
const PROF={ // relativ fördelning per timme
 day:[.6,.5,.5,.5,.5,.6,.9,1.3,1.3,1,.9,.9,.9,.9,.9,1,1.2,1.5,1.6,1.5,1.4,1.2,1,.8],
 light:[.2,.15,.15,.15,.15,.3,.8,.9,.5,.3,.3,.3,.3,.3,.3,.5,1.2,1.6,1.8,1.8,1.7,1.5,1.1,.6],
 heat:[1,1,1,1,1.05,1.15,1.25,1.2,1.05,.95,.9,.9,.9,.9,.9,.95,1.05,1.15,1.15,1.1,1.05,1,1,1]};
const TAXTAB={2026:[.36,.264],2027:[.362,.266]};
const VAT=1.25,TZ='Europe/Stockholm';
const DLOC='sv-SE',T={step:['Om bostaden','Vad används idag?','Resultat'],next:'Nästa steg',back:'Tillbaka',showRes:'Visa resultat',
 liveL:'Beräknad användning idag',liveC:'rörlig kostnad',
 home:'Bostad',apt:'Lägenhet',villa:'Villa',m2:'Bostadens storlek, m²',pers:'Antal personer i hushållet',area:'Elområde',areaHint:'Du hittar elområdet på din elräkning.',
 better:'Förbättra uppskattningen',heatQ:'Betalar du uppvärmningen via elräkningen?',hwQ:'Betalar du varmvattnet via elräkningen?',yes:'Ja',no:'Nej',dunno:'Vet inte',
 htQ:'Vilken uppvärmning har du?',htO:{pump:'Värmepump',rad:'Elektriska element',floor:'Elektrisk golvvärme',combo:'Kombination av elektriska element och golvvärme',boiler:'Elpanna med vattenburna element',dunno:'Vet inte'},htH:'Välj det som huvudsakligen värmer bostaden. Golvvärme i endast ett badrum räknas inte som bostadens huvudsakliga uppvärmning.',errHt:'Välj vilken uppvärmning du har, eller Vet inte.',insQ:'Hur är huset isolerat?',insO:{new:'Nyare eller renoverat',mid:'Normalt',old:'Äldre eller dragigt'},nightQ:'Gäller detta natten som var eller kommande natt?',nightP:'Natten som var',nightN:'Kommande natt',errNight:'Välj vilken natt det gäller.',chipNight:'Välj natt',
 betterHint:'Svarar du ”Vet inte” fungerar verktyget ändå, men spannet blir bredare. Uppvärmningen påverkar resultatet mest.',betterX:'Fler detaljer om huset (frivilligt).',
 s2h:'Vad används idag?',s2p:'Lägg till det som redan har använts och det du planerar senare idag. Samma sak kan läggas till flera gånger. Kyl, frys, router, standby och ventilation räknas in automatiskt.',
 addL:'Lägg till',addB:'Lägg till',empty:'Inget tillagt ännu. Resultatet visar då bara den beräknade grundförbrukningen.',
 remove:'Ta bort',done:'Gjord',now:'Pågår',plan:'Planerad',bad:'Kontrollera',
 start:'Starttid',end:'Ungefärlig sluttid',end2:'Sluttid',fix1:'Kontrollera uppgifterna i steg 1.',calcErr:'Beräkningen kunde inte göras i den här webbläsaren. Ladda om sidan. Hör gärna av dig om felet finns kvar.',badActs:n=>n===1?'En aktivitet har felaktiga uppgifter och räknas inte in. Rätta den i steg 2.':`${n} aktiviteter har felaktiga uppgifter och räknas inte in. Rätta dem i steg 2.`,n:'Antal',nWash:'Antal tvättar',nRun:'Antal körningar',prog:'Program (frivilligt)',progOpt:{'':'Vet inte',eco:'Eco 40–60','30':'30 grader','40':'40 grader','60':'60 grader','90':'90 grader'},
 min:'Minuter',sMin:'Ungefärlig duschtid per person, minuter',sPers:'Antal personer som duschar',
 kwh:'Antal kWh som ska laddas',kwhH:c=>`Står ofta i bilens app. 20 kWh räcker till ungefär ${20/c.ev.mil} mil.`,evkw:'Laddeffekt, kW (frivilligt)',evkwH:'Lämna tomt om du inte vet. Då räknar vi med 7 kW.',
 hkw:'Värmarens effekt',hkwO:{'0.5':'500 W','1':'1 000 W','2':'2 000 W'},
 room:'Rum',rooms:{vard:'Vardagsrum',kok:'Kök',sov:'Sovrum',bad:'Badrum',hall:'Hall',ovr:'Övriga rum'},on:'Tänds',off:'Släcks',lamps:'Antal lampor (frivilligt)',watt:'Watt per lampa (frivilligt)',lampH:(n,w)=>`Lämna tomt så räknar vi med ${n} LED-lampor på ${w} W.`,
 by:'Måste vara klart senast (frivilligt)',fm2:'Ungefärlig yta, m² (frivilligt)',fw:'Effekt, watt (frivilligt)',fH:(m,w)=>`Lämna tomt om du inte vet. Då räknar vi med ${m} m² och ${w} W per m², och att termostaten är på ungefär en tredjedel av tiden.`,fIncl:'Golvvärmen ingår redan i bostadens uppvärmning från steg 1 och räknas inte en gång till.',
 act:{tvatt:'Tvättmaskin',tork:'Torktumlare',disk:'Diskmaskin',ugn:'Ugn och spis',mikro:'Mikrovågsugn',dusch:'Dusch och varmvatten',tv:'Tv',dator:'Stationär dator eller spelkonsol',laptop:'Bärbar dator',damm:'Dammsugare',elbil:'Elbilsladdning',varm:'Portabel värmare',ljus:'Belysning',golv:'Elektrisk golvvärme i ett rum'},
 hm:(h,m)=>String(h).padStart(2,'0')+'.'+String(m).padStart(2,'0'),
 sumT:(a,b)=>`${a}–${b}`,
 errSame:'Starttid och sluttid kan inte vara samma.',errNum:'Ange ett tal som inte är negativt.',errRange:(a,b)=>`Ange ett värde mellan ${a} och ${b}.`,errTime:'Ange en giltig tid.',
 tplSave:'Spara dagsplanen som mall',tplUse:'Använd sparad mall',tplDel:'Ta bort mallen',tplSaved:'Dagsplanen är sparad i den här webbläsaren.',tplLoaded:'Mallen är inläst. Ändra tiderna om dagen ser annorlunda ut.',tplGone:'Mallen är borttagen.',
 r1:'Beräknad användning idag',r2:'Beräknad rörlig kostnad idag',
 sentU:(r)=>`Din bostad beräknas använda ${r} idag.`,sentC:(r)=>`Den rörliga elkostnaden beräknas bli ${r}.`,
 ca:'cirka',to:'till',
 soFarU:'Beräknad användning hittills',restU:'Planerad användning resten av dagen',totU:'Beräknad total förbrukning idag',
 soFarC:'Beräknad kostnad hittills',restC:'Beräknad kostnad resten av dagen',totC:'Beräknad total rörlig kostnad idag',
 fixedNote:'Fasta avgifter, som elhandlarens månadsavgift och den fasta nätavgiften, ingår inte i dagens rörliga kostnad. De betalas oavsett hur mycket el du använder.',
 topH:'Vad använder mest el idag?',topP:'Spann inom uppskattningen. Stapeln visar typvärdet.',base:'Grundförbrukning',baseD:'Kyl, frys, router, standby, ventilation och mindre apparater',heat:'Uppvärmning',hw:'Övrigt varmvatten',
 flexH:'Billigare tider',flexNone:'Lägg till en planerad tvätt, torktumling, disk eller elbilsladdning så jämför vi med dagens billigaste lämpliga tid.',
 flexOk:'De planerade aktiviteterna ligger redan på en billig tid.',
 flexS:(a,b,c,s)=>`Om du startar ${a} klockan ${b} i stället för ${c} kan du spara ungefär ${s}.`,
 flexWin:f=>`För tvättmaskin och diskmaskin jämför vi starttider från kl. ${T.hm(f.tvatt[0],0)} som gör att programmet är klart senast kl. ${T.hm(f.tvatt[1],0)}. För torktumlaren jämför vi starttider från kl. ${T.hm(f.tork[0],0)} som gör att programmet är klart senast kl. ${T.hm(f.tork[1],0)}.`,flexEv:'Elbilen ska vara laddad senast klockan 07.',
 flexTot:s=>`Möjlig besparing genom att flytta flexibla aktiviteter: ungefär ${s}.`,
 aname:{tvatt:'tvättmaskinen',tork:'torktumlaren',disk:'diskmaskinen',elbil:'elbilsladdningen'},
 monthH:'Om varje dag såg ut ungefär så här',monthH2:'Din uppskattning för månaden',
 month1:(a,b)=>`Om dina dagar brukar se ut ungefär så här beräknas månadens förbrukning bli ${a} och den rörliga kostnaden ${b}.`,
 monthS:(a,b)=>`Månadens förbrukning beräknas bli ${a} och den rörliga kostnaden ${b}.`,
 monthN:(n,t,a,b)=>`Baserat på ${n===1?'1 sparad dag':n+' sparade dagar'}${t?' och dagens uppskattning':''} beräknas månadens förbrukning bli ${a} och den rörliga kostnaden ${b}.`,
 monthWd:(w,h,t)=>`Baserat på ${w} sparade vardagar och ${h} sparade helgdagar${t?' samt dagens uppskattning':''}. Vardagar och helger räknas var för sig.`,
 monthNote:'Baserat på dagens uppskattning och dagens elpris. Det är ett räkneexempel, inte en prognos för fakturan. Fasta avgifter ingår inte.',
 monthNote2:'Kostnaden räknas med elpriset de sparade dagarna. Elpriset och din användning varierar, så det är fortfarande en uppskattning och inte en prognos för fakturan. Fasta avgifter ingår inte.',
 saveDay:'Spara dagens resultat',saveDayH:'Sparade dagar gör månadsuppskattningen säkrare. Allt sparas bara i den här webbläsaren.',saved:n=>`Sparat. Du har ${n===1?"1 sparad dag":n+" sparade dagar"}.`,clearDays:'Rensa sparade dagar',cleared:'De sparade dagarna är borttagna.',
 prevNote:k=>`${k} användes före midnatt och räknas till i går.`,
 nightNote:k=>`${k} hamnar efter midnatt och räknas till i morgon.`,
 evShort:k=>`Laddningen hinner inte bli klar under den valda tiden. Ungefär ${k} hinner laddas.`,
 noHw:'Varmvattnet betalas inte via elräkningen, så duschen räknas inte in.',hwDunno:'Vet du inte om varmvattnet betalas via elräkningen räknar vi med ett spann från noll.',
 pMiss:k=>`Elpriser saknas för en del av dagen. Kostnaden för ${k} kunde därför inte räknas ut och ingår inte.`,
 pNone:'Dagens elpriser kunde inte hämtas. Förbrukningen visas, men kostnaden kan inte räknas ut just nu.',
 pLoad:'Hämtar dagens elpriser…',
 chartH:'Ditt dygn',lgPast:'Beräknad användning hittills',lgFut:'Planerad användning',lgPrice:'Elpris, öre/kWh inkl. avgifter och moms',lgNow:'Nu',
 chartAlt:'Diagram över beräknad förbrukning per kvart och elpriset under dygnet.',kwhQ:'kWh per kvart',
 howH:'Så har vi räknat',
 howP:'Din Elvakt läser inga värden från elmätaren. Allt är beräknad användning utifrån normalvärden för hushåll. Därför visas resultatet som ett spann när osäkerheten är stor.',
 howCost:'Kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms. Spotpriset gäller varje kvart.',
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 cfgH:['Normalvärde','Antagande'],
 cfgRows:c=>[
  ['Kyl och frys',`${c.base.fridge.apt} kWh per dygn i lägenhet, ${c.base.fridge.villa} kWh i villa, plus ${c.base.fridge.pp} kWh per person. Energimyndigheten anger cirka 200 kWh per år för en ny kombinerad kyl och frys och 400–500 kWh för en tio år gammal frys. Vi räknar med ett hushåll med blandat äldre och nyare apparater`],
  ['Router, laddare och standby',`${c.base.router.all} kWh per dygn plus ${c.base.router.pp} kWh per person`],
  ['Ventilation',`${c.base.vent.apt} kWh per dygn i lägenhet, ${c.base.vent.villa} kWh i villa`],
  ['Mindre apparater',`${c.base.small.pp} kWh per person och dygn`],
  ['Grundbelysning',`${c.base.light.all} kWh plus ${c.base.light.m2} kWh per m² och dygn, bara om ingen belysning lagts till`],
  ['Uppvärmning via el',`${c.heat.villa[0]}–${c.heat.villa[1]} kWh per m² och år i villa, ${c.heat.apt[0]}–${c.heat.apt[1]} kWh i lägenhet. Lägre värde med värmepump. Elektriska element, elektrisk golvvärme, kombinationen och elpanna med vattenburna element räknas med samma modell för direktverkande el. Fördelas efter månad och elområde`],
  ['Övrigt varmvatten',`${c.hw.pp} kWh per person och dygn`],
  ['Dusch',`${c.showerMin} kWh per minut med elvärmt varmvatten. Energimyndigheten anger 1,25–1,50 kWh för en dusch på 5 minuter med ett flöde på 10 liter per minut. Flöde och vattentemperatur påverkar`],
  ['Tvättmaskin',`0,5–1,0 kWh för Eco-program (${c.wash.eco} kWh i beräkningen). Äldre maskiner och program med hög temperatur kan använda mer, upp till cirka ${c.wash['90']} kWh vid 90 grader. ${c.wash['']} kWh om programmet är okänt`],
  ['Torktumlare',`Beräkningsvärde ${c.dry} kWh per torkning, mittpunkten i Energimyndighetens intervall 1,5–3 kWh. Den verkliga förbrukningen beror på torktumlarens teknik, ålder, program och mängden tvätt. Med <a href="/vad-kostar-det-att-kora-en-torktumlare">torktumlarsidan</a> kan du räkna med värdet från din egen energimärkning`],['Diskmaskin',`${c.dish} kWh per körning, mittpunkten i Energimyndighetens intervall 0,5–1,0 kWh för Eco-programmet. Det är inte ett uppmätt genomsnitt. Elen fördelas jämnt över körningen, eftersom uppvärmningsfaserna inträffar vid olika tider i olika maskiner och program`],
  ['Ugn och spis',`${c.kw.ugn} kW i snitt, mer i början`],['Mikrovågsugn',`${c.kw.mikro} kW`],['Tv',`${c.kw.tv} kW`],['Stationär dator eller spelkonsol',`${c.kw.dator} kW`],['Bärbar dator',`${c.kw.laptop} kW`],['Dammsugare',`${c.kw.damm} kW`],
  ['Portabel värmare','Vald effekt, påslagen ungefär 70 % av tiden'],['Elbil',`${c.ev.kw} kW om inget annat anges. Cirka ${Math.round(c.ev.eff*100)} % av elen hamnar i batteriet, så 20 kWh laddning kräver cirka ${(20/c.ev.eff).toFixed(1)} kWh`],
  ['Belysning','LED-lampor, 2–5 lampor per rum och 5–7 W per lampa om inget annat anges'],
  ['Golvvärme i ett rum',`${c.floor.wm2} W per m² och termostaten på cirka ${Math.round(c.floor.duty*100)} % av tiden. Badrum ${c.floor.m2.bad} m², hall ${c.floor.m2.hall} m² och kök ${c.floor.m2.kok} m² om ytan inte anges. Räknas inte om golvvärme redan är bostadens huvudsakliga uppvärmning`]],
 howMach:'Maskinerna använder mest el när vattnet värms. Därför fördelas energin över programtiden och vi räknar aldrig maxeffekt under hela körningen.',
 srcH:'Källor',src:[['Energimyndigheten: Börja med energismarta vanor (dusch)','https://www.energimyndigheten.se/effektiv-energianvandning/guider/husguiden-for-dig-som-vill-energieffektivisera-ditt-hus/borja-med-energismarta-vanor/'],['Energimyndigheten: Spara energi – enkla tips (tvätt, disk, torktumlare och frys)','https://www.energimyndigheten.se/effektiv-energianvandning/hushall/spara-energi-enkla-tips/'],['Energimyndigheten: Vitvaror (kyl och frys)','https://www.energimyndigheten.se/effektiv-energianvandning/hushall/nar-du-ska-kopa-nya-produkter/vitvaror/']],
 howLocal:'Uppgifterna skickas inte till någon server. Dagsplan och sparade dagar finns bara i din webbläsare och kan tas bort här ovanför.',
 short:{golv:'Golvvärme',tvatt:'Tvätt',tork:'Tork',disk:'Disk',ugn:'Ugn',elbil:'Elbil',dusch:'Dusch',varm:'Värmare'},
 kwhU:'kWh',krU:'kr'};
// ===== Hjälpfunktioner =====
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const store={get(k,d){try{const v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}}};
let dtf=null;try{dtf=new Intl.DateTimeFormat('en-US',{timeZone:TZ,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',weekday:'short'})}catch(e){}
// Reserv om webbläsaren inte ger tidsdelar: svensk tid enligt EU:s regel för sommartid (sista söndagen i mars och oktober kl. 01 UTC)
function ruleOff(ms){const y=new Date(ms).getUTCFullYear(),ls=m=>{const d=new Date(Date.UTC(y,m+1,0));return Date.UTC(y,m,d.getUTCDate()-d.getUTCDay(),1)};return ms>=ls(2)&&ms<ls(9)?72e5:36e5}
const pad=v=>String(v).padStart(2,'0'),okP=p=>+p.year>1900&&+p.month>=1&&+p.month<=12&&+p.day>=1&&isFinite(+p.hour)&&isFinite(+p.minute)&&isFinite(+p.second)&&!!p.weekday;
function parts(ms){let p={};try{if(dtf)for(const x of dtf.formatToParts(new Date(ms)))p[x.type]=x.value}catch(e){}if(okP(p)){p.hour=pad(+p.hour%24);return p}
 const d=new Date(ms+ruleOff(ms));return {year:''+d.getUTCFullYear(),month:pad(d.getUTCMonth()+1),day:pad(d.getUTCDate()),hour:pad(d.getUTCHours()),minute:pad(d.getUTCMinutes()),second:pad(d.getUTCSeconds()),weekday:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][d.getUTCDay()]}}
function tzOff(ms){const p=parts(ms);return Date.UTC(+p.year,p.month-1,+p.day,p.hour%24,+p.minute,+p.second)-ms}
function local(y,mo,d,h,mi){const g=Date.UTC(y,mo-1,d,h,mi);let t=g-tzOff(g);const o2=tzOff(t);if(g-o2!==t)t=g-o2;return t}
const ymd=t=>{const p=parts(t);return p.year+'-'+p.month+'-'+p.day};
const n1=v=>v.toLocaleString(DLOC,{minimumFractionDigits:1,maximumFractionDigits:1});
const kwhT=v=>n1(v)+' '+T.kwhU;
const krT=(v,ref=v)=>(ref>=10?Math.round(v).toLocaleString(DLOC):v.toLocaleString(DLOC,{minimumFractionDigits:2,maximumFractionDigits:2}))+' '+T.krU;
const rng=(lo,hi,f0)=>{const f=f0===krT?v=>krT(v,hi):f0;return (hi-lo)<=Math.max(.06*hi,.05)||f(lo)===f(hi)?`${T.ca} ${f((lo+hi)/2)}`:`${T.ca} ${f(lo).replace(/ (kWh|kr)$/,'')} ${T.to} ${f(hi)}`};
const taxPair=()=>{const y=+parts(Date.now()).year;const ks=Object.keys(TAXTAB).map(Number).filter(k=>k<=y);return TAXTAB[ks.length?Math.max(...ks):2026]};
const hmOf=t=>{const p=parts(t);return T.hm(+p.hour%24,+p.minute)};
const parseT=s=>/^\d{2}:\d{2}$/.test(s||'')?[+s.slice(0,2),+s.slice(3)]:null;
// ===== Tillstånd =====
const calc0=store.get('ek_calc',{})||{};
const S={home:'apt',m2:'70',pers:'2',area:store.get('ek_area','SE3'),heat:'dunno',ht:'',ins:'mid',hw:'dunno',acts:[],
 fee:calc0.fee!=null&&calc0.fee!==''?String(calc0.fee):String(CFG.fee),net:calc0.net!=null&&calc0.net!==''?String(calc0.net):String(CFG.net),
 tax:(()=>{try{return JSON.parse(localStorage.getItem('ek_tax'))||'normal'}catch(e){return 'normal'}})()};
let tried=false;const step0Touched=()=>tried;let step=0,PR={map:new Map(),state:'load'},seq=1,msg={tpl:'',day:''};
// ===== Tid och dygn =====
function dayInfo(){const now=Date.now(),p=parts(now),y=+p.year,m=+p.month,d=+p.day,t0=local(y,m,d,0,0),nx=new Date(Date.UTC(y,m-1,d+1)),t1=local(nx.getUTCFullYear(),nx.getUTCMonth()+1,nx.getUTCDate(),0,0);
 return {now,y,m,d,t0,t1,N:Math.round((t1-t0)/6e4),nowI:Math.max(0,Math.min(Math.round((t1-t0)/6e4),Math.floor((now-t0)/6e4))),wd:p.weekday,dim:new Date(Date.UTC(y,m,0)).getUTCDate(),nd:[nx.getUTCFullYear(),nx.getUTCMonth()+1,nx.getUTCDate()]}}
function tOf(D,hm,next){const [h,mi]=hm;if(next==='prev'){const p=new Date(Date.UTC(D.y,D.m-1,D.d-1));return local(p.getUTCFullYear(),p.getUTCMonth()+1,p.getUTCDate(),h,mi)}return next?local(D.nd[0],D.nd[1],D.nd[2],h,mi):local(D.y,D.m,D.d,h,mi)}
// ===== Priser =====
async function fetchDay(a,y,m,d){const r=await fetch(`https://www.elprisetjustnu.se/api/v1/prices/${y}/${String(m).padStart(2,'0')}-${String(d).padStart(2,'0')}_${a}.json`);if(!r.ok)throw 0;const j=await r.json();
 const out=[];for(const p of j){const t=new Date(p.time_start).getTime(),e=p.time_end?new Date(p.time_end).getTime():t+9e5,n=Math.max(1,Math.round((e-t)/9e5));for(let k=0;k<n;k++)out.push([t+k*9e5,+p.SEK_per_kWh])}return out}
async function loadPrices(){const D=dayInfo(),a=S.area,ck='ek_pcq_'+a,dT=ymd(D.now);PR={map:new Map(),state:'load',area:a};render();
 let td=null,tm=null;try{td=await fetchDay(a,D.y,D.m,D.d);if(!td.length)td=null}catch(e){td=null}
 if(td){try{tm=await fetchDay(a,...D.nd);if(!tm.length)tm=null}catch(e){tm=null}}
 else{const c=store.get(ck,null);if(c&&c.d===dT&&c.td){td=c.td;tm=c.tm}}
 if(a!==S.area)return;const map=new Map();for(const [t,v] of (td||[]).concat(tm||[]))if(isFinite(v))map.set(t,v);
 PR={map,state:td?'ok':'none',area:a};render()}
const spotAt=t=>{const q=t-((t%9e5)+9e5)%9e5;const v=PR.map.get(q);return v==null?null:v};
const perKwh=sp=>(sp+(+S.fee||0)/100+(+S.net||0)/100+(S.tax==='north'?taxPair()[1]:taxPair()[0]))*VAT;
// ===== Aktiviteter =====
const DEF={golv:{room:'bad',start:'06:00',end:'23:00',fm2:'',fw:''},tvatt:{start:'18:00',end:'20:00',n:'1',prog:''},tork:{start:'20:00',end:'21:30',n:'1'},disk:{start:'19:00',end:'21:00',n:'1'},ugn:{start:'17:00',end:'18:00'},mikro:{start:'12:00',min:'5'},
 dusch:{start:'07:00',pers:'1',min:'8'},tv:{start:'19:00',end:'22:00'},dator:{start:'19:00',end:'22:00'},laptop:{start:'09:00',end:'17:00'},damm:{start:'10:00',min:'20'},
 elbil:{start:'22:00',end:'06:00',kwh:'20',kw:''},varm:{start:'18:00',end:'23:00',kw:'1'},ljus:{room:'vard',start:'16:00',end:'23:00',lamps:'',w:''}};
const FIELDS={golv:['room','fm2','fw','start','end'],tvatt:['start','end','n','prog','by'],tork:['start','end','n','by'],disk:['start','end','n','by'],ugn:['start','end'],mikro:['start','min'],dusch:['start','pers','min'],
 tv:['start','end'],dator:['start','end'],laptop:['start','end'],damm:['start','min'],elbil:['start','end','kwh','kw','by'],varm:['start','end','kw'],ljus:['room','start','end','lamps','w']};
const LIM={n:[1,6],min:[1,240],pers:[1,12],kwh:[1,150],kw:[1,22],lamps:[0,40],w:[1,100],m2:[10,1000],hpers:[1,15],fm2:[1,80],fw:[50,8000]};
function num(v,k,opt){if((v===''||v==null)&&opt)return {v:null};const x=parseFloat(String(v).replace(',','.'));if(!isFinite(x)||x<0)return {e:T.errNum};const L=LIM[k];if(L&&(x<L[0]||x>L[1]))return {e:T.errRange(L[0],L[1])};return {v:x}}
// Bygg en aktivitets energi: returnerar {s,e,E,shape,unc,err,warn}
function plan(a,D){const f=FIELDS[a.type],o={err:{},warn:''},st=parseT(a.start);if(!st)o.err.start=T.errTime;
 const g=(k,opt)=>{const r=num(a[k],k,opt);if(r.e)o.err[k]=r.e;return r.v};
 let s=st?tOf(D,st,false):null,e=null,E=0,shape='flat',unc='elec';
 if(f.includes('end')){const en=parseT(a.end);if(!en)o.err.end=T.errTime;else if(st){if(en[0]===st[0]&&en[1]===st[1])o.err.end=T.errSame;else if(en[0]*60+en[1]<st[0]*60+st[1]){o.cross=true;if(a.night==='prev'){s=tOf(D,st,'prev');e=tOf(D,en,false)}else if(a.night==='next')e=tOf(D,en,true);else o.err.night=T.errNight}else e=tOf(D,en,false)}}
 const hrs=s!=null&&e!=null?(e-s)/36e5:0;
 switch(a.type){
  case 'tvatt':{const n=g('n');E=CFG.wash[a.prog||'']*(n||0);shape='heatFirst';unc='mach';break}
  case 'tork':{const n=g('n');E=CFG.dry*(n||0);unc='mach';break}
  case 'disk':{const n=g('n');E=CFG.dish*(n||0);shape='flat';unc='mach';break}
  case 'ugn':E=CFG.kw.ugn*hrs;shape='preheat';unc='cook';break;
  case 'mikro':{const m=g('min');if(s!=null&&m)e=s+m*6e4;E=CFG.kw.mikro*(m||0)/60;unc='cook';break}
  case 'damm':{const m=g('min');if(s!=null&&m)e=s+m*6e4;E=CFG.kw.damm*(m||0)/60;break}
  case 'dusch':{const p=g('pers'),m=g('min');if(s!=null&&p&&m)e=s+Math.max(90,p*m+30)*6e4;E=CFG.showerMin*(p||0)*(m||0);shape='reheat';unc='shower';break}
  case 'tv':case 'dator':case 'laptop':E=CFG.kw[a.type]*hrs;break;
  case 'varm':E=(+a.kw||CFG.heater.kw)*CFG.heater.duty*hrs;unc='heater';break;
  case 'golv':{const fl=CFG.floor,m=g('fm2',true),w=g('fw',true),P=(w!=null?w:(m!=null?m:fl.m2[a.room]||fl.m2.ovr)*fl.wm2)/1000;o.incl=S.heat==='yes'&&['floor','combo'].includes(S.ht);E=o.incl?0:P*fl.duty*hrs;unc=w!=null||m!=null?'floorK':'floorU';break}
  case 'ljus':{const r=CFG.rooms[a.room]||CFG.rooms.ovr,l=g('lamps',true),w=g('w',true);E=(l==null?r[0]:l)*(w==null?r[1]:w)/1000*hrs;unc='light';break}
  case 'elbil':{const k=g('kwh'),kw=g('kw',true)||CFG.ev.kw;E=(k||0)/CFG.ev.eff;unc='ev';
   if(s!=null&&e!=null&&!Object.keys(o.err).length){const need=E/kw*36e5;if(need>e-s+1){o.warn=T.evShort(kwhT((e-s)/36e5*kw*CFG.ev.eff));E=(e-s)/36e5*kw}else e=s+need}break}}
 if(FIELDS[a.type].includes('by')&&a.by){if(!parseT(a.by))o.err.by=T.errTime}
 Object.assign(o,{s,e,E,shape,unc});return o}
// Fördela energi minut för minut. Returnerar {arr (idag), tom (efter midnatt)}
function spread(o,D){const arr=new Float64Array(D.N);let tom=0,pre=0;if(o.s==null||o.e==null||!(o.E>0))return {arr,tom,pre};
 const M=Math.max(1,Math.round((o.e-o.s)/6e4)),f=SHAPE[o.shape];let W=0;const w=[];for(let i=0;i<M;i++){const x=f((i+.5)/M);w.push(x);W+=x}
 const i0=Math.round((o.s-D.t0)/6e4);for(let i=0;i<M;i++){const k=i0+i,v=o.E*w[i]/W;if(k>=0&&k<D.N)arr[k]+=v;else if(k>=D.N)tom+=v;else pre+=v}return {arr,tom,pre}}
const HC={};function hours(D){if(HC.t0!==D.t0){HC.t0=D.t0;HC.h=new Uint8Array(D.N);for(let i=0;i<D.N;i+=15){const h=+parts(D.t0+i*6e4).hour%24;for(let j=i;j<Math.min(D.N,i+15);j++)HC.h[j]=h}}return HC.h}
function profArr(D,kwh,prof){const arr=new Float64Array(D.N),hh=hours(D);let W=0;const w=[];for(let i=0;i<D.N;i++){const x=prof[hh[i]];w.push(x);W+=x}for(let i=0;i<D.N;i++)arr[i]=kwh*w[i]/W;return arr}
// ===== Beräkning =====
function compute(){const D=dayInfo(),C=[],home=S.home,P=num(S.pers,'hpers'),M2=num(S.m2,'m2'),errs={};if(P.e)errs.pers=P.e;if(M2.e)errs.m2=M2.e;if(S.heat==='yes'&&!S.ht)errs.ht=T.errHt;
 const pers=P.v||1,m2=M2.v||10,bf=CFG.base,dayF=D.N/1440;
 const hasLight=S.acts.some(a=>a.type==='ljus');
 const baseK=(bf.fridge[home]+bf.fridge.pp*pers)+(bf.router.all+bf.router.pp*pers)+bf.vent[home]+bf.small.pp*pers+(hasLight?0:bf.light.all+bf.light.m2*m2);
 C.push({id:'base',label:T.base,arr:profArr(D,baseK*dayF,PROF.day),lo:CFG.unc.base[0],hi:CFG.unc.base[1]});
 if(S.heat!=='no'){const H=CFG.heat,ms=H.month.reduce((a,b)=>a+b,0),sh=H.month[D.m-1]/ms/D.dim*H.area[S.area],rg=H[home].map(v=>v*m2*sh*(home==='villa'?CFG.ins[S.ins]||1:1));
  let lo,hi;const grp=S.ht==='pump'?'pump':CFG.hdirect.includes(S.ht)?'direct':'dunno',lo1=grp==='direct'?rg[1]*.85:rg[0],hi1=grp==='pump'?rg[0]*1.4:rg[1];if(S.heat==='yes'){lo=lo1;hi=hi1}else{lo=0;hi=grp!=='dunno'?hi1:home==='apt'?rg[0]:rg[1]}
  const mid=(lo+hi)/2;if(mid>0)C.push({id:'heat',label:T.heat,arr:profArr(D,mid*dayF,PROF.heat),lo:lo/mid,hi:hi/mid})}
 const hwF=S.hw==='yes'?[1,1]:S.hw==='no'?[0,0]:[0,1],hwM=(hwF[0]+hwF[1])/2;
 if(hwM>0){const k=CFG.hw.pp*pers;C.push({id:'hw',label:T.hw,arr:profArr(D,k*hwM*dayF,PROF.day),lo:hwF[0]/hwM*CFG.unc.hw[0],hi:hwF[1]/hwM*CFG.unc.hw[1]})}
 const items=[];
 for(const a of S.acts){const o=plan(a,D),bad=Object.keys(o.err).length>0;let sp={arr:new Float64Array(D.N),tom:0};const u=CFG.unc[o.unc];let lo=u[0],hi=u[1];
  if(a.type==='dusch'){if(hwM===0)o.note=T.noHw;else if(hwF[0]===0)o.note=T.hwDunno;o.E*=hwM;lo*=hwF[0]/hwM;hi*=hwF[1]/hwM}
  if(!bad)sp=spread(o,D);
  const it={a,o,bad,id:'a'+a.id,label:T.act[a.type]+(a.type==='ljus'?' – '+T.rooms[a.room].toLowerCase():''),arr:sp.arr,tom:sp.tom,pre:sp.pre||0,lo,hi};items.push(it);if(!bad)C.push(it)}
 // summering
 const R={D,C,items,errs,kwh:[0,0,0],k:{past:[0,0],fut:[0,0]},c:{past:[0,0],fut:[0,0]},miss:0,priced:0,cost:0,tom:0};
 const pq=new Float64Array(D.N);for(let i=0;i<D.N;i++){const sp=spotAt(D.t0+i*6e4);pq[i]=sp==null?NaN:perKwh(sp)}R.pq=pq;
 for(const c of C){let kp=0,kf=0,cp=0,cf=0,miss=0;for(let i=0;i<D.N;i++){const v=c.arr[i];if(!v)continue;const p=pq[i];if(i<D.nowI){kp+=v;if(p===p)cp+=v*p;else miss+=v}else{kf+=v;if(p===p)cf+=v*p;else miss+=v}}
  c.kwh=kp+kf;c.cost=cp+cf;R.k.past[0]+=kp*c.lo;R.k.past[1]+=kp*c.hi;R.k.fut[0]+=kf*c.lo;R.k.fut[1]+=kf*c.hi;R.c.past[0]+=cp*c.lo;R.c.past[1]+=cp*c.hi;R.c.fut[0]+=cf*c.lo;R.c.fut[1]+=cf*c.hi;R.miss+=miss;R.tom+=c.tom||0;R.mid=(R.mid||0)+c.kwh;R.cost+=c.cost}
 R.tot=[R.k.past[0]+R.k.fut[0],R.k.past[1]+R.k.fut[1]];R.ctot=[R.c.past[0]+R.c.fut[0],R.c.past[1]+R.c.fut[1]];R.ok=isFinite(R.tot[0]+R.tot[1]+R.ctot[0]+R.ctot[1])&&C.every(c=>isFinite(c.kwh)&&isFinite(c.lo)&&isFinite(c.hi)&&!c.arr.some(v=>!isFinite(v)));if(!R.ok){const b=C.find(c=>!(isFinite(c.kwh)&&isFinite(c.lo)&&isFinite(c.hi)&&!c.arr.some(v=>!isFinite(v))));R.why=(!(D.N>1300&&D.N<1600)?'T':'')+(b?String(b.id).slice(0,6):'?')+'-'+(isFinite(D.m)?D.m:'x')}
 R.avgP=R.mid-R.miss>0?R.cost/(R.mid-R.miss):null;
 R.flex=flexAll(R,D);return R}
function flexAll(R,D){const out=[];for(const it of R.items){const a=it.a;if(it.bad||!CFG.flex[a.type]||it.o.s==null||it.o.e==null||it.o.s<=D.now)continue;
  const dur=it.o.e-it.o.s,M=Math.max(1,Math.round(dur/6e4)),f=SHAPE[it.o.shape];let W=0;const w=[];for(let i=0;i<M;i++){const x=f((i+.5)/M);w.push(x);W+=x}
  const cost=s=>{let c=0;for(let i=0;i<M;i++){const sp=spotAt(s+i*6e4);if(sp==null)return null;c+=it.o.E*w[i]/W*perKwh(sp)}return c};
  const c0=cost(it.o.s);if(c0==null)continue;const fw=CFG.flex[a.type];let lo=Math.max(D.now,a.type==='elbil'?D.now:tOf(D,[fw[0],0],false)),hi=a.type==='elbil'?tOf(D,[CFG.evReady,0],true):tOf(D,[fw[1],0],false);
  const by=parseT(a.by);if(by){let t=tOf(D,by,false);if(t<=it.o.s)t=tOf(D,by,true);hi=Math.min(hi,t)}
  lo=Math.ceil(lo/9e5)*9e5;let best=null,bs=null;for(let s=lo;s+dur<=hi;s+=9e5){const c=cost(s);if(c!=null&&(best==null||c<best-1e-9)){best=c;bs=s}}
  out.push({it,c0,best,bs,save:best==null?0:c0-best,lo:fw})}
 return out}
// ===== Rendering =====
function stepsRender(){$('steps').innerHTML=T.step.map((s,i)=>`<li><button type="button" data-s="${i}"${i===step?' aria-current="step"':''}><b>${i+1}</b><span>${s}</span></button></li>`).join('');for(let i=0;i<3;i++)$('p'+(i+1)).hidden=i!==step}
const seg=(name,val,opts)=>`<div class="seg" role="group">${opts.map(([v,l])=>`<button type="button" data-k="${name}" data-v="${v}" aria-pressed="${val===v}">${l}</button>`).join('')}</div>`;
function p1Render(){const e=compute().errs;$('p1').innerHTML=`<h2>${T.step[0]}</h2>
 <label>${T.home}</label>${seg('home',S.home,[['apt',T.apt],['villa',T.villa]])}
 <div class="fgrid"><div><label for="m2">${T.m2}</label><input type="number" id="m2" data-k="m2" min="10" max="1000" step="1" inputmode="numeric" value="${esc(S.m2)}"${e.m2?' class="bad"':''}>${e.m2?`<p class="err">${e.m2}</p>`:''}</div>
 <div><label for="pers">${T.pers}</label><input type="number" id="pers" data-k="pers" min="1" max="15" step="1" inputmode="numeric" value="${esc(S.pers)}"${e.pers?' class="bad"':''}>${e.pers?`<p class="err">${e.pers}</p>`:''}</div></div>
 <label>${T.area}</label>${seg('area',S.area,['SE1','SE2','SE3','SE4'].map(a=>[a,a]))}<p class="hint">${T.areaHint}</p>
 <label>${T.heatQ}</label>${seg('heat',S.heat,[['yes',T.yes],['no',T.no],['dunno',T.dunno]])}
 ${S.heat!=='no'?`<label>${T.htQ}</label><div class="seg col" role="group">${Object.entries(T.htO).map(([v,l])=>`<button type="button" data-k="ht" data-v="${v}" aria-pressed="${S.ht===v}">${l}</button>`).join('')}</div><p class="hint">${T.htH}</p>${e.ht&&step0Touched()?`<p class="err">${e.ht}</p>`:''}`:''}
 <label>${T.hwQ}</label>${seg('hw',S.hw,[['yes',T.yes],['no',T.no],['dunno',T.dunno]])}<p class="hint">${T.betterHint}</p>
 ${S.home==='villa'&&S.heat!=='no'?`<details class="more"${S.ins!=='mid'?' open':''}><summary>${T.better}</summary><p class="hint">${T.betterX}</p><label>${T.insQ}</label>${seg('ins',S.ins,Object.entries(T.insO))}</details>`:''}
 <div class="nav2"><button type="button" class="btn main" data-go="1">${T.next}</button></div>`}
function field(a,k,it){const id=`f${a.id}_${k}`,er=it.o.err[k],cls=er?' class="bad"':'',E=er?`<p class="err">${er}</p>`:'';
 const lab={start:a.type==='ljus'?T.on:T.start,end:a.type==='ljus'?T.off:(a.type==='tvatt'||a.type==='disk'?T.end:T.end2),n:a.type==='tvatt'?T.nWash:T.nRun,prog:T.prog,min:a.type==='dusch'?T.sMin:T.min,pers:T.sPers,kwh:T.kwh,kw:a.type==='varm'?T.hkw:T.evkw,room:T.room,lamps:T.lamps,w:T.watt,by:T.by,fm2:T.fm2,fw:T.fw}[k];
 const v=esc(a[k]??'');let inp;
 if(k==='start'||k==='end'||k==='by')inp=`<input type="time" id="${id}" data-a="${a.id}" data-f="${k}" value="${v}" step="900"${cls}>`;
 else if(k==='prog')inp=`<select id="${id}" data-a="${a.id}" data-f="${k}">${Object.entries(T.progOpt).map(([o,l])=>`<option value="${o}"${a[k]===o?' selected':''}>${l}</option>`).join('')}</select>`;
 else if(k==='room')inp=`<select id="${id}" data-a="${a.id}" data-f="${k}">${Object.entries(T.rooms).map(([o,l])=>`<option value="${o}"${a[k]===o?' selected':''}>${l}</option>`).join('')}</select>`;
 else if(k==='kw'&&a.type==='varm')inp=`<select id="${id}" data-a="${a.id}" data-f="${k}">${Object.entries(T.hkwO).map(([o,l])=>`<option value="${o}"${a[k]===o?' selected':''}>${l}</option>`).join('')}</select>`;
 else{const L=LIM[k]||[0,999];inp=`<input type="number" id="${id}" data-a="${a.id}" data-f="${k}" min="${L[0]}" max="${L[1]}" step="${k==='kw'||k==='kwh'?'0.1':'1'}" inputmode="decimal" value="${v}"${cls}>`}
 let h='';if(k==='kwh')h=`<p class="hint">${T.kwhH(CFG)}</p>`;if(k==='kw'&&a.type==='elbil')h=`<p class="hint">${T.evkwH}</p>`;if(k==='w'){const r=CFG.rooms[a.room]||CFG.rooms.ovr;h=`<p class="hint">${T.lampH(r[0],r[1])}</p>`}if(k==='fw')h=`<p class="hint">${T.fH(CFG.floor.m2[a.room]||CFG.floor.m2.ovr,CFG.floor.wm2)}</p>`;
 return `<div><label for="${id}">${lab}</label>${inp}${E}${h}</div>`}
function p2Render(open){const R=compute(),D=R.D;$('p2').innerHTML=`<h2>${T.s2h}</h2><p>${T.s2p}</p>
 <div class="add"><div><label for="addSel">${T.addL}</label><select id="addSel">${Object.entries(T.act).map(([k,l])=>`<option value="${k}">${l}</option>`).join('')}</select></div><button type="button" class="btn main" id="addBtn">${T.addB}</button></div>
 ${S.acts.length?`<div class="acts">${R.items.map(it=>{const a=it.a,o=it.o,st=it.o.err.night&&Object.keys(it.o.err).length===1?['bad',T.chipNight]:it.bad?['bad',T.bad]:o.e!=null&&o.e<=D.now?['done',T.done]:o.s!=null&&o.s<=D.now?['now',T.now]:['',T.plan];
  const tm=o.s==null?'':a.type==='dusch'?hmOf(o.s):T.sumT(hmOf(o.s),o.e!=null?hmOf(o.e):'?');
  return `<details${open===a.id||it.bad?' open':''} data-card="${a.id}"><summary><b>${it.label}</b><span>${tm}${!it.bad&&o.E>0?' · '+kwhT(o.E*(it.lo+it.hi)/2):''}</span><span class="chip ${st[0]}">${st[1]}</span></summary>
  <div class="fgrid">${FIELDS[a.type].map(k=>field(a,k,it)).join('')}</div>${o.cross?`<label>${T.nightQ}</label><div class="seg" role="group">${[['prev',T.nightP],['next',T.nightN]].map(([v,l])=>`<button type="button" data-night="${a.id}" data-v="${v}" aria-pressed="${a.night===v}">${l}</button>`).join('')}</div>${o.err.night?`<p class="err">${o.err.night}</p>`:''}`:''}${o.warn?`<p class="warn3">${o.warn}</p>`:''}${o.note?`<p class="hint">${o.note}</p>`:''}${o.incl?`<p class="warn3">${T.fIncl}</p>`:''}${it.tom>0.005?`<p class="hint">${T.nightNote(kwhT(it.tom))}</p>`:''}${it.pre>0.005?`<p class="hint">${T.prevNote(kwhT(it.pre))}</p>`:''}
  <div class="nav2" style="margin-top:10px"><button type="button" class="btn ghost" data-del="${a.id}">${T.remove}</button></div></details>`}).join('')}</div>`:`<p class="empty">${T.empty}</p>`}
 <div class="nav2"><button type="button" class="btn ghost" id="tplSave">${T.tplSave}</button>${store.get('ek_dag_tpl',null)?`<button type="button" class="btn ghost" id="tplUse">${T.tplUse}</button><button type="button" class="btn ghost" id="tplDel">${T.tplDel}</button>`:''}</div>${msg.tpl?`<p class="hint" role="status">${msg.tpl}</p>`:''}
 <div class="nav2"><button type="button" class="btn ghost" data-go="0">${T.back}</button><button type="button" class="btn main" data-go="2">${T.showRes}</button></div>`}
function liveRender(R){if(!R.ok){$('live').hidden=false;$('live').innerHTML=`<span>${T.calcErr} (${R.why||''})</span>`;return}if(Object.keys(R.errs).filter(k=>k!=='ht'||tried).length){$('live').hidden=false;$('live').innerHTML=`<span>${T.fix1}</span>`;return}const c=PR.state==='ok'?` · ${T.liveC} <b>${rng(R.ctot[0],R.ctot[1],krT)}</b>`:'';$('live').hidden=step===2;
 $('live').innerHTML=`<span>${T.liveL}: <b>${rng(R.tot[0],R.tot[1],kwhT)}</b>${c}</span>${step<2?`<button type="button" class="btn" data-go="2">${T.showRes}</button>`:''}`}
function chart(R){const D=R.D,box=$('chart');if(!box)return;const W=Math.max(320,Math.min(1100,box.clientWidth||700)),mob=W<560,H=mob?250:290,L=mob?30:40,Rr=mob?34:46,top=16,bot=mob?74:70,cw=W-L-Rr,ch=H-top-bot;
 const nq=Math.ceil(D.N/15),q=new Float64Array(nq),qp=new Array(nq).fill(null);for(let i=0;i<D.N;i++){let s=0;for(const c of R.C)s+=c.arr[i];q[Math.floor(i/15)]+=s}
 for(let k=0;k<nq;k++){const sp=spotAt(D.t0+k*9e5);qp[k]=sp==null?null:perKwh(sp)*100}
 const mx=Math.max(.05,...q)*1.15,pv=qp.filter(v=>v!=null),pmx=pv.length?Math.max(...pv)*1.1:1,pmn=pv.length?Math.min(0,Math.min(...pv)):0,x=k=>L+k/nq*cw,y=v=>top+ch-v/mx*ch,yp=v=>top+ch-(v-pmn)/(pmx-pmn)*ch,bw=cw/nq;
 let s=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${T.chartAlt}" style="font:${mob?11:12}px Archivo,sans-serif">`;
 for(let g=0;g<=4;g++){const v=mx/1.15*g/4,yy=y(v);s+=`<line x1="${L}" x2="${W-Rr}" y1="${yy}" y2="${yy}" stroke="var(--line)"/><text x="${L-4}" y="${yy+4}" text-anchor="end" fill="var(--mute)">${v.toLocaleString(DLOC,{maximumFractionDigits:2})}</text>`;
  if(pv.length){const pvv=pmn+(pmx/1.1-pmn)*g/4;s+=`<text x="${W-Rr+4}" y="${yp(pvv)+4}" fill="#c2410c">${Math.round(pvv)}</text>`}}
 const nk=Math.floor(D.nowI/15);for(let k=0;k<nq;k++){if(!q[k])continue;const past=k<nk;s+=`<rect x="${x(k)+.5}" y="${y(q[k])}" width="${Math.max(1,bw-1)}" height="${top+ch-y(q[k])}" fill="var(--brand)" opacity="${past?1:.38}"/>`}
 if(pv.length){const sg=[];let cu='';for(let k=0;k<nq;k++){if(qp[k]==null){if(cu)sg.push(cu);cu='';continue}cu+=(cu?'L':'M')+(x(k)+bw/2).toFixed(1)+','+yp(qp[k]).toFixed(1)}if(cu)sg.push(cu);s+=`<path d="${sg.join(' ')}" fill="none" stroke="#c2410c" stroke-width="2"/>`}
 const xn=L+D.nowI/D.N*cw;s+=`<line x1="${xn}" x2="${xn}" y1="${top-6}" y2="${top+ch}" stroke="var(--ink)" stroke-width="2" stroke-dasharray="4 3"/><text x="${Math.min(W-Rr-10,xn+4)}" y="${top+4}" fill="var(--ink)" font-weight="700">${T.lgNow}</text>`;
 for(let h=0;h<=24;h+=mob?6:3){const i=Math.min(D.N,h*60*(D.N/1440));s+=`<text x="${L+i/D.N*cw}" y="${top+ch+14}" text-anchor="middle" fill="var(--mute)">${String(h%24).padStart(2,'0')}</text>`}
 const big=R.items.filter(it=>!it.bad&&['tvatt','tork','disk','ugn','elbil','dusch','varm'].includes(it.a.type)&&it.o.s!=null&&it.o.e!=null).sort((a,b)=>a.o.s-b.o.s),lanes=[],fs=mob?10:11;
 for(const it of big.slice(0,8)){const a0=Math.max(0,(it.o.s-D.t0)/6e4),a1=Math.min(D.N,(it.o.e-D.t0)/6e4);if(a1<=a0)continue;const x0=L+a0/D.N*cw,x1=L+a1/D.N*cw,lw=T.short[it.a.type].length*fs*.6+6,lft=x1+lw>W-4,e0=lft?x0-lw:x0,e1=lft?x1:x1+lw;
  let ln=lanes.findIndex(v=>v<e0-4);if(ln<0){if(lanes.length>=4)continue;ln=lanes.length;lanes.push(0)}lanes[ln]=e1;const yy=top+ch+22+ln*12;
  s+=`<rect x="${x0}" y="${yy}" width="${Math.max(3,x1-x0)}" height="8" rx="3" fill="var(--ink)" opacity=".55"/><text x="${lft?x0-4:x1+4}" y="${yy+8}" text-anchor="${lft?'end':'start'}" fill="var(--ink)" font-size="${fs}">${esc(T.short[it.a.type])}</text>`}
 s+=`<text x="${L}" y="${top-4}" fill="var(--mute)">${T.kwhQ}</text></svg>`;box.innerHTML=s}
function p3Render(){const R=compute(),D=R.D,ok=PR.state==='ok',tl=rng(R.tot[0],R.tot[1],kwhT),cl=ok?rng(R.ctot[0],R.ctot[1],krT):'–';
 const line=(l,v)=>`<div class="line"><span>${l}</span><span>${v}</span></div>`;
 const top=R.C.map(c=>({l:c.label,k:c.kwh*(c.lo+c.hi)/2,lo:c.kwh*c.lo,hi:c.kwh*c.hi})).filter(x=>x.k>.01).sort((a,b)=>b.k-a.k),tsum=top.reduce((a,b)=>a+b.k,0)||1;
 const fx=R.flex.filter(f=>f.save>=CFG.minSave),fs=fx.reduce((a,b)=>a+b.save,0);
 const hist=store.get('ek_dag_hist',[]).filter(h=>h&&h.d&&isFinite(h.lo)&&isFinite(h.hi)),mo=month(R,D,hist),nb=R.items.filter(i=>i.bad).length;
 if(!R.ok){$('p3').innerHTML=`<h2>${T.step[2]}</h2><p class="warn3">${T.calcErr} (${R.why||''})</p>`;return}
 if(Object.keys(R.errs).length){$('p3').innerHTML=`<h2>${T.step[2]}</h2><p class="warn3">${T.fix1}</p><div class="nav2"><button type="button" class="btn main" data-go="0">${T.step[0]}</button></div>`;return}
 $('p3').innerHTML=`<h2>${T.step[2]}</h2>
 ${nb?`<p class="warn3">${T.badActs(nb)}</p>`:''}${PR.state==='load'?`<p class="note">${T.pLoad}</p>`:PR.state==='none'?`<p class="warn3">${T.pNone}</p>`:R.miss>.005?`<p class="warn3">${T.pMiss(kwhT(R.miss))}</p>`:''}
 <div class="res"><div class="ro"><span class="lbl">${T.r1}</span><span class="v">${tl}</span><span class="lbl" style="margin-top:8px">${T.r2}</span><span class="v2">${cl}</span>
  <p>${T.sentU(tl)}${ok?' '+T.sentC(cl):''}</p></div>
 <div class="lines">${line(T.soFarU,rng(R.k.past[0],R.k.past[1],kwhT))}${line(T.restU,rng(R.k.fut[0],R.k.fut[1],kwhT))}${line('<b>'+T.totU+'</b>','<b>'+tl+'</b>')}
  ${ok?line(T.soFarC,rng(R.c.past[0],R.c.past[1],krT))+line(T.restC,rng(R.c.fut[0],R.c.fut[1],krT))+line('<b>'+T.totC+'</b>','<b>'+cl+'</b>'):''}
  <p class="note" style="margin:10px 0 4px">${T.fixedNote}</p>${R.tom>.005?`<p class="note">${T.nightNote(kwhT(R.tom))}</p>`:''}</div></div>
 <div class="fig2"><h3 style="margin:2px 4px 8px">${T.chartH}</h3><div id="chart"></div><div class="legend"><span><i style="background:var(--brand)"></i>${T.lgPast}</span><span><i style="background:var(--brand);opacity:.38"></i>${T.lgFut}</span>${PR.map.size?`<span><i style="background:#c2410c;height:3px"></i>${T.lgPrice}</span>`:''}<span><i style="background:var(--ink);height:2px"></i>${T.lgNow}</span></div></div>
 <div class="res" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
 <div class="box2" style="margin:0"><h3>${T.topH}</h3><p class="note" style="margin:0 0 6px">${T.topP}</p><div class="top5">${top.slice(0,6).map(x=>`<div><span>${x.l}</span><b>${rng(x.lo,x.hi,kwhT)}</b><i style="width:${Math.max(2,x.k/tsum*100)}%"></i></div>`).join('')}</div><p class="note">${T.baseD}.</p></div>
 <div class="box2" style="margin:0"><h3>${T.flexH}</h3>${!ok?`<p class="note">${T.pNone}</p>`:!R.flex.length?`<p class="note">${T.flexNone}</p>`:fx.length?fx.map(f=>`<div class="sv">${T.flexS(T.aname[f.it.a.type],hmOf(f.bs),hmOf(f.it.o.s),krT(f.save))}</div>`).join('')+(fx.length>1?`<p><b>${T.flexTot(krT(fs))}</b></p>`:''):`<p>${T.flexOk}</p>`}
  ${R.flex.length?`<p class="note">${R.flex.some(f=>f.it.a.type!=='elbil')?T.flexWin(CFG.flex)+' ':''}${R.flex.some(f=>f.it.a.type==='elbil')?T.flexEv:''}</p>`:''}</div></div>
 <div class="box2"><h3>${mo.wd?T.monthH2:T.monthH}</h3><p>${mo.txt}</p>${mo.wd?`<p class="note">${T.monthWd(mo.sw,mo.sh,mo.ut)}</p>`:''}<p class="note">${mo.hs?T.monthNote2:T.monthNote}</p>
  <div class="nav2" style="margin-top:8px"><button type="button" class="btn main" id="saveDay">${T.saveDay}</button>${hist.length?`<button type="button" class="btn ghost" id="clrDays">${T.clearDays}</button>`:''}</div><p class="hint">${msg.day||T.saveDayH}</p></div>
 <details class="more"><summary>${T.howH}</summary><p>${T.howP}</p><p>${T.howCost}</p>
  <div class="fgrid"><div><label for="fee">${T.feeL}</label><input type="number" id="fee" data-k="fee" min="0" step="0.1" value="${esc(S.fee)}"></div><div><label for="net">${T.netL}</label><input type="number" id="net" data-k="net" min="0" step="0.1" value="${esc(S.net)}"></div>
  <div><label for="tax">${T.taxL}</label><select id="tax" data-k="tax"><option value="normal"${S.tax!=='north'?' selected':''}>${T.taxN}: ${n1(taxPair()[0]*100)} öre/kWh</option><option value="north"${S.tax==='north'?' selected':''}>${T.taxR}: ${n1(taxPair()[1]*100)} öre/kWh</option></select></div></div>
  <p>${T.howMach}</p><table class="cfg"><tbody>${T.cfgRows(CFG).map(r=>`<tr><td>${r[0]}</td><td>${String(r[1]).replace(/(\d)\.(\d)/g,DLOC==='sv-SE'?'$1,$2':'$1.$2')}</td></tr>`).join('')}</tbody></table><h3 style="font-size:16px;margin:14px 0 4px">${T.srcH}</h3><ul class="src">${T.src.map(([l,u])=>`<li><a href="${u}" rel="noopener" target="_blank">${l}</a></li>`).join('')}</ul><p class="note">${T.howLocal}</p></details>
 <div class="nav2"><button type="button" class="btn ghost" data-go="1">${T.back}</button></div>`;chart(R)}
function month(R,D,hist){const fk=v=>kwhT(v).replace(/,0 kWh$|\.0 kWh$/,' kWh');const use=hist.filter(h=>h.d!==ymd(D.now));const today={d:ymd(D.now),we:/Sat|Sun/.test(D.wd),lo:R.tot[0],hi:R.tot[1],p:R.avgP};
 const all=use.concat([today]),wdA=all.filter(h=>!h.we),weA=all.filter(h=>h.we),sv=hist.filter(h=>h.d),sw=sv.filter(h=>!h.we).length,sh=sv.filter(h=>h.we).length,ut=!sv.some(h=>h.d===today.d),split=sw>=2&&sh>=2;
 let nWd=0;for(let d=1;d<=D.dim;d++){const w=new Date(Date.UTC(D.y,D.m-1,d)).getUTCDay();if(w>0&&w<6)nWd++}
 const avg=(a,k)=>a.reduce((s,h)=>s+h[k],0)/a.length;let lo,hi;
 if(split){lo=avg(wdA,'lo')*nWd+avg(weA,'lo')*(D.dim-nWd);hi=avg(wdA,'hi')*nWd+avg(weA,'hi')*(D.dim-nWd)}else{lo=avg(all,'lo')*D.dim;hi=avg(all,'hi')*D.dim}
 const ps=all.filter(h=>h.p!=null),p=ps.length?avg(ps,'p'):null,ku=rng(lo,hi,v=>Math.round(v).toLocaleString(DLOC)+' '+T.kwhU),cu=p==null?'–':rng(lo*p,hi*p,v=>Math.round(v).toLocaleString(DLOC)+' '+T.krU);
 return {txt:split?T.monthS(ku,cu):use.length?T.monthN(sv.length,ut,ku,cu):T.month1(ku,cu),wd:split,sw,sh,ut,hs:use.length>0}}
function render(){stepsRender();const R=compute();liveRender(R);if(step===0)p1Render();else if(step===1)p2Render(render.open);else p3Render();render.open=null}
// ===== Händelser =====
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!b.closest('main,.band'))return;
 if(b.dataset.s!=null||b.dataset.go!=null){if(step===0&&compute().errs.ht){tried=true;render();$('steps').scrollIntoView({block:'nearest'});return}step=+(b.dataset.s??b.dataset.go);msg.tpl='';render();$('steps').scrollIntoView({block:'nearest'});return}
 if(b.dataset.k&&b.dataset.v!=null){const k=b.dataset.k;S[k]=b.dataset.v;if(k==='heat'&&S.heat==='no')S.ht='';if(k==='area'){store.set('ek_area',S.area);loadPrices();return}render();return}
 if(b.id==='addBtn'){const t=$('addSel').value,id=seq++;S.acts.push(Object.assign({id,type:t},DEF[t]));render.open=id;msg.tpl='';render();const c=document.querySelector(`[data-card="${id}"]`);if(c)c.scrollIntoView({block:'nearest'});return}
 if(b.dataset.night){const a=S.acts.find(x=>x.id===+b.dataset.night);if(a){a.night=b.dataset.v;render.open=a.id}render();return}
 if(b.dataset.del){S.acts=S.acts.filter(a=>a.id!==+b.dataset.del);render();return}
 if(b.id==='tplSave'){store.set('ek_dag_tpl',{home:S.home,m2:S.m2,pers:S.pers,heat:S.heat,ht:S.ht,ins:S.ins,hw:S.hw,acts:S.acts.map(({id,...r})=>r)});msg.tpl=T.tplSaved;render();return}
 if(b.id==='tplUse'){const t=store.get('ek_dag_tpl',null);if(t){Object.assign(S,{home:t.home,m2:t.m2,pers:t.pers,heat:t.heat,ht:t.ht==='direct'?'rad':t.ht||'',ins:t.ins||'mid',hw:t.hw});S.acts=(t.acts||[]).filter(a=>FIELDS[a.type]).map(a=>Object.assign({},a,{id:seq++}));msg.tpl=T.tplLoaded}render();return}
 if(b.id==='tplDel'){store.del('ek_dag_tpl');msg.tpl=T.tplGone;render();return}
 if(b.id==='saveDay'){const R=compute(),D=R.D,d=ymd(D.now),h=store.get('ek_dag_hist',[]).filter(x=>x&&x.d!==d);h.push({d,we:/Sat|Sun/.test(D.wd),lo:+R.tot[0].toFixed(3),hi:+R.tot[1].toFixed(3),p:R.avgP==null?null:+R.avgP.toFixed(4)});store.set('ek_dag_hist',h.slice(-62));msg.day=T.saved(h.length);render();return}
 if(b.id==='clrDays'){store.del('ek_dag_hist');msg.day=T.cleared;render();return}});
document.addEventListener('change',e=>{const el=e.target;if(el.dataset.a){const a=S.acts.find(x=>x.id===+el.dataset.a);if(a){a[el.dataset.f]=el.value;render.open=a.id;render();const n=$(el.id);if(n)n.focus()}return}
 if(el.dataset.k){S[el.dataset.k]=el.value;if(el.dataset.k==='fee'||el.dataset.k==='net'){const c=store.get('ek_calc',{})||{};c[el.dataset.k]=el.value;store.set('ek_calc',c)}if(el.dataset.k==='tax')store.set('ek_tax',el.value);render();const n=$(el.id);if(n)n.focus()}});
document.addEventListener('input',e=>{const el=e.target;if(el.type!=='number')return;if(el.dataset.a){const a=S.acts.find(x=>x.id===+el.dataset.a);if(a)a[el.dataset.f]=el.value}else if(el.dataset.k)S[el.dataset.k]=el.value;else return;liveRender(compute())});
let rT=0;addEventListener('resize',()=>{clearTimeout(rT);rT=setTimeout(()=>{if(step===2)chart(compute())},150)});
setInterval(()=>{if(document.activeElement&&/INPUT|SELECT/.test(document.activeElement.tagName))return;render()},60000);
render();loadPrices();
}
