# Bygger /vad-kostar-det-att-kora-en-torktumlare och /en/tumble-dryer-cost från tools/tork_src/.
# Påslag, överföringsavgift, energiskatt, starttid och tidsfönstret (CFG.flex.tork, kl. 08–21) hämtas ur
# tools/dag_src/app.js via calc_page.py. Ingen förbrukning och ingen programtid är förvald:
# användaren fyller i värdet från energimärkningen (ny A–G eller äldre A+++–D) eller från displayen.
# Kör efter build_disk:  python3 tools/build_tork.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc_page import R, values, sv, en, write
SV_PATH, EN_PATH = '/vad-kostar-det-att-kora-en-torktumlare', '/en/tumble-dryer-cost'
V = values('{fee:CFG.fee,net:CFG.net,flex:CFG.flex.tork}')
W0, W1 = V['flex']
EU = 'https://energy-efficient-products.ec.europa.eu/product-list/tumble-dryers_en'
NEW = 'https://eur-lex.europa.eu/eli/reg_del/2023/2534/oj'
OLD = 'https://eur-lex.europa.eu/eli/reg_del/2012/392/oj'
ES = 'https://www.energimyndigheten.se/effektiv-energianvandning/hushall/spara-energi-enkla-tips/'

COMMON_SV = r"""
 progs:{new:'Ny energimärkning (A–G)',old:'Äldre energimärkning (A+++–D)',own:'Eget program'},
 progH:{new:'Torktumlare som säljs sedan 1 juli 2025 har energimärkning med skalan A–G. Den anger förbrukningen i kWh per 100 torkningar, och vi delar värdet med 100. Märkningen visar också Eco-programmets tid vid full maskin.',
  old:'Den äldre märkningen anger kWh per år, räknat på 160 torkningar. Vi delar med 160. Det är en uppskattning, eftersom årsvärdet även bygger på halv maskin och elen i lågeffektlägen.',
  own:'Fyll i förbrukningen per torkning och programtiden från displayen eller bruksanvisningen.'},
 newL:'kWh per 100 torkningar (ny märkning)',newH:'Står på energimärkningen. Programtiden för Eco vid full maskin står också där.',
 oldL:'kWh per år (äldre märkning)',oldH:'Står på den äldre energimärkningen, med skalan A+++ till D.',
 ownL:'kWh per torkning',ownH:'Värdet finns ofta i bruksanvisningens programtabell eller visas på displayen.',dec:v=>String(v).replace('.',','),
 oldNote:'Uppskattning: årsvärdet från den äldre märkningen delat med 160 torkningar. Det bygger även på halv maskin och lågeffektlägen.',
 tipH:'Centrifugera hårt först',tip:'Använd den högsta centrifugering som tvätten tål i tvättmaskinen. Ju mindre vatten som finns kvar, desto mindre el behöver torktumlaren. Europeiska kommissionen påpekar att det är mycket energisnålare att få bort vatten mekaniskt än genom att torka det.',"""
COMMON_EN = r"""
 progs:{new:'New energy label (A–G)',old:'Older energy label (A+++–D)',own:'Your own programme'},
 progH:{new:'Tumble dryers sold since 1 July 2025 carry an energy label with an A–G scale. It gives consumption in kWh per 100 drying cycles, and we divide the value by 100. The label also shows the Eco programme time at full load.',
  old:'The older label gives kWh per year, based on 160 drying cycles. We divide by 160. This is an estimate, because the annual figure also includes half loads and electricity used in low-power modes.',
  own:'Enter the consumption per drying cycle and the programme time from the display or the manual.'},
 newL:'kWh per 100 drying cycles (new label)',newH:'Shown on the energy label. The Eco programme time at full load is also shown there.',
 oldL:'kWh per year (older label)',oldH:'Shown on the older energy label, with the A+++ to D scale.',
 ownL:'kWh per drying cycle',ownH:'The value is often in the programme table in the manual or shown on the display.',dec:v=>String(v),
 oldNote:'Estimate: the annual figure from the older label divided by 160 drying cycles. It also includes half loads and low-power modes.',
 tipH:'Spin hard first',tip:'Use the highest spin speed your laundry can take in the washing machine. The less water left in the laundry, the less electricity the tumble dryer needs. The European Commission points out that removing water mechanically is much more energy-efficient than drying it out.',"""

