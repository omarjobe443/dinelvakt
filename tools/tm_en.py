# Översättningsminne: svensk textbit -> engelsk textbit (guider, nyheter, Elprisnytt).
# Nyckeln måste vara exakt den svenska texten i den genererade sidan (inklusive inline-taggar).
# Saknas en bit stoppar tools/make_en.py och listar den.
P = []
def t(sv, en): P.append((sv, en))

# ---------- Gemensamt ----------
t('''<b>Källor</b>''', '''<b>Sources</b>''')
t('''<b>Kort svar</b>''', '''<b>Short answer</b>''')
t('''Senast uppdaterad 3 december 2026''', '''Last updated 3 December 2026''')
t('''Din Elvakt är en oberoende tjänst. Uppgifterna kontrolleras mot källorna ovan men kan ändras – kontrollera alltid villkoren hos ditt elbolag och elnätsbolag.''',
  '''Din Elvakt is an independent service. The information is checked against the sources above but may change – always check the terms with your electricity supplier and grid company.''')
t('''Nyheten bygger på uppgifterna i källorna ovan, återgivna med egna ord. Kontrollera alltid aktuella villkor hos myndigheter och ditt elbolag.''',
  '''This news item is based on the sources above (in Swedish), summarised in our own words. Always check the current terms with the authorities and your electricity company.''')
t('''<a class="btn" href="/idag">Dagens elpris</a>''', '''<a class="btn" href="/idag">Today's electricity price</a>''')
t('''<a class="btn" href="/avtal">Jämför avtal</a>''', '''<a class="btn" href="/avtal">Compare contracts</a>''')
t('''<a class="btn" href="/avtal">Kolla mitt avtal</a>''', '''<a class="btn" href="/avtal">Check my contract</a>''')
t('''<a class="btn" href="/idag">Till dagens priser</a>''', '''<a class="btn" href="/idag">See today's prices</a>''')
t('''<a class="btn" href="/guide-hogkostnadsskydd">Till guiden</a>''', '''<a class="btn" href="/guide-hogkostnadsskydd">Go to the guide</a>''')
t('''SE1''', '''SE1'''); t('''SE2''', '''SE2'''); t('''SE3''', '''SE3'''); t('''SE4''', '''SE4''')
t('''Ellevio''', '''Ellevio''')

# ---------- Energiguide (översikt) ----------
t('''Energiguiden från Din Elvakt: elräkningen, elavtal, effektavgift och högkostnadsskydd enkelt förklarat.''',
  '''The Din Elvakt energy guide: the Swedish electricity bill, contract types, capacity charges and the 2026 price support explained in plain English.''')
t('''Energiguide – Din Elvakt''', '''Energy guide – Din Elvakt''')
t('''Energiguide''', '''Energy guide''')
t('''Allt om el och elräkningen – enkelt förklarat, faktakollat och uppdaterat för vintern 2026.''',
  '''Everything about electricity and your bill in Sweden – explained simply, fact-checked and updated for winter 2026.''')
t('''<a class="feat-main" href="/guide-varfor-dyr-el"><small>Mest läst · Aktuellt</small>''', '''<a class="feat-main" href="/guide-varfor-dyr-el"><small>Most read · Current</small>''')
t('''Varför är elen så dyr just nu?''', '''Why is electricity so expensive right now?''')
t('''Budtrappan, kylan, vinden och kärnkraften – därför hoppar priset, och läget i december.''',
  '''The merit order, cold, wind and nuclear power – why the price jumps, and the situation in December.''')
t('''<em>Läs guiden →</em></a>''', '''<em>Read the guide →</em></a>''')
t('''<a href="/guide-hogkostnadsskydd"><small>Aktuellt</small><b>Högkostnadsskyddet för el 2026</b><span>Får du pengar tillbaka i december? Live-mätare för ditt elområde.</span></a><a href="/guide-elrakningen"><small>Börja här</small><b>Så läser du din elräkning</b><span>Två fakturor, tio rader – vart varje krona går och vad du kan påverka.</span></a><a href="/guide-elavtal"><small>Välja avtal</small><b>Kvartspris, rörligt eller fast?</b><span>De fyra elavtalen jämförda – och tre frågor som avgör vilket du ska välja.</span></a><a href="/guide-effektavgift"><small>Elnät</small><b>Effektavgift – vad gäller nu?</b><span>Kravet slopades 2026. Så ser det ut hos Ellevio, E.ON, Vattenfall och andra.</span></a>''',
  '''<a href="/guide-hogkostnadsskydd"><small>Current</small><b>Sweden's 2026 electricity price support</b><span>Will you get money back in December? Live meter for your price area.</span></a><a href="/guide-elrakningen"><small>Start here</small><b>How to read your electricity bill</b><span>Two bills, ten lines – where every krona goes and what you can influence.</span></a><a href="/guide-elavtal"><small>Choosing a contract</small><b>15-minute, variable or fixed price?</b><span>The four contract types compared – and three questions that decide which one to choose.</span></a><a href="/guide-effektavgift"><small>The grid</small><b>Capacity charges – what applies now?</b><span>The requirement was dropped in 2026. Here is the situation at Ellevio, E.ON, Vattenfall and others.</span></a>''')
