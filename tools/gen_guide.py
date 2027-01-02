# Genererar Energiguiden för Din Elvakt (statiska sidor, samma stil som övriga sajten)
import json, re, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
UPD = '3 december 2026'

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#eef2f5,#0c1317);--panel:light-dark(#fff,#141e24);--ink:light-dark(#0f1a20,#e8eef1);--mute:light-dark(#53636c,#93a4ad);--line:light-dark(#d5dde2,#24323a);--cold:#17a2c6;--hot:#ff4f1f;--ok:light-dark(#0b7d5a,#3fd39c);--soft:light-dark(#e3f4f9,#10303a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Archivo,system-ui,sans-serif;overflow-x:clip}
a{color:var(--brand)}
h1,h2,h3{font-stretch:78%;font-weight:800;line-height:1.08;text-wrap:balance}
h1{font-size:clamp(34px,5.4vw,52px);margin:.2em 0 .3em}h2{font-size:clamp(24px,3vw,32px);margin:1.8em 0 .4em}h3{font-size:20px;margin:1.4em 0 .3em;font-stretch:90%}
p,li{max-width:68ch}
.wrap{max-width:820px;margin:0 auto;padding:clamp(20px,4vw,48px) max(5vw,16px) 56px}
.wide{max-width:1100px}
.crumb{font-size:14px;color:var(--mute)}.crumb a{color:inherit}
.lead{font-size:clamp(18px,2vw,21px);color:var(--mute);margin-top:0}
.meta{font-size:13.5px;color:var(--mute)}
.short{background:var(--soft);border-radius:12px;padding:18px 22px;margin:22px 0}
.short>b:first-child{display:block;font-stretch:78%;font-size:20px;margin-bottom:4px}
.short ul{margin:6px 0 0;padding-left:20px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px}
table{border-collapse:collapse;width:100%;font-size:15.5px;margin:12px 0}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:13.5px;color:var(--mute);font-weight:600}
td.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.scroll{overflow-x:auto}
.cta{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;background:var(--ink);color:var(--bg);border-radius:12px;padding:22px 24px;margin:34px 0}
.cta b{font-stretch:78%;font-size:22px;display:block}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:12px;background:#0f7a55;color:#fff;font-weight:700;text-decoration:none;white-space:nowrap}
.stack{display:flex;height:44px;border-radius:12px;overflow:hidden;margin:14px 0 10px}.stack i{display:block;height:100%}
.legend{display:grid;gap:6px;font-size:15px}.legend div{display:grid;grid-template-columns:14px minmax(0,1fr) auto;gap:10px;align-items:center}.legend i{width:14px;height:14px;border-radius:4px}
.legend b{white-space:nowrap}
.src{font-size:14px;color:var(--mute);border-top:1px solid var(--line);margin-top:40px;padding-top:14px}.src li{margin:4px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin-top:18px}
a.gcard{display:flex;flex-direction:column;gap:8px;background:var(--panel);border:1.5px solid var(--line);border-radius:12px;padding:22px;color:var(--ink);text-decoration:none;min-height:190px}
a.gcard:hover,a.gcard:focus-visible{border-color:var(--cold);outline:none}
a.gcard h3{margin:0;font-size:22px}a.gcard span{color:var(--mute);font-size:15.5px}a.gcard em{margin-top:auto;font-style:normal;color:var(--cold);font-weight:700}
a.gcard.big{background:var(--ink);color:var(--bg);border-color:var(--ink)}a.gcard.big span{color:inherit;opacity:.85}
.tag{display:inline-block;font-size:12.5px;font-weight:700;padding:2px 10px;border-radius:99px;background:var(--soft);color:var(--ink);width:max-content}
.seg{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.seg button{font:600 15px Archivo,sans-serif;min-height:44px;padding:0 16px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
button:focus-visible,a:focus-visible{outline:3px solid var(--cold);outline-offset:2px}
.meter{height:22px;border-radius:99px;background:var(--line);position:relative;overflow:visible;margin:16px 0 30px}
.meter i{display:block;height:100%;border-radius:99px;background:var(--cold)}
.meter s{position:absolute;top:-6px;bottom:-6px;width:3px;background:var(--hot);text-decoration:none}
.meter s::after{content:'1,50 kr';position:absolute;top:30px;left:-22px;font-size:12.5px;color:var(--hot);font-weight:700;white-space:nowrap}
.bignum{font-stretch:75%;font-weight:800;font-size:clamp(48px,8vw,76px);line-height:1}
nav.top{display:flex;flex-wrap:wrap;gap:4px 18px;align-items:center;padding:8px max(5vw,16px);border-bottom:1px solid var(--line);background:var(--panel);font-weight:600}nav.top a{color:var(--ink);text-decoration:none;min-height:44px;display:inline-flex;align-items:center}nav.top a[aria-current]{color:var(--cold)}nav.top .brand{font-stretch:78%;font-weight:800;font-size:20px;margin-right:auto}nav.top{justify-content:flex-start;margin-bottom:0}@media(max-width:760px){nav.top{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px 16px 10px}nav.top .brand{grid-column:1/-1;margin:0;min-height:40px}nav.top a:not(.brand){justify-content:center;min-height:40px;font-size:15px;border:1px solid var(--line);border-radius:10px;background:var(--bg)}nav.top a[aria-current]{background:var(--ink);color:var(--panel);border-color:var(--ink)}}
footer.ft{padding:22px max(5vw,16px);border-top:1px solid var(--line);font-size:13.5px;color:var(--mute);display:flex;flex-wrap:wrap;gap:8px 18px}footer.ft a{color:inherit}
@media(max-width:600px){table{font-size:14px}th,td{padding:8px 6px}}
"""

NAV_ITEMS = [('/idag', 'Dagens elpris'), ('/avtal', 'Kolla ditt avtal'), ('/kalkylatorer', 'Kalkylatorer'), ('/nyheter', 'Elprisnytt'), ('/guide', 'Energiguide')]
ITEMS=[('/idag','Dagens elpris','När är elen billigast i dag?','<path d="M4 20V11M10 20V5M16 20v-7M21 20H3"/>'),
('/avtal','Kolla ditt avtal','Betalar du för mycket?','<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 14l2 2 4-4"/>'),
('/kalkylatorer','Kalkylatorer','Räkna på el i hemmet','<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>'),
('/sol-och-batterikollen','Sol och batteri','Anmäl intresse för kalkylen','<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
('/nyheter','Elprisnytt','Morgondagens pris och veckans trend','<path d="M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2"/><path d="M8 9h5M8 13h5"/>'),
('/guide','Energiguide','Elräkningen förklarad enkelt','<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>')]
VA = "<script>(function(){var h=location.hash,k='va-disable';try{if(h==='#ingen-statistik'){localStorage.setItem(k,'1');history.replaceState(null,'',location.pathname+location.search)}else if(h==='#med-statistik'){localStorage.removeItem(k);history.replaceState(null,'',location.pathname+location.search)}}catch(e){}window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)};window.va('beforeSend',function(ev){try{if(localStorage.getItem(k))return null}catch(e){}return ev});if(h==='#ingen-statistik'||h==='#med-statistik')addEventListener('DOMContentLoaded',function(){var d=document.createElement('div');d.textContent=h==='#ingen-statistik'?'Dina besök räknas inte längre i statistiken på den här enheten.':'Dina besök räknas i statistiken igen.';d.style.cssText='position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:#0f7a55;color:#fff;padding:12px 18px;border-radius:10px;font:600 15px system-ui;z-index:99;max-width:90vw;text-align:center';document.body.appendChild(d);setTimeout(function(){d.remove()},5000)})})();</script>\n"

import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import langsw as _langsw

import slugs as _slugs

def nav(cur, slug=''):
    s='<nav class="top"><a class="brand" href="/">Din Elvakt</a>'
    s+='<button class="burger" type="button" aria-expanded="false" aria-controls="menu" onclick="var n=this.parentNode;n.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',n.classList.contains(\'open\'))"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path class="l" d="M4 7h16M4 12h16M4 17h16"/><path class="x" d="M6 6l12 12M18 6 6 18"/></svg><span>Meny</span></button><div class="menu" id="menu">'
    for h,t,d,ic in ITEMS:
        s+='<a href="%s"%s><svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg><b>%s</b><small>%s</small></a>'%(h,' aria-current="page"' if h==cur else '',ic,t,d)
    _e = _slugs.en_path('/' + slug)
    return s+'</div>'+_langsw.pill('/' + slug, _e or '/en/', 'sv', bool(_e))+'</nav>'
FOOT = '<footer class="ft"><span>© 2026 Din Elvakt</span><a href="/om">Om Din Elvakt</a><a href="/integritet">Integritet</a><a href="/guide">Energiguide</a><span>Spotpriser via elprisetjustnu.se (data från ENTSO-E)</span><span>Uppskattningar – inte ekonomisk rådgivning</span></footer>'

def _alt(slug):
    e = _slugs.en_path('/' + slug)
    if not e: return ''
    B = 'https://www.dinelvakt.se'
    return f'<link rel="alternate" hreflang="sv" href="{B}/{slug}"><link rel="alternate" hreflang="en" href="{B}{e}"><link rel="alternate" hreflang="x-default" href="{B}/{slug}">'

def page(slug, title, desc, body, script='', cur='/guide'):
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – Din Elvakt</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Din Elvakt">
<meta property="og:title" content="{title} – Din Elvakt">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.dinelvakt.se/img/og-v3.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{{font-family:'Archivo';font-style:normal;font-display:swap;font-weight:100 900;font-stretch:62% 125%;src:url(/fonts/archivo-latin-wdth-normal.woff2) format('woff2-variations'),url(/fonts/archivo-latin-wdth-normal.woff2) format('woff2')}}</style>
<style>
/* VOICE: kunnig vän, enkelt och tydligt, aldrig säljig
   IDEA: en guide i fickformat – kort svar först, sen förklaringen
   PICTURE: varje artikel har en egen bild av sin sak (stapel, tabell, mätare)
   COLOUR and TYPE: samma som Din Elvakt: frostvit/nattsvart, is-turkos, rödorange; Archivo
   LAYOUT: en läsbar kolumn, kort svar-ruta, CTA till verktygen, källor sist */
{CSS}
nav.top .brand{{gap:9px}}nav.top .brand::before{{content:'';width:28px;height:28px;flex:none;border-radius:7px;background:url(/img/icon.svg) center/contain no-repeat}}:where(a:not([class])){{color:var(--cold);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;text-decoration-color:color-mix(in srgb,currentColor 35%,transparent)}}:where(a:not([class])):hover{{text-decoration-color:currentColor}}h1,h2{{letter-spacing:-.02em}}footer.ft a{{text-decoration:none}}footer.ft a:hover{{color:var(--ink)}}:root{{--bg:light-dark(#f2f6f4,#0b1411);--brand:light-dark(#0b8a5c,#2fd38a);--hero:#081c17}}:where(a:not([class])){{color:var(--brand)}}nav.top{{background:var(--hero);border-bottom:1px solid rgba(255,255,255,.08)}}nav.top a{{color:rgba(255,255,255,.82)}}nav.top a:hover{{color:#fff}}nav.top .brand{{color:#fff}}nav.top a[aria-current]{{color:#2fd38a}}@media(max-width:760px){{nav.top a:not(.brand){{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.14);color:#fff}}nav.top a[aria-current]{{background:#2fd38a;color:#06231a;border-color:#2fd38a}}}}nav.top .burger{{display:none}}nav.top .menu{{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center}}nav.top .menu small,nav.top .menu svg{{display:none}}nav.top .menu b{{font-weight:inherit}}@media(max-width:760px){{nav.top{{display:flex;flex-wrap:wrap;align-items:center;gap:0;padding:8px 16px}}nav.top .brand{{margin-right:auto}}nav.top .burger{{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:0 14px;border-radius:10px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.07);color:#fff;font:inherit;font-weight:700;cursor:pointer}}nav.top .burger .x{{display:none}}nav.top.open .burger .x{{display:inline}}nav.top.open .burger .l{{display:none}}nav.top .menu{{display:none;flex-basis:100%;flex-direction:column;align-items:stretch;gap:8px;padding:12px 0 8px}}nav.top.open .menu{{display:flex}}nav.top .menu a{{display:grid;grid-template-columns:42px 1fr;align-items:center;column-gap:12px;padding:12px 14px;border-radius:12px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);text-align:left;min-height:0;color:#fff}}nav.top .menu svg{{display:block;grid-row:span 2;width:42px;height:42px;padding:10px;box-sizing:border-box;border-radius:11px;background:rgba(47,211,138,.15);stroke:#2fd38a}}nav.top .menu b{{font-size:16.5px;font-weight:700;color:#fff}}nav.top .menu small{{display:block;color:rgba(255,255,255,.65);font-weight:500;font-size:13.5px}}nav.top .menu a[aria-current]{{background:rgba(47,211,138,.14);border-color:#2fd38a;color:#fff}}}}.feat{{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(20px,3vw,36px);margin:26px 0 8px;align-items:start}}.feat-main{{display:flex;flex-direction:column;justify-content:flex-end;gap:10px;min-height:320px;padding:clamp(24px,3vw,36px);border-radius:12px;color:#fff;text-decoration:none;background:radial-gradient(500px 300px at 90% 0%,rgba(47,211,138,.22),transparent 60%),var(--hero)}}.feat-main small{{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#2fd38a}}.feat-main h2{{margin:0;font-size:clamp(26px,3vw,36px);line-height:1.1}}.feat-main p{{margin:0;color:rgba(255,255,255,.78);font-size:17px;max-width:46ch}}.feat-main em{{font-style:normal;font-weight:700;margin-top:6px}}.feat-main:hover em{{text-decoration:underline}}.feat-list{{display:flex;flex-direction:column;border-top:1px solid var(--line)}}.feat-list a{{display:flex;flex-direction:column;gap:3px;padding:16px 2px;border-bottom:1px solid var(--line);color:var(--ink);text-decoration:none}}.feat-list a:hover b{{color:var(--brand)}}.feat-list small{{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}}.feat-list b{{font-size:18px}}.feat-list span{{color:var(--mute);font-size:14.5px}}@media(max-width:760px){{.feat{{grid-template-columns:1fr}}.feat-main{{min-height:240px}}}}.kick2{{margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--brand)}}.aud{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:28px 0 8px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}.aud div{{padding:18px 18px 18px 0}}.aud div+div{{padding-left:18px;border-left:1px solid var(--line)}}.aud b{{display:block;margin-bottom:4px}}.aud span{{color:var(--mute);font-size:15px}}.offer{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0 8px}}.o{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px}}.o small{{font-weight:800;color:var(--brand);letter-spacing:.06em}}.o h3{{margin:6px 0 6px;font-size:19px}}.o p{{margin:0;color:var(--mute);font-size:15.5px}}.rules{{padding-left:20px}}.rules li{{margin:6px 0}}.cta2{{display:flex;gap:20px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:34px 0 0;padding:26px;border-radius:12px;background:var(--hero);color:#fff}}.cta2 h2{{margin:0 0 4px;color:#fff}}.cta2 p{{margin:0;color:rgba(255,255,255,.75);max-width:46ch}}@media(max-width:760px){{.aud{{grid-template-columns:1fr}}.aud div+div{{padding-left:0;border-left:0;border-top:1px solid var(--line)}}.offer{{grid-template-columns:1fr}}}}</style>
<link rel="icon" href="/img/icon.svg" type="image/svg+xml"><link rel="icon" href="/img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><meta name="theme-color" content="#081c17"><link rel="canonical" href="https://www.dinelvakt.se/{slug}">{_alt(slug)}</head>
<body>
{nav(cur, slug)}
{body}
{FOOT}
{('<script>{' + script + '}</script>') if script else ''}
{VA}<script defer src="/_vercel/insights/script.js"></script></body>
</html>"""

def article(slug, title, desc, crumb, lead, short, content, cta, sources, upd=None):
    src = ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for t, u in sources)
    body = f"""<main class="wrap">
<div class="crumb"><a href="/guide">Energiguide</a> / {crumb}</div>
<h1>{title}</h1>
<p class="lead">{lead}</p>
<p class="meta">Senast uppdaterad {upd or UPD}</p>
<div class="short"><b>Kort svar</b>{short}</div>
{content}
<div class="cta"><div><b>{cta[0]}</b><span style="opacity:.85">{cta[1]}</span></div><a class="btn" href="{cta[2]}">{cta[3]}</a></div>
<div class="src"><b>Källor</b><ul>{src}</ul><p>Din Elvakt är en oberoende tjänst. Uppgifterna kontrolleras mot källorna ovan men kan ändras – kontrollera alltid villkoren hos ditt elbolag och elnätsbolag.</p></div>
</main>"""
    return body

pages = {}

# ---------- 1. Elräkningen ----------
ex = [('Spotpris (själva elen)', 1600*1.40, '#17a2c6', 'Elhandel'),
      ('Elbolagets påslag, 6 öre/kWh', 1600*0.06, '#7c5cff', 'Elhandel'),
      ('Elbolagets månadsavgift', 39, '#a78bfa', 'Elhandel'),
      ('Överföringsavgift, 30 öre/kWh', 1600*0.30, '#8a9aa3', 'Elnät'),
      ('Fast nätavgift (abonnemang)', 400, '#b5c1c8', 'Elnät'),
      ('Energiskatt, 36 öre/kWh', 1600*0.36, '#c9a227', 'Staten')]
exmoms = sum(x[1] for x in ex)*0.25
ex.append(('Moms 25 % på allt ovan', exmoms, '#ff4f1f', 'Staten'))
extot = sum(x[1] for x in ex)
kr = lambda v: f"{round(v):,}".replace(',', ' ') + ' kr'
stack = ''.join(f'<i style="width:{x[1]/extot*100:.1f}%;background:{x[2]}" title="{x[0]}"></i>' for x in ex)
legend = ''.join(f'<div><i style="background:{x[2]}"></i><span>{x[0]} <span style="color:var(--mute)">· {x[3]}</span></span><b>{kr(x[1])}</b></div>' for x in ex)
staten = ex[5][1]+ex[6][1]
pages['guide-elrakningen'] = page('guide-elrakningen', 'Så läser du din elräkning', 'Elräkningen förklarad rad för rad: elhandel, elnät, energiskatt och moms. Se vart varje krona går – och vilka delar du själv kan påverka.', article(
 'guide-elrakningen', 'Så läser du din elräkning', '', 'Elräkningen',
 'Två fakturor, tio rader och en massa förkortningar. Här är vad allt betyder – och vilka delar du faktiskt kan påverka.',
 '<ul><li>Du betalar två företag: <b>elhandelsbolaget</b> för själva elen och <b>elnätsbolaget</b> för att elen kommer fram till dig.</li><li>Elhandelsbolaget kan du byta, men kolla först uppsägningstid, bindningstid och eventuell brytavgift. Elnätsbolaget beror på var du bor.</li><li>Energiskatt och moms är en stor del av totalen – i vårt exempel ungefär var tredje krona.</li></ul>',
 f"""
<h2>Varför får jag två fakturor?</h2>
<p>Sedan elmarknaden avreglerades är det två olika företag som tar betalt för din el. <b>Elhandelsbolaget</b> köper el på elbörsen och säljer den till dig. <b>Elnätsbolaget</b> äger ledningarna fram till din mätare och har monopol i sitt område. Vissa bolag samlar allt på en faktura, men det är fortfarande två avtal.</p>

<h2>Vart går pengarna? Ett räkneexempel</h2>
<p>En villa med värmepump som använder 1 600 kWh en vintermånad, med ett snittpris på elbörsen på 1,40 kr/kWh och rörligt avtal. Nätavgifterna är ett påhittat men typiskt exempel – ditt nätbolag har egna priser.</p>
<div class="card">
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap"><b>Elkostnad för månaden</b><span class="bignum" style="font-size:40px">{kr(extot)}</span></div>
<div class="stack" role="img" aria-label="Fördelning av elkostnaden">{stack}</div>
<div class="legend">{legend}</div>
<p class="meta" style="margin:12px 0 0">Räkneexempel. Statens del (energiskatt + moms) blir {kr(staten)}, ungefär {round(staten/extot*100)} % av totalen.</p>
</div>

<h2>Fakturan från elhandelsbolaget</h2>
<h3>Elpris eller spotpris</h3>
<p>Priset på själva elen, i öre per kWh. Har du rörligt avtal följer det elbörsen Nord Pool; har du fast pris står det pris du avtalat. Det här är den enda delen som rör sig kraftigt med kyla, vind och vattennivåer.</p>
<h3>Påslag</h3>
<p>Elbolagets egen avgift ovanpå spotpriset, oftast några öre per kWh. Här skiljer sig bolagen åt – och här sparar du på att byta.</p>
<h3>Månadsavgift eller fast avgift</h3>
<p>En fast summa per månad oavsett hur mycket el du använder. För en lägenhet med låg förbrukning kan den betyda mer än påslaget.</p>
<h3>Elcertifikat och ursprungsgarantier</h3>
<p>Små avgifter kopplade till förnybar el. Elcertifikatet motsvarar normalt högst ungefär en halv öre per kWh. Ibland ingår de i påslaget.</p>

<h2>Fakturan från elnätsbolaget</h2>
<h3>Fast nätavgift (abonnemang)</h3>
<p>Beror på hur stor huvudsäkring du har, till exempel 16, 20 eller 25 ampere. Större säkring kostar mer. Har du onödigt stor säkring kan du sänka den – prata med en elektriker först.</p>
<h3>Överföringsavgift (rörlig nätavgift)</h3>
<p>Ett pris per kWh för att elen transporteras till dig. Hos vissa nätbolag varierar den med tid på dygnet eller året.</p>
<p>Många nätbolag höjer nätavgiften den 1 januari 2027. <a href="/nyhet-natavgiften-hojs-2027">Läs mer i vår nyhet.</a></p>
<h3>Effektavgift</h3>
<p>Finns bara hos vissa nätbolag. Den baseras på dina högsta förbrukningstoppar, inte på hur mycket el du använder totalt. <a href="/guide-effektavgift">Läs vår guide om effektavgift</a>.</p>
<h3>Energiskatt</h3>
<p>Skatten till staten är 36,0 öre per kWh under 2026, eller 45 öre med moms. Den tas ut via elnätsfakturan. I vissa kommuner i norra Sverige är den 9,6 öre lägre.</p>
<h3>Moms</h3>
<p>25 % läggs på allt – även på energiskatten.</p>

<h2>Bra att hitta på fakturan</h2>
<div class="scroll"><table>
<tr><th>Det här</th><th>Står ofta som</th><th>Behövs när du</th></tr>
<tr><td>Elområde</td><td>SE1, SE2, SE3 eller SE4</td><td>Jämför priser och avtal</td></tr>
<tr><td>Anläggnings-ID</td><td>18 siffror, börjar ofta med 735999</td><td>Byter elhandelsbolag</td></tr>
<tr><td>Förbrukning</td><td>kWh för perioden</td><td>Räknar ut vad du kan spara</td></tr>
<tr><td>Avtalstyp</td><td>Kvartspris, rörligt, fast eller tillsvidare</td><td>Kollar om du har rätt avtal</td></tr>
</table></div>
""",
 ('Se vad just du betalar', 'Svara på tre frågor och få din elräkning uppdelad på samma sätt.', '/avtal', 'Kolla mitt avtal'),
 [('Skatteverket – Skatt på el (skattesats 2026)', 'https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/energiskatter/skattpael'),
  ('Energiföretagen – Kundens elkostnader 2026', 'https://www.energiforetagen.se/49e6bf/globalassets/energiforetagen/energifakta/el/kundens-elkostnader_a4_2026.pdf'),
  ('Ekonomifakta – Konsumtionsskatter på el', 'https://www.ekonomifakta.se/Fakta/elfakta/Styrmedel/Konsumtionsskatter-pa-el/')]))

# ---------- 2. Avtalstyper ----------
pages['guide-elavtal'] = page('guide-elavtal', 'Kvartspris, rörligt eller fast elavtal?', 'Så väljer du elavtal: kvartspris (timpris), rörligt månadspris, fast pris och tillsvidareavtal jämförda och enkelt förklarade.', article(
 'guide-elavtal', 'Kvartspris, rörligt eller fast elavtal?', '', 'Välja elavtal',
 'Det finns fyra sorters elavtal. Vilket som är billigast beror mest på en sak: när på dygnet du använder elen.',
 '<ul><li><b>Kvartspris</b> (tidigare timpris) lönar sig om du kan flytta förbrukning till billiga timmar.</li><li><b>Rörligt månadspris</b> är enklast – du betalar månadens snitt.</li><li><b>Fast pris</b> ger trygghet men brukar kosta mer över tid.</li><li><b>Tillsvidareavtal</b> får du om du aldrig valt – jämför villkoren med andra avtal.</li></ul>',
 """
<h2>De fyra avtalen</h2>
<div class="scroll"><table>
<tr><th>Avtal</th><th>Så funkar det</th><th>Passar dig som</th><th>Se upp för</th></tr>
<tr><td><b>Kvartspris</b><br><span class="tag">förr timpris</span></td><td>Du betalar elbörsens pris för varje kvart, plus påslag.</td><td>Kan styra tvätt, disk, elbil och värme till natt och mitt på dagen.</td><td>Dyra kvällstoppar om du använder mycket el kl 17–20.</td></tr>
<tr><td><b>Rörligt månadspris</b></td><td>Du betalar månadens snittpris, plus påslag.</td><td>Vill ha det enkelt och inte tänka på klockan.</td><td>Du tjänar inget på att använda el när den är billig.</td></tr>
<tr><td><b>Fast pris</b></td><td>Samma pris under hela avtalstiden, ofta 1–3 år.</td><td>Vill veta exakt vad elen kostar, till exempel med snäv budget.</td><td>Avgift om du bryter i förtid. Ofta dyrare än rörligt i längden.</td></tr>
<tr><td><b>Tillsvidare&shy;avtal</b><br><span class="tag">anvisat avtal</span></td><td>Det du automatiskt får om du inte valt själv.</td><td>Ingen.</td><td>Kan vara dyrare än avtal du väljer själv.</td></tr>
</table></div>

<h2>Vad hände med timpriset?</h2>
<p>Den 1 oktober 2025 gick elmarknaden över från timpriser till kvartspriser. Elpriset sätts nu för varje kvart i stället för varje timme, och de flesta timprisavtal blev automatiskt kvartsprisavtal. I praktiken fungerar det likadant: priset följer klockan, bara i finare steg. På <a href="/idag">Dagens elpris</a> ser du alla kvartar.</p>

<h2>Så väljer du – tre frågor</h2>
<h3>1. Kan du flytta en del av förbrukningen?</h3>
<p>Har du elbil, varmvattenberedare, tvättmaskin eller värmepump som går att schemalägga är kvartspris ofta billigast. Ju mer du kan flytta, desto mer sparar du.</p>
<h3>2. Använder du mest el på kvällen?</h3>
<p>Är du borta på dagen och lagar mat, tvättar och duschar mellan 17 och 20 – precis när elen är dyrast – kan rörligt månadspris bli billigare än kvartspris. Ett månadspris jämnar ut topparna.</p>
<h3>3. Hur mycket osäkerhet klarar du?</h3>
<p>Ett fast pris skyddar mot chocker men du betalar för tryggheten. Jämför det fasta priset med vad du faktiskt har betalat det senaste året innan du binder dig.</p>

<h2>Fyra saker att kolla innan du byter</h2>
<ul>
<li><b>Påslag och månadsavgift</b> – jämför totalen för din förbrukning, inte bara påslaget.</li>
<li><b>Bindningstid och uppsägningstid</b> – rörliga avtal brukar gå att säga upp med en månad.</li>
<li><b>Brytavgift</b> om du har fast pris i dag.</li>
<li><b>Tilläggstjänster</b> som du inte behöver men betalar för.</li>
</ul>
<p>Själva bytet är enkelt: du tecknar avtal med det nya bolaget, som anmäler bytet. Kontrollera om du själv behöver säga upp ditt nuvarande avtal. Ett vanligt byte avbryter inte elleveransen. Du behöver ditt anläggnings-ID, som står på fakturan.</p>
""",
 ('Vilket avtal är billigast för dig?', 'Ladda upp din förbrukning eller svara på tre frågor – vi räknar på riktiga priser.', '/avtal', 'Jämför avtal'),
 [('SVT – Tre frågor om kvartspris i stället för timpris', 'https://www.svt.se/nyheter/lokalt/smaland/tre-fragor-om-kvartspris-i-staller-for-timpris-pa-el'),
  ('TV4 – Premiär för ny elhandel med kvartspriser', 'https://www.tv4.se/artikel/tt-250930-elpris1-ea087753/premiar-for-ny-elhandel-har-ar-dyraste-kvarten'),
  ('Energimarknadsbyrån (Konsumenternas) – oberoende råd om elavtal', 'https://www.energimarknadsbyran.se/')]))

# ---------- 3. Effektavgift ----------
pages['guide-effektavgift'] = page('guide-effektavgift', 'Effektavgift – vad gäller nu?', 'Effektavgiften förklarad: vad den är, vilka elnätsbolag som har den hösten 2026 och hur du håller nere dina effekttoppar.', article(
 'guide-effektavgift', 'Effektavgift – vad gäller nu?', '', 'Effektavgift',
 'Kravet på effektavgift slopades 2026, och flera stora nätbolag har pausat eller tagit bort den. Men alla har inte gjort det. Så här vet du vad som gäller för dig.',
 '<ul><li>Effektavgift betalar du för dina <b>högsta förbrukningstoppar</b>, inte för hur mycket el du använder.</li><li>Regeringen stoppade kravet i mars 2026. Ellevio tog bort avgiften för vanliga hushåll 1 juni 2026, och E.ON och Vattenfall har pausat införandet.</li><li>Vissa nätbolag har den kvar. Kolla din elnätsfaktura eller ditt nätbolags prislista.</li></ul>',
 """
<h2>Vad är effektavgift?</h2>
<p>Effekt är hur mycket el du drar <i>samtidigt</i>, mätt i kilowatt (kW). Kör du ugn, tvättmaskin, torktumlare och elbilsladdning på en gång blir effekten hög, även om det bara är en kort stund. Med effektavgift räknar nätbolaget fram dina högsta toppar under månaden – ofta ett snitt av några av de högsta timmarna – och tar betalt per kW.</p>
<p>Tanken är att elnätet ska räcka längre om alla sprider ut sin användning, i stället för att nätbolagen bygger ut för de värsta topparna.</p>

<h2>Vad har hänt under 2026?</h2>
<p>Energimarknadsinspektionen (Ei) beslutade 2022 att alla elnätsbolag skulle ha infört en prismodell med effektavgift senast den 1 januari 2027. I mars 2026 beslutade regeringen att stoppa kravet och gav Ei i uppdrag att upphäva föreskrifterna och ta fram förslag på en ny modell till den 12 april 2027.</p>

<h2>Så ser det ut hos de största nätbolagen</h2>
<div class="scroll"><table>
<tr><th>Elnätsbolag</th><th>Effektavgift för vanliga hushåll, hösten 2026</th></tr>
<tr><td>Ellevio</td><td>Nej – togs bort 1 juni 2026 för säkringskunder 16–63 A</td></tr>
<tr><td>E.ON Energidistribution</td><td>Nej – planerat införande pausat</td></tr>
<tr><td>Vattenfall Eldistribution</td><td>Bred utrullning pausad, en mindre kundgrupp har den kvar</td></tr>
<tr><td>Göteborg Energi</td><td>Ja – villa- och radhuskunder</td></tr>
</table></div>
<p class="meta">Sammanställt från nyhetsrapportering. Det finns omkring 170 nätbolag och reglerna ändras – kontrollera alltid ditt eget nätbolags prislista.</p>

<h2>Så håller du nere topparna</h2>
<p>Även utan effektavgift lönar det sig att sprida ut förbrukningen, eftersom kvällstopparna också är när elpriset är högst.</p>
<ul>
<li><b>Kör inte allt samtidigt</b> – starta disken när ugnen är klar, tvätta när laddningen är färdig.</li>
<li><b>Schemalägg elbilen</b> till natten och sätt gärna en lägre laddström.</li>
<li><b>Lastbalansering</b> i laddboxen sänker laddningen automatiskt när huset drar mycket.</li>
<li><b>Varmvattenberedaren</b> kan ofta styras med en timer så att den värmer på natten.</li>
<li><b>Förvärm huset</b> lite i billiga timmar och sänk något under kl 17–20.</li>
</ul>
""",
 ('Se när elen är billig i dag', 'Dagens elpris visar billigaste timmarna och påminner dig.', '/idag', 'Dagens elpris'),
 [('Hurbra.se – Effektavgift på el 2026, har ditt elnätsbolag kvar avgiften?', 'https://hurbra.se/effektavgift-2026/'),
  ('TV4 – Eljätten slopar kritiserad effektavgift', 'https://www.tv4.se/artikel/2IArqzo25JZIqGQBiEzvMc/eljaetten-slopar-kritiserad-effektavgift'),
  ('SVT – Dags för effektavgift igen? Så gör Dalaföretagen', 'https://www.svt.se/nyheter/lokalt/dalarna/dags-for-effektavgift-igen-sa-gor-dalaforetagen'),
  ('SVT – Ebba Busch om effektavgifterna', 'https://www.svt.se/nyheter/inrikes/ebba-busch-om-effektavgifterna-ta-bort-dem')]))

# ---------- 4. Högkostnadsskydd (med live-mätare) ----------
# Januariläge: från 1 januari 2027 (svensk tid) heter sidan Högkostnadsskyddet 2026, mätaren för innevarande månad döljs
# och kalkylatorn räknar bara på oktober–december 2026. Byggs sidan före nyår ligger båda lägena i sidan och skriptet
# byter läge automatiskt vid midnatt. Byggs den efter nyår finns bara januariläget kvar.
import datetime as _dt0, zoneinfo as _zi0
HK_LATE = _dt0.datetime.now(_zi0.ZoneInfo('Europe/Stockholm')).date() >= _dt0.date(2027, 1, 1)
if os.environ.get('HK_TEST_LATE') == '1': HK_LATE = True  # bara för test av bygget efter nyår
def hk(nu, sen, tag='span'):
    if HK_LATE: return sen
    return f'<{tag} data-hk="nu">{nu}</{tag}><{tag} data-hk="sen" hidden>{sen}</{tag}>' if nu else f'<{tag} data-hk="sen" hidden>{sen}</{tag}>'
def hk_only_now(html, tag='div'):
    return '' if HK_LATE else f'<{tag} data-hk="nu">{html}</{tag}>'
HK_SCRIPT = r"""
const TZ='Europe/Stockholm',Q=9e5,$=i=>document.getElementById(i);
const ymd=t=>new Date(t).toLocaleDateString('sv-SE',{timeZone:TZ});
const st={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
let area=st.get('ek_area')||'SE3';
async function day(a,d){const k='hk_'+a+'_'+d,c=st.get(k);if(c)return c;const [y,m,dd]=d.split('-');
 for(const u of [`https://www.elprisetjustnu.se/api/v1/prices/${y}/${m}-${dd}_${a}.json`,`/api/prices?area=${a}&date=${d}`]){try{const r=await fetch(u);if(r.ok){const j=await r.json();const v=j.map(p=>+p.SEK_per_kWh);if(d<ymd(Date.now()))st.set(k,v);return v}}catch(e){}}return null}
async function run(){
 document.querySelectorAll('#hkA button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.a===area));
 const now=new Date(),today=ymd(now),[y,m]=today.split('-'),days=[];for(let d=1;d<=+today.slice(8);d++)days.push(`${y}-${m}-${String(d).padStart(2,'0')}`);
 $('hkStatus').textContent='Hämtar priser…';
 const res=await Promise.all(days.map(d=>day(area,d)));const ok=res.filter(Boolean),all=ok.flat();
 if(!all.length){$('hkStatus').textContent='Kunde inte hämta priser just nu. Försök igen om en stund.';return}
 const avg=all.reduce((a,b)=>a+b,0)/all.length;
 $('hkAvg').textContent=(avg).toFixed(2).replace('.',',')+' kr';
 $('hkBar').style.width=Math.min(100,avg/2*100)+'%';$('hkBar').style.background=avg>1.5?'var(--hot)':'var(--cold)';
 const mon=now.toLocaleDateString('sv-SE',{month:'long',timeZone:TZ});
 $('hkStatus').innerHTML=`Snittspotpris i ${area} för ${mon} hittills (${ok.length} av ${new Date(+y,+m,0).getDate()} dagar). `+(avg>1.5?`<b style="color:var(--hot)">Över gränsen just nu.</b> Om det håller hela månaden kan högkostnadsskyddet aktiveras.`:`Under gränsen med ${Math.round((1.5-avg)*100)} öre just nu.`)+' Preliminärt – månaden är inte slut och det officiella snittet räknas av myndigheterna.';
}
if($('hkA'))document.getElementById('hkA').addEventListener('click',e=>{const b=e.target.closest('button[data-a]');if(!b)return;area=b.dataset.a;st.set('ek_area',area);run();calc()});
// Januariläget: från 1 januari 2027 kl. 00.00 svensk tid (= 31 december 2026 kl. 23.00 UTC). Räknas utan tidszonsfunktioner.
const LATE_AT=Date.UTC(2026,11,31,23),late=()=>Date.now()>=LATE_AT;
const EN=document.documentElement.lang==='en';
let mode=null;
function applyMode(){const L=late();if(L===mode)return false;mode=L;
 document.querySelectorAll('[data-hk]').forEach(e=>{e.hidden=(e.dataset.hk==='nu')===L});
 if(L)document.title=EN?'Sweden’s 2026 electricity price support (Högkostnadsskyddet 2026) – Din Elvakt':'Högkostnadsskyddet 2026 – Din Elvakt';return true}
// Kalkylator: oktober, november och december 2026. Januari 2027 är aldrig en stödmånad.
// Oktober och november är fastställda: snittet av alla kvartspriser för hela månaden (elprisetjustnu.se, ENTSO-E).
const FIX={'2026-10':{SE1:.3043,SE2:.3652,SE3:.8205,SE4:1.5672},'2026-11':{SE1:.5421,SE2:.536,SE3:1.8516,SE4:2.6407}};
const MONTHS=['2026-10','2026-11','2026-12'],GR=1.5,SHARE=.9,CAP=5000;
// Oktober: förordningen anger ett fast stödbelopp på 7 öre/kWh i SE4 (övriga elområden låg under gränsen)
const RATE={'2026-10':{SE1:0,SE2:0,SE3:0,SE4:.07}};
const TX=EN?{area:'Price area',month:'Month',mn:{'2026-10':'October 2026','2026-11':'November 2026','2026-12':'December 2026'},kwhL:m=>`Your electricity use in ${m}, kWh`,kwhH:'Shown on your electricity bill or in your grid company’s app.',
 avg:(m,a)=>`Average spot price in ${a}, ${m}`,fixed:'Confirmed month: prices for the whole month are available.',prel:(n,t)=>`Preliminary: prices for ${n} of ${t} days. The average can change until the whole month’s prices are available.`,fin:'Final average: prices for all days of the month are available.',
 load:'Fetching prices…',err:'Could not fetch the prices right now. Please try again shortly.',over:o=>`Above the threshold by ${o} öre/kWh.`,under:(m,a)=>`Below the 1.50 kr/kWh threshold. No compensation for ${m} in ${a}.`,
 need:'Enter your electricity use for the month to see an estimate.',fixRate:'The regulation sets a fixed support rate of 7 öre/kWh for October in SE4.',rounded:'The average is shown rounded. The calculation uses the unrounded monthly price, so small differences can occur.',cap:k=>`Compensation is calculated on at most 5,000 kWh per month and metering point. You entered ${k} kWh, so the calculation uses 5,000 kWh.`,bad:'Enter a number of kWh between 1 and 100,000.',res:'Estimated compensation',approx:'(rounded)',calc:(k,o,r)=>`0.9 × ${k} kWh × ${o} = ${r}`,
 note:'This is an estimate. Försäkringskassan (the Swedish Social Insurance Agency) determines the actual amount. VAT is not included.',kr:v=>v.toLocaleString('en-GB',{minimumFractionDigits:2,maximumFractionDigits:2})+' kr',kr0:v=>Math.round(v).toLocaleString('en-GB')+' kr',n:v=>v.toLocaleString('en-GB',{maximumFractionDigits:1})}
:{area:'Elområde',month:'Månad',mn:{'2026-10':'oktober 2026','2026-11':'november 2026','2026-12':'december 2026'},kwhL:m=>`Din elförbrukning i ${m}, kWh`,kwhH:'Står på elräkningen eller i elnätsbolagets app.',
 avg:(m,a)=>`Snittspotpris i ${a}, ${m}`,fixed:'Fastställd månad: priserna för hela månaden finns.',prel:(n,t)=>`Preliminärt: priser för ${n} av ${t} dagar. Snittet kan ändras tills hela månadens priser finns.`,fin:'Slutligt snitt: priserna för alla dagar i månaden finns.',
 load:'Hämtar priser…',err:'Kunde inte hämta priserna just nu. Försök igen om en stund.',over:o=>`Över gränsen med ${o} öre/kWh.`,under:(m,a)=>`Under gränsen på 1,50 kr/kWh. Ingen ersättning för ${m} i ${a}.`,
 need:'Fyll i din förbrukning för månaden för att se en uppskattning.',fixRate:'Förordningen anger ett fast stödbelopp på 7 öre/kWh för oktober i SE4.',rounded:'Snittet visas avrundat. Beräkningen använder det oavrundade månadspriset, så små skillnader kan förekomma.',cap:k=>`Ersättningen räknas på högst 5 000 kWh per månad och uttagspunkt. Du fyllde i ${k} kWh, så beräkningen använder 5 000 kWh.`,bad:'Ange ett antal kWh mellan 1 och 100 000.',res:'Uppskattad ersättning',approx:'(avrundat)',calc:(k,o,r)=>`0,9 × ${k} kWh × ${o} = ${r}`,
 note:'Beräkningen är en uppskattning. Försäkringskassan fastställer det verkliga beloppet. Moms ingår inte.',kr:v=>v.toLocaleString('sv-SE',{minimumFractionDigits:2,maximumFractionDigits:2})+' kr',kr0:v=>Math.round(v).toLocaleString('sv-SE')+' kr',n:v=>v.toLocaleString('sv-SE',{maximumFractionDigits:1})};
const C={m:'2026-12',kwh:''};const DEC={};
async function decAvg(a){if(DEC[a]&&DEC[a].done)return DEC[a];
 // Dagar i december som kan ha priser: till och med i morgon (svensk tid), högst 31
 const out=[],tm=Date.now()+864e5;for(let d=1;d<=31;d++){if(Date.UTC(2026,11,d)-36e5>tm)break;out.push('2026-12-'+String(d).padStart(2,'0'))}
 const res=await Promise.all(out.map(d=>day(a,d)));const ok=res.filter(r=>r&&r.length),all=ok.flat().filter(isFinite);
 const r={avg:all.length?all.reduce((x,y)=>x+y,0)/all.length:null,n:ok.length,done:ok.length===31};DEC[a]=r;return r}
const seg2=(k,val,o,lab)=>`<div class="seg" role="group" aria-label="${lab}">${o.map(([v,l])=>`<button type="button" data-c="${k}" data-v="${v}" aria-pressed="${v===val}">${l}</button>`).join('')}</div>`;
async function calc(){const box=$('hkc');if(!box)return;const a=area,m=C.m,mn=TX.mn[m];
 let h=`<p class="lab2">${TX.area}</p>${seg2('a',a,['SE1','SE2','SE3','SE4'].map(x=>[x,x]),TX.area)}<p class="lab2">${TX.month}</p>${seg2('m',m,MONTHS.map(x=>[x,TX.mn[x].replace(' 2026','')]),TX.month)}
 <label class="lab2" for="hkKwh">${TX.kwhL(mn)}</label><input id="hkKwh" type="number" inputmode="decimal" min="1" step="1" value="${C.kwh}"><p class="meta" style="margin:4px 0 0">${TX.kwhH}</p><div id="hkcOut" aria-live="polite"></div>`;
 box.innerHTML=h;const out=$('hkcOut');
 let avg,stat;if(FIX[m]){avg=FIX[m][a];stat=TX.fixed}else{out.innerHTML=`<p class="meta">${TX.load}</p>`;const r=await decAvg(a);if(C.m!==m||area!==a)return;if(r.avg==null){out.innerHTML=`<p class="meta">${TX.err}</p>`;return}avg=r.avg;stat=r.done?TX.fin:TX.prel(r.n,31)}
 const k=parseFloat(String(C.kwh).replace(',','.')),okK=isFinite(k)&&k>=1&&k<=1e5,rate=RATE[m]?RATE[m][a]:Math.max(0,avg-GR),over=rate>0,base=Math.min(k,CAP);
 let o=`<div class="bignum">${TX.kr(avg)}<span style="font-size:.4em">/kWh</span></div><p class="meta" style="margin:0">${TX.avg(mn,a)} · ${stat}</p>`;
 o+=over?`<p><b>${TX.over(Math.round(rate*100))}</b></p>`:`<p>${TX.under(mn,a)}</p>`;
 if(RATE[m]&&over)o+=`<p class="meta">${TX.fixRate}</p>`;else if(!RATE[m])o+=`<p class="meta">${TX.rounded}</p>`;
 if(over){if(String(C.kwh).trim()==='')o+=`<p class="meta">${TX.need}</p>`;else if(!okK)o+=`<p class="meta" style="color:var(--hot)">${TX.bad}</p>`;
  else{const r=SHARE*base*rate;o+=`<p>${TX.res}: <b style="font-size:1.3em">${TX.kr0(r)}</b></p><p class="meta" style="margin:0">${TX.calc(TX.n(base),RATE[m]?TX.kr(rate):TX.kr(rate)+' '+TX.approx,TX.kr(r))}</p>`+(k>CAP?`<p class="meta" style="color:var(--hot)">${TX.cap(TX.n(k))}</p>`:'')}}
 o+=`<p class="meta">${TX.note}</p>`;out.innerHTML=o}
document.addEventListener('click',e=>{const b=e.target.closest('#hkc button[data-c]');if(!b)return;if(b.dataset.c==='a'){area=b.dataset.v;st.set('ek_area',area);if(!late()&&$('hkA'))run()}else C.m=b.dataset.v;calc()});
document.addEventListener('change',e=>{if(e.target.id==='hkKwh'){C.kwh=e.target.value;calc();const n=$('hkKwh');if(n)n.focus()}});
applyMode();if(!late()&&$('hkA'))run();calc();
setInterval(()=>{if(applyMode()){calc()}},3e4);
"""
pages['guide-hogkostnadsskydd'] = page('guide-hogkostnadsskydd', 'Högkostnadsskyddet 2026' if HK_LATE else 'Högkostnadsskyddet för el 2026', 'Högkostnadsskyddet gällde oktober, november och december 2026. Uppskatta ersättningen i ditt elområde: 90 % av förbrukningen × den del av månadsmedelpriset som överstiger 1,50 kr/kWh.' if HK_LATE else 'Så fungerar högkostnadsskyddet för el 2026: gränsen 1,50 kr/kWh, vem som får ersättning, och en live-mätare för din månad.', article(
 'guide-hogkostnadsskydd', hk('Högkostnadsskyddet för el 2026', 'Högkostnadsskyddet 2026'), '', 'Högkostnadsskydd',
 hk('Blir elen riktigt dyr en hel månad kan du få pengar tillbaka från staten. Så fungerar det – och så här ligger din månad till just nu.', 'Högkostnadsskyddet gällde oktober, november och december 2026. Här kan du uppskatta ersättningen för de månaderna i ditt elområde.'),
 hk('<ul><li>Högkostnadsskyddet gäller oktober, november och december 2026.</li><li>Det utlöses om <b>snittspotpriset i ett elområde överstiger 1,50 kr/kWh under en kalendermånad</b>.</li><li>I oktober 2026 hände det i SE4, där snittet blev cirka 1,57 kr.</li><li>Regeringen har bekräftat att skyddet aktiveras för november i SE3 (snitt cirka 1,85 kr) och SE4 (cirka 2,64 kr). SE1 och SE2 låg långt under.</li><li>För december blir det stöd i SE4 (snitt cirka 1,89 kr), men inte i SE3 (cirka 1,40 kr).</li><li>Skyddet gäller 2026. Det finns ännu inget beslut om ett motsvarande skydd för 2027.</li></ul>', '<ul><li>Högkostnadsskyddet gällde oktober, november och december 2026. För 2027 finns inget beslutat högkostnadsskydd.</li><li>Stöd ges för månader då <b>snittspotpriset i elområdet översteg 1,50 kr/kWh</b>. Regeringen har bekräftat stöd för oktober i SE4 och för november i SE3 och SE4. Enligt elbörsens decemberpriser blir det även stöd för december i SE4, men inte i SE3.</li><li>Försäkringskassan planerar en samlad utbetalning under vårvintern 2027 och fastställer det verkliga beloppet.</li></ul>', 'div'),
 """
"""+hk_only_now("""<h2>Så ligger din månad till just nu</h2>
<div class="card">
<div class="seg" id="hkA" role="group" aria-label="Elområde"><button data-a="SE1">SE1</button><button data-a="SE2">SE2</button><button data-a="SE3">SE3</button><button data-a="SE4">SE4</button></div>
<div class="bignum" id="hkAvg">–</div>
<div class="meter" aria-hidden="true"><i id="hkBar" style="width:0"></i><s style="left:75%"></s></div>
<p id="hkStatus" class="meta" style="margin:0" aria-live="polite">Hämtar priser…</p>
</div>
""")+"""
<style>.lab2{display:block;font-weight:600;margin:14px 0 6px}#hkc input{font:16px Archivo,sans-serif;width:100%;max-width:260px;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid var(--line);background:var(--panel,#fff);color:inherit}#hkc .seg{margin-bottom:4px}</style>
<h2>Räkna på oktober, november och december 2026</h2>
<div class="card" id="hkc"><p class="meta">Kalkylatorn behöver JavaScript för att hämta elpriserna.</p></div>
<p class="meta">Formel: 90 % av månadens förbrukning, högst 5 000 kWh per månad och uttagspunkt, × den del av månadsmedelpriset som överstiger 1,50 kr/kWh. För oktober i SE4 anger förordningen ett fast stödbelopp på 7 öre/kWh. Oktober och november är fastställda månader. December är preliminär tills priserna för hela månaden finns. Januari 2027 och senare månader ingår inte.</p>

<h2>Läget för november 2026</h2>
<p>November blev en mycket dyr elmånad i södra halvan av landet. Så här blev snittpriset på elbörsen för hela månaden:</p>
<table><thead><tr><th>Elområde</th><th>Snitt november</th><th>Stöd för november?</th></tr></thead><tbody>
<tr><td>SE1 Norra Norrland</td><td>cirka 0,5 kr/kWh</td><td>Nej</td></tr>
<tr><td>SE2 Södra Norrland</td><td>cirka 0,5 kr/kWh</td><td>Nej</td></tr>
<tr><td>SE3 Mellersta Sverige</td><td>cirka 1,85 kr/kWh</td><td><b>Ja</b> – 35 öre över gränsen</td></tr>
<tr><td>SE4 Södra Sverige</td><td>cirka 2,64 kr/kWh</td><td><b>Ja</b> – 1,14 kr över gränsen</td></tr>
</tbody></table>
<p>Regeringen har bekräftat att högkostnadsskyddet aktiveras för november i <b>SE3 och SE4</b>. I <b>SE1 och SE2</b> låg snittet långt under gränsen, så där blir det ingen ersättning för november.</p>
<p>Stöd betalas för oktober i SE4 och för november i SE3 och SE4. För december blir det stöd i SE4, där snittet blev cirka 1,89 kr/kWh, men inte i SE3, där det blev cirka 1,40 kr. Försäkringskassan planerar en samlad utbetalning under vårvintern 2027.</p>
<p>Ersättningen beräknas på 90 % av den el du använt, för den del av månadssnittet som ligger över 1,50 kr. Stödet inkluderar inte moms.</p>
<p>Du behöver inte ansöka om stödet. Den som inte tidigare har registrerat konto hos Försäkringskassan kan behöva lämna kontouppgifter när Försäkringskassan öppnar den möjligheten. Utbetalningen kommer ändå, men kan ta längre tid utan registrerat konto.</p>

<h2>"""+hk('Gäller skyddet efter nyår?','Gäller skyddet 2027?')+"""</h2>
<p>"""+hk('Inte som det ser ut i dag. Högkostnadsskyddet gäller kalenderåret 2026, och det finns ännu inget beslut om ett motsvarande skydd för 2027.','Nej. Högkostnadsskyddet gällde oktober, november och december 2026. För 2027 finns inget beslutat högkostnadsskydd.')+""" Budgetöverenskommelsen mellan SD, M, KD och L avsätter cirka två miljarder kronor till elstöd 2027, men hur stödet ska utformas är ännu inte bestämt. <a href="/nyhet-elstod-2027-budget">Läs mer i vår nyhet.</a></p>

<h2>Hur fungerar skyddet?</h2>
<p>Regeringen har beslutat om ett högkostnadsskydd under 2026. Det utgår om månadsmedelpriset på elbörsen i ett elprisområde blir högre än 1,50 kr per kWh under en kalendermånad. Det är alltså <b>snittet för hela månaden</b> som räknas, inte enskilda dyra timmar.</p>
<p>Enligt regeringens presentation den 3 november 2026 beräknas ersättningen på 90 % av den el du använt, och utgår från månadsmedelpriset – nätavgift, skatter och moms räknas inte in.</p>

<h2>Ett förenklat räkneexempel</h2>
<p>Säg att snittet i ditt elområde blir 1,60 kr/kWh en månad och att du använder 1 600 kWh. Då ligger priset 10 öre över gränsen. Ersättningen skulle bli ungefär 0,10 kr × 1 600 kWh × 90 % = <b>cirka 144 kr</b>. Det är alltså ett skydd mot extrema månader, inte en rabatt på en vanlig vinter.</p>
<p class="meta">Förenklat exempel för att visa principen. De exakta villkoren bestäms i en förordning.</p>

<h2>Vem får pengarna och när?</h2>
<p>Stöd betalas för oktober i SE4 och för november i SE3 och SE4, och för december i SE4. Försäkringskassan planerar en samlad utbetalning under vårvintern 2027. Du behöver inte ansöka om stödet. Den som inte tidigare har registrerat konto hos Försäkringskassan kan behöva lämna kontouppgifter när Försäkringskassan öppnar den möjligheten.</p>
<p>De exakta villkoren – till exempel vilket datum som avgör vem som har rätt till ersättning – fastställs i en särskild förordning. Regeringen beslutade förordningen den 17 december 2026.</p>
""",
 ('Följ priset varje dag', 'Dagens elpris visar kvartspriserna i ditt elområde – i dag och i morgon.', '/idag', 'Dagens elpris'),
 [('Regeringen – Frågor och svar om högkostnadsskyddet för el', 'https://www.regeringen.se/regeringens-politik/energi/fragor-och-svar-om-hogkostnadsskyddet-for-el/'),
  ('Regeringen – Högkostnadsskyddet aktiveras för elområde 4', 'https://www.regeringen.se/pressmeddelanden/2026/10/hogkostnadsskyddet-aktiveras-for-elomrade-4/'),
  ('Regeringen – Presentation 3 november 2026 om högkostnadsskyddets utformning', 'https://www.regeringen.se/contentassets/e505fd0dfd63491d90b8ac210629a0d8/presentationsbilder-fran-presstraff-den-3-november-2026-om-hogkostnadsskyddets-utformning/'),
  ('Hurbra.se – Elstöd 2026: vem får ersättning och när?', 'https://hurbra.se/elstod-2026-hogkostnadsskydd/'),
  ('Hurbra.se – Elprischocken i november: så mycket kan du få i elstöd', 'https://hurbra.se/elstod-november-2026/'),
  ('TT via Realtid – Elprischocken: dyraste räkningen på fyra år (november 2026)', 'https://www.realtid.se/tt-nyhet/elprischocken-dyraste-rakningen-pa-fyra-ar/'),
  ('TT via TV4 – Busch: elstöd för oktober betalas ut senare', 'https://www.tv4.se/artikel/tt-261103-elstod1-30844914/busch-elstod-for-oktober-betalas-ut-senare'),
  ('Regeringen – Frågor och svar om det tillfälliga el- och gasstödet', 'https://regeringen.se/regeringens-politik/energi/fragor-och-svar-om-det-tillfalliga-el--och-gasstodet/')], upd='13 december 2026'), HK_SCRIPT)

# ---------- 5. Varför stiger elen? ----------
STEPS = [('Vattenkraft', 10, 34, '#17a2c6'), ('Kärnkraft', 18, 22, '#3fb5d3'), ('Vindkraft', 4, 18, '#7fd0e3'),
         ('Kraftvärme', 55, 9, '#c9a227'), ('Import (gas, Europa)', 140, 17, '#ff4f1f')]
def merit_svg():
    W, H, x, o = 640, 300, 50, ''
    maxp = 160
    for name, p, w, c in STEPS:
        ww = w / 100 * (W - 70); h = p / maxp * (H - 70)
        o += f'<rect x="{x:.1f}" y="{H-40-h:.1f}" width="{ww-3:.1f}" height="{h:.1f}" fill="{c}" rx="3"/>'
        o += f'<text x="{x+ww/2:.1f}" y="{H-22}" text-anchor="middle" font-size="12" fill="currentColor">{name.split(" (")[0]}</text>'
        x += ww
    for dx, lab, col in [(0.62, 'Mild, blåsig dag', '#0b7d5a'), (0.93, 'Kall, vindstilla kväll', '#ff4f1f')]:
        xx = 50 + dx * (W - 70)
        o += f'<line x1="{xx:.1f}" x2="{xx:.1f}" y1="20" y2="{H-40}" stroke="{col}" stroke-width="2.5" stroke-dasharray="6 4"/>'
        o += f'<text x="{xx-6:.1f}" y="34" text-anchor="end" font-size="13" font-weight="700" fill="{col}">{lab}</text>'
    o += f'<text x="50" y="14" font-size="12" fill="currentColor" opacity=".7">Kostnad att producera ↑</text><text x="{W-20}" y="{H-4}" text-anchor="end" font-size="12" fill="currentColor" opacity=".7">Mängd el som behövs →</text>'
    return f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:auto;color:var(--ink)" role="img" aria-label="Budtrappan: billig vatten-, kärn- och vindkraft först, dyr import sist. När efterfrågan är hög sätts priset av det dyraste kraftslaget som behövs.">{o}</svg>'

pages['guide-varfor-dyr-el'] = page('guide-varfor-dyr-el', 'Varför är elen så dyr just nu?', 'Därför stiger elpriset: kyla, vind, vattenmagasin, kärnkraft och gaspriser i Europa – förklarat enkelt, med läget i december 2026.', article(
 'guide-varfor-dyr-el', 'Varför är elen så dyr just nu?', '', 'Varför dyr el',
 'Elpriset kan tredubblas från en dag till en annan. Det beror nästan alltid på samma fem saker – och på hur priset räknas fram.',
 '<ul><li>Elpriset sätts av det <b>dyraste kraftslaget som behövs</b> för att täcka efterfrågan just den kvarten.</li><li>Kyla, svag vind, låga vattenmagasin och kärnkraft som står still gör att dyrare el – ofta från gas i Europa – måste in.</li><li>Prisskillnader mellan norra och södra Sverige kan bland annat uppstå när överföringskapaciteten mellan elområdena är begränsad. Priserna påverkas också av var elen produceras och används, vädret och handeln med omgivande elmarknader.</li></ul>',
 f"""
<h2>Så sätts elpriset – budtrappan</h2>
<p>Varje dag lämnar elproducenterna bud på elbörsen Nord Pool för varje kvart nästa dygn. Budet speglar vad det kostar dem att producera. De billigaste budsen används först: vattenkraft, kärnkraft och vindkraft. Räcker de inte måste dyrare kraft in – kraftvärme, och import från länder där el görs av gas eller kol.</p>
<p><b>Den sista, dyraste kraften som behövs sätter priset för alla.</b> Därför kan priset rusa fast det mesta av elen i Sverige är billig att producera: det räcker att lite dyr el behövs för att hela priset höjs.</p>
<div class="card">{merit_svg()}
<p class="meta" style="margin:8px 0 0">Förenklad bild för att visa principen – inte verkliga kostnader eller mängder. En mild, blåsig dag räcker den billiga elen. En kall, vindstilla kväll behövs den dyraste.</p></div>

<h2>De fem sakerna som styr priset</h2>
<h3>1. Kyla</h3>
<p>När det är kallt går värmepumpar och elelement för fullt. Efterfrågan stiger, och dyrare kraft behövs för att täcka den. Kalla dagar i hela Europa samtidigt är värst, eftersom grannländerna då också behöver mer el.</p>
<h3>2. Vind</h3>
<p>Vindkraften kostar nästan ingenting att köra när det blåser. Kalla, gråa och vindstilla dagar – det som på danska kallas <i>dunkelflaute</i> – faller den bort precis när den behövs mest.</p>
<h3>3. Vatten i magasinen</h3>
<p>Vattenkraften är Nordens batteri. När magasinen är lägre än normalt efter en torr period blir vattnet mer värt att spara, och producenterna lägger högre bud.</p>
<h3>4. Kärnkraft som står still</h3>
<p>Sveriges sex reaktorer står för en stor del av elen i södra halvan av landet. Revisioner och oplanerade fel tar bort mycket billig el på en gång, och det märks direkt i SE3 och SE4.</p>
<h3>5. Europa och gaspriset</h3>
<p>Sverige är ihopkopplat med grannländerna via kablar. Där sätts elpriset ofta av gaskraftverk, så ett högre gaspris kan dra upp priset även här – särskilt i södra Sverige.</p>

<h2>Varför är södra Sverige dyrare?</h2>
<p>Det mesta av vattenkraften finns i norr, men de flesta som använder el bor i söder. Ledningarna mellan norr och söder har ett tak. När de är fulla kan billig norrländsk el inte flyttas söderut, och SE3 och SE4 får i stället närma sig priserna i Danmark och Tyskland. Det är därför Sverige är uppdelat i fyra elområden med olika pris. Jämför områdena i <a href="/nyheter">Elprisnytt</a>.</p>

<h2>Varför är kvällen dyrast?</h2>
<p>Mellan ungefär 17 och 20 lagar folk mat, tvättar, laddar bilen och kommer hem till kalla hus – samtidigt som industrin fortfarande går och solelen är borta. Natten och mitt på dagen är ofta billigare. <a href="/idag">Dagens elpris</a> visar exakt när.</p>

<h2>Läget i början av december 2026</h2>
<ul>
<li><b>Lägre vattenmagasin</b> än normalt i Norden efter perioder med lite nederbörd, enligt branschbedömningar under hösten.</li>
<li><b>Kärnkraft:</b> Ringhals 3, som stått avställd sedan maj, har fått sin återstart framflyttad till den 7 januari. Ringhals 4 stoppades den 1 december efter ett läckage och väntas starta igen på kvällen den 12 december, två dagar tidigare än planerat, med full produktion från den 14 december. Båda datumen är preliminära. <a href="/nyhet-ringhals-4-startar-tidigare">Läs mer i vår nyhet.</a></li>
<li><b>Kyla och svag vind i Europa:</b> i Danmark var november den dyraste månaden sedan 2022, med vindstilla, kalla dagar och dyr gas som förklaringar, och prognoserna pekar på en kall start på december.</li>
</ul>
<p class="meta">Läget ändras snabbt. Uppgifterna gäller när artikeln uppdaterades.</p>

<h2>Vad kan du göra?</h2>
<ul>
<li><b>Flytta förbrukning</b> till de billigaste timmarna – med kvartspris lönar det sig direkt.</li>
<li><b>Kolla ditt avtal</b> – ett tillsvidareavtal eller högt påslag kostar dig mer än det behöver.</li>
<li><b>Håll koll på högkostnadsskyddet</b> – blir december dyr nog kan du få pengar tillbaka.</li>
</ul>
""",
 ('Se när elen är billigast i dag', 'Kvart för kvart, i ditt elområde – med påminnelser.', '/idag', 'Dagens elpris'),
 [('TT/Via – Elpriserna stiger, därför är det dyrare just nu', 'https://via.tt.se/pressmeddelande/4585224/elpriserna-stiger-darfor-ar-det-dyrare-just-nu?publisherId=3237273&lang=sv'),
  ('TV4/TT – Återstart av reaktor försenas ytterligare (Ringhals 3)', 'https://www.tv4.se/artikel/tt-261119-karnkraft1-5e95f49d/aterstart-av-reaktor-forsenas-ytterligare'),
  ('Hurbra.se – Vilka svenska kärnreaktorer är i drift?', 'https://hurbra.se/karnreaktorer-i-drift-16-november-2026/'),
  ('TV 2 (Danmark) – Elprisen rammer højeste niveau i fire år', 'https://nyheder.tv2.dk/samfund/2026-11-29-elprisen-rammer-hoejeste-niveau-i-fire-aar'),
  ('Nyheder24 – Så blir elpriset i vinter (Svenska kraftnäts bedömning)', 'https://nyheter24.se/nyheter/ekonomi/privatekonomi/1518475-ny-prognos-sa-blir-elpriserna-vintern-2026-pekar-at-ett-hall')]))


# ---------- Om ----------
pages['om'] = page('om', 'Om Din Elvakt', 'Din Elvakt drivs av Omar Jobe, energiingenjör i Stockholm som arbetar med solcells-, batteri- och laddboxprojekt. Raka svar om elen – utan säljsnack.', """<main class="wrap">
<h1>Om Din Elvakt</h1>
<p class="lead">Din Elvakt är en oberoende svensk informationssajt som har skapats av Omar Jobe, energiingenjör i Stockholm. Syftet är att göra elpriser, elavtal och elräkningar lättare att förstå och att hjälpa hushåll och småföretag att fatta välgrundade beslut om sin elanvändning.</p>
<p class="meta">Senast uppdaterad """+UPD+"""</p>
<div class="card" style="display:flex;gap:22px;align-items:center;flex-wrap:wrap;margin:22px 0">
<img src="/img/omar.jpg" alt="Omar Jobe, grundare av Din Elvakt" width="150" height="150" style="border-radius:50%;object-fit:cover;flex:none">
<div style="flex:1 1 260px"><b style="font-size:22px;font-stretch:85%">Omar Jobe</b><br><span class="meta">Grundare av Din Elvakt · Stockholm</span>
<ul style="margin:10px 0 6px;padding-left:20px">
<li>Energiingenjör, YH-utbildning på Nackademin</li>
<li>Arbetar med solcells-, batteri- och laddboxprojekt</li>
<li>Bakgrund inom elinstallation</li>
</ul>
<a href="https://www.linkedin.com/in/omar-j-32abab380/" rel="noopener" target="_blank">Följ mig på LinkedIn</a></div></div>

<h2>Hej!</h2>
<p>Mitt namn är <b>Omar Jobe</b> och jag är nyutexaminerad <b>energiingenjör</b>. Jag har studerat två år på YH-utbildningen till energiingenjör på Nackademin, där jag bland annat arbetat med energiberäkningar, investeringskalkyler och livscykelkostnader. I mitt examensarbete räknade jag på vad sol- och batterilösningar faktiskt ger tillbaka: produktion, egenanvändning, kostnad och återbetalningstid.</p>

<h2>Det här jobbar jag med i dag</h2>
<p>I dag arbetar jag med <b>kvalitetssäkring och samordning av energiprojekt</b> inom solceller, batterier och laddboxar. Varje dag granskar jag tekniska underlag för hushållens installationer – från takfästen till installationsförutsättningar – innan arbetet sätts igång. Innan dess har jag arbetat som elektrikerassistent med elinstallationer och gått El- och energiprogrammet på gymnasiet. Jag har alltså sett elen både från ritbordet och ute på plats.</p>

<h2>Mitt mål med Din Elvakt</h2>
<p>Jag vill ge <b>privatpersoner och företag</b> en tydlig inblick i elen de använder: varför den ibland blir så dyr, vad som egentligen står på elräkningen och vad man kan göra för att betala mindre. När elpriset rusar på vintern frågar alla samma sak – och svaren är ofta gömda bakom facktermer och säljsnack. Här får du raka svar och verktyg som räknar på riktiga priser.</p>

<h2>Därför kan du lita på Din Elvakt</h2>
<ul>
<li><b>Riktiga priser.</b> Spotpriserna hämtas via elprisetjustnu.se, baserat på data från ENTSO-E, och uppdateras varje dag.</li>
<li><b>Faktakollat.</b> Guiderna bygger på källor som Skatteverket, regeringen och Energimarknadsinspektionen och ses över varje månad. Källorna står under varje artikel.</li>
<li><b>Oberoende.</b> Din Elvakt är inte knuten till något elbolag eller elnätsbolag, och jag säljer inga elavtal.</li>
<li><b>Öppet om pengar.</b> Sajten har i dag inga annonser, betalda samarbeten eller provisioner. Om det ändras märks betalda länkar tydligt och påverkar aldrig uträkningarna.</li>
<li><b>Testad externt.</b> En kommunal energi- och klimatrådgivare har testat sidan. Synpunkterna ledde till tydligare grafer och uträkningar. För personlig, kostnadsfri och opartisk rådgivning kan du hitta din kommunala rådgivare via <a href="https://energiochklimatradgivningen.se/" rel="noopener" target="_blank">energiochklimatradgivningen.se</a>.</li>
<li><b>Din data stannar hos dig.</b> Din förbrukningsfil läses bara i din egen webbläsare. <a href="/integritet">Läs mer om integritet</a>.</li>
</ul>

<h2>Hur sajten finansieras</h2>
<p>Din Elvakt har i dag inga intäkter: inga annonser, inga betalda samarbeten och inga provisioner. Om sajten i framtiden får intäkter, till exempel via annonslänkar, kommer de alltid att vara tydligt märkta och aldrig påverka uträkningarna. Integritetstexten uppdateras innan något sådant införs.</p>

<h2>Hör av dig</h2>
<p>Har du en fråga om din elräkning, ett tips eller hittat ett fel? Mejla <b>dinelvakt@gmail.com</b> eller skriv till mig på <a href="https://www.linkedin.com/in/omar-j-32abab380/" rel="noopener" target="_blank">LinkedIn</a> – jag läser allt.</p>
</main>""", '', '/om')

# ---------- Hub ----------
# ---------- 6. Elområden ----------
pages['guide-elomraden'] = page('guide-elomraden', 'Elområden SE1–SE4 – vad betyder de?', 'Sveriges fyra elområden förklarade: SE1 Luleå, SE2 Sundsvall, SE3 Stockholm och SE4 Malmö. Så vet du vilket du tillhör och varför priset kan skilja.', article(
 'guide-elomraden', 'Elområden SE1–SE4 – vad betyder de?', '', 'Elområden',
 'Sverige är uppdelat i fyra elområden med var sitt elpris. Så vet du vilket du tillhör – och varför priset ibland skiljer mycket mellan dem.',
 '<ul><li>Sedan den 1 november 2011 är Sverige indelat i fyra elområden: <b>SE1 Luleå, SE2 Sundsvall, SE3 Stockholm och SE4 Malmö</b>.</li><li>Elområdet avgör vilket spotpris du betalar. Det beror på var elen används, inte på var ditt elbolag finns.</li><li>Ditt elområde står på fakturan. Bor du nära en gräns är det adressen som avgör.</li></ul>',
 """
<h2>De fyra elområdena</h2>
<div class="scroll"><table>
<tr><th>Elområde</th><th>Exempel på orter</th><th>Vanligt prisläge</th></tr>
<tr><td><b>SE1</b> Luleå</td><td>Luleå, Kiruna, Skellefteå</td><td>Oftast lägst</td></tr>
<tr><td><b>SE2</b> Sundsvall</td><td>Sundsvall, Östersund, Härnösand</td><td>Oftast lågt</td></tr>
<tr><td><b>SE3</b> Stockholm</td><td>Stockholm, Göteborg, Uppsala, Karlstad</td><td>Ofta högre</td></tr>
<tr><td><b>SE4</b> Malmö</td><td>Malmö, Helsingborg, Kalmar, Växjö</td><td>Oftast högst</td></tr>
</table></div>
<p class="meta">Prisläget är en generell bild. Vissa dagar är priset detsamma i flera elområden, och ibland kan ordningen se annorlunda ut.</p>

<h2>Varför finns elområden?</h2>
<p>Elområdena infördes av Svenska kraftnät den 1 november 2011. Gränserna går där överföringen i stamnätet ofta är begränsad. När ledningarna mellan områdena räcker till blir priset ofta detsamma i flera områden. När de inte räcker till kan priserna skilja sig åt.</p>
<p>Prisskillnader mellan norra och södra Sverige kan bland annat uppstå när överföringskapaciteten mellan elområdena är begränsad. Priserna påverkas också av var elen produceras och används, vädret och handeln med omgivande elmarknader. Läs mer i <a href="/guide-varfor-dyr-el">Varför är elen så dyr just nu?</a></p>

<h2>Hur vet jag vilket elområde jag bor i?</h2>
<ul>
<li><b>Titta på fakturan</b> från ditt elhandelsföretag. Elområdet står ofta som SE1–SE4 eller som elområde 1–4.</li>
<li><b>Fråga ditt elnätsföretag</b> om du inte har någon faktura än, till exempel efter en flytt.</li>
<li><b>Använd en jämförelsetjänst</b> som frågar efter postnummer, till exempel Elpriskollen hos Energimarknadsinspektionen.</li>
</ul>
<p>Några kommuner ligger på gränsen mellan två elområden. Där är det adressen som avgör.</p>

<h2>Vad betyder elområdet för mig?</h2>
<p>Med kvartspris eller timpris följer ditt pris spotpriset i elområdet för varje kvart eller timme. Med månadspris betalar du elhandlarens månadspris för området. Fastprisavtal kan också erbjudas till olika priser i olika elområden. Energiskatt och moms beror inte på elområdet. Högkostnadsskyddet 2026 räknas per elområde.</p>

<h2>Kan indelningen ändras?</h2>
<p>Svenska kraftnät utreder på regeringens uppdrag alternativa elområdesindelningar, bland annat en sammanslagning av SE1 och SE2. Det är en utredning, inget beslut.</p>
""",
 ('Jämför elområdena i dag', 'Elprisnytt visar dagens och morgondagens pris i alla fyra elområden.', '/nyheter', 'Till Elprisnytt'),
 [('Nord Pool – Changes in Elspot from 1 November 2011 (engelska)', 'https://nordpoolgroup.com/en/message-center-container/newsroom/exchange-message-list/2011/Q4/No-562011---Changes-in-Elspot-from-1-November-2011'),
  ('SVT – Elpriskollen: elpriset i olika elområden', 'https://www.svt.se/datajournalistik/elpriskollen/'),
  ('Svenska kraftnät – Frågor och svar från aktörsmöte 5 november 2025 om elområdesindelning', 'https://www.svk.se/4af4b3/contentassets/1e1f7bbfa32d4894b8359bb44a65fd1a/fragor-och-svar-fran-aktorsmote-20251105.pdf'),
  ('Energimarknadsinspektionen – Elpriskollen', 'https://elpriskollen.se/')]))

# ---------- 7. Energiskatt ----------
pages['guide-energiskatt'] = page('guide-energiskatt', 'Energiskatt på el – och nedsatt skatt i norr', 'Energiskatten på el 2026 och 2027, vem som tar ut den och vilka kommuner i norra Sverige som har nedsatt energiskatt.', article(
 'guide-energiskatt', 'Energiskatt på el – och nedsatt skatt i norr', '', 'Energiskatt',
 'Energiskatten är densamma oavsett elavtal och tas ut via elnätsfakturan. I vissa kommuner i norra Sverige är den lägre.',
 '<ul><li>2026 är energiskatten <b>36,0 öre/kWh</b>, eller 45 öre med moms. Den sänktes från 43,9 öre den 1 januari 2026.</li><li>2027 blir den 36,2 öre/kWh, eller 45,25 öre med moms. Regeringen föreslår att skatten sänks tillbaka till 36,0 öre från den 1 februari 2027. Riksdagen har ännu inte beslutat. <a href="/nyhet-elskatt-sanks-februari-2027">Läs mer i vår nyhet.</a></li><li>I vissa kommuner i norra Sverige är skatten <b>9,6 öre lägre</b> för hushåll och företag i tjänstesektorn.</li></ul>',
 """
<h2>Vad är energiskatt?</h2>
<p>Energiskatt är en skatt till staten för varje kilowattimme el du använder. Den är densamma oavsett vilket elhandelsföretag eller avtal du har. Elnätsföretaget redovisar skatten och tar ut den via elnätsfakturan. Moms på 25 % läggs även på energiskatten.</p>
<p>Eftersom skatten tas ut per kWh sänker en lägre elanvändning den totala energiskatt du betalar.</p>

<h2>Skattesatser</h2>
<div class="scroll"><table>
<tr><th>År</th><th>Exkl. moms</th><th>Inkl. moms</th><th>Nedsatt skatt, exkl. moms</th></tr>
<tr><td>2026</td><td>36,0 öre/kWh</td><td>45,0 öre/kWh</td><td>26,4 öre/kWh</td></tr>
<tr><td>2027</td><td>36,2 öre/kWh</td><td>45,25 öre/kWh</td><td>26,6 öre/kWh</td></tr>
<tr><td>Från 1 feb 2027 (förslag)</td><td>36,0 öre/kWh</td><td>45,0 öre/kWh</td><td>26,4 öre/kWh</td></tr>
</table></div>

<h2>Vilka kommuner har nedsatt energiskatt?</h2>
<ul>
<li>Samtliga kommuner i Norrbottens, Västerbottens och Jämtlands län</li>
<li>Sollefteå, Ånge och Örnsköldsvik i Västernorrlands län</li>
<li>Ljusdal i Gävleborgs län</li>
<li>Malung-Sälen, Mora, Orsa och Älvdalen i Dalarnas län</li>
<li>Torsby i Värmlands län</li>
</ul>
<p>Nedsättningen gäller hushåll och företag i tjänstesektorn. El som används i till exempel industriell verksamhet, yrkesmässigt jord- eller skogsbruk, yrkesmässig vattenbruksverksamhet, landström eller tåg omfattas inte.</p>

<h2>Behöver jag ansöka?</h2>
<p>Nej. Avdraget görs av den som överför elen till dig, oftast elnätsföretaget. Du kan kontrollera att det stämmer genom att titta på energiskatten på elnätsfakturan: 2026 ska den vara 26,4 öre/kWh exklusive moms, eller 33 öre med moms.</p>

<h2>Räkneexempel för 2026</h2>
<div class="scroll"><table>
<tr><th>Förbrukning per år</th><th>Energiskatt inkl. moms</th><th>Med nedsatt skatt</th></tr>
<tr><td>2 000 kWh (lägenhet)</td><td>900 kr</td><td>660 kr</td></tr>
<tr><td>20 000 kWh (eluppvärmd villa)</td><td>9 000 kr</td><td>6 600 kr</td></tr>
</table></div>
""",
 ('Räkna med rätt skattesats', 'I kalkylen på Dagens elpris kan du välja normal eller nedsatt energiskatt.', '/idag', 'Till Dagens elpris'),
 [('Skatteverket – Skatt på el', 'https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/energiskatter/skattpael'),
  ('Skatteverket – Sänkt skatt på el 1 januari 2026', 'https://www.skatteverket.se/foretag/skatterochavdrag/punktskatter/nyheterinompunktskatter/2025/nyheterinompunktskatter/sanktskattpael1januari2026.5.1522bf3f19aea8075ba96f.html'),
  ('Svensk författningssamling – SFS 2026:1859 om energiskatt på el för 2027', 'https://svenskforfattningssamling.se/sites/default/files/sfs/2026-11/SFS2026-1859.pdf')]))

# ---------- 8. Ny i Sverige ----------
pages['guide-ny-i-sverige'] = page('guide-ny-i-sverige', 'Ny i Sverige? Så fungerar elavtal och elräkningen', 'En enkel ingång för dig som är ny i Sverige eller har flyttat in i din första bostad: två fakturor, avtalsformer, elområden, skatt och vad du ska leta efter på fakturan.', article(
 'guide-ny-i-sverige', 'Ny i Sverige? Så fungerar elavtal och elräkningen', '', 'Ny i Sverige',
 'En snabb översikt för dig som är ny i Sverige eller har flyttat in i din första bostad: vem du betalar, vad du kan välja och vad du ska leta efter på fakturan.',
 '<ul><li>Du betalar två företag: <b>elhandelsföretaget</b> för själva elen och <b>elnätsföretaget</b> för överföringen.</li><li>Elhandelsföretaget väljer du själv. Elnätsföretaget beror på var du bor.</li><li>Väljer du inget elavtal får du ett <b>anvisat avtal</b>, som ofta är dyrare än ett avtal du väljer själv.</li></ul>',
 """
<h2>1. Betalar du för elen själv?</h2>
<p>Kontrollera först ditt hyresavtal eller fråga hyresvärden eller bostadsrättsföreningen om hushållselen ingår. I många hyreslägenheter betalar du hushållselen själv, medan värmen ofta ingår i hyran. Ansvarar du själv för elen behöver du normalt både ett elnätsavtal och ett elhandelsavtal.</p>

<h2>2. Två företag, två avtal</h2>
<p><b>Elnätsföretaget</b> äger ledningarna fram till din bostad. Det bestäms av adressen och går inte att byta. <b>Elhandelsföretaget</b> säljer elen till dig, och där kan du välja bland många företag. Vissa företag skickar en gemensam faktura, men det är fortfarande två avtal. <a href="/guide-elrakningen">Så läser du din elräkning</a>.</p>

<h2>3. Välj avtalsform</h2>
<ul>
<li><b>Kvartspris eller timpris</b> – priset följer elbörsen varje kvart respektive timme.</li>
<li><b>Rörligt månadspris</b> – du betalar månadens snittpris.</li>
<li><b>Fast pris</b> – samma pris under hela avtalstiden.</li>
<li><b>Anvisat avtal</b> – det du får om du inte väljer själv. Du kan när som helst välja ett annat elavtal, och uppsägningstiden får vara högst 14 dagar.</li>
</ul>
<p><a href="/guide-elavtal">Jämför avtalsformerna</a>.</p>

<h2>4. Ta reda på ditt elområde</h2>
<p>Sverige är indelat i fyra elområden, SE1–SE4, med olika elpris. Elområdet beror på var du bor. <a href="/guide-elomraden">Läs om elområdena</a>.</p>

<h2>5. Skatt och moms</h2>
<p>Ovanpå elpriset betalar du energiskatt och 25 % moms. Energiskatten tas ut via elnätsfakturan och är lägre i vissa kommuner i norra Sverige. <a href="/guide-energiskatt">Läs om energiskatten</a>.</p>

<h2>Det här ska du leta efter på fakturan</h2>
<div class="scroll"><table>
<tr><th>Ord på fakturan</th><th>Vad det betyder</th></tr>
<tr><td>Elområde (SE1–SE4)</td><td>Vilket elpris du följer</td></tr>
<tr><td>Anläggnings-ID</td><td>Numret för din elanslutning, behövs när du tecknar elavtal</td></tr>
<tr><td>Beräknad årsförbrukning</td><td>Hur mycket el du använder per år, i kWh</td></tr>
<tr><td>Påslag</td><td>Elhandelsföretagets avgift ovanpå spotpriset</td></tr>
<tr><td>Månadsavgift eller fast avgift</td><td>Fast avgift till elhandelsföretaget</td></tr>
<tr><td>Överföringsavgift och nätabonnemang</td><td>Det du betalar elnätsföretaget</td></tr>
<tr><td>Energiskatt och moms</td><td>Skatter till staten</td></tr>
<tr><td>Anvisat avtal eller tillsvidareavtal</td><td>Du har inte valt något elavtal själv</td></tr>
</table></div>

<h2>Hitta din årsförbrukning</h2>
<p>Den står ofta som beräknad årsförbrukning på fakturan. Du kan också logga in på elnätsföretagets Mina sidor och titta under förbrukning eller mätvärden. Har du nyss flyttat in kan du använda den tidigare förbrukningen för bostaden som en grov uppskattning, om du får tillgång till den.</p>

<h2>Här kan du få hjälp</h2>
<ul>
<li><b>Energimarknadsbyrån</b> ger oberoende råd om elavtal och elmarknaden.</li>
<li><b>Elpriskollen</b> hos Energimarknadsinspektionen jämför elavtal och finns även på engelska.</li>
<li><b>Kommunens energi- och klimatrådgivning</b> ger kostnadsfria och opartiska råd.</li>
</ul>
""",
 ('Kolla ditt elavtal', 'Svara på tre frågor och se vad du betalar och hur avtalsformerna jämför sig.', '/avtal', 'Kolla mitt avtal'),
 [('Energimarknadsbyrån – oberoende råd om elavtal', 'https://www.energimarknadsbyran.se/'),
  ('Energimarknadsinspektionen – About Elpriskollen (engelska)', 'https://elpriskollen.se/sidor-engelska/about-elpriskollen.html'),
  ('Riksdagen – Prop. 2016/17:13 Anvisade elavtal (högst 14 dagars uppsägningstid)', 'https://data.riksdagen.se/dokument/H40313')]))

ARTS = [('guide-hogkostnadsskydd', 'Högkostnadsskyddet för el 2026', 'Får du pengar tillbaka i december? Live-mätare för ditt elområde.', 'Aktuellt', True),
        ('guide-varfor-dyr-el', 'Varför är elen så dyr just nu?', 'Budtrappan, kylan, vinden och kärnkraften – därför hoppar priset, och läget i december.', 'Aktuellt', False),
        ('guide-elrakningen', 'Så läser du din elräkning', 'Två fakturor, tio rader – vart varje krona går och vad du kan påverka.', 'Börja här', False),
        ('guide-elavtal', 'Kvartspris, rörligt eller fast?', 'De fyra elavtalen jämförda – och tre frågor som avgör vilket du ska välja.', 'Välja avtal', False),
        ('guide-effektavgift', 'Effektavgift – vad gäller nu?', 'Kravet slopades 2026. Så ser det ut hos Ellevio, E.ON, Vattenfall och andra.', 'Elnät', False),
        ('guide-elomraden', 'Elområden SE1–SE4', 'Varför priset skiljer mellan norr och söder – och hur du ser vilket område du tillhör.', 'Elpriset', False),
        ('guide-energiskatt', 'Energiskatt och nedsatt skatt i norr', 'Skattesatser 2026 och 2027, och vilka kommuner som har lägre energiskatt.', 'Skatt', False),
        ('guide-ny-i-sverige', 'Ny i Sverige?', 'Två fakturor, avtalsformer, elområden och vad du ska leta efter på fakturan.', 'Börja här', False)]
FEAT = 'guide-varfor-dyr-el'
_f = [a for a in ARTS if a[0] == FEAT][0]
cards = (f'<div class="feat"><a class="feat-main" href="/{_f[0]}"><small>Mest läst · {_f[3]}</small><h2>{_f[1]}</h2><p>{_f[2]}</p><em>Läs guiden →</em></a><div class="feat-list">'
         + ''.join(f'<a href="/{s}"><small>{tg}</small><b>{t}</b><span>{d}</span></a>' for s, t, d, tg, b in ARTS if s != FEAT) + '</div></div>')

pages['guide'] = page('guide', 'Energiguide', 'Energiguiden från Din Elvakt: elräkningen, elavtal, effektavgift och högkostnadsskydd enkelt förklarat.', f"""<main class="wrap wide">
<h1>Energiguide</h1>
<p class="lead">Allt om el och elräkningen – enkelt förklarat, faktakollat och uppdaterat för vintern 2026.</p>
{cards}
<h2>Snabba svar</h2>
<div class="scroll"><table>
<tr><th>Fråga</th><th>Svar</th></tr>
<tr><td>Hur hög är energiskatten?</td><td>36,0 öre/kWh under 2026, 45 öre med moms.</td></tr>
<tr><td>Vad kostar det att köra en tvättmaskin?</td><td>Det beror på program och dagens elpris. <a href="/vad-kostar-en-tvattmaskin">Räkna ut vad en tvätt kostar i dag</a>.</td></tr>
<tr><td>När släpps morgondagens elpris?</td><td>Runt kl 13 dagen innan. <a href="/idag">Se dem här</a>.</td></tr>
<tr><td>Kan jag byta elnätsbolag?</td><td>Nej, det beror på var du bor. Elhandelsbolaget kan du byta, men kolla först uppsägningstid, bindningstid och eventuell brytavgift.</td></tr>
<tr><td>Bryts elen när jag byter elavtal?</td><td>Nej. Ett vanligt byte av elhandelsföretag avbryter inte elleveransen. Det nya företaget anmäler bytet, men kontrollera om du själv behöver säga upp ditt nuvarande avtal.</td></tr>
</table></div>
</main>""")

# ---------- Kalkylatorer (samlingssida, se tools/calculators.py) ----------
import calculators as _calc
pages['kalkylatorer'] = page('kalkylatorer', _calc.SV['title'], _calc.SV['desc'], _calc.CSS + _calc.body(), cur='/kalkylatorer')

# ---------- Senaste nytt (nyheter) ----------
# Nyaste först. Lägg till nya nyheter överst i listan.
NEWS = [
 dict(slug='nyhet-solceller-inmatningsavgift-2027', date='2027-01-02', datestr='2 januari 2027',
  title='Nya regler för solcellsägare: nätbolagen får nu ta betalt när du säljer el',
  lead='Från den 1 januari 2027 finns inte längre det undantag i lagen som gav små solcellsanläggningar sänkt eller ingen nätavgift för el som matas ut på nätet. Varje nätbolag bestämmer själv om och när det börjar ta betalt. De flesta stora bolag tar än så länge ingen sådan avgift.',
  body="""
<p>Många villaägare med solceller har kunnat sälja sitt överskott utan att betala nätavgift för inmatningen. Det berodde på en särskild regel i ellagen för små anläggningar, med säkring på högst 63 ampere och högst 43,5 kW. Enligt Energimarknadsinspektionen (Ei) upphävs den regeln från den 1 januari 2027. Bakgrunden är EU:s regler om att nätavgifter ska spegla kostnaderna.</p>
<h2>Vad betyder det för dig?</h2>
<p>Ändringen betyder inte att alla solcellsägare automatiskt får en ny avgift. Det är nätbolaget som bestämmer om det ska ta ut en avgift för inmatning och när. En ny avgift måste meddelas i förväg.</p>
<p>Sajten Soolar gick i december igenom 14 nätbolags prislistor för 2027. Tre av dem tar betalt för inmatningen: Öresundskraft 528 kr per år, Falkenberg Energi 300 kr per år och SEVAB Nät i Eskilstuna 240 kr per år (utan moms). Elva bolag, bland dem Vattenfall Eldistribution och Ellevio, hade ingen sådan avgift i prislistan. Många bolag betalar i stället ut en liten ersättning för nätnytta per såld kWh. Den påverkas inte av regeländringen.</p>
<h2>Vad kan du göra?</h2>
<p>Har du solceller: titta i ditt nätbolags prislista för 2027 eller på fakturan, så ser du om en avgift för inmatning har införts. Använder du mer av din egen solel själv, till exempel genom att köra tvätt och disk mitt på dagen, säljer du mindre och påverkas mindre av en eventuell avgift. Elpriset på börsen påverkas inte.</p>
""",
  cta=('Förstå din elräkning', 'Guiden visar vad som är elhandel och vad som är nätavgift på fakturan.', '/guide-elrakningen', 'Till guiden'),
  sources=[('Ei – Frågor och svar om slopad reduktion av nätavgifter för småskaliga produktionsanläggningar', 'https://ei.se/bransch/tariffer-nattariffer/fragor-och-svar-om-slopad-reduktion-av-natavgifter-for-smaskaliga-produktionsanlaggningar'),
   ('Soolar – Nätavgift för solceller 2027: 3 av 14 nätbolag tar betalt för inmatningen', 'https://www.soolar.se/nyheter/natavgift-solceller-2027-inmatningsavgift-natbolag'),
   ('NU – Träder i kraft vid nyår: Nya regler för din elnätsavgift', 'https://nu.se/trader-i-kraft-vid-nyarnya-regler-for-din-elnatsavgift/')]),
 dict(slug='nyhet-elstod-december-se4', date='2026-12-31', datestr='31 december 2026',
  title='Elstöd för december blir det bara i SE4 – inte i SE3',
  lead='December är slut på elbörsen och snittpriset är klart. I SE4 hamnade det över gränsen för elstöd, i SE3 strax under. Det betyder stöd för december i södra Sverige men inte i Stockholms- och Göteborgsområdet.',
  body="""
<p>Elstöd betalas för en månad om snittpriset i elområdet blir högre än 1,50 kr/kWh, utan moms. Enligt Nord Pools priser, som Dagens PS redovisar, blev decembersnittet cirka 1,89 kr/kWh i SE4 och cirka 1,40 kr i SE3. Billiga dagar i jul och mellandagar drog ner snittet i SE3 under gränsen. I SE1 och SE2 blir det inget stöd.</p>
<h2>Vad betyder det för dig?</h2>
<p>Bor du i SE4 får du stöd för oktober, november och december. Enligt Dagens PS beräkning blir stödet för december cirka 39 öre per kWh för 90 procent av förbrukningen, ungefär 880 kronor för en villa som använt 2 500 kWh. Den exakta nivån fastställs av myndigheterna.</p>
<p>Bor du i SE3 får du stöd för november, men inte för december.</p>
<h2>När kommer pengarna?</h2>
<p>Du behöver inte ansöka. Försäkringskassan betalar ut stödet för alla månader samtidigt under vårvintern 2027. Något datum är inte bestämt. Pengarna går till kontot du har registrerat i Swedbanks kontoregister eller hos Försäkringskassan. Annars skickas en avi.</p>
<p>Riksdagen har avsatt 2 miljarder kronor för möjligt elstöd under första halvåret 2027. Det är inte bestämt om det blir något stöd för januari.</p>
""",
  cta=('Så fungerar högkostnadsskyddet', 'Guiden visar hur skyddet fungerar och vad det blev för varje månad.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('Dagens PS – Elstöd i december – men bara i Sydsverige', 'https://www.dagensps.se/privatekonomi/elstod-i-december-men-bara-i-sydsverige-har-uteblir-stodet/'),
   ('Försäkringskassan – Utbetalning av elstöd 2027', 'https://www.forsakringskassan.se/privatperson/utbetalning-av-elstod-2027'),
   ('Regeringen – Regeringen har beslutat om utbetalningarna av elstödet', 'https://www.regeringen.se/pressmeddelanden/2026/12/regeringen-har-beslutat-om-utbetalningarna-av-elstodet/')]),
 dict(slug='nyhet-ringhals-3-forsenas-7-januari', date='2026-12-30', datestr='30 december 2026',
  title='Ringhals 3 försenas igen – nu planeras start den 7 januari',
  lead='Ringhals 3 skulle ha startat i dag, den 30 december, men återstarten har skjutits upp ytterligare en vecka. Enligt det senaste beskedet ska reaktorn börja producera el natten till den 7 januari.',
  body="""
<p><b>Uppdatering 31 december:</b> Decembersnittet är klart: elstöd för december blir det i SE4 men inte i SE3. <a href="/nyhet-elstod-december-se4">Läs den nya nyheten.</a></p>
<p>Ringhals 3 har stått still sedan början av maj. Stoppet blev mycket längre än planerat, och återstarten har flyttats många gånger. I förra veckan sköts den upp från 28 till 30 december, eftersom fler tester behövdes efter det långa stoppet.</p>
<p>Den 29 december kom ett nytt meddelande via elbörsen Nord Pool: elproduktionen planeras nu börja natten till den 7 januari. Enligt TT är Sveriges övriga fem reaktorer i drift sedan tidigare i december. Det har inte sagts när Ringhals 3 kan nå full effekt, och eftersom datumet ändrats flera gånger kan även det nya datumet ändras.</p>
<h2>Vad betyder det för dig?</h2>
<p>När en stor reaktor i södra Sverige står still finns det mindre el i SE3 och SE4. Då kan priset där oftare påverkas av dyrare el från grannländerna, särskilt kalla och vindstilla dagar. Hur mycket det märks beror också på väder, vind och förbrukning. Den 30 december är dygnspriset runt 95 öre/kWh i både SE3 och SE4, utan moms och avgifter.</p>
<h2>Elstöd för december i SE3?</h2>
<p>Till och med 30 december är decembersnittet 1,41 kr/kWh i SE3 och 1,92 kr i SE4 (utan moms). Gränsen för elstöd är 1,50 kr. För att SE3 ska komma över gränsen skulle nyårsafton behöva kosta mer än 4,20 kr/kWh i snitt, högre än den dyraste dagen hittills i december. Det slutliga snittet är klart när månaden är slut. I SE4 ligger snittet klart över gränsen.</p>
<p>Har du timpris eller kvartspris kan du flytta tvätt, disk och laddning av elbil till de billigaste timmarna. Med fast pris påverkas du inte direkt.</p>
""",
  cta=('Se timpriserna för ditt elområde', 'Kolla när elen är billigast i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('Ny Teknik/TT – Återstart av Ringhals 3 försenas ännu en gång', 'https://www.nyteknik.se/energi/aterstart-av-ringhals-3-foersenas-aennu-en-gang/4526613'),
   ('Sveriges Radio – Ringhals 3: Återstarten försenas till den 7 januari', 'https://www.sverigesradio.se/artikel/ringhals-3-aterstarten-forsenas-till-den-7-januari'),
   ('Elpoolen – Elpriset i december 2026', 'https://elpoolen.se/elpriset/manad/2026-12'),
   ('NU – Elpriset tvärvänder 30 december', 'https://nu.se/elpriset-tvarvander-30-december-sa-dyrt-blir-det-i-morgon/')]),
 dict(slug='nyhet-ringhals-3-forsenas-30-december', date='2026-12-29', datestr='29 december 2026',
  title='Ringhals 3 försenas igen – återstarten flyttas till 30 december',
  lead='Ringhals 3 skulle ha startat den 28 december, men återstarten har skjutits upp två dagar, till den 30 december. Det beror på att fler tester behövs efter det långa stoppet.',
  body="""
<p><b>Uppdatering 30 december:</b> Återstarten har skjutits upp igen, till den 7 januari. <a href="/nyhet-ringhals-3-forsenas-7-januari">Läs den nya nyheten.</a></p>
<p>Ringhals 3 har stått avställd sedan början av maj, först för planerat underhåll och sedan för extra arbete. Återstarten har flyttats många gånger. Senast var planen den 28 december, efter att en tätning i en kylvattenpump hade kontrollerats.</p>
<p>Den 28 december meddelade Ringhals att starten blir två dagar senare, den 30 december. Ringhals presschef Anna Collin säger till TT att anläggningen har stått still i flera månader och att det därför är ”mycket tester som ska göras”. Det har inte sagts när reaktorn kan nå full effekt. Hittills har datumen ändrats flera gånger, så även det nya datumet kan ändras.</p>
<h2>Vad betyder det för dig?</h2>
<p>När en stor reaktor i södra Sverige står still finns det mindre el i SE3 och SE4. Då kan priset där oftare påverkas av dyrare el från grannländerna. Hur mycket det betyder för de sista dagarna i december beror också på vind, väder och förbrukning. I SE3 kan det spela roll för om det blir elstöd för december, eftersom snittpriset för månaden låg nära gränsen 1,50 kr/kWh efter julhelgen. Det avgörs när månaden är slut.</p>
<p>Har du timpris eller kvartspris kan du flytta tvätt, disk och laddning av elbil till de billigaste timmarna. Med fast pris påverkas du inte direkt.</p>
""",
  cta=('Se timpriserna för ditt elområde', 'Kolla när elen är billigast i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('Ny Teknik/TT – Ringhals 3 återstart framflyttad igen', 'https://www.nyteknik.se/energi/ringhals-3-aterstart-framflyttad-igen/4526133'),
   ('TN/TT – Återstart av Ringhals 3 försenas', 'https://www.tn.se/article/50623/aterstart-av-ringhals-3-forsenas/'),
   ('Börsvärlden – Återstarten av Ringhals 3 försenas till den 30 december', 'https://borsvarlden.com/artiklar/aterstarten-av-ringhals-3-forsenas-till-den-30-december-hallands-nyheter')]),
 dict(slug='nyhet-elpriset-rasar-jul-elstod-se3', date='2026-12-27', datestr='27 december 2026',
  title='Elpriset rasade i jul – nu avgörs om det blir elstöd för december i SE3',
  lead='Under annandagen föll elpriset i södra Sverige till under 10 öre/kWh i snitt, med minuspriser på kvällen. Det har dragit ner decembersnittet i SE3 till strax över gränsen för elstöd. Om det blir stöd för december där avgörs först när månaden är slut.',
  body="""
<p><b>Uppdatering 31 december:</b> Decembersnittet är klart: elstöd för december blir det i SE4 men inte i SE3. <a href="/nyhet-elstod-december-se4">Läs den nya nyheten.</a></p>
<p>På juldagen kostade elen i snitt 133 öre/kWh i SE4 och 84 öre i SE3. Dagen efter, annandagen, var snittet 7,8 öre i SE4 och 10,1 öre i SE3. Det är den lägsta dygnsnivån i SE4 sedan september. På kvällen blev priset negativt i både SE3 och SE4. Lägst var det strax före midnatt, med drygt minus 9 öre i SE4. Priserna gäller spotpris utan moms, påslag, nätavgift och energiskatt. Enligt TT berodde raset på milt väder, mycket vind och låg förbrukning under helgerna.</p>
<h2>Vad betyder det för elstödet?</h2>
<p>Elstöd för en månad betalas om månadens snittpris i elområdet blir högre än 1,50 kr/kWh. För 1–27 december är snittet 1,51 kr i SE3 och 2,08 kr i SE4. I SE4 ligger snittet alltså långt över gränsen. I SE3 är marginalen bara någon öre. Blir de sista dagarna i december billiga kan snittet hamna under gränsen, och då blir det inget decemberstöd i SE3. Det avgörs när månaden är slut. Stödet för oktober och november påverkas inte. I SE1 och SE2 blir det inget stöd.</p>
<h2>Vad kan du göra?</h2>
<p>Har du timpris eller kvartspris kan du flytta tvätt, disk och laddning av elbil till de billigaste timmarna. Du behöver inte ansöka om elstödet. Försäkringskassan betalar ut det under vårvintern 2027.</p>
""",
  cta=('Så fungerar högkostnadsskyddet', 'Guiden visar hur skyddet fungerar och hur din månad ligger till just nu.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('Dagens PS – Från 133 öre till minuspris – elpriset kraschar på annandagen', 'https://www.dagensps.se/privatekonomi/fran-133-ore-till-minuspris-elpriset-kraschar-pa-annandagen/'),
   ('Oskarshamns-Nytt – Här rasar elpriset med 94 procent – fem timmar med minuspris', 'https://www.oskarshamns-nytt.se/har-rasar-elpriset-med-94-procent-fem-timmar-med-minuspris/'),
   ('Elprisradar – Elpriser december 2026', 'https://elprisradar.se/elpris/historik/2026/12'),
   ('Försäkringskassan – Utbetalning av elstöd 2027', 'https://www.forsakringskassan.se/privatperson/utbetalning-av-elstod-2027')]),
 dict(slug='nyhet-elskatt-sanks-februari-2027', date='2026-12-23', datestr='23 december 2026',
  title='Regeringen föreslår lägre elskatt från 1 februari – riksdagen avgör i januari',
  lead='Regeringen vill att energiskatten på el går tillbaka till 36,0 öre/kWh från den 1 februari 2027. I januari gäller den högre nivån 36,2 öre. Det är ett förslag som riksdagen ännu inte har beslutat om.',
  body="""
<p>Den 13 december sa energiministern att regeringen vill stoppa den årliga höjningen av elskatten. Nu finns ett konkret förslag. Den 21 december lämnade regeringen en extra ändringsbudget till riksdagen (prop. 2026/27:34).</p>
<h2>Vad föreslås?</h2>
<p>Den 1 januari 2027 höjs energiskatten från 36,0 till 36,2 öre/kWh utan moms, eftersom skatten räknas upp varje år efter prisutvecklingen. Det är redan bestämt. Regeringen föreslår att skatten sänks tillbaka till 36,0 öre från den 1 februari. Med moms blir det 45,0 öre i stället för 45,25 öre. I de kommuner i norr som har nedsatt skatt sänks den med lika mycket, från 26,6 till 26,4 öre.</p>
<h2>Beslut eller förslag?</h2>
<p>Förslag. Riksdagens finansutskott ska behandla det, och motionstiden går ut den 15 januari. Något datum för omröstningen är inte satt. Januari påverkas inte i något fall.</p>
<h2>Vad betyder det för dig?</h2>
<p>Väldigt lite. Enligt regeringens beräkning betalar en villa som använder 20 000 kWh per år cirka 44 kronor mindre i skatt under 2027. Regeringen skriver själv att förändringen inte räddar hushållen från de höga elkostnaderna. Elpriset, nätavgiften och ditt avtal betyder mycket mer. Du behöver inte göra något.</p>
""",
  cta=('Så består din elräkning', 'Se vad energiskatten, nätavgiften och elpriset betyder på fakturan.', '/guide-elrakningen', 'Till guiden'),
  sources=[('Regeringen – Regeringen föreslår återställd elskatt från och med februari 2027', 'https://www.regeringen.se/pressmeddelanden/2026/12/regeringen-foreslar-aterstalld-elskatt-fran-och-med-februari-2027/'),
   ('Riksdagen – Prop. 2026/27:34 Extra ändringsbudget för 2027 – Återställd energiskatt på elektrisk kraft för 2027', 'https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/extra-andringsbudget-for-2027-aterstalld_he0334/'),
   ('Vattenfall – Energiskatten på el föreslås sänkas från februari 2027', 'https://energyplaza.vattenfall.se/blogg/energiskatten-pa-el-foreslas-sankas-fran-februari-2027')]),
 dict(slug='nyhet-elstod-forordning-beslutad', date='2026-12-19', datestr='19 december 2026',
  title='Klart: regeringen har beslutat om elstödet för oktober–december',
  lead='Regeringen beslutade den 17 december förordningen för elstödet. Stöd betalas för oktober och november, och för december om priset i ditt elområde blir högt nog. Försäkringskassan betalar ut under vårvintern 2027.',
  body="""
<p>Regeringen har tidigare bekräftat att högkostnadsskyddet aktiveras, men de formella reglerna saknades. Torsdag 17 december beslutade regeringen förordningen om elstöd till hushåll för oktober–december 2026. Det gör att Försäkringskassan kan börja förbereda utbetalningen.</p>
<h2>Vilka månader gäller det?</h2>
<p>Stödet utgår när månadsmedelpriset i ett elområde överstiger 1,50 kr/kWh. Det hände i SE4 i oktober och i SE3 och SE4 i november. Om snittet för december också hamnar över gränsen i något elområde betalas stöd för december. Det avgörs först när månaden är slut. I SE1 och SE2 har priset legat långt under gränsen.</p>
<h2>När kommer pengarna?</h2>
<p>Försäkringskassan betalar ut stödet under vårvintern 2027. Något exakt datum finns inte än. Regeringen skriver att den inom kort ska ge Energimyndigheten i uppdrag att vidta de åtgärder som behövs för utbetalningen.</p>
<h2>Behöver du göra något?</h2>
<p>Du behöver inte ansöka. Stödet är kopplat till den som har elnätsavtalet. Det kan vara bra att kontrollera att du har ett bankkonto registrerat, så att pengarna kommer snabbare.</p>
<h2>Gemensam el står utanför</h2>
<p>Bor du i ett flerbostadshus där elen ingår i hyran eller avgiften har du inget eget nätavtal och får därför inget stöd. Riksbyggen, HSB och flera andra organisationer kräver att det ändras inför stödet 2027. Det är ett krav, inget beslut.</p>
""",
  cta=('Så fungerar högkostnadsskyddet', 'Guiden visar hur skyddet fungerar och hur din månad ligger till just nu.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('Regeringen – Regeringen har beslutat om utbetalningarna av elstödet', 'https://www.regeringen.se/pressmeddelanden/2026/12/regeringen-har-beslutat-om-utbetalningarna-av-elstodet/'),
   ('Energinyheter – Nytt elstöd beslutat – Riksbyggen varnar för att boende i flerbostadshus lämnas utanför', 'https://www.energinyheter.se/20261218/35921/nytt-elstod-beslutat-riksbyggen-varnar-att-boende-i-flerbostadshus-lamnas-utanfor'),
   ('Finanstid – Klart: regeringen har beslutat om elstödet', 'https://finanstid.se/elstod-beslut-regeringen-utbetalning-varvinter')]),
 dict(slug='nyhet-avbetalning-elrakning', date='2026-12-17', datestr='17 december 2026',
  title='Elbolag erbjuder avbetalning utan avgift – så kan du dela upp en dyr elräkning',
  lead='Vattenfall tar bort avgifterna för att dela upp elräkningen i vinter. Även Eon och Fortum erbjuder avbetalning utan ränta eller avgifter. Kontakta ditt bolag innan räkningen förfaller.',
  body="""
<p>Efter höstens höga elpriser i södra Sverige har många fått ovanligt stora räkningar för november. Flera elbolag gör det nu enklare att betala dem i omgångar.</p>
<h2>Vattenfall</h2>
<p>Vattenfall slopar uppläggningsavgiften på 170 kronor och aviseringsavgiften på 45 kronor för avbetalningsplaner. Det gäller både elhandels- och elnätskunder, från december 2026 till och med mars 2027. Har du redan en avbetalningsplan kan du lägga till ytterligare en faktura i den. Enligt Vattenfall är en avbetalningsplan främst tänkt för räkningar på cirka 2 000 kronor eller mer. Vid mindre belopp kan du i stället få en månads anstånd.</p>
<h2>Eon och Fortum</h2>
<p>Eon låter kunder dela upp betalningen utan ränta eller avgifter. Fortum erbjuder sedan tidigare avbetalning utan avgift. Ellevio tar enligt Dagens PS ut en avgift och ränta för avbetalning.</p>
<h2>Bra att veta</h2>
<p>Du har ingen lagstadgad rätt att få avbetalning eller anstånd, enligt Konsumentverket som citeras av Dagens PS. Det är bolagets beslut. En avbetalningsplan sänker inte kostnaden, den sprider bara ut den.</p>
<h2>Vad kan du göra?</h2>
<p>Är räkningen svår att betala: kontakta elbolaget eller nätbolaget före förfallodagen, så slipper du påminnelseavgift. Har du elhandel och elnät från olika bolag behöver du kontakta båda. Om du har rörligt pris kan det också vara värt att se över ditt elavtal inför januari.</p>
""",
  cta=('Se över ditt elavtal', 'Jämför avtalstyper och se vad som passar dig.', '/guide-elavtal', 'Till guiden'),
  sources=[('Affärsvärlden (Finwire) – Vattenfall slopar avgifter för avbetalning i vinter', 'https://www.affarsvarlden.se/artikel/vattenfall-slopar-avgifter-for-avbetalning-i-vinter'),
   ('NU (TT) – Efter elprischocken: bolagen erbjuder räntefri avbetalning', 'https://nu.se/efter-elprischocken-bolagen-erbjuder-rantefri-avbetalning/'),
   ('Dagens PS – Vattenfall slopar två avgifter', 'https://dagensps.se/privatekonomi/nu-ska-du-fa-hjalp-med-elrakningen-vattenfall-slopar-tva-avgifter')]),
 dict(slug='nyhet-flaskhalsintakter-foretag-elstod', date='2026-12-16', datestr='16 december 2026',
  title='Regeringen vill använda flaskhalsintäkter till elkunder – även företag kan komma i fråga',
  lead='Energiminister Carl-Oskar Bohlin (M) säger att regeringen ska försöka använda Svenska kraftnäts flaskhalsintäkter för att kompensera elkunder i södra Sverige, även företag. Inget är beslutat, och det finns varken belopp eller datum.',
  body="""
<p>Dagens elstöd, högkostnadsskyddet, gäller bara hushåll. Regeringen har avsatt 2 miljarder kronor för det i budgeten. Småföretag som drabbats av höga elpriser får i dag inget stöd.</p>
<p>I TV4 Nyhetsmorgon tisdag 15 december sa Bohlin att regeringen ska försöka använda flaskhalsintäkterna för att kompensera elkunder, inklusive företag, i södra Sverige. Till Dagens industri sa han att regeringen öppnar för att titta på om elstödet kan breddas till företag.</p>
<h2>Vad är flaskhalsintäkter?</h2>
<p>När el inte kan föras fritt mellan elområdena blir priset olika i olika delar av landet. Prisskillnaden ger Svenska kraftnät intäkter, så kallade flaskhalsintäkter. Enligt Svenska kraftnät kan höstens höga priser i söder ge minst 5 miljarder kronor extra under fjärde kvartalet 2026 jämfört med ett normalt år. Hur pengarna får användas styrs av EU-regler.</p>
<h2>Beslut eller förslag?</h2>
<p>Det är en avsikt, inte ett beslut. Svenska kraftnät ska senast 14 januari 2027 redovisa för regeringen hur stora överskotten är och föreslå hur de kan användas. Bohlin har inte sagt hur mycket pengar det kan bli eller när de i så fall betalas ut.</p>
<h2>Vad betyder det för dig?</h2>
<p>Du behöver inte göra något nu. Har du ett företag i södra Sverige kan det vara värt att följa frågan efter 14 januari. För hushåll gäller högkostnadsskyddet som tidigare.</p>
""",
  cta=('Så fungerar högkostnadsskyddet', 'Guiden visar hur skyddet fungerar och hur din månad ligger till just nu.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('NU – Regeringen ger löfte till hårt pressade elkunder', 'https://nu.se/regeringen-ger-lofte-till-hart-pressade-elkunder/'),
   ('Börskollen (TT) – Företag kan få del av elstödet – regeringen öppnar för breddning', 'https://www.borskollen.se/nyheter/27/foretag-kan-fa-del-av-elstodet-regeringen-oppnar-for-breddning'),
   ('Regeringen – Uppdrag till Svenska kraftnät att redovisa överskott av flaskhalsinkomster', 'https://www.regeringen.se/regeringsuppdrag/2026/09/uppdrag-till-affarsverket-svenska-kraftnat-att-redovisa-arliga-overskott-av-flaskhalsinkomster-samt-foresla-anvandningsomraden-for-dessa/'),
   ('Företagarna – Rekordstora flaskhalsinkomster kan bli pengar tillbaka till företagen', 'https://www.foretagarna.se/nyheter/riks/2026/november/rekordstora-flaskhalsinkomster-kan-bli-pengar-tillbaka-till-foretagen/')]),
 dict(slug='nyhet-elskatten-indexering-2027', date='2026-12-15', datestr='15 december 2026',
  title='Regeringen vill stoppa höjningen av elskatten – men än är inget beslutat',
  lead='Energiminister Carl-Oskar Bohlin (M) säger att regeringen så snart som möjligt vill slopa den årliga indexeringen av energiskatten på el. I dag är höjningen vid nyår redan bestämd, och ett stopp kräver ett nytt beslut.',
  body="""
<p><b>Uppdatering 23 december:</b> Regeringen har nu lämnat ett förslag till riksdagen om att sänka skatten till 36,0 öre från den 1 februari 2027. <a href="/nyhet-elskatt-sanks-februari-2027">Läs den nya nyheten.</a></p>
<p>Energiskatten på el är i dag 36,0 öre/kWh utan moms i större delen av landet. Den 1 januari 2027 höjs den till 36,2 öre/kWh, eller 45,25 öre med moms. Höjningen följer av att skatten räknas upp automatiskt varje år efter prisutvecklingen. Det kallas indexering.</p>
<p>I SVT:s Agenda söndag 13 december sa energiminister Carl-Oskar Bohlin (M) att regeringen vill ta bort indexeringen. ”Vi kommer så snabbt som möjligt ta initiativ till att slopa den här indexeringen”, sa han enligt NU. Regeringen ska återkomma med ett förslag.</p>
<h2>Beslut eller förslag?</h2>
<p>Det är ett besked om vad regeringen vill göra, inte ett beslut. Höjningen till 36,2 öre är redan fastställd. För att stoppa den krävs ett nytt beslut, och det är ännu inte klart när det kan ske. Ingen sänkning av skatten har aviserats. Branschorganisationen Energiföretagen välkomnar beskedet och vill dessutom se en tillfällig sänkning av elskatt och moms. Det är ett önskemål från branschen, inte regeringens förslag.</p>
<h2>Vad betyder det för dig?</h2>
<p>Skillnaden är liten. För en villa som använder 20 000 kWh per år handlar det om cirka 50 kronor per år inklusive moms, om höjningen stoppas för hela 2027. Elpriset, nätavgiften och ditt elavtal påverkar räkningen betydligt mer. Du behöver inte göra något.</p>
""",
  cta=('Så består din elräkning', 'Se vad energiskatten, nätavgiften och elpriset betyder på fakturan.', '/guide-elrakningen', 'Till guiden'),
  sources=[('NU – Regeringens besked: Stoppar höjningen av elskatten', 'https://nu.se/regeringens-besked-i-kvall-stoppar-hojningen-av-elskatten/'),
   ('Energiföretagen – Genomför tillfällig sänkning av elskatt och moms – utöver slopad indexering', 'https://www.energiforetagen.se/pressrum/nyheter/2026/december/genomfor-tillfallig-sankning-av-elskatt-och-moms--utover-slopad-indexering/')]),
 dict(slug='nyhet-elpriset-14-december', date='2026-12-14', datestr='14 december 2026',
  title='Dyr el i hela landet i dag – även i norr – medan Ringhals 4 dröjer till lunch',
  lead='Måndagens elpris är över 2 kr/kWh i snitt i alla fyra elområden. I SE1 och SE2 är det decembers dyraste dag hittills. Ringhals 4 väntas nu starta vid lunchtid i dag, två dygn senare än vad Vattenfall angav i lördags.',
  body="""
<p>Snittpriset på elbörsen i dag, måndag 14 december, ser ut så här. Priserna gäller elbörsen, utan moms, energiskatt, påslag och nätavgift.</p>
<table><thead><tr><th>Elområde</th><th>Snitt måndag 14 december</th><th>Snitt söndag 13 december</th></tr></thead><tbody>
<tr><td>SE1 Norra Norrland</td><td>2,25 kr/kWh</td><td>1,08 kr/kWh</td></tr>
<tr><td>SE2 Södra Norrland</td><td>2,37 kr/kWh</td><td>1,22 kr/kWh</td></tr>
<tr><td>SE3 Mellersta Sverige</td><td>2,60 kr/kWh</td><td>1,64 kr/kWh</td></tr>
<tr><td>SE4 Södra Sverige</td><td>2,78 kr/kWh</td><td>1,96 kr/kWh</td></tr>
</tbody></table>
<p>Det ovanliga i dag är att priset i norr är nästan lika högt som i söder. Dyrast är det på eftermiddagen. Mellan 16 och 17 kostar elen omkring 4,50 kr i SE4. Billigast är det sent på kvällen och på natten, kring 1,50–1,75 kr i södra Sverige.</p>
<h2>Ringhals 4 försenad igen</h2>
<p>I lördags räknade Vattenfall med att Ringhals 4 skulle starta samma kväll. Starten har sedan skjutits upp två gånger. Nu planerar Vattenfall att reaktorn ska börja leverera el vid lunchtid i dag och nå normal produktion under måndagen. Ringhals 3 är planerad att starta den 28 december. Datumen är preliminära.</p>
<h2>Högkostnadsskyddet i december</h2>
<p>Hittills i december är snittpriset cirka 1,84 kr/kWh i SE3 och 2,66 kr/kWh i SE4, enligt Elprisradar. I SE1 och SE2 ligger det kring 0,57 kr/kWh. Om december omfattas av högkostnadsskyddet avgörs av hela månadens snittpris, som måste vara över 1,50 kr/kWh.</p>
<h2>Vad kan du göra?</h2>
<p>Har du timpris eller kvartspris: undvik tvätt, disk och elbilsladdning på eftermiddagen och vänta till sent i kväll. Med fast pris påverkas du inte direkt av dagens pris.</p>
""",
  cta=('Se timpriserna för ditt elområde', 'Kolla när elen är billigast i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('Oskarshamns-Nytt – Elpriset rusar i hela landet', 'https://www.oskarshamns-nytt.se/elpriset-rusar-i-hela-landet-har-ar-timmarna-att-undvika/'),
   ('NU – Prischock i morgon i hela Sverige', 'https://nu.se/prischock-i-morgon-i-hela-sverige-alla-elpriser-14-december/'),
   ('Vattenfall – Ringhals 4 återstartar 14 december', 'https://group.vattenfall.com/se/nyheter-och-press/nyheter/2026/lackage-i-reaktorkylpump--ringhals-4-tas-ur-drift'),
   ('Bulletin – Ringhals 4 försenas igen', 'https://bulletin.nu/ringhals-4-forsenas-igen-ska-starta-pa-mandag'),
   ('Elprisradar – Elpriser december 2026', 'https://elprisradar.se/elpris/historik/2026/12')]),
 dict(slug='nyhet-ringhals-4-startar-tidigare', date='2026-12-12', datestr='12 december 2026',
  title='Ringhals 4 startar i kväll – två dagar tidigare än planerat',
  lead='Ringhals 4 väntas starta igen i kväll, lördag 12 december, och nå full produktion på måndag morgon. Ringhals 3 står fortsatt still till den 28 december.',
  body="""
<p><b>Uppdatering 14 december:</b> Starten blev försenad. Ringhals 4 väntas nu starta vid lunchtid måndag 14 december. <a href="/nyhet-elpriset-14-december">Läs dagens nyhet.</a></p>
<p>Reparationen av en tätning på en av reaktorkylvattenpumparna i Ringhals 4 har gått bra. Därför kan reaktorn starta två dagar tidigare än Vattenfall hade planerat. Enligt SVT, med uppgifter från Ringhals, är den nya tidplanen lördag kväll den 12 december, med normal produktion från måndag morgon den 14 december.</p>
<p>Ringhals 4 stoppades den 1 december på grund av ett läckage, bara omkring en vecka efter att reaktorn startat efter sin årliga revision.</p>
<p>Ringhals 3 är fortfarande avställd. Enligt Vattenfall är återstarten planerad till den 28 december, efter att en tätning i en kylvattenpump har kontrollerats. Datumen är preliminära och kan ändras.</p>
<h2>Vad betyder det för elpriset?</h2>
<p>Mer el från kärnkraften i SE3 gör att södra Sverige blir mindre beroende av dyrare import. Hur mycket priset påverkas beror också på vind, temperatur och efterfrågan, så det går inte att säga i förväg hur stor effekten blir.</p>
<h2>Högkostnadsskyddet i december</h2>
<p>Hittills i december har snittpriset på elbörsen legat på cirka 1,83 kr/kWh i SE3 och 2,77 kr/kWh i SE4, enligt en sammanställning från Elprisradar (till och med 11 december). Om december omfattas av högkostnadsskyddet avgörs av hela månadens snittpris, som måste vara över 1,50 kr/kWh.</p>
<h2>Vad kan du göra?</h2>
<p>Har du timpris eller kvartspris lönar det sig fortfarande att flytta disk, tvätt och elbilsladdning till billigare timmar.</p>
""",
  cta=('Se timpriserna för ditt elområde', 'Kolla när elen är billigast i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('Placera – Ringhals 4 väntas återstarta på lördag', 'https://www.placera.se/nyheter/ringhals-4-vantas-aterstarta-pa-lordag-2026-12-11'),
   ('Börsvärlden/SVT – Ringhals 4 väntas återstarta på lördag, tidigare än planerat', 'https://borsvarlden.com/artiklar/ringhals-4-vantas-aterstarta-pa-lordag-tidigare-an-planerat-svt'),
   ('Vattenfall – Återstarten av Ringhals 3 flyttas fram till den 28 december', 'https://group.vattenfall.com/se/nyheter-och-press/nyheter/2026/uppdaterade-umm-for-ringhals-3-och-4'),
   ('Elprisradar – Snittpris el 2026', 'https://elprisradar.se/elpris/historik/2026')]),
 dict(slug='nyhet-budgeten-klubbad-elstod-2027', date='2026-12-10', datestr='10 december 2026',
  title='Budgeten klubbad – två miljarder till elstöd 2027, men hur stödet ska fungera är inte bestämt',
  lead='Riksdagen röstade i går igenom budgeten för 2027, med cirka två miljarder kronor till elstöd för hushållen. Hur stödet ska fungera och när det betalas ut är ännu inte bestämt.',
  body="""
<p>Riksdagen sa ja till budgeten för 2027 onsdag 9 december med röstsiffrorna 176–136. M, KD, SD, L och C röstade ja. S, V och MP röstade för sina egna förslag. Budgeten bygger på den tidigare regeringens övergångsbudget med några tillägg. Ett av dem är cirka två miljarder kronor till elstöd för hushållens elanvändning 2027.</p>
<p>Att pengarna finns i budgeten betyder inte att det finns ett färdigt stöd. Regeringen måste först bestämma hur stödet ska fungera: vilken prisnivå som utlöser det, vilka månader och elområden som omfattas och hur det betalas ut. Det kan ske genom en ändringsbudget under 2027.</p>
<p>SD har sagt att man vill ha samma modell som dagens högkostnadsskydd, som betalar ut stöd när månadens snittpris i ett elområde är över 1,50 kr/kWh. Det är ett förslag, inte ett beslut.</p>
<h2>Vad gäller för i år?</h2>
<p>Beslutet påverkar inte stödet för 2026. Ersättning för oktober–december betalas ut automatiskt av Försäkringskassan under våren 2027, och du behöver inte ansöka.</p>
""",
  cta=('Så fungerar högkostnadsskyddet', 'Guiden visar hur skyddet fungerar och hur din månad ligger till just nu.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('Finanstid – Budgeten 2027 klubbad: 2 miljarder i elstöd', 'https://finanstid.se/budgeten-2027-klubbad-elstod-2-miljarder'),
   ('TV4 – Budgeten klubbad', 'https://www.tv4.se/just-nu/54qOPpSeR2eEtPDBmXWVGa/riksdagen-rostar-ja-till-budgeten'),
   ('Regeringen – Frågor och svar om högkostnadsskyddet för el', 'https://www.regeringen.se/regeringens-politik/energi/fragor-och-svar-om-hogkostnadsskyddet-for-el/')]),
 dict(slug='nyhet-ringhals-3-star-over-jul', date='2026-12-10', datestr='10 december 2026',
  title='Ringhals 3 står still över jul – återstarten flyttas till 28 december',
  lead='Vattenfall har skjutit upp återstarten av Ringhals 3 med drygt en vecka, till den 28 december. Ringhals 4 ska enligt planen vara tillbaka runt den 14 december. Båda datumen är preliminära.',
  body="""
<p><b>Uppdatering 30 december:</b> Återstarten har skjutits upp igen, till den 7 januari. <a href="/nyhet-ringhals-3-forsenas-7-januari">Läs den nya nyheten.</a></p>
<p><b>Uppdatering 29 december:</b> Återstarten har skjutits upp igen, till den 30 december. <a href="/nyhet-ringhals-3-forsenas-30-december">Läs den nya nyheten.</a></p>
<p>Ringhals 3 har stått avställd sedan början av maj. Först var det planerat underhåll, och sedan behövdes extra arbete. Senast var planen att reaktorn skulle starta den 20 december. Den 6 december meddelade Vattenfall att återstarten flyttas till den 28 december, eftersom en tätning i en av reaktorns kylvattenpumpar måste kontrolleras först.</p>
<p>Ringhals 4 stoppades den 1 december på grund av ett läckage i en kylpump, kort efter att den startat efter sin årliga revision. Vattenfall räknar fortfarande med att den startar igen runt den 14 december.</p>
<h2>Vad betyder det för elpriset?</h2>
<p>När reaktorer i södra Sverige står still finns det mindre el i SE3 och SE4. Då kan priset där i större utsträckning styras av dyrare el från kontinenten. Hur mycket priset påverkas beror också på väder, vind och efterfrågan, så ingen kan säga exakt vad julveckan kommer att kosta.</p>
<h2>Vad kan du göra?</h2>
<p>Har du timpris eller kvartspris kan du spara på att flytta disk, tvätt och laddning av elbil till nattens billigare timmar. Med fast pris påverkas du inte direkt. Har du ett anvisat avtal, som ofta är dyrare, kan det löna sig att se över elavtalet.</p>
""",
  cta=('Se timpriserna för ditt elområde', 'Kolla när elen är billigast i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('Energinyheter – Ringhals 3 blir stående över jul', 'https://energinyheter.se/20261208/35830/ringhals-3-blir-staende-over-jul-ny-kontroll-forsenar-aterstarten'),
   ('Vattenfall – Återstarten av Ringhals 3 flyttas fram till den 28 december', 'https://group.vattenfall.com/se/nyheter-och-press/nyheter/2026/uppdaterade-umm-for-ringhals-3-och-4'),
   ('Vattenfall – Läckage i reaktorkylpump, Ringhals 4 tas ur drift', 'https://group.vattenfall.com/se/nyheter-och-press/nyheter/2026/lackage-i-reaktorkylpump--ringhals-4-tas-ur-drift')]),
 dict(slug='nyhet-elstod-2027-budget', date='2026-12-09', datestr='9 december 2026',
  title='Två miljarder avsätts till elstöd 2027 – men hur stödet ska fungera är inte klart',
  lead='SD, M, KD och L har kommit överens om att avsätta cirka två miljarder kronor till elstöd för hushållen 2027. Riksdagen röstar om budgeten i dag, onsdag 9 december. Hur stödet ska utformas är ännu inte bestämt.',
  body="""
<p>Den 4 december kom SD, M, KD och L överens om att ställa sig bakom övergångsbudgeten för 2027 med två tillägg. Det ena är cirka två miljarder kronor till elstöd för hushåll. Det andra är billigare diesel för jordbruket.</p>
<p>Riksdagen röstar om budgeten onsdag 9 december. Om budgeten går igenom är pengarna avsatta, men det betyder inte att ett stöd redan är beslutat. Hittills har ingen presenterat hur stödet ska fungera: vilken prisnivå som ska utlösa det, vilka månader det gäller eller vilka elområden som omfattas.</p>
<h2>Vad gäller just nu?</h2>
<p>Dagens högkostnadsskydd gäller hela 2026 och upphör den 31 december. Stöd betalas för oktober i SE4 och för november i SE3 och SE4. December omfattas om månadens snittpris i elområdet överstiger 1,50 kr/kWh. Försäkringskassan planerar att betala ut allt i en samlad utbetalning under vårvintern 2027. Du behöver inte ansöka.</p>
<h2>Vad betyder det för dig?</h2>
<p>Tills det finns ett beslut om hur stödet ska fungera vet ingen om januari och februari kommer att omfattas. Har du rörligt pris eller ett anvisat avtal, som ofta är dyrare, kan det löna sig att se över elavtalet och flytta förbrukning till billigare timmar. Vi uppdaterar när utformningen är känd.</p>
""",
  cta=('Så fungerar högkostnadsskyddet', 'Guiden visar hur skyddet fungerar och hur din månad ligger till just nu.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('Ny Teknik/TT – Tidöpartierna överens om budgeten – elstöd på två miljarder kronor', 'https://www.nyteknik.se/samhaelle/tidoepartierna-oeverens-om-budgeten-elstoed-pa-tva-miljarder-kronor/4519993'),
   ('GP/TT – Centern duckar om framtida budgetstöd', 'https://www.gp.se/nyheter/sverige/centern-duckar-om-framtida-budgetstod.b733adff-463c-52a5-b5eb-a450ee2ea912'),
   ('Regeringen – Frågor och svar om högkostnadsskyddet för el', 'https://www.regeringen.se/regeringens-politik/energi/fragor-och-svar-om-hogkostnadsskyddet-for-el/')]),
 dict(slug='nyhet-natavgiften-hojs-2027', date='2026-12-08', datestr='8 december 2026',
  title='Nätavgiften höjs vid nyår för många – så mycket dyrare blir det',
  lead='Vattenfall och Ellevio höjer elnätsavgiften med ungefär 5 procent den 1 januari 2027. Nätbolaget kan du inte byta, men du kan se vad höjningen betyder för dig.',
  body="""
<p>Vattenfall Eldistribution höjer elnätsavgiften med i snitt 5 procent från årsskiftet. Höjningen gäller omkring 900 000 hushåll och företag. Enligt Vattenfall beror den främst på att det har blivit dyrare att bygga elnät.</p>
<p>Ellevio höjer i snitt med 4,8 procent från den 1 januari. Myndighetsavgifterna hos Ellevio går samtidigt upp från 132 till 175 kr per kund och år.</p>
<table><thead><tr><th>Nätbolag</th><th>Lägenhet</th><th>Villa</th></tr></thead><tbody>
<tr><td>Vattenfall</td><td>cirka 14 kr mer per månad</td><td>cirka 68 kr mer per månad (helt eller delvis eluppvärmd)</td></tr>
<tr><td>Ellevio</td><td>5–10 kr mer per månad</td><td>25–61 kr mer per månad (16–25 A)</td></tr>
<tr><td>Mälarenergi Elnät</td><td>cirka 25 kr mindre per månad</td><td>cirka 21 kr mer per månad (20 A)</td></tr>
</tbody></table>
<p>Hur mycket det blir för just dig beror på din säkring, hur mycket el du använder och vilket abonnemang du har.</p>
<h2>Vad kan du göra?</h2>
<p>Nätavgiften är en egen del av elräkningen. Du kan inte välja nätbolag, det bestäms av var du bor. Däremot kan du byta elhandelsbolag och välja ett billigare elavtal. Ditt nätbolag ska meddela dig vad som ändras.</p>
""",
  cta=('Förstå din elräkning', 'Se vad nätavgiften, energiskatten och elpriset betyder på fakturan.', '/guide-elrakningen', 'Till guiden'),
  sources=[('Ellevio – Nya elnätspriser hos Ellevio 1 januari 2027', 'https://www.ellevio.se/nyheter/pressmeddelanden/nya-elnatspriser-hos-ellevio-1-januari-2027/'),
   ('TT via TV4 – Vattenfall höjer elnätsavgiften igen', 'https://www.tv4.se/artikel/tt-261126-elnatsavgift1-edc98c32/vattenfall-hojer-elnatsavgiften-igen'),
   ('Mälarenergi – Så blir priserna under 2027', 'https://via.tt.se/pressmeddelande/4609529/sa-blir-priserna-under-2027?lang=sv')]),
 dict(slug='nyhet-elpriset-8-december', date='2026-12-08', datestr='8 december 2026',
  title='Elpriset i dag: 2,54 kr i SE4 – billigast natt och tidig morgon',
  lead='Tisdagens elpris i södra Sverige är lägre än i måndags men fortfarande högt. I norra Sverige kostar elen bara några öre.',
  body="""
<p>Snittpriset på elbörsen i dag, tisdag 8 december, ser ut så här. Priserna gäller elbörsen, utan moms, energiskatt, påslag och nätavgift.</p>
<table><thead><tr><th>Elområde</th><th>Snitt tisdag 8 december</th></tr></thead><tbody>
<tr><td>SE1 Norra Norrland</td><td>0,16 kr/kWh</td></tr>
<tr><td>SE2 Södra Norrland</td><td>0,14 kr/kWh</td></tr>
<tr><td>SE3 Mellersta Sverige</td><td>1,48 kr/kWh</td></tr>
<tr><td>SE4 Södra Sverige</td><td>2,54 kr/kWh</td></tr>
</tbody></table>
<p>I måndags var snittet ungefär 2,95 kr i SE4 och 1,67 kr i SE3.</p>
<h2>Stor skillnad under dygnet</h2>
<p>Billigast är det mellan 04 och 05. Då kostar elen runt 46 öre i SE4 och 27 öre i SE3. Dyrast är det på eftermiddagen, mellan 15 och 18. Då ligger priset kring 3,60–3,80 kr i SE4 och runt 2,10 kr i SE3.</p>
<p>Har du timpris eller kvartspris kan du spara pengar genom att köra disk, tvätt och laddning av elbil på natten. Har du fast pris eller månadspris påverkas du inte direkt av dagens svängningar.</p>
<h2>Två reaktorer står still</h2>
<p>En orsak till de höga priserna i söder är att två reaktorer på Ringhals står stilla. Ringhals 4 stoppades den 1 december på grund av en läcka. Enligt en preliminär prognos startar den igen natten mellan 14 och 15 december. Ringhals 3 ska enligt planen starta runt 20–21 december. Båda datumen kan ändras.</p>
""",
  cta=('Se timpriserna för ditt elområde', 'Kolla när elen är billigast i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('Elpriset just nu – spotpriser per elområde', 'https://www.elprisetjustnu.se/'),
   ('Oskarshamns-Nytt – Elpriset stiger i söder', 'https://www.oskarshamns-nytt.se/elpriset-stiger-i-soder-har-ar-dygnets-billigaste-kvart/'),
   ('Energinyheter – Nytt reaktorstopp på Ringhals 4', 'https://www.energinyheter.se/20261201/35765/nytt-reaktorstopp-pa-ringhals-4-over-1-100-mw-forsvinner-fran-elmarknaden'),
   ('TT via TV4 – Återstart av reaktor försenas ytterligare', 'https://www.tv4.se/artikel/tt-261119-karnkraft1-5e95f49d/aterstart-av-reaktor-forsenas-ytterligare')]),
 dict(slug='nyhet-elpriset-rusar-4-december', date='2026-12-04', datestr='4 december 2026',
  title='Elpriset rusar i södra Sverige – dyraste dagen på flera år',
  lead='Fredagens elpris i SE4 blir i snitt 5,40 kr per kWh och i SE3 3,39 kr. Det är de högsta dygnspriserna på flera år, medan norra Sverige har låga priser.',
  body="""
<p>Elpriset på elbörsen för fredagen den 4 december blev mycket högt i södra och mellersta Sverige. Priserna nedan gäller elbörsen, utan nätavgift, energiskatt och moms.</p>
<table><thead><tr><th>Elområde</th><th>Snitt fredag 4 december</th></tr></thead><tbody>
<tr><td>SE3 Mellersta Sverige</td><td>3,39 kr/kWh – högsta dygnspriset på fyra år</td></tr>
<tr><td>SE4 Södra Sverige</td><td>5,40 kr/kWh – med toppar över 8 kr</td></tr>
</tbody></table>
<p>I SE3 steg dygnssnittet med 1,44 kr jämfört med torsdagen. Under timmen 07–08 kostar elen där 5,30 kr/kWh, eller 7,15 kr med energiskatt och moms. I norra Sverige väntas däremot periodvis negativa priser.</p>
<h2>Varför så dyrt?</h2>
<p>Enligt TT beror de höga priserna på svag vind på kontinenten och höga gaspriser, som gör elen dyrare att producera i bland annat Tyskland. Samtidigt står flera kärnkraftsreaktorer still. Ringhals 4 stoppades den 1 december på grund av ett läckage i en reaktorkylpump, med planerad återstart den 15 december. Ringhals 3 är också ur drift efter en försenad revision.</p>
<h2>Vad betyder det för dig?</h2>
<p>Har du timpris eller kvartspris märks dagar som denna direkt. Undvik i möjligaste mån tvätt, disk och elbilsladdning på morgon och tidig kväll, då priset är som högst. Med fast pris påverkas du inte direkt.</p>
<p>Högkostnadsskyddet gäller även december. Om månadens medelpris i ditt elområde hamnar över 1,50 kr/kWh får du ersättning för den delen. Om det blir så avgörs av hela månadens priser, inte av enskilda dagar.</p>
""",
  cta=('Se dagens billigaste timmar', 'Kolla när elen är billigast i ditt elområde i dag och i morgon.', '/idag', 'Till dagens priser'),
  sources=[('TT via Placera – Elpriset i södra Sverige rusar till högsta nivån på flera år', 'https://placera.se/nyheter/elpriset-i-sodra-sverige-rusar-till-hogsta-nivan-pa-flera-ar-2026-12-03'),
   ('Eskilstuna-Kuriren – Elpriset: högsta dagspris på fyra år i elområde 3', 'https://www.ekuriren.se/nyheter/eskilstuna/strangnas/artikel/elpriset-hogsta-dagspris-pa-fyra-ar-i-elomrade-3/r1wnkkxl'),
   ('TT via Finanstid – Nytt stopp i kärnkraftsreaktor', 'https://finanstid.se/nytt-stopp-i-karnkraftsreaktor'),
   ('Regeringen – Frågor och svar om högkostnadsskyddet för el', 'https://www.regeringen.se/regeringens-politik/energi/fragor-och-svar-om-hogkostnadsskyddet-for-el/')]),
 dict(slug='nyhet-elstod-november-se3-se4', date='2026-12-03', datestr='3 december 2026',
  title='Elstöd för november: aktiverat i SE3 och SE4',
  lead='Regeringen har bekräftat att högkostnadsskyddet aktiveras för november i SE3 och SE4. I norra Sverige låg priset långt under gränsen.',
  body="""
<p>Högkostnadsskyddet för el gäller under 2026 och utgår när månadsmedelpriset på elbörsen i ett elområde överstiger 1,50 kr per kWh. I oktober hände det bara i SE4, där snittet blev cirka 1,57 kr.</p>
<p>I november passerade både SE3 och SE4 gränsen, medan norra Sverige låg långt under. Regeringen har bekräftat att skyddet aktiveras för november i båda områdena.</p>
<table><thead><tr><th>Elområde</th><th>Snitt november</th><th>Stöd för november?</th></tr></thead><tbody>
<tr><td>SE1 Norra Norrland</td><td>cirka 0,5 kr/kWh</td><td>Nej</td></tr>
<tr><td>SE2 Södra Norrland</td><td>cirka 0,5 kr/kWh</td><td>Nej</td></tr>
<tr><td>SE3 Mellersta Sverige</td><td>cirka 1,85 kr/kWh</td><td><b>Ja</b> – 35 öre över gränsen</td></tr>
<tr><td>SE4 Södra Sverige</td><td>cirka 2,64 kr/kWh</td><td><b>Ja</b> – 1,14 kr över gränsen</td></tr>
</tbody></table>
<h2>Vad betyder det för dig?</h2>
<p>Regeringen har bekräftat att högkostnadsskyddet aktiveras för november i SE3 och SE4. Bor du där får du ersättning för november. Ett förenklat exempel i SE3: 0,35 kr × 1 600 kWh × 90 % = <b>cirka 500 kr</b>, utan moms.</p>
<p>Stöd betalas för oktober i SE4 och för november i SE3 och SE4. Om månadsmedelpriset även överstiger 1,50 kr/kWh under december omfattas den månaden också. Försäkringskassan planerar en samlad utbetalning under vårvintern 2027.</p>
<p>Ersättningen beräknas på 90 % av den el du använt, för den del av månadssnittet som ligger över 1,50 kr. Stödet inkluderar inte moms.</p>
<p>Du behöver inte ansöka om stödet. Den som inte tidigare har registrerat konto hos Försäkringskassan kan behöva lämna kontouppgifter när Försäkringskassan öppnar den möjligheten. Utbetalningen kommer ändå, men kan ta längre tid utan registrerat konto.</p>
""",
  cta=('Följ december i ditt elområde', 'Guiden om högkostnadsskyddet visar hur din månad ligger till just nu.', '/guide-hogkostnadsskydd', 'Till guiden'),
  sources=[('Regeringen – Frågor och svar om högkostnadsskyddet för el', 'https://www.regeringen.se/regeringens-politik/energi/fragor-och-svar-om-hogkostnadsskyddet-for-el/'),
   ('Regeringen – Presentationsbilder från pressträffen 3 november 2026', 'https://www.regeringen.se/contentassets/e505fd0dfd63491d90b8ac210629a0d8/presentationsbilder-fran-presstraff-den-3-november-2026-om-hogkostnadsskyddets-utformning/'),
    ('Hurbra.se – Elprischocken i november: så mycket kan du få i elstöd', 'https://hurbra.se/elstod-november-2026/')]),
 dict(slug='nyhet-hogkostnadsskyddet-upphor', date='2026-12-03', datestr='3 december 2026',
  title='Högkostnadsskyddet försvinner vid nyår – det här kan du göra',
  lead='Skyddet mot extrema elpriser gäller bara 2026. Inför januari och februari, som ofta är årets kallaste månader, är det du själv som behöver hålla nere kostnaden.',
  body="""
<p>Högkostnadsskyddet för el gäller kalenderåret 2026 och löper ut den 31 december. Det finns ännu inget beslut om ett motsvarande skydd för 2027. Budgetöverenskommelsen mellan SD, M, KD och L avsätter cirka två miljarder kronor till elstöd 2027, men hur stödet ska utformas är ännu inte bestämt.</p>
<p>Läget kan ändras, men som det ser ut i dag får hushållen själva bära hela kostnaden om januari och februari blir dyra.</p>
<h2>Tre saker du kan göra redan nu</h2>
<p><b>1. Kolla vilket elavtal du har.</b> Har du aldrig valt elavtal själv – till exempel efter en flytt – kan du ha ett så kallat anvisat avtal. Det är ofta dyrare än ett avtal du väljer själv. Om du har ett anvisat avtal kan du när som helst välja ett annat elavtal. Uppsägningstiden får vara högst 14 dagar. <a href="/avtal">Kolla ditt avtal här.</a></p>
<p><b>2. Flytta förbrukningen till billiga timmar.</b> Elpriset kan skilja mycket mellan natt och kväll. Tvätt, disk och laddning av elbil gör störst skillnad. Med timpris eller kvartspris märks det direkt på räkningen. <a href="/idag">Se dagens billigaste timmar.</a></p>
<p><b>3. Håll koll på priset.</b> Morgondagens priser släpps runt kl 13 varje dag. Sätter du en påminnelse slipper du kolla själv.</p>
""",
  cta=('Kolla om du betalar för mycket', 'Tre frågor – se vad du betalar i dag och vad du kan spara.', '/avtal', 'Kolla mitt avtal'),
  sources=[('TT via TV4 – Busch: elstöd för oktober betalas ut senare', 'https://www.tv4.se/artikel/tt-261103-elstod1-30844914/busch-elstod-for-oktober-betalas-ut-senare'),
   ('Regeringen – Frågor och svar om högkostnadsskyddet för el', 'https://www.regeringen.se/regeringens-politik/energi/fragor-och-svar-om-hogkostnadsskyddet-for-el/'),
   ('Ekonomifokus – Högkostnadsskyddet för el kan aktiveras under resten av året', 'https://www.ekonomifokus.se/nyheter/hogkostnadsskyddet-for-el-kan-aktiveras'),
   ('Riksdagen – Prop. 2016/17:13 Anvisade elavtal (högst 14 dagars uppsägningstid)', 'https://data.riksdagen.se/dokument/H40313')]),
]

def news_article(n):
    src = ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for t, u in n['sources'])
    c = n['cta']
    return f"""<main class="wrap">
<div class="crumb"><a href="/nyheter">Elprisnytt</a> / Nyhet</div>
<h1>{n['title']}</h1>
<p class="lead">{n['lead']}</p>
<p class="meta">Publicerad {n['datestr']} · Av Din Elvakt</p>
{n['body']}
<div class="cta"><div><b>{c[0]}</b><span style="opacity:.85">{c[1]}</span></div><a class="btn" href="{c[2]}">{c[3]}</a></div>
<div class="src"><b>Källor</b><ul>{src}</ul><p>Nyheten bygger på uppgifterna i källorna ovan, återgivna med egna ord. Kontrollera alltid aktuella villkor hos myndigheter och ditt elbolag.</p></div>
</main>"""

