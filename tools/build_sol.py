# Bygger Sol- och batterikollen: /sol-och-batterikollen och /en/solar-battery-check från tools/sol_src/.
# Ersätter intressesidan (build_solkollen.py bygger fortfarande tacksidorna).
# Solproduktion: PVGIS via /api/pvgis. Elpriser: data/spot-ar-SEx.json (tools/fetch_spot_year.py).
# Påslag, överföringsavgift och energiskatt hämtas ur tools/dag_src/app.js via calc_page.py.
# Kör efter build_solkollen:  python3 tools/build_sol.py   (PREVIEW=1 ger noindex)
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc_page import R, values, sv, en, write
SV_PATH, EN_PATH = '/sol-och-batterikollen', '/en/solar-battery-check'
V = values('{fee:CFG.fee,net:CFG.net}')
SPOT = json.load(open(R + 'data/spot-ar-SE3.json'))
GT = 'https://www.skatteverket.se/privat/fastigheterochbostad/gronteknik.4.676f4884175c97df4192870.html'
MP = 'https://www.skatteverket.se/privat/fastigheterbostad/mikroproduktionavfornybarel.4.12815e4f14a62bc048f41a7.html'
BAT = 'https://www.skatteverket.se/download/18.7da1d2e118be03f8e4f94db/1707125709661/utredning-av-skattereduktionen-for-installation-av-gron-teknik%20240205.pdf'
PVG = 'https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en'
PVA = 'https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/getting-started-pvgis/api-non-interactive-service_en'
EPJ = 'https://www.elprisetjustnu.se/'