T_SV = r"""const DLOC='sv-SE',T={hm:(h,m)=>String(h).padStart(2,'0')+'.'+String(m).padStart(2,'0'),
 area:'Elområde',day:'Dag',today:'I dag',tomorrow:'I morgon',tmNot:'Morgondagens priser kommer vanligtvis efter kl. 13.',prog:'Förbrukning från',start:'Starttid',""" + COMMON_SV + r"""
 ex:v=>`t.ex. ${v}`,durL:'Programtid',hU:'timmar',mU:'minuter',dur:(h,m)=>h&&m?`${h} tim ${m} min`:h?`${h} tim`:`${m} min`,
 durH:'Står på displayen när du väljer program. Sensorstyrda program kan bli kortare eller längre beroende på hur mycket tvätt det är och hur fuktig den är.',
 errNeed:'Fyll i ett värde.',errRange:(a,b)=>`Ange ett värde mellan ${a} och ${b}.`,errDur:'Ange en programtid mellan 15 minuter och 6 timmar.',errTime:'Ange en giltig tid.',
 fix:'Fyll i förbrukningen och programtiden för att se kostnaden.',
 load:'Hämtar dagens elpriser…',none:'Elpriserna kunde inte hämtas just nu. Försök igen om en stund.',noPrice:'Det finns inga elpriser för hela torkningen vid den valda tiden. Morgondagens priser brukar publiceras efter kl. 13.',
 resL:(p,e,s,t,d)=>`En torkning (${e} kWh, ${d}) som startar kl. ${s} och är klar kl. ${t} kostar cirka`,at:'kl.',
 late:b=>`Den valda starttiden gör att torkningen blir klar efter kl. ${b}.`,
 bestL:(a,b)=>`Billigaste start från kl. ${a} som gör att torkningen är klar senast kl. ${b}`,winGone:b=>`Det finns ingen starttid kvar i dag som gör att torkningen är klar senast kl. ${b}.`,
 dateL:d=>`Elpris för ${d}.`,
 incH:'Vad ingår i kostnaden?',incSpot:(o,e)=>`Spotpris under hela torkningen, i snitt ${o}/kWh × ${e} kWh`,incFee:v=>`Elhandlarens påslag, ${v} öre/kWh`,incNet:v=>`Rörlig överföringsavgift, ${v} öre/kWh`,incTax:v=>`Energiskatt, ${v} öre/kWh`,incVat:'Moms 25 %',incTot:'Summa för en torkning',
 fixed:'Fasta avgifter, som elhandlarens månadsavgift och den fasta nätavgiften, ingår inte. Elen fördelas jämnt över programtiden.',
 save:(b,s,v,p)=>`Om du startar torktumlaren kl. ${b} i stället för kl. ${s} sparar du ungefär <b>${v}</b> (${p} %).`,saveNo:b=>`Den valda starttiden är redan minst lika billig som den billigaste starttiden som gör att torkningen är klar senast kl. ${b}.`,
 contract:'Jämförelsen mellan olika starttider gäller dig med kvartspris eller timpris. Med rörligt månadspris betalar du månadens medelpris oavsett när du torkar.',
 areaH:(p,d)=>`En torkning i alla elområden (${d})`,colAt:t=>`Start kl. ${t}`,colBest:'Billigast',colWorst:'Dyrast',
 areaN:(a,b)=>`Billigast och dyrast gäller starttider från kl. ${a} som gör att torkningen är klar senast kl. ${b}. I dag räknas bara tider som inte har passerat.`,
 progTH:(a,d)=>`Jämför dina värden i ${a} (${d})`,progN:'Varje rad visas när du har fyllt i dess förbrukning. Alla rader räknas med samma programtid.',
 editH:'Ändra påslag, överföringsavgift och energiskatt',editP:(f,n)=>`Om du inte ändrar något räknar vi med ${f} öre/kWh i påslag och ${n} öre/kWh i rörlig överföringsavgift, båda exklusive moms. Dina egna värden hittar du på elräkningen.`,
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 editSave:'Värdena sparas bara i din webbläsare och används även i Räkna på din dag och de andra kalkylatorerna.',
 src:(d,t)=>`Spotpriser för ${d} från elprisetjustnu.se (data från ENTSO-E), hämtade kl. ${t}. Priset sätts per kvart dagen innan.`};"""

