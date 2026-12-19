// Hantera intresseanmälningar till Sol- och batterikollen (körs på din egen dator, aldrig på sajten).
// Hämta nycklarna först:  vercel env pull .env.intresse   (lägg aldrig filen i git)
//   node --env-file=.env.intresse tools/intresse_admin.mjs antal
//   node --env-file=.env.intresse tools/intresse_admin.mjs lista            – skriver ut adresserna (dubbletter tas bort)
//   node --env-file=.env.intresse tools/intresse_admin.mjs radera <e-post>  – raderar alla poster med den adressen
//   node --env-file=.env.intresse tools/intresse_admin.mjs radera-alla      – efter att testinbjudan skickats
import { createDecipheriv } from 'node:crypto';
import { redis, PREFIX } from '../api/intresse.js';

const c = {
  url: process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL,
  token: process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN,
  enc: Buffer.from(process.env.INTRESSE_ENC_KEY || '', 'base64'),
};
if (!c.url || !c.token || c.enc.length !== 32) { console.error('Saknar KV_REST_API_URL, KV_REST_API_TOKEN eller INTRESSE_ENC_KEY.'); process.exit(1); }

function decrypt(id, s) {
  const [v, iv, tag, ct] = s.split('.');
  if (v !== 'v1') throw new Error('okänd version');
  const d = createDecipheriv('aes-256-gcm', c.enc, Buffer.from(iv, 'base64'));
  d.setAAD(Buffer.from(id)); d.setAuthTag(Buffer.from(tag, 'base64'));
  return Buffer.concat([d.update(Buffer.from(ct, 'base64')), d.final()]).toString('utf8');
}
async function all() {
  const keys = []; let cur = '0';
  do { const [r] = await redis(c, [['SCAN', cur, 'MATCH', PREFIX + '*', 'COUNT', 200]]); cur = r.result[0]; keys.push(...r.result[1]); } while (cur !== '0');
  if (!keys.length) return [];
  const vals = await redis(c, keys.map(k => ['GET', k]));
  let skipped = 0;
  const rows = keys.map((k, i) => { try { const rec = JSON.parse(vals[i].result); return { key: k, email: decrypt(k.slice(PREFIX.length), rec.e), ...rec }; } catch { skipped++; return null; } }).filter(Boolean);
  if (skipped) console.error(`(${skipped} poster gick inte att läsa med INTRESSE_ENC_KEY och hoppades över. De raderas automatiskt inom 183 dagar.)`);
  return rows;
}
const [cmd, arg] = process.argv.slice(2);
const rows = await all();
if (cmd === 'antal') console.log(rows.length, 'poster,', new Set(rows.map(r => r.email)).size, 'unika adresser');
else if (cmd === 'lista') { const seen = new Set(); for (const r of rows.sort((a, b) => a.d.localeCompare(b.d))) if (!seen.has(r.email)) { seen.add(r.email); console.log(`${r.email}\t${r.l}\t${r.d}\tsamtycke ${r.v}`); } }
else if (cmd === 'radera' && arg) { const ks = rows.filter(r => r.email === arg.trim().toLowerCase()).map(r => r.key); if (ks.length) await redis(c, [['DEL', ...ks]]); console.log('Raderade', ks.length, 'poster.'); }
else if (cmd === 'radera-alla') { if (rows.length) await redis(c, [['DEL', ...rows.map(r => r.key)]]); console.log('Raderade', rows.length, 'poster.'); }
else { console.error('Användning: antal | lista | radera <e-post> | radera-alla'); process.exit(1); }
