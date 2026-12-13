# Bygger /vad-kostar-det-att-kora-en-diskmaskin och /en/dishwasher-cost från tools/disk_src/.
# Eco-värdet (CFG.dish), påslag, överföringsavgift, energiskatt, starttid och tidsfönstret (CFG.flex.disk) hämtas ur
# tools/dag_src/app.js via calc_page.py, så att sidan räknar som Räkna på din dag och apparatkalkylatorn.
# Programtiden har inget normalvärde: användaren fyller i den från displayen, bruksanvisningen eller energimärkningen.
# Kör efter build_apparat:  python3 tools/build_disk.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc_page import R, values, sv, en, write
SV_PATH, EN_PATH = '/vad-kostar-det-att-kora-en-diskmaskin', '/en/dishwasher-cost'
V = values('{dish:CFG.dish,fee:CFG.fee,net:CFG.net,flex:CFG.flex.disk,def:DEF.disk}')
DISH, W0, W1 = V['dish'], V['flex'][0], V['flex'][1]
ES = 'https://www.energimyndigheten.se/effektiv-energianvandning/hushall/spara-energi-enkla-tips/'
EU = 'https://energy-efficient-products.ec.europa.eu/product-list/dishwashers_en'
LAB = 'https://eur-lex.europa.eu/eli/reg_del/2019/2017/oj'

T_SV = r"""const DLOC='sv-SE',T={hm:(h,m)=>String(h).padStart(2,'0')+'.'+String(m).padStart(2,'0'),
 area:'Elområde',day:'Dag',today:'I dag',tomorrow:'I morgon',tmNot:'Morgondagens priser kommer vanligtvis efter kl. 13.',prog:'Program',start:'Starttid',
 progs:{eco:'Eco',label:'Eco enligt din energimärkning',own:'Annat program'},
 progH:{eco:k=>`Beräkningsvärde ${k} kWh per disk. Energimyndigheten anger 0,5–1,0 kWh för Eco-programmet, och ${k} kWh är mittpunkten i intervallet – inte ett uppmätt genomsnitt.`,
  label:()=>'Energimärkningen anger Eco-programmets förbrukning i kWh per 100 diskar. Vi delar värdet med 100.',
  own:()=>'För auto-, intensiv- eller snabbprogram: fyll i förbrukningen per disk från bruksanvisningen eller maskinens display.'},
 labelL:'kWh per 100 diskar (från energimärkningen)',labelH:'Står på energimärkningen under symbolen för Eco-programmet.',
 ownL:'kWh per disk',ownH:'Värdet finns ofta i bruksanvisningens programtabell.',ex:v=>`t.ex. ${v}`,
 durL:'Programtid',hU:'timmar',mU:'minuter',dur:(h,m)=>h&&m?`${h} tim ${m} min`:h?`${h} tim`:`${m} min`,
 durH:'Visas på maskinens display när du väljer program. För Eco-programmet står tiden också på energimärkningen. Eco-program är ofta långa, eftersom de diskar med lägre temperatur under längre tid.',
 errNeed:'Fyll i ett värde.',errRange:(a,b)=>`Ange ett värde mellan ${a} och ${b}.`,errDur:'Ange en programtid mellan 15 minuter och 6 timmar.',errTime:'Ange en giltig tid.',
 fix:'Fyll i programtiden, och förbrukningen om du valt ett annat program än Eco, för att se kostnaden.',
 load:'Hämtar dagens elpriser…',none:'Elpriserna kunde inte hämtas just nu. Försök igen om en stund.',noPrice:'Det finns inga elpriser för hela diskprogrammet vid den valda tiden. Morgondagens priser brukar publiceras efter kl. 13.',
 resL:(p,e,s,t,d)=>`En disk med ${p} (${e} kWh, ${d}) som startar kl. ${s} och är klar kl. ${t} kostar cirka`,at:'kl.',
 late:b=>`Den valda starttiden gör att disken blir klar efter kl. ${b}.`,
 bestL:(a,b)=>`Billigaste start från kl. ${a} som gör att disken är klar senast kl. ${b}`,winGone:b=>`Det finns ingen starttid kvar i dag som gör att disken är klar senast kl. ${b}.`,
 dateL:d=>`Elpris för ${d}.`,
 incH:'Vad ingår i kostnaden?',incSpot:(o,e)=>`Spotpris under hela programmet, i snitt ${o}/kWh × ${e} kWh`,incFee:v=>`Elhandlarens påslag, ${v} öre/kWh`,incNet:v=>`Rörlig överföringsavgift, ${v} öre/kWh`,incTax:v=>`Energiskatt, ${v} öre/kWh`,incVat:'Moms 25 %',incTot:'Summa för en disk',
 fixed:'Fasta avgifter, som elhandlarens månadsavgift och den fasta nätavgiften, ingår inte. Elen fördelas jämnt över programtiden, eftersom uppvärmningsfaserna inträffar vid olika tider i olika maskiner och program.',
 save:(b,s,v,p)=>`Om du startar disken kl. ${b} i stället för kl. ${s} sparar du ungefär <b>${v}</b> (${p} %).`,saveNo:b=>`Den valda starttiden är redan minst lika billig som den billigaste starttiden som gör att disken är klar senast kl. ${b}.`,
 contract:'Jämförelsen mellan olika starttider gäller dig med kvartspris eller timpris. Med rörligt månadspris betalar du månadens medelpris oavsett när du diskar.',
 areaH:(p,d)=>`En disk i alla elområden (${p}, ${d})`,colAt:t=>`Start kl. ${t}`,colBest:'Billigast',colWorst:'Dyrast',
 areaN:(a,b)=>`Billigast och dyrast gäller starttider från kl. ${a} som gör att disken är klar senast kl. ${b}. I dag räknas bara tider som inte har passerat.`,
 progTH:(a,d)=>`Olika program i ${a} (${d})`,progN:'Eco enligt din energimärkning och annat program visas när du har fyllt i deras förbrukning. Alla program räknas här med samma programtid.',
 editH:'Ändra påslag, överföringsavgift och energiskatt',editP:(f,n)=>`Om du inte ändrar något räknar vi med ${f} öre/kWh i påslag och ${n} öre/kWh i rörlig överföringsavgift, båda exklusive moms. Dina egna värden hittar du på elräkningen.`,
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 editSave:'Värdena sparas bara i din webbläsare och används även i Räkna på din dag och de andra kalkylatorerna.',
 src:(d,t)=>`Spotpriser för ${d} från elprisetjustnu.se (data från ENTSO-E), hämtade kl. ${t}. Priset sätts per kvart dagen innan.`};"""