t('''Snabba svar''', '''Quick answers''')
t('''Fråga''', '''Question'''); t('''Svar''', '''Answer''')
t('''Hur hög är energiskatten?''', '''How high is the energy tax?''')
t('''36,0 öre/kWh under 2026, 45 öre med moms.''', '''36.0 öre/kWh in 2026, 45 öre including VAT.''')
t('''När släpps morgondagens elpris?''', '''When is tomorrow's price published?''')
t('''Runt kl 13 dagen innan. <a href="/idag">Se dem här</a>.''', '''Around 13:00 the day before. <a href="/idag">See them here</a>.''')
t('''Kan jag byta elnätsbolag?''', '''Can I switch grid company?''')
t('''Nej, det beror på var du bor. Elhandelsbolaget kan du byta, men kolla först uppsägningstid, bindningstid och eventuell brytavgift.''', '''No, it depends on where you live. You can choose another electricity supplier, but first check your notice period, fixed term and any termination fee.''')
t('''Bryts elen när jag byter elavtal?''', '''Is the power cut off when I switch contract?''')
t('''Nej. Ett vanligt byte av elhandelsföretag avbryter inte elleveransen. Det nya företaget anmäler bytet, men kontrollera om du själv behöver säga upp ditt nuvarande avtal.''', '''No. A normal change of electricity supplier does not interrupt your electricity supply. The new supplier registers the change, but check whether you need to cancel your current contract yourself.''')

# ---------- Effektavgift ----------
t('''Effektavgiften förklarad: vad den är, vilka elnätsbolag som har den hösten 2026 och hur du håller nere dina effekttoppar.''',
  '''Capacity charges (effektavgift) explained: what they are, which Swedish grid companies have them in autumn 2026 and how to keep your peaks down.''')
t('''Effektavgift – vad gäller nu? – Din Elvakt''', '''Capacity charges – what applies now? – Din Elvakt''')
t('''<a href="/guide">Energiguide</a> / Effektavgift''', '''<a href="/guide">Energy guide</a> / Capacity charges''')
t('''Effektavgift – vad gäller nu?''', '''Capacity charges – what applies now?''')
t('''Kravet på effektavgift slopades 2026, och flera stora nätbolag har pausat eller tagit bort den. Men alla har inte gjort det. Så här vet du vad som gäller för dig.''',
  '''The requirement for capacity charges was dropped in 2026, and several large grid companies have paused or removed them. But not all of them. Here is how to find out what applies to you.''')
t('''Effektavgift betalar du för dina <b>högsta förbrukningstoppar</b>, inte för hur mycket el du använder.''',
  '''A capacity charge (effektavgift) is paid for your <b>highest consumption peaks</b>, not for how much electricity you use.''')
t('''Regeringen stoppade kravet i mars 2026. Ellevio tog bort avgiften för vanliga hushåll 1 juni 2026, och E.ON och Vattenfall har pausat införandet.''',
  '''The government stopped the requirement in March 2026. Ellevio removed the charge for ordinary households on 1 June 2026, and E.ON and Vattenfall have paused its introduction.''')
t('''Vissa nätbolag har den kvar. Kolla din elnätsfaktura eller ditt nätbolags prislista.''',
  '''Some grid companies still have it. Check your grid bill or your grid company's price list.''')
t('''Vad är effektavgift?''', '''What is a capacity charge?''')
t('''Effekt är hur mycket el du drar <i>samtidigt</i>, mätt i kilowatt (kW). Kör du ugn, tvättmaskin, torktumlare och elbilsladdning på en gång blir effekten hög, även om det bara är en kort stund. Med effektavgift räknar nätbolaget fram dina högsta toppar under månaden – ofta ett snitt av några av de högsta timmarna – och tar betalt per kW.''',
  '''Power is how much electricity you draw <i>at the same time</i>, measured in kilowatts (kW). If you run the oven, washing machine, tumble dryer and car charger at once, your power is high, even if only for a short while. With a capacity charge, the grid company calculates your highest peaks during the month – often an average of a few of the highest hours – and charges per kW.''')
t('''Tanken är att elnätet ska räcka längre om alla sprider ut sin användning, i stället för att nätbolagen bygger ut för de värsta topparna.''',
  '''The idea is that the grid goes further if everyone spreads out their use, instead of grid companies expanding for the worst peaks.''')
