# Skapar de engelska sidorna i /en/ från de svenska.
# Kör efter VARJE ändring av en svensk sida (även nya nyheter och guider):
#   python3 tools/gen_guide.py && python3 tools/make_en.py && python3 tools/gen_guide.py
# (gen_guide körs igen sist så att sajtkartan får med de engelska sidorna.)
# Om en svensk text har ändrats stoppar skriptet med ett fel som visar vilken rad
# som behöver uppdateras här.
import os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
B = 'https://www.dinelvakt.se'
os.makedirs(ROOT + 'en', exist_ok=True)

GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
IC = {
 'today': '<path d="M4 20V11M10 20V5M16 20v-7M21 20H3"/>',
 'deal': '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 14l2 2 4-4"/>',
 'day': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'news': '<path d="M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2"/><path d="M8 9h5M8 13h5"/>',
 'guide': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>',
}
def svg(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

def nav(cur, sv_href, en_href=None):
    pair = en_href or cur
    if cur in ('/en/my-day', '/en/washing-machine-cost', '/en/ev-charging-cost', '/en/appliance-cost-calculator', '/en/dishwasher-cost', '/en/tumble-dryer-cost'): cur = '/en/calculators'
    items = [('/en/today', 'today', "Today's price", 'When is power cheapest today?'),
             ('/en/contract-check', 'deal', 'Check your contract', 'Are you paying too much?'),
             ('/en/calculators', 'day', 'Calculators', 'Work out your electricity costs'),
             ('/en/solar-battery-check', 'sun', 'Solar and battery', 'Work out solar panels and a battery'),
             ('/en/news', 'news', 'Price news', "Tomorrow's price and the week's trend"),
             ('/en/guide', 'guide', 'Energy guide', 'Your electricity bill explained')]
    s = ('<nav class="top"><a class="brand" href="/en/">Din Elvakt</a><button class="burger" type="button" aria-expanded="false" aria-controls="menu" '
         'onclick="var n=this.parentNode;n.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',n.classList.contains(\'open\'))">'
         '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path class="l" d="M4 7h16M4 12h16M4 17h16"/><path class="x" d="M6 6l12 12M18 6 6 18"/></svg><span>Menu</span></button><div class="menu" id="menu">')
    for h, ic, t, d in items:
        ac = ' aria-current="page"' if h == cur else ''
        hl = '' if h.startswith('/en') else ' hreflang="sv"'
        s += f'<a href="{h}"{ac}{hl}>{svg(IC[ic])}<b>{t}</b><small>{d}</small></a>'
    from langsw import pill
    return s + '</div>' + pill(sv_href, pair, 'en') + '</nav>'

FOOT = ('<footer class="ft"><span>© 2026 Din Elvakt</span><a href="/en/about">About</a><a href="/en/privacy">Privacy</a>'
        '<a href="/en/guide">Energy guide</a><span>Spot prices via elprisetjustnu.se (data from ENTSO-E)</span>'
        '<span>Estimates – not financial advice</span></footer>')

VA = [("'Dina besök räknas inte längre i statistiken på den här enheten.'", "'Your visits are no longer counted in the statistics on this device.'"),
      ("'Dina besök räknas i statistiken igen.'", "'Your visits are counted in the statistics again.'")]

COMMON = [('<html lang="sv">', '<html lang="en">'),
          ("const oreTxt=v=>(v*100).toFixed(1).replace('.',',');", "const oreTxt=v=>(v*100).toFixed(1);"),
          ("toLocaleString('sv-SE'", "toLocaleString('en-GB'"),
          ("toLocaleDateString('sv-SE',{weekday", "toLocaleDateString('en-GB',{weekday"),
          ("toLocaleDateString('sv-SE',{day:'numeric',month:'short'", "toLocaleDateString('en-GB',{day:'numeric',month:'short'"),
          ("toLocaleDateString('sv-SE',{month:'short',year:'2-digit'}", "toLocaleDateString('en-GB',{month:'short',year:'2-digit'}"),
          ("AREAS={SE1:'Norra Norrland',SE2:'Södra Norrland',SE3:'Mellersta Sverige',SE4:'Södra Sverige'}", "AREAS={SE1:'Northern Sweden',SE2:'North-central Sweden',SE3:'Central Sweden',SE4:'Southern Sweden'}"),
          ('<option value="normal">Normal: 36,0 öre/kWh exkl. moms</option><option value="north">Nedsatt: 26,4 öre/kWh exkl. moms</option>',
           '<option value="normal">Standard rate: 36.0 öre/kWh excl. VAT</option><option value="north">Reduced rate: 26.4 öre/kWh excl. VAT</option>'),
          ('<p class="small mute" style="margin:6px 0 0">Nedsatt energiskatt gäller hushåll i vissa kommuner i norra Sverige. Skatten är 9,6 öre/kWh lägre exklusive moms.</p><details class="kom"><summary>Se vilka kommuner som omfattas</summary><ul><li>Samtliga kommuner i Norrbottens, Västerbottens och Jämtlands län</li><li>Sollefteå, Ånge och Örnsköldsvik</li><li>Ljusdal</li><li>Malung-Sälen, Mora, Orsa och Älvdalen</li><li>Torsby</li></ul><p>Källa: <a href="https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/energiskatter/skattpael" target="_blank" rel="noopener">Skatteverket – Skatt på el</a>. Gäller 2026.</p></details>',
           '<p class="small mute" style="margin:6px 0 0">The reduced energy tax applies to households in certain municipalities in northern Sweden. The tax is 9.6 öre/kWh lower excluding VAT.</p><details class="kom"><summary>See which municipalities qualify</summary><ul><li>All municipalities in Norrbotten, Västerbotten and Jämtland counties</li><li>Sollefteå, Ånge and Örnsköldsvik</li><li>Ljusdal</li><li>Malung-Sälen, Mora, Orsa and Älvdalen</li><li>Torsby</li></ul><p>Source: <a href="https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/energiskatter/skattpael" target="_blank" rel="noopener">Swedish Tax Agency – Tax on electricity</a> (in Swedish). Applies to 2026.</p></details>'),
         ("o[0].text=`Normal: ${oreTxt(p[0])} öre/kWh exkl. moms`;o[1].text=`Nedsatt: ${oreTxt(p[1])} öre/kWh exkl. moms`", "o[0].text=`Standard rate: ${oreTxt(p[0])} öre/kWh excl. VAT`;o[1].text=`Reduced rate: ${oreTxt(p[1])} öre/kWh excl. VAT`"),
          ("content:'1,50 kr'", "content:'1.50 kr'"),
          ] + VA

def head(s, title, desc, en_path, sv_path):
    s = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = s.replace(f'<link rel="canonical" href="{B}{sv_path}">', f'<link rel="canonical" href="{B}{en_path}">', 1)
    return s

def apply(s, pairs, name):
    for a, b in pairs:
        if a not in s:
            sys.exit(f'[{name}] hittar inte texten (har den svenska sidan ändrats?):\n  {a[:160]}')
        s = s.replace(a, b)
    return s

def links(s):
    for a, b in [('href="/idag" hreflang="sv"', 'href="@SV@idag" hreflang="sv"'), ('href="/integritet" hreflang="sv"', 'href="@SV@integritet" hreflang="sv"'), ('href="/idag"', 'href="/en/today"'), ('href="/avtal"', 'href="/en/contract-check"'),
                 ('href="/integritet"', 'href="/en/privacy"'), ('href="/"', 'href="/en/"')]:
        s = s.replace(a, b)
    return s.replace('@SV@', '/')

def build(src, dst, en_path, sv_path, title, desc, pairs, main=None):
    s = open(ROOT + src).read()
    if main: s = re.sub(r'<main>.*?</main>', lambda m: main, s, count=1, flags=re.S)
    s = head(s, title, desc, en_path, sv_path)
    s = apply(s, COMMON_FOR(s) + pairs, dst)
    s = links(s)
    s = all_links(s)
    s = re.sub(r'<nav class="top">.*?</nav>', lambda m: nav(en_path, sv_path), s, count=1, flags=re.S)
    s = re.sub(r'<footer class="ft">.*?</footer>', lambda m: FOOT, s, count=1, flags=re.S)
    left = [w for w in re.findall(r'[A-Za-zÅÄÖåäö][^<>`\'"{}]*?[åäöÅÄÖ][^<>`\'"{}]*', strip_ok(s))]
    open(ROOT + dst, 'w').write(s)
    return left

def COMMON_FOR(s):
    return [(a, b) for a, b in COMMON if a in s or a.startswith('<html')]

OK_SV = ['Din Elvakt', 'öre', 'Sollefteå', 'Ånge', 'Örnsköldsvik', 'Malung-Sälen', 'Älvdalen', 'Luleå', 'Skellefteå', 'Östersund', 'Härnösand',
         'Göteborg', 'Malmö', 'Växjö', 'Västerbotten', 'Jämtland', 'Svenska', 'elprisetjustnu', 'energimyndigheten', 'skattpael', 'Skatteverket']
def strip_ok(s):
    s = re.sub(r'<script>\(function\(\)\{var h=location.hash.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style>.*?</style>', '', s, flags=re.S)
    s = re.sub(r'const (SNAP|DEMO)=.*?;\n', '', s, flags=re.S)
    for w in OK_SV: s = s.replace(w, '')
    return s

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_pages import PAGES


# ================= Genererade sidor: guider, Elprisnytt och nyheter =================
import glob
from tm import translate
from tm_en import TM
from slugs import en_path, en_slug
from en_scripts import SCRIPTS

MONTHS = {'januari': 'January', 'februari': 'February', 'mars': 'March', 'april': 'April', 'maj': 'May', 'juni': 'June', 'juli': 'July',
          'augusti': 'August', 'september': 'September', 'oktober': 'October', 'november': 'November', 'december': 'December'}
def en_date(d):
    m = re.match(r'(\d{1,2}) (\w+) (\d{4})', d)
    return f'{m.group(1)} {MONTHS[m.group(2)]} {m.group(3)}' if m and m.group(2) in MONTHS else d

def all_links(s):
    def rep(m):
        p = m.group(1)
        if p.startswith('/en') or not p.startswith('/') or p.startswith('//'): return m.group(0)
        path, frag = (p.split('#', 1) + [''])[:2]
        e = en_path(path)
        if e is None:
            return f'href="{p}" hreflang="sv"'
        return f'href="{e}{"#" + frag if frag else ""}"'
    return re.sub(r'href="(/[^"]*)"(?! hreflang="sv")', rep, s)

def gen_page(src, missing):
    slug = os.path.basename(src)[:-5]
    s = open(src).read()
    if slug == 'nyheter':
        def nl(m):
            items = re.findall(r'<a class="nitem" href="/([^"]+)"><small>([^<]*)</small><b>([^<]*)</b><span>([^<]*)</span></a>', m.group(0))
            out = ''
            for h, d, t_, l in items:
                for x in (t_, l):
                    if x not in TM: missing.add(x)
                out += f'<a class="nitem" href="/{h}"><small>{en_date(d)}</small><b>{TM.get(t_, t_)}</b><span>{TM.get(l, l)}</span></a>'
            return m.group(0).split('<div class="nlist">')[0] + '<div class="nlist">' + out + '</div>' + m.group(0).split('</div>', 1)[1] if items else m.group(0)
        s = re.sub(r'<!--NYTT-->.*?<!--/NYTT-->', nl, s, count=1, flags=re.S)
    s = re.sub(r'<nav class="top">.*?</nav>', '@@NAV@@', s, count=1, flags=re.S)
    s = re.sub(r'<footer class="ft">.*?</footer>', '@@FOOT@@', s, count=1, flags=re.S)
    s = re.sub(r'(Publicerad|Senast uppdaterad) (\d{1,2} \w+ \d{4})', lambda m: ('Published ' if m.group(1) == 'Publicerad' else 'Last updated ') + en_date(m.group(2)), s)
    s = s.replace(' · Av Din Elvakt', ' · By Din Elvakt')
    def meta(m):
        v = m.group(2)
        if v in TM: return f'{m.group(1)}"{TM[v]}"'
        missing.add(v); return m.group(0)
    s = re.sub(r'(<meta (?:name="description"|property="og:title"|property="og:description") content=)"([^"]*)"', meta, s)
    s = translate(s, TM, missing, skip=lambda c: c.startswith('@@') or c.startswith('Published ') or c.startswith('Last updated ') or 'class="nitem"' in c)
    s = re.sub(r'(<li><a href="https?://[^"/]+\.se/(?![^"]*(?:engelska|english))[^"]*"[^>]*>.*?</a>)(</li>)', r'\1 <small class="sv-src">(source in Swedish)</small>\2', s)
    s = apply(s, COMMON_FOR(s) + SCRIPTS.get(slug, []), 'en/' + slug)
    e = en_path('/' + slug)
    s = s.replace(f'<link rel="canonical" href="{B}/{slug}">', f'<link rel="canonical" href="{B}{e}">', 1)
    s = all_links(s)
    cur = {'nyheter': '/en/news', 'om': '', 'kalkylatorer': '/en/calculators'}.get(slug, '/en/news' if slug.startswith('nyhet-') else '/en/guide')
    s = s.replace('@@NAV@@', nav(cur, '/' + slug, e)).replace('@@FOOT@@', FOOT)
    return e, s

missing = set(); built = []
for src in [ROOT + 'guide.html', ROOT + 'nyheter.html', ROOT + 'om.html', ROOT + 'kalkylatorer.html'] + sorted(glob.glob(ROOT + 'guide-*.html')) + sorted(glob.glob(ROOT + 'nyhet-*.html')):
    e, s = gen_page(src, missing)
    open(ROOT + e.strip('/') + '.html', 'w').write(s); built.append(e)
if missing:
    print('\nSAKNAR ÖVERSÄTTNING (lägg till i tools/tm_en*.py):')
    for m in sorted(missing): print('  ', repr(m[:200]))
    sys.exit(1)
print('Genererade engelska sidor:', ', '.join(built))

# Handskrivna sidor sist (behöver all_links ovan)
report = {}
for p in PAGES:
    report[p['dst']] = build(p['src'], p['dst'], p['en'], p['sv'], p['title'], p['desc'], p['pairs'], p.get('main'))
bad = {k: v for k, v in report.items() if v}
for k, v in bad.items():
    print(f'\n{k}: möjligen oöversatt text:')
    for w in v[:40]: print('   ', w[:120])
print('\nKlart:', ', '.join(report))
