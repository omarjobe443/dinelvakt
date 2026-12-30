// Vercel serverless-proxy mot PVGIS (EU-kommissionens JRC) för Sol- och batterikollen.
// PVGIS tillåter inte anrop direkt från webbläsaren, så sidan hämtar via /api/pvgis.
//   /api/pvgis?lat=59.3&lon=18.1&angle=30&aspect=0
// lat/lon avrundas till en decimal (ungefär 10 km), så ingen exakt plats skickas vidare och svaren kan cachas.
// aspect: 0 = söder, 90 = väster, -90 = öster (PVGIS konvention). Svaret gäller 1 kWp med 14 % systemförluster.
// Svar: { ey, sdy, em[12], year, p[8760] W per kWp per timme (UTC), t[8760] utetemperatur ×10 }
const BASE = 'https://re.jrc.ec.europa.eu/api/v5_3/';
const YEAR = 2023; // senaste året i PVGIS-SARAH3
const LOSS = 14;

async function get(url) {
  for (let i = 0; i < 3; i++) {
    const r = await fetch(url, { headers: { 'User-Agent': 'dinelvakt.se/solkalkyl' } });
    if (r.ok) return r.json();
    if (r.status !== 529 && r.status < 500) throw new Error('pvgis ' + r.status);
    await new Promise(s => setTimeout(s, 800 * (i + 1)));
  }
  throw new Error('pvgis busy');
}

export default async function handler(req, res) {
  const q = req.query, num = v => (v === undefined || v === '' ? NaN : Number(v));
  const lat = Math.round(num(q.lat) * 10) / 10, lon = Math.round(num(q.lon) * 10) / 10;
  const angle = Math.round(num(q.angle)), aspect = Math.round(num(q.aspect));
  if (!(lat >= 55 && lat <= 69.1 && lon >= 10.5 && lon <= 24.2 && angle >= 0 && angle <= 90 && aspect >= -180 && aspect <= 180))
    return res.status(400).json({ error: 'params' });
  const p = `lat=${lat}&lon=${lon}&peakpower=1&loss=${LOSS}&angle=${angle}&aspect=${aspect}&outputformat=json`;
  try {
    const [pv, se] = await Promise.all([
      get(`${BASE}PVcalc?${p}`),
      get(`${BASE}seriescalc?${p}&pvcalculation=1&startyear=${YEAR}&endyear=${YEAR}`),
    ]);
    const tot = pv.outputs.totals.fixed;
    const em = pv.outputs.monthly.fixed.map(m => Math.round(m.E_m * 10) / 10);
    const P = new Array(8760).fill(0), Tm = new Array(8760).fill(0), seen = new Array(8760).fill(false);
    const t0 = Date.UTC(YEAR, 0, 1);
    for (const r of se.outputs.hourly) {
      const s = r.time; // "20230101:0010" i UTC
      const t = Date.UTC(+s.slice(0, 4), +s.slice(4, 6) - 1, +s.slice(6, 8), +s.slice(9, 11));
      const h = Math.round((t - t0) / 36e5);
      if (h >= 0 && h < 8760) { P[h] = Math.max(0, Math.round(r.P)); Tm[h] = Math.round(r.T2m * 10); seen[h] = true; }
    }
    for (let h = 1; h < 8760; h++) if (!seen[h]) Tm[h] = Tm[h - 1];
    res.setHeader('Cache-Control', 's-maxage=31536000, stale-while-revalidate=86400');
    res.status(200).json({ lat, lon, angle, aspect, loss: LOSS, year: YEAR, ey: Math.round(tot.E_y), sdy: Math.round(tot.SD_y), em, p: P, t: Tm });
  } catch (e) {
    res.setHeader('Cache-Control', 'no-store');
    res.status(502).json({ error: 'upstream' });
  }
}