t('''Vad har hänt under 2026?''', '''What has happened in 2026?''')
t('''Energimarknadsinspektionen (Ei) beslutade 2022 att alla elnätsbolag skulle ha infört en prismodell med effektavgift senast den 1 januari 2027. I mars 2026 beslutade regeringen att stoppa kravet och gav Ei i uppdrag att upphäva föreskrifterna och ta fram förslag på en ny modell till den 12 april 2027.''',
  '''In 2022 the Swedish Energy Markets Inspectorate (Ei) decided that all grid companies must introduce a pricing model with a capacity charge by 1 January 2027. In March 2026 the government decided to stop the requirement and instructed Ei to repeal the regulations and propose a new model by 12 April 2027.''')
t('''Så ser det ut hos de största nätbolagen''', '''The situation at the largest grid companies''')
t('''Elnätsbolag''', '''Grid company''')
t('''Effektavgift för vanliga hushåll, hösten 2026''', '''Capacity charge for ordinary households, autumn 2026''')
t('''Nej – togs bort 1 juni 2026 för säkringskunder 16–63 A''', '''No – removed on 1 June 2026 for fuse customers 16–63 A''')
t('''E.ON Energidistribution''', '''E.ON Energidistribution''')
t('''Nej – planerat införande pausat''', '''No – planned introduction paused''')
t('''Vattenfall Eldistribution''', '''Vattenfall Eldistribution''')
t('''Bred utrullning pausad, en mindre kundgrupp har den kvar''', '''Wide rollout paused, a smaller customer group still has it''')
t('''Göteborg Energi''', '''Göteborg Energi''')
t('''Ja – villa- och radhuskunder''', '''Yes – house and terraced-house customers''')
t('''Sammanställt från nyhetsrapportering. Det finns omkring 170 nätbolag och reglerna ändras – kontrollera alltid ditt eget nätbolags prislista.''',
  '''Compiled from news reporting. There are around 170 grid companies and the rules change – always check your own grid company's price list.''')
t('''Så håller du nere topparna''', '''How to keep your peaks down''')
t('''Även utan effektavgift lönar det sig att sprida ut förbrukningen, eftersom kvällstopparna också är när elpriset är högst.''',
  '''Even without a capacity charge it pays to spread out your use, because the evening peaks are also when the electricity price is highest.''')
t('''<b>Kör inte allt samtidigt</b> – starta disken när ugnen är klar, tvätta när laddningen är färdig.''',
  '''<b>Don't run everything at once</b> – start the dishwasher when the oven is done, do the laundry when charging has finished.''')
t('''<b>Schemalägg elbilen</b> till natten och sätt gärna en lägre laddström.''', '''<b>Schedule the electric car</b> for the night and consider a lower charging current.''')
t('''<b>Lastbalansering</b> i laddboxen sänker laddningen automatiskt när huset drar mycket.''', '''<b>Load balancing</b> in the home charger automatically reduces charging when the house draws a lot.''')
t('''<b>Varmvattenberedaren</b> kan ofta styras med en timer så att den värmer på natten.''', '''<b>The water heater</b> can often be controlled with a timer so that it heats at night.''')
t('''<b>Förvärm huset</b> lite i billiga timmar och sänk något under kl 17–20.''', '''<b>Pre-heat the house</b> a little in cheap hours and turn it down slightly between 17:00 and 20:00.''')
t('''<b>Se när elen är billig i dag</b><span style="opacity:.85">Dagens elpris visar billigaste timmarna och påminner dig.</span>''',
  '''<b>See when power is cheap today</b><span style="opacity:.85">Today's electricity price shows the cheapest hours and reminds you.</span>''')
t('''<a href="https://hurbra.se/effektavgift-2026/" rel="noopener" target="_blank">Hurbra.se – Effektavgift på el 2026, har ditt elnätsbolag kvar avgiften?</a>''',
  '''<a href="https://hurbra.se/effektavgift-2026/" rel="noopener" target="_blank">Hurbra.se – Capacity charges 2026: does your grid company still have it?</a>''')
t('''<a href="https://www.tv4.se/artikel/2IArqzo25JZIqGQBiEzvMc/eljaetten-slopar-kritiserad-effektavgift" rel="noopener" target="_blank">TV4 – Eljätten slopar kritiserad effektavgift</a>''',
  '''<a href="https://www.tv4.se/artikel/2IArqzo25JZIqGQBiEzvMc/eljaetten-slopar-kritiserad-effektavgift" rel="noopener" target="_blank">TV4 – Electricity giant scraps criticised capacity charge</a>''')
t('''<a href="https://www.svt.se/nyheter/lokalt/dalarna/dags-for-effektavgift-igen-sa-gor-dalaforetagen" rel="noopener" target="_blank">SVT – Dags för effektavgift igen? Så gör Dalaföretagen</a>''',
  '''<a href="https://www.svt.se/nyheter/lokalt/dalarna/dags-for-effektavgift-igen-sa-gor-dalaforetagen" rel="noopener" target="_blank">SVT – Time for capacity charges again? What companies in Dalarna are doing</a>''')
