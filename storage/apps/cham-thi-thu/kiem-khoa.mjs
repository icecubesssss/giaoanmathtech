// Soát khoá Gemini: node --env-file=.env.local kiem-khoa.mjs
// Với từng khoá (chỉ in số thứ tự, không in khoá): gọi thử từng mô hình trong GEMINI_MODEL một câu ngắn.
const keys = String(process.env.GEMINI_API_KEY || '').split(/[\s,]+/).filter(Boolean);
const models = String(process.env.GEMINI_MODEL || 'gemini-flash-latest,gemini-flash-lite-latest').split(/[\s,]+/).filter(Boolean);
if (!keys.length) { console.log('Chưa có GEMINI_API_KEY trong .env.local'); process.exit(1); }
const base = 'https://generativelanguage.googleapis.com/v1beta/models';
for (const [i, key] of keys.entries()) {
  const h = { 'x-goog-api-key': key, 'Content-Type': 'application/json' };
  const ls = await fetch(`${base}?pageSize=200`, { headers: h }).then((r) => r.json()).catch(() => ({}));
  const flash = (ls.models || []).map((m) => m.name.replace('models/', '')).filter((n) => /flash|pro/.test(n) && !/tts|image|live|audio|embed/.test(n));
  console.log(`Khoá #${i + 1}: ${ls.error ? 'LỖI ' + ls.error.status : flash.length + ' mô hình Flash/Pro'}${flash.length ? ' — ' + flash.slice(0, 12).join(', ') : ''}`);
  for (const m of models) {
    const r = await fetch(`${base}/${m}:generateContent`, { method: 'POST', headers: h, body: JSON.stringify({ contents: [{ parts: [{ text: 'Trả lời đúng một chữ: ok' }] }] }) });
    const j = await r.json().catch(() => ({}));
    console.log(`   ${m}: ${r.ok ? 'chạy được (mô hình thật: ' + (j.modelVersion || '?') + ')' : r.status + ' ' + (j.error?.message || '').slice(0, 120)}`);
  }
}
