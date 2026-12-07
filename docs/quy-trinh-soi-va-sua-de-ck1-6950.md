# Quy trình soi & sửa bộ đề CK1 Toán 5 và Toán 9 (chuẩn CV 6950)

> **Nguyên tắc phiên:** Tuân thủ luật `MỘT CUỘC TRÒ CHUYỆN = MỘT PHIẾU`. Mỗi phiên Gemini chỉ nhận **01 đề** (kèm file ma trận–đáp án tương ứng nếu cần đối chiếu), làm sạch hoàn toàn theo 4 bước dưới đây rồi mới chốt.
> **Phiếu mẫu đã sửa (Lớp 5):** [de-on-tap-cuoi-ki-1-so-1.json](../inputs/seeds/lop-5/de-cuoi-ki-1/de-on-tap-cuoi-ki-1-so-1.json).

---

## Bước 1 — Soi và sửa lỗi khoảng trắng / ngắt trang (`Phieu-HS.pdf`)

1. **Render PDF hiện tại ra PNG** để nhìn bằng mắt (không đoán từ JSON):
   ```bash
   mkdir -p /tmp/soi_de && pdftoppm -png -r 80 "outputs/<lop>/<thu-muc>/<slug>/<TenFile>-Phieu-HS.pdf" /tmp/soi_de/p
   ```
2. **Kiểm tra từng trang PNG & log `print_gate`:**
   - **Với Lớp 5** (`inputs/seeds/lop-5/de-cuoi-ki-1/de-*.json`):
     - Xoá các `{"type": "para", "text": "\\newpage"}` cứng gây mảng trắng lớn ở đáy trang 1, trang 2, trang 3.
     - **Tách Phần I thành 3 tiểu mục rõ ràng** (dùng thanh màu nhẹ `\colorbox{brand!10}{...}` **giữ nguyên cỡ chữ 12pt chuẩn, không dùng `\small`** để HS dễ đọc; vừa đúng tỉ lệ **40% Trắc nghiệm khách quan — 60% Tự luận** của CV 6950, vừa tách bạch không lẫn lộn):
       - `1. Trắc nghiệm nhiều lựa chọn (2,5 điểm). Khoanh vào chữ cái đặt trước câu trả lời đúng.` (`Câu 1–5`)
       - `2. Điền khuyết (1,0 điểm). Viết số hoặc đáp án thích hợp vào chỗ chấm.` (`Câu 6–7`)
       - `3. Trắc nghiệm Đúng – Sai (0,5 điểm). Đúng ghi Đ, sai ghi S vào ô trống.` (`Câu 8`)
       - Đồng thời cập nhật lại số câu tương ứng trong file `ma-tran-va-dap-an-*.json`.
     - **Bố cục câu 2 ý & cỡ chữ:**
       - Câu điền khuyết 2 ý ngắn (`Câu 7` đổi đơn vị) và bài tính 2 ý ngắn (`Bài 2`) đặt **1 dòng 2 cột** (`p{7.9cm}p{7.9cm}`) cho gọn thoáng; các câu có lời văn dài (`Câu 8` Đúng–Sai, `Bài 3` giải toán) giữ **2 dòng riêng biệt** giãn cách thoáng (`\\[6pt]`).
     - **Cỡ chữ to, thoáng cho HS tiểu học (`13pt`):** Thêm `"trinh_bay": "thoang"` vào đầu file JSON đề Lớp 5 (template tự nâng cỡ chữ từ `12pt` lên `13pt/16pt`) và **không dùng `\small`** trên 3 thanh tiêu đề tiểu mục `\colorbox{brand!10}`.
     - **Bố cục 4 trang (2 tờ A4 in 2 mặt) không khoảng trắng thừa (Lớp 5):**
       - Trang 1: Khung Điểm (`\rule{0pt}{1.4cm}`) + `PHẦN I` tiểu mục `1. Trắc nghiệm nhiều lựa chọn` (`Câu 1–5`).
       - Trang 2: Đặt `\newpage` trước tiểu mục `2. Điền khuyết` (`Câu 6–7`) + `3. Trắc nghiệm Đúng – Sai` (`Câu 8`) + `PHẦN II` + `Bài 1` (`oly(7)`).
       - Trang 3: Đặt chung `Bài 2` (`oly(7)`) + `Bài 3` (`oly(7)`, hình `scale=0.62`, đặt ý `a)` vào cùng `minipage` bên trái hình) trong chặng `practice1`.
       - Trang 4: `Bài 4` (`oly(7)`) trong `practice2` + `PHIẾU TỰ KIỂM TRA` (box đầy đủ dễ đọc) + `--- HẾT ---` trong `reflection`.
   - **Với Lớp 9** (`inputs/seeds/lop-9/de-on-tap-cuoi-ki-1/de-*.json`):
     - Kiểm tra đáy Trang 1: tránh để `Bài III` (khối `minipage` có hình) bị đẩy toàn bộ sang Trang 2 gây trống 30–35% đáy Trang 1. Nếu chỉ thiếu 1–2 cm, thu nhẹ `scale` hình Bài III hoặc đặt lời dẫn Bài III tách khỏi `minipage` hình để ít nhất ý 1 hoặc toàn bộ Bài III bám trang hợp lý.
     - Giữ `\stageneedspace{5.5cm}` trước `Bài IV` để không tách rời các ý `a, b, c`.
     - Mục tiêu: Đề HS Lớp 9 gọn đúng **2 trang** cân đối, không trang nào hụt đáy > 8,4 cm (`print_gate`).