T_SV = r"""const DLOC='sv-SE',T={pct:v=>v+' %',dec:v=>String(v).replace('.',','),ex:v=>`t.ex. ${v}`,choose:'Välj…',range:(a,b)=>`${a}–${b}`,
 h1:'1. Huset och elen',h2:'2. Solcellerna',h3:'3. Batteri',h4:'4. Pris från offerten (frivilligt)',h4H:'Fyll i priset om du vill se återbetalningstiden. Utan pris visas produktion och besparing.',
 ortL:'Närmaste ort',ortH:'Används bara för att räkna solinstrålningen. Du anger ingen adress.',area:'Elområde',areaH:'Elområdet styr vilka elpriser som används. <a href="/guide-elomraden">Vilket elområde bor jag i?</a>',
 useL:'Elförbrukning per år, kWh',useH:'Står på elräkningen eller på nätägarens sidor.',
 heatL:'Hur stor del av elen går till uppvärmning och varmvatten?',heat:{no:'Ingen, huset värms inte med el',half:'Ungefär hälften',two:'Ungefär två tredjedelar',dk:'Vet inte'},
 heatH:'Uppvärmning används mest på vintern när solcellerna ger minst. Svarar du ”Vet inte” räknar vi med ett spann.',
 kwpL:'Anläggningens storlek, kWp',kwpH:'Står i offerten. kWp är panelernas sammanlagda toppeffekt.',
 dirL:'Takets riktning',dirs:{s:'Söder',se:'Sydost',sw:'Sydväst',e:'Öster',w:'Väster',ew:'Öster och väster (paneler på båda takhalvorna)',ne:'Nordost',nw:'Nordväst',n:'Norr'},dirH:'Åt vilket håll panelerna är vända.',
 angL:'Taklutning, grader',angH:'Platt tak är 0 grader.',
 panS:'Vet du antalet paneler i stället?',panL:'Antal paneler',panwL:'Effekt per panel, W',panwH:'Står i offerten eller panelens datablad.',panR:v=>`Det blir ${v} kWp. Det värdet används i stället för storleken ovan.`,
 batL:'Ska kalkylen ta med ett batteri?',batNo:'Nej, bara solceller',batYes:'Ja, jämför med batteri',
 bcapL:'Användbar kapacitet, kWh',bcapH:'Står i offerten eller batteriets datablad.',bpowL:'Största effekt, kW',bpowH:'Hur snabbt batteriet kan laddas och ladda ur.',
 beffL:'Verkningsgrad tur och retur, %',beffH:'Står i databladet, ofta som ”round-trip efficiency”.',
 psolL:'Pris för solcellerna, kr',psolH:'Totalpriset inklusive moms.',pbatL:'Pris för batteriet, kr',pbatH:'Om batteriet har ett eget pris i offerten.',
 pmodeL:'Priset i offerten är',pBefore:'Före avdrag för grön teknik',pAfter:'Efter avdrag för grön teknik',
 ownL:'Antal ägare som kan få avdraget',ownH:'Avdraget är högst 50 000 kr per person och år.',
 editH:'Ändra elpriser och ersättning för såld el',editP:(f,n)=>`Om du inte ändrar något räknar vi med ${f} öre/kWh i påslag och ${n} öre/kWh i rörlig överföringsavgift, båda exklusive moms. Dina egna värden hittar du på elräkningen.`,
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 nnL:'Ersättning från nätägaren för såld el, öre/kWh',nnH:'Kallas ofta nätnytta. Lämnar du fältet tomt räknar vi med 0.',sdL:'Avdrag från elhandlaren för såld el, öre/kWh',sdH:'Vissa elhandlare drar av en avgift per såld kWh. Tomt räknas som 0.',
 editSave:'Påslag, överföringsavgift och energiskatt sparas bara i din webbläsare och används även i de andra kalkylatorerna.',
 errNeed:'Fyll i ett värde.',errPick:'Gör ett val.',errRange:(a,b)=>`Ange ett värde mellan ${a} och ${b}.`,
 fix:'Fyll i ort, elförbrukning, uppvärmning, storlek, riktning och lutning för att se resultatet.',
 load:'Hämtar solinstrålning från PVGIS och elpriser…',noPv:'Soldata kunde inte hämtas från PVGIS just nu, så vi kan inte räkna ut produktionen. Det beror oftast på att tjänsten är tillfälligt överbelastad. Dina uppgifter finns kvar. Försök igen om en stund.',noSpot:'Elpriserna kunde inte hämtas just nu. Dina uppgifter finns kvar. Försök igen om en stund.',
 resH:'Resultat för solceller',resHB:'Resultat för solceller med batteri',
 kProd:'Produktion per år',kProdR:(a,b)=>`Vanligt spann ${a}–${b} kWh beroende på vädret`,
 kSelf:'Används i huset',kSelfR:(a,b,r)=>`${a} kWh används själv och ${b} kWh säljs. Spann ${r}.`,
 kSave:'Besparing per år',kSaveR:r=>`Spann ${r}`,kPay:'Återbetalningstid',kPayR:(r,i)=>`Spann ${r} år. Investering ${i}.`,kPayNeed:'Fyll i priset från offerten.',
 years:v=>`${v} år`,payNo:'mer än 40 år',
 cmpH:'Jämförelse',cmpC:'Per år',cNone:'Inga solceller',cSol:'Solceller',cBat:'Solceller och batteri',
 rProd:'Solelproduktion',rSelf:'Solel som används i huset',rExp:'Såld el',rImp:'Köpt el',rCost:'Kostnad för köpt el',rInc:'Intäkt för såld el',rNet:'Elkostnad efter intäkt',rSave:'Besparing',rInv:'Investering efter avdrag',rPay:'Återbetalningstid',
 cmpN:u=>`Räknat på ${u} kWh per år. Kostnaden gäller de rörliga delarna: spotpris, påslag, rörlig överföringsavgift, energiskatt och moms. Fasta avgifter ändras inte av solcellerna och ingår inte. Siffrorna är avrundade.`,
 dedN:(d,o)=>`Avdraget för grön teknik är beräknat till ${d} (${o===2?'två ägare':'en ägare'}). Det förutsätter att ni betalar tillräckligt med skatt och inte redan har använt avdraget samma år.`,
 batH:'Är batteriet värt merkostnaden?',bExtraInv:'Batteriet kostar extra',bAfterDed:'efter avdrag för grön teknik',bNeedPrice:'Fyll i batteriets pris från offerten.',
 bExtraSave:'Batteriet sparar extra per år',bOfTotal:(t,r)=>`av totalt ${t} per år för solceller och batteri. Spann ${r}.`,
 bPay:'Batteriets egen återbetalningstid',bPayR:r=>`Spann ${r} år, räknat på batteriets extra kostnad och extra besparing.`,bSolPay:p=>`Bara solceller: ${p}.`,
 batP:k=>`Batteriet gör att ytterligare ${k} kWh solel används i huset i stället för att säljas. Jämför batteriets återbetalningstid med garantitiden i offerten.`,
 capHit:c=>`Avdraget når taket ${c}. Därför får batteriet mindre avdrag än 50 % i den här offerten.`,
 batN:'Kalkylen räknar bara med att batteriet lagrar egen solel. Avdraget för grön teknik gäller batterier som i stort sett bara lagrar egenproducerad el, så intäkter från till exempel stödtjänster ingår inte.',
 retry:'Försök igen',fbQ:'Hjälpte kalkylen dig att bedöma din offert?',fbYes:'Ja',fbPart:'Delvis',fbNo:'Nej',fbThanks:'Tack för ditt svar!',
 mon:['jan','feb','mar','apr','maj','jun','jul','aug','sep','okt','nov','dec'],chartAlt:'Diagram över elförbrukning, solel som används i huset och solelproduktion per månad.',chL:'Förbrukning',chS:'Varav solel i huset',chP:'Solelproduktion',
 howS:'Så har vi räknat',
 how:(y,a,b,f,n,t)=>`<p>Solelproduktionen hämtas från PVGIS, EU-kommissionens verktyg för solel, för orten, takets riktning och lutning. Vi räknar med PVGIS standardvärde för systemförluster, 14 %. Årsproduktionen är medelvärdet för många år, och spannet visar den vanliga variationen mellan år. Fördelningen över årets timmar följer vädret ${y}.</p>
 <p>Förbrukningen fördelas på årets timmar. Hushållselen följer en förenklad dygnsprofil med mindre el på natten och mer på morgonen och kvällen, och lite mer på vintern. Uppvärmning och varmvatten fördelas efter hur kallt det är ute samma timme. Det är Din Elvakts förenklade antagande, och verklig förbrukning kan se annorlunda ut.</p>
 <p>Varje timme används solelen först i huset. Med batteri laddas överskottet in i batteriet, och batteriet används när solelen inte räcker. Det som blir över säljs. Batteriet laddas aldrig med köpt el i kalkylen.</p>
 <p>Köpt el kostar (spotpris + ${f} öre påslag + ${n} öre överföringsavgift + ${t} öre energiskatt) × 1,25 i moms. Såld el ger spotpriset plus eventuell ersättning från nätägaren, minus eventuellt avdrag från elhandlaren, utan moms. Sedan 1 januari 2026 finns ingen skattereduktion för såld el. Vi använder spotpriserna timme för timme ${a}–${b}. Framtida priser kan bli både högre och lägre.</p>
 <p>Avdraget för grön teknik är 15 % för solceller och 50 % för batteri. Vid ett fast totalpris räknas 97 % av priset som arbete och material. Avdraget är högst 50 000 kr per person och år.</p>
 <p>Återbetalningstiden är investeringen efter avdrag delat med besparingen per år. Den tar inte hänsyn till att panelerna och batteriet blir sämre med åren, till underhåll eller till ränta.</p>`,
 src:(y,a,b)=>`Solinstrålning och temperatur från PVGIS (EU-kommissionen, väderåret ${y}). Spotpriser ${a}–${b} från elprisetjustnu.se (data från ENTSO-E).`};"""

