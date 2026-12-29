// Gọi Gemini chấm một bài. Lời dặn (prompt) dựng ở máy chủ từ đề + barem,
// trình duyệt chỉ gửi ảnh: không ai dùng được khoá API để hỏi việc khác.
// Biến môi trường:
//   GEMINI_API_KEY  một hoặc nhiều khoá, cách nhau dấu phẩy. Hết hạn mức khoá này thì tự chuyển khoá sau.
//                   Hạn mức tính theo DỰ ÁN Google Cloud: mỗi khoá phải ở một dự án riêng mới cộng dồn được.
//   GEMINI_MODEL    một hoặc nhiều mô hình, cách nhau dấu phẩy, ưu tiên từ trái sang.
//                   Hết mọi khoá ở mô hình đầu thì xuống mô hình sau (thường là bản Lite).

const ds = (v) => String(v || '').split(/[\s,]+/).filter(Boolean);
const KEYS = () => ds(process.env.GEMINI_API_KEY);
const MODELS = () => { const m = ds(process.env.GEMINI_MODEL); return m.length ? m : ['gemini-flash-latest', 'gemini-flash-lite-latest']; };

// Khoá nào vừa hết hạn mức thì cho "nghỉ" tới khi được dùng lại (nhớ trong lúc máy chủ còn ấm).
const nghi = new Map(); // `${model}|${i}` -> mốc thời gian (ms)
let luot = 0;
const hetNgay = () => { // hạn mức ngày của Gemini làm mới lúc 0 giờ giờ Thái Bình Dương (≈ 14–15 giờ VN)
  const now = new Date();
  const pt = new Date(now.toLocaleString('en-US', { timeZone: 'America/Los_Angeles' }));
  const next = new Date(pt); next.setHours(24, 5, 0, 0);
  return now.getTime() + (next - pt);
};

