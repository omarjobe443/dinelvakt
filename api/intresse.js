// Intresseanmälan till Sol- och batterikollen: POST /api/intresse
// Tar emot e-postadress (JSON från sidans skript, eller vanligt formulär utan JavaScript).
//
// Lagring: Upstash Redis i Frankfurt (eu-central-1), utan läskopior i andra regioner.
// Miljövariabler (sätts i Vercel, aldrig i koden):
//   KV_REST_API_URL / KV_REST_API_TOKEN   – från Upstash-integrationen (eller UPSTASH_REDIS_REST_URL / _TOKEN)
//   INTRESSE_ENC_KEY                      – 32 slumpbyte i base64; krypterar e-postadressen (AES-256-GCM)
//   INTRESSE_HMAC_KEY                     – minst 32 slumpbyte i base64; nycklad HMAC för spärren mot för många försök
// Saknas något av detta svarar funktionen "closed" och sparar ingenting.
//
// Per anmälan sparas under ett slumpmässigt ID (intresse:sol:<uuid>):
//   e – krypterad e-postadress, d – datum (ÅÅÅÅ-MM-DD), l – sidans språk (sv/en), v – version av samtyckestexten
// Posten raderas automatiskt efter 183 dagar (cirka sex månader). Efter att testinbjudan skickats raderas allt
// med tools/intresse_admin.mjs.
// IP-adressen sparas aldrig. Spärren använder en nycklad HMAC av IP-adressen som raderas efter en timme (se clientIp).
// E-postadressen skrivs aldrig till loggar och läggs aldrig i en URL.
import { createHmac, createCipheriv, randomBytes, randomUUID } from 'node:crypto';

export const CONSENT_VERSION = '2026-12-19';           // ändra här OCH bygg om sidorna om samtyckestexten ändras
export const KEEP_SECONDS = 183 * 24 * 3600;
export const PREFIX = 'intresse:sol:';
const PAGES = { sv: ['/sol-och-batterikollen', '/sol-och-batterikollen-tack'], en: ['/en/solar-battery-check', '/en/solar-battery-check-thanks'] };
const MAX_PER_HOUR = 5, MIN_MS = 2500;

function cfg() {
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  const enc = Buffer.from(process.env.INTRESSE_ENC_KEY || '', 'base64');
  const mac = Buffer.from(process.env.INTRESSE_HMAC_KEY || '', 'base64');
  return (url && token && enc.length === 32 && mac.length >= 32) ? { url, token, enc, mac } : null;
}

export async function redis(c, cmds) {
  const r = await fetch(c.url + '/pipeline', { method: 'POST', headers: { Authorization: `Bearer ${c.token}`, 'Content-Type': 'application/json' }, body: JSON.stringify(cmds) });
  if (!r.ok) throw new Error('storage ' + r.status);
  return r.json();
}

// AES-256-GCM. Postens ID används som extra autentiserad data, så att en krypterad adress inte kan flyttas till en annan post.
export function encrypt(key, id, text) {
  const iv = randomBytes(12), c = createCipheriv('aes-256-gcm', key, iv);
  c.setAAD(Buffer.from(id));
  const ct = Buffer.concat([c.update(text, 'utf8'), c.final()]);
  return ['v1', iv.toString('base64'), c.getAuthTag().toString('base64'), ct.toString('base64')].join('.');
}

// IP-adressen för spärren. På Vercel används ENDAST x-vercel-forwarded-for, som Vercel sätter själv.
// Saknas den hamnar alla sådana försök i samma grupp, "unknown", och delar på samma gräns.
// Andra headers (x-forwarded-for) används bara lokalt, och bara om INTRESSE_LOCAL_DEV=1 uttryckligen är satt.
export function clientIp(h) {
  const first = v => String(v || '').split(',')[0].trim();
  if (process.env.VERCEL) return first(h['x-vercel-forwarded-for']) || 'unknown';
  if (process.env.INTRESSE_LOCAL_DEV === '1') return first(h['x-forwarded-for']) || 'unknown';
  return 'unknown';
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
  if (b.v !== CONSENT_VERSION) return done(409, 'net');   // gammal sida i webbläsaren; ladda om
  const c = cfg();
  if (!c) return done(503, 'closed');

  try {
    const ip = clientIp(req.headers);
    const key = 'intresse:rl:' + createHmac('sha256', c.mac).update(ip).digest('hex').slice(0, 32);
    const n = (await redis(c, [['INCR', key], ['EXPIRE', key, 3600, 'NX']]))[0].result;
    if (n > MAX_PER_HOUR) return done(429, 'many');
    const id = randomUUID();
    const rec = { e: encrypt(c.enc, id, email), d: new Date().toISOString().slice(0, 10), l: lang, v: CONSENT_VERSION };
    await redis(c, [['SET', PREFIX + id, JSON.stringify(rec), 'EX', KEEP_SECONDS, 'NX']]);
    return done(200);
  } catch (e) {
    console.error('intresse: lagring misslyckades');      // ingen e-postadress i loggen
    return done(500, 'net');
  }
}