T_EN = r"""const DLOC='en-GB',T={pct:v=>v+'%',dec:v=>String(v),ex:v=>`e.g. ${v}`,choose:'Choose…',range:(a,b)=>`${a}–${b}`,
 h1:'1. The house and its electricity',h2:'2. The solar panels',h3:'3. Battery',h4:'4. Price from the quote (optional)',h4H:'Enter the price if you want to see the payback time. Without a price, production and savings are shown.',
 ortL:'Nearest town',ortH:'Only used to calculate solar irradiation. You do not give an address.',area:'Price area',areaH:'The price area (elområde) decides which electricity prices are used. <a href="/en/guide-price-areas">Which price area do I live in?</a>',
 useL:'Electricity use per year, kWh',useH:'Shown on your electricity bill or on your grid operator’s pages.',
 heatL:'How much of the electricity goes to heating and hot water?',heat:{no:'None, the house is not heated with electricity',half:'About half',two:'About two thirds',dk:'Don’t know'},
 heatH:'Heating is mostly used in winter, when the solar panels produce least. If you answer “Don’t know”, we calculate a range.',
 kwpL:'System size, kWp',kwpH:'Shown in the quote. kWp is the panels’ combined peak power.',
 dirL:'Roof direction',dirs:{s:'South',se:'South-east',sw:'South-west',e:'East',w:'West',ew:'East and west (panels on both sides of the roof)',ne:'North-east',nw:'North-west',n:'North'},dirH:'Which way the panels face.',
 angL:'Roof pitch, degrees',angH:'A flat roof is 0 degrees.',
 panS:'Do you know the number of panels instead?',panL:'Number of panels',panwL:'Power per panel, W',panwH:'Shown in the quote or the panel’s data sheet.',panR:v=>`That makes ${v} kWp. This value is used instead of the size above.`,
 batL:'Should the calculator include a battery?',batNo:'No, solar panels only',batYes:'Yes, compare with a battery',
 bcapL:'Usable capacity, kWh',bcapH:'Shown in the quote or the battery’s data sheet.',bpowL:'Maximum power, kW',bpowH:'How fast the battery can charge and discharge.',
 beffL:'Round-trip efficiency, %',beffH:'Shown in the data sheet, often as “round-trip efficiency”.',
 psolL:'Price of the solar panels, SEK',psolH:'The total price including VAT.',pbatL:'Price of the battery, SEK',pbatH:'If the battery has its own price in the quote.',
 pmodeL:'The price in the quote is',pBefore:'Before the green technology deduction',pAfter:'After the green technology deduction',
 ownL:'Number of owners who can get the deduction',ownH:'The deduction is at most SEK 50,000 per person and year.',
 editH:'Change electricity prices and payment for sold electricity',editP:(f,n)=>`Unless you change anything, we use a mark-up of ${f} öre/kWh and a variable transmission fee of ${n} öre/kWh, both excluding VAT. You can find your own figures on your electricity bill.`,
 feeL:'Supplier mark-up, öre/kWh excl. VAT',netL:'Variable transmission fee, öre/kWh excl. VAT',taxL:'Energy tax',taxN:'Standard',taxR:'Reduced',
 nnL:'Payment from the grid operator for sold electricity, öre/kWh',nnH:'Often called nätnytta. If you leave the field empty, we use 0.',sdL:'Deduction by the supplier for sold electricity, öre/kWh',sdH:'Some suppliers deduct a fee per kWh sold. Empty counts as 0.',
 editSave:'The mark-up, transmission fee and energy tax are only saved in your browser and are also used in the other calculators.',
 errNeed:'Enter a value.',errPick:'Make a choice.',errRange:(a,b)=>`Enter a value between ${a} and ${b}.`,
 fix:'Enter town, electricity use, heating, size, direction and pitch to see the result.',
 load:'Fetching solar irradiation from PVGIS and electricity prices…',noPv:'Solar data could not be fetched from PVGIS right now, so we cannot calculate the production. This is usually because the service is temporarily overloaded. Your details are kept. Please try again shortly.',noSpot:'The electricity prices could not be fetched right now. Your details are kept. Please try again shortly.',
 resH:'Result for solar panels',resHB:'Result for solar panels with a battery',
 kProd:'Production per year',kProdR:(a,b)=>`Typical range ${a}–${b} kWh depending on the weather`,
 kSelf:'Used in the house',kSelfR:(a,b,r)=>`${a} kWh is used yourself and ${b} kWh is sold. Range ${r}.`,
 kSave:'Savings per year',kSaveR:r=>`Range ${r}`,kPay:'Payback time',kPayR:(r,i)=>`Range ${r} years. Investment ${i}.`,kPayNeed:'Enter the price from the quote.',
 years:v=>`${v} years`,payNo:'more than 40 years',
 cmpH:'Comparison',cmpC:'Per year',cNone:'No solar panels',cSol:'Solar panels',cBat:'Solar panels and battery',
 rProd:'Solar production',rSelf:'Solar power used in the house',rExp:'Electricity sold',rImp:'Electricity bought',rCost:'Cost of electricity bought',rInc:'Income from electricity sold',rNet:'Electricity cost after income',rSave:'Savings',rInv:'Investment after deduction',rPay:'Payback time',
 cmpN:u=>`Based on ${u} kWh per year. The cost covers the variable parts: spot price, mark-up, variable transmission fee, energy tax and VAT. Fixed fees are not changed by solar panels and are not included. The figures are rounded.`,
 dedN:(d,o)=>`The green technology deduction is calculated at ${d} (${o===2?'two owners':'one owner'}). This assumes you pay enough tax and have not already used the deduction in the same year.`,
 batH:'Is the battery worth the extra cost?',bExtraInv:'The battery costs extra',bAfterDed:'after the green technology deduction',bNeedPrice:'Enter the battery price from the quote.',
 bExtraSave:'The battery saves extra per year',bOfTotal:(t,r)=>`out of ${t} per year in total for solar panels and battery. Range ${r}.`,
 bPay:'The battery’s own payback time',bPayR:r=>`Range ${r} years, based on the battery’s extra cost and extra savings.`,bSolPay:p=>`Solar panels only: ${p}.`,
 batP:k=>`The battery means a further ${k} kWh of solar power is used in the house instead of being sold. Compare the battery’s payback time with the warranty period in the quote.`,
 capHit:c=>`The deduction reaches the cap of ${c}. That is why the battery gets less than 50% deduction in this quote.`,
 batN:'The calculator only assumes the battery stores your own solar power. The green technology deduction applies to batteries that essentially only store self-produced electricity, so income from, for example, grid support services (stödtjänster) is not included.',
 retry:'Try again',fbQ:'Did the calculator help you assess your quote?',fbYes:'Yes',fbPart:'Partly',fbNo:'No',fbThanks:'Thanks for your answer!',
 mon:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],chartAlt:'Chart of electricity use, solar power used in the house and solar production per month.',chL:'Electricity use',chS:'Of which solar in the house',chP:'Solar production',
 howS:'How we calculate',
 how:(y,a,b,f,n,t)=>`<p>Solar production is fetched from PVGIS, the European Commission’s solar power tool, for the town, roof direction and pitch. We use the PVGIS default value for system losses, 14%. The annual production is the average over many years, and the range shows the usual variation between years. The distribution over the hours of the year follows the weather in ${y}.</p>
 <p>Electricity use is spread over the hours of the year. Household electricity follows a simplified daily profile, with less electricity at night, more in the morning and evening, and a little more in winter. Heating and hot water are spread according to how cold it is outside in the same hour. This is Din Elvakt’s simplified assumption, and real use can look different.</p>
 <p>Each hour, solar power is first used in the house. With a battery, the surplus charges the battery, and the battery is used when solar power is not enough. Whatever is left is sold. In the calculator, the battery is never charged with bought electricity.</p>
 <p>Bought electricity costs (spot price + ${f} öre mark-up + ${n} öre transmission fee + ${t} öre energy tax) × 1.25 for VAT. Sold electricity earns the spot price plus any payment from the grid operator, minus any deduction by the supplier, without VAT. Since 1 January 2026 there is no tax reduction for sold electricity. We use the spot prices hour by hour from ${a} to ${b}. Future prices can be both higher and lower.</p>
 <p>The green technology deduction is 15% for solar panels and 50% for a battery. With a fixed total price, 97% of the price counts as labour and materials. The deduction is at most SEK 50,000 per person and year.</p>
 <p>The payback time is the investment after the deduction divided by the savings per year. It does not take into account that panels and batteries degrade over time, maintenance or interest.</p>`,
 src:(y,a,b)=>`Solar irradiation and temperature from PVGIS (European Commission, weather year ${y}). Spot prices ${a} to ${b} from elprisetjustnu.se (data from ENTSO-E).`};"""