for n in NEWS:
    pages[n['slug']] = page(n['slug'], n['title'], n['lead'], news_article(n), cur='/nyheter')

NEWS_LIST = ''.join(f'<a class="nitem" href="/{n["slug"]}"><small>{n["datestr"]}</small><b>{n["title"]}</b><span>{n["lead"]}</span></a>' for n in NEWS[:6])

for slug, html in pages.items():
    open(OUT + slug + '.html', 'w').write(html)
print('ok', list(pages), round(extot), round(staten/extot*100))

# Lista "Senaste nytt" på Elprisnytt
import re as _re
_p = OUT + 'nyheter.html'
_s = open(_p).read()
_s = _re.sub(r'<!--NYTT-->.*?<!--/NYTT-->', '<!--NYTT--><h2 class="nh">Senaste nytt</h2><div class="nlist">' + NEWS_LIST + '</div><h2 class="nh">Elpriset dag för dag</h2><!--/NYTT-->', _s, flags=_re.S)
open(_p, 'w').write(_s)

# Sajtkarta
import glob as _g, datetime as _dt
_today = _dt.date.today().isoformat()
_prio = {'index': '1.0', 'idag': '0.9', 'avtal': '0.9', 'nyheter': '0.8', 'guide': '0.8', 'vad-kostar-en-tvattmaskin': '0.6', 'washing-machine-cost': '0.6'}
_x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for _f in sorted(_g.glob(OUT + '*.html')) + sorted(_g.glob(OUT + 'en/*.html')):
    if 'name="robots" content="noindex"' in open(_f, encoding='utf-8').read(): continue  # t.ex. intressesidor under utveckling
    _sl = _f.rsplit('/', 1)[-1][:-5]
    _en = '/en/' in _f
    _u = 'https://www.dinelvakt.se/' + ('en/' if _en else '') + ('' if _sl == 'index' else _sl)
    _pr = _prio.get(_sl, '0.7' if _sl.startswith('nyhet') else '0.6' if _sl.startswith('guide') else '0.4')
    _x += f'  <url><loc>{_u}</loc><lastmod>{_today}</lastmod><priority>{_pr}</priority></url>\n'
open(OUT + 'sitemap.xml', 'w').write(_x + '</urlset>\n')
