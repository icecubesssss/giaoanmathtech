import { send, method } from '../lib/http.js';
import { whoami, moCua } from '../lib/auth.js';

export default function handler(req, res) {
  if (!method(req, res, ['GET'])) return;
  try {
    const ten = whoami(req);
    if (!ten) return send(res, 401, { error: 'Chưa đăng nhập.' });
    send(res, 200, { ten, mo: moCua() });
  } catch (e) {
    console.error(e);
    send(res, 500, { error: e.message });
  }
}
