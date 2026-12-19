// Intresseanmälan till Sol- och batterikollen: POST /api/intresse
// Tar emot e-postadress (JSON från sidans skript, eller vanligt formulär utan JavaScript).
//
// FÖRHANDSVERSION: ingen lagring är inkopplad. Utan miljövariablerna nedan svarar funktionen
// "closed" och sparar ingenting. Lagringstjänst ska väljas och godkännas innan något kopplas in.
//
// Föreslagen lagring (kräver godkännande): Upstash Redis via Vercel Marketplace, EU-region.
//   KV_REST_API_URL / KV_REST_API_TOKEN (eller UPSTASH_REDIS_REST_URL / UPSTASH_REDIS_REST_TOKEN)
//   INTRESSE_SALT – slumpsträng som används för att hasha IP-adressen i spärren mot för många försök.
//
// Det som sparas per anmälan: e-postadress, datum (ÅÅÅÅ-MM-DD) och sidans språk (sv/en).
// IP-adressen sparas aldrig; bara en saltad hash i högst en timme för att begränsa antalet försök.
// E-postadressen skrivs aldrig till loggar och läggs aldrig i en URL.
import { createHash } from 'node:crypto';

const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const SALT = process.env.INTRESSE_SALT || '';
const PAGES = { sv: ['/sol-och-batterikollen', '/sol-och-batterikollen-tack'], en: ['/en/solar-battery-check', '/en/solar-battery-check-thanks'] };
const MAX_PER_HOUR = 5, MIN_MS = 2500;

async function redis(cmds) {
  const r = await fetch(URL_ + '/pipeline', { method: 'POST', headers: { Authorization: `Bearer ${TOKEN}`, 'Content-Type': 'application/json' }, body: JSON.stringify(cmds) });
  if (!r.ok) throw new Error('storage ' + r.status);
  return r.json();
}

export function validEmail(v) {
  return typeof v === 'string' && v.length <= 254 && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
}

export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  const b = (req.body && typeof req.body === 'object') ? req.body : {};
  const lang = b.lang === 'en' ? 'en' : 'sv';
  const json = String(req.headers['content-type'] || '').includes('application/json');
  const done = (status, error) => {
    if (json) return res.status(status).json(error ? { ok: false, error } : { ok: true });
    // Formulär utan JavaScript: skicka vidare till sidan. Bara en felkod i adressen, aldrig e-postadressen.
    res.setHeader('Location', error ? `${PAGES[lang][0]}?fel=${error}#signup` : PAGES[lang][1]);
    return res.status(303).end();
  };
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return res.status(405).json({ ok: false, error: 'method' }); }

  // Skräppostskydd: dolt fält som människor lämnar tomt, och för snabba inskick.
  const t = Number(b.t);
  if (b.webbplats) return done(200);                       // låtsas att det gick bra, spara ingenting
  if (t && Date.now() - t < MIN_MS) return done(200);

  const email = String(b.email || '').trim().toLowerCase();
  if (!email) return done(400, 'empty');
  if (!validEmail(email)) return done(400, 'bad');
  if (!URL_ || !TOKEN || !SALT) return done(503, 'closed');

  try {
    const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
    const key = 'intresse:rl:' + createHash('sha256').update(SALT + ip).digest('hex').slice(0, 32);
    const n = (await redis([['INCR', key], ['EXPIRE', key, 3600, 'NX']]))[0].result;
    if (n > MAX_PER_HOUR) return done(429, 'many');
    const day = new Date().toISOString().slice(0, 10);
    await redis([['HSETNX', 'intresse:solkollen', email, JSON.stringify({ d: day, l: lang })]]);
    return done(200);
  } catch (e) {
    console.error('intresse: lagring misslyckades');      // ingen e-postadress i loggen
    return done(500, 'net');
  }
}
