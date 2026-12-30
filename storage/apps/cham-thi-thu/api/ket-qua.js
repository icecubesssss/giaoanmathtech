import { send, readJson, method } from '../lib/http.js';
import { whoami, moCua } from '../lib/auth.js';
import { sanitize, upsert, list } from '../lib/sheet.js';
import DE from '../lib/de-lan-1.js';

export default async function handler(req, res) {
  if (!method(req, res, ['GET', 'POST'])) return;
  try {
    const ten = whoami(req);
    if (!ten) return send(res, 401, { error: 'Chưa đăng nhập.' });
    if (req.method === 'GET') {
      const rows = (await list()).filter((r) => r.de === DE.ma).sort((a, b) => b.luc - a.luc);
      return send(res, 200, { rows });
    }
    const khai = (() => { try { return decodeURIComponent(String(req.headers['x-nguoi-cham'] || '')).trim(); } catch { return ''; } })();
    const r = sanitize(DE, await readJson(req, 200_000), moCua() ? (khai ? ten : '') : ten);
    await upsert(DE, r);
    send(res, 200, { ok: true, rec: r });
  } catch (e) {
    console.error(e);
    send(res, e.status || 500, { error: e.status ? e.message : 'Bảng Sheets trả lời chậm nên chưa lưu được. Đợi 1 phút rồi bấm "Lưu lại ngay".' });
  }
}