T_EN = r"""const DLOC='en-GB',T={hm:(h,m)=>String(h).padStart(2,'0')+':'+String(m).padStart(2,'0'),
 area:'Price area',day:'Day',today:'Today',tomorrow:'Tomorrow',tmNot:'Tomorrow’s prices are usually published after 13:00.',prog:'Consumption from',start:'Start time',""" + COMMON_EN + r"""
 ex:v=>`e.g. ${v}`,durL:'Programme time',hU:'hours',mU:'minutes',dur:(h,m)=>h&&m?`${h} h ${m} min`:h?`${h} h`:`${m} min`,
 durH:'Shown on the display when you choose a programme. Sensor-controlled programmes can be shorter or longer depending on how much laundry there is and how damp it is.',
 errNeed:'Enter a value.',errRange:(a,b)=>`Enter a value between ${a} and ${b}.`,errDur:'Enter a programme time between 15 minutes and 6 hours.',errTime:'Enter a valid time.',
 fix:'Enter the consumption and the programme time to see the cost.',
 load:'Fetching today’s electricity prices…',none:'The electricity prices could not be fetched right now. Please try again shortly.',noPrice:'There are no electricity prices for the whole drying cycle at the chosen time. Tomorrow’s prices are usually published after 13:00.',
 resL:(p,e,s,t,d)=>`One drying cycle (${e} kWh, ${d}) starting at ${s} and finishing at ${t} costs about`,at:'at',
 late:b=>`The chosen start time means the drying finishes after ${b}.`,
 bestL:(a,b)=>`Cheapest start from ${a} that finishes by ${b}`,winGone:b=>`There is no start time left today that finishes by ${b}.`,
 dateL:d=>`Electricity price for ${d}.`,
 incH:'What is included in the cost?',incSpot:(o,e)=>`Spot price during the whole drying cycle, average ${o}/kWh × ${e} kWh`,incFee:v=>`Supplier mark-up (påslag), ${v} öre/kWh`,incNet:v=>`Variable transmission fee (överföringsavgift), ${v} öre/kWh`,incTax:v=>`Energy tax (energiskatt), ${v} öre/kWh`,incVat:'VAT 25%',incTot:'Total for one drying cycle',
 fixed:'Fixed fees, such as the supplier’s monthly fee and the fixed grid fee, are not included. The electricity is spread evenly over the programme time.',
 save:(b,s,v,p)=>`If you start the tumble dryer at ${b} instead of ${s}, you save about <b>${v}</b> (${p}%).`,saveNo:b=>`The chosen start time is already at least as cheap as the cheapest start time that finishes by ${b}.`,
 contract:'The comparison between start times applies if you have a quarter-hourly or hourly price (kvartspris or timpris). With a variable monthly price (rörligt månadspris), you pay the month’s average price whenever you dry.',
 areaH:(p,d)=>`One drying cycle in every price area (${d})`,colAt:t=>`Start at ${t}`,colBest:'Cheapest',colWorst:'Most expensive',
 areaN:(a,b)=>`Cheapest and most expensive refer to start times from ${a} that finish by ${b}. For today, only times that have not yet passed are included.`,
 progTH:(a,d)=>`Compare your values in ${a} (${d})`,progN:'Each row appears once you have entered its consumption. All rows use the same programme time.',
 editH:'Change mark-up, transmission fee and energy tax',editP:(f,n)=>`Unless you change anything, we use a mark-up of ${f} öre/kWh and a variable transmission fee of ${n} öre/kWh, both excluding VAT. You can find your own figures on your electricity bill.`,
 feeL:'Supplier mark-up, öre/kWh excl. VAT',netL:'Variable transmission fee, öre/kWh excl. VAT',taxL:'Energy tax',taxN:'Standard',taxR:'Reduced',
 editSave:'The values are only saved in your browser and are also used in Calculate your day and the other calculators.',
 src:(d,t)=>`Spot prices for ${d} from elprisetjustnu.se (data from ENTSO-E), fetched at ${t}. The price is set for each 15-minute period the day before.`};"""

