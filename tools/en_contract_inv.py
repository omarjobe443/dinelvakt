# Overrides for en_contract.CONTRACT (invoice/period rework)
DROP = ["const ILOC='sv-SE',INVT={pf:'Fakturaperiod från',pt:'till',cover:(a,b,c,d)=>`Beräkningen använder priser och förbrukning från ${a}–${b} och kan därför skilja sig från din faktura som gäller "
 "${c}–${d}.`,quick:(a,b)=>`Uppskattningen gäller en genomsnittlig månad och använder priser från ${a}–${b}. Ladda upp din förbrukningsfil för att räkna på en exakt fakturaperiod.`,el:'Uppskattad "
 "elhandelskostnad',elWho:'Från ditt elhandelsbolag: spotpris, påslag och fast månadsavgift',spot:'Spotpris',fee:'Påslag och andra rörliga elhandelskostnader',mfee:'Elhandlarens fasta "
 "månadsavgift',mfeeNo:'Fast månadsavgift (ej ifylld)',net:'Uppskattad elnätskostnad och energiskatt',netWho:'Från ditt elnätsbolag: överföring, energiskatt och fasta nätavgifter',grid:'Rörlig "
 "överföringsavgift',tax:'Energiskatt',nfix:'Fast nätavgift, kr (valfritt)',peak:'Effektavgift, kr (valfritt)',sum:'Delsumma',tot:'Uppskattad sammanlagd elkostnad',totNo:'Fast nätavgift och "
 "eventuell effektavgift ingår inte. Din verkliga sammanlagda elkostnad kan därför vara högre.',totNoFix:'Fast nätavgift ingår inte. Din verkliga sammanlagda elkostnad kan därför vara "
 "högre.',totNoPeak:'Eventuell effektavgift ingår inte. Din verkliga sammanlagda elkostnad kan därför vara högre.',sep:'Elhandel och elnät faktureras ofta av olika bolag. Jämför därför med rätt "
 "faktura.',hq:'Jämför med din faktura',q:'Vilken faktura vill du jämföra med?',o:{el:'Elhandelsfaktura',net:'Elnätsfaktura',both:'Gemensam faktura',dunno:'Vet inte'},amt:'Belopp att betala på "
 "fakturan, kr',q2:'Innehåller fakturan något av detta?',x:{saldo:'Tidigare saldo',rem:'Påminnelseavgift',cred:'Kredit',adj:'Annan justering',dunno:'Vet inte'},xAmt:'Belopp som inte gäller perioden "
 "(tidigare saldo, påminnelseavgift, justering), kr',cAmt:'Kredit, kr',dunnoTxt:'Står det spotpris och påslag på fakturan är det elhandelsfakturan. Står det överföring, elnät eller nätavgift är det "
 "elnätsfakturan. Har du samma bolag för båda kan allt komma på en gemensam faktura.',est:t=>`Uppskattning: ${t}`,paid:'Att betala enligt fakturan',adj:'Justering för poster som inte gäller "
 "perioden',cmpB:'Jämförbart belopp för perioden',diff:'Avvikelse',close:'Uppskattningen ligger nära din faktura.',low:d=>`Fakturan är ${d} lägre än uppskattningen.`,high:d=>`Fakturan är ${d} högre "
 "än uppskattningen.`,why:'Det kan bero på en annan fakturaperiod, avrundning, en annan förbrukning än i filen eller avgifter som inte finns med i uppskattningen.',whyNet:'Elnätsfakturan innehåller "
 "ofta en fast nätavgift och ibland en effektavgift. Fyll i dem ovan för att få med dem.',xDunno:'Kontrollera om fakturan innehåller ett tidigare saldo, en kredit eller avgifter för en annan period. "
 "Sådana poster gör att beloppet att betala inte går att jämföra direkt med uppskattningen.',head:'Uppskattad elkostnad för perioden',text:'Elhandel och elnät visas var för sig nedan, så att du kan "
 "jämföra med rätt faktura.',textB:' Belopp exklusive moms.',bigP:(a,b)=>`${a}–${b}`,bigA:'Per månad (snitt)'};",
 '<tr><td>Påslag och månadsavgift denna månad</td>',
 '`<details class="kom"><summary>Så räknar vi</summary><p>Påslag och månadsavgift = påslag × förbrukning${biz?\'\':\' × 1,25 (moms)\'} + månadsavgift. Månadsjämförelsen gäller ${krR(mk2).replace(\' '
 'kr\',\'\')} kWh under en månad och räknas inte om till ett helt år. Ändra jämförelseavtalet under <a href="#antaganden" '
 'onclick="document.getElementById(\'antaganden\').open=true">Inställningar</a>.</p></details>`',
 '`<div class="k">Kostnadsscenario för ditt elavtal</div><h3>Månadsjämförelse vid ${Math.round(mk2).toLocaleString(\'en-GB\')} kWh</h3>`',
 '<div class="box"><b>Räkneexempel med antagna värden</b>Om det nuvarande avtalet har 10 öre i påslag och ${krR(49)} i månadsavgift, och jämförelseavtalet har ${nf0(altFee)} öre och ${krR(altAvg)}, '
 "blir skillnaden cirka ${krR(Math.abs(o.d))} under en månad med ${Math.round(mk2).toLocaleString('en-GB')} kWh.</div>",
 "badge='Jämförelseavtalet har lägre löpande kostnad';lead=`Påslag och månadsavgift är cirka ${krR(o.d)} lägre under månaden. `+(first0==null?`Brytavgiften på ${krR(brk0)} ingår inte – vi behöver "
 'din årsförbrukning för att räkna på det första året.`:first0<0?`Med brytavgiften blir kostnaden däremot cirka <b>${krR(-first0)} högre</b> under det första året.`:`Även med brytavgiften blir '
 'kostnaden cirka ${krR(first0)} lägre under det första året.`)',
 "badge='Prisskillnaden är liten';lead=`${o.what} skulle i detta scenario kosta cirka ${krR(Math.abs(o.d))} ${o.d>=0?'mindre':'mer'} under månaden – mindre än 15 kr.`",
 "badge='Jämförelseavtalet är billigare i scenariot';lead=`${o.what} skulle i detta scenario kosta cirka <b>${krR(o.d)} mindre</b> under månaden.`",
 "badge='Nuvarande avtal är billigare i scenariot';lead=`${o.what} skulle i detta scenario kosta cirka <b>${krR(-o.d)} mer</b> under månaden.`",
 "`Så hade din förbrukning kostat med olika avtalstyper under perioden ${fmtD(t0)}–${fmtD(t1-1)}, räknat på ${CUR.src==='file'?'din uppladdade förbrukningsfil':'en typisk förbrukningsprofil för "
 "'+t[1].toLowerCase()} och jämförelseavtalets påslag. Fasta månadsavgifter ingår inte, och resultatet ska inte läggas ihop med scenariot ovan. Märket ”Lägst i perioden” visas bara när skillnaden är "
 'minst 15 kr i månaden.`',
 '<span class="small mute" style="font-size:15px"> /mån</span>',
 "[['Elen (elhandel)',krR(o.el*V*mf)],['Nät + energiskatt',krR(grid*V*mf)],['Rörlig kostnad per kWh',ore(o.total/kwh)+'/kWh']]",
 '`Din uppskattade elkostnad, ${krR(mine.total*mf)} i månaden, delas upp så här. Fasta avgifter som nätabonnemang och månadsavgift tillkommer.`',
 "stop.push('Filen innehåller dygns- eller månadsvärden. Välj <b>timvärden</b> eller kvartsvärden när du exporterar från elnätsbolaget.')"]