t('''<a href="https://www.svt.se/nyheter/inrikes/ebba-busch-om-effektavgifterna-ta-bort-dem" rel="noopener" target="_blank">SVT – Ebba Busch om effektavgifterna</a>''',
  '''<a href="https://www.svt.se/nyheter/inrikes/ebba-busch-om-effektavgifterna-ta-bort-dem" rel="noopener" target="_blank">SVT – Ebba Busch on capacity charges</a>''')

# ---------- Elavtal ----------
t('''Så väljer du elavtal: kvartspris (timpris), rörligt månadspris, fast pris och tillsvidareavtal jämförda och enkelt förklarade.''',
  '''How to choose an electricity contract in Sweden: 15-minute (hourly) pricing, variable monthly price, fixed price and default contracts compared and explained.''')
t('''Kvartspris, rörligt eller fast elavtal? – Din Elvakt''', '''15-minute, monthly or fixed-price contract? – Din Elvakt''')
t('''<a href="/guide">Energiguide</a> / Välja elavtal''', '''<a href="/guide">Energy guide</a> / Choosing a contract''')
t('''Kvartspris, rörligt eller fast elavtal?''', '''15-minute, monthly or fixed-price contract?''')
t('''Det finns fyra sorters elavtal. Vilket som är billigast beror mest på en sak: när på dygnet du använder elen.''',
  '''There are four kinds of electricity contract. Which one is cheapest depends mostly on one thing: when during the day you use electricity.''')
t('''<b>Kvartspris</b> (tidigare timpris) lönar sig om du kan flytta förbrukning till billiga timmar.''',
  '''<b>15-minute pricing</b> (kvartspris, previously hourly pricing) pays off if you can move consumption to cheap hours.''')
t('''<b>Rörligt månadspris</b> är enklast – du betalar månadens snitt.''', '''<b>A variable monthly price</b> (rörligt månadspris) is the simplest – you pay the monthly average.''')
t('''<b>Fast pris</b> ger trygghet men brukar kosta mer över tid.''', '''<b>A fixed price</b> (fast pris) gives security but usually costs more over time.''')
t('''<b>Tillsvidareavtal</b> får du om du aldrig valt – jämför villkoren med andra avtal.''', '''<b>A default contract</b> (tillsvidareavtal) is what you get if you have never chosen – compare its terms with other contracts.''')
t('''De fyra avtalen''', '''The four contracts''')
t('''Avtal''', '''Contract'''); t('''Så funkar det''', '''How it works'''); t('''Passar dig som''', '''Suits you if you'''); t('''Se upp för''', '''Watch out for''')
t('''<b>Kvartspris</b><br><span class="tag">förr timpris</span>''', '''<b>15-minute price</b><br><span class="tag">kvartspris, formerly timpris</span>''')
t('''Du betalar elbörsens pris för varje kvart, plus påslag.''', '''You pay the power exchange price for every 15 minutes, plus a mark-up.''')
t('''Kan styra tvätt, disk, elbil och värme till natt och mitt på dagen.''', '''Can shift laundry, dishwasher, car charging and heating to the night and the middle of the day.''')
t('''Dyra kvällstoppar om du använder mycket el kl 17–20.''', '''Expensive evening peaks if you use a lot of electricity 17:00–20:00.''')
t('''<b>Rörligt månadspris</b>''', '''<b>Variable monthly price</b>''')
t('''Du betalar månadens snittpris, plus påslag.''', '''You pay the month's average price, plus a mark-up.''')
t('''Vill ha det enkelt och inte tänka på klockan.''', '''Want it simple and don't want to think about the time of day.''')
t('''Du tjänar inget på att använda el när den är billig.''', '''You gain nothing from using electricity when it is cheap.''')
t('''<b>Fast pris</b>''', '''<b>Fixed price</b>''')
t('''Samma pris under hela avtalstiden, ofta 1–3 år.''', '''The same price for the whole contract period, often 1–3 years.''')
t('''Vill veta exakt vad elen kostar, till exempel med snäv budget.''', '''Want to know exactly what electricity costs, for example on a tight budget.''')
t('''Avgift om du bryter i förtid. Ofta dyrare än rörligt i längden.''', '''A fee if you end it early. Often more expensive than variable in the long run.''')
t('''<b>Tillsvidare&shy;avtal</b><br><span class="tag">anvisat avtal</span>''', '''<b>Default contract</b><br><span class="tag">tillsvidareavtal / anvisat avtal</span>''')
t('''Det du automatiskt får om du inte valt själv.''', '''What you automatically get if you have not chosen yourself.''')
t('''Ingen.''', '''No one.''')
t('''Kan vara dyrare än avtal du väljer själv.''', '''Can be more expensive than a contract you choose yourself.''')
t('''Vad hände med timpriset?''', '''What happened to hourly pricing?''')
t('''Den 1 oktober 2025 gick elmarknaden över från timpriser till kvartspriser. Elpriset sätts nu för varje kvart i stället för varje timme, och de flesta timprisavtal blev automatiskt kvartsprisavtal. I praktiken fungerar det likadant: priset följer klockan, bara i finare steg. På <a href="/idag">Dagens elpris</a> ser du alla kvartar.''',
  '''On 1 October 2025 the electricity market moved from hourly to 15-minute prices. The price is now set for every 15 minutes instead of every hour, and most hourly contracts automatically became 15-minute contracts. In practice it works the same way: the price follows the clock, just in finer steps. <a href="/idag">Today's electricity price</a> shows every 15-minute period.''')