T_EN = r"""const DLOC='en-GB',T={hm:(h,m)=>String(h).padStart(2,'0')+':'+String(m).padStart(2,'0'),
 area:'Price area',day:'Day',today:'Today',tomorrow:'Tomorrow',tmNot:'Tomorrow’s prices are usually published after 13:00.',prog:'Programme',start:'Start time',
 progs:{eco:'Eco',label:'Eco from your energy label',own:'Other programme'},
 progH:{eco:k=>`Calculation value ${k} kWh per load. The Swedish Energy Agency (Energimyndigheten) gives 0.5–1.0 kWh for the Eco programme, and ${k} kWh is the midpoint of that range – not a measured average.`,
  label:()=>'The energy label gives the Eco programme’s consumption in kWh per 100 cycles. We divide the value by 100.',
  own:()=>'For auto, intensive or quick programmes: enter the consumption per load from the manual or the machine’s display.'},
 labelL:'kWh per 100 cycles (from the energy label)',labelH:'Shown on the energy label next to the Eco programme symbol.',
 ownL:'kWh per load',ownH:'The value is often in the programme table in the manual.',ex:v=>`e.g. ${v}`,
 durL:'Programme time',hU:'hours',mU:'minutes',dur:(h,m)=>h&&m?`${h} h ${m} min`:h?`${h} h`:`${m} min`,
 durH:'Shown on the machine’s display when you choose a programme. For the Eco programme, the time is also on the energy label. Eco programmes are often long, because they wash at a lower temperature for longer.',
 errNeed:'Enter a value.',errRange:(a,b)=>`Enter a value between ${a} and ${b}.`,errDur:'Enter a programme time between 15 minutes and 6 hours.',errTime:'Enter a valid time.',
 fix:'Enter the programme time, and the consumption if you chose a programme other than Eco, to see the cost.',
 load:'Fetching today’s electricity prices…',none:'The electricity prices could not be fetched right now. Please try again shortly.',noPrice:'There are no electricity prices for the whole programme at the chosen time. Tomorrow’s prices are usually published after 13:00.',
 resL:(p,e,s,t,d)=>`One load on ${p} (${e} kWh, ${d}) starting at ${s} and finishing at ${t} costs about`,at:'at',
 late:b=>`The chosen start time means the dishwasher finishes after ${b}.`,
 bestL:(a,b)=>`Cheapest start from ${a} that finishes by ${b}`,winGone:b=>`There is no start time left today that finishes by ${b}.`,
 dateL:d=>`Electricity price for ${d}.`,
 incH:'What is included in the cost?',incSpot:(o,e)=>`Spot price during the whole programme, average ${o}/kWh × ${e} kWh`,incFee:v=>`Supplier mark-up (påslag), ${v} öre/kWh`,incNet:v=>`Variable transmission fee (överföringsavgift), ${v} öre/kWh`,incTax:v=>`Energy tax (energiskatt), ${v} öre/kWh`,incVat:'VAT 25%',incTot:'Total for one load',
 fixed:'Fixed fees, such as the supplier’s monthly fee and the fixed grid fee, are not included. The electricity is spread evenly over the programme time, because the heating phases occur at different times in different machines and programmes.',
 save:(b,s,v,p)=>`If you start the dishwasher at ${b} instead of ${s}, you save about <b>${v}</b> (${p}%).`,saveNo:b=>`The chosen start time is already at least as cheap as the cheapest start time that finishes by ${b}.`,
 contract:'The comparison between start times applies if you have a quarter-hourly or hourly price (kvartspris or timpris). With a variable monthly price (rörligt månadspris), you pay the month’s average price whenever you run the dishwasher.',
 areaH:(p,d)=>`One load in every price area (${p}, ${d})`,colAt:t=>`Start at ${t}`,colBest:'Cheapest',colWorst:'Most expensive',
 areaN:(a,b)=>`Cheapest and most expensive refer to start times from ${a} that finish by ${b}. For today, only times that have not yet passed are included.`,
 progTH:(a,d)=>`Different programmes in ${a} (${d})`,progN:'Eco from your energy label and other programme are shown once you have entered their consumption. All programmes are calculated here with the same programme time.',
 editH:'Change mark-up, transmission fee and energy tax',editP:(f,n)=>`Unless you change anything, we use a mark-up of ${f} öre/kWh and a variable transmission fee of ${n} öre/kWh, both excluding VAT. You can find your own figures on your electricity bill.`,
 feeL:'Supplier mark-up, öre/kWh excl. VAT',netL:'Variable transmission fee, öre/kWh excl. VAT',taxL:'Energy tax',taxN:'Standard',taxR:'Reduced',
 editSave:'The values are only saved in your browser and are also used in Calculate your day and the other calculators.',
 src:(d,t)=>`Spot prices for ${d} from elprisetjustnu.se (data from ENTSO-E), fetched at ${t}. The price is set for each 15-minute period the day before.`};"""

