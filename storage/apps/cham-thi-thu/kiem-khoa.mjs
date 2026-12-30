// Soát khoá AI: node --env-file=.env.local kiem-khoa.mjs
// Chỉ in số thứ tự khoá, không in khoá. Mỗi mô hình gọi thử một câu ngắn (tốn 1 lượt/mô hình/khoá).
const ds = (v) => String(v || '').split(/[\s,]+/).filter(Boolean);
const khoa = (ten) => [...new Set([ten, ...[1, 2, 3, 4, 5, 6].map((i) => `${ten}_${i}`)].flatMap((k) => ds(process.env[k])))];
const ck = khoa('ANTHROPIC_API_KEY'), gk = khoa('GEMINI_API_KEY'), ok = khoa('OPENROUTER_API_KEY');
const gm = ds(process.env.GEMINI_MODEL || 'gemini-3.8-flash,gemini-3-flash-preview,gemini-2.5-flash,gemini-flash-lite-latest');
const om = ds(process.env.OPENROUTER_MODEL || 'nvidia/nemotron-3.5-super-vl:free,google/gemma-4-31b-it:free');
if (!ck.length && !gk.length && !ok.length) { console.log('Chưa có khoá AI nào trong .env.local'); process.exit(1); }

// Claude: chỉ hỏi thông tin mô hình (không tốn tiền), đủ để biết khoá đúng và mô hình có.
if (ck.length) {
  const { default: Anthropic } = await import('@anthropic-ai/sdk');
  const cm = ds(process.env.CLAUDE_MODEL)[0] || 'claude-opus-5-5';
  for (const [i, key] of ck.entries()) {
    try {
      const m = await new Anthropic({ apiKey: key }).models.retrieve(cm);
      console.log(`Claude khoá #${i + 1}: hợp lệ; ${m.id} (${m.display_name || ''}) dùng được`);
    } catch (e) {
      console.log(`Claude khoá #${i + 1}: LỖI ${e.status || ''} ${String(e.message).slice(0, 140)}`);
    }
  }
  console.log('   (Hết tiền nạp chỉ lộ ra khi chấm thật: web sẽ báo và tự chuyển sang Gemini.)');
}

const G = 'https://generativelanguage.googleapis.com/v1beta/models';
for (const [i, key] of gk.entries()) {
  const h = { 'x-goog-api-key': key, 'Content-Type': 'application/json' };
  const ls = await fetch(`${G}?pageSize=200`, { headers: h }).then((r) => r.json()).catch(() => ({}));
  const flash = (ls.models || []).map((m) => m.name.replace('models/', '')).filter((n) => /flash|pro/.test(n) && !/tts|image|live|audio|embed/.test(n));
  console.log(`Gemini khoá #${i + 1}: ${ls.error ? 'LỖI ' + ls.error.status : flash.length + ' mô hình — ' + flash.slice(0, 10).join(', ')}`);
  for (const m of gm) {
    const r = await fetch(`${G}/${m}:generateContent`, { method: 'POST', headers: h, body: JSON.stringify({ contents: [{ parts: [{ text: 'Trả lời đúng một chữ: ok' }] }] }) });
    const j = await r.json().catch(() => ({}));
    console.log(`   ${m}: ${r.ok ? 'chạy được (thật là ' + (j.modelVersion || '?') + ')' : r.status + ' ' + (j.error?.message || '').slice(0, 120)}`);
  }
}

if (ok.length) {
  const all = await fetch('https://openrouter.ai/api/v1/models').then((r) => r.json()).catch(() => ({ data: [] }));
  for (const m of om) {
    const x = (all.data || []).find((d) => d.id === m);
    console.log(`OpenRouter ${m}: ${!x ? 'KHÔNG CÓ trong danh sách (đổi tên trong OPENROUTER_MODEL)' : `có; đọc ảnh: ${(x.architecture?.input_modalities || []).includes('image') ? 'có' : 'KHÔNG'}; ngữ cảnh ${x.context_length}; khuôn JSON: ${(x.supported_parameters || []).includes('response_format') ? 'có' : 'không'}`}`);
  }
}
for (const [i, key] of ok.entries()) {
  const h = { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' };
  const info = await fetch('https://openrouter.ai/api/v1/key', { headers: h }).then((r) => r.json()).catch(() => ({}));
  console.log(`OpenRouter khoá #${i + 1}: ${info.error ? 'LỖI ' + (info.error.message || info.error.code) : `hợp lệ; gói ${info.data?.is_free_tier ? 'miễn phí (≈50 lượt/ngày)' : 'đã nạp tiền'}`}`);
  if (info.error) continue;
  for (const m of om) {
    const r = await fetch('https://openrouter.ai/api/v1/chat/completions', { method: 'POST', headers: h, body: JSON.stringify({ model: m, max_tokens: 20, messages: [{ role: 'user', content: 'Trả lời đúng một chữ: ok' }] }) });
    const j = await r.json().catch(() => ({}));
    const loi = j.error ? `${j.error.code || r.status} ${(j.error.message || '').slice(0, 100)} ${String(j.error.metadata?.raw || '').slice(0, 120)}` : '';
    console.log(`   ${m}: ${r.ok && !j.error ? 'chạy được' : loi}${/data policy|privacy/i.test(loi) ? '  ← bật mô hình free ở openrouter.ai/settings/privacy' : ''}`);
  }
}
