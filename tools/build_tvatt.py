# Bygger /vad-kostar-en-tvatt och /en/cost-of-a-wash från tools/tvatt_src/.
# Normalvärden (kWh per program, påslag, överföringsavgift, energiskatt, programtid, tidsfönster) och hjälpfunktioner
# hämtas direkt ur tools/dag_src/app.js ("Räkna på din dag"), så att sidorna aldrig får egna siffror.
# Kör efter build_dag/gen_guide/make_en:  python3 tools/build_tvatt.py
import os, re, json, subprocess
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
SRC = R + 'tools/tvatt_src/'
B = 'https://www.dinelvakt.se'
SV_PATH, EN_PATH = '/vad-kostar-en-tvattmaskin', '/en/washing-machine-cost'

dag = open(R + 'tools/dag_src/app.js', encoding='utf-8').read()
def grab(start, end):
    i = dag.index(start); j = dag.index(end, i) + len(end); return dag[i:j]
SHARED = '\n'.join([
    grab('const CFG={', "const VAT=1.25,TZ='Europe/Stockholm';"),
    grab('const store={', '}};'),
    grab('const dtf=', "const ymd=t=>new Date(t).toLocaleDateString('sv-SE',{timeZone:TZ});"),
    grab('const taxPair=', 'TAXTAB[ks.length?Math.max(...ks):2026]};'),
    grab('async function fetchDay(', 'return out}'),
    grab('const DEF={', "lamps:'',w:''}};"),
])
for k in ['const dtf=', 'function parts(', 'function tzOff(', 'function local(', 'const ymd=']:
    assert k in SHARED, k
SHARED = re.sub(r'(?m)[ \t]+//[^\n]*$', '', re.sub(r'(?m)^[ \t]*//[^\n]*\n', '', SHARED))

# Läs normalvärdena med node, för den statiska texten (sökmotorer och läsare utan JavaScript)
V = json.loads(subprocess.run(['node', '-e', SHARED + ';console.log(JSON.stringify({wash:CFG.wash,fee:CFG.fee,net:CFG.net,flex:CFG.flex.tvatt,tax:TAXTAB,def:DEF.tvatt}))'],
                              capture_output=True, text=True, check=True).stdout)
W = V['wash']; lo, hi = min(W.values()), max(W.values())
h1_, h2_ = V['def']['start'], V['def']['end']
DURH = (int(h2_[:2]) * 60 + int(h2_[3:]) - int(h1_[:2]) * 60 - int(h1_[3:])) / 60
yr = max(int(k) for k in V['tax'])
def sv(x): return ('%g' % x).replace('.', ',')
def en(x): return '%g' % x
def k1(x, f): return f(round(x, 2)) if round(x, 2) != round(x, 1) else f(round(x, 1))

PROG_SV = {'eco': 'Eco 40–60', '30': '30 grader', '40': '40 grader', '60': '60 grader', '90': '90 grader', '': 'Vet inte'}
PROG_EN = {'eco': 'Eco 40–60', '30': '30°C', '40': '40°C', '60': '60°C', '90': '90°C', '': "Don't know"}

