# Hämtar spotpriserna för de senaste 365 dygnen (t.o.m. i går eller angivet slutdatum) för SE1–SE4 från
# elprisetjustnu.se och sparar timmedelvärden till data/spot-ar-SEx.json för solkalkylen.
# Varje fil: {"from":"YYYY-MM-DD","to":"YYYY-MM-DD","ore":[8760 värden i öre/kWh exkl. moms, ×10, heltal]}
# Plats i listan = timme på året i UTC räknat från 1 jan 00.00 (ett år utan skottdag), så att den passar PVGIS timserie.
# Kör:  python3 tools/fetch_spot_year.py [slutdatum]
import os, sys, json, datetime as dt, urllib.request
from concurrent.futures import ThreadPoolExecutor
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
end = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date.today() - dt.timedelta(days=1)
start = end - dt.timedelta(days=364)
days = [start + dt.timedelta(days=i) for i in range(365)]

def get(a, d):
    u = f'https://www.elprisetjustnu.se/api/v1/prices/{d.year}/{d.month:02d}-{d.day:02d}_{a}.json'
    for _ in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'dinelvakt.se/solkalkyl'}), timeout=30) as r: return json.load(r)
        except Exception as e: err = e
    raise RuntimeError(f'{u}: {err}')

def slot(t):  # timme på året i UTC, år utan skottdag
    u = dt.datetime.fromisoformat(t).astimezone(dt.timezone.utc)
    if u.month == 2 and u.day == 29: return None
    return (dt.datetime(2023, u.month, u.day, u.hour) - dt.datetime(2023, 1, 1)).days * 24 + u.hour

os.makedirs(R + 'data', exist_ok=True)
for a in ['SE1', 'SE2', 'SE3', 'SE4']:
    with ThreadPoolExecutor(12) as ex: res = list(ex.map(lambda d: get(a, d), days))
    acc = [[0.0, 0] for _ in range(8760)]
    for rows in res:
        for r in rows:
            s = slot(r['time_start'])
            if s is not None: acc[s][0] += r['SEK_per_kWh']; acc[s][1] += 1
    out, miss = [], 0
    for s, n in acc:
        out.append(round(s / n * 1000) if n else None); miss += not n
    for i in range(8760):  # luckor (t.ex. timmen som saknas vid årsskiftet) fylls med närmaste timme före
        if out[i] is None: out[i] = out[i - 1] if i else next(v for v in out if v is not None)
    json.dump({'from': start.isoformat(), 'to': end.isoformat(), 'ore': out}, open(R + f'data/spot-ar-{a}.json', 'w'), separators=(',', ':'))
    print(a, start, end, 'luckor', miss, 'snitt', round(sum(out) / 8760 / 10, 1), 'öre')
