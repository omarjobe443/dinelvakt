# Bygger /apparatkalkylator och /en/appliance-cost-calculator från tools/apparat_src/.
# Påslag, överföringsavgift, energiskatt, priskälla och värdena för diskmaskin och torktumlare hämtas ur
# tools/dag_src/app.js via calc_page.py, så att sidan räknar som "Räkna på din dag".
# Alla normalvärden nedan har en källa. Saknas ett tillförlitligt värde är fältet tomt och användaren fyller i.
# Kör efter build_elbil:  python3 tools/build_apparat.py
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc_page import R, values, sv, en, write
SV_PATH, EN_PATH = '/apparatkalkylator', '/en/appliance-cost-calculator'
V = values('{dish:CFG.dish,dry:CFG.dry,fee:CFG.fee,net:CFG.net}')
DISH, DRY = V['dish'], V['dry']
KETTLE = 4.186 * 90 / 3600

SRC = {
 'tips': ('Energimyndigheten – Spara energi – enkla tips', 'Swedish Energy Agency (Energimyndigheten) – Save energy: simple tips',
          'https://www.energimyndigheten.se/effektiv-energianvandning/hushall/spara-energi-enkla-tips/'),
 'vit': ('Energimyndigheten – Vitvaror', 'Swedish Energy Agency (Energimyndigheten) – White goods',
         'https://www.energimyndigheten.se/effektiv-energianvandning/hushall/nar-du-ska-kopa-nya-produkter/vitvaror/'),
 'motor': ('Energimyndigheten – Använd motorvärmare rätt (broschyr, publicerad hos Östhammars kommun)',
           'Swedish Energy Agency (Energimyndigheten) – Use engine heaters correctly (leaflet, hosted by Östhammar Municipality)',
           'https://osthammar.se/link/b3cc4643d8234954ba3f5c8986f20f54.aspx'),
 'sbuf1': ('SBUF 13866 – Mätning av komfortgolvvärme (2023)', 'SBUF 13866 – Measurement of comfort floor heating (2023)',
           'https://vpp.sbuf.se/Public/Documents/ProjectDocuments/c2d97d11-2bd4-4466-bd5d-d178004331c0/FinalReport/Slutrapport%20SBUF%2013866%20M%C3%A4tning%20av%20komfortgolvv%C3%A4rme%20(2).pdf'),
 'sbuf2': ('SBUF 13208 – Komfortgolvvärme i flerbostadshus (2016)', 'SBUF 13208 – Comfort floor heating in apartment buildings (2016)',
           'https://vpp.sbuf.se/Public/Documents/ProjectDocuments/2a9db9c2-d16f-4952-b903-362a066f8a0b/FinalReport/SBUF%2013208%20Slutrapport%20Komfortgolvv%C3%A4rme%20i%20flerbostadshus%20161111.pdf'),
 'damm': ('EUR-Lex – Kommissionens förordning (EU) nr 666/2013 om ekodesignkrav för dammsugare', 'EUR-Lex – Commission Regulation (EU) No 666/2013 on ecodesign requirements for vacuum cleaners',
          'https://eur-lex.europa.eu/legal-content/SV/ALL/?uri=CELEX%3A32013R0666'),
 'tv': ('Förordning (EU) 2019/2013 om energimärkning av elektroniska skärmar (publicerad av Energimyndigheten)',
        'Regulation (EU) 2019/2013 on energy labelling of electronic displays (published by the Swedish Energy Agency)',
        'https://www.energimyndigheten.se/globalassets/energieffektivisering_/jag-ar-saljare-eller-tillverkare/dokument/produkter-med-krav/tv-apparater/markn_tv_2019-2013_sv.pdf'),
 'ugn': ('Förordning (EU) nr 65/2014 om energimärkning av ugnar och köksfläktar (publicerad av Energimyndigheten)',
         'Regulation (EU) No 65/2014 on energy labelling of ovens and range hoods (published by the Swedish Energy Agency)',
         'https://www.energimyndigheten.se/globalassets/energieffektivisering_/jag-ar-saljare-eller-tillverkare/dokument/produkter-med-krav/koksflaktar-ungar-spishallar-hushall/energimarkning_ugnarkoksflaktar_sv_65-2014.pdf'),
 'router': ('Ericsson Research – Just measure IT! (Malmodin, 2023), mätning i ett hushåll', 'Ericsson Research – Just measure IT! (Malmodin, 2023), measurements in one household',
            'https://www.ericsson.com/4ac286/assets/local/about-ericsson/sustainability-and-corporate-responsibility/documents/2023/malmodin2023-just-measure-it.pdf'),
}

def M(m):  # beräkningsmodell i tabellen
    return {'w': ('Effekt × tid', 'Power × time'), 'thermo': ('Termostatstyrd: effekt × tid × andel av tiden', 'Thermostat-controlled: power × time × share of time'),
            'run': ('kWh per körning', 'kWh per run'), 'yr': ('kWh per år från energimärkningen', 'kWh per year from the energy label'),
            'kettle': ('Energi för att värma vattnet', 'Energy to heat the water')}[m]

