// Gọi AI chấm một bài. Lời dặn (prompt) dựng ở máy chủ từ đề + barem,
// trình duyệt chỉ gửi ảnh: không ai dùng được khoá API để hỏi việc khác.
//
// Thứ tự thử (hết hạn mức / lỗi thì tự chuyển bước sau):
//   0. Claude (trả phí, chấm chuẩn nhất) nếu có ANTHROPIC_API_KEY; mô hình CLAUDE_MODEL (mặc định claude-opus-5-5)
//   1. Gemini, các mô hình KHÔNG có chữ "lite" trong GEMINI_MODEL (theo thứ tự), lần lượt từng khoá
//      (hạn mức Gemini tính riêng từng mô hình, nên nhiều mô hình = nhiều lượt hơn)
//   2. OpenRouter, từng mô hình trong OPENROUTER_MODEL, lần lượt từng khoá OpenRouter
//   3. Gemini bản "lite" (yếu hơn nhưng nhiều lượt) làm lưới cuối
// Biến môi trường (khoá: một biến nhiều khoá cách dấu phẩy, hoặc biến đánh số _1, _2, _3):
//   ANTHROPIC_API_KEY · CLAUDE_MODEL
//   GEMINI_API_KEY, GEMINI_API_KEY_2, GEMINI_API_KEY_3 · GEMINI_MODEL
//   OPENROUTER_API_KEY_1, OPENROUTER_API_KEY_2, OPENROUTER_API_KEY_3 · OPENROUTER_MODEL
// Hạn mức miễn phí: Gemini tính theo DỰ ÁN, OpenRouter tính theo TÀI KHOẢN.

import Anthropic from '@anthropic-ai/sdk';

const ds = (v) => String(v || '').split(/[\s,]+/).filter(Boolean);
const khoa = (ten) => [...new Set([ten, ...[1, 2, 3, 4, 5, 6].map((i) => `${ten}_${i}`)].flatMap((k) => ds(process.env[k])))];
const GEM_MODELS = () => { const m = ds(process.env.GEMINI_MODEL); return m.length ? m : ['gemini-3.8-flash', 'gemini-3.7-flash', 'gemini-3.6-flash', 'gemini-3.5-flash', 'gemini-3-flash-preview', 'gemini-flash-lite-latest']; };
const TONG_GIAY = 280; // Vercel cho hàm chạy tối đa 300 giây (vercel.json)
const CLAUDE_MODEL = () => ds(process.env.CLAUDE_MODEL)[0] || 'claude-opus-5-5';
const CLAUDE_GIAY = 200; // Claude chậm quá thì bỏ, còn thời gian cho Gemini chấm thay
const CHO_GIAY = +process.env.CHO_GIAY || 90; // Gemini chưa trả bài sau ngần này giây thì gọi song song thêm một đường (đo 30/12: 5 trang mất ~110 giây)
const OR_MODELS = () => { const m = ds(process.env.OPENROUTER_MODEL); return m.length ? m : ['nvidia/nemotron-3.5-super-vl:free', 'google/gemma-4-31b-it:free']; };

// Khoá nào vừa hết hạn mức thì cho "nghỉ" tới khi được dùng lại (nhớ trong lúc máy chủ còn ấm).
const nghi = new Map(); // `${nguon}|${model}|${i}` -> mốc thời gian (ms)
let luot = 0;
const nuaDem = (tz) => { // mốc 0 giờ hôm sau theo múi giờ tz
  const now = new Date();
  const loc = new Date(now.toLocaleString('en-US', { timeZone: tz }));
  const next = new Date(loc); next.setHours(24, 5, 0, 0);
  return now.getTime() + (next - loc);
};

// Mỗi ý chia thành các MỐC nhỏ (thường 0,25đ): bước có mốc thành phần thì dùng mốc đó, không thì cả bước là một mốc.
// AI chỉ trả lời từng mốc ĐẠT hay KHÔNG kèm bằng chứng; máy chủ tự cộng điểm → ổn định hơn để AI tự cho số.
export function mocs(y) {
  return y.buoc.flatMap((st, i) => {
    const t = (y.tp || []).filter((x) => x[0] === i);
    return t.length ? t.map(([, d, txt]) => ({ b: i, d, t: txt })) : [{ b: i, d: st.d, t: st.t }];
  });
}

