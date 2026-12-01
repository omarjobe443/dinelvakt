// Vercel serverless-proxy: /api/prices?area=SE3&date=2026-11-24
// Reserv om webbläsaren inte får hämta direkt från elprisetjustnu.se. Cachar svaret i Vercels CDN.
export default async function handler(req, res) {
  const { area = '', date = '' } = req.query;
  if (!/^SE[1-4]$/.test(area) || !/^\d{4}-\d{2}-\d{2}$/.test(date)) return res.status(400).json({ error: 'area/date' });
  const [y, m, d] = date.split('-');
  const r = await fetch(`https://www.elprisetjustnu.se/api/v1/prices/${y}/${m}-${d}_${area}.json`);
  if (!r.ok) return res.status(r.status).json({ error: 'upstream' });
  const past = date < new Date().toISOString().slice(0, 10);
  res.setHeader('Cache-Control', past ? 's-maxage=31536000, immutable' : 's-maxage=900');
  res.status(200).json(await r.json());
}
