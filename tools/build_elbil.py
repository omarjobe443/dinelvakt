# Bygger /vad-kostar-det-att-ladda-en-elbil och /en/ev-charging-cost från tools/elbil_src/.
# Normalvärden (laddeffekt, laddförluster, kWh per mil, klar-tid, påslag, överföring, energiskatt) hämtas ur
# tools/dag_src/app.js via calc_page.py, så att sidan räknar som "Räkna på din dag".
# Kör efter build_tvatt:  python3 tools/build_elbil.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc_page import R, values, sv, en, write
SV_PATH, EN_PATH = '/vad-kostar-det-att-ladda-en-elbil', '/en/ev-charging-cost'
V = values('{ev:CFG.ev,fee:CFG.fee,net:CFG.net,ready:CFG.evReady,def:DEF.elbil}')
EV = V['ev']; KW, EFF, MIL = EV['kw'], EV['eff'], EV['mil']
def hmv(x, lang):
    h = int(x); m = round((x - h) * 60)
    if m == 60: h, m = h + 1, 0
    return (f'{h} h {m:02d} min' if m else f'{h} h') if lang == 'en' else (f'{h} tim {m:02d} min' if m else f'{h} tim')
def r1(x): return round(x, 1)
def rows(lang):
    f = sv if lang == 'sv' else en
    return ''.join(f'<tr><th scope="row">{m} {"mil" if lang == "sv" else "Swedish miles (" + str(m * 10) + " km)"}</th><td>{f(r1(m * MIL))} kWh</td><td>{f(r1(m * MIL / EFF))} kWh</td><td>{hmv(m * MIL / EFF / KW, lang)}</td></tr>' for m in (5, 10, 20, 30))

T_SV = r"""const DLOC='sv-SE',T={hm:(h,m)=>String(h).padStart(2,'0')+'.'+String(m).padStart(2,'0'),
 area:'Elområde',amount:'Hur mycket ska laddas?',milU:'Mil',kwhL:'kWh till batteriet',kwhH:m=>`Står ofta i bilens app. I beräkningen räcker 20 kWh till ungefär ${m} mil.`,
 milL:'Antal mil',milH:k=>`Vi räknar med ${k} kWh i batteriet per mil. Vintertid och på motorväg går det ofta åt mer.`,
 kwL:'Laddeffekt, kW',kwH:'Ett vanligt uttag ger ungefär 2,3 kW. En laddbox ger ofta 7–11 kW.',plugL:'Bilen ansluts',readyL:'Klar senast',nightL:'Vilken natt?',tonight:'I natt',lastNight:'Förra natten',
 errTime:'Ange en giltig tid.',errRange:(a,b)=>`Ange ett värde mellan ${a} och ${b}.`,
 load:'Hämtar elpriserna…',none:'Elpriserna kunde inte hämtas just nu. Försök igen om en stund.',fix:'Kontrollera uppgifterna ovan.',
 noTomorrow:'Laddningen fortsätter efter midnatt, och morgondagens elpriser publiceras vanligtvis efter kl. 13. Välj Förra natten för att räkna med de senaste kända priserna, eller kom tillbaka efter kl. 13.',
 short:k=>`Laddningen hinner inte bli klar under den valda tiden. Ungefär ${k} kWh hinner laddas, och beräkningen gäller den mängden.`,
 resL:(k,m,w,t)=>`Att ladda ${k} kWh (cirka ${m} mil) med ${w} kW från kl. ${t} kostar cirka`,perMil:v=>`Det blir ungefär ${v} per mil.`,
 autoN:'Morgondagens elpriser är inte publicerade än, så kalkylen visar förra natten. Priserna för i natt kommer vanligtvis efter kl. 13.',
 bestL:e=>`Billigaste sammanhängande laddning som är klar senast kl. ${e}`,at:'start kl.',
 smartL:e=>`Smart laddning under de billigaste kvartarna före kl. ${e}`,
 dateL:(s,e,n)=>`Elpris för ${n}, kl. ${s}–${e}.`,
 incH:'Vad ingår i kostnaden?',incGrid:(g,b)=>`El från elnätet (${b} kWh till batteriet plus laddförluster)`,incSpot:o=>`Förbrukningsvägt spotpris under laddningen, ${o}/kWh`,
 incFee:v=>`Elhandlarens påslag, ${v} öre/kWh`,incNet:v=>`Rörlig överföringsavgift, ${v} öre/kWh`,incTax:v=>`Energiskatt, ${v} öre/kWh`,incVat:'Moms 25 %',incTot:'Summa om du laddar direkt',
 fixed:'Fasta avgifter, som elhandlarens månadsavgift och den fasta nätavgiften, ingår inte. Kostnaden gäller laddning hemma med ditt eget elavtal.',
 save:(t,b,s,p,hb)=>`${hb?`Startar du laddningen kl. ${t} i stället sparar du ungefär <b>${b}</b>. `:''}Med smart laddning sparar du ungefär <b>${s}</b> jämfört med att ladda direkt (ungefär ${p} %). Smart laddning kräver att bilen eller laddboxen kan styras efter elpriset.`,
 saveNo:'Att ladda direkt är redan lika billigt som de billigaste tiderna i det valda fönstret.',
 effH:'Tänk på effektavgiften',effP:'Har ditt elnätsbolag effektavgift kan laddning med hög effekt, samtidigt som annat i huset används, ge en högre effekttopp. Då kan nätavgiften öka. Ladda gärna med lägre effekt eller när annat är avstängt. <a href="/guide-effektavgift">Läs mer om effektavgift</a>.',
 editH:'Ändra påslag, överföringsavgift och energiskatt',editP:(f,n)=>`Om du inte ändrar något räknar vi med ${f} öre/kWh i påslag och ${n} öre/kWh i rörlig överföringsavgift, båda exklusive moms. Dina egna värden hittar du på elräkningen.`,
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 editSave:'Värdena sparas bara i din webbläsare och används även i Räkna på din dag och de andra kalkylatorerna.',
 areaH:k=>`Samma laddning i alla elområden (${k} kWh)`,colDirect:t=>`Direkt från kl. ${t}`,colBest:'Billigaste start',colSmart:'Smart laddning',
 areaN:e=>`Billigaste start och smart laddning gäller laddning som är klar senast kl. ${e}. Smart laddning använder de billigaste kvartarna, även om de inte ligger i följd.`,
 src:t=>`Spotpriser från elprisetjustnu.se (data från ENTSO-E), hämtade kl. ${t}. Priset sätts per kvart dagen innan.`};"""