t('''Så väljer du – tre frågor''', '''How to choose – three questions''')
t('''1. Kan du flytta en del av förbrukningen?''', '''1. Can you shift some of your consumption?''')
t('''Har du elbil, varmvattenberedare, tvättmaskin eller värmepump som går att schemalägga är kvartspris ofta billigast. Ju mer du kan flytta, desto mer sparar du.''',
  '''If you have an electric car, water heater, washing machine or heat pump that can be scheduled, 15-minute pricing is often cheapest. The more you can shift, the more you save.''')
t('''2. Använder du mest el på kvällen?''', '''2. Do you use most of your electricity in the evening?''')
t('''Är du borta på dagen och lagar mat, tvättar och duschar mellan 17 och 20 – precis när elen är dyrast – kan rörligt månadspris bli billigare än kvartspris. Ett månadspris jämnar ut topparna.''',
  '''If you are out during the day and cook, do laundry and shower between 17:00 and 20:00 – exactly when electricity is most expensive – a variable monthly price can be cheaper than 15-minute pricing. A monthly price evens out the peaks.''')
t('''3. Hur mycket osäkerhet klarar du?''', '''3. How much uncertainty can you handle?''')
t('''Ett fast pris skyddar mot chocker men du betalar för tryggheten. Jämför det fasta priset med vad du faktiskt har betalat det senaste året innan du binder dig.''',
  '''A fixed price protects against shocks, but you pay for the security. Compare the fixed price with what you have actually paid over the last year before you commit.''')
t('''Fyra saker att kolla innan du byter''', '''Four things to check before you switch''')
t('''<b>Påslag och månadsavgift</b> – jämför totalen för din förbrukning, inte bara påslaget.''', '''<b>Mark-up and monthly fee</b> – compare the total for your consumption, not just the mark-up.''')
t('''<b>Bindningstid och uppsägningstid</b> – rörliga avtal brukar gå att säga upp med en månad.''', '''<b>Lock-in and notice period</b> – variable contracts can usually be cancelled with one month's notice.''')
t('''<b>Brytavgift</b> om du har fast pris i dag.''', '''<b>Early termination fee</b> if you have a fixed price today.''')
t('''<b>Tilläggstjänster</b> som du inte behöver men betalar för.''', '''<b>Add-on services</b> that you don't need but pay for.''')
t('''Själva bytet är enkelt: du tecknar avtal med det nya bolaget, som anmäler bytet. Kontrollera om du själv behöver säga upp ditt nuvarande avtal. Ett vanligt byte avbryter inte elleveransen. Du behöver ditt anläggnings-ID, som står på fakturan.''',
  '''The switch itself is simple: you sign a contract with the new company, which registers the change. Check whether you need to cancel your current contract yourself. A normal switch does not interrupt your electricity supply. You need your facility ID (anläggnings-ID), which is on your bill.''')
t('''<b>Vilket avtal är billigast för dig?</b><span style="opacity:.85">Ladda upp din förbrukning eller svara på tre frågor – vi räknar på riktiga priser.</span>''',
  '''<b>Which contract is cheapest for you?</b><span style="opacity:.85">Upload your consumption or answer three questions – we calculate with real prices.</span>''')
t('''<a href="https://www.svt.se/nyheter/lokalt/smaland/tre-fragor-om-kvartspris-i-staller-for-timpris-pa-el" rel="noopener" target="_blank">SVT – Tre frågor om kvartspris i stället för timpris</a>''',
  '''<a href="https://www.svt.se/nyheter/lokalt/smaland/tre-fragor-om-kvartspris-i-staller-for-timpris-pa-el" rel="noopener" target="_blank">SVT – Three questions about 15-minute instead of hourly pricing</a>''')