T_SV = r"""const DLOC='sv-SE',T={hm:(h,m)=>String(h).padStart(2,'0')+'.'+String(m).padStart(2,'0'),
 area:'Elområde',day:'Dag',today:'I dag',tomorrow:'I morgon',tmNot:'Morgondagens priser kommer vanligtvis efter kl. 13.',prog:'Program',start:'Starttid',errTime:'Ange en giltig tid.',
 progs:@@PROGS@@,
 load:'Hämtar dagens elpriser…',none:'Elpriserna kunde inte hämtas just nu. Försök igen om en stund.',noPrice:'Det finns inga elpriser för hela tvätten vid den valda tiden.',
 resL:(p,e,t)=>`En tvätt med ${p} (${e} kWh) som startar kl. ${t} kostar cirka`,at:'kl.',
 bestL:(a,b)=>`Billigaste starttid som gör att tvätten är klar senast kl. ${b}.`,winGone:(a,b)=>`Det finns ingen starttid kvar i dag som gör att tvätten är klar senast kl. ${b}.`,
 dateL:d=>`Elpris för ${d}.`,
 incH:'Vad ingår i kostnaden?',incSpot:(o,e)=>`Förbrukningsvägt spotpris under tvätten, ${o}/kWh × ${e} kWh`,incFee:v=>`Elhandlarens påslag, ${v} öre/kWh`,incNet:v=>`Rörlig överföringsavgift, ${v} öre/kWh`,incTax:v=>`Energiskatt, ${v} öre/kWh`,incVat:'Moms 25 %',incTot:'Summa för en tvätt',
 fixed:'Fasta avgifter, som elhandlarens månadsavgift och den fasta nätavgiften, ingår inte. De betalar du oavsett hur mycket du tvättar.',
 save:(b,s,v,p)=>`Om du startar tvätten kl. ${b} i stället för kl. ${s} sparar du ungefär <b>${v}</b> (${p} %).`,saveNo:(a,b)=>`Den valda starttiden är redan minst lika billig som den billigaste starttiden som gör att tvätten är klar senast kl. ${b}.`,
 editH:'Ändra påslag, överföringsavgift och energiskatt',editP:(f,n)=>`Om du inte ändrar något räknar vi med ${f} öre/kWh i påslag och ${n} öre/kWh i rörlig överföringsavgift, båda exklusive moms. Dina egna värden hittar du på elräkningen.`,
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 editSave:'Värdena sparas bara i din webbläsare och används även i Räkna på din dag.',
 areaH:p=>`En tvätt i alla elområden (${p})`,colAt:t=>`Start kl. ${t}`,colBest:'Billigast',colWorst:'Dyrast',
 areaN:(a,b)=>`Billigast och dyrast gäller starttider från kl. ${a} som gör att tvätten är klar senast kl. ${b}. I dag räknas bara tider som inte har passerat.`,
 progH:a=>`Alla program i ${a}`,
 src:(d,t)=>`Spotpriser för ${d} från elprisetjustnu.se (data från ENTSO-E), hämtade kl. ${t}. Priset sätts per kvart dagen innan.`};"""

T_EN = r"""const DLOC='en-GB',T={hm:(h,m)=>String(h).padStart(2,'0')+':'+String(m).padStart(2,'0'),
 area:'Price area',day:'Day',today:'Today',tomorrow:'Tomorrow',tmNot:'Tomorrow’s prices are usually published after 13:00.',prog:'Programme',start:'Start time',errTime:'Enter a valid time.',
 progs:@@PROGS@@,
 load:'Fetching today’s electricity prices…',none:'The electricity prices could not be fetched right now. Please try again shortly.',noPrice:'There are no electricity prices for the whole wash at the chosen time.',
 resL:(p,e,t)=>`One wash on ${p} (${e} kWh) starting at ${t} costs about`,at:'at',
 bestL:(a,b)=>`Cheapest start time that finishes the wash by ${b}.`,winGone:(a,b)=>`There is no start time left today that finishes the wash by ${b}.`,
 dateL:d=>`Electricity price for ${d}.`,
 incH:'What is included in the cost?',incSpot:(o,e)=>`Consumption-weighted spot price during the wash, ${o}/kWh × ${e} kWh`,incFee:v=>`Supplier mark-up (påslag), ${v} öre/kWh`,incNet:v=>`Variable transmission fee (överföringsavgift), ${v} öre/kWh`,incTax:v=>`Energy tax (energiskatt), ${v} öre/kWh`,incVat:'VAT 25%',incTot:'Total for one wash',
 fixed:'Fixed fees, such as the supplier’s monthly fee and the fixed grid fee, are not included. You pay them however much you wash.',
 save:(b,s,v,p)=>`If you start the wash at ${b} instead of ${s}, you save about <b>${v}</b> (${p}%).`,saveNo:(a,b)=>`The chosen start time is already at least as cheap as the cheapest start time that finishes the wash by ${b}.`,
 editH:'Change mark-up, transmission fee and energy tax',editP:(f,n)=>`Unless you change anything, we use a mark-up of ${f} öre/kWh and a variable transmission fee of ${n} öre/kWh, both excluding VAT. You can find your own figures on your electricity bill.`,
 feeL:'Supplier mark-up, öre/kWh excl. VAT',netL:'Variable transmission fee, öre/kWh excl. VAT',taxL:'Energy tax',taxN:'Standard',taxR:'Reduced',
 editSave:'The values are only saved in your browser and are also used in Calculate your day.',
 areaH:p=>`One wash in every price area (${p})`,colAt:t=>`Start at ${t}`,colBest:'Cheapest',colWorst:'Most expensive',
 areaN:(a,b)=>`Cheapest and most expensive refer to start times from ${a} that finish the wash by ${b}. For today, only times that have not yet passed are included.`,
 progH:a=>`All programmes in ${a}`,
 src:(d,t)=>`Spot prices for ${d} from elprisetjustnu.se (data from ENTSO-E), fetched at ${t}. The price is set for each 15-minute period the day before.`};"""
