# Gemensamt för apparatsidorna (tvättmaskin, elbil, …).
# Normalvärden, skatter, priskälla och hjälpfunktioner hämtas direkt ur tools/dag_src/app.js ("Räkna på din dag"),
# så att alla kalkylatorer räknar med samma siffror. Sidhuvud, meny och sidfot tas från dag.html / en/my-day.html.
import os, re, json, subprocess
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
B = 'https://www.dinelvakt.se'

_dag = open(R + 'tools/dag_src/app.js', encoding='utf-8').read()
def _grab(start, end):
    i = _dag.index(start); j = _dag.index(end, i) + len(end); return _dag[i:j]
def strip_comments(js):
    return re.sub(r'(?m)[ \t]+//[^\n]*$', '', re.sub(r'(?m)^[ \t]*//[^\n]*\n', '', js))
SHARED = strip_comments('\n'.join([
    _grab('const CFG={', "const VAT=1.25,TZ='Europe/Stockholm';"),
    _grab('const store={', '}};'),
    _grab('let dtf=null', "const ymd=t=>{const p=parts(t);return p.year+'-'+p.month+'-'+p.day};"),
    _grab('const taxPair=', 'TAXTAB[ks.length?Math.max(...ks):2026]};'),
    _grab('async function fetchDay(', 'return out}'),
    _grab('const DEF={', "lamps:'',w:''}};"),
]))
for _k in ['let dtf=', 'function parts(', 'function tzOff(', 'function local(', 'const ymd=']:
    assert _k in SHARED, _k

def values(expr):
    """Läs normalvärden med node, t.ex. values('{wash:CFG.wash}') – för den statiska texten."""
    return json.loads(subprocess.run(['node', '-e', SHARED + f';console.log(JSON.stringify({expr}))'], capture_output=True, text=True, check=True).stdout)

def sv(x): return ('%g' % x).replace('.', ',')
def en(x): return '%g' % x

BASE_CSS = open(R + 'tools/dag_src/style.css', encoding='utf-8').read() + open(R + 'tools/tvatt_src/style.css', encoding='utf-8').read()

def page(tpl, lang, title, desc, main, app_js, T, self_path, sv_path, en_path, css=''):
    s = open(R + tpl, encoding='utf-8').read()
    head, rest = s.split('<body>\n', 1)
    nav = re.search(r'<nav class="top">.*?</nav>', rest, re.S).group(0)
    assert 'href="/kalkylatorer" aria-current="page"' in nav or 'href="/en/calculators" aria-current="page"' in nav
    foot = re.search(r'<footer class="ft">.*?</footer>', rest, re.S).group(0)
    tail = rest[rest.index('<script>(function(){var h=location.hash'):]
    for a, b in [('href="/dag" hreflang="sv" lang="sv"', f'href="{sv_path}" hreflang="sv" lang="sv"'), ('href="/en/my-day" hreflang="en" lang="en"', f'href="{en_path}" hreflang="en" lang="en"')]:
        assert nav.count(a) == 1, a; nav = nav.replace(a, b)
    head = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', head, count=1)
    head = re.sub(r'<meta (property="og:description"|name="description") content="[^"]*">', lambda m: f'<meta {m.group(1)} content="{desc}">', head)
    for a, b in [(f'<link rel="canonical" href="{B}{"/dag" if lang == "sv" else "/en/my-day"}">', f'<link rel="canonical" href="{B}{self_path}">'),
                 (f'hreflang="sv" href="{B}/dag"', f'hreflang="sv" href="{B}{sv_path}"'), (f'hreflang="en" href="{B}/en/my-day"', f'hreflang="en" href="{B}{en_path}"'),
                 (f'hreflang="x-default" href="{B}/dag"', f'hreflang="x-default" href="{B}{sv_path}"')]:
        assert head.count(a) == 1, a; head = head.replace(a, b)
    head = re.sub(r'<style>\n\.intro\{.*?</style>\n', '', head, flags=re.S)  # ta bort dag-sidans egna stil
    head = head.replace('</head>', '<style>\n' + BASE_CSS + css + '</style>\n</head>', 1)
    js = '<script>\n' + strip_comments(app_js).replace('/*@@SHARED@@*/', SHARED).replace('/*@@T@@*/', T) + '</script>\n'
    return head + '<body>\n' + nav + '\n\n<main>\n' + main + '</main>\n' + foot + '\n' + js + tail

def write(sv_path, en_path, sv_args, en_args):
    """sv_args/en_args: (title, desc, main, app_js, T, css)"""
    os.makedirs(R + 'en', exist_ok=True)
    t, d, m, a, T, c = sv_args
    open(R + sv_path.strip('/') + '.html', 'w', encoding='utf-8').write(page('dag.html', 'sv', t, d, m, a, T, sv_path, sv_path, en_path, c))
    t, d, m, a, T, c = en_args
    open(R + en_path.strip('/') + '.html', 'w', encoding='utf-8').write(page('en/my-day.html', 'en', t, d, m, a, T, en_path, sv_path, en_path, c))