ASK_SV = ['Vilken årsproduktion räknar ni med, och vilket verktyg har ni använt?',
          'Hur stor del av solelen räknar ni med att vi använder själva, och vad bygger det på?',
          'Vilka elpriser har ni räknat med för köpt och såld el?',
          'Är priset före eller efter avdraget för grön teknik, och vem ansöker om avdraget?',
          'Vad ingår i priset, till exempel ställning, elarbete och anmälan till nätägaren?',
          'Vilka garantier gäller för paneler, växelriktare, batteri och arbetet?',
          'Hur påverkas produktionen av skugga på taket, och behövs optimerare?',
          'Behövs bygglov eller anmälan till kommunen för vårt hus?',
          'För batteriet: vilken användbar kapacitet, effekt och verkningsgrad har det, och hur länge gäller garantin?']
ASK_EN = ['What annual production do you expect, and which tool did you use?',
          'How much of the solar power do you expect us to use ourselves, and what is that based on?',
          'Which electricity prices did you use for bought and sold electricity?',
          'Is the price before or after the green technology deduction, and who applies for the deduction?',
          'What is included in the price, for example scaffolding, electrical work and notifying the grid operator?',
          'What warranties apply to the panels, inverter, battery and the work?',
          'How is production affected by shade on the roof, and are optimisers needed?',
          'Is planning permission or a notification to the municipality needed for our house?',
          'For the battery: what usable capacity, power and efficiency does it have, and how long is the warranty?']