T_SV = T_SV.replace('@@PROGS@@', json.dumps(PROG_SV, ensure_ascii=False))
T_EN = T_EN.replace('@@PROGS@@', json.dumps(PROG_EN, ensure_ascii=False))

def rows(P, f):
    return ''.join(f'<tr><th scope="row">{P[k]}</th><td>{f(W[k])} kWh</td></tr>' for k in ['30', '40', 'eco', '60', '90', ''])

ES = 'https://www.energimyndigheten.se/effektiv-energianvandning/hushall/spara-energi-enkla-tips/'
MAIN_SV = f"""<section class="band"><div class="wrap">
  <h1>Vad kostar det att köra en tvättmaskin?</h1>
  <p class="intro">En tvätt i tvättmaskinen använder ungefär {sv(lo)}–{sv(hi)} kWh beroende på program. Här ser du vad en tvätt kostar med dagens elpris i ditt elområde, när det är billigast att starta och hur mycket du sparar på att flytta tvätten.</p>
  <div id="wcalc" aria-live="polite"><noscript><p class="warn3">Kalkylen behöver JavaScript för att hämta dagens elpriser. Tabellen nedan visar hur mycket el en tvätt använder.</p></noscript></div>
  <h2 class="h3x">Hur mycket el använder en tvätt?</h2>
  <p>Det mesta av elen går åt till att värma vattnet. Därför använder program med hög temperatur mer el, och ett Eco-program använder ofta mindre än man tror, eftersom det värmer mindre vatten och tvättar längre.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Program</th><th>El per tvätt</th></tr></thead><tbody>{rows(PROG_SV, sv)}</tbody></table></div>
  <p class="note">Beräkningsvärden för en typisk tvättmaskin. Den verkliga förbrukningen beror på maskinens modell, program, temperatur, mängden tvätt och maskinens ålder. Som jämförelse anger Energimyndigheten 0,5–1,0 kWh för ett Eco-program.</p>
  <details class="more"><summary>Så har vi räknat</summary>
   <p>Kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms. Spotpriset gäller för varje kvart.</p>
   <p>Vi räknar med att en tvätt tar cirka {sv(DURH)} timmar och att det mesta av elen går åt i början, när vattnet värms. Kostnaden blir därför summan av elen varje minut gånger priset just då, inte bara timpriset när du trycker på start.</p>
   <p>Billigaste starttid gäller tvättar som startar tidigast kl. {V['flex'][0]:02d}.00 och är klara senast kl. {V['flex'][1]:02d}.00, när de flesta är hemma och vakna. Om du inte fyller i egna värden räknar vi med {sv(V['fee'])} öre/kWh i påslag och {sv(V['net'])} öre/kWh i rörlig överföringsavgift, exklusive moms. Energiskatten följer <a href="/guide-energiskatt">skattesatsen för året</a>.</p>
   <p>Det är samma normalvärden och samma beräkning som i <a href="/dag">Räkna på din dag</a>.</p></details>
  <div class="box2"><h3>Vill du räkna på hela dagen?</h3><p>Med <a href="/dag">Räkna på din dag</a> lägger du till tvätt, disk, dusch, matlagning, uppvärmning och elbil och ser vad hela dygnet beräknas kosta.</p></div>
  <h2 class="h3x">Källor</h2>
  <ul class="src"><li><a href="{ES}" rel="noopener" target="_blank">Energimyndigheten – Spara energi, enkla tips (intervall för Eco-program)</a></li><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spotpriser per elområde (data från ENTSO-E)</a></li><li><a href="/guide-energiskatt">Din Elvakt – Energiskatt på el</a></li></ul>
</div></section>
"""
MAIN_EN = f"""<section class="band"><div class="wrap">
  <h1>How much does it cost to run a washing machine?</h1>
  <p class="intro">One load in the washing machine uses about {en(lo)}–{en(hi)} kWh, depending on the programme. Here you can see what a wash costs at today’s electricity price in your price area (elområde), when it is cheapest to start and how much you save by moving the wash.</p>
  <p class="note">Swedish terms are shown in parentheses to help you recognise them on your electricity bill.</p>
  <div id="wcalc" aria-live="polite"><noscript><p class="warn3">The calculator needs JavaScript to fetch today’s electricity prices. The table below shows how much electricity a wash uses.</p></noscript></div>
  <h2 class="h3x">How much electricity does a wash use?</h2>
  <p>Most of the electricity goes into heating the water. That is why high-temperature programmes use more electricity, while an Eco programme often uses less than you might think, because it heats less water and washes for longer.</p>
  <div class="tblw"><table class="wt"><thead><tr><th>Programme</th><th>Electricity per wash</th></tr></thead><tbody>{rows(PROG_EN, en)}</tbody></table></div>
  <p class="note">Calculation values for a typical washing machine. Actual consumption depends on the machine’s model, programme, temperature, load size and age. For comparison, the Swedish Energy Agency (Energimyndigheten) gives 0.5–1.0 kWh for an Eco programme.</p>
  <details class="more"><summary>How we calculate</summary>
   <p>Cost per kWh = (spot price + mark-up + variable transmission fee + energy tax) × 1.25 for VAT. The spot price applies to each 15-minute period.</p>
   <p>We assume a wash takes about {en(DURH)} hours and that most of the electricity is used at the start, when the water is heated. The cost is therefore the electricity used each minute multiplied by the price at that moment, not just the price when you press start.</p>
   <p>The cheapest start time applies to washes that start at {V['flex'][0]:02d}:00 at the earliest and finish by {V['flex'][1]:02d}:00, when most people are at home and awake. Unless you enter your own figures, we use a mark-up of {en(V['fee'])} öre/kWh and a variable transmission fee of {en(V['net'])} öre/kWh, excluding VAT. Energy tax follows <a href="/en/guide-energy-tax">the rate for the year</a>.</p>
   <p>These are the same typical values and the same calculation as in <a href="/en/my-day">Calculate your day</a>.</p></details>
  <div class="box2"><h3>Want to calculate your whole day?</h3><p>With <a href="/en/my-day">Calculate your day</a> you can add laundry, dishwashing, showers, cooking, heating and EV charging and see what the whole day is estimated to cost.</p></div>
  <h2 class="h3x">Sources</h2>
  <ul class="src"><li><a href="{ES}" rel="noopener" target="_blank">Swedish Energy Agency – Save energy, simple tips (range for Eco programmes)</a> <small class="sv-src">(source in Swedish)</small></li><li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spot prices by price area (data from ENTSO-E)</a> <small class="sv-src">(source in Swedish)</small></li><li><a href="/en/guide-energy-tax">Din Elvakt – Energy tax on electricity</a></li></ul>
</div></section>
"""
CSS = open(R + 'tools/dag_src/style.css', encoding='utf-8').read() + open(SRC + 'style.css', encoding='utf-8').read()
APP = open(SRC + 'app.js', encoding='utf-8').read()
APP = re.sub(r'(?m)[ \t]+//[^\n]*$', '', re.sub(r'(?m)^[ \t]*//[^\n]*\n', '', APP))