NEW = [("const ILOC='sv-SE',INVT={pf:'Fakturaperiod från',pt:'till',quick:(a,b)=>`Uppskattningen gäller en genomsnittlig månad och använder priser från ${a}–${String(b).replace(/\\.$/,'')}. Ladda upp din förbrukningsfil för att "
  "räkna på en exakt fakturaperiod.`,el:'Uppskattad elhandelskostnad',elWho:'Från ditt elhandelsbolag: spotpris, påslag och fast månadsavgift',spot:'Spotpris',fee:'Påslag och andra rörliga "
  "elhandelskostnader',mfee:'Elhandlarens fasta månadsavgift',mfeeNo:'Fast månadsavgift (ej ifylld)',net:'Uppskattad elnätskostnad och energiskatt',netWho:'Från ditt elnätsbolag: överföring, "
  "energiskatt och fasta nätavgifter',grid:'Rörlig överföringsavgift',tax:'Energiskatt',nfix:'Fast nätavgift, kr (valfritt)',peak:'Effektavgift, kr (valfritt)',sum:'Delsumma',tot:'Uppskattad "
  "sammanlagd elkostnad',totNo:'Fast nätavgift och eventuell effektavgift ingår inte. Din verkliga sammanlagda elkostnad kan därför vara högre.',totNoFix:'Fast nätavgift ingår inte. Din verkliga "
  "sammanlagda elkostnad kan därför vara högre.',totNoPeak:'Eventuell effektavgift ingår inte. Din verkliga sammanlagda elkostnad kan därför vara högre.',sep:'Elhandel och elnät faktureras ofta av "
  "olika bolag. Jämför därför med rätt faktura.',hq:'Jämför med din faktura',q:'Vilken faktura vill du jämföra med?',o:{el:'Elhandelsfaktura',net:'Elnätsfaktura',both:'Gemensam faktura',dunno:'Vet "
  "inte'},amt:'Belopp att betala på fakturan, kr',q2:'Innehåller fakturan något av detta?',dunnoTxt:'Står det spotpris och påslag på fakturan är det elhandelsfakturan. Står det överföring, elnät "
  "eller nätavgift är det elnätsfakturan. Har du samma bolag för båda kan allt komma på en gemensam faktura.',est:t=>`Uppskattning: ${t}`,paid:'Att betala enligt fakturan',cmpB:'Jämförbart belopp "
  "för perioden',diff:'Avvikelse',close:'Uppskattningen ligger nära din faktura.',low:d=>`Fakturan är ${d} lägre än uppskattningen.`,high:d=>`Fakturan är ${d} högre än uppskattningen.`,why:'Det kan "
  "bero på en annan fakturaperiod, avrundning, en annan förbrukning än i filen eller avgifter som inte finns med i uppskattningen.',whyNet:'Elnätsfakturan innehåller ofta en fast nätavgift och "
  "ibland en effektavgift. Fyll i dem ovan för att få med dem.',xDunno:'Kontrollera om fakturan innehåller ett tidigare saldo, en kredit eller avgifter för en annan period. Sådana poster gör att "
  "beloppet att betala inte går att jämföra direkt med uppskattningen.',head:'Uppskattad elkostnad för perioden',text:'Elhandel och elnät visas var för sig nedan, så att du kan jämföra med rätt "
  "faktura.',textB:' Belopp exklusive moms.',bigP:(a,b)=>`${a}–${b}`,bigA:'Per månad (snitt)',mfeeP:d=>`Elhandlarens fasta månadsavgift, andel för ${d} dagar`,pp:(a,b)=>`Vald fakturaperiod: "
  "${a}–${b}`,miss:(m,a,b)=>`En rättvis jämförelse kan inte göras eftersom förbrukningsfilen saknar data för ${m}. Uppskattningen nedan gäller endast ${a}–${b}.`,missQ:'Utan förbrukningsfil gäller "
  "uppskattningen en genomsnittlig månad. En rättvis jämförelse med en viss faktura kan därför inte göras.',noDiff:'Avvikelsen visas bara när förbrukningsfilen täcker hela "
  "fakturaperioden.',force:'Jämför ändå med en ofullständig period',diffInc:'Avvikelse (ofullständig jämförelse)',incWhy:'Uppskattningen och fakturan gäller inte samma period, så avvikelsen säger "
  "lite om hur träffsäker beräkningen är.',x:{saldo:'Tidigare saldo',rem:'Påminnelseavgift',other:'Kostnad från en annan period',cred:'Kredit',adj:'Annan justering',round:'Avrundning',dunno:'Vet "
  "inte'},xa:{saldo:'Tidigare saldo, kr',rem:'Påminnelseavgift, kr',other:'Kostnad som inte gäller perioden, kr',cred:'Kredit, kr',adj:'Annan justering, kr',round:'Avrundning, "
  "kr'},xl:{saldo:'Tidigare saldo (dras bort)',rem:'Påminnelseavgift (dras bort)',other:'Kostnad från en annan period (dras bort)',cred:'Kredit (läggs tillbaka)',adj:'Annan "
  "justering',round:'Avrundning (räknas bort)'},roundH:'Skriv beloppet som det står på fakturan, till exempel −0,04.',adjUp:'Justeringen höjer fakturan',adjDn:'Justeringen sänker fakturan',perM:'per "
  "månad',perA:'per månad (snitt)',perP:(a,b)=>`för perioden ${a}–${b}`,uM:'under månaden',uP:'under perioden',hM:'Månadsjämförelse',hP:'Jämförelse för perioden',cSpot:'Spotpris',cFix:'Fast "
  "elpris',cFee:'Påslag',cMfee:'Fast månadsavgift',cMfeeNo:'Fast månadsavgift (ej ifylld)',cNet:'Rörlig nätavgift och energiskatt',cKwh:'Rörlig kostnad per kWh',rcI:(p,f,ty,fc,d)=>`Så hade din "
  "förbrukning kostat med ${d?'olika månadsprisavtal':'olika avtalstyper'} ${p}, räknat på ${f?'din uppladdade förbrukningsfil':'en typisk förbrukningsprofil för '+ty}. För ditt avtal används "
  "uppgifterna du fyllt i, för de andra jämförelseavtalets påslag och månadsavgift (ändra under Inställningar).${fc?'':' Fyll i din månadsavgift i steg 3 för att få med fasta månadsavgifter.'} Fast "
  "nätavgift och effektavgift ingår inte, och resultatet ska inte läggas ihop med scenariot ovan. Märket ”Lägst i perioden” visas bara när skillnaden är minst 15 kr.`,day:'Filen innehåller "
  "dagsvärden. För en korrekt jämförelse med timpris behöver du ladda upp tim- eller kvartsvärden.',dayPrev:'Filen innehåller dagsvärden. Det räcker för att jämföra med en månadsfaktura, men för en "
  "korrekt jämförelse med timpris behöver du ladda upp tim- eller kvartsvärden.',dayHour:'Filen innehåller dagsvärden. Spotpriset för ditt timprisavtal räknas därför med dygnets genomsnittspris och "
  "kan skilja sig från fakturan.',dayAct:' Besparingen kan inte räknas ut med dagsvärden.',ivDay:'1 dygn (dagsvärden)',stopLong:'Filen innehåller vecko- eller månadsvärden. Välj <b>timvärden</b>, "
  "kvartsvärden eller dagsvärden när du exporterar från elnätsbolaget.',rcHA:'Timpris eller rörligt månadspris?',rcHD:'Jämför ditt avtal med ett annat månadsprisavtal',rcHX:'Jämför avtalstyper'};",
  "const ILOC='en-GB',INVT={pf:'Billing period from',pt:'to',quick:(a,b)=>`The estimate is for an average month and uses prices from ${a}–${String(b).replace(/\\.$/,'')}. Upload your consumption file to calculate an exact "
  "billing period.`,el:'Estimated electricity supply cost',elWho:'From your electricity supplier: spot price, markup (påslag) and fixed monthly fee',spot:'Spot price',fee:'Markup and other variable "
  "supply costs',mfee:'Supplier\\'s fixed monthly fee',mfeeNo:'Fixed monthly fee (not entered)',net:'Estimated grid cost and energy tax',netWho:'From your grid company (elnätsbolag): transmission, "
  "energy tax and fixed grid fees',grid:'Variable transmission fee (överföringsavgift)',tax:'Energy tax (energiskatt)',nfix:'Fixed grid fee, SEK (optional)',peak:'Capacity charge (effektavgift), SEK "
  "(optional)',sum:'Subtotal',tot:'Estimated total electricity cost',totNo:'The fixed grid fee and any capacity charge are not included. Your actual total electricity cost may therefore be "
  "higher.',totNoFix:'The fixed grid fee is not included. Your actual total electricity cost may therefore be higher.',totNoPeak:'Any capacity charge is not included. Your actual total electricity "
  "cost may therefore be higher.',sep:'Electricity supply and the grid are often billed by different companies, so compare with the right bill.',hq:'Compare with your bill',q:'Which bill do you want "
  "to compare with?',o:{el:'Electricity supply bill',net:'Grid bill',both:'Combined bill',dunno:'Don\\'t know'},amt:'Amount to pay on the bill, SEK',q2:'Does the bill include any of "
  "these?',dunnoTxt:'If the bill shows spot price and markup (påslag), it is the electricity supply bill. If it shows transmission, grid or grid fee (överföring, elnät, nätavgift), it is the grid "
  "bill. If you have the same company for both, everything may come on one combined bill.',est:t=>`Estimate: ${t}`,paid:'Amount to pay according to the bill',cmpB:'Comparable amount for the "
  "period',diff:'Difference',close:'The estimate is close to your bill.',low:d=>`The bill is ${d} lower than the estimate.`,high:d=>`The bill is ${d} higher than the estimate.`,why:'This may be due "
  "to a different billing period, rounding, consumption that differs from the file, or fees not included in the estimate.',whyNet:'Grid bills often include a fixed grid fee and sometimes a capacity "
  "charge. Enter them above to include them.',xDunno:'Check whether the bill includes a previous balance, a credit or fees for another period. Such items mean the amount to pay cannot be compared "
  "directly with the estimate.',head:'Estimated electricity cost for the period',text:'Electricity supply and the grid are shown separately below, so you can compare with the right bill.',textB:' "
  "Amounts excluding VAT.',bigP:(a,b)=>`${a}–${b}`,bigA:'Per month (average)',mfeeP:d=>`Supplier\\'s fixed monthly fee, share for ${d} days`,pp:(a,b)=>`Selected billing period: "
  "${a}–${b}`,miss:(m,a,b)=>`A fair comparison cannot be made because the consumption file has no data for ${m}. The estimate below only covers ${a}–${b}.`,missQ:'Without a consumption file, the "
  "estimate is for an average month. A fair comparison with a specific bill can therefore not be made.',noDiff:'The difference is only shown when the consumption file covers the whole billing "
  "period.',force:'Compare anyway with an incomplete period',diffInc:'Difference (incomplete comparison)',incWhy:'The estimate and the bill do not cover the same period, so the difference says "
  "little about how accurate the calculation is.',x:{saldo:'Previous balance',rem:'Reminder fee',other:'Cost from another period',cred:'Credit',adj:'Other adjustment',round:'Rounding',dunno:'Don\\'t "
  "know'},xa:{saldo:'Previous balance, SEK',rem:'Reminder fee, SEK',other:'Cost not related to the period, SEK',cred:'Credit, SEK',adj:'Other adjustment, SEK',round:'Rounding, "
  "SEK'},xl:{saldo:'Previous balance (deducted)',rem:'Reminder fee (deducted)',other:'Cost from another period (deducted)',cred:'Credit (added back)',adj:'Other adjustment',round:'Rounding "
  "(removed)'},roundH:'Enter the amount as shown on the bill, for example −0.04.',adjUp:'The adjustment increases the bill',adjDn:'The adjustment reduces the bill',perM:'per month',perA:'per month "
  "(average)',perP:(a,b)=>`for the period ${a}–${b}`,uM:'this month',uP:'during the period',hM:'Monthly comparison',hP:'Comparison for the period',cSpot:'Spot price',cFix:'Fixed electricity "
  "price',cFee:'Markup',cMfee:'Fixed monthly fee',cMfeeNo:'Fixed monthly fee (not entered)',cNet:'Variable grid fee and energy tax',cKwh:'Variable cost per kWh',rcI:(p,f,ty,fc,d)=>`This is what your "
  "consumption would have cost with ${d?'different monthly price contracts':'different contract types'} ${p}, based on ${f?'your uploaded consumption file':'a typical consumption profile for '+ty}. "
  "Your contract uses the details you entered; the others use the alternative contract\\'s markup and monthly fee (change under Settings).${fc?'':' Enter your monthly fee in step 3 to include fixed "
  "monthly fees.'} The fixed grid fee and capacity charge are not included, and the result should not be added to the scenario above. The “Lowest in the period” label is only shown when the "
  "difference is at least 15 kr.`,day:'The file contains daily values. For a correct comparison with an hourly price, you need to upload hourly or 15-minute values.',dayPrev:'The file contains daily "
  "values. That is enough to compare with a monthly bill, but for a correct comparison with an hourly price you need to upload hourly or 15-minute values.',dayHour:'The file contains daily values. "
  "The spot price for your hourly price contract is therefore calculated with the daily average price and may differ from the bill.',dayAct:' The saving cannot be calculated with daily "
  "values.',ivDay:'1 day (daily values)',stopLong:'The file contains weekly or monthly values. Choose <b>hourly values</b>, 15-minute values or daily values when you export from your grid "
  "company.',rcHA:'Hourly price or variable monthly price?',rcHD:'Compare your contract with another monthly price contract',rcHX:'Compare contract types'};"),
 ('<tr><td>Påslag och månadsavgift ${PS.PLu}</td>', '<tr><td>Mark-up and monthly fee ${PS.PLu}</td>'),
 ('`<details class="kom"><summary>Så räknar vi</summary><p>Påslag och månadsavgift = påslag × förbrukning${biz?\'\':\' × 1,25 (moms)\'} + månadsavgift. Jämförelsen gäller ${krR(mk2).replace(\' '
  'kr\',\'\')} kWh ${PS.PER} och räknas inte om till ett helt år. Ändra jämförelseavtalet under <a href="#antaganden" '
  'onclick="document.getElementById(\'antaganden\').open=true">Inställningar</a>.</p></details>`',
  '`<details class="kom"><summary>How we calculate</summary><p>Mark-up and monthly fee = mark-up × consumption${biz?\'\':\' × 1.25 (VAT)\'} + monthly fee. The comparison applies to '
  '${krR(mk2).replace(\' kr\',\'\')} kWh ${PS.PER} and is not extended to a full year. Change the alternative contract under <a href="#antaganden" '
  'onclick="document.getElementById(\'antaganden\').open=true">Settings</a>.</p></details>`'),
 ('`<div class="k">Kostnadsscenario för ditt elavtal</div><h3>${PS.PLh} vid ${Math.round(mk2).toLocaleString(\'en-GB\')} kWh</h3>`',
  '`<div class="k">Cost scenario for your contract</div><h3>${PS.PLh} at ${Math.round(mk2).toLocaleString(\'en-GB\')} kWh</h3>`'),
 ('<div class="box"><b>Räkneexempel med antagna värden</b>Om det nuvarande avtalet har 10 öre i påslag och ${krR(49)} i månadsavgift, och jämförelseavtalet har ${nf0(altFee)} öre och ${krR(altAvg)}, '
  "blir skillnaden cirka ${krR(Math.abs(o.d))} ${PS.PLu} med ${Math.round(mk2).toLocaleString('en-GB')} kWh.</div>",
  '<div class="box"><b>Worked example with assumed values</b>If the current contract has a 10 öre mark-up and a ${krR(49)} monthly fee, and the alternative contract has ${nf0(altFee)} öre and '
  "${krR(altAvg)}, the difference is about ${krR(Math.abs(o.d))} ${PS.PLu} with ${Math.round(mk2).toLocaleString('en-GB')} kWh.</div>"),
 ("badge='Jämförelseavtalet har lägre löpande kostnad';lead=`Påslag och månadsavgift är cirka ${krR(o.d)} lägre ${PS.PLu}. `+(first0==null?`Brytavgiften på ${krR(brk0)} ingår inte – vi behöver din "
  'årsförbrukning för att räkna på det första året.`:first0<0?`Med brytavgiften blir kostnaden däremot cirka <b>${krR(-first0)} högre</b> under det första året.`:`Även med brytavgiften blir '
  'kostnaden cirka ${krR(first0)} lägre under det första året.`)',
  "badge='The alternative contract has a lower running cost';lead=`Mark-up and monthly fee are about ${krR(o.d)} lower ${PS.PLu}. `+(first0==null?`The early termination fee of ${krR(brk0)} is not "
  'included – we need your annual consumption to calculate the first year.`:first0<0?`Including the early termination fee, however, the cost is about <b>${krR(-first0)} higher</b> in the first '
  'year.`:`Even with the early termination fee, the cost is about ${krR(first0)} lower in the first year.`)'),
 ("badge='Prisskillnaden är liten';lead=`${o.what} skulle i detta scenario kosta cirka ${krR(Math.abs(o.d))} ${o.d>=0?'mindre':'mer'} ${PS.PLu} – mindre än 15 kr.`",
  "badge='The price difference is small';lead=`${o.what} would in this scenario cost about ${krR(Math.abs(o.d))} ${o.d>=0?'less':'more'} ${PS.PLu} – less than 15 kr.`"),
 ("badge='Jämförelseavtalet är billigare i scenariot';lead=`${o.what} skulle i detta scenario kosta cirka <b>${krR(o.d)} mindre</b> ${PS.PLu}.`",
  "badge='The alternative contract is cheaper in the scenario';lead=`${o.what} would in this scenario cost about <b>${krR(o.d)} less</b> ${PS.PLu}.`"),
 ("badge='Nuvarande avtal är billigare i scenariot';lead=`${o.what} skulle i detta scenario kosta cirka <b>${krR(-o.d)} mer</b> ${PS.PLu}.`",
  "badge='Your current contract is cheaper in the scenario';lead=`${o.what} would in this scenario cost about <b>${krR(-o.d)} more</b> ${PS.PLu}.`"),
 ('`Din uppskattade rörliga elkostnad, ${krR(mine.total*mf)} ${PS.PER}, delas upp så här. Fasta avgifter som nätabonnemang och månadsavgift tillkommer.`',
  '`Your estimated variable electricity cost, ${krR(mine.total*mf)} ${PS.PER}, breaks down like this. Fixed fees such as the grid subscription and monthly fee come on top.`')]
