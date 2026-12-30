# Översättningar för de engelska sidorna. Vänster: exakt svensk text i källfilen. Höger: engelsk text.
CITIES = ("CITIES={SE1:'Luleå, Kiruna, Skellefteå',SE2:'Sundsvall, Östersund, Härnösand',SE3:'Stockholm, Göteborg, Uppsala',SE4:'Malmö, Helsingborg, Växjö'}",
          "CITIES={SE1:'Luleå, Kiruna, Skellefteå',SE2:'Sundsvall, Östersund, Härnösand',SE3:'Stockholm, Gothenburg, Uppsala',SE4:'Malmö, Helsingborg, Växjö'}")

INDEX = [
 ('<a class="ch wide" href="/sol-och-batterikollen"><h3>Sol- och batterikollen <small class="beta">Beta</small></h3><span class="mute">Har du fått en offert på solceller eller batteri? Se produktion, besparing och om batteriet är värt merkostnaden. Oberoende och utan säljsamtal.</span><span class="go">Räkna på min offert →</span></a>', '<a class="ch wide" href="/en/solar-battery-check"><h3>Solar and battery check <small class="beta">Beta</small></h3><span class="mute">Got a quote for solar panels or a battery? See production, savings and whether the battery is worth the extra cost. Independent, with no sales calls.</span><span class="go">Check my quote →</span></a>'),
 ('<a class="ch wide" href="/dag"><h3>Räkna på din dag</h3><span class="mute">Se hur mycket el ditt hem beräknas använda idag och vad det kan kosta. Inga mätvärden behövs.</span><span class="go">Räkna på min dag →</span></a>', '<a class="ch wide" href="/dag"><h3>Calculate your day</h3><span class="mute">See how much electricity your home is estimated to use today and what it may cost. No meter readings needed.</span><span class="go">Calculate my day →</span></a>'),
 ('<span class="eyebrow"><i></i>Dagens och morgondagens elpris · SE1–SE4</span><h1>Se när elen är billigast – och om du betalar för mycket.</h1>',
  '<span class="eyebrow"><i></i>Today\'s and tomorrow\'s electricity price · SE1–SE4</span><h1>See when electricity is cheapest – and whether you pay too much.</h1>'),
 ('<p class="lead">Hitta de billigaste timmarna där du bor, förstå din elräkning och se hur mycket du kan spara – gratis och enkelt förklarat.</p>',
  '<p class="lead">Find the cheapest hours where you live, understand your electricity bill and see how much you could save – free and explained in plain English.</p>'),
 ('<b id="stTitle">Billigaste 3 timmarna kvar i dag</b><div class="seg" id="stA" role="group" aria-label="Elområde">',
  '<b id="stTitle">Cheapest 3 hours left today</b><div class="seg" id="stA" role="group" aria-label="Price area">'),
 ('>Hämtar dagens elpris…</p>', ">Fetching today's prices…</p>"),
 ('aria-label="Elpriset timme för timme i dag"', 'aria-label="Electricity price hour by hour today"'),
 ('Blått = billigt, rött = dyrt. <a href="/idag">Se din uppskattade kostnad per kWh, alla kvartar och påminnelser →</a>',
  'Blue = cheap, red = expensive. <a href="/idag">See your estimated cost per kWh, every 15 minutes and reminders →</a>'),
 ('<h3>Dagens elpris</h3><span style="opacity:.85">Billigaste timmarna i dag och i morgon. När ska du duscha, tvätta och ladda bilen? Påminnelser och kalkyl.</span><span class="go">Se dagens priser →</span>',
  "<h3>Today's electricity price</h3><span style=\"opacity:.85\">The cheapest hours today and tomorrow. When should you shower, do laundry and charge the car? Reminders and a calculator.</span><span class=\"go\">See today's prices →</span>"),
 ('<h3>Kolla ditt elavtal</h3><span class="mute">Tre enkla frågor. Se vad du betalar, vad du kan spara och vart varje krona går. För privatpersoner och företag.</span><span class="go">Kolla mitt avtal →</span>',
  '<h3>Check your electricity contract</h3><span class="mute">Three simple questions. See what you pay, what you could save and where every krona goes. For households and businesses.</span><span class="go">Check my contract →</span>'),
 ('<span><b>Gratis</b>, inget konto</span><span>Spotpriser från <b>elbörsen</b></span>',
  '<span><b>Free</b>, no account</span><span>Spot prices from the <b>power exchange</b></span>'),
 ('<span>Skapad av energiingenjör <a href="/om">Omar Jobe</a></span>', '<span>Created by energy engineer <a href="/om">Omar Jobe</a></span>'),
 ('<p class="news2">Läs också: <a href="/nyheter">Elprisnytt</a> · <a href="/guide-hogkostnadsskydd">Högkostnadsskyddet 2026</a> · <a href="/guide-varfor-dyr-el">Varför är elen så dyr?</a></p>',
  '<p class="news2">Also read: <a href="/guide-ny-i-sverige">New to Sweden?</a> · <a href="/nyheter">Price news</a> · <a href="/guide-hogkostnadsskydd">Sweden’s 2026 electricity price support</a> · <a href="/guide-varfor-dyr-el">Why is electricity so expensive?</a></p>'),
 ('<h2>Så sänker du elräkningen</h2>', '<h2>How to lower your electricity bill</h2>'),
 ('<h3>Ha rätt avtal</h3><p class="mute" style="margin:0">Har du aldrig valt elavtal kan du ha fått ett anvisat avtal, som ofta är dyrare. Jämför påslag, månadsavgift och bindningstid innan ett eventuellt byte.</p>',
  '<h3>Choose the right contract</h3><p class="mute" style="margin:0">If you have never chosen an electricity contract, you may have been given a default contract (anvisat avtal), which is often more expensive. Compare the mark-up, monthly fee and lock-in period before any switch.</p>'),
 ('<h3>Använd el när den är billig</h3><p class="mute" style="margin:0">Med timpris kan du sänka kostnaden genom att flytta flexibel elanvändning till billigare timmar. Kör hushållsmaskiner när du är hemma och vaken.</p>',
  '<h3>Use power when it is cheap</h3><p class="mute" style="margin:0">With an hourly price you can lower your cost by moving flexible use to cheaper hours. Run household appliances when you are at home and awake.</p>'),
 ('<h3>Undvik kvällstoppen</h3><p class="mute" style="margin:0">Kl 17–20 är elen oftast dyrast. Hos vissa nätbolag kostar höga toppar dessutom extra.</p>',
  '<h3>Avoid the evening peak</h3><p class="mute" style="margin:0">Electricity is usually most expensive 17:00–20:00. Some grid companies also charge extra for high peaks.</p>'),
 ('<h2>Vanliga frågor</h2>', '<h2>Frequently asked questions</h2>'),
 ('<summary>Kostar det något?</summary><p>Nej. Allt är gratis och du behöver inget konto.</p>', '<summary>Does it cost anything?</summary><p>No. Everything is free and you do not need an account.</p>'),
 ('<summary>Vad händer med min förbrukningsfil?</summary><p>Den läses bara i din egen webbläsare och skickas aldrig till oss eller någon annan.</p>',
  '<summary>What happens to my consumption file?</summary><p>It is only read in your own browser and is never sent to us or anyone else.</p>'),
 ('<summary>Varför är elen så dyr just nu?</summary><p>Kyla ökar förbrukningen samtidigt som det ofta blåser lite. Då behövs dyrare kraftverk och priset stiger, särskilt i södra Sverige och på kvällar.</p>',
  '<summary>Why is electricity so expensive right now?</summary><p>Cold weather increases consumption while there is often little wind. More expensive power plants are then needed and the price rises, especially in southern Sweden and in the evenings.</p>'),
 CITIES,
 ('text-anchor="middle" font-size="13" font-weight="700" fill="#17a2c6">billigast</text>', 'text-anchor="middle" font-size="13" font-weight="700" fill="#17a2c6">cheapest</text>'),
 ("title=\"${AREAS[a]} – t.ex. ${CITIES[a]}\"", "title=\"${AREAS[a]} – e.g. ${CITIES[a]}\""),
 ("label='i dag'", "label='today'"), ("label==='i dag'", "label==='today'"), ("label='i morgon'", "label='tomorrow'"),
  ("const LOC='sv-SE',CAP={unit:'öre/kWh',txt:(a,b)=>`Staplarna visar spotpris per timme i öre/kWh, exklusive moms och avgifter. Lägst ${a} öre, högst ${b} öre.`};",
  "const LOC='en-GB',CAP={unit:'öre/kWh',txt:(a,b)=>`The bars show the hourly spot price in öre/kWh (1 öre = 0.01 SEK), excluding VAT and fees. Lowest ${a} öre, highest ${b} öre.`};"),
  ("const DLOC='sv-SE',DS={ok:'Prisdata aktuell',part:'Prisdata delvis aktuell',got:'Hämtad',at:(d,t)=>d+' kl. '+t.replace(':','.'),src:'Källa: elprisetjustnu.se, baserad på ENTSO-E',fail:w=>`Prisdata kunde inte uppdateras. Senast hämtade priser från ${w} visas. Kontrollera aktuellt pris hos ditt elbolag.`,inc:'Vissa kvartar saknas i dagens prisdata.',tom:'Morgondagens priser saknas fortfarande.',bad:'Prisdata saknas',none:'Aktuella priser är inte tillgängliga. Rekommendationer och beräkningar visas därför inte just nu.',title:'Dagens elpris'};",
  "const DLOC='en-GB',DS={ok:'Price data up to date',part:'Price data partly up to date',got:'Fetched',at:(d,t)=>d+' at '+t,src:'Source: elprisetjustnu.se, based on ENTSO-E',fail:w=>`Price data could not be updated. The latest prices fetched on ${w} are shown. Check the current price with your electricity supplier.`,inc:'Some 15-minute periods are missing from today\\'s price data.',tom:'Tomorrow\\'s prices are still missing.',bad:'Price data missing',none:'Current prices are not available. Recommendations and calculations are therefore not shown right now.',title:'Today\\'s electricity price'};"),
 ("?'Billigaste 3 timmarna kvar i dag':'Billigaste 3 timmarna i morgon'}", "?'Cheapest 3 hours left today':'Cheapest 3 hours tomorrow'}"),
 ("`Elpriset timme för timme ${label} i ${AREAS[area]}`", "`Electricity price hour by hour ${label} in ${AREAS[area]}`"),
 ("$('stBig').textContent=`kl ${hh(b.i)}–${hh(b.i+3)}`", "$('stBig').textContent=`${hh(b.i)}:00–${hh(b.i+3)}:00`"),
 ("`Gäller t.ex. ${CITIES[area]}. Snitt ${Math.round(b.a*100)} öre/kWh i spotpris, före moms och avgifter. Dyrast ${label==='today'?'resten av dagen ':''}kl ${hh(mx)}–${hh(mx+1)}, ${Math.round(v[mx]*100)} öre. Med timpris kan du flytta flexibel elanvändning till de billigare timmarna. Kör hushållsmaskiner när du är hemma och vaken.`",
  "`Applies to e.g. ${CITIES[area]}. Average ${Math.round(b.a*100)} öre/kWh spot price, before VAT and fees (100 öre = 1 krona). Most expensive ${label==='today'?'for the rest of the day ':''}${hh(mx)}:00–${hh(mx+1)}:00, ${Math.round(v[mx]*100)} öre. With an hourly price you can move flexible use to the cheaper hours. Run household appliances when you are at home and awake.`"),
]

