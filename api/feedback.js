// Svar på frågan efter Sol- och batterikollens resultat: POST /api/feedback
// Body (JSON): { q: 'sol-offert', a: 'ja' | 'delvis' | 'nej', lang: 'sv' | 'en', bat: true | false }
// Sparar bara räknare i Upstash Redis (samma databas som intresseanmälan), till exempel fb:sol-offert:ja = 12.
// Ingen IP-adress, inga cookies och ingen text från besökaren sparas.
// Läs svaren: node --env-file=.env.intresse tools/feedback_admin.mjs
const Q = new Set(['sol-offert']), A = new Set(['ja', 'delvis', 'nej']);

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'method' });
  const b = typeof req.body === 'object' && req.body ? req.body : {};
  if (!Q.has(b.q) || !A.has(b.a)) return res.status(400).json({ error: 'bad' });
  const lang = b.lang === 'en' ? 'en' : 'sv', bat = b.bat === true ? 'bat' : 'sol';
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!url || !token) return res.status(200).json({ ok: false });
  const k = `fb:${b.q}:${b.a}`;
  try {
    const r = await fetch(url + '/pipeline', { method: 'POST', headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
      body: JSON.stringify([['INCR', k], ['INCR', `${k}:${lang}:${bat}`]]) });
    res.status(200).json({ ok: r.ok });
  } catch (e) { res.status(200).json({ ok: false }); }
}
