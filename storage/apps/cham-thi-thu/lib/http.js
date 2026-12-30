// Tiện ích chung cho các hàm /api (chạy được cả trên Vercel lẫn dev.mjs ở máy).

export function send(res, status, data) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(data));
}

// Vercel tự đọc body JSON vào req.body; ở máy (dev.mjs) thì tự đọc luồng.
export async function readJson(req, limit = 4.5 * 1024 * 1024) {
  if (req.body !== undefined && req.body !== null) {
    return typeof req.body === 'string' ? JSON.parse(req.body) : req.body;
  }
  const chunks = [];
  let size = 0;
  for await (const c of req) {
    size += c.length;
    if (size > limit) throw Object.assign(new Error('Ảnh gửi lên quá nặng. Bớt số trang, hoặc chụp lại gần hơn cho gọn trang giấy.'), { status: 413 });
    chunks.push(c);
  }
  const text = Buffer.concat(chunks).toString('utf8');
  return text ? JSON.parse(text) : {};
}

export function method(req, res, allowed) {
  if (allowed.includes(req.method)) return true;
  res.setHeader('Allow', allowed.join(', '));
  send(res, 405, { error: 'Sai phương thức.' });
  return false;
}