T_EN = r"""const DLOC='en-GB',T={hm:(h,m)=>String(h).padStart(2,'0')+':'+String(m).padStart(2,'0'),
 area:'Price area',amount:'How much do you want to charge?',milU:'Swedish miles',kwhL:'kWh into the battery',kwhH:m=>`Often shown in the car’s app. In the calculation, 20 kWh is enough for about ${m} Swedish miles (${m*10} km).`,
 milL:'Swedish miles (1 mil = 10 km)',milH:k=>`We assume ${k} kWh into the battery per Swedish mile (10 km). In winter and on motorways, more is often used.`,
 kwL:'Charging power, kW',kwH:'An ordinary socket gives about 2.3 kW. A wallbox often gives 7–11 kW.',plugL:'Car plugged in',readyL:'Ready by',nightL:'Which night?',tonight:'Tonight',lastNight:'Last night',
 errTime:'Enter a valid time.',errRange:(a,b)=>`Enter a value between ${a} and ${b}.`,
 load:'Fetching electricity prices…',none:'The electricity prices could not be fetched right now. Please try again shortly.',fix:'Check the details above.',
 noTomorrow:'The charge continues after midnight, and tomorrow’s electricity prices are usually published after 13:00. Choose Last night to use the latest known prices, or come back after 13:00.',
 short:k=>`The charge cannot be completed in the chosen time. About ${k} kWh can be charged, and the calculation applies to that amount.`,
 resL:(k,m,w,t)=>`Charging ${k} kWh (about ${m} Swedish miles) at ${w} kW from ${t} costs about`,perMil:v=>`That is about ${v} per Swedish mile (10 km).`,
 autoN:'Tomorrow’s electricity prices have not been published yet, so the calculator shows last night. Prices for tonight usually come after 13:00.',
 bestL:e=>`Cheapest continuous charge that is ready by ${e}`,at:'start at',
 smartL:e=>`Smart charging in the cheapest 15-minute periods before ${e}`,
 dateL:(s,e,n)=>`Electricity price for ${n}, ${s}–${e}.`,
 incH:'What is included in the cost?',incGrid:(g,b)=>`Electricity from the grid (${b} kWh into the battery plus charging losses)`,incSpot:o=>`Consumption-weighted spot price during charging, ${o}/kWh`,
 incFee:v=>`Supplier mark-up (påslag), ${v} öre/kWh`,incNet:v=>`Variable transmission fee (överföringsavgift), ${v} öre/kWh`,incTax:v=>`Energy tax (energiskatt), ${v} öre/kWh`,incVat:'VAT 25%',incTot:'Total if you charge straight away',
 fixed:'Fixed fees, such as the supplier’s monthly fee and the fixed grid fee, are not included. The cost applies to charging at home on your own electricity contract.',
 save:(t,b,s,p,hb)=>`${hb?`If you start charging at ${t} instead, you save about <b>${b}</b>. `:''}With smart charging you save about <b>${s}</b> compared with charging straight away (about ${p}%). Smart charging requires a car or wallbox that can be controlled by the electricity price.`,
 saveNo:'Charging straight away is already as cheap as the cheapest times in the chosen window.',
 effH:'Keep the capacity charge in mind',effP:'If your grid company has a capacity charge (effektavgift), charging at high power while other things in the house are running can create a higher peak. Your grid fee may then go up. Charge at lower power or when other appliances are off. <a href="/guide-effektavgift">Read more about capacity charges</a>.',
 editH:'Change mark-up, transmission fee and energy tax',editP:(f,n)=>`Unless you change anything, we use a mark-up of ${f} öre/kWh and a variable transmission fee of ${n} öre/kWh, both excluding VAT. You can find your own figures on your electricity bill.`,
 feeL:'Supplier mark-up, öre/kWh excl. VAT',netL:'Variable transmission fee, öre/kWh excl. VAT',taxL:'Energy tax',taxN:'Standard',taxR:'Reduced',
 editSave:'The values are only saved in your browser and are also used in Calculate your day and the other calculators.',
 areaH:k=>`The same charge in every price area (${k} kWh)`,colDirect:t=>`Straight away from ${t}`,colBest:'Cheapest start',colSmart:'Smart charging',
 areaN:e=>`Cheapest start and smart charging apply to charging that is ready by ${e}. Smart charging uses the cheapest 15-minute periods, even if they are not consecutive.`,
 src:t=>`Spot prices from elprisetjustnu.se (data from ENTSO-E), fetched at ${t}. The price is set for each 15-minute period the day before.`};"""


