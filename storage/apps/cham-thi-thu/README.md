# Chấm thi thử vào 10 (Claude + Gemini)

Web chấm bài cho TVTS: tải ảnh bài làm → AI (Claude, dự phòng Gemini) chấm theo barem trên ma trận → TVTS soát, tick → Lưu (ghi thẳng vào Google Sheets).

- `public/` giao diện Cô Cherry (dùng lại từ artifact) + dữ liệu đề Lần 1, kho bài luyện lại.
- `api/login.js` đăng nhập bằng mã riêng từng TVTS · `api/cham.js` gọi Gemini (lời dặn dựng ở máy chủ, trình duyệt chỉ gửi ảnh) · `api/ket-qua.js` đọc/ghi bảng.
- `apps-script/Code.gs` cổng ghi bảng Sheets (dán vào Apps Script của bảng).
- Ảnh bài làm không lưu ở đâu. Không có cơ sở dữ liệu riêng: bảng Sheets là nơi lưu.

## Cài lần đầu
1. **Khoá Claude (chấm chính, trả phí)**: platform.claude.com → đăng nhập → Billing nạp tiền (tối thiểu 5 USD) → API keys → Create key, dán vào `ANTHROPIC_API_KEY`. Mô hình `CLAUDE_MODEL` mặc định `claude-opus-5-5` (≈0,26 USD/bài; `claude-sonnet-5-5` ≈0,13; `claude-haiku-5-5` ≈0,01). Gói Claude Pro không kèm API. Hết tiền thì web tự chuyển sang Gemini.
   **Khoá Gemini (miễn phí, dự phòng)**: aistudio.google.com/apikey → Create API key → chọn *Create API key in new project*. Muốn nhiều khoá thì mỗi khoá một dự án mới (hạn mức tính theo dự án). Dán vào `GEMINI_API_KEY` trong `.env.local`, cách nhau dấu phẩy; hết hạn mức khoá này web tự chuyển khoá sau. Soát: `node --env-file=.env.local kiem-khoa.mjs`.
   **OpenRouter (dự phòng)**: openrouter.ai/keys → Create key, dán vào `OPENROUTER_API_KEY_1`, `_2` (mỗi khoá một tài khoản). Bắt buộc bật mô hình free ở openrouter.ai/settings/privacy. Thứ tự thử: Claude → Gemini Flash → OpenRouter → Gemini Lite. Mô hình free của OpenRouter dùng chung kho với mọi người nên hay nghẽn (429 "rate-limited upstream", 503 từ nhà cung cấp): coi là lưới phụ, không trông vào.
2. **Bảng Sheets**: mở bảng "Kết quả chấm thi thử vào 10 – Lần 1" → Tiện ích mở rộng → Apps Script → dán `apps-script/Code.gs`
   → ⚙ Cài đặt dự án → Thuộc tính tập lệnh → thêm `SECRET` = giá trị `SHEETS_SECRET` trong `.env.local`
   → Triển khai → Tùy chọn triển khai mới → Ứng dụng web, Thực thi: Tôi, Truy cập: Bất kỳ ai → chép URL `/exec` vào `SHEETS_WEBAPP_URL`.
3. **Chạy thử ở máy**: `npm run dev` → http://localhost:3000, đăng nhập bằng mã trong `TVTS_CODES`.
4. **Đưa lên Vercel**: `npx vercel login` (một lần) → `sh day-len-vercel.sh`.

## Thêm / bỏ TVTS
Sửa `TVTS_CODES` trong `.env.local` (mỗi người `Tên:mã`, mã ≥ 8 ký tự) rồi chạy lại `sh day-len-vercel.sh`. Bỏ ai khỏi danh sách là phiên của người đó hết hiệu lực ngay.
