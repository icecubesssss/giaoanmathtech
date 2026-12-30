// Ghi / đọc bảng Google Sheets qua Apps Script (apps-script/Code.gs).
// Biến môi trường: SHEETS_WEBAPP_URL (URL /exec), SHEETS_SECRET.

async function call(payload) {
  const url = process.env.SHEETS_WEBAPP_URL, secret = process.env.SHEETS_SECRET;
  if (!url || !secret) throw Object.assign(new Error('Web chưa nối được bảng Sheets nên chưa lưu được. Chụp màn hình kết quả để giữ lại, và báo thầy Thái.'), { status: 500 });
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'text/plain;charset=utf-8' },
    body: JSON.stringify({ ...payload, secret }),
    redirect: 'follow',
    signal: AbortSignal.timeout(30_000),
  });
  const text = await res.text();
  let j;
  try { j = JSON.parse(text); } catch { throw Object.assign(new Error('Bảng Sheets đang không nhận dữ liệu. Đợi 1 phút rồi bấm "Lưu lại ngay"; vẫn lỗi thì báo thầy Thái.'), { status: 502 }); }
  if (!j.ok) console.error('Sheets từ chối:', j.error);
  if (!j.ok) throw Object.assign(new Error('Bảng Sheets không nhận bài này. Bấm "Lưu lại ngay"; vẫn lỗi thì chụp màn hình gửi thầy Thái.'), { status: 502 });
  return j;
}

const q4 = (x) => Math.round(x * 4) / 4;
const s = (x, n) => String(x ?? '').slice(0, n);
const arr = (a, n, m) => (Array.isArray(a) ? a : []).slice(0, n).map((x) => s(x, m));

// Chuẩn hoá bản ghi trình duyệt gửi lên: điểm kẹp theo barem, tổng tính lại ở máy chủ.
export function sanitize(DE, r, nguoi) {
  const diem = {}, pts = {}, loi = {};
  for (const y of DE.y) {
    const v = r?.diem?.[y.c];
    if (v != null && !isNaN(+v)) diem[y.c] = Math.max(0, Math.min(y.diem, q4(+v)));
    if (Array.isArray(r?.pts?.[y.c])) pts[y.c] = y.buoc.map((b, i) => Math.max(0, Math.min(b.d, q4(+r.pts[y.c][i] || 0))));
    if (r?.loi?.[y.c]) loi[y.c] = s(r.loi[y.c], 300);
  }
  const id = s(r?.id, 40);
  if (!/^[A-Za-z0-9-]{8,40}$/.test(id)) throw Object.assign(new Error('Bài này bị lỗi mã lưu. Bấm "Chấm bài mới" rồi nhập lại.'), { status: 400 });
  const hs = s(r?.hs, 80).trim();
  const thieu = [!hs && 'họ tên học sinh', !s(r?.lop, 60).trim() && 'lớp hoặc cơ sở', !String(nguoi || '').trim() && 'tên người chấm'].filter(Boolean);
  if (thieu.length) throw Object.assign(new Error(`Còn thiếu ${thieu.join(', ')}. Điền đủ 3 mục ở khung "Thông tin bài chấm" (đầu trang) là máy tự lưu.`), { status: 400 });
  const tong = Math.round(DE.y.reduce((a, y) => a + (diem[y.c] ?? 0), 0) * 100) / 100;
  return {
    id, de: DE.ma, hs, lop: s(r?.lop, 40).trim(), ghi: s(r?.ghi, 1000), diem, pts, loi,
    manh: arr(r?.manh, 6, 300), yeu: arr(r?.yeu, 6, 300), chung: s(r?.chung, 500),
    chon: arr(r?.chon, 40, 20), chonTen: arr(r?.chonTen, 40, 120),
    tong, du: DE.y.every((y) => diem[y.c] != null),
    luc: Number(r?.luc) || Date.now(), sua: Date.now(), nguoi,
  };
}

export function rowOf(DE, r) {
  const t = new Date(r.luc).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' });
  const loi = Object.entries(r.loi).map(([c, x]) => `${c}: ${x}`).join('\n');
  return [
    r.id, t, r.hs, r.lop, DE.ten, r.tong, r.du ? 'Đủ' : 'Chưa đủ',
    ...DE.y.map((y) => r.diem[y.c] ?? ''),
    r.manh.join('\n'), r.yeu.join('\n'), loi, r.chung, r.chonTen.join('\n'), r.ghi, r.nguoi,
    JSON.stringify(r),
  ];
}

export const upsert = (DE, r) => call({ action: 'upsert', row: rowOf(DE, r) });

export async function list() {
  const j = await call({ action: 'list' });
  return j.rows.map((x) => { try { return JSON.parse(x); } catch { return null; } }).filter(Boolean);
}
