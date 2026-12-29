// Chấm thử ở máy, không qua web: node --env-file=.env.local thu-cham.mjs anh1.jpg anh2.jpg ...
// In điểm từng ý, tổng, thời gian và số token (để ước chi phí).
import fs from 'node:fs';
import DE from './lib/de-lan-1.js';
import { cham } from './lib/gemini.js';

const files = process.argv.slice(2);
if (!files.length) { console.error('Cần đường dẫn ảnh.'); process.exit(1); }
const images = files.map((f) => fs.readFileSync(f).toString('base64'));
const t0 = Date.now();
const r = await cham(DE, images);
const giay = Math.round((Date.now() - t0) / 1000);
let tong = 0;
for (const y of DE.y) {
  const it = r.y.find((x) => x.c === y.c);
  const d = it.buoc.reduce((a, b) => a + b, 0);
  tong += d;
  console.log(`${y.c.padEnd(6)} ${String(d).padStart(4)}/${y.diem}  ${it.khong ? '(không thấy bài)' : `trang ${it.trang} ${JSON.stringify(it.vung)}`}  ${it.loi}`);
}
console.log(`TỔNG ${tong}/10 · ${giay}s · model ${r.model} · khoá #${r.khoa}`);
console.log('Điểm mạnh:', r.diem_manh.join(' | '));
console.log('Điểm yếu:', r.diem_yeu.join(' | '));
console.log('Nhận xét:', r.chung);
console.log('Token:', JSON.stringify(r.usage));
