import { send, readJson, method } from '../lib/http.js';
import { whoami } from '../lib/auth.js';
import { cham } from '../lib/gemini.js';
import DE from '../lib/de-lan-1.js';

export default async function handler(req, res) {
  if (!method(req, res, ['POST'])) return;
  try {
    const ten = whoami(req);
    if (!ten) return send(res, 401, { error: 'Chưa đăng nhập.' });
    const { images } = await readJson(req);
    if (!Array.isArray(images) || !images.length || images.length > 10) return send(res, 400, { error: 'Cần từ 1 đến 10 ảnh bài làm. Thêm ảnh rồi bấm lại.' });
    if (images.some((x) => typeof x !== 'string' || !/^[A-Za-z0-9+/=]+$/.test(x.slice(0, 200)))) return send(res, 400, { error: 'Có ảnh bị hỏng khi gửi lên. Bỏ ảnh đó, chụp lại rồi bấm lại.' });
    const t0 = Date.now();
    const r = await cham(DE, images);
    console.log(JSON.stringify({ su_kien: 'cham', nguoi: ten, trang: images.length, giay: Math.round((Date.now() - t0) / 1000), usage: r.usage }));
    send(res, 200, r);
  } catch (e) {
    console.error(e);
    send(res, e.status || 500, { error: e.status ? e.message : 'Máy chủ gặp sự cố khi chấm. Đợi 1 phút rồi bấm lại; vẫn lỗi thì chụp màn hình gửi thầy Thái.' });
  }
}