t('''<a href="https://www.tv4.se/artikel/tt-250930-elpris1-ea087753/premiar-for-ny-elhandel-har-ar-dyraste-kvarten" rel="noopener" target="_blank">TV4 – Premiär för ny elhandel med kvartspriser</a>''',
  '''<a href="https://www.tv4.se/artikel/tt-250930-elpris1-ea087753/premiar-for-ny-elhandel-har-ar-dyraste-kvarten" rel="noopener" target="_blank">TV4 – Launch of new electricity trading with 15-minute prices</a>''')
t('''<a href="https://www.energimarknadsbyran.se/" rel="noopener" target="_blank">Energimarknadsbyrån (Konsumenternas) – oberoende råd om elavtal</a>''',
  '''<a href="https://www.energimarknadsbyran.se/" rel="noopener" target="_blank">Energimarknadsbyrån (Konsumenternas) – independent advice on electricity contracts</a>''')

# ---------- Elräkningen ----------
t('''Elräkningen förklarad rad för rad: elhandel, elnät, energiskatt och moms. Se vart varje krona går – och vilka delar du själv kan påverka.''',
  '''The Swedish electricity bill explained line by line: supply, grid, energy tax and VAT. See where every krona goes – and which parts you can influence.''')
t('''Så läser du din elräkning – Din Elvakt''', '''Understanding your Swedish electricity bill – Din Elvakt''')
t('''<a href="/guide">Energiguide</a> / Elräkningen''', '''<a href="/guide">Energy guide</a> / The electricity bill''')
t('''Så läser du din elräkning''', '''Understanding your Swedish electricity bill''')
t('''Två fakturor, tio rader och en massa förkortningar. Här är vad allt betyder – och vilka delar du faktiskt kan påverka.''',
  '''Two bills, ten lines and lots of abbreviations. Here is what it all means – and which parts you can actually influence.''')
t('''Du betalar två företag: <b>elhandelsbolaget</b> för själva elen och <b>elnätsbolaget</b> för att elen kommer fram till dig.''',
  '''You pay two companies: the <b>electricity supplier</b> (elhandelsbolag) for the electricity itself and the <b>grid company</b> (elnätsbolag) for getting it to you.''')
t('''Elhandelsbolaget kan du byta, men kolla först uppsägningstid, bindningstid och eventuell brytavgift. Elnätsbolaget beror på var du bor.''', '''You can choose another electricity supplier, but first check your notice period, fixed term and any termination fee. The grid company depends on where you live.''')
t('''Energiskatt och moms är en stor del av totalen – i vårt exempel ungefär var tredje krona.''', '''Energy tax and VAT are a large part of the total – about one krona in three in our example.''')
t('''Varför får jag två fakturor?''', '''Why do I get two bills?''')
t('''Sedan elmarknaden avreglerades är det två olika företag som tar betalt för din el. <b>Elhandelsbolaget</b> köper el på elbörsen och säljer den till dig. <b>Elnätsbolaget</b> äger ledningarna fram till din mätare och har monopol i sitt område. Vissa bolag samlar allt på en faktura, men det är fortfarande två avtal.''',
  '''Since the electricity market was deregulated, two different companies charge you for your electricity. The <b>supplier</b> buys electricity on the power exchange and sells it to you. The <b>grid company</b> owns the lines up to your meter and has a monopoly in its area. Some companies put everything on one bill, but it is still two contracts.''')
t('''Vart går pengarna? Ett räkneexempel''', '''Where does the money go? A worked example''')
t('''En villa med värmepump som använder 1 600 kWh en vintermånad, med ett snittpris på elbörsen på 1,40 kr/kWh och rörligt avtal. Nätavgifterna är ett påhittat men typiskt exempel – ditt nätbolag har egna priser.''',
  '''A house with a heat pump using 1,600 kWh in a winter month, with an average power exchange price of 1.40 kr/kWh and a variable contract. The grid fees are a made-up but typical example – your grid company has its own prices.''')
