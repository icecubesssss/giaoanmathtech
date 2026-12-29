// Chạy thử ở máy: npm run dev  (đọc .env.local) → http://localhost:3000
import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';

const root = path.dirname(new URL(import.meta.url).pathname);
const types = { '.html': 'text/html; charset=utf-8', '.json': 'application/json', '.png': 'image/png', '.js': 'text/javascript' };
const port = +process.env.PORT || 3000;

http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  try {
    if (url.pathname.startsWith('/api/')) {
      const name = url.pathname.slice(5).replace(/[^a-z-]/g, '');
      const mod = await import(path.join(root, 'api', name + '.js'));
      return await mod.default(req, res);
    }
    let p = path.normalize(decodeURIComponent(url.pathname)).replace(/^(\.\.[/\\])+/, '');
    if (p.endsWith('/')) p += 'index.html';
    const file = path.join(root, 'public', p);
    if (!file.startsWith(path.join(root, 'public'))) throw new Error('bad path');
    const buf = await fs.readFile(file);
    res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' });
    res.end(buf);
  } catch (e) {
    if (!res.headersSent) { res.writeHead(404); res.end('Không có'); }
  }
}).listen(port, () => console.log(`Chạy ở http://localhost:${port}`));