function moTaY(y) {
  const L = [`[${y.c}] tối đa ${y.diem}đ (${y.muc}) — ${y.nd}`];
  L.push('  Lời giải theo đáp án (để tham khảo):');
  y.buoc.forEach((b) => L.push(`    - ${b.t}`));
  L.push(`  CÁC MỐC CHẤM (trả "moc" đúng ${mocs(y).length} phần tử, theo đúng thứ tự):`);
  mocs(y).forEach((m, k) => L.push(`    m${k} (${m.d}đ): ${m.t}`));
  if (y.cach?.length) {
    L.push('  Cách giải khác được chấp nhận (ví dụ, không phải duy nhất) — quy về các mốc tương đương:');
    y.cach.forEach((t) => L.push(`    - ${t}`));
  }
  if (y.sai?.length) {
    L.push('  Lỗi hay gặp (mức điểm ghi kèm = tổng các mốc còn đạt):');
    y.sai.forEach((t) => L.push(`    - ${t}`));
  }
  if (y.co?.length) {
    L.push('  Cần gắn cờ "nghi" khi:');
    y.co.forEach((t) => L.push(`    - ${t.replace(/\s*—?\s*\[HỎI THẦY\]\s*/g, ' — ')}`));
  }
  return L.join('\n');
}

// Phần cố định của lời dặn: không chứa gì đổi theo từng bài, để Gemini lưu đệm (implicit cache) được.
const daDung = new WeakMap();
export function prompt(DE) {
  if (daDung.has(DE)) return daDung.get(DE);
  const p = `Bạn là giám khảo chấm bài thi thử vào lớp 10 môn Toán (chuẩn Sở GD&ĐT Hà Nội, 120 phút, thang 10 điểm). Chấm CHẶT như giám khảo thật: chỉ cho điểm mốc nào học sinh làm đủ và đúng, phân vân thì chọn mức thấp. Học sinh có thể đi đường khác đáp án: cách khác đúng và đủ lập luận vẫn được đủ điểm.
Bài làm viết tay của MỘT học sinh gồm nhiều ảnh: ảnh thứ k là "trang k". Học sinh có thể làm các câu KHÔNG theo thứ tự đề; một câu có thể ở trang bất kỳ hoặc vắt sang trang sau. Hãy dò toàn bộ các trang để tìm đúng phần bài làm của từng ý.
Ảnh có thể đã có nét bút đỏ (điểm, dấu tick, gạch) của người chấm khác: BỎ QUA hoàn toàn, chỉ chấm theo nét chữ của học sinh và barem dưới đây.

ĐỀ (LaTeX):
${DE.bai.map((b) => `=== ${b.label}\n${b.de}`).join('\n\n')}

NGUYÊN TẮC CHẤM CHUNG:
${(DE.nguyen_tac || []).map((t, i) => `${i + 1}. ${t}`).join('\n')}

BAREM TỪNG Ý (mỗi ý gồm các bước đánh số từ 0):
${DE.y.map(moTaY).join('\n\n')}

CÁCH LÀM VÀ CÁCH TRẢ LỜI:
- Với mỗi ý: đọc kĩ bài làm, xác định học sinh đi theo cách nào (đáp án, một cách khác trong danh sách, hay cách riêng), kiểm tra từng bước lập luận có đúng toán học không, rồi mới cho điểm.
- "moc": mảng ĐÚNG số mốc của ý (m0, m1, ... theo thứ tự). Mỗi phần tử {"dat": true/false, "bang_chung": "..."}.
  · "dat": true CHỈ KHI bài làm có đủ và đúng nội dung của mốc đó (cách khác tương đương cũng tính). Thiếu, sai, không có căn cứ, không đọc được: false.
  · "bang_chung": khi dat=true, CHÉP NGUYÊN VĂN ngắn (tối đa 20 từ) dòng học sinh viết chứng tỏ đạt mốc; khi dat=false ghi ngắn vì sao (vd "không có", "sai dấu", "thiếu lí do").
  · Xét từng mốc độc lập, theo đúng chữ trên ảnh; không suy đoán ý định của học sinh.
- "cach": tên ngắn cách học sinh dùng (vd "đáp án", "đường trung bình", "Cô-si 3 số", "lập luận số học"); "" nếu không làm.
- Không tìm thấy bài làm của ý: "khong":true, "buoc" toàn 0.
- "trang": số trang chứa phần lớn bài làm ý đó; "vung":[tren,duoi] là vị trí theo % chiều cao trang (0 mép trên, 100 mép dưới), lấy rộng ra một chút.
- "loi": lỗi sai cụ thể làm mất điểm, nói với học sinh, tối đa 25 từ (vd "Thiếu điều kiện x ≠ 1 khi kết luận"). BẮT BUỘC: ý nào bị trừ dù 0,25 cũng phải ghi đúng lỗi bị trừ; "" chỉ khi ý được đủ điểm hoặc không làm. Lời nhận xét không được mâu thuẫn với điểm.
- "nghi": true nếu cần thầy cô xem lại (theo nguyên tắc gắn cờ), kèm "ly_do" ngắn (tối đa 20 từ); ngược lại false và "".
- "diem_manh", "diem_yeu": mỗi mảng 1–4 câu ngắn theo dạng toán, kĩ năng; không nhắc lại điểm số.
- "gop_y": lời khuyên của giáo viên về CÁCH LÀM BÀI hoặc TRÌNH BÀY ở ý đó (không lặp lại "loi"), tối đa 25 từ, xưng "con", ví dụ "Kết luận rõ x = 8 rồi đóng khung đáp số", "Vẽ hình to, ghi đủ kí hiệu góc vuông", "Câu này dễ, nên làm trước để chắc điểm"; "" nếu trình bày đã tốt.
- "luu_y": 2–4 lưu ý chung khi làm bài và trình bày cho lần thi sau (phân bổ thời gian, thứ tự làm câu, chữ viết, gạch xoá, ghi đơn vị, kết luận...), mỗi câu tối đa 25 từ.
- "chung": một câu nhận xét chung gửi phụ huynh đọc, giọng giáo viên khách quan, động viên, gọi học sinh là "con". Không nhắc "cô Cherry", không xưng "cô".

Trả về JSON đủ mọi mã ý: ${DE.y.map((y) => y.c).join(', ')}.`;
  daDung.set(DE, p);
  return p;
}

