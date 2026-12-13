# Bygger dag.html ("Räkna på din dag") från tools/dag_src/ och sidhuvud/meny/sidfot i idag.html.
# Kör: python3 tools/build_dag.py && python3 tools/gen_guide.py && python3 tools/make_en.py && python3 tools/build_tvatt.py && python3 tools/build_elbil.py && python3 tools/gen_guide.py
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
S = R + 'tools/dag_src/'
src = open(R + 'idag.html', encoding='utf-8').read()
head, rest = src.split('<body>\n', 1)
nav = re.search(r'<nav class="top">.*?</nav>', rest, re.S).group(0).replace(' aria-current="page"', '').replace('<a href="/kalkylatorer"><svg', '<a href="/kalkylatorer" aria-current="page"><svg')
foot = re.search(r'<footer class="ft">.*?</footer>', rest, re.S).group(0)
tail = rest[rest.index('<script>(function(){var h=location.hash'):]
TITLE = 'Räkna på din dag – Din Elvakt'
DESC = 'Se hur mycket el ditt hem beräknas använda idag och vad det kan kosta. Välj bostad och vad du använder under dagen. Inga mätvärden behövs.'
head = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', head, count=1)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE}">', head, count=1)
head = re.sub(r'<meta (property="og:description"|name="description") content="[^"]*">', lambda m: f'<meta {m.group(1)} content="{DESC}">', head)
head = head.replace('<link rel="canonical" href="https://www.dinelvakt.se/idag">', '<link rel="canonical" href="https://www.dinelvakt.se/dag">')
assert '/dag">' in head
for x,y in [('hreflang="sv" href="https://www.dinelvakt.se/idag"','hreflang="sv" href="https://www.dinelvakt.se/dag"'),('hreflang="en" href="https://www.dinelvakt.se/en/today"','hreflang="en" href="https://www.dinelvakt.se/en/my-day"'),('hreflang="x-default" href="https://www.dinelvakt.se/idag"','hreflang="x-default" href="https://www.dinelvakt.se/dag"')]:
    assert head.count(x)==1,x;head=head.replace(x,y)
for x,y in [('<a href="/idag" hreflang="sv" lang="sv" aria-current="true"','<a href="/dag" hreflang="sv" lang="sv" aria-current="true"'),('<a href="/en/today" hreflang="en" lang="en"','<a href="/en/my-day" hreflang="en" lang="en"')]:
    assert rest.count(x)>=1,x;nav=nav.replace(x,y)
head = head.replace('</head>', '<style>\n' + open(S + 'style.css', encoding='utf-8').read() + '</style>\n</head>', 1)
def strip(js):
    # Kommentarer finns i tools/dag_src/app.js; den publicerade sidan får dem inte
    js = re.sub(r'(?m)^[ \t]*//[^\n]*\n', '', js)
    return re.sub(r'(?m)[ \t]+//[^\n]*$', '', js)
out = (head + '<body>\n' + nav + '\n\n<main>\n' + open(S + 'main.html', encoding='utf-8').read() + '</main>\n' + foot + '\n<script>\n'
       + strip(open(S + 'app.js', encoding='utf-8').read()) + '</script>\n' + tail)
open(R + 'dag.html', 'w', encoding='utf-8').write(out)
print('dag.html', len(out))