def main(lang):
    s = lang == 'sv'
    li = ''.join(f'<li>{x}</li>' for x in (ASK_SV if s else ASK_EN))
    if s: return f"""<section class="band"><div class="wrap">
  <h1>Sol- och batterikollen <small class="beta">Beta</small></h1>
  <p class="intro">Räkna på solceller och batteri innan du bestämmer dig. Fyll i uppgifter om huset och offerten och se ungefär hur mycket el panelerna ger, hur mycket du använder själv, vad du kan spara och hur lång återbetalningstiden blir. Kalkylen är oberoende och inte kopplad till någon installatör.</p>
  <div id="scalc"><noscript><p class="warn3">Kalkylen behöver JavaScript.</p></noscript></div>
  <h2 class="h3x">Bra att veta</h2>
  <ul class="src"><li>Sedan 1 januari 2026 ger såld el ingen skattereduktion. Därför är solel som du använder själv värd mer än solel som du säljer.</li>
   <li>Avdraget för grön teknik är 15 % för solceller och 50 % för batteri, högst 50 000 kr per person och år. Installationsföretaget drar av beloppet på fakturan.</li>
   <li>Resultatet är en uppskattning. Väder, elpriser och er förbrukning varierar, och offertens egen beräkning kan bygga på andra antaganden.</li></ul>
  <h2 class="h3x">Frågor att ställa till installatören</h2>
  <ul class="src">{li}</ul>
  <h2 class="h3x">Källor</h2>
  <ul class="src"><li><a href="{GT}" rel="noopener" target="_blank">Skatteverket – Så fungerar skattereduktion för grön teknik</a></li><li><a href="{MP}" rel="noopener" target="_blank">Skatteverket – Mikroproduktion av förnybar el, privatbostad</a></li><li><a href="{BAT}" rel="noopener" target="_blank">Skatteverket – Promemoria om skattereduktionen för grön teknik, bland annat batterier (2024)</a></li><li><a href="{PVG}" rel="noopener" target="_blank">EU-kommissionen (JRC) – PVGIS</a></li><li><a href="{EPJ}" rel="noopener" target="_blank">elprisetjustnu.se – spotpriser (data från ENTSO-E)</a></li></ul>
  <p class="note">Din Elvakt säljer inte solceller eller batterier och får ingen provision från installatörer. <a href="/om">Läs mer om Din Elvakt.</a></p>
</div></section>
"""
    return f"""<section class="band"><div class="wrap">
  <h1>Solar and battery check <small class="beta">Beta</small></h1>
  <p class="intro">Work out solar panels and a battery before you decide. Enter details about the house and the quote and see roughly how much electricity the panels produce, how much you use yourself, what you could save and how long the payback time is. The calculator is independent and not linked to any installer.</p>
  <p class="note">Swedish terms are shown in parentheses to help you recognise them in quotes and on your electricity bill.</p>
  <div id="scalc"><noscript><p class="warn3">The calculator needs JavaScript.</p></noscript></div>
  <h2 class="h3x">Good to know</h2>
  <ul class="src"><li>Since 1 January 2026, sold electricity gives no tax reduction. That is why solar power you use yourself is worth more than solar power you sell.</li>
   <li>The green technology deduction (skattereduktion för grön teknik) is 15% for solar panels and 50% for a battery, at most SEK 50,000 per person and year. The installer deducts the amount on the invoice.</li>
   <li>The result is an estimate. Weather, electricity prices and your consumption vary, and the quote’s own calculation may be based on other assumptions.</li></ul>
  <h2 class="h3x">Questions to ask the installer</h2>
  <ul class="src">{li}</ul>
  <h2 class="h3x">Sources</h2>
  <ul class="src"><li><a href="{GT}" rel="noopener" target="_blank">Swedish Tax Agency (Skatteverket) – How the green technology deduction works (in Swedish)</a></li><li><a href="{MP}" rel="noopener" target="_blank">Swedish Tax Agency – Microproduction of renewable electricity, private homes (in Swedish)</a></li><li><a href="{BAT}" rel="noopener" target="_blank">Swedish Tax Agency – Memo on the green technology deduction, including batteries (2024, in Swedish)</a></li><li><a href="{PVG}" rel="noopener" target="_blank">European Commission (JRC) – PVGIS</a></li><li><a href="{EPJ}" rel="noopener" target="_blank">elprisetjustnu.se – spot prices (data from ENTSO-E)</a></li></ul>
  <p class="note">Din Elvakt does not sell solar panels or batteries and receives no commission from installers. <a href="/en/about">Read more about Din Elvakt.</a></p>
</div></section>
"""