function moTaY(y) {
  const L = [`[${y.c}] tối đa ${y.diem}đ (${y.muc}) — ${y.nd}`];
  L.push('  Barem theo đáp án:');
  y.buoc.forEach((b, i) => L.push(`    bước ${i}: tối đa ${b.d}đ — ${b.t}`));
  if (y.tp?.length) {
    L.push('  Mốc điểm thành phần (cho điểm từng phần trong một bước):');
    y.tp.forEach(([b, d, t]) => L.push(`    bước ${b}, ${d}đ: ${t}`));
  }
  if (y.cach?.length) {
    L.push('  Cách giải khác được chấp nhận (ví dụ, không phải duy nhất):');
    y.cach.forEach((t) => L.push(`    - ${t}`));
  }
  if (y.sai?.length) {
    L.push('  Lỗi hay gặp và cách cho điểm:');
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
  const p = `Bạn là giám khảo chấm bài thi thử vào lớp 10 môn Toán (chuẩn Sở GD&ĐT Hà Nội, 120 phút, thang 10 điểm). Bài tự luận: học sinh có nhiều con đường, nhiều cách lập luận; chấm theo ý toán học, không chấm cứng theo câu chữ đáp án.
Bài làm viết tay của MỘT học sinh gồm nhiều ảnh: ảnh thứ k là "trang k". Học sinh có thể làm các câu KHÔNG theo thứ tự đề; một câu có thể ở trang bất kỳ hoặc vắt sang trang sau. Hãy dò toàn bộ các trang để tìm đúng phần bài làm của từng ý.

ĐỀ (LaTeX):
${DE.bai.map((b) => `=== ${b.label}\n${b.de}`).join('\n\n')}

NGUYÊN TẮC CHẤM CHUNG:
${(DE.nguyen_tac || []).map((t, i) => `${i + 1}. ${t}`).join('\n')}

BAREM TỪNG Ý (mỗi ý gồm các bước đánh số từ 0):
${DE.y.map(moTaY).join('\n\n')}

CÁCH LÀM VÀ CÁCH TRẢ LỜI:
- Với mỗi ý: đọc kĩ bài làm, xác định học sinh đi theo cách nào (đáp án, một cách khác trong danh sách, hay cách riêng), kiểm tra từng bước lập luận có đúng toán học không, rồi mới cho điểm.
- "buoc": mảng điểm, đúng số bước của ý; mỗi số là bội của 0,25 và không vượt điểm tối đa của bước. Học sinh làm theo cách khác thì cộng điểm theo các mốc tương đương rồi đặt vào bước tương ứng.
- "cach": tên ngắn cách học sinh dùng (vd "đáp án", "đường trung bình", "Cô-si 3 số", "lập luận số học"); "" nếu không làm.
- Không tìm thấy bài làm của ý: "khong":true, "buoc" toàn 0.
- "trang": số trang chứa phần lớn bài làm ý đó; "vung":[tren,duoi] là vị trí theo % chiều cao trang (0 mép trên, 100 mép dưới), lấy rộng ra một chút.
- "loi": lỗi sai cụ thể làm mất điểm, nói với học sinh, tối đa 25 từ (vd "Thiếu điều kiện x ≠ 1 khi kết luận"); "" nếu không mất điểm.
- "nghi": true nếu cần thầy cô xem lại (theo nguyên tắc gắn cờ), kèm "ly_do" ngắn (tối đa 20 từ); ngược lại false và "".
- "diem_manh", "diem_yeu": mỗi mảng 1–4 câu ngắn theo dạng toán, kĩ năng; không nhắc lại điểm số.
- "chung": một câu nhận xét chung, giọng cô giáo động viên.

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
          buoc: { type: 'ARRAY', items: { type: 'NUMBER' } },
          khong: { type: 'BOOLEAN' },
          trang: { type: 'INTEGER' },
          vung: { type: 'ARRAY', items: { type: 'NUMBER' } },
          loi: { type: 'STRING' },
          cach: { type: 'STRING' },
          nghi: { type: 'BOOLEAN' },
          ly_do: { type: 'STRING' },
        },
        required: ['c', 'buoc', 'khong', 'trang', 'vung', 'loi', 'cach', 'nghi', 'ly_do'],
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
    out.y.push({ c: y.c, buoc, khong, trang, vung, loi: str(it.loi, 200), cach: str(it.cach, 80), nghi: !!it.nghi, ly_do: str(it.ly_do, 200) });
  }
  out.diem_manh = (r?.diem_manh || []).map((x) => str(x, 200)).slice(0, 4);
  out.diem_yeu = (r?.diem_yeu || []).map((x) => str(x, 200)).slice(0, 4);
  return out;
}

export async function cham(DE, images) {
  const keys = KEYS();
  if (!keys.length) throw Object.assign(new Error('Máy chủ chưa có GEMINI_API_KEY.'), { status: 500 });
  const body = JSON.stringify({
    systemInstruction: { parts: [{ text: prompt(DE) }] },
    contents: [{
      role: 'user',
      parts: [
        { text: `Có ${images.length} ảnh bài làm, theo thứ tự trang 1 đến trang ${images.length}.` },
        ...images.flatMap((data, i) => [{ text: `Trang ${i + 1}:` }, { inlineData: { mimeType: 'image/jpeg', data } }]),
      ],
    }],
    generationConfig: { responseMimeType: 'application/json', responseSchema: SCHEMA, temperature: 0.2 },
  });

  // Thứ tự thử: mô hình ưu tiên trước; trong một mô hình thì xoay vòng khoá để chia đều hạn mức.
  const start = luot++ % keys.length;
  const thu = [];
  for (const model of MODELS()) for (let j = 0; j < keys.length; j++) thu.push({ model, i: (start + j) % keys.length });

  const t0 = Date.now();
  let cuoi = null; // lỗi cuối cùng, để báo khi mọi đường đều hỏng
  let quaTai = 0;
  for (const { model, i } of thu) {
    const k = `${model}|${i}`;
    if ((nghi.get(k) || 0) > Date.now()) continue;
    const con = 170_000 - (Date.now() - t0);
    if (con < 60_000) break; // không đủ thời gian cho một lượt chấm nữa
    let res;
    try {
      res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'x-goog-api-key': keys[i] },
        body,
        signal: AbortSignal.timeout(con),
      });
    } catch (e) {
      if (e.name === 'TimeoutError') throw Object.assign(new Error('Gemini chấm quá lâu, thử lại với ít trang hơn.'), { status: 504 });
      cuoi = { status: 0 }; continue;
    }
    if (res.ok) {
      const data = await res.json();
      const cand = data.candidates?.[0];
      const text = (cand?.content?.parts || []).filter((p) => !p.thought && p.text).map((p) => p.text).join('');
      if (!text) {
        const why = cand?.finishReason || data.promptFeedback?.blockReason || 'không rõ';
        throw Object.assign(new Error(`Gemini không trả kết quả (${why}).`), { status: 502 });
      }
      let r;
      try { r = JSON.parse(text); } catch { throw Object.assign(new Error('Gemini trả kết quả không đọc được, thử lại.'), { status: 502 }); }
      return { ...clean(DE, r, images.length), model, khoa: i + 1, usage: data.usageMetadata || null };
    }
    const t = await res.text();
    console.error(`Gemini lỗi: khoá #${i + 1}, ${model}, ${res.status}`, t.slice(0, 300));
    cuoi = { status: res.status, t };
    if (res.status === 429) {
      // Hết hạn mức ngày thì nghỉ tới ngày mới; chỉ quá nhịp/phút thì nghỉ theo gợi ý của Google (mặc định 60 giây).
      const ngay = /PerDay|per day|daily/i.test(t);
      const giay = +(t.match(/"retryDelay":\s*"(\d+)/) || [])[1] || 60;
      nghi.set(k, ngay ? hetNgay() : Date.now() + giay * 1000);
    } else if (res.status === 400 && /API key|API_KEY/i.test(t) || res.status === 401 || res.status === 403) {
      for (const m of MODELS()) nghi.set(`${m}|${i}`, Date.now() + 3600_000); // khoá hỏng: bỏ qua 1 giờ
    } else if (res.status === 404) {
      for (let j = 0; j < keys.length; j++) nghi.set(`${model}|${j}`, Date.now() + 3600_000); // tên mô hình sai
    } else if (res.status >= 500) {
      if (++quaTai > 2) break; // Google đang quá tải chung, đổi khoá cũng vô ích
      await new Promise((r) => setTimeout(r, 2000));
    } else {
      throw Object.assign(new Error('Gemini không nhận yêu cầu (ảnh lỗi hoặc quá lớn).'), { status: 502 });
    }
  }
  const st = cuoi?.status;
  const msg = !cuoi ? 'Mọi khoá Gemini đều đang hết hạn mức, thử lại sau (hạn mức ngày làm mới khoảng 14–15 giờ).'
    : st === 429 && /PerDay|per day|daily/i.test(cuoi.t) ? 'Mọi khoá Gemini đã hết lượt hôm nay, hạn mức làm mới khoảng 14–15 giờ.'
    : st === 429 ? 'Mọi khoá Gemini đều đang hết hạn mức, thử lại sau ít phút.'
    : st === 401 || st === 403 || st === 400 ? 'Khoá Gemini không hợp lệ hoặc chưa bật.'
    : st === 404 ? 'Tên mô hình Gemini không đúng (GEMINI_MODEL).'
    : 'Gemini đang lỗi, thử lại sau.';
  throw Object.assign(new Error(msg), { status: 502 });
}