t('''<b>Elkostnad för månaden</b><span class="bignum" style="font-size:40px">4\xa0789\xa0kr</span>''', '''<b>Electricity cost for the month</b><span class="bignum" style="font-size:40px">4,789\xa0kr</span>''')
t('''<i style="background:#17a2c6"></i><span>Spotpris (själva elen) <span style="color:var(--mute)">· Elhandel</span></span><b>2\xa0240\xa0kr</b>''', '''<i style="background:#17a2c6"></i><span>Spot price (the electricity itself) <span style="color:var(--mute)">· Supply</span></span><b>2,240\xa0kr</b>''')
t('''<i style="background:#7c5cff"></i><span>Elbolagets påslag, 6 öre/kWh <span style="color:var(--mute)">· Elhandel</span></span><b>96\xa0kr</b>''', '''<i style="background:#7c5cff"></i><span>Supplier mark-up, 6 öre/kWh <span style="color:var(--mute)">· Supply</span></span><b>96\xa0kr</b>''')
t('''<i style="background:#a78bfa"></i><span>Elbolagets månadsavgift <span style="color:var(--mute)">· Elhandel</span></span><b>39\xa0kr</b>''', '''<i style="background:#a78bfa"></i><span>Supplier monthly fee <span style="color:var(--mute)">· Supply</span></span><b>39\xa0kr</b>''')
t('''<i style="background:#8a9aa3"></i><span>Överföringsavgift, 30 öre/kWh <span style="color:var(--mute)">· Elnät</span></span><b>480\xa0kr</b>''', '''<i style="background:#8a9aa3"></i><span>Transfer fee, 30 öre/kWh <span style="color:var(--mute)">· Grid</span></span><b>480\xa0kr</b>''')
t('''<i style="background:#b5c1c8"></i><span>Fast nätavgift (abonnemang) <span style="color:var(--mute)">· Elnät</span></span><b>400\xa0kr</b>''', '''<i style="background:#b5c1c8"></i><span>Fixed grid fee (subscription) <span style="color:var(--mute)">· Grid</span></span><b>400\xa0kr</b>''')
t('''<i style="background:#c9a227"></i><span>Energiskatt, 36 öre/kWh <span style="color:var(--mute)">· Staten</span></span><b>576\xa0kr</b>''', '''<i style="background:#c9a227"></i><span>Energy tax, 36 öre/kWh <span style="color:var(--mute)">· The state</span></span><b>576\xa0kr</b>''')
t('''<i style="background:#ff4f1f"></i><span>Moms 25 % på allt ovan <span style="color:var(--mute)">· Staten</span></span><b>958\xa0kr</b>''', '''<i style="background:#ff4f1f"></i><span>VAT 25 % on everything above <span style="color:var(--mute)">· The state</span></span><b>958\xa0kr</b>''')
t('''Räkneexempel. Statens del (energiskatt + moms) blir 1\xa0534\xa0kr, ungefär 32 % av totalen.''', '''Worked example. The state's share (energy tax + VAT) is 1,534\xa0kr, about 32 % of the total.''')
t('''Fakturan från elhandelsbolaget''', '''The bill from your supplier''')
t('''Elpris eller spotpris''', '''Electricity price or spot price (elpris / spotpris)''')
t('''Priset på själva elen, i öre per kWh. Har du rörligt avtal följer det elbörsen Nord Pool; har du fast pris står det pris du avtalat. Det här är den enda delen som rör sig kraftigt med kyla, vind och vattennivåer.''',
  '''The price of the electricity itself, in öre per kWh (100 öre = 1 krona). With a variable contract it follows the Nord Pool power exchange; with a fixed price it shows the price you agreed. This is the only part that moves sharply with cold, wind and water levels.''')
t('''Påslag''', '''Mark-up (påslag)''')
t('''Elbolagets egen avgift ovanpå spotpriset, oftast några öre per kWh. Här skiljer sig bolagen åt – och här sparar du på att byta.''',
  '''The supplier's own fee on top of the spot price, usually a few öre per kWh. This is where companies differ – and where switching can save you money.''')
t('''Månadsavgift eller fast avgift''', '''Monthly fee or fixed fee (månadsavgift)''')
t('''En fast summa per månad oavsett hur mycket el du använder. För en lägenhet med låg förbrukning kan den betyda mer än påslaget.''',
  '''A fixed amount per month regardless of how much electricity you use. For an apartment with low consumption it can matter more than the mark-up.''')
t('''Elcertifikat och ursprungsgarantier''', '''Electricity certificates and guarantees of origin''')
t('''Små avgifter kopplade till förnybar el. Elcertifikatet motsvarar normalt högst ungefär en halv öre per kWh. Ibland ingår de i påslaget.''',
  '''Small fees linked to renewable electricity. The electricity certificate is normally at most about half an öre per kWh. Sometimes they are included in the mark-up.''')
t('''Fakturan från elnätsbolaget''', '''The bill from your grid company''')
t('''Fast nätavgift (abonnemang)''', '''Fixed grid fee (subscription / abonnemang)''')
t('''Beror på hur stor huvudsäkring du har, till exempel 16, 20 eller 25 ampere. Större säkring kostar mer. Har du onödigt stor säkring kan du sänka den – prata med en elektriker först.''',
  '''Depends on the size of your main fuse, for example 16, 20 or 25 amperes. A larger fuse costs more. If your fuse is unnecessarily large you can lower it – talk to an electrician first.''')
t('''Överföringsavgift (rörlig nätavgift)''', '''Transfer fee (variable grid fee / överföringsavgift)''')
t('''Ett pris per kWh för att elen transporteras till dig. Hos vissa nätbolag varierar den med tid på dygnet eller året.''',
  '''A price per kWh for transporting the electricity to you. With some grid companies it varies with the time of day or year.''')