PRIV_MAIN = '''<main>
<h1>Privacy</h1>
<p class="upd">Last updated 19 December 2026. This is a translation; the <a href="/integritet" hreflang="sv">Swedish version</a> applies if they differ.</p>
<div class="sum"><b>Short version</b><ul>
<li>You do not need an account and the website does not set any cookies.</li>
<li>When you visit the site, certain technical data, such as your IP address, is processed by our web host and by the service that provides the electricity prices. We use cookie-free visitor statistics.</li>
<li>CSV files that you choose in the contract check are processed locally in your browser. The content of the file is not sent to Din Elvakt and is not stored on our server.</li>
<li>If you email us, we process your email address and what you write so that we can reply.</li>
<li>If you sign up for the solar and battery check, we store your email address encrypted for no more than six months, only to let you know when the calculator can be tested.</li>
</ul></div>

<h2>Data controller</h2>
<p>Din Elvakt is run by Omar Jobe as a private individual. Omar Jobe is the data controller for the processing of personal data described on this page. You can reach us at <a href="mailto:dinelvakt@gmail.com">dinelvakt@gmail.com</a>.</p>

<h2>Web hosting: Vercel</h2>
<p>The website is hosted by Vercel Inc. in the USA. When your browser loads a page, Vercel processes technical data needed to deliver and protect it, for example IP address, browser, requested page and time. Fonts and scripts are also loaded from our own website at Vercel.</p>
<p>Our price function, which is used when the electricity prices cannot be fetched directly (see below), is logged at Vercel. On our current plan we can see those logs for one hour. Vercel may also process data for its own purposes, such as security, in accordance with <a href="https://vercel.com/legal/privacy-policy" target="_blank" rel="noopener">Vercel's privacy policy</a>.</p>
<p>Vercel is certified under the EU-U.S. Data Privacy Framework, which is the basis for the transfer to the USA. Legal basis: legitimate interest in being able to display and protect the website.</p>

<h2>Visitor statistics: Vercel Web Analytics</h2>
<p>We use Vercel Web Analytics to see how many people visit the pages and which pages are used. The service does not use cookies. Instead, a hash of the incoming request is created to count visitors, and it is discarded after 24 hours.</p>
<p>For each page view the following may be stored: time, page visited, referring page, certain URL parameters, approximate location (country, region and city), operating system, browser and device type. We only see aggregated statistics.</p>
<p>On our current plan the statistics are shown for the last month. Vercel may store the data for longer. Legal basis: legitimate interest in understanding how the website is used and improving it.</p>

<h2>Sign-up for the solar and battery check</h2>
<p>If you sign up, we store your email address, the date, the language of the page and the version of the consent text. The data is used only to let you know when the solar and battery check can be tested. We do not sell your address and do not use it for newsletters or other marketing.</p>
<p>The data is processed on our behalf by Vercel and stored encrypted with Upstash in Frankfurt, Germany. It is deleted once that message has been sent, or no later than six months after you signed up.</p>
<p>To stop automated submissions, we count the number of attempts from the same IP address over one hour. We temporarily store a pseudonymised code created from the IP address. The code is used only to count attempts and is deleted automatically after one hour.</p>
<p>Legal basis: your consent. You can withdraw your consent and ask us to delete your data at any time via <a href="mailto:dinelvakt@gmail.com">dinelvakt@gmail.com</a>.</p>

<h2>Electricity prices: elprisetjustnu.se</h2>
<p>The electricity prices are fetched by your browser directly from elprisetjustnu.se, which is based on data from ENTSO-E. When fetching, elprisetjustnu.se sees your IP address and other technical data, as with any web request. Their processing is governed by elprisetjustnu.se.</p>
<p>If the direct fetch does not work, the page fetches the prices via our price function at Vercel. In that case it is our server that contacts elprisetjustnu.se, and your IP address is not passed on to them.</p>

<h2>CSV files in the contract check</h2>
<p>CSV files that you choose in the contract check are processed locally in your browser. The content of the file is not sent to Din Elvakt and is not stored on our server. You decide yourself when the interpreted data should be used in the calculation.</p>
<p>The content is not saved in your browser's storage either. It only remains while the page is open.</p>

<h2>What is stored in your browser</h2>
<p>So that the page remembers your choices next time, certain data is saved in your browser's local storage:</p>
<ul>
<li>selected price area, display mode and energy tax</li>
<li>details you have entered about your contract and in the calculators, such as consumption and mark-up</li>
<li>reminders you have added</li>
<li>fetched electricity prices, so they do not need to be fetched again</li>
</ul>
<p>This data is not sent to us and we cannot see it. Reminders only work while the page is open. If you allow notifications, they are shown by your browser. You can remove everything by clearing the site data for dinelvakt.se in your browser settings.</p>

<h2>When you email us</h2>
<p>If you email us, we process your email address, your name if you provide it and the content of the message in order to answer and follow up on your matter. Legal basis: legitimate interest in being able to reply to you.</p>
<p>Email is handled in Gmail. As the provider of the email service, Google may process the content of the email and technical data, in accordance with <a href="https://policies.google.com/privacy?hl=en" target="_blank" rel="noopener">Google's privacy policy</a>.</p>
<p>Emails and related personal data are normally deleted no later than 12 months after the matter has been closed. Data may be kept longer if required by law or necessary to establish, exercise or defend legal claims. In such cases only the data needed is kept, and only for as long as necessary.</p>
<p>Please do not send sensitive personal data by email. If such data is received anyway and is not needed to handle the matter, it is deleted as soon as possible.</p>

<h2>Cookies</h2>
<p>The website does not set any cookies. Local storage is used for the settings, fetched electricity prices and reminders described above. The data stays on your own device and can be deleted through your browser settings.</p>

<h2>Your rights</h2>
<p>You have the right to request access to the personal data we process about you, and to have incorrect data corrected. You can also request that data is deleted or that processing is restricted, and you can object to processing based on legitimate interest. Contact us at <a href="mailto:dinelvakt@gmail.com">dinelvakt@gmail.com</a>.</p>
<p>Din Elvakt only has access to aggregated statistics and cannot use the statistics to identify an individual visitor. We therefore normally cannot retrieve or delete statistics belonging to a particular visit.</p>
<p>If you believe we are processing your data incorrectly, you can lodge a complaint with the <a href="https://www.imy.se/en/" target="_blank" rel="noopener">Swedish Authority for Privacy Protection (IMY)</a>.</p>

<h2>Changes</h2>
<p>We update this page when the website changes, for example if we add new services or partnerships. The date at the top shows when the text was last changed.</p>
</main>'''

