// Visar svaren på frågan "Hjälpte kalkylen dig att bedöma din offert?" (bara räknare, inga personuppgifter).
//   vercel env pull .env.intresse && node --env-file=.env.intresse tools/feedback_admin.mjs && rm .env.intresse
const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL, token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
if (!url || !token) { console.error('Saknar KV_REST_API_URL/TOKEN'); process.exit(1); }
const call = async c => (await (await fetch(url, { method: 'POST', headers: { Authorization: `Bearer ${token}` }, body: JSON.stringify(c) })).json()).result;
const keys = (await call(['KEYS', 'fb:*'])).sort();
for (const k of keys) console.log(k.padEnd(36), await call(['GET', k]));
if (!keys.length) console.log('Inga svar ännu.');
