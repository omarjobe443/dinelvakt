# Bygger intressesidan för Sol- och batterikollen och tacksidan, på svenska och engelska:
#   /sol-och-batterikollen        /en/solar-battery-check
#   /sol-och-batterikollen-tack   /en/solar-battery-check-thanks
# Sidorna har noindex, ligger inte i menyn och hoppas över i sajtkartan (gen_guide.py hoppar över noindex-sidor).
# Sidhuvud, meny och sidfot tas från om.html / en/about.html. Kör efter gen_guide/make_en:  python3 tools/build_solkollen.py
#
# Mätning: Vercel Web Analytics räknar sidvisningar. En genomförd anmälan mäts som en sidvisning på tacksidan.
# E-postadressen skickas bara med POST till /api/intresse och hamnar aldrig i en adress (URL) som analysverktyget ser.
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
B = 'https://www.dinelvakt.se'
SV, EN = '/sol-och-batterikollen', '/en/solar-battery-check'
SV_T, EN_T = '/sol-och-batterikollen-tack', '/en/solar-battery-check-thanks'
# Samma version av samtyckestexten som funktionen kräver (en enda källa: api/intresse.js)
CONSENT = re.search(r"CONSENT_VERSION = '([^']+)'", open(R + 'api/intresse.js', encoding='utf-8').read()).group(1)

CSS = """
.kicker{display:inline-block;margin:0 0 10px;padding:4px 10px;border-radius:999px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:color-mix(in srgb,var(--brand) 14%,transparent);color:light-dark(#075c3d,#2fd38a)}
.note{border-left:4px solid var(--brand);background:var(--panel);border-radius:0 12px 12px 0;padding:14px 18px;margin:22px 0}
.note p{margin:0}
.wrap h2{margin-top:36px}
.wrap ul.check{padding-left:22px}.wrap ul.check li{margin:6px 0}
.signup{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:clamp(18px,3vw,28px);margin:34px 0}
.signup h2{margin:0 0 8px}
.signup label{display:block;font-weight:700;margin:16px 0 6px}
.signup .row{display:flex;flex-wrap:wrap;gap:10px}
.signup input[type=email]{flex:1 1 240px;min-width:0;min-height:48px;padding:0 14px;border-radius:10px;border:1px solid var(--mute);background:var(--bg);color:var(--ink);font:inherit}
.signup input[type=email]:focus-visible,.signup button:focus-visible{outline:3px solid var(--brand);outline-offset:2px}
.signup input[aria-invalid=true]{border-color:var(--err)}
.signup button{min-height:48px;padding:0 22px;border-radius:12px;border:0;background:#0f7a55;color:#fff;font:inherit;font-weight:700;cursor:pointer}
.signup button[disabled]{opacity:.6;cursor:wait}
.signup .small{font-size:15px;color:var(--mute);margin:12px 0 0}
.signup .msg{margin:12px 0 0;font-weight:600}
.signup .msg.err{color:var(--err)}
.hp{position:absolute!important;left:-10000px;width:1px;height:1px;overflow:hidden}
:root{--err:light-dark(#b42318,#ff8f80)}
"""