from en_today import TODAY
from en_contract import CONTRACT
from en_dag import DAY

PAGES = [
 dict(src='index.html', dst='en/index.html', en='/en/', sv='/',
      title='Din Elvakt – see when electricity is cheapest',
      desc="Free electricity price check for Sweden: today's cheapest hours, when to shower and do laundry, and whether your electricity contract is too expensive.",
      pairs=INDEX),
 dict(src='idag.html', dst='en/today.html', en='/en/today', sv='/idag',
      title="Today's electricity price – Din Elvakt",
      desc="Today's electricity price every 15 minutes in SE1–SE4: the cheapest hours to shower, do laundry and charge the car, your estimated cost per kWh and reminders.",
      pairs=[CITIES] + TODAY),
 dict(src='avtal.html', dst='en/contract-check.html', en='/en/contract-check', sv='/avtal',
      title='Check your electricity contract – Din Elvakt',
      desc='Free check of your Swedish electricity contract. See what you pay today, compare contract types and understand your electricity bill – for households and businesses.',
      pairs=CONTRACT),
 dict(src='dag.html', dst='en/my-day.html', en='/en/my-day', sv='/dag',
      title='Calculate your day – Din Elvakt',
      desc='See how much electricity your home is estimated to use today and what it may cost. Choose your type of home and what you use during the day. No meter readings needed.',
      pairs=DAY),
 dict(src='integritet.html', dst='en/privacy.html', en='/en/privacy', sv='/integritet',
      title='Privacy – Din Elvakt',
      desc='How Din Elvakt handles your data: what is processed, why, for how long and what rights you have.',
      pairs=[], main=PRIV_MAIN),
]
