# Språkväljare med flaggor i menyraden (används av gen_guide.py, make_en.py och de handskrivna sidorna).
SE = '<svg viewBox="0 0 16 10" aria-hidden="true"><rect width="16" height="10" fill="#006aa7"/><rect x="5" width="2" height="10" fill="#fecc00"/><rect y="4" width="16" height="2" fill="#fecc00"/></svg>'
GB = ('<svg viewBox="0 0 60 30" aria-hidden="true"><clipPath id="gbclip"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath>'
      '<path d="M0,0v30h60v-30z" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/>'
      '<path d="M0,0L60,30M60,0L0,30" clip-path="url(#gbclip)" stroke="#c8102e" stroke-width="4"/>'
      '<path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/><path d="M30,0v30M0,15h60" stroke="#c8102e" stroke-width="6"/></svg>')
CSS = ('<style>nav.top .langsw{display:inline-flex;align-items:center;gap:2px;padding:3px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);margin-left:auto;order:5}'
       'nav.top .langsw a{display:inline-flex!important;align-items:center;gap:6px;padding:5px 9px!important;min-height:0!important;border-radius:999px!important;border:0!important;background:none!important;color:rgba(255,255,255,.75)!important;font-size:13.5px;font-weight:700;text-decoration:none;line-height:1}'
       'nav.top .langsw a[aria-current]{background:#fff!important;color:#06231a!important}nav.top .langsw svg{width:20px;height:13px;border-radius:2px;flex:none;display:block}'
       '@media(max-width:760px){nav.top .langsw{order:1;margin:0 8px 0 auto}nav.top .burger{order:2}nav.top .menu{order:3}nav.top .brand{margin-right:0!important}}nav.top .langsw a[aria-current]{box-shadow:inset 0 0 0 2px #2fd38a}@media(max-width:900px) and (min-width:761px){nav.top .menu{gap:6px 12px!important}nav.top{gap:6px 12px!important}nav.top .menu a{font-size:14.5px}}@media(max-width:640px){nav.top .langsw a.home span{display:none}}@media(max-width:1100px) and (min-width:761px){nav.top .langsw span{display:none}nav.top .langsw a{padding:6px 8px!important}}@media(max-width:470px){nav.top .langsw a{padding:6px 8px!important}nav.top .langsw span{display:none}}@media(max-width:360px){nav.top .langsw{margin-right:6px}nav.top .burger{padding:0 11px!important}nav.top .burger span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}</style>')

def pill(sv_href, en_href, cur, paired=True):
    def a(h, l, f, t, lab, tip, cls=''):
        ac = ' aria-current="true"' if cur == l else ''
        return f'<a href="{h}" hreflang="{l}" lang="{l}"{ac}{cls} aria-label="{lab}" title="{tip}">{f}<span>{t}</span></a>'
    if paired or cur == 'en':
        en = a(en_href, 'en', GB, 'EN', 'English', 'English')
    else:
        en = a(en_href, 'en', GB, 'English homepage', 'English homepage – den här sidan finns bara på svenska', 'Den här sidan finns bara på svenska. Länken går till den engelska startsidan.', ' class="home"')
    return CSS + '<div class="langsw">' + a(sv_href, 'sv', SE, 'SV', 'Svenska', 'Svenska') + en + '</div>'