TXT = {
 'sv': dict(
  title='Sol- och batterikollen – under utveckling',
  desc='Vi bygger en oberoende kalkyl som hjälper villaägare att förstå om solceller, batteri eller båda verkar rimligt – innan de pratar med en säljare.',
  kicker='Under utveckling',
  h1='Sol- och batterikollen',
  lead='Funderar du på solceller eller batteri men vill förstå investeringen innan du pratar med en säljare? Vi bygger en oberoende kalkyl för villaägare som jämför tre alternativ: inga solceller, solceller och solceller med batteri.',
  note='<p><b>Kalkylen finns inte än.</b> Lämna din e-postadress nedan om du vill få veta när den går att testa.</p>',
  h_get='Det här ska kalkylen visa',
  get=['ungefär hur stor del av taket som kan användas och hur många paneler som får plats',
       'en rimlig storlek på anläggningen',
       'hur mycket el panelerna kan producera under ett år',
       'möjlig besparing och återbetalningstid',
       'en jämförelse mellan solceller och solceller med batteri',
       'frågor att ställa till installatören'],
  h_how='Så är det tänkt att fungera',
  how=['<p>Du fyller i postnummer, elområde och hur mycket el hushållet använder per år. Sedan beskriver du taket: riktning, lutning, ungefärlig användbar yta och om det skuggas. Har du fått en offert kan du lägga in priset. Du behöver inte ange din adress.</p>',
       '<p>Produktionen planeras att beräknas med PVGIS, EU-kommissionens öppna verktyg för solelsberäkningar, utifrån var huset ligger och hur taket är vänt. Resultatet visas som intervall, eftersom väder, elpriser och förbrukning varierar från år till år.</p>'],
  h_ind='Utan säljsamtal',
  ind='<p>Kalkylen är inte kopplad till någon installatör, och du får inga säljsamtal. Dina uppgifter säljs inte och lämnas inte till installatörer.</p><p>Din Elvakt är skapad av energiingenjör Omar Jobe, med utbildning och erfarenhet inom solceller och batterilagring. Din Elvakt säljer inte solceller eller batterier och får ingen provision från installatörer. <a href="/om">Läs mer om Din Elvakt.</a></p>',
  h_form='Vill du testa kalkylen när den är klar?',
  label='E-postadress', btn='Jag vill testa kalkylen',
  hp='Lämna det här fältet tomt',
  small='Vi använder bara adressen för att meddela när kalkylen kan testas. Inga nyhetsbrev eller säljsamtal. Adressen raderas efter meddelandet eller senast efter sex månader. <a href="/integritet">Läs mer i integritetstexten.</a>',
  e_empty='Skriv din e-postadress.', e_bad='Kontrollera e-postadressen. Den ser inte ut att vara rätt skriven.',
  e_closed='Anmälan är inte öppen ännu. Försök igen senare.', e_net='Något gick fel. Kontrollera anslutningen och försök igen.',
  e_many='För många försök. Vänta en stund och försök igen.', sending='Skickar…',
  t_title='Tack för din anmälan',
  t_desc='Tack för att du vill testa Sol- och batterikollen.',
  t_h1='Tack! Vi hör av oss',
  t_body='<p class="lead">Vi mejlar dig när Sol- och batterikollen går att testa. Adressen används inte till något annat.</p><p>Ångrar du dig kan du mejla <a href="mailto:dinelvakt@gmail.com">dinelvakt@gmail.com</a>, så raderar vi adressen.</p><p>Under tiden kan du <a href="/idag">se dagens elpris</a> eller <a href="/avtal">kolla ditt elavtal</a>.</p>',
 ),
 'en': dict(
  title='Solar and battery check – in development',
  desc='We are building an independent calculator to help homeowners in Sweden understand whether solar panels, a battery or both seem worthwhile – before talking to a salesperson.',
  kicker='In development',
  h1='Solar and battery check',
  lead='Thinking about solar panels or a battery but want to understand the investment before you talk to a salesperson? We are building an independent calculator for homeowners that compares three options: no solar, solar panels, and solar panels with a battery.',
  note='<p><b>The calculator is not available yet.</b> Leave your email address below if you want to know when you can try it.</p>',
  h_get='What the calculator will show',
  get=['roughly how much of your roof can be used and how many panels fit',
       'a reasonable system size',
       'how much electricity the panels could produce in a year',
       'possible savings and payback time',
       'a comparison between solar panels and solar panels with a battery',
       'questions to ask the installer'],
  h_how='How it is meant to work',
  how=['<p>You enter your postcode, price area (elområde) and how much electricity your household uses per year. Then you describe the roof: direction, pitch, approximate usable area and whether it is shaded. If you have a quote, you can add the price. You do not need to give your address.</p>',
       '<p>Production is planned to be calculated with PVGIS, the European Commission’s open tool for solar power estimates, based on where the house is and which way the roof faces. Results are shown as ranges, since weather, electricity prices and consumption vary from year to year.</p>'],
  h_ind='No sales calls',
  ind='<p>The calculator is not linked to any installer, and you will not get sales calls. Your details are not sold and not passed on to installers.</p><p>Din Elvakt was created by energy engineer Omar Jobe, who has training and experience in solar panels and battery storage. Din Elvakt does not sell solar panels or batteries and receives no commission from installers. <a href="/en/about">Read more about Din Elvakt.</a></p>',
  h_form='Want to try the calculator when it is ready?',
  label='Email address', btn='I want to try the calculator',
  hp='Leave this field empty',
  small='We only use your address to let you know when the calculator can be tested. No newsletters or sales calls. The address is deleted after that message, or after six months at the latest. <a href="/en/privacy">Read more in our privacy notice.</a>',
  e_empty='Enter your email address.', e_bad='Check the email address. It does not look quite right.',
  e_closed='Sign-up is not open yet. Please try again later.', e_net='Something went wrong. Check your connection and try again.',
  e_many='Too many attempts. Please wait a moment and try again.', sending='Sending…',
  t_title='Thanks for signing up',
  t_desc='Thanks for wanting to try the solar and battery check.',
  t_h1='Thanks! We will be in touch',
  t_body='<p class="lead">We will email you when the solar and battery check can be tested. Your address will not be used for anything else.</p><p>If you change your mind, email <a href="mailto:dinelvakt@gmail.com">dinelvakt@gmail.com</a> and we will delete your address.</p><p>In the meantime, you can <a href="/en/today">see today’s electricity price</a> or <a href="/en/contract-check">check your electricity contract</a>.</p>',
 ),
}