MAIN_SV = f"""<section class="band"><div class="wrap">
  <h1>Vad kostar det att köra en torktumlare?</h1>
  <p class="intro">Fyll i förbrukningen från din torktumlares energimärkning eller display och se vad en torkning kostar med dagens elpris i ditt elområde, när det är billigast att starta och hur mycket du sparar på att flytta torkningen.</p>
  <div id="tcalc" aria-live="polite"><noscript><p class="warn3">Kalkylen behöver JavaScript för att hämta dagens elpriser.</p></noscript></div>
  <h2 class="h3x">Var hittar jag förbrukningen?</h2>
  <p>Förbrukningen skiljer sig mycket mellan torktumlare. En tumlare med värmepump använder ofta betydligt mindre el än en kondenstumlare utan värmepump. Därför räknar vi inte med något generellt värde, utan med det som gäller din maskin.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Uppgift</th><th>Så räknar vi</th><th>Källa</th></tr></thead><tbody>
   <tr><th scope="row">Ny energimärkning, A–G (sedan 1 juli 2025)</th><td>kWh per 100 torkningar ÷ 100</td><td><a href="#k-new">Förordning (EU) 2023/2534</a></td></tr>
   <tr><th scope="row">Äldre energimärkning, A+++–D</th><td>kWh per år ÷ 160 torkningar. En uppskattning, eftersom årsvärdet även bygger på halv maskin och lågeffektlägen.</td><td><a href="#k-old">Förordning (EU) nr 392/2012</a></td></tr>
   <tr><th scope="row">Eget program</th><td>kWh per torkning från displayen eller bruksanvisningen</td><td>Din maskin</td></tr></tbody></table></div>
  <p class="note">Som jämförelse anger Energimyndigheten 1,5–3 kWh per torkprogram beroende på maskinens ålder och energiklass. Den nya märkningen visar också hur lång tid Eco-programmet tar vid full maskin.</p>
  <details class="more"><summary>Så har vi räknat</summary>
   <p>Kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms. Spotpriset gäller för varje kvart.</p>
   <p>Programtiden fyller du i själv. Vi fördelar elen jämnt över hela programtiden och räknar varje minut med kvartspriset just då. Sensorstyrda program avslutas när tvätten är torr, så de kan bli kortare eller längre beroende på mängden tvätt och hur fuktig den är.</p>
   <p>Billigaste starttid gäller torkningar som startar tidigast kl. {W0:02d}.00 och är klara senast kl. {W1:02d}.00, samma regel som i <a href="/dag">Räkna på din dag</a>. Om du inte fyller i egna värden räknar vi med {sv(V['fee'])} öre/kWh i påslag och {sv(V['net'])} öre/kWh i rörlig överföringsavgift, exklusive moms. Energiskatten följer <a href="/guide-energiskatt">skattesatsen för året</a>.</p></details>
  <div class="box2"><h3>Fler sätt att räkna</h3><p>Med <a href="/vad-kostar-en-tvattmaskin">tvättmaskinskalkylatorn</a> ser du vad tvätten kostar, och med <a href="/apparatkalkylator">apparatkalkylatorn</a> räknar du på andra elapparater. Med <a href="/dag">Räkna på din dag</a> ser du vad hela dygnet beräknas kosta.</p></div>
  <h2 class="h3x">Källor</h2>
  <ul class="src"><li id="k-new"><a href="{NEW}" rel="noopener" target="_blank">Delegerad förordning (EU) 2023/2534 om energimärkning av torktumlare (EUR-Lex)</a></li><li id="k-old"><a href="{OLD}" rel="noopener" target="_blank">Delegerad förordning (EU) nr 392/2012 om den äldre energimärkningen av torktumlare (EUR-Lex)</a></li><li><a href="{EU}" rel="noopener" target="_blank">Europeiska kommissionen – Energy Efficient Products: Tumble dryers (på engelska)</a></li><li><a href="{ES}" rel="noopener" target="_blank">Energimyndigheten – Spara energi, enkla tips</a></li><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spotpriser per elområde (data från ENTSO-E)</a></li><li><a href="/guide-energiskatt">Din Elvakt – Energiskatt på el</a></li></ul>
</div></section>
"""
MAIN_EN = f"""<section class="band"><div class="wrap">
  <h1>How much does it cost to run a tumble dryer?</h1>
  <p class="intro">Enter the consumption from your tumble dryer’s energy label or display and see what a drying cycle costs at today’s electricity price in your price area (elområde), when it is cheapest to start and how much you save by moving it.</p>
  <p class="note">Swedish terms are shown in parentheses to help you recognise them on your electricity bill.</p>
  <div id="tcalc" aria-live="polite"><noscript><p class="warn3">The calculator needs JavaScript to fetch today’s electricity prices.</p></noscript></div>
  <h2 class="h3x">Where do I find the consumption?</h2>
  <p>Consumption varies a lot between tumble dryers. A heat pump dryer often uses much less electricity than a condenser dryer without a heat pump. That is why we do not use a general value, but the one that applies to your machine.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Information</th><th>How we calculate</th><th>Source</th></tr></thead><tbody>
   <tr><th scope="row">New energy label, A–G (since 1 July 2025)</th><td>kWh per 100 drying cycles ÷ 100</td><td><a href="#k-new">Regulation (EU) 2023/2534</a></td></tr>
   <tr><th scope="row">Older energy label, A+++–D</th><td>kWh per year ÷ 160 drying cycles. An estimate, because the annual figure also includes half loads and low-power modes.</td><td><a href="#k-old">Regulation (EU) No 392/2012</a></td></tr>
   <tr><th scope="row">Your own programme</th><td>kWh per drying cycle from the display or the manual</td><td>Your machine</td></tr></tbody></table></div>
  <p class="note">For comparison, the Swedish Energy Agency (Energimyndigheten) gives 1.5–3 kWh per drying programme depending on the machine’s age and energy class. The new label also shows how long the Eco programme takes at full load.</p>
  <details class="more"><summary>How we calculate</summary>
   <p>Cost per kWh = (spot price + mark-up + variable transmission fee + energy tax) × 1.25 for VAT. The spot price applies to each 15-minute period.</p>
   <p>You enter the programme time yourself. We spread the electricity evenly over the whole programme time and price each minute at the 15-minute price for that moment. Sensor-controlled programmes stop when the laundry is dry, so they can be shorter or longer depending on the amount of laundry and how damp it is.</p>
   <p>The cheapest start time applies to cycles that start at {W0:02d}:00 at the earliest and finish by {W1:02d}:00, the same rule as in <a href="/en/my-day">Calculate your day</a>. Unless you enter your own figures, we use a mark-up of {en(V['fee'])} öre/kWh and a variable transmission fee of {en(V['net'])} öre/kWh, excluding VAT. Energy tax follows <a href="/en/guide-energy-tax">the rate for the year</a>.</p></details>
  <div class="box2"><h3>More ways to calculate</h3><p>With the <a href="/en/washing-machine-cost">washing machine calculator</a> you can see what the wash costs, and with the <a href="/en/appliance-cost-calculator">appliance cost calculator</a> you can work out other appliances. With <a href="/en/my-day">Calculate your day</a> you can see what the whole day is estimated to cost.</p></div>
  <h2 class="h3x">Sources</h2>
  <ul class="src"><li id="k-new"><a href="{NEW}" rel="noopener" target="_blank">Delegated Regulation (EU) 2023/2534 on energy labelling of tumble dryers (EUR-Lex)</a></li><li id="k-old"><a href="{OLD}" rel="noopener" target="_blank">Delegated Regulation (EU) No 392/2012 on the older energy label for tumble dryers (EUR-Lex)</a></li><li><a href="{EU}" rel="noopener" target="_blank">European Commission – Energy Efficient Products: Tumble dryers</a></li><li><a href="{ES}" rel="noopener" target="_blank">Swedish Energy Agency – Save energy, simple tips</a> <small class="sv-src">(source in Swedish)</small></li><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spot prices by price area (data from ENTSO-E)</a> <small class="sv-src">(source in Swedish)</small></li><li><a href="/en/guide-energy-tax">Din Elvakt – Energy tax on electricity</a></li></ul>
</div></section>
"""
APP = open(R + 'tools/tork_src/app.js', encoding='utf-8').read()
TITLE_SV = 'Vad kostar det att köra en torktumlare? – Din Elvakt'
DESC_SV = 'Se vad en torkning kostar med dagens elpris i SE1–SE4 utifrån din torktumlares energimärkning, när det är billigast att starta och hur mycket du sparar.'
TITLE_EN = 'How much does it cost to run a tumble dryer? – Din Elvakt'
DESC_EN = 'See what a tumble dryer cycle costs at today’s electricity price in SE1–SE4 based on your energy label, the cheapest start time and how much you save.'
CSS = ('.dt{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}.lab{display:block;font-weight:600;margin:0 0 6px}'
       '#tcalc .fgrid .full{grid-column:1/-1}'
       '.info{margin-top:14px;padding:12px 16px;border-radius:12px;border:1px solid var(--line);background:color-mix(in srgb,var(--cold) 10%,var(--panel));font-size:15px}'
       '.res .ro p{color:#dbe7e0}.u{position:relative}.u input{padding-right:84px}.u span{position:absolute;right:14px;top:50%;transform:translateY(-50%);color:var(--mute);font-size:15px;pointer-events:none}')
NOINDEX = '<meta name="robots" content="noindex">'  # förhandsvisning: tas bort när sidan godkänns
write(SV_PATH, EN_PATH, (TITLE_SV, DESC_SV, MAIN_SV, APP, T_SV, CSS), (TITLE_EN, DESC_EN, MAIN_EN, APP, T_EN, CSS))
for p in (SV_PATH, EN_PATH):
    f = R + p.strip('/') + '.html'; s = open(f, encoding='utf-8').read()
    if NOINDEX not in s: open(f, 'w', encoding='utf-8').write(s.replace('</head>', NOINDEX + '\n</head>', 1))
print('Klart:', SV_PATH, EN_PATH, '| fönster', W0, '–', W1)
