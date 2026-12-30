# Register över Din Elvakts kalkylatorer, för samlingssidan /kalkylatorer (och /en/calculators).
# Lägg till en rad här när en ny kalkylator byggs. Kortet visas bara om sidans fil finns,
# alltså först när kalkylatorn faktiskt är publicerad i repot.
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'

CATS = [('hem', 'Hela hemmet', 'Your whole home'),
        ('app', 'Apparater och aktiviteter', 'Appliances and activities'),
        ('sol', 'Solceller och batteri', 'Solar panels and batteries'),
        ('pris', 'Elpris och elavtal', 'Electricity prices and contracts')]

# cat, sökväg (svensk), fil som måste finnas, svensk titel, svensk text, engelsk titel, engelsk text, huvudval
CALCS = [
 ('hem', '/dag', 'dag.html', 'Räkna på din dag',
  'Se vad hela hemmet beräknas använda och kosta i dag: uppvärmning, varmvatten, maskiner, matlagning och elbil.',
  'Calculate your day',
  'See what your whole home is estimated to use and cost today: heating, hot water, appliances, cooking and EV charging.', True),
 ('hem', '/idag#manad', 'idag.html', 'Månadskalkylen',
  'Uppskatta månadens rörliga elkostnad utifrån din förbrukning och se hur mycket du kan sänka den.',
  'Monthly calculator',
  'Estimate this month’s variable electricity cost from your consumption and see how much you could lower it.', False),
 ('app', '/vad-kostar-en-tvattmaskin', 'vad-kostar-en-tvattmaskin.html', 'Vad kostar det att köra en tvättmaskin?',
  'Kostnad per tvätt med dagens elpris, för varje program och elområde, och billigaste starttid.',
  'How much does it cost to run a washing machine?',
  'Cost per wash at today’s electricity price, for each programme and price area, and the cheapest start time.', False),
 ('app', '/vad-kostar-det-att-ladda-en-elbil', 'vad-kostar-det-att-ladda-en-elbil.html', 'Vad kostar det att ladda en elbil?',
  'Kostnad för laddning hemma med dagens elpris, per mil och elområde, och hur mycket smart laddning sparar.',
  'How much does it cost to charge an electric car?',
  'Cost of charging at home at today’s electricity price, per 10 km and price area, and how much smart charging saves.', False),
 ('app', '/vad-kostar-det-att-kora-en-diskmaskin', 'vad-kostar-det-att-kora-en-diskmaskin.html', 'Vad kostar det att köra en diskmaskin?',
  'Kostnad per disk med dagens elpris, billigaste starttid och besparing för hela diskprogrammet.',
  'How much does it cost to run a dishwasher?',
  'Cost per load at today’s electricity price, the cheapest start time and the saving for the whole programme.', False),
 ('app', '/vad-kostar-det-att-kora-en-torktumlare', 'vad-kostar-det-att-kora-en-torktumlare.html', 'Vad kostar det att köra en torktumlare?',
  'Kostnad per torkning utifrån din energimärkning, billigaste starttid och besparing.',
  'How much does it cost to run a tumble dryer?',
  'Cost per drying cycle based on your energy label, the cheapest start time and the saving.', False),
 ('app', '/apparatkalkylator', 'apparatkalkylator.html', 'Vad kostar dina elapparater att använda?',
  'Kostnad per gång, dag, månad och år för elelement, golvvärme, bastu, kyl och frys, diskmaskin, tv och fler apparater.',
  'How much do your electrical appliances cost to run?',
  'Cost per use, day, month and year for radiators, underfloor heating, saunas, fridges, dishwashers, TVs and more.', False),
 ('sol', '/sol-och-batterikollen', 'sol-och-batterikollen.html', 'Sol- och batterikollen (beta)',
  'Räkna på solceller och batteri utifrån din offert: produktion, egen användning, besparing och om batteriet är värt merkostnaden.',
  'Solar and battery check (beta)',
  'Work out solar panels and a battery from your quote: production, self-use, savings and whether the battery is worth the extra cost.', False),
 ('pris', '/idag', 'idag.html', 'Dagens elpris',
  'Elpriset kvart för kvart i SE1–SE4 och när elen är billigast i dag och i morgon.',
  'Today’s electricity price',
  'The electricity price for each 15-minute period in SE1–SE4, and when electricity is cheapest today and tomorrow.', False),
 ('pris', '/avtal', 'avtal.html', 'Kolla ditt elavtal',
  'Se vad du betalar med ditt elavtal och vad du kan spara. Du kan använda din egen förbrukningsfil.',
  'Check your electricity contract',
  'See what you pay with your electricity contract and how much you could save. You can use your own consumption file.', False),
 ('pris', '/guide-hogkostnadsskydd', 'guide-hogkostnadsskydd.html', 'Högkostnadsskyddet',
  'Se hur månadens snittpris i ditt elområde ligger till mot gränsen för högkostnadsskyddet.',
  'Price support (högkostnadsskydd)',
  'See how this month’s average price in your price area compares with the price support threshold.', False),
]