---

## Bước 2 — Kiểm tra trình bày & tính lại số dòng ô ly (`Lớp 5`)

Áp dụng cho mọi bài Tự luận trong `inputs/seeds/lop-5/de-cuoi-ki-1/de-*.json` (mỗi đơn vị `count` của `\olyline` = **1 cm** = 1 dòng ô vuông lớn tiểu học):

1. **Nguyên tắc đếm dòng chuẩn chữ HS tiểu học:**
   - **Không dùng dấu chấm phẩy (`;`)** để gộp hai phép tính hoặc hai ý đáp số trên cùng một dòng. Mỗi câu lời giải, mỗi phép tính, mỗi bước biến đổi, mỗi ý đáp số **xuống một dòng riêng**.
   - **Dòng chứa phân số** (ví dụ $\dfrac{3}{4} + \dfrac{2}{3}$): tính **1,5–2 dòng** ô ly cho mỗi dòng biểu thức có phân số để tử số và mẫu số không đè nhau.
   - **Công thức chốt `count`:**
     $$\text{count} = (\text{Số dòng trình bày từng bước}) + \mathbf{1\text{ dòng Đáp số}} + \mathbf{1\text{ dòng thừa dự phòng}}$$
     *(Riêng Bài 1 "Đặt tính rồi tính" theo 4 cột ngang: không có dòng Đáp số, tính theo phép tính nhiều dòng nhất — thường là phép nhân 2 chữ số = 5 dòng + 1 dòng tiêu đề `a) b) c) d)` + 1 dòng thừa = **7 dòng**; nếu có phép chia dài hoặc 2 tầng thì nâng lên **8 dòng**.)*
2. **Định mức tham chiếu (kiểm lại từng bài cụ thể trên từng đề):**
   - **Bài 1 (Đặt tính rồi tính, 4 ý ngang):** `7` dòng (tối thiểu `7`).
   - **Bài 2 (Tính / biểu thức 2 ý a, b):** Nếu có phân số/hỗn số: `8` dòng; nếu toàn số thập phân 2–3 bước mỗi ý: `7–8` dòng.
   - **Bài 3 (Giải toán có lời văn 2 ý a, b):** Đếm đủ: lời giải a + phép tính a + lời giải b + phép tính b + (đổi đơn vị nếu có) + 1–2 dòng Đáp số (tách `a)` và `b)` không chấm phẩy) + 1 dòng thừa → thường **`7–8` dòng**.
   - **Bài 4 (Tính thuận tiện / tư duy nâng cao):** Đếm từng bước biến đổi (cộng thêm dòng nếu có phân số) + 1 dòng kết luận/đáp số + 1 dòng thừa → thường **`6–7` dòng**.
3. **Kiểm tra luôn `solution` (trong đề & file ma trận):**
   - Tách `Đáp số: a) ...; b) ...` thành `Đáp số: a) ... [[br]] b) ...` (bỏ `;`).
   - Không gộp 2 phép tính bằng `;` trên cùng một dòng `[[br]]`.

---

## Bước 3 — Đối chiếu phân dạng, mức độ & cấu trúc Công văn 6950

Kiểm tra chéo từng đề với [docs/ke-hoach-chuan-hoa-de-ck1-6950.md](ke-hoach-chuan-hoa-de-ck1-6950.md):

### 3.1. Lớp 5 (40 phút — 10,0 điểm)
- **Tỉ lệ mức độ:** `M1 = 5,0đ (50%)` · `M2 = 3,0đ (30%)` · `M3 = 2,0đ (20%)`.
- **Phần I (4,0đ = 8 câu × 0,5đ):** Đủ **3 hình thức** trên mỗi đề:
  - 5 câu Trắc nghiệm 4 lựa chọn (`A, B, C, D`)
  - 2 câu Điền khuyết (`Câu 3`, `Câu 5`)
  - 1 câu Đúng–Sai (`Câu 6` hoặc `Câu 7`, 2 ý × 0,25đ)
  - Gồm 6 câu M1 (3,0đ) + 2 câu M2 (1,0đ).