const SCHEMA = {
  type: 'OBJECT',
  properties: {
    y: {
      type: 'ARRAY',
      items: {
        type: 'OBJECT',
        properties: {
          c: { type: 'STRING' },
          moc: { type: 'ARRAY', items: { type: 'OBJECT', properties: { dat: { type: 'BOOLEAN' }, bang_chung: { type: 'STRING' } }, required: ['dat', 'bang_chung'] } },
          khong: { type: 'BOOLEAN' },
          trang: { type: 'INTEGER' },
          vung: { type: 'ARRAY', items: { type: 'NUMBER' } },
          loi: { type: 'STRING' },
          cach: { type: 'STRING' },
          nghi: { type: 'BOOLEAN' },
          ly_do: { type: 'STRING' },
          gop_y: { type: 'STRING' },
        },
        required: ['c', 'moc', 'khong', 'trang', 'vung', 'loi', 'cach', 'nghi', 'ly_do', 'gop_y'],
      },
    },
    diem_manh: { type: 'ARRAY', items: { type: 'STRING' } },
    diem_yeu: { type: 'ARRAY', items: { type: 'STRING' } },
    luu_y: { type: 'ARRAY', items: { type: 'STRING' } },
    chung: { type: 'STRING' },
  },
  required: ['y', 'diem_manh', 'diem_yeu', 'luu_y', 'chung'],
};

// Cùng khuôn đó nhưng theo chuẩn JSON Schema (OpenRouter dùng).
const jsonSchema = (x) => {
  const o = { type: x.type.toLowerCase() };
  if (x.items) o.items = jsonSchema(x.items);
  if (x.properties) {
    o.properties = Object.fromEntries(Object.entries(x.properties).map(([k, v]) => [k, jsonSchema(v)]));
    o.required = x.required; o.additionalProperties = false;
  }
  return o;
};
const KHUON_JSON = `Chỉ trả về MỘT đối tượng JSON, không thêm chữ nào khác, đúng khuôn:
{"y":[{"c":"I.1","moc":[{"dat":true,"bang_chung":"nhóm [45;50) có 14 xe"},{"dat":false,"bang_chung":"không có"}],"khong":false,"trang":1,"vung":[10,30],"loi":"","cach":"đáp án","nghi":false,"ly_do":"","gop_y":""}, ... một phần tử cho MỖI mã ý ...],"diem_manh":["..."],"diem_yeu":["..."],"luu_y":["..."],"chung":"..."}`;