SV = dict(title='Kalkylatorer', desc='Alla kalkylatorer från Din Elvakt: räkna på hela hemmet, enskilda apparater, dagens elpris och ditt elavtal. Gratis och utan konto.',
          lead='Välj vad du vill räkna på. Alla kalkylatorer är gratis och kräver inget konto.', open='Öppna kalkylatorn →', main='Börja här')
EN = dict(title='Calculators', desc='All calculators from Din Elvakt: work out costs for your whole home, single appliances, today’s electricity price and your contract. Free, no account needed.',
          lead='Choose what you want to calculate. All calculators are free and need no account.', open='Open the calculator →', main='Start here')

# Kort som byter text från ett visst datum (svensk tid). Sidan ligger kvar på samma adress.
# Byggs sidan efter datumet visas bara den nya texten; före datumet byter ett litet skript texten i webbläsaren.
LATER = {
 '/guide-hogkostnadsskydd': ('2027-01-01', 'Högkostnadsskydd 2026',
   'Kontrollera om ditt elområde omfattades och uppskatta ersättningen för stödperioden.',
   'Price support 2026 (högkostnadsskydd)',
   'Check whether your price area was covered and estimate the compensation for the support period.'),
}
SWAP_JS = ("<script>(function(){var d=new Date().toLocaleDateString('sv-SE',{timeZone:'Europe/Stockholm'});"
           "document.querySelectorAll('[data-byt]').forEach(function(c){if(d>=c.dataset.byt){c.querySelectorAll('[data-v]').forEach(function(e){e.hidden=e.dataset.v==='nu'})}})})();</script>")

def _today():
    import datetime, zoneinfo
    return datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Stockholm')).date().isoformat()

def _card(c):
    top = '<div class="ck">' + SV['main'] + '</div>' if c[7] else ''
    L = LATER.get(c[1]); attr = ''
    if L and _today() >= L[0]:
        txt = f'<h3>{L[1]}</h3><p>{L[2]}</p>'
    elif L:
        attr = f' data-byt="{L[0]}"'
        txt = f'<h3 data-v="nu">{c[3]}</h3><p data-v="nu">{c[4]}</p><h3 data-v="sen" hidden>{L[1]}</h3><p data-v="sen" hidden>{L[2]}</p>'
    else:
        txt = f'<h3>{c[3]}</h3><p>{c[4]}</p>'
    return f'<a class="ccard{" main" if c[7] else ""}" href="{c[1]}"{attr}>{top}{txt}<div class="go">{SV["open"]}</div></a>'

def live():
    return [c for c in CALCS if os.path.exists(R + c[2])]

def body():
    L = live()
    s = f'<main class="wrap wide">\n<h1>{SV["title"]}</h1>\n<p class="lead">{SV["lead"]}</p>\n'
    for k, sv, en in CATS:
        cs = [c for c in L if c[0] == k]
        if not cs: continue
        s += f'<h2 class="ch">{sv}</h2>\n<div class="cgrid">' + ''.join(_card(c) for c in cs) + '</div>\n'
    return s + (SWAP_JS if 'data-byt=' in s else '') + '</main>'

CSS = ('<style>.ch{font-size:clamp(22px,2.6vw,28px);margin:34px 0 12px}'
       '.cgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}'
       '.ccard{display:flex;flex-direction:column;gap:6px;padding:18px 20px;border:1px solid var(--line);border-radius:14px;background:var(--panel);color:var(--ink);text-decoration:none;min-height:100%}'
       '.ccard:hover,.ccard:focus-visible{border-color:var(--ok)}.ccard h3{margin:0;font-size:19px;line-height:1.2}.ccard p{margin:0;color:var(--mute);font-size:15px}'
       '.ccard .go{margin-top:auto;padding-top:8px;font-style:normal;font-weight:700;color:var(--ok)}'
       '.ccard .ck{font-weight:700;font-size:12.5px;text-transform:uppercase;letter-spacing:.04em;color:var(--ok)}'
       '.ccard.main{border-color:var(--ok);box-shadow:inset 0 0 0 1px var(--ok)}</style>')

def tm_pairs():
    P = [(SV['title'] + ' – Din Elvakt', EN['title'] + ' – Din Elvakt'), (SV['title'], EN['title']), (SV['desc'], EN['desc']),
         (SV['lead'], EN['lead']), (SV['open'], EN['open']), (SV['main'], EN['main'])]
    P += [(sv, en) for k, sv, en in CATS]
    for c in CALCS:
        P += [(c[3], c[5]), (c[4], c[6])]
    for L in LATER.values():
        P += [(L[1], L[3]), (L[2], L[4])]
    return P
