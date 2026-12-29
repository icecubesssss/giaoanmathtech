import { send, readJson, method } from '../lib/http.js';
import { checkCode, setSession, clearSession } from '../lib/auth.js';

export default async function handler(req, res) {
  if (!method(req, res, ['POST', 'DELETE'])) return;
  try {
    if (req.method === 'DELETE') { clearSession(res); return send(res, 200, { ok: true }); }
    const { ma } = await readJson(req, 10_000);
    const ten = checkCode(ma);
    if (!ten) {
      await new Promise((r) => setTimeout(r, 800)); // làm chậm dò mã
      return send(res, 401, { error: 'Mã không đúng.' });
    }
    setSession(res, ten);
    send(res, 200, { ten });
  } catch (e) {
    console.error(e);
    send(res, e.status || 500, { error: e.message });
  }
}
