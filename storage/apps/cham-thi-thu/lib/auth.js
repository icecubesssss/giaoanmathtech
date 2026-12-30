// Đăng nhập bằng mã riêng của từng TVTS.
// Biến môi trường:
//   TVTS_CODES     = "Tên người 1:mã1,Tên người 2:mã2"   (mã ≥ 8 ký tự, mỗi người một mã)
//   SESSION_SECRET = chuỗi ngẫu nhiên dài (ký phiên đăng nhập)
//   MO_CUA=1       = BỎ mã: ai có link cũng chấm được, người chấm tự ghi tên (gửi qua header X-Nguoi-Cham).
//                    Xoá biến này (hoặc để 0) là bật lại mã cũ.
import crypto from 'node:crypto';

const COOKIE = 'cham_phien';
const DAYS = 30;

function secret() {
  const s = process.env.SESSION_SECRET || '';
  if (s.length < 32) throw new Error('Thiếu SESSION_SECRET (cần ≥ 32 ký tự).');
  return s;
}

function codes() {
  return (process.env.TVTS_CODES || '')
    .split(',')
    .map((x) => x.trim())
    .filter(Boolean)
    .map((x) => {
      const i = x.lastIndexOf(':');
      return { ten: x.slice(0, i).trim(), ma: x.slice(i + 1).trim() };
    })
    .filter((x) => x.ten && x.ma.length >= 8);
}

const sign = (s) => crypto.createHmac('sha256', secret()).update(s).digest('base64url');

function safeEq(a, b) {
  const x = Buffer.from(a), y = Buffer.from(b);
  return x.length === y.length && crypto.timingSafeEqual(x, y);
}

// Trả về tên người nếu mã đúng, ngược lại null.
export function checkCode(ma) {
  ma = String(ma || '').trim();
  let hit = null;
  for (const c of codes()) if (safeEq(c.ma, ma)) hit = c.ten;
  return hit;
}

export function setSession(res, ten) {
  const exp = Date.now() + DAYS * 864e5;
  const body = Buffer.from(JSON.stringify({ ten, exp })).toString('base64url');
  const val = `${body}.${sign(body)}`;
  const secure = process.env.VERCEL ? '; Secure' : '';
  res.setHeader('Set-Cookie', `${COOKIE}=${val}; HttpOnly; SameSite=Lax; Path=/; Max-Age=${DAYS * 86400}${secure}`);
}

export function clearSession(res) {
  res.setHeader('Set-Cookie', `${COOKIE}=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0`);
}

export const moCua = () => /^(1|true|co)$/i.test(String(process.env.MO_CUA || '').trim());

// Chế độ mở: chỉ nhận lời gọi từ chính trang web (chặn trang khác lấy lượt AI), tên người chấm tự khai.
function khach(req) {
  const goc = req.headers.origin || req.headers.referer || '';
  const host = req.headers['x-forwarded-host'] || req.headers.host || '';
  if (req.method !== 'GET' && goc) { try { if (new URL(goc).host !== host) return null; } catch { return null; } }
  let ten = '';
  try { ten = decodeURIComponent(String(req.headers['x-nguoi-cham'] || '')); } catch {}
  ten = ten.replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 40);
  return ten || 'TVTS';
}

// Người đang đăng nhập, hoặc null. Mã bị gỡ khỏi TVTS_CODES thì phiên cũng hết hiệu lực.
export function whoami(req) {
  if (moCua()) return khach(req);
  const raw = (req.headers.cookie || '').split(/;\s*/).find((x) => x.startsWith(COOKIE + '='));
  if (!raw) return null;
  const [body, sig] = raw.slice(COOKIE.length + 1).split('.');
  if (!body || !sig || !safeEq(sign(body), sig)) return null;
  try {
    const { ten, exp } = JSON.parse(Buffer.from(body, 'base64url').toString('utf8'));
    if (!(exp > Date.now())) return null;
    if (!codes().some((c) => c.ten === ten)) return null;
    return ten;
  } catch {
    return null;
  }
}