# Apparater i den ordning Omar bestämt. Varje typ (v): modell, normalvärden (None = användaren fyller i), standardanvändning,
# texter (sv, en): namn, hjälptext, normalvärde i tabellen, och källor.
A = [
 ('elelement', 'Elelement', 'Electric radiator', [dict(id='elelement', m='thermo', w=None, ex=True, t=8, u='h', n=1, per='d', src=[],
   need=('Fyll i elementets effekt från typskylten, till exempel 1 000 W. Det finns inget normalvärde som passar alla element.',
         'Enter the radiator’s power from its rating plate, for example 1,000 W. There is no typical value that fits every radiator.'),
   val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('varmare', 'Portabel värmare', 'Portable heater', [dict(id='varmare', m='thermo', w=None, ex=True, t=3, u='h', n=1, per='d', src=[],
   need=('Fyll i värmarens effekt från typskylten. Många har flera effektlägen – välj det läge du använder.',
         'Enter the heater’s power from its rating plate. Many have several power settings – choose the one you use.'),
   val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('golvvarme', 'Elektrisk golvvärme', 'Electric underfloor heating', [
   dict(id='golvvarme', n_sv='Badrumsgolv, årsförbrukning', n_en='Bathroom floor, annual use', m='yr', yr=1000, mt=('Egen årsförbrukning eller schablonvärde', 'Your own annual consumption or a standard figure'), src=['sbuf1', 'sbuf2'],
     d=('Normalvärde 1 000 kWh per år för golvvärme i ett badrum, den schablon som används vid energiberäkningar (Sveby). Mätningar i lägenheter gav 327–973 kWh per år, i snitt 617 kWh. Lägre temperatur och tidsstyrning sänker förbrukningen.',
        'Typical value 1,000 kWh per year for underfloor heating in a bathroom, the standard figure used in energy calculations (Sveby). Measurements in apartments gave 327–973 kWh per year, 617 kWh on average. A lower temperature and a timer reduce consumption.'),
     val=('1 000 kWh per år (schablon). Uppmätt i lägenheter: 327–973 kWh, i snitt 617 kWh.', '1,000 kWh per year (standard figure). Measured in apartments: 327–973 kWh, 617 kWh on average.')),
   dict(id='golvvarme-effekt', n_sv='Effekt och tid', n_en='Power and time', m='thermo', w=None, ex=True, t=24, u='h', n=1, per='d', src=[],
     need=('Fyll i golvvärmens effekt, till exempel från installationen eller elritningen. Termostaten slår av och på, så den går inte på full effekt hela tiden.',
           'Enter the underfloor heating’s power, for example from the installation documents. The thermostat switches it on and off, so it does not run at full power the whole time.'),
     val=('Inget normalvärde för effekten. Du fyller i den.', 'No typical value for the power. You enter it.'))]),
 ('motorvarmare', 'Motorvärmare och kupévärmare', 'Engine heater and car interior heater', [
   dict(id='motorvarmare', n_sv='Motorvärmare', n_en='Engine heater', m='w', w=500, t=60, u='min', n=1, per='d', src=['motor'],
     d=('Normalvärde 500 W. En motorvärmare har normalt 400–600 W enligt Energimyndigheten. Effekten står på värmaren.',
        'Typical value 500 W. An engine heater normally draws 400–600 W according to the Swedish Energy Agency. The power is shown on the heater.'),
     val=('500 W (normalt 400–600 W)', '500 W (normally 400–600 W)')),
   dict(id='kupevarmare', n_sv='Kupévärmare', n_en='Interior heater', m='thermo', w=1500, t=30, u='min', n=1, per='d', src=['motor'],
     d=('Normalvärde 1 500 W. En kupévärmare drar normalt ungefär tre gånger så mycket el som en motorvärmare enligt Energimyndigheten. Har den termostat går den inte alltid på full effekt.',
        'Typical value 1,500 W. An interior heater normally uses about three times as much electricity as an engine heater according to the Swedish Energy Agency. If it has a thermostat, it does not always run at full power.'),
     val=('1 500 W (ungefär tre gånger en motorvärmare)', '1,500 W (about three times an engine heater)'))]),
 ('bastu', 'Bastu', 'Sauna', [dict(id='bastu', m='thermo', w=None, ex=True, t=2, u='h', n=1, per='w', src=[],
   need=('Fyll i aggregatets effekt från typskylten. Bastun värms först med full effekt, sedan slår termostaten av och på. Räkna med tiden för uppvärmningen också.',
         'Enter the heater’s power from its rating plate. The sauna first heats at full power, then the thermostat switches on and off. Include the warm-up time.'),
   val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('avfuktare', 'Avfuktare', 'Dehumidifier', [dict(id='avfuktare', m='thermo', w=None, ex=True, t=12, u='h', n=1, per='d', src=[],
   need=('Fyll i avfuktarens effekt från typskylten. Med hygrostat går den bara när luften är fuktig.',
         'Enter the dehumidifier’s power from its rating plate. With a humidistat it only runs when the air is humid.'),
   val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('kylfrys', 'Kyl och frys', 'Fridge and freezer', [
   dict(id='kylfrys', n_sv='Ny kombinerad kyl och frys', n_en='New fridge-freezer', m='yr', yr=200, src=['vit'],
     d=('Normalvärde 200 kWh per år för en ny kombinerad kyl och frys enligt Energimyndigheten. Energimärkningen visar din apparats kWh per år.',
        'Typical value 200 kWh per year for a new combined fridge-freezer according to the Swedish Energy Agency. The energy label shows your appliance’s kWh per year.'),
     val=('200 kWh per år', '200 kWh per year')),
   dict(id='frys', n_sv='Ny frys', n_en='New freezer', m='yr', yr=250, src=['tips'],
     d=('Normalvärde 250 kWh per år för en ny frys enligt Energimyndigheten. Energimärkningen visar din frys kWh per år.',
        'Typical value 250 kWh per year for a new freezer according to the Swedish Energy Agency. The energy label shows your freezer’s kWh per year.'),
     val=('250 kWh per år', '250 kWh per year')),
   dict(id='frys-aldre', n_sv='Frys, cirka 10 år', n_en='Freezer, about 10 years old', m='yr', yr=450, src=['tips'],
     d=('Normalvärde 450 kWh per år. En tio år gammal frys drar cirka 400–500 kWh per år enligt Energimyndigheten.',
        'Typical value 450 kWh per year. A ten-year-old freezer uses about 400–500 kWh per year according to the Swedish Energy Agency.'),
     val=('450 kWh per år (cirka 400–500 kWh)', '450 kWh per year (about 400–500 kWh)'))]),
 ('diskmaskin', 'Diskmaskin', 'Dishwasher', [dict(id='diskmaskin', m='run', kwh=DISH, t=3, u='h', n=1, per='d', src=['tips'],
   d=(f'Beräkningsvärde {sv(DISH)} kWh per disk, som du kan ändra. Energimyndigheten anger 0,5–1,0 kWh för Eco-programmet beroende på ålder och energiklass. {sv(DISH)} kWh är mittpunkten i intervallet, inte ett uppmätt genomsnitt.',
      f'Calculation value {en(DISH)} kWh per load, which you can change. The Swedish Energy Agency gives 0.5–1.0 kWh for the Eco programme depending on age and energy class. {en(DISH)} kWh is the midpoint of the range, not a measured average.'),
   val=(f'{sv(DISH)} kWh per disk, mittpunkten i intervallet 0,5–1,0 kWh (Eco)', f'{en(DISH)} kWh per load, the midpoint of the range 0.5–1.0 kWh (Eco)'))]),
 ('torktumlare', 'Torktumlare', 'Tumble dryer', [dict(id='torktumlare', m='run', kwh=DRY, t=2, u='h', n=3, per='w', src=['tips'],
   d=(f'Beräkningsvärde: {sv(DRY)} kWh per torkning, mittpunkten i Energimyndighetens intervall 1,5–3 kWh. Den verkliga förbrukningen beror på torktumlarens teknik, ålder, program och mängden tvätt. Vill du använda din energimärkning? Räkna på <a href="/vad-kostar-det-att-kora-en-torktumlare">torktumlarsidan</a>.',
      f'Calculation value: {en(DRY)} kWh per drying cycle, the midpoint of the Swedish Energy Agency’s range of 1.5–3 kWh. Actual consumption depends on the dryer’s technology, age, programme and load size. Want to use your energy label? Use the <a href="/en/tumble-dryer-cost">tumble dryer page</a>.'),
   val=(f'{sv(DRY)} kWh per torkning, mittpunkten i intervallet 1,5–3 kWh', f'{en(DRY)} kWh per drying cycle, the midpoint of the range 1.5–3 kWh'))]),
 ('ugn', 'Ugn och spis', 'Oven and hob', [
   dict(id='ugn', n_sv='Ugn', n_en='Oven', m='run', kwh=None, ex=True, t=1, u='h', n=3, per='w', src=['ugn'],
     need=('Fyll i energiförbrukningen per omgång från ugnens energimärkning (kWh/omgång). Märkningen gäller en standardiserad provning – hur länge och hur varmt du lagar mat påverkar.',
           'Enter the energy consumption per cycle from the oven’s energy label (kWh/cycle). The label is based on a standard test – how long and how hot you cook affects the result.'),
     val=('Inget normalvärde. Du fyller i kWh per omgång från energimärkningen.', 'No typical value. You enter kWh per cycle from the energy label.')),
   dict(id='spisplatta', n_sv='Spisplatta', n_en='Hob ring', m='thermo', w=None, ex=True, t=30, u='min', n=1, per='d', src=[],
     need=('Fyll i plattans effekt från typskylten eller bruksanvisningen. När du sänker värmen går plattan inte på full effekt.',
           'Enter the ring’s power from the rating plate or the manual. When you turn the heat down, the ring does not run at full power.'),
     val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('airfryer', 'Airfryer', 'Air fryer', [dict(id='airfryer', m='thermo', w=None, ex=True, t=20, u='min', n=3, per='w', src=[],
   need=('Fyll i effekten från typskylten. Termostaten slår av och på värmen under tillagningen.',
         'Enter the power from the rating plate. The thermostat switches the heat on and off while cooking.'),
   val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('vattenkokare', 'Vattenkokare', 'Kettle', [dict(id='vattenkokare', m='kettle', L=1, t=4, u='min', n=3, per='d', src=[],
   val=(f'{sv(round(KETTLE, 3))} kWh per liter (fysik: vatten från 10 till 100 °C)', f'{en(round(KETTLE, 3))} kWh per litre (physics: water from 10 to 100 °C)'))]),
 ('tv', 'TV', 'TV', [dict(id='tv', m='w', w=None, ex=True, t=3, u='h', n=1, per='d', src=['tv'],
   need=('Fyll i tv:ns effekt. På energimärkningen står kWh per 1 000 timmar – samma siffra är tv:ns genomsnittliga effekt i watt i normalläget.',
         'Enter the TV’s power. The energy label shows kWh per 1,000 hours – the same number is the TV’s average power in watts in normal mode.'),
   val=('Inget normalvärde. Du fyller i effekten (kWh/1 000 h på märkningen = watt).', 'No typical value. You enter the power (kWh/1,000 h on the label = watts).'))]),
 ('spel', 'Speldator och spelkonsol', 'Gaming PC and games console', [dict(id='spel', m='w', w=None, ex=True, t=2, u='h', n=1, per='d', src=[],
   need=('Fyll i effekten, gärna uppmätt med en elmätare i vägguttaget. Effekten skiljer sig mycket mellan spel, menyer och viloläge.',
         'Enter the power, ideally measured with a plug-in power meter. Power varies a lot between games, menus and standby.'),
   val=('Inget normalvärde. Du fyller i effekten.', 'No typical value. You enter the power.'))]),
 ('router', 'Router', 'Router', [dict(id='router', m='w', w=None, t=24, u='h', n=1, per='d', src=['router'], ex=True,
   need=('Fyll i routerns effekt, till exempel från typskylten på nätadaptern eller med en elmätare. Som exempel mättes en router till cirka 9 W i en studie av ett enda svenskt hushåll – din kan dra mer eller mindre.',
         'Enter the router’s power, for example from the rating plate on the power adapter or with a plug-in power meter. As an example, one router measured about 9 W in a study of a single Swedish household – yours may use more or less.'),
   val=('Inget normalvärde. Du fyller i effekten. Exempel: cirka 9 W i ett mätt hushåll.', 'No typical value. You enter the power. Example: about 9 W in one measured household.'))]),
 ('dammsugare', 'Dammsugare', 'Vacuum cleaner', [dict(id='dammsugare', m='w', w=None, t=20, u='min', n=2, per='w', src=['damm'], ex=True,
   need=('Fyll i effekten från typskylten. Enligt EU:s ekodesignkrav ska nya nätanslutna dammsugare sedan 1 september 2017 ha en effekt under 900 W. Det är en gräns, inte ett normalvärde, och äldre dammsugare kan ha högre effekt.',
         'Enter the power from the rating plate. Under EU ecodesign rules, new mains-powered vacuum cleaners must have a power below 900 W since 1 September 2017. This is a limit, not a typical value, and older vacuum cleaners may have a higher power.'),
   val=('Inget normalvärde. Du fyller i effekten. Nya ska ha under 900 W (EU-krav sedan 2017).', 'No typical value. You enter the power. New ones must be below 900 W (EU rule since 2017).'))]),
]

def apps_js(lang):
    i = 0 if lang == 'sv' else 1
    out = []
    for aid, nsv, nen, vs in A:
        vv = []
        for v in vs:
            o = {k: v[k] for k in ('id', 'm', 'w', 'kwh', 'yr', 'L', 't', 'u', 'n', 'per', 'ex') if k in v}
            o['n'] = v.get('n', 1); o['nm'] = v.get('n_' + lang, nsv if lang == 'sv' else nen)
            o['def'] = v['d'][i] if 'd' in v else (KETTLE_H[i] if v['m'] == 'kettle' else '')
            o['need'] = v['need'][i] if 'need' in v else ''
            vv.append(o)
        out.append({'id': aid, 'n': nsv if lang == 'sv' else nen, 'v': vv})
    # i JS heter typens namn x.n i knapparna: byt till nm
    s = json.dumps(out, ensure_ascii=False)
    return 'const APPS=' + s + ';APPS.forEach(a=>a.v.forEach(v=>{v.cnt=v.n;v.n=v.nm}));'

KETTLE_H = (f'Att värma 1 liter vatten från 10 till 100 °C kräver ungefär {sv(round(KETTLE, 3))} kWh. Värmeförluster tillkommer, så verklig förbrukning blir något högre.',
            f'Heating 1 litre of water from 10 to 100 °C takes about {en(round(KETTLE, 3))} kWh. Heat losses come on top, so actual consumption is slightly higher.')

def table(lang):
    i = 0 if lang == 'sv' else 1
    rows = ''
    for aid, nsv, nen, vs in A:
        for v in vs:
            name = (nsv if lang == 'sv' else nen) + (f' – {v["n_" + lang]}' if 'n_' + lang in v else '')
            src = ', '.join(f'<a href="#k-{k}">{SRC[k][i].split(" – ")[0]}</a>' for k in v['src']) or ('Fysik' if v['m'] == 'kettle' and lang == 'sv' else 'Physics' if v['m'] == 'kettle' else 'Ingen – du fyller i' if lang == 'sv' else 'None – you enter it')
            H = ('Så räknar vi', 'Normalvärde', 'Källa') if lang == 'sv' else ('How we calculate', 'Typical value', 'Source')
            rows += f'<tr id="t-{v["id"]}"><th scope="row">{name}</th><td data-l="{H[0]}">{v.get('mt', M(v['m']))[i]}</td><td data-l="{H[1]}">{v["val"][i]}</td><td data-l="{H[2]}">{src}</td></tr>'
    if lang == 'sv':
        rows += '<tr><th scope="row">Tvättmaskin</th><td colspan="3">Egen kalkylator: <a href="/vad-kostar-en-tvattmaskin">Vad kostar det att köra en tvättmaskin?</a></td></tr>'
        rows += '<tr><th scope="row">Elbil</th><td colspan="3">Egen kalkylator: <a href="/vad-kostar-det-att-ladda-en-elbil">Vad kostar det att ladda en elbil?</a></td></tr>'
        head = '<tr><th>Apparat</th><th>Så räknar vi</th><th>Normalvärde</th><th>Källa</th></tr>'
    else:
        rows += '<tr><th scope="row">Washing machine</th><td colspan="3">Separate calculator: <a href="/en/washing-machine-cost">How much does it cost to run a washing machine?</a></td></tr>'
        rows += '<tr><th scope="row">Electric car</th><td colspan="3">Separate calculator: <a href="/en/ev-charging-cost">How much does it cost to charge an electric car?</a></td></tr>'
        head = '<tr><th>Appliance</th><th>How we calculate</th><th>Typical value</th><th>Source</th></tr>'
    return f'<div class="tblw"><table class="wt at"><thead>{head}</thead><tbody>{rows}</tbody></table></div>'

def sources(lang):
    i = 0 if lang == 'sv' else 1
    keys = ['tips', 'vit', 'motor', 'sbuf1', 'sbuf2', 'damm', 'tv', 'ugn', 'router']
    li = ''.join(f'<li id="k-{k}"><a href="{SRC[k][2]}" rel="noopener" target="_blank">{SRC[k][i]}</a>{"" if lang == "sv" or k == "router" else " <small class=\"sv-src\">(source in Swedish)</small>"}</li>' for k in keys)
    li += ('<li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spotpriser per elområde (data från ENTSO-E)</a></li>' if lang == 'sv'
           else '<li><a href="https://www.elprisetjustnu.se/" rel="noopener" target="_blank">elprisetjustnu.se – Spot prices by price area (data from ENTSO-E)</a> <small class="sv-src">(source in Swedish)</small></li>')
    return f'<ul class="src">{li}</ul>'

T_SV = r"""const DLOC='sv-SE',T={hm:(h,m)=>String(h).padStart(2,'0')+'.'+String(m).padStart(2,'0'),when:(d,t)=>`${d} kl. ${t}`,ownHash:'egna',
 modeL:'Hur vill du räkna?',modeApp:'Välj apparat',modeOwn:'Egna värden',appL:'Apparat',varL:'Typ',
 deep:'Tvättmaskin och elbil har egna kalkylatorer: <a href="/vad-kostar-en-tvattmaskin">tvättmaskin</a> och <a href="/vad-kostar-det-att-ladda-en-elbil">elbil</a>.',
 wL:'Effekt, watt',wOwnH:'Står på typskylten eller i bruksanvisningen. 1 000 W = 1 kW.',defH:V=>V.def,wNeedH:V=>V.need,kwhNeedH:V=>V.need,
 kwhL:'kWh per körning',yrL:'kWh per år',LL:'Liter vatten per gång',LH:k=>`Att värma 1 liter vatten från 10 till 100 °C kräver ungefär ${k} kWh. Värmeförluster tillkommer, så verklig förbrukning blir något högre.`,
 tMin:m=>m==='run'?'Programtid, minuter':'Tid per användning, minuter',tH:m=>m==='run'?'Programtid, timmar':'Tid per användning, timmar',
 runTH:'Programtiden påverkar inte hur mycket el som går åt. Den används bara för att fördela elen över rätt kvartar när du väljer datum och tid.',
 nL:'Hur ofta?',perL:'Per',perD:n=>(+n===1?'gång':'gånger')+' per dag',perW:n=>(+n===1?'gång':'gånger')+' per vecka',perM:n=>(+n===1?'gång':'gånger')+' per månad',ex:v=>`t.ex. ${v}`,
 shL:'Andel av tiden på full effekt, % (valfritt)',shH:'Om du vet ungefär hur stor del av tiden termostaten håller värmen på. Lämnar du fältet tomt visar vi ett högsta värde.',
 shOwnH:'Fyll i om apparaten har termostat eller inte går på full effekt hela tiden. Lämnas tomt räknar vi med full effekt.',
 area:'Elområde',pmL:'Vilket elpris?',pmAvg:'Månadens medelpris hittills',pmPrev:'Förra månadens medelpris',pmAt:'Välj datum och tid',pmDay:'Välj datum',dayL:'Datum',startL:'Start',date:'datum',time:'tid',
 errTime:'Ange giltigt datum och tid.',errLong:'Med datum och tid kan du räkna på högst 24 timmar per användning.',errNeed:'Fyll i ett värde.',errRange:(a,b)=>`Ange ett värde mellan ${String(a).replace('.',',')} och ${String(b).replace('.',',')}.`,
 fix:'Fyll i de tomma eller markerade fälten ovan för att se kostnaden.',load:'Hämtar elpriserna…',noMon:'Elpriserna kunde inte hämtas. Försök igen om en stund.',
 missing:'Elpriser saknas för den valda tiden, så kostnaden nedan gäller månadens medelpris. Morgondagens priser brukar publiceras efter kl. 13.',
 perUseL:x=>`Kostnad per användning, ${x}`,perDayL:x=>`Kostnad per dygn, ${x}`,onDay:d=>d,atTime:(s,e)=>`${s}–${e}`,atAvgL:p=>p?'med förra månadens medelpris':'med månadens medelpris hittills',
 upTo:'högst',upNote:'Högsta värde: vi räknar som om apparaten går på full effekt hela tiden. Termostaten gör att den oftast drar mindre. Fyll i andel av tiden för en uppskattning.',
 upOwn:'Gäller om apparaten drar full effekt hela tiden. Har den termostat eller flera effektlägen blir förbrukningen ofta lägre.',
 cost:'Kostnad',sumH:c=>c?'Per dag, månad och år':'Per användning, dag, månad och år',sumAt:p=>p?'Räkneexempel med förra månadens medelpris':'Räkneexempel med månadens medelpris',rUse:'Per användning',rDay:'Per dag',rMon:'Per månad',rYr:'Årsexempel',
 usage:(n,p)=>`${String(n).replace('.',',')} ${+n===1?'gång':'gånger'} per ${p==='d'?'dag':p==='w'?'vecka':'månad'}`,
 span:(a,b,p)=>p?`${a}–${b}, hela förra månaden`:`${a}–${b}`,
 tblNote:(u,o,sp,p)=>`Tabellen räknas med ${u?u+' och ':''}${p?'förra månadens medelspotpris':'månadens medelspotpris hittills'}, ${o}/kWh exkl. moms (${sp}). Månad och år är räkneexempel, inte en prognos.`,
 incH:c=>c?'Vad ingår i kostnaden per dygn?':'Vad ingår i kostnaden per användning?',incE:'El',incSpot:o=>`Spotpris, i snitt ${o}/kWh`,
 incFee:v=>`Elhandlarens påslag, ${v} öre/kWh`,incNet:v=>`Rörlig överföringsavgift, ${v} öre/kWh`,incTax:v=>`Energiskatt, ${v} öre/kWh`,incVat:'Moms 25 %',incTot:'Summa',
 fixed:'Fasta avgifter, som elhandlarens månadsavgift och den fasta nätavgiften, ingår inte.',
 perH:'Elpris:',wholeDay:d=>`hela dygnet ${d}`,
 perAt:(t,o,p)=>`kvartspriserna under hela användningen, ${t}, i snitt ${o}/kWh exkl. moms. Dag, månad och år i tabellen räknas med ${p?'förra månadens medelpris':'månadens medelpris hittills'}.`,
 perAvg:(sp,o,p)=>`enkelt medelvärde av alla kvartspriser ${sp}, ${o}/kWh exkl. moms.${p?' Den 1:a i månaden använder vi hela förra månaden, eftersom det annars finns för få priser.':''} Det är ett räkneexempel, inte en prognos. Priset kan bli både högre och lägre resten av månaden.`,
 assH:'Antaganden',ass:(I,mode)=>{const m=I.V.m,a=[];
  if(m==='w')a.push('Energi = effekt × tid. Vi räknar med att apparaten drar samma effekt hela tiden.');
  if(m==='thermo')a.push('Apparaten styrs av termostat. Energi = effekt × tid × andel av tiden på full effekt. Utan andel räknar vi med full effekt hela tiden, vilket ger ett högsta värde.');
  if(m==='run')a.push('Energi per körning enligt beräkningsvärdet eller energimärkningen. Med datum och tid räknar vi med kvartspriserna under hela programtiden och fördelar elen jämnt över den. I verkligheten går mest el åt när vattnet eller luften värms.');
  if(m==='yr')a.push('Energi per dygn = årsförbrukning ÷ 365, jämnt fördelad över dygnet. Förbrukningen kan variera med årstid och rumstemperatur.');
  if(m==='kettle')a.push('Energi = liter × 0,105 kWh, uppvärmning från 10 till 100 °C. Värmeförluster ingår inte.');
  if(mode==='own')a.push('Du har fyllt i egna värden. Resultatet blir lika bra som uppgifterna.');
  a.push('Per månad = per dag × 365 ÷ 12. Årsexempel = per dag × 365.');
  a.push('Kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms.');
  a.push('Jämförelsen mellan olika tider gäller dig med kvartspris eller timpris. Med rörligt månadspris betalar du månadens medelpris oavsett tid.');return a},
 editH:'Ändra påslag, överföringsavgift och energiskatt',editP:(f,n)=>`Om du inte ändrar något räknar vi med ${f} öre/kWh i påslag och ${n} öre/kWh i rörlig överföringsavgift, båda exklusive moms. Dina egna värden hittar du på elräkningen.`,
 feeL:'Elhandlarens påslag, öre/kWh exkl. moms',netL:'Rörlig överföringsavgift, öre/kWh exkl. moms',taxL:'Energiskatt',taxN:'Normal',taxR:'Nedsatt',
 editSave:'Värdena sparas bara i din webbläsare och används även i Räkna på din dag och de andra kalkylatorerna.',
 src:t=>`Spotpriser från elprisetjustnu.se (data från ENTSO-E), hämtade kl. ${t}.`};"""

T_EN = r"""const DLOC='en-GB',T={hm:(h,m)=>String(h).padStart(2,'0')+':'+String(m).padStart(2,'0'),when:(d,t)=>`${d} ${t}`,ownHash:'own',
 modeL:'How do you want to calculate?',modeApp:'Choose an appliance',modeOwn:'Your own values',appL:'Appliance',varL:'Type',
 deep:'Washing machines and electric cars have their own calculators: <a href="/en/washing-machine-cost">washing machine</a> and <a href="/en/ev-charging-cost">electric car</a>.',
 wL:'Power, watts',wOwnH:'Shown on the rating plate or in the manual. 1,000 W = 1 kW.',defH:V=>V.def,wNeedH:V=>V.need,kwhNeedH:V=>V.need,
 kwhL:'kWh per run',yrL:'kWh per year',LL:'Litres of water each time',LH:k=>`Heating 1 litre of water from 10 to 100 °C takes about ${k} kWh. Heat losses come on top, so actual consumption is slightly higher.`,
 tMin:m=>m==='run'?'Programme time, minutes':'Time per use, minutes',tH:m=>m==='run'?'Programme time, hours':'Time per use, hours',
 runTH:'The programme time does not affect how much electricity is used. It is only used to spread the electricity over the right 15-minute periods when you choose a date and time.',
 nL:'How often?',perL:'Per',perD:n=>(+n===1?'time':'times')+' per day',perW:n=>(+n===1?'time':'times')+' per week',perM:n=>(+n===1?'time':'times')+' per month',ex:v=>`e.g. ${v}`,
 shL:'Share of time at full power, % (optional)',shH:'If you roughly know how much of the time the thermostat keeps the heat on. If you leave it blank, we show a maximum.',
 shOwnH:'Fill in if the appliance has a thermostat or does not run at full power the whole time. If left blank, we assume full power.',
 area:'Price area',pmL:'Which electricity price?',pmAvg:'This month’s average so far',pmPrev:'Last month’s average',pmAt:'Choose date and time',pmDay:'Choose date',dayL:'Date',startL:'Start',date:'date',time:'time',
 errTime:'Enter a valid date and time.',errLong:'With a date and time you can calculate at most 24 hours per use.',errNeed:'Enter a value.',errRange:(a,b)=>`Enter a value between ${a} and ${b}.`,
 fix:'Fill in the empty or highlighted fields above to see the cost.',load:'Fetching electricity prices…',noMon:'The electricity prices could not be fetched. Please try again in a moment.',
 missing:'Electricity prices are missing for the chosen time, so the cost below uses this month’s average price. Tomorrow’s prices are usually published after 13:00.',
 perUseL:x=>`Cost per use, ${x}`,perDayL:x=>`Cost per day, ${x}`,onDay:d=>d,atTime:(s,e)=>`${s}–${e}`,atAvgL:p=>p?'at last month’s average price':'at this month’s average price so far',
 upTo:'at most',upNote:'Maximum: we calculate as if the appliance runs at full power the whole time. The thermostat means it usually uses less. Enter the share of time for an estimate.',
 upOwn:'Applies if the appliance draws full power the whole time. If it has a thermostat or several power settings, consumption is often lower.',
 cost:'Cost',sumH:c=>c?'Per day, month and year':'Per use, day, month and year',sumAt:p=>p?'Worked example at last month’s average price':'Worked example at this month’s average price',rUse:'Per use',rDay:'Per day',rMon:'Per month',rYr:'Example year',
 usage:(n,p)=>`${n} ${+n===1?'time':'times'} per ${p==='d'?'day':p==='w'?'week':'month'}`,
 span:(a,b,p)=>p?`${a}–${b}, the whole of last month`:`${a}–${b}`,
 tblNote:(u,o,sp,p)=>`The table uses ${u?u+' and ':''}${p?'last month’s average spot price':'this month’s average spot price so far'}, ${o}/kWh excl. VAT (${sp}). Month and year are worked examples, not a forecast.`,
 incH:c=>c?'What is included in the cost per day?':'What is included in the cost per use?',incE:'Electricity',incSpot:o=>`Spot price, average ${o}/kWh`,
 incFee:v=>`Supplier mark-up (påslag), ${v} öre/kWh`,incNet:v=>`Variable transmission fee (överföringsavgift), ${v} öre/kWh`,incTax:v=>`Energy tax (energiskatt), ${v} öre/kWh`,incVat:'VAT 25%',incTot:'Total',
 fixed:'Fixed fees, such as the supplier’s monthly fee and the fixed grid fee, are not included.',
 perH:'Electricity price:',wholeDay:d=>`the whole day ${d}`,
 perAt:(t,o,p)=>`the 15-minute prices during the whole use, ${t}, average ${o}/kWh excl. VAT. Day, month and year in the table use ${p?'last month’s average price':'this month’s average price so far'}.`,
 perAvg:(sp,o,p)=>`simple average of all 15-minute prices ${sp}, ${o}/kWh excl. VAT.${p?' On the 1st of the month we use the whole of last month, because there are otherwise too few prices.':''} It is a worked example, not a forecast. The price may be higher or lower for the rest of the month.`,
 assH:'Assumptions',ass:(I,mode)=>{const m=I.V.m,a=[];
  if(m==='w')a.push('Energy = power × time. We assume the appliance draws the same power the whole time.');
  if(m==='thermo')a.push('The appliance is thermostat-controlled. Energy = power × time × share of time at full power. Without a share, we assume full power the whole time, which gives a maximum.');
  if(m==='run')a.push('Energy per run from the calculation value or the energy label. With a date and time we use the 15-minute prices for the whole programme time and spread the electricity evenly over it. In reality most electricity is used while water or air is being heated.');
  if(m==='yr')a.push('Energy per day = annual consumption ÷ 365, spread evenly over the day. Consumption can vary with the season and room temperature.');
  if(m==='kettle')a.push('Energy = litres × 0.105 kWh, heating from 10 to 100 °C. Heat losses are not included.');
  if(mode==='own')a.push('You have entered your own values. The result is only as good as the figures.');
  a.push('Per month = per day × 365 ÷ 12. Example year = per day × 365.');
  a.push('Cost per kWh = (spot price + mark-up + variable transmission fee + energy tax) × 1.25 for VAT.');
  a.push('The comparison between different times applies if you have a quarter-hourly or hourly price (kvartspris or timpris). With a variable monthly price (rörligt månadspris), you pay the month’s average price whatever the time.');return a},
 editH:'Change mark-up, transmission fee and energy tax',editP:(f,n)=>`Unless you change anything, we use a mark-up of ${f} öre/kWh and a variable transmission fee of ${n} öre/kWh, both excluding VAT. You can find your own figures on your electricity bill.`,
 feeL:'Supplier mark-up, öre/kWh excl. VAT',netL:'Variable transmission fee, öre/kWh excl. VAT',taxL:'Energy tax',taxN:'Standard',taxR:'Reduced',
 editSave:'The values are only saved in your browser and are also used in Calculate your day and the other calculators.',
 src:t=>`Spot prices from elprisetjustnu.se (data from ENTSO-E), fetched at ${t}.`};"""

MAIN_SV = f"""<section class="band"><div class="wrap">
  <h1>Vad kostar dina elapparater att använda?</h1>
  <p class="intro">Välj en apparat eller fyll i egna värden och se hur mycket el den använder och vad det kostar per gång, per dag, per månad och per år med elpriset i ditt elområde.</p>
  <div id="acalc" aria-live="polite"><noscript><p class="warn3">Kalkylen behöver JavaScript för att hämta elpriserna. Tabellen nedan visar normalvärdena.</p></noscript></div>
  <h2 class="h3x">Apparater och normalvärden</h2>
  <p>Tabellen visar alla apparater i kalkylatorn, hur vi räknar och vilka normalvärden vi använder. Där det saknas ett tillförlitligt normalvärde fyller du själv i effekten eller förbrukningen, till exempel från typskylten eller energimärkningen.</p>
  {table('sv')}
  <details class="more"><summary>Så har vi räknat</summary>
   <p><b>Effekt × tid:</b> för apparater som drar ungefär samma effekt hela tiden, till exempel tv och motorvärmare. 1 000 W i en timme = 1 kWh.</p>
   <p><b>Termostatstyrda apparater:</b> element, värmare, bastu, golvvärme, airfryer och liknande går inte på full effekt hela tiden. Vi räknar därför effekt × tid × andel av tiden på full effekt. Om du inte vet andelen visar vi ett högsta värde.</p>
   <p><b>kWh per körning:</b> diskmaskin, torktumlare och ugn har olika faser i programmet. Därför räknar vi med förbrukningen per körning och inte med märkeffekten.</p>
   <p><b>kWh per år:</b> kyl och frys går dygnet runt med kompressorn av och på. Energimärkningen visar förbrukningen per år, som vi delar på 365 dagar.</p>
   <p><b>Elpris:</b> kostnad per kWh = (spotpris + påslag + rörlig överföringsavgift + energiskatt) × 1,25 i moms. Väljer du datum och tid använder vi de riktiga kvartspriserna. Annars använder vi månadens medelpris hittills, som ett räkneexempel och inte en prognos. Om du inte fyller i egna värden räknar vi med {sv(V['fee'])} öre/kWh i påslag och {sv(V['net'])} öre/kWh i rörlig överföringsavgift, exklusive moms. Energiskatten följer <a href="/guide-energiskatt">skattesatsen för året</a>.</p>
  </details>
  <div class="box2"><h3>Vill du räkna på hela dagen?</h3><p>Med <a href="/dag">Räkna på din dag</a> ser du vad uppvärmning, varmvatten, maskiner, matlagning och elbil beräknas kosta tillsammans. Fler kalkylatorer finns på <a href="/kalkylatorer">Kalkylatorer</a>.</p></div>
  <h2 class="h3x">Källor</h2>
  {sources('sv')}
</div></section>
"""
MAIN_EN = f"""<section class="band"><div class="wrap">
  <h1>How much do your electrical appliances cost to run?</h1>
  <p class="intro">Choose an appliance or enter your own values and see how much electricity it uses and what it costs per use, per day, per month and per year at the electricity price in your price area (elområde).</p>
  <p class="note">Swedish terms are shown in parentheses to help you recognise them on your electricity bill.</p>
  <div id="acalc" aria-live="polite"><noscript><p class="warn3">The calculator needs JavaScript to fetch the electricity prices. The table below shows the typical values.</p></noscript></div>
  <h2 class="h3x">Appliances and typical values</h2>
  <p>The table shows every appliance in the calculator, how we calculate and which typical values we use. Where there is no reliable typical value, you enter the power or consumption yourself, for example from the rating plate or the energy label.</p>
  {table('en')}
  <details class="more"><summary>How we calculate</summary>
   <p><b>Power × time:</b> for appliances that draw roughly the same power the whole time, such as a TV or an engine heater. 1,000 W for one hour = 1 kWh.</p>
   <p><b>Thermostat-controlled appliances:</b> radiators, heaters, saunas, underfloor heating, air fryers and similar do not run at full power the whole time. We therefore calculate power × time × share of time at full power. If you do not know the share, we show a maximum.</p>
   <p><b>kWh per run:</b> dishwashers, tumble dryers and ovens have different phases in their programmes. We therefore use the consumption per run, not the rated power.</p>
   <p><b>kWh per year:</b> fridges and freezers run around the clock with the compressor switching on and off. The energy label shows the consumption per year, which we divide by 365 days.</p>
   <p><b>Electricity price:</b> cost per kWh = (spot price + mark-up + variable transmission fee + energy tax) × 1.25 for VAT. If you choose a date and time, we use the actual 15-minute prices. Otherwise we use this month’s average price so far, as a worked example and not a forecast. Unless you enter your own figures, we use a mark-up of {en(V['fee'])} öre/kWh and a variable transmission fee of {en(V['net'])} öre/kWh, excluding VAT. Energy tax follows <a href="/en/guide-energy-tax">the rate for the year</a>.</p>
  </details>
  <div class="box2"><h3>Want to calculate your whole day?</h3><p>With <a href="/en/my-day">Calculate your day</a> you can see what heating, hot water, appliances, cooking and EV charging are estimated to cost together. More calculators are available under <a href="/en/calculators">Calculators</a>.</p></div>
  <h2 class="h3x">Sources</h2>
  {sources('en')}
</div></section>
"""
APP = open(R + 'tools/apparat_src/app.js', encoding='utf-8').read()
TITLE_SV = 'Vad kostar dina elapparater att använda? – Din Elvakt'
DESC_SV = 'Räkna ut vad elelement, golvvärme, bastu, kyl och frys, diskmaskin, tv och andra apparater kostar per gång, dag, månad och år med elpriset i SE1–SE4.'
TITLE_EN = 'How much do your electrical appliances cost to run? – Din Elvakt'
DESC_EN = 'Work out what radiators, underfloor heating, saunas, fridges, dishwashers, TVs and other appliances cost per use, day, month and year at the price in SE1–SE4.'
CSS = ('.dt{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:8px}.lab{display:block;font-weight:600;margin:0 0 6px}'
       '#acalc .fgrid .full{grid-column:1/-1}#acalc select{font:16px Archivo,sans-serif;width:100%;min-height:44px;padding:0 10px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink)}'
       'input[type=date]{font:16px Archivo,sans-serif;width:100%;min-height:44px;padding:0 10px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink)}'
       '.info{margin-top:14px;padding:12px 16px;border-radius:12px;border:1px solid var(--line);background:color-mix(in srgb,var(--cold) 10%,var(--panel));font-size:15px}'
       '.dt.nper{grid-template-columns:minmax(0,1fr) minmax(0,1.6fr)}.res .ro .note{color:#dbe7e0!important;opacity:1}.box2 ul{margin:6px 0 0;padding-left:20px}.box2 li{margin:4px 0}'
       '.wt.at td,.wt.at th{vertical-align:top}'
       '@media(max-width:640px){.wt.at thead{display:none}.wt.at,.wt.at tbody,.wt.at tr,.wt.at th,.wt.at td{display:block;width:auto}.wt.at tr{padding:10px 0;border-bottom:1px solid var(--line)}'
       '.wt.at th,.wt.at td{border:0;padding:2px 12px;text-align:left}.wt.at td[data-l]::before{content:attr(data-l) ": ";font-weight:600;color:var(--mute)}}')
write(SV_PATH, EN_PATH, (TITLE_SV, DESC_SV, MAIN_SV, APP.replace('/*@@APPS@@*/', apps_js('sv')), T_SV, CSS),
      (TITLE_EN, DESC_EN, MAIN_EN, APP.replace('/*@@APPS@@*/', apps_js('en')), T_EN, CSS))
print('Klart:', SV_PATH, EN_PATH, '| apparater', len(A), '| typer', sum(len(v) for *_, v in A))