APP = open(R + 'tools/sol_src/app.js', encoding='utf-8').read()
CSS = ('.beta{display:inline-block;margin-left:8px;padding:3px 10px;border-radius:999px;font-size:14px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;vertical-align:8px;background:color-mix(in srgb,#0f7a55 16%,transparent);color:light-dark(#075c3d,#2fd38a)}'
       '#scalc input[type=text]{font:16px Archivo,sans-serif;width:100%;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink)}'
       '#scalc .fgrid .full{grid-column:1/-1}#scalc select{width:100%}#scalc details.more{margin:14px 0}'
       '.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:8px 0 18px}'
       '.kpi{display:flex;flex-direction:column;gap:4px;padding:16px 18px;border-radius:14px;background:#0f3b2c;color:#fff}'
       '.kpi .lbl{font-size:14px;color:#cfe3d8}.kpi .v{font-size:28px;font-weight:800;line-height:1.15}.kpi .sm{font-size:13.5px;color:#cfe3d8}'
       '.batv{margin:4px 0 22px;padding:18px 20px;border-radius:14px;border:2px solid #0f7a55;background:var(--panel)}.batv h3{margin:0 0 12px}.batv p{margin:10px 0 0}'
       '.bgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}.bgrid>div{display:flex;flex-direction:column;gap:4px;padding:12px 14px;border-radius:12px;background:color-mix(in srgb,#0f7a55 10%,var(--bg))}'
       '.bgrid .lbl{font-size:14px;color:var(--mute)}.bgrid .v{font-size:24px;font-weight:800;line-height:1.15}.bgrid .sm{font-size:13.5px;color:var(--mute)}'
       '.fb{margin:26px 0 8px;padding:16px 18px;border:1px solid var(--line);border-radius:12px;background:var(--panel)}.fb p{margin:0 0 10px}'
       '.warn3 .retry{margin-top:10px;min-height:44px;padding:0 18px;border-radius:10px;border:0;background:#0f7a55;color:#fff;font:inherit;font-weight:700;cursor:pointer}'
       '.solch{margin:22px 0 8px;max-width:760px}.solch svg{width:100%;height:auto;display:block}.solch text{font-size:13px;fill:var(--mute)}'
       '.solch .cL{fill:color-mix(in srgb,var(--mute) 35%,transparent)}.solch .cS{fill:#0f7a55}.solch .cP{fill:#e8a317}'
       '.solch figcaption{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;color:var(--mute);margin-top:6px}.solch i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}'
       '.solch i.cL{background:color-mix(in srgb,var(--mute) 35%,transparent)}.solch i.cS{background:#0f7a55}.solch i.cP{background:#e8a317}')
