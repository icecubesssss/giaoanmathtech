// Gọi Gemini chấm một bài. Lời dặn (prompt) dựng ở máy chủ từ đề + barem,
// trình duyệt chỉ gửi ảnh: không ai dùng được khoá API để hỏi việc khác.
// Biến môi trường: GEMINI_API_KEY (bắt buộc), GEMINI_MODEL (tuỳ chọn).

const MODEL = () => process.env.GEMINI_MODEL || 'gemini-2.5-flash';

export function prompt(DE, soTrang) {
  return `Bạn là giám khảo chấm bài thi thử vào lớp 10 môn Toán (chuẩn Sở GD&ĐT Hà Nội, 120 phút, thang 10 điểm).
Có ${soTrang} ảnh bài làm viết tay của MỘT học sinh: ảnh thứ k là "trang k". Học sinh có thể làm các câu KHÔNG theo thứ tự đề; một câu có thể ở trang bất kỳ hoặc vắt sang trang sau. Hãy dò toàn bộ các trang để tìm đúng phần bài làm của từng ý.

ĐỀ (LaTeX):
${DE.bai.map((b) => `=== ${b.label}\n${b.de}`).join('\n\n')}

MA TRẬN VÀ BAREM — mỗi ý gồm các bước đánh số từ 0, kèm điểm tối đa của bước và lời giải mẫu:
${DE.y.map((y) => `[${y.c}] tối đa ${y.diem}đ — ${y.nd}\n` + y.buoc.map((b, i) => `  bước ${i}: tối đa ${b.d}đ — ${b.t}`).join('\n')).join('\n')}

CÁCH CHẤM:
- Với mỗi ý, cho điểm từng bước ("buoc": mảng điểm, đúng số bước của ý, mỗi số là bội của 0,25 và không vượt điểm tối đa của bước). Bước nhiều điểm được cho một phần nếu học sinh làm đúng một phần (vd lập đúng hệ nhưng giải sai).
- Cách giải khác mà đúng vẫn cho đủ điểm. Sai ở một chỗ thì phần suy ra từ kết quả sai không được tính.
- Thiếu điều kiện, đơn vị, đối chiếu điều kiện, kết luận: trừ 0,25 ở bước đó.
- Bài hình: không vẽ hình thì không chấm IV.2; vẽ hình sai thì bước "Vẽ hình" được 0.
- Chỉ chấm những gì thật sự đọc được trên ảnh; chữ không đọc được thì coi như không có, không đoán.
- Không tìm thấy bài làm của ý: "khong":true, "buoc" toàn 0.
- "trang": số trang chứa phần lớn bài làm ý đó; "vung":[tren,duoi] là vị trí theo % chiều cao trang (0 mép trên, 100 mép dưới), lấy rộng ra một chút.
- "loi": lỗi sai cụ thể, nói với học sinh, tối đa 25 từ (vd "Thiếu điều kiện x ≠ 1 khi kết luận"); "" nếu không sai.
- "diem_manh", "diem_yeu": mỗi mảng 1–4 câu ngắn theo dạng toán, kỹ năng; không nhắc lại điểm số.
- "chung": một câu nhận xét chung, giọng cô giáo động viên.

Trả về JSON đủ mọi mã ý: ${DE.y.map((y) => y.c).join(', ')}.`;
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
          buoc: { type: 'ARRAY', items: { type: 'NUMBER' } },
          khong: { type: 'BOOLEAN' },
          trang: { type: 'INTEGER' },
          vung: { type: 'ARRAY', items: { type: 'NUMBER' } },
          loi: { type: 'STRING' },
        },
        required: ['c', 'buoc', 'khong', 'trang', 'vung', 'loi'],
      },
    },
    diem_manh: { type: 'ARRAY', items: { type: 'STRING' } },
    diem_yeu: { type: 'ARRAY', items: { type: 'STRING' } },
    chung: { type: 'STRING' },
  },
  required: ['y', 'diem_manh', 'diem_yeu', 'chung'],
};

const q4 = (x) => Math.round(x * 4) / 4;
const str = (x, n) => String(x ?? '').slice(0, n);

// Kẹp mọi số về đúng barem: AI có trả lệch cũng không vượt điểm tối đa.
export function clean(DE, r, soTrang) {
  const out = { y: [], diem_manh: [], diem_yeu: [], chung: str(r?.chung, 300) };
  for (const y of DE.y) {
    const it = (r?.y || []).find((x) => String(x?.c).trim() === y.c) || { khong: true };
    const khong = !!it.khong;
    const buoc = y.buoc.map((s, i) => {
      const v = parseFloat(String(it.buoc?.[i] ?? 0).replace(',', '.'));
      return khong || isNaN(v) ? 0 : Math.max(0, Math.min(s.d, q4(v)));
    });
    const trang = Number.isInteger(+it.trang) && +it.trang >= 1 && +it.trang <= soTrang ? +it.trang : null;
    let vung = Array.isArray(it.vung) ? it.vung.map(Number).slice(0, 2) : null;
    if (!vung || vung.length < 2 || !(vung[0] >= 0 && vung[1] > vung[0] && vung[1] <= 100)) vung = null;
    out.y.push({ c: y.c, buoc, khong, trang, vung, loi: str(it.loi, 200) });
  }
  out.diem_manh = (r?.diem_manh || []).map((x) => str(x, 200)).slice(0, 4);
  out.diem_yeu = (r?.diem_yeu || []).map((x) => str(x, 200)).slice(0, 4);
  return out;
}

export async function cham(DE, images) {
  const key = process.env.GEMINI_API_KEY;
  if (!key) throw Object.assign(new Error('Máy chủ chưa có GEMINI_API_KEY.'), { status: 500 });
  const body = {
    contents: [{
      role: 'user',
      parts: [
        { text: prompt(DE, images.length) },
        ...images.flatMap((data, i) => [{ text: `Trang ${i + 1}:` }, { inlineData: { mimeType: 'image/jpeg', data } }]),
      ],
    }],
    generationConfig: { responseMimeType: 'application/json', responseSchema: SCHEMA, temperature: 0.2 },
  };
  const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(MODEL())}:generateContent`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(170_000),
  });
  if (!res.ok) {
    const t = await res.text();
    console.error('Gemini lỗi', res.status, t.slice(0, 500));
    const msg = res.status === 429 ? 'Gemini đang quá tải hoặc hết hạn mức, thử lại sau ít phút.'
      : res.status === 400 ? 'Gemini không nhận yêu cầu (ảnh lỗi hoặc tên mô hình sai).'
      : res.status === 403 ? 'Khoá Gemini không hợp lệ hoặc chưa bật.'
      : 'Gemini đang lỗi, thử lại sau.';
    throw Object.assign(new Error(msg), { status: 502 });
  }
  const data = await res.json();
  const cand = data.candidates?.[0];
  const text = (cand?.content?.parts || []).filter((p) => !p.thought && p.text).map((p) => p.text).join('');
  if (!text) {
    const why = cand?.finishReason || data.promptFeedback?.blockReason || 'không rõ';
    throw Object.assign(new Error(`Gemini không trả kết quả (${why}).`), { status: 502 });
  }
  let r;
  try { r = JSON.parse(text); } catch { throw Object.assign(new Error('Gemini trả kết quả không đọc được, thử lại.'), { status: 502 }); }
  return { ...clean(DE, r, images.length), model: MODEL(), usage: data.usageMetadata || null };
}