MAIN_SV = f"""<section class="band"><div class="wrap">
  <h1>Vad kostar det att köra en diskmaskin?</h1>
  <p class="intro">En disk i Eco-programmet använder ungefär 0,5–1,0 kWh enligt Energimyndigheten. Här ser du vad en disk kostar med dagens elpris i ditt elområde, när det är billigast att starta och hur mycket du sparar på att flytta disken.</p>
  <div id="dcalc" aria-live="polite"><noscript><p class="warn3">Kalkylen behöver JavaScript för att hämta dagens elpriser. Tabellen nedan visar hur mycket el en disk använder.</p></noscript></div>
  <h2 class="h3x">Hur mycket el använder en disk?</h2>
  <p>Det mesta av elen går åt till att värma vattnet. Eco-programmet diskar med lägre temperatur under längre tid och använder därför mindre el, men tar ofta längre tid än andra program.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Program</th><th>El per disk</th><th>Källa</th></tr></thead><tbody>
   <tr><th scope="row">Eco (beräkningsvärde)</th><td>{sv(DISH)} kWh – mittpunkten i intervallet 0,5–1,0 kWh</td><td><a href="#k-em">Energimyndigheten</a></td></tr>
   <tr><th scope="row">Eco enligt din energimärkning</th><td>kWh per 100 diskar ÷ 100</td><td><a href="#k-lab">Energimärkningen</a></td></tr>
   <tr><th scope="row">Auto, intensiv, snabb och andra program</th><td>Du fyller i värdet från bruksanvisningen eller displayen</td><td>Din maskin</td></tr></tbody></table></div>
  <p class="note">Som jämförelse använde en nysåld diskmaskin i EU i genomsnitt cirka 0,8 kWh per disk år 2020 enligt Europeiska kommissionen. Den verkliga förbrukningen beror på maskinens modell, program, mängden disk och hur smutsig den är.</p>
  <details class="more"><summary>Så har vi räknat</summary>
   <p>Kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms. Spotpriset gäller för varje kvart.</p>
   <p>Programtiden fyller du i själv, eftersom den skiljer sig mycket mellan maskiner och program. Vi fördelar elen jämnt över hela programtiden och räknar varje minut med kvartspriset just då. Diskmaskinen använder mest el i uppvärmningsfaserna, men när de inträffar skiljer sig mellan maskiner och program, så en fast fördelning skulle ge en falsk precision. Samma fördelning används i Räkna på din dag och apparatkalkylatorn. Kostnaden gäller alltså hela diskprogrammet, inte bara priset när du trycker på start.</p>
   <p>Billigaste starttid gäller diskar som startar tidigast kl. {W0:02d}.00 och är klara senast kl. {W1:02d}.00. Om du inte fyller i egna värden räknar vi med {sv(V['fee'])} öre/kWh i påslag och {sv(V['net'])} öre/kWh i rörlig överföringsavgift, exklusive moms. Energiskatten följer <a href="/guide-energiskatt">skattesatsen för året</a>.</p>
   <p>Eco-värdet {sv(DISH)} kWh är detsamma som i <a href="/dag">Räkna på din dag</a> och <a href="/apparatkalkylator">apparatkalkylatorn</a>.</p></details>
  <div class="box2"><h3>Fler sätt att räkna</h3><p>Med <a href="/apparatkalkylator">apparatkalkylatorn</a> räknar du på andra elapparater per gång, dag, månad och år. Med <a href="/dag">Räkna på din dag</a> lägger du till disk, tvätt, dusch, matlagning, uppvärmning och elbil och ser vad hela dygnet beräknas kosta.</p></div>
  <h2 class="h3x">Källor</h2>
  <ul class="src"><li id="k-em"><a href="{ES}" rel="noopener" target="_blank">Energimyndigheten – Spara energi, enkla tips (0,5–1,0 kWh för Eco-programmet)</a></li><li id="k-eu"><a href="{EU}" rel="noopener" target="_blank">Europeiska kommissionen – Energy Efficient Products: Dishwashers (på engelska)</a></li><li id="k-lab"><a href="{LAB}" rel="noopener" target="_blank">Delegerad förordning (EU) 2019/2017 om energimärkning av diskmaskiner (EUR-Lex)</a></li><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spotpriser per elområde (data från ENTSO-E)</a></li><li><a href="/guide-energiskatt">Din Elvakt – Energiskatt på el</a></li></ul>
</div></section>
"""
MAIN_EN = f"""<section class="band"><div class="wrap">
  <h1>How much does it cost to run a dishwasher?</h1>
  <p class="intro">One load on the Eco programme uses about 0.5–1.0 kWh according to the Swedish Energy Agency (Energimyndigheten). Here you can see what a load costs at today’s electricity price in your price area (elområde), when it is cheapest to start and how much you save by moving it.</p>
  <p class="note">Swedish terms are shown in parentheses to help you recognise them on your electricity bill.</p>
  <div id="dcalc" aria-live="polite"><noscript><p class="warn3">The calculator needs JavaScript to fetch today’s electricity prices. The table below shows how much electricity a load uses.</p></noscript></div>
  <h2 class="h3x">How much electricity does a load use?</h2>
  <p>Most of the electricity goes into heating the water. The Eco programme washes at a lower temperature for longer and therefore uses less electricity, but it often takes longer than other programmes.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Programme</th><th>Electricity per load</th><th>Source</th></tr></thead><tbody>
   <tr><th scope="row">Eco (calculation value)</th><td>{en(DISH)} kWh – the midpoint of the range 0.5–1.0 kWh</td><td><a href="#k-em">Swedish Energy Agency</a></td></tr>
   <tr><th scope="row">Eco from your energy label</th><td>kWh per 100 cycles ÷ 100</td><td><a href="#k-lab">The energy label</a></td></tr>
   <tr><th scope="row">Auto, intensive, quick and other programmes</th><td>You enter the value from the manual or the display</td><td>Your machine</td></tr></tbody></table></div>
  <p class="note">For comparison, a newly sold dishwasher in the EU used about 0.8 kWh per load on average in 2020, according to the European Commission. Actual consumption depends on the machine’s model, programme, load size and how dirty the dishes are.</p>
  <details class="more"><summary>How we calculate</summary>
   <p>Cost per kWh = (spot price + mark-up + variable transmission fee + energy tax) × 1.25 for VAT. The spot price applies to each 15-minute period.</p>
   <p>You enter the programme time yourself, because it varies a lot between machines and programmes. We spread the electricity evenly over the whole programme time and price each minute at the 15-minute price for that moment. A dishwasher uses the most electricity during its heating phases, but when they occur differs between machines and programmes, so a fixed profile would give false precision. The same spread is used in Calculate your day and the appliance cost calculator. The cost therefore covers the whole programme, not just the price when you press start.</p>
   <p>The cheapest start time applies to loads that start at {W0:02d}:00 at the earliest and finish by {W1:02d}:00. Unless you enter your own figures, we use a mark-up of {en(V['fee'])} öre/kWh and a variable transmission fee of {en(V['net'])} öre/kWh, excluding VAT. Energy tax follows <a href="/en/guide-energy-tax">the rate for the year</a>.</p>
   <p>The Eco value of {en(DISH)} kWh is the same as in <a href="/en/my-day">Calculate your day</a> and the <a href="/en/appliance-cost-calculator">appliance cost calculator</a>.</p></details>
  <div class="box2"><h3>More ways to calculate</h3><p>With the <a href="/en/appliance-cost-calculator">appliance cost calculator</a> you can work out what other appliances cost per use, day, month and year. With <a href="/en/my-day">Calculate your day</a> you can add dishwashing, laundry, showers, cooking, heating and EV charging and see what the whole day is estimated to cost.</p></div>
  <h2 class="h3x">Sources</h2>
  <ul class="src"><li id="k-em"><a href="{ES}" rel="noopener" target="_blank">Swedish Energy Agency – Save energy, simple tips (0.5–1.0 kWh for the Eco programme)</a> <small class="sv-src">(source in Swedish)</small></li><li id="k-eu"><a href="{EU}" rel="noopener" target="_blank">European Commission – Energy Efficient Products: Dishwashers</a></li><li id="k-lab"><a href="{LAB}" rel="noopener" target="_blank">Delegated Regulation (EU) 2019/2017 on energy labelling of dishwashers (EUR-Lex)</a></li><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spot prices by price area (data from ENTSO-E)</a> <small class="sv-src">(source in Swedish)</small></li><li><a href="/en/guide-energy-tax">Din Elvakt – Energy tax on electricity</a></li></ul>
</div></section>
"""
APP = open(R + 'tools/disk_src/app.js', encoding='utf-8').read()
TITLE_SV = 'Vad kostar det att köra en diskmaskin? – Din Elvakt'
DESC_SV = 'Se vad en disk kostar med dagens elpris i SE1–SE4, när det är billigast att starta diskmaskinen och hur mycket du sparar. Räknar på hela diskprogrammet.'
TITLE_EN = 'How much does it cost to run a dishwasher? – Din Elvakt'
DESC_EN = 'See what a dishwasher load costs at today’s electricity price in SE1–SE4, the cheapest start time and how much you save. Covers the whole programme.'
CSS = ('.dt{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}.lab{display:block;font-weight:600;margin:0 0 6px}'
       '#dcalc .fgrid .full{grid-column:1/-1}'
       '.info{margin-top:14px;padding:12px 16px;border-radius:12px;border:1px solid var(--line);background:color-mix(in srgb,var(--cold) 10%,var(--panel));font-size:15px}'
       '.res .ro p{color:#dbe7e0}.u{position:relative}.u input{padding-right:84px}.u span{position:absolute;right:14px;top:50%;transform:translateY(-50%);color:var(--mute);font-size:15px;pointer-events:none}')
write(SV_PATH, EN_PATH, (TITLE_SV, DESC_SV, MAIN_SV, APP, T_SV, CSS), (TITLE_EN, DESC_EN, MAIN_EN, APP, T_EN, CSS))
print('Klart:', SV_PATH, EN_PATH, '| Eco', DISH, 'kWh | fönster', W0, '–', W1)