t('''Effektavgift''', '''Capacity charge (effektavgift)''')
t('''Finns bara hos vissa nätbolag. Den baseras på dina högsta förbrukningstoppar, inte på hur mycket el du använder totalt. <a href="/guide-effektavgift">Läs vår guide om effektavgift</a>.''',
  '''Only charged by some grid companies. It is based on your highest consumption peaks, not on how much electricity you use in total. <a href="/guide-effektavgift">Read our guide to capacity charges</a>.''')
t('''Energiskatt''', '''Energy tax (energiskatt)''')
t('''Skatten till staten är 36,0 öre per kWh under 2026, eller 45 öre med moms. Den tas ut via elnätsfakturan. I vissa kommuner i norra Sverige är den 9,6 öre lägre.''',
  '''The tax to the state is 36.0 öre per kWh in 2026, or 45 öre including VAT. It is charged on the grid bill. In some municipalities in northern Sweden it is 9.6 öre lower.''')
t('''Moms''', '''VAT (moms)''')
t('''25 % läggs på allt – även på energiskatten.''', '''25 % is added to everything – including the energy tax.''')
t('''Bra att hitta på fakturan''', '''Useful to find on your bill''')
t('''Det här''', '''Item''')
t('''Står ofta som''', '''Often shown as'''); t('''Behövs när du''', '''Needed when you''')
t('''Elområde''', '''Price area''')
t('''SE1, SE2, SE3 eller SE4''', '''SE1, SE2, SE3 or SE4''')
t('''Jämför priser och avtal''', '''Compare prices and contracts''')
t('''Anläggnings-ID''', '''Facility ID (anläggnings-ID)''')
t('''18 siffror, börjar ofta med 735999''', '''18 digits, often starting with 735999''')
t('''Byter elhandelsbolag''', '''Switch supplier''')
t('''Förbrukning''', '''Consumption''')
t('''kWh för perioden''', '''kWh for the period''')
t('''Räknar ut vad du kan spara''', '''Work out what you could save''')
t('''Avtalstyp''', '''Contract type''')
t('''Kvartspris, rörligt, fast eller tillsvidare''', '''Kvartspris, rörligt, fast or tillsvidare (15-minute, variable, fixed or default)''')
t('''Kollar om du har rätt avtal''', '''Check whether you have the right contract''')
t('''<b>Se vad just du betalar</b><span style="opacity:.85">Svara på tre frågor och få din elräkning uppdelad på samma sätt.</span>''',
  '''<b>See what you pay</b><span style="opacity:.85">Answer three questions and get your electricity bill broken down the same way.</span>''')
t('''<a href="https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/energiskatter/skattpael" rel="noopener" target="_blank">Skatteverket – Skatt på el (skattesats 2026)</a>''',
  '''<a href="https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/energiskatter/skattpael" rel="noopener" target="_blank">Swedish Tax Agency – Tax on electricity (2026 rate)</a>''')
t('''<a href="https://www.energiforetagen.se/49e6bf/globalassets/energiforetagen/energifakta/el/kundens-elkostnader_a4_2026.pdf" rel="noopener" target="_blank">Energiföretagen – Kundens elkostnader 2026</a>''',
  '''<a href="https://www.energiforetagen.se/49e6bf/globalassets/energiforetagen/energifakta/el/kundens-elkostnader_a4_2026.pdf" rel="noopener" target="_blank">Energiföretagen – Customers' electricity costs 2026</a>''')
t('''<a href="https://www.ekonomifakta.se/Fakta/elfakta/Styrmedel/Konsumtionsskatter-pa-el/" rel="noopener" target="_blank">Ekonomifakta – Konsumtionsskatter på el</a>''',
  '''<a href="https://www.ekonomifakta.se/Fakta/elfakta/Styrmedel/Konsumtionsskatter-pa-el/" rel="noopener" target="_blank">Ekonomifakta – Consumption taxes on electricity</a>''')
t('''Elbolagets månadsavgift''', '''Supplier monthly fee''')
t('''Elbolagets påslag, 6 öre/kWh''', '''Supplier mark-up, 6 öre/kWh''')
t('''Energiskatt, 36 öre/kWh''', '''Energy tax, 36 öre/kWh''')
t('''Fördelning av elkostnaden''', '''Breakdown of the electricity cost''')
t('''Moms 25 % på allt ovan''', '''VAT 25 % on everything above''')
t('''Spotpris (själva elen)''', '''Spot price (the electricity itself)''')
t('''Överföringsavgift, 30 öre/kWh''', '''Transfer fee, 30 öre/kWh''')

from tm_en2 import P2
from tm_en3 import P3
from tm_en4 import P4
P += P2 + P3 + P4
TM = dict(P)
