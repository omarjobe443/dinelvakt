# Översättningsminne för genererade sidor (guider, nyheter, Elprisnytt).
# Delar upp HTML i textstycken (text + inline-taggar mellan blockgränser) och byter
# varje stycke mot sin engelska motsvarighet i tm_en.TM. Saknade stycken rapporteras.
import re

INLINE = {'a', 'b', 'i', 'em', 'strong', 'span', 'small', 'br', 'sup', 'sub', 'abbr', 'code', 'mark', 'time', 'q', 'cite', 's', 'u', 'wbr'}
ATTRS = ('aria-label', 'title', 'alt', 'placeholder')
TOK = re.compile(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S)

def _tagname(t):
    m = re.match(r'</?\s*([a-zA-Z0-9]+)', t)
    return m.group(1).lower() if m else ''

def has_words(s):
    return bool(re.search(r'[A-Za-zÅÄÖåäöé]{2,}', re.sub(r'<[^>]+>|&[a-z]+;', ' ', s)))

def segments(html):
    """Yield (start, end) spans of translatable runs in html (outside script/style/comments)."""
    parts = TOK.split(html)
    pos = 0; run_start = None; out = []
    for p in parts:
        if not p:
            continue
        is_tag = p.startswith('<')
        inline = is_tag and not p.startswith('<!--') and not p.startswith('<script') and not p.startswith('<style') and _tagname(p) in INLINE
        if not is_tag or inline:
            if run_start is None:
                run_start = pos
        else:
            if run_start is not None:
                out.append((run_start, pos)); run_start = None
        pos += len(p)
    if run_start is not None:
        out.append((run_start, pos))
    return out

def translate(html, TM, missing, skip=None):
    res = []; last = 0
    for a, b in segments(html):
        seg = html[a:b]
        core = seg.strip()
        if not has_words(core) or (skip and skip(core)):
            continue
        lead = seg[:len(seg) - len(seg.lstrip())]; trail = seg[len(seg.rstrip()):]
        if core in TM:
            res.append(html[last:a]); res.append(lead + TM[core] + trail); last = b
        else:
            missing.add(core)
    res.append(html[last:])
    html = ''.join(res)
    # attribut
    def attr(m):
        v = m.group(2)
        if not has_words(v):
            return m.group(0)
        if v in TM:
            return f'{m.group(1)}="{TM[v]}"'
        missing.add(v); return m.group(0)
    def tagfix(m):
        t = m.group(0)
        if t.startswith('<script') or t.startswith('<style') or t.startswith('<!--'):
            return t
        return re.sub(r'\b(' + '|'.join(ATTRS) + r')="([^"]*)"', attr, t)
    html = TOK.sub(tagfix, html)
    return html