MAIN_SV = f"""<section class="band"><div class="wrap">
  <h1>Vad kostar det att ladda en elbil?</h1>
  <p class="intro">Här ser du vad det kostar att ladda elbilen hemma med dagens elpris i ditt elområde, vad det blir per mil och hur mycket du sparar på att ladda under nattens billigaste timmar.</p>
  <div id="ecalc" aria-live="polite"><noscript><p class="warn3">Kalkylen behöver JavaScript för att hämta elpriserna. Tabellen nedan visar hur mycket el som går åt.</p></noscript></div>
  <h2 class="h3x">Hur mycket el går åt?</h2>
  <p>En del av elen går förlorad som värme när bilen laddas. Därför tar laddningen mer el från elnätet än det som hamnar i batteriet. Tabellen visar exempel med beräkningsvärdena.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Körsträcka</th><th>Till batteriet</th><th>Från elnätet</th><th>Laddtid vid {sv(KW)} kW</th></tr></thead><tbody>{rows('sv')}</tbody></table></div>
  <p class="note">Beräkningsvärden: {sv(MIL)} kWh i batteriet per mil och att cirka {round(EFF * 100)} % av elen från elnätet hamnar i batteriet. Den verkliga förbrukningen beror på bilmodell, hastighet, temperatur och om bilen förvärms. Bilens app eller färddator visar din egen förbrukning.</p>
  <details class="more"><summary>Så har vi räknat</summary>
   <p>Kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms. Spotpriset gäller för varje kvart.</p>
   <p>El från elnätet = el till batteriet ÷ {sv(EFF)}. Laddtiden = el från elnätet ÷ laddeffekten. Vi räknar med att bilen laddar med jämn effekt hela tiden.</p>
   <p><b>Direkt:</b> laddningen startar när bilen ansluts. <b>Billigaste start:</b> den sammanhängande laddning som kostar minst och är klar i tid. <b>Smart laddning:</b> de billigaste kvartarna mellan anslutning och klar-tid, även om de inte ligger i följd. Det kräver att bilen eller laddboxen kan styras efter elpriset.</p>
   <p>Om du inte fyller i egna värden räknar vi med {sv(V['fee'])} öre/kWh i påslag och {sv(V['net'])} öre/kWh i rörlig överföringsavgift, exklusive moms, {sv(KW)} kW laddeffekt och att bilen ska vara klar kl. {V['ready']:02d}.00. Energiskatten följer <a href="/guide-energiskatt">skattesatsen för året</a>. Det är samma normalvärden som i <a href="/dag">Räkna på din dag</a>.</p></details>
  <div class="box2"><h3>Vill du räkna på hela dagen?</h3><p>Med <a href="/dag">Räkna på din dag</a> lägger du till elbilsladdning tillsammans med uppvärmning, dusch, tvätt och matlagning och ser vad hela dygnet beräknas kosta. Fler kalkylatorer finns på <a href="/kalkylatorer">Kalkylatorer</a>.</p></div>
  <h2 class="h3x">Källor</h2>
  <ul class="src"><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spotpriser per elområde (data från ENTSO-E)</a></li><li><a href="/guide-effektavgift">Din Elvakt – Effektavgift</a></li><li><a href="/guide-energiskatt">Din Elvakt – Energiskatt på el</a></li></ul>
</div></section>
"""
MAIN_EN = f"""<section class="band"><div class="wrap">
  <h1>How much does it cost to charge an electric car?</h1>
  <p class="intro">Here you can see what it costs to charge your electric car at home at today’s electricity price in your price area (elområde), what it comes to per Swedish mile (10 km) and how much you save by charging during the cheapest hours of the night.</p>
  <p class="note">Swedish terms are shown in parentheses to help you recognise them on your electricity bill.</p>
  <div id="ecalc" aria-live="polite"><noscript><p class="warn3">The calculator needs JavaScript to fetch the electricity prices. The table below shows how much electricity is used.</p></noscript></div>
  <h2 class="h3x">How much electricity is used?</h2>
  <p>Some of the electricity is lost as heat when the car charges. That is why charging takes more electricity from the grid than ends up in the battery. The table shows examples using the calculation values.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Distance</th><th>Into the battery</th><th>From the grid</th><th>Charging time at {en(KW)} kW</th></tr></thead><tbody>{rows('en')}</tbody></table></div>
  <p class="note">Calculation values: {en(MIL)} kWh into the battery per Swedish mile (10 km), and about {round(EFF * 100)}% of the electricity from the grid ends up in the battery. Actual consumption depends on the car model, speed, temperature and whether the car is pre-heated. Your car’s app or trip computer shows your own consumption.</p>
  <details class="more"><summary>How we calculate</summary>
   <p>Cost per kWh = (spot price + mark-up + variable transmission fee + energy tax) × 1.25 for VAT. The spot price applies to each 15-minute period.</p>
   <p>Electricity from the grid = electricity into the battery ÷ {en(EFF)}. Charging time = electricity from the grid ÷ charging power. We assume the car charges at a steady power the whole time.</p>
   <p><b>Straight away:</b> charging starts when the car is plugged in. <b>Cheapest start:</b> the continuous charge that costs the least and is ready on time. <b>Smart charging:</b> the cheapest 15-minute periods between plugging in and the ready time, even if they are not consecutive. This requires a car or wallbox that can be controlled by the electricity price.</p>
   <p>Unless you enter your own figures, we use a mark-up of {en(V['fee'])} öre/kWh and a variable transmission fee of {en(V['net'])} öre/kWh, excluding VAT, a charging power of {en(KW)} kW and a ready time of {V['ready']:02d}:00. Energy tax follows <a href="/en/guide-energy-tax">the rate for the year</a>. These are the same typical values as in <a href="/en/my-day">Calculate your day</a>.</p></details>
  <div class="box2"><h3>Want to calculate your whole day?</h3><p>With <a href="/en/my-day">Calculate your day</a> you can add EV charging together with heating, showers, laundry and cooking and see what the whole day is estimated to cost. More calculators are available under <a href="/en/calculators">Calculators</a>.</p></div>
  <h2 class="h3x">Sources</h2>
  <ul class="src"><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spot prices by price area (data from ENTSO-E)</a> <small class="sv-src">(source in Swedish)</small></li><li><a href="/en/guide-capacity-charges">Din Elvakt – Capacity charges</a></li><li><a href="/en/guide-energy-tax">Din Elvakt – Energy tax on electricity</a></li></ul>
</div></section>
"""
APP = open(R + 'tools/elbil_src/app.js', encoding='utf-8').read()
TITLE_SV = 'Vad kostar det att ladda en elbil? – Din Elvakt'
DESC_SV = 'Se vad det kostar att ladda elbilen hemma med dagens elpris i SE1–SE4, vad det blir per mil och hur mycket du sparar på att ladda när elen är billigast.'
TITLE_EN = 'How much does it cost to charge an electric car? – Din Elvakt'
DESC_EN = 'See what it costs to charge an electric car at home at today’s price in SE1–SE4, the cost per 10 km and how much you save by charging when power is cheapest.'
EN_FIX = MAIN_EN.replace('href="/guide-effektavgift"', 'href="/en/guide-capacity-charges"')
T_EN = T_EN.replace('href="/guide-effektavgift"', 'href="/en/guide-capacity-charges"')
write(SV_PATH, EN_PATH, (TITLE_SV, DESC_SV, MAIN_SV, APP, T_SV, ''), (TITLE_EN, DESC_EN, EN_FIX, APP, T_EN, ''))
print('Klart:', SV_PATH, EN_PATH, '| kW', KW, '| verkningsgrad', EFF, '| kWh/mil', MIL)
