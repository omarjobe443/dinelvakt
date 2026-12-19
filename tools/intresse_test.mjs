// Testar intresseanmälan mot en FÖRHANDSVERSION (Preview) och städar efter sig. Körs på din egen dator.
//   vercel env pull --environment=preview .env.preview     (lägg aldrig filen i git)
//   node --env-file=.env.preview tools/intresse_test.mjs https://<förhandsadress>.vercel.app
// Har förhandsversionen lösenordsskydd: lägg VERCEL_BYPASS=<Protection Bypass for Automation> i .env.preview.
// Skriptet vägrar köra mot www.dinelvakt.se.
import { createDecipheriv } from 'node:crypto';
import { redis, PREFIX, CONSENT_VERSION } from '../api/intresse.js';

const BASE = (process.argv[2] || '').replace(/\/$/, '');
if (!/^(https:\/\/[^/]+|http:\/\/(127\.0\.0\.1|localhost)(:\d+)?)$/.test(BASE) || /(^|\.)dinelvakt\.se$/.test(new URL(BASE).hostname)) { console.error('Ange förhandsadressen (https://…vercel.app), inte den riktiga sajten.'); process.exit(1); }
const c = { url: process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL, token: process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN, enc: Buffer.from(process.env.INTRESSE_ENC_KEY || '', 'base64') };
if (!c.url || !c.token || c.enc.length !== 32) { console.error('Saknar Preview-nycklarna i miljön.'); process.exit(1); }
const H = { 'Content-Type': 'application/json', Accept: 'application/json', ...(process.env.VERCEL_BYPASS ? { 'x-vercel-protection-bypass': process.env.VERCEL_BYPASS } : {}) };
const tag = Date.now().toString(36), SV = `test-sv-${tag}@example.com`, EN = `test-en-${tag}@example.com`;
let fail = 0; const ok = (b, msg) => { console.log((b ? 'OK   ' : 'FEL  ') + msg); if (!b) fail++; };
const post = async (email, lang) => { const r = await fetch(BASE + '/api/intresse', { method: 'POST', headers: H, body: JSON.stringify({ email, lang, v: CONSENT_VERSION, t: Date.now() - 5000, webbplats: '' }) }); return { s: r.status, j: await r.json().catch(() => ({})) }; };
const dec = (id, s) => { const [, iv, t, ct] = s.split('.'); const d = createDecipheriv('aes-256-gcm', c.enc, Buffer.from(iv, 'base64')); d.setAAD(Buffer.from(id)); d.setAuthTag(Buffer.from(t, 'base64')); return Buffer.concat([d.update(Buffer.from(ct, 'base64')), d.final()]).toString(); };
const scan = async m => { const ks = []; let cur = '0'; do { const [r] = await redis(c, [['SCAN', cur, 'MATCH', m, 'COUNT', 200]]); cur = r.result[0]; ks.push(...r.result[1]); } while (cur !== '0'); return ks; };

const why = x => x.s + (x.j && typeof x.j.error === 'string' ? ' ' + x.j.error : '');
let r = await post(SV, 'sv'); ok(r.s === 200 && r.j.ok, `svensk anmälan (${why(r)})`);
r = await post(EN, 'en'); ok(r.s === 200 && r.j.ok, `engelsk anmälan (${why(r)})`);
r = await post('fel@', 'sv'); ok(r.s === 400 && r.j.error === 'bad', 'felaktig e-post avvisas');
const codes = []; for (let i = 0; i < 5; i++) codes.push((await post(`test-rl${i}-${tag}@example.com`, 'sv')).s);
ok(codes.slice(0, 3).every(s => s === 200) && codes.slice(3).every(s => s === 429), `spärren slår till efter fem försök från samma IP (${codes.join(', ')})`);
const before = (await scan(PREFIX + '*')).length;
let spoof = 0;
for (let i = 1; i <= 3; i++) { const fake = `203.0.113.${i}`; const x = await fetch(BASE + '/api/intresse', { method: 'POST', headers: { ...H, 'X-Forwarded-For': fake, 'X-Real-IP': fake, 'X-Vercel-Forwarded-For': fake }, body: JSON.stringify({ email: `test-spoof${i}-${tag}@example.com`, lang: 'sv', v: CONSENT_VERSION, t: Date.now() - 5000 }) }); if (x.status === 429) spoof++; }
const created = (await scan(PREFIX + '*')).length - before;
ok(spoof === 3 && created === 0, `falska IP-headers kringgår inte spärren (${spoof} av 3 fick 429, ${created} nya poster)`);
const tp = await fetch(BASE + '/sol-och-batterikollen-tack', { headers: H }); ok(tp.ok, 'tacksidan finns');

const keys = await scan(PREFIX + '*'), rl = await scan('intresse:rl:*');
const vals = keys.length ? (await redis(c, keys.map(k => ['GET', k]))).map(x => x.result) : [];
const raw = JSON.stringify([...keys, ...rl, ...vals]);
ok(!raw.includes('@') && !/\b\d{1,3}(\.\d{1,3}){3}\b/.test(raw) && !/[0-9a-f]{1,4}(:[0-9a-f]{0,4}){4,7}/i.test(raw.replace(/[0-9a-f-]{36}/g, '')), 'ingen e-post eller IP-adress i klartext i databasen');
const ttls = keys.length ? (await redis(c, keys.map(k => ['TTL', k]))).map(x => x.result) : [];
ok(ttls.length > 0 && ttls.every(t => t > 0 && t <= 183 * 86400), 'alla anmälningar raderas automatiskt inom 183 dagar');
const rlt = rl.length ? (await redis(c, rl.map(k => ['TTL', k]))).map(x => x.result) : [];
ok(rlt.length > 0 && rlt.every(t => t > 0 && t <= 3600), 'IP-spärren raderas automatiskt inom en timme');

let undecryptable = 0;
const mine = keys.filter((k, i) => { try { return dec(k.slice(PREFIX.length), JSON.parse(vals[i]).e).endsWith(`-${tag}@example.com`); } catch { undecryptable++; return false; } });
if (undecryptable) console.log(`     ${undecryptable} poster gick inte att dekryptera med INTRESSE_ENC_KEY i din fil. Förhandsversionen kör troligen med en annan nyckel: gör Redeploy och kör testet igen.`);
ok(mine.length === 5 + created, `hittade och dekrypterade testanmälningarna (${mine.length})`);
const recs = mine.map(k => JSON.parse(vals[keys.indexOf(k)]));
ok(recs.length > 0 && recs.every(x => Object.keys(x).sort().join() === 'd,e,l,v' && x.v === CONSENT_VERSION), 'varje post har bara krypterad e-post, datum, språk och samtyckesversion');
if (mine.length) await redis(c, [['DEL', ...mine]]);
if (rl.length) await redis(c, [['DEL', ...rl]]);
ok((await scan(PREFIX + '*')).filter(k => mine.includes(k)).length === 0, 'testadresserna är raderade');
console.log(fail ? `\n${fail} test misslyckades.` : '\nAlla test gick igenom.'); process.exit(fail ? 1 : 0);