JS = r"""(function(){var f=document.getElementById('signup');if(!f)return;var E=@@E@@,i=f.querySelector('input[type=email]'),m=document.getElementById('signup-msg'),b=f.querySelector('button'),t=f.querySelector('input[name=t]');
f.noValidate=true;t.value=String(Date.now());
var q=new URLSearchParams(location.search).get('fel');if(q&&E[q]){show(E[q]);if(q==='bad'||q==='empty')i.setAttribute('aria-invalid','true')}
function show(s){m.textContent=s;m.className='msg'+(s?' err':'')}
i.addEventListener('input',function(){if(i.getAttribute('aria-invalid')){i.removeAttribute('aria-invalid');show('')}});
f.addEventListener('submit',function(ev){ev.preventDefault();var v=i.value.trim();
 if(!v){i.setAttribute('aria-invalid','true');show(E.empty);i.focus();return}
 if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)||v.length>254){i.setAttribute('aria-invalid','true');show(E.bad);i.focus();return}
 b.disabled=true;var old=b.textContent;b.textContent=E.sending;m.className='msg';m.textContent='';
 fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({email:v,lang:f.elements['lang'].value,v:f.elements['v'].value,t:t.value,webbplats:f.elements['webbplats'].value})})
 .then(function(r){return r.json().catch(function(){return{}}).then(function(j){return{ok:r.ok,j:j}})})
 .then(function(x){if(x.ok&&x.j.ok){location.assign(f.dataset.thanks);return}var k=x.j.error||'net';if(k==='bad'||k==='empty'){i.setAttribute('aria-invalid','true');i.focus()}show(E[k]||E.net);b.disabled=false;b.textContent=old})
 .catch(function(){show(E.net);b.disabled=false;b.textContent=old})})})();"""