// Lấy JSON ra khỏi câu trả lời (mô hình yếu hay bọc ```json hoặc nói thêm).
function docJson(text) {
  const t = String(text || '').replace(/```(?:json)?/gi, '');
  const a = t.indexOf('{'), b = t.lastIndexOf('}');
  if (a < 0 || b <= a) return null;
  try { return JSON.parse(t.slice(a, b + 1)); } catch { return null; }
}

const q4 = (x) => Math.round(x * 4) / 4;
const str = (x, n) => String(x ?? '').slice(0, n);

// Kẹp mọi số về đúng barem: AI có trả lệch cũng không vượt điểm tối đa.
export function clean(DE, r, soTrang) {
  const out = { y: [], diem_manh: [], diem_yeu: [], chung: str(r?.chung, 300) };
  for (const y of DE.y) {
    const it = (r?.y || []).find((x) => String(x?.c).trim() === y.c) || { khong: true };
    const khong = !!it.khong;
    const ms = mocs(y);
    let buoc, mocOut = [];
    if (Array.isArray(it.moc)) {
      // điểm = tổng các mốc đạt, cộng theo bước
      mocOut = ms.map((m, k) => ({ dat: !khong && it.moc[k]?.dat === true, bang_chung: str(it.moc[k]?.bang_chung, 160) }));
      buoc = y.buoc.map((s, i) => Math.min(s.d, q4(ms.reduce((a, m, k) => a + (m.b === i && mocOut[k].dat ? m.d : 0), 0))));
    } else {
      // mô hình dự phòng trả điểm từng bước kiểu cũ
      buoc = y.buoc.map((s, i) => {
        const v = parseFloat(String(it.buoc?.[i] ?? 0).replace(',', '.'));
        return khong || isNaN(v) ? 0 : Math.max(0, Math.min(s.d, q4(v)));
      });
    }
    const trang = Number.isInteger(+it.trang) && +it.trang >= 1 && +it.trang <= soTrang ? +it.trang : null;
    let vung = Array.isArray(it.vung) ? it.vung.map(Number).slice(0, 2) : null;
    if (!vung || vung.length < 2 || !(vung[0] >= 0 && vung[1] > vung[0] && vung[1] <= 100)) vung = null;
    // Kiểm chéo: trừ điểm phải có lỗi, có lỗi thì không thể đủ điểm. Lệch thì gắn cờ cho người chấm xem lại.
    const dat = buoc.reduce((a, b) => a + b, 0), loi = str(it.loi, 200).trim();
    let nghi = !!it.nghi, ly_do = str(it.ly_do, 200);
    if (!khong && dat < y.diem && !loi) { nghi = true; ly_do = ly_do || 'AI trừ điểm nhưng không nêu lỗi, thầy cô xem lại'; }
    if (!khong && dat >= y.diem && loi) { nghi = true; ly_do = ly_do || 'AI ghi lỗi nhưng vẫn cho đủ điểm, thầy cô xem lại'; }
    if (mocOut.some((m) => m.dat && !m.bang_chung.trim())) { nghi = true; ly_do = ly_do || 'Có mốc được tính đạt nhưng thiếu bằng chứng, thầy cô xem lại'; }
    out.y.push({ c: y.c, buoc, moc: mocOut, khong, trang, vung, loi, cach: str(it.cach, 80), nghi, ly_do, gop_y: str(it.gop_y, 200) });
  }
  out.diem_manh = (r?.diem_manh || []).map((x) => str(x, 200)).slice(0, 4);
  out.diem_yeu = (r?.diem_yeu || []).map((x) => str(x, 200)).slice(0, 4);
  out.luu_y = (r?.luu_y || []).map((x) => str(x, 200)).slice(0, 4);
  return out;
}

// Một lượt gọi. Trả { ok, status, t (thông báo lỗi), r (JSON), usage, modelThat }.
async function goiGemini(model, key, DE, images, signal) {
  const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
    signal,
    body: JSON.stringify({
      systemInstruction: { parts: [{ text: prompt(DE) }] },
      contents: [{
        role: 'user',
        parts: [
          { text: `Có ${images.length} ảnh bài làm, theo thứ tự trang 1 đến trang ${images.length}.` },
          ...images.flatMap((data, i) => [{ text: `Trang ${i + 1}:` }, { inlineData: { mimeType: 'image/jpeg', data } }]),
        ],
      }],
      generationConfig: { responseMimeType: 'application/json', responseSchema: SCHEMA, temperature: 0, seed: 20261230 },
    }),
  });
  if (!res.ok) return { ok: false, status: res.status, t: await res.text() };
  const data = await res.json();
  const cand = data.candidates?.[0];
  const text = (cand?.content?.parts || []).filter((p) => !p.thought && p.text).map((p) => p.text).join('');
  if (!text) return { ok: false, status: 'rong', t: cand?.finishReason || data.promptFeedback?.blockReason || 'không rõ' };
  return { ok: true, r: docJson(text), usage: data.usageMetadata || null, modelThat: data.modelVersion || model };
}

// Claude: thư viện chính thức @anthropic-ai/sdk, gọi dạng luồng (bài dài không bị ngắt giữa chừng).
// Opus 5.5 luôn tự suy nghĩ; effort "high" = nghĩ kĩ hơn mặc định. Không đặt temperature (mô hình này không nhận).
// fallbacks "default": nếu bộ lọc an toàn từ chối nhầm, máy chủ Anthropic tự chạy lại trên mô hình khác trong cùng lượt.
async function goiClaude(model, key, DE, images, signal, khuon = true) {
  const client = new Anthropic({ apiKey: key, maxRetries: 1 });
  const params = {
    model,
    max_tokens: 32000,
    betas: ['server-side-fallback-2026-07-01'],
    fallbacks: 'default',
    output_config: { effort: 'high', ...(khuon ? { format: { type: 'json_schema', schema: jsonSchema(SCHEMA) } } : {}) },
    // lời dặn cố định theo đề → lưu đệm (cache), bài sau đọc lại rẻ hơn
    system: [{ type: 'text', text: khuon ? prompt(DE) : `${prompt(DE)}\n\n${KHUON_JSON}`, cache_control: { type: 'ephemeral' } }],
    messages: [{
      role: 'user',
      content: [
        { type: 'text', text: `Có ${images.length} ảnh bài làm, theo thứ tự trang 1 đến trang ${images.length}.` },
        ...images.flatMap((data, i) => [{ type: 'text', text: `Trang ${i + 1}:` }, { type: 'image', source: { type: 'base64', media_type: 'image/jpeg', data } }]),
      ],
    }],
  };
  let msg;
  try {
    msg = await client.beta.messages.stream(params, { signal }).finalMessage();
  } catch (e) {
    if (signal.aborted) return { ok: false, status: 'cham', t: 'Claude chấm quá lâu' };
    if (e instanceof Anthropic.APIError) {
      // Mô hình không nhận khuôn JSON này: gọi lại không khuôn (khuôn đã dặn trong lời dặn).
      if (khuon && e.status === 400 && /output_config|format|schema/i.test(e.message)) return goiClaude(model, key, DE, images, signal, false);
      return { ok: false, status: e.status ?? 0, t: e.message };
    }
    return { ok: false, status: 0, t: String(e) };
  }
  if (msg.stop_reason === 'refusal') return { ok: false, status: 'rong', t: `Claude từ chối (${msg.stop_details?.category || 'không rõ'})` };
  if (msg.stop_reason === 'max_tokens') return { ok: false, status: 'rong', t: 'câu trả lời bị cắt cụt' };
  const text = msg.content.filter((b) => b.type === 'text').map((b) => b.text).join('');
  return { ok: true, r: docJson(text), usage: msg.usage || null, modelThat: msg.model || model };
}

async function goiOpenRouter(model, key, DE, images, signal, khuon = true) {
  const body = {
    model,
    temperature: 0,
    seed: 20261230,
    max_tokens: 16000,
    messages: [
      { role: 'system', content: `${prompt(DE)}\n\n${KHUON_JSON}` },
      { role: 'user', content: [
        { type: 'text', text: `Có ${images.length} ảnh bài làm, theo thứ tự trang 1 đến trang ${images.length}.` },
        ...images.flatMap((d, i) => [{ type: 'text', text: `Trang ${i + 1}:` }, { type: 'image_url', image_url: { url: `data:image/jpeg;base64,${d}` } }]),
      ] },
    ],
  };
  if (khuon) body.response_format = { type: 'json_schema', json_schema: { name: 'ket_qua_cham', strict: true, schema: jsonSchema(SCHEMA) } };
  const res = await fetch('https://openrouter.ai/api/v1/chat/completions', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${key}` },
    signal,
    body: JSON.stringify(body),
  });
  const t = await res.text();
  if (!res.ok) {
    // Mô hình không hỗ trợ khuôn JSON: gọi lại không khuôn (đã dặn khuôn trong lời dặn).
    if (khuon && res.status === 400 && /response_format|json_schema|structured/i.test(t)) return goiOpenRouter(model, key, DE, images, signal, false);
    return { ok: false, status: res.status, t };
  }
  let data; try { data = JSON.parse(t); } catch { return { ok: false, status: 'rong', t: 'trả về không phải JSON' }; }
  if (data.error) return { ok: false, status: data.error.code || 502, t: JSON.stringify(data.error) };
  const ch = data.choices?.[0];
  if (ch?.finish_reason === 'length') return { ok: false, status: 'rong', t: 'câu trả lời bị cắt cụt' };
  return { ok: true, r: docJson(ch?.message?.content), usage: data.usage || null, modelThat: data.model || model };
}

