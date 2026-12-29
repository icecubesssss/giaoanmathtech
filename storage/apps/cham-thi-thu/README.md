# Chấm thi thử vào 10 (Gemini)

Web chấm bài cho TVTS: tải ảnh bài làm → Gemini chấm theo barem trên ma trận → TVTS soát, tick → Lưu (ghi thẳng vào Google Sheets).

- `public/` giao diện Cô Cherry (dùng lại từ artifact) + dữ liệu đề Lần 1, kho bài luyện lại.
- `api/login.js` đăng nhập bằng mã riêng từng TVTS · `api/cham.js` gọi Gemini (lời dặn dựng ở máy chủ, trình duyệt chỉ gửi ảnh) · `api/ket-qua.js` đọc/ghi bảng.
- `apps-script/Code.gs` cổng ghi bảng Sheets (dán vào Apps Script của bảng).
- Ảnh bài làm không lưu ở đâu. Không có cơ sở dữ liệu riêng: bảng Sheets là nơi lưu.

## Cài lần đầu
1. **Khoá Gemini**: aistudio.google.com/apikey → Create API key → chọn *Create API key in new project*. Muốn nhiều khoá thì mỗi khoá một dự án mới (hạn mức tính theo dự án). Dán vào `GEMINI_API_KEY` trong `.env.local`, cách nhau dấu phẩy; hết hạn mức khoá này web tự chuyển khoá sau. Soát: `node --env-file=.env.local kiem-khoa.mjs`.
2. **Bảng Sheets**: mở bảng "Kết quả chấm thi thử vào 10 – Lần 1" → Tiện ích mở rộng → Apps Script → dán `apps-script/Code.gs`
   → ⚙ Cài đặt dự án → Thuộc tính tập lệnh → thêm `SECRET` = giá trị `SHEETS_SECRET` trong `.env.local`
   → Triển khai → Tùy chọn triển khai mới → Ứng dụng web, Thực thi: Tôi, Truy cập: Bất kỳ ai → chép URL `/exec` vào `SHEETS_WEBAPP_URL`.
3. **Chạy thử ở máy**: `npm run dev` → http://localhost:3000, đăng nhập bằng mã trong `TVTS_CODES`.
4. **Đưa lên Vercel**: `npx vercel login` (một lần) → `sh day-len-vercel.sh`.

## Thêm / bỏ TVTS
Sửa `TVTS_CODES` trong `.env.local` (mỗi người `Tên:mã`, mã ≥ 8 ký tự) rồi chạy lại `sh day-len-vercel.sh`. Bỏ ai khỏi danh sách là phiên của người đó hết hiệu lực ngay.