TITLE_SV = 'Sol- och batterikollen – räkna på solceller och batteri – Din Elvakt'
DESC_SV = 'Oberoende kalkyl för solceller och batteri: årsproduktion från PVGIS, egen användning och såld el med verkliga timpriser, besparing och återbetalningstid efter avdrag för grön teknik.'
TITLE_EN = 'Solar and battery check – calculate solar panels and a battery – Din Elvakt'
DESC_EN = 'Independent calculator for solar panels and batteries in Sweden: annual production from PVGIS, self-use and sold electricity at real hourly prices, savings and payback after the green technology deduction.'
write(SV_PATH, EN_PATH, (TITLE_SV, DESC_SV, main('sv'), APP, T_SV, CSS), (TITLE_EN, DESC_EN, main('en'), APP, T_EN, CSS))
for p in (SV_PATH, EN_PATH):  # markera Sol och batteri i menyn i stället för Kalkylatorer
    f = R + p.strip('/') + '.html'; s = open(f, encoding='utf-8').read()
    k = '/kalkylatorer' if p == SV_PATH else '/en/calculators'
    assert s.count(f'href="{k}" aria-current="page"') == 1 and s.count(f'<a href="{p}"><svg') == 1
    s = s.replace(f'href="{k}" aria-current="page"', f'href="{k}"').replace(f'<a href="{p}"><svg', f'<a href="{p}" aria-current="page"><svg')
    open(f, 'w', encoding='utf-8').write(s)
if os.environ.get('PREVIEW') == '1':
    for p in (SV_PATH, EN_PATH):
        f = R + p.strip('/') + '.html'; s = open(f, encoding='utf-8').read()
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
        assert s.count('content="noindex"') == 1; open(f, 'w', encoding='utf-8').write(s)
print('Klart:', SV_PATH, EN_PATH, '| spotpriser', SPOT['from'], '–', SPOT['to'])