def page(tpl, lang, title, desc, main, T, self_path):
    s = open(R + tpl, encoding='utf-8').read()
    head, rest = s.split('<body>\n', 1)
    nav = re.search(r'<nav class="top">.*?</nav>', rest, re.S).group(0)
    assert 'href="/kalkylatorer" aria-current="page"' in nav or 'href="/en/calculators" aria-current="page"' in nav
    foot = re.search(r'<footer class="ft">.*?</footer>', rest, re.S).group(0)
    tail = rest[rest.index('<script>(function(){var h=location.hash'):]
    old_sv, old_en = ('/dag', '/en/my-day')
    for a, b in [(f'href="/dag" hreflang="sv" lang="sv"', f'href="{SV_PATH}" hreflang="sv" lang="sv"'), (f'href="/en/my-day" hreflang="en" lang="en"', f'href="{EN_PATH}" hreflang="en" lang="en"')]:
        assert nav.count(a) == 1, a; nav = nav.replace(a, b)
    head = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', head, count=1)
    head = re.sub(r'<meta (property="og:description"|name="description") content="[^"]*">', lambda m: f'<meta {m.group(1)} content="{desc}">', head)
    for a, b in [(f'<link rel="canonical" href="{B}{"/dag" if lang == "sv" else "/en/my-day"}">', f'<link rel="canonical" href="{B}{self_path}">'),
                 (f'hreflang="sv" href="{B}/dag"', f'hreflang="sv" href="{B}{SV_PATH}"'), (f'hreflang="en" href="{B}/en/my-day"', f'hreflang="en" href="{B}{EN_PATH}"'),
                 (f'hreflang="x-default" href="{B}/dag"', f'hreflang="x-default" href="{B}{SV_PATH}"')]:
        assert head.count(a) == 1, a; head = head.replace(a, b)
    head = re.sub(r'<style>\n\.intro\{.*?</style>\n', '', head, flags=re.S)  # ta bort dag-sidans egna stil
    head = head.replace('</head>', '<style>\n' + CSS + '</style>\n</head>', 1)
    js = '<script>\n' + APP.replace('/*@@SHARED@@*/', SHARED).replace('/*@@T@@*/', T) + '</script>\n'
    return head + '<body>\n' + nav + '\n\n<main>\n' + main + '</main>\n' + foot + '\n' + js + tail

TITLE_SV = 'Vad kostar det att köra en tvättmaskin? – Din Elvakt'
DESC_SV = 'Se vad det kostar att köra en tvättmaskin med dagens elpris i SE1–SE4, hur mycket el olika program använder och vilken starttid som är billigast.'
TITLE_EN = 'How much does it cost to run a washing machine? – Din Elvakt'
DESC_EN = 'See what it costs to run a washing machine at today’s electricity price in SE1–SE4, how much each programme uses and which start time is cheapest.'
os.makedirs(R + 'en', exist_ok=True)
open(R + SV_PATH.strip('/') + '.html', 'w', encoding='utf-8').write(page('dag.html', 'sv', TITLE_SV, DESC_SV, MAIN_SV, T_SV, SV_PATH))
open(R + EN_PATH.strip('/') + '.html', 'w', encoding='utf-8').write(page('en/my-day.html', 'en', TITLE_EN, DESC_EN, MAIN_EN, T_EN, EN_PATH))
print('Klart:', SV_PATH, EN_PATH, '| kWh', lo, '–', hi, '| tid', DURH, 'h')