def frame(lang, self_path, sv_path, en_path, title, desc):
    s = open(R + ('om.html' if lang == 'sv' else 'en/about.html'), encoding='utf-8').read()
    head, rest = s.split('<body>', 1)
    om, about = '/om', '/en/about'
    head = re.sub(r'<title>[^<]*</title>', f'<title>{title} – Din Elvakt</title>', head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title} – Din Elvakt">', head, count=1)
    head = re.sub(r'<meta (property="og:description"|name="description") content="[^"]*">', lambda m: f'<meta {m.group(1)} content="{desc}">', head)
    for a, b in [(f'<link rel="canonical" href="{B}{om if lang == "sv" else about}">', f'<link rel="canonical" href="{B}{self_path}">'),
                 (f'hreflang="sv" href="{B}{om}"', f'hreflang="sv" href="{B}{sv_path}"'),
                 (f'hreflang="en" href="{B}{about}"', f'hreflang="en" href="{B}{en_path}"'),
                 (f'hreflang="x-default" href="{B}{om}"', f'hreflang="x-default" href="{B}{sv_path}"')]:
        assert head.count(a) == 1, a; head = head.replace(a, b)
    head = head.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    assert head.count('name="robots" content="noindex"') == 1
    head = head.replace('</head>', '<style>' + CSS + '</style>\n</head>', 1)
    nav = re.search(r'<nav class="top">.*?</nav>', rest, re.S).group(0)
    for a, b in [('href="/om" hreflang="sv"', f'href="{sv_path}" hreflang="sv"'), ('href="/en/about" hreflang="en"', f'href="{en_path}" hreflang="en"')]:
        assert nav.count(a) == 1, a; nav = nav.replace(a, b)
    for h in ('/sol-och-batterikollen', '/en/solar-battery-check'):
        nav = nav.replace(f'<a href="{h}"><svg', f'<a href="{h}" aria-current="page"><svg')
    foot = re.search(r'<footer class="ft">.*?</footer>', rest, re.S).group(0)
    tail = rest[rest.index('<script>(function(){var h=location.hash'):]
    return head, nav, foot, tail

def build(lang):
    T = TXT[lang]
    sv_p, en_p = SV, EN
    thanks = SV_T if lang == 'sv' else EN_T
    head, nav, foot, tail = frame(lang, SV if lang == 'sv' else EN, sv_p, en_p, T['title'], T['desc'])
    li = ''.join(f'<li>{x}</li>' for x in T['get'])
    E = '{' + ','.join(f"{k}:{_js(T['e_' + k])}" for k in ['empty', 'bad', 'closed', 'net', 'many']) + f",sending:{_js(T['sending'])}" + '}'
    main = f"""<main class="wrap">
<p class="kicker">{T['kicker']}</p>
<h1>{T['h1']}</h1>
<p class="lead">{T['lead']}</p>
<div class="note">{T['note']}</div>
<h2>{T['h_get']}</h2>
<ul class="check">{li}</ul>
<h2>{T['h_how']}</h2>
{''.join(T['how'])}
<h2>{T['h_ind']}</h2>
{T['ind']}
<section class="signup" aria-labelledby="signup-h">
<h2 id="signup-h">{T['h_form']}</h2>
<form id="signup" action="/api/intresse" method="post" data-thanks="{thanks}">
<input type="hidden" name="lang" value="{lang}"><input type="hidden" name="v" value="{CONSENT}"><input type="hidden" name="t" value="">
<div class="hp" aria-hidden="true"><label for="webbplats">{T['hp']}</label><input id="webbplats" name="webbplats" type="text" tabindex="-1" autocomplete="off"></div>
<label for="email">{T['label']}</label>
<div class="row"><input id="email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="254" required aria-describedby="signup-msg signup-small"><button type="submit">{T['btn']}</button></div>
<p id="signup-msg" class="msg" role="status" aria-live="polite"></p>
<p id="signup-small" class="small">{T['small']}</p>
</form>
</section>
</main>
"""
    page = head + '<body>' + nav + '\n' + main + foot + '\n<script>' + JS.replace('@@E@@', E) + '</script>\n' + tail
    # Huvudsidan byggs nu av build_sol.py (kalkylen). Intressesidan skrivs bara om ONLY_INTEREST=1.
    if os.environ.get('ONLY_INTEREST') == '1': open(R + (SV if lang == 'sv' else EN).strip('/') + '.html', 'w', encoding='utf-8').write(page)
    # Tacksida
    head, nav, foot, tail = frame(lang, thanks, SV_T, EN_T, T['t_title'], T['t_desc'])
    main = f'<main class="wrap">\n<h1>{T["t_h1"]}</h1>\n{T["t_body"]}\n</main>\n'
    open(R + thanks.strip('/') + '.html', 'w', encoding='utf-8').write(head + '<body>' + nav + '\n' + main + foot + '\n' + tail)

def _js(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

for L in ('sv', 'en'): build(L)
print('ok', SV, EN, SV_T, EN_T)