export async function cham(DE, images) {
  const ck = khoa('ANTHROPIC_API_KEY'), gk = khoa('GEMINI_API_KEY'), ok = khoa('OPENROUTER_API_KEY');
  if (!ck.length && !gk.length && !ok.length) throw Object.assign(new Error('Web chưa được cài khoá AI nên chưa chấm tự động được. Tạm thời bấm "Tự tick Đúng theo barem", và báo thầy Thái.'), { status: 500 });
  const n = luot++;
  const xoay = (keys) => keys.map((_, j) => (n + j) % keys.length);
  const gm = GEM_MODELS(), gChinh = gm.filter((m) => !/lite/i.test(m)), gLite = gm.filter((m) => /lite/i.test(m));
  const gDau = gChinh[0];
  const thu = [
    ...xoay(ck).map((i) => ({ nguon: 'claude', model: CLAUDE_MODEL(), i, key: ck[i] })),
    ...gChinh.flatMap((model, j) => [
      ...xoay(gk).map((i) => ({ nguon: 'gemini', model, i, key: gk[i] })),
      // mô hình chính quá tải tạm thời: đợi rồi thử lại một lần trước khi xuống mô hình sau
      ...(j === 0 ? [5, 12].flatMap((cho) => xoay(gk).map((i) => ({ nguon: 'gemini', model, i, key: gk[i], lai: cho }))) : []),
    ]),
    ...OR_MODELS().flatMap((model) => xoay(ok).map((i) => ({ nguon: 'openrouter', model, i, key: ok[i] }))),
    ...gLite.flatMap((model) => xoay(gk).map((i) => ({ nguon: 'gemini', model, i, key: gk[i] }))),
  ];

  const t0 = Date.now();
  let cuoi = null; // lỗi cuối cùng, để báo khi mọi đường đều hỏng
  let quaTai = 0;
  const quaTaiChinh = new Set(); // khoá Gemini vừa gặp 503 ở mô hình chính
  const daChay = new Set(); // đường đã chạy song song, khỏi chạy lại
  const ma = (a) => `${a.nguon}|${a.model}|${a.i}`;
  const ten = (a) => `${a.nguon} khoá #${a.i + 1} ${a.model}`;

  // Một lượt gọi; quá giờ hoặc bị huỷ thì trả lỗi 'cham' (không ném), để vòng thử sang đường sau.
  const chay = async (a, signal) => {
    const goi = { claude: goiClaude, gemini: goiGemini, openrouter: goiOpenRouter }[a.nguon];
    try { return await goi(a.model, a.key, DE, images, signal); } catch (e) {
      if (e.name === 'TimeoutError' || e.name === 'AbortError' || signal.aborted) return { ok: false, status: 'cham', t: 'chấm quá lâu' };
      return { ok: false, status: 0, t: String(e) };
    }
  };
  // Kết quả dùng được (đủ ≥ 70% mã ý) thì trả bài chấm, không thì null và đổi kq thành lỗi.
  const dung = (a, kq) => {
    if (!kq.ok) return null;
    const r = kq.r;
    const khop = (r?.y || []).filter((x) => DE.y.some((y) => y.c === String(x?.c).trim())).length;
    if (khop >= Math.ceil(DE.y.length * 0.7)) {
      console.log(`AI chấm: ${ten(a)} · ${Math.round((Date.now() - t0) / 1000)}s`);
      return { ...clean(DE, r, images.length), nguon: a.nguon, model: kq.modelThat, khoa: a.i + 1, du_phong: ck.length ? a.nguon !== 'claude' : !(a.nguon === 'gemini' && gChinh.includes(a.model)), usage: kq.usage };
    }
    Object.assign(kq, { ok: false, status: 'rong', t: `kết quả thiếu ý (${khop}/${DE.y.length})` });
    return null;
  };
  // Ghi nhận lỗi: cho khoá/mô hình nghỉ đúng kiểu lỗi.
  const ghiLoi = async (a, kq) => {
    const { status: st, t = '' } = kq;
    console.error(`AI lỗi: ${ten(a)}: ${st}`, String(t).slice(0, 300));
    cuoi = { status: st, t };
    if (st === 429) {
      // Hết hạn mức ngày thì nghỉ tới ngày mới (Gemini: 0h giờ Mỹ; OpenRouter: 0h UTC); quá nhịp/phút thì nghỉ ngắn.
      const ngay = /PerDay|per day|per-day|daily/i.test(t);
      const giay = +(t.match(/"retryDelay":\s*"(\d+)/) || [])[1] || 60;
      // OpenRouter "rate-limited upstream": cả kho free của mô hình đó đang nghẽn, mọi khoá đều như nhau → bỏ mô hình đó một lúc
      if (a.nguon === 'openrouter' && !ngay) for (const b of thu) if (b.nguon === 'openrouter' && b.model === a.model) nghi.set(ma(b), Date.now() + giay * 1000);
      const den = ngay ? nuaDem(a.nguon === 'gemini' ? 'America/Los_Angeles' : 'UTC') : Date.now() + giay * 1000;
      // Gemini: hạn mức riêng từng mô hình. OpenRouter: hạn mức ngày chung mọi mô hình free của tài khoản.
      for (const b of thu) if (b.nguon === a.nguon && b.i === a.i && (b.model === a.model || (ngay && a.nguon === 'openrouter'))) nghi.set(ma(b), den);
    } else if (st === 401 || st === 403 || st === 402 || (st === 400 && /API key|API_KEY|credit balance/i.test(t))) {
      for (const b of thu) if (b.nguon === a.nguon && b.i === a.i) nghi.set(ma(b), Date.now() + 3600_000); // khoá hỏng
    } else if (st === 404) {
      for (const b of thu) if (b.nguon === a.nguon && b.model === a.model) nghi.set(ma(b), Date.now() + 3600_000); // mô hình không có
    } else if (typeof st === 'number' && st >= 500) {
      if (a.nguon === 'gemini' && a.model === gDau && !a.lai) quaTaiChinh.add(a.i);
      // OpenRouter 5xx thường là nhà cung cấp của mô hình đó hỏng (vd Nvidia "content safety screening unavailable"): khoá khác cũng hỏng như vậy
      if (a.nguon === 'openrouter') { for (const b of thu) if (b.nguon === 'openrouter' && b.model === a.model) nghi.set(ma(b), Date.now() + 120_000); return; }
      if (a.nguon === 'gemini' && ++quaTai > 3) return;
      await new Promise((r) => setTimeout(r, 1500));
    }
    // các lỗi khác (ảnh không nhận, trả thiếu ý, quá giờ...): sang đường kế tiếp
  };

  for (const [stt, a] of thu.entries()) {
    if (daChay.has(ma(a)) || (nghi.get(ma(a)) || 0) > Date.now()) continue;
    if (a.lai) { if (!quaTaiChinh.has(a.i)) continue; await new Promise((r) => setTimeout(r, a.lai * 1000)); }
    const con = TONG_GIAY * 1000 - (Date.now() - t0);
    if (con < 50_000) break; // không đủ thời gian cho một lượt chấm nữa
    daChay.add(ma(a));
    const han = a.nguon === 'claude' ? Math.max(30_000, Math.min(con - 60_000, CLAUDE_GIAY * 1000)) : con;
    const c1 = new AbortController();
    const p1 = chay(a, AbortSignal.any([c1.signal, AbortSignal.timeout(han)])).then((kq) => ({ a, kq }));

    // Gemini/OpenRouter chưa xong sau CHO_GIAY: gọi song song đường kế tiếp (khoá khác), bài nào xong trước lấy bài đó.
    const b = a.nguon !== 'claude' && han > (CHO_GIAY + 60) * 1000
      ? thu.slice(stt + 1).find((x) => x.nguon !== 'claude' && !x.lai && !daChay.has(ma(x)) && (nghi.get(ma(x)) || 0) <= Date.now() && x.i !== a.i)
      : null;
    let hen;
    const dau = await Promise.race([p1, ...(b ? [new Promise((r) => { hen = setTimeout(() => r(null), CHO_GIAY * 1000); })] : [])]);
    let xong;
    if (dau) {
      clearTimeout(hen);
      xong = [dau];
    } else {
      daChay.add(ma(b));
      console.log(`AI chậm: ${ten(a)} chưa xong sau ${CHO_GIAY}s, gọi song song ${ten(b)}`);
      const c2 = new AbortController();
      const p2 = chay(b, AbortSignal.any([c2.signal, AbortSignal.timeout(han - CHO_GIAY * 1000)])).then((kq) => ({ a: b, kq }));
      const cho = new Map([[1, p1], [2, p2]]);
      xong = [];
      while (cho.size) {
        const [id, v] = await Promise.race([...cho].map(([id, p]) => p.then((v) => [id, v])));
        cho.delete(id);
        const ok = dung(v.a, v.kq);
        if (ok) { c1.abort(); c2.abort(); return ok; }
        xong.push(v);
      }
    }
    for (const v of xong) {
      const ok = dung(v.a, v.kq);
      if (ok) return ok;
      await ghiLoi(v.a, v.kq);
    }
  }
  const st = cuoi?.status;
  const msg = !cuoi ? 'Hôm nay AI đã chấm nhiều quá, đang tạm nghỉ. Đợi vài phút rồi bấm lại; gấp thì bấm "Tự tick Đúng theo barem".'
    : st === 'cham' ? 'AI đang đông nên chấm chậm quá. Đợi 1–2 phút rồi bấm chấm lại.'
    : st === 429 && /PerDay|per day|per-day|daily/i.test(cuoi.t) ? 'AI miễn phí đã hết lượt chấm hôm nay (khoảng 14–15 giờ có lượt mới). Tạm thời bấm "Tự tick Đúng theo barem", hoặc báo thầy Thái.'
    : st === 429 ? 'Đang có nhiều người chấm cùng lúc nên AI quá tải. Đợi 2–3 phút rồi bấm lại.'
    : st === 401 || st === 403 || st === 402 || (st === 400 && /credit balance/i.test(cuoi.t)) ? 'Tài khoản AI của web đang có vấn đề nên chưa chấm được. Tạm thời bấm "Tự tick Đúng theo barem", và báo thầy Thái.'
    : st === 'rong' ? 'AI không đọc ra được bài làm. Chụp lại rõ hơn: thẳng trang, đủ sáng, không bóng tay, rồi bấm lại.'
    : 'AI đang trục trặc. Đợi 1–2 phút rồi bấm lại; vẫn lỗi thì bấm "Tự tick Đúng theo barem" và báo thầy Thái.';
  throw Object.assign(new Error(msg), { status: 502 });
}