- **Phần II (6,0đ = đúng 4 bài Tự luận):**
  - `Bài 1` (2,0đ — M1): Đặt tính rồi tính (4 phép tính STP).
  - `Bài 2` (1,0đ — M2): Tính giá trị biểu thức (phân số/hỗn số/STP).
  - `Bài 3` (2,0đ — 1,0đ M2 + 1,0đ M3): Bài toán thực tế hình tam giác / hình thang / hình tròn.
  - `Bài 4` (1,0đ — M3): Tính thuận tiện / tư duy STP.
- **Lưu ý độ khó đề Sở:** Kiểm tra xem câu M2/M3 có bị tụt xuống quá dễ hoặc vượt chương trình HK1 KNTT không; giữ đúng phạm vi đơn vị đo diện tích ($\text{km}^2, \text{ha}, \text{m}^2$), phân số, hỗn số, STP, tam giác, hình thang, đường tròn.

### 3.2. Lớp 9 (90 phút — Tự luận 100% — 10,0 điểm)
- **Đúng 5 câu — 11 ý:**
  - `Bài I` (2,0đ — 3 ý): `0,5đ NB` (tính giá trị) + `1,0đ TH` (rút gọn/chứng minh) + `0,5đ VD` (câu hỏi phụ).
  - `Bài II` (3,0đ — 2 ý): `1,0đ TH` (PT quy về bậc nhất / BPT bậc nhất 1 ẩn) + `2,0đ TH` (lập hệ/PT hoặc giải hệ).
  - `Bài III` (1,5đ — 2 ý Hình học thực tiễn): `0,5đ NB` + `1,0đ VD` trên cùng một mô hình thực tế.
  - `Bài IV` (3,0đ — 3 ý Hình học phẳng): `1,0đ NB` (vẽ hình + 4 điểm thuộc đường tròn) + `1,0đ TH/VD` + `1,0đ VD` (thẳng hàng / đồng quy / điểm cố định / quỹ tích; **cấm dùng góc nội tiếp / tứ giác nội tiếp HK2**).
  - `Bài V` (0,5đ — 1 ý VD/VDC): GTLN/GTNN hoặc BĐT gắn thực tiễn.
- **Thời lượng trong file ma trận:** Tổng cột `Phút` $\le 90'$.
- **Luật lời giải thi:** Cấm `⇔`, cấm áp dụng trực tiếp hệ thức lượng (phải chứng minh tam giác đồng dạng), Bài IV có hình vẽ đầu lời giải.

---

## Bước 4 — Kiểm định tự động & soi PDF sau sửa

Chạy đủ các lệnh sau trước khi kết thúc phiên:

```bash
# 1. Validate JSON đề (và ma trận)
.venv/bin/python -m src.main validate inputs/seeds/<lop>/<thu-muc>/<slug>.json

# 2. Build 3 bản PDF (HS / GV / Slide)
.venv/bin/python -m src.main build inputs/seeds/<lop>/<thu-muc>/<slug>.json

# 3. Render PNG từng trang bản Phieu-HS.pdf và mở xem bằng mắt
mkdir -p /tmp/soi_sau && pdftoppm -png -r 80 "outputs/<lop>/<thu-muc>/<slug>/<TenFile>-Phieu-HS.pdf" /tmp/soi_sau/p
```

**Checklist nghiệm thu trước khi báo xong:**
1. Không còn mảng trắng bất thường ở đáy trang 1/2/3 (`print_gate` sạch hoặc chỉ cảnh báo ảo do khung TikZ ô ly không có text).
2. Không có câu/bài nào bị tách tiêu đề ở cuối trang này, nội dung/ô ly ở trang sau.
3. Mọi khung ô ly Lớp 5 đủ dòng theo quy tắc: trình bày từng ý (không `;`) + 1 dòng đáp số + 1 dòng thừa.
4. Khớp 100% cấu trúc, phân dạng, mức độ CV 6950; đáp số đại số đã kiểm bằng SymPy; hình TikZ không đè nhãn.

---

## Danh sách các đề còn lại cần mở phiên Gemini soi

- **Lớp 5** (`inputs/seeds/lop-5/de-cuoi-ki-1/`):
  - `de-on-tap-cuoi-ki-1-so-2.json`
  - `de-on-tap-cuoi-ki-1-so-3.json`
  - `de-kiem-tra-cuoi-ki-1-de-1.json`
  - `de-kiem-tra-cuoi-ki-1-de-2.json`
  - `de-kiem-tra-cuoi-ki-1-de-3.json`
- **Lớp 9** (`inputs/seeds/lop-9/de-on-tap-cuoi-ki-1/`):
  - `de-on-tap-cuoi-ki-1-so-1.json`
  - `de-on-tap-cuoi-ki-1-so-2.json`
  - `de-on-tap-cuoi-ki-1-so-3.json`
  - `de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1.json`
  - `de-kiem-tra-cuoi-ki-1-chinh-thuc-so-2.json`
  - `de-kiem-tra-cuoi-ki-1-chinh-thuc-so-3.json`
