# Kế hoạch chuẩn hoá bộ đề CK1 Toán 5 & Toán 9 theo Công văn 6950

> **Căn cứ:** [document.pdf](../document.pdf) — **Công văn số 6950/SGDĐT-GDTrH-GDTH** ngày 04/12/2026 của Sở GD&ĐT Hà Nội (hướng dẫn kiểm tra định kỳ cuối học kì I lớp 5, lớp 9, lớp 12 năm học 2026–2027).  
> **Phạm vi xử lý:** Toàn bộ **6 đề Lớp 5** (3 đề ôn + 3 đề chính thức) tại `inputs/seeds/lop-5/de-cuoi-ki-1/` và **6 đề Lớp 9** (3 đề ôn + 3 đề chính thức) tại `inputs/seeds/lop-9/de-on-tap-cuoi-ki-1/`.

---

## 1. Khung chuẩn chốt từ Công văn 6950 + dữ liệu đề thi thật

### 1.1. Toán Lớp 5 (40 phút — Thang 10,0 điểm, làm tròn số nguyên)

**Chuẩn CV 6950 (Phụ lục I, trang 4–5):**
- **Tỉ lệ nhận thức:** **Mức 1 (Biết) 50% (5,0đ) — Mức 2 (Hiểu) 30% (3,0đ) — Mức 3 (Vận dụng) 20% (2,0đ)**.
- **Phần I — Trắc nghiệm khách quan (4,0đ — 40%):** **08 câu × 0,5đ**, trên **mỗi đề** phải có đủ 3 hình thức:
  - Trắc nghiệm nhiều lựa chọn (5 câu): đọc/viết/giá trị chữ số STP, so sánh STP, làm tròn STP, phân số/hỗn số, công thức/tính chu vi–diện tích hình tam giác/hình thang/hình tròn.
  - Điền khuyết (2 câu): đổi đơn vị đo diện tích ($\text{ha}, \text{km}^2, \text{m}^2$), nhân/chia nhẩm STP với $10, 100, \dots$ hoặc $0{,}1; 0{,}01; \dots$
  - Điền Đúng–Sai (1 câu, 2 ý × 0,25đ): nhận biết/so sánh/đổi đơn vị diện tích hoặc tính chất hình học (tam giác, hình thang, hình tròn).
  - *Phân bổ mức độ Phần I:* **6 câu M1 (3,0đ) + 2 câu M2 (1,0đ)** = **4,0đ**.
- **Phần II — Tự luận (6,0đ — 60%):** **Đúng 04 bài** (nằm trong chuẩn 03–04 bài của Sở):
  - **Bài 1 (2,0đ — M1):** Đặt tính rồi tính (4 phép tính số thập phân: `+`, `-`, `×`, `:`, mỗi phép 0,5đ).
  - **Bài 2 (1,0đ — M2):** Tính giá trị biểu thức / Tính với **phân số, hỗn số, số thập phân** hoặc **đổi số đo diện tích** (2 ý × 0,5đ).
  - **Bài 3 (2,0đ — 1,0đ M2 + 1,0đ M3):** Bài toán thực tế về **hình tam giác / hình thang / hình tròn** (ý a tính diện tích/chu vi: 1,0đ M2; ý b tính sản lượng/diện tích phần còn lại/ứng dụng: 1,0đ M3).
  - **Bài 4 (1,0đ — M3):** Tính bằng cách thuận tiện nhất hoặc bài toán tư duy số thập phân (dời dấu phẩy, cấu tạo số, dãy số).
- **Tổng hợp mức độ:** M1 = $3{,}0 + 2{,}0 = \mathbf{5{,}0\text{đ}\ (50\%)}$ · M2 = $1{,}0 + 1{,}0 + 1{,}0 = \mathbf{3{,}0\text{đ}\ (30\%)}$ · M3 = $1{,}0 + 1{,}0 = \mathbf{2{,}0\text{đ}\ (20\%)}$.
- **Rà phạm vi kiến thức CV 6950:**
  - *Đại lượng:* Chỉ tập trung vào **đơn vị đo diện tích ($\text{ha}, \text{km}^2, \text{m}^2$)**; loại bỏ các ý đổi giờ/phút (như `ct2 Câu 8`) và bỏ bớt đổi độ dài/khối lượng sang đổi diện tích.
  - *Số và phép tính:* Đảm bảo mỗi đề đều có mặt **Phân số, Hỗn số, Số thập phân**.
  - *Hình học:* Đảm bảo mỗi đề có đủ hoặc luân phiên đúng trọng tâm **Hình tam giác, Hình thang, Đường tròn** (thay câu hình vuông/HCN ở `ct2 Câu 6`, `ct2 Bài 4`, bổ sung hình tròn vào `ct3`).

---

### 1.2. Toán Lớp 9 (90 phút — Tự luận 100% — Thang 10,0 điểm)

**Chốt thang điểm 5 câu (11 ý) từ dữ liệu 47 đề CK1 thật Hà Nội** (`inputs/refs/ngan-hang-sheet/lop-9/ck1/ban-ghi/*.json`, trong đó có 26 đề năm học 2025–2026):

| Câu (CV 6950) | Median / Mode trong 47 đề thật | Thang điểm chốt | Chi tiết từng ý & Mức độ (CV 6950) |
|---|---|---|---|
| **Câu I (3 ý)** | Tổng: **2,0đ** (26/47 đề)<br>`0,5 + 1,0 + 0,5` | **2,0đ** | **1) (0,5đ — NB):** Tính giá trị biểu thức tại giá trị cho trước của biến.<br>**2) (1,0đ — TH):** Rút gọn, biến đổi biểu thức đại số chứa căn bậc hai.<br>**3) (0,5đ — VD):** Câu hỏi phụ liên quan giá trị biểu thức (tìm $x$ nguyên, so sánh $P$, giải PT/BPT chứa $P$, GTLN/GTNN). |
| **Câu II (2 ý)** | Tổng PT/BPT + Hệ/Lập: median **3,0đ** (mean 3,07đ)<br>Lập PT/Hệ: mode **2,0đ** (19/47 đề) | **3,0đ** | **1) (1,0đ — TH):** Giải phương trình, bất phương trình bậc nhất một ẩn (hoặc PT quy về bậc nhất 1 ẩn: PT tích / PT chứa ẩn ở mẫu).<br>**2) (2,0đ — TH):** Giải hệ PT bậc nhất hai ẩn **hoặc** Giải bài toán bằng cách lập hệ PT/PT (ưu tiên bài toán lập hệ ở đề chính thức và đề ôn 1–2; có thể ra giải hệ biến đổi/ẩn phụ ở 1 đề ôn để giữ đa dạng). |
| **Câu III (2 ý)** | Median **1,0đ** (28/47 đề; 19/26 đề 25–26), 7/8 đề 25–26 có 2 ý chia `0,5 + 0,5`<br>*Đẩy +0,5đ khi tách thành Câu III độc lập có ý VD* | **1,5đ** | **Bài toán Hình học thực tiễn:**<br>**1) (0,5đ — NB):** Áp dụng trực tiếp định nghĩa, công thức hệ thức lượng trong tam giác vuông, tỉ số lượng giác góc nhọn hoặc độ dài cung / diện tích hình quạt, hình vành khuyên.<br>**2) (1,0đ — VD):** Giải quyết vấn đề thực tiễn gắn với mô hình hình học trong bài toán (tính gián tiếp chiều cao/khoảng cách nhiều bước, kiểm tra điều kiện an toàn, tính diện tích/chi phí thực tế). |
| **Câu IV (3 ý)** | Median **3,0đ** (24/47 đề; 15/26 đề 25–26); 36/47 đề có **3 ý** | **3,0đ** | **Hình học phẳng:**<br>**1) (1,0đ — NB):** Vẽ hình đúng yêu cầu và chứng minh bốn điểm cùng thuộc một đường tròn.<br>**2) (1,0đ — TH/VD):** Tính độ dài đoạn thẳng, số đo góc, chứng minh hệ thức tích hoặc tính chất hình học (tiếp tuyến, song song, vuông góc).<br>**3) (1,0đ — VD):** Chứng minh quan hệ hình học nâng cao (**ba điểm thẳng hàng, ba đường thẳng đồng quy, điểm cố định, quỹ tích**). |
| **Câu V (1 ý)** | **46/47 đề** ra **0,5đ** | **0,5đ** | **1) (0,5đ — VD/VDC):** Bài toán vận dụng tổng hợp (ưu tiên lồng ghép yếu tố thực tiễn hoặc BĐT) tìm GTLN/GTNN của biểu thức. |
| **Tổng cộng** | **47/47 đề = 10,0đ** | **10,0đ (11 ý)** | **NB:** 2,0đ (20%) · **TH:** 4,0–4,5đ (40–45%) · **VD/VDC:** 3,5–4,0đ (35–40%) · Thời lượng **$\le 90'$**. |

*(Ghi chú: Không đưa mục riêng "căn thức dạng số" hay "giải phương trình chứa căn" vào đề 90′ vì cấu trúc 11 ý của CV 6950 đã bỏ hẳn nhóm câu này; phần căn dạng số nếu cần ôn tập sẽ đặt ở phiếu ôn chuyên đề trên lớp.)*

---

## 1A. Rà soát kỹ thuật & Dây chuyền Hydrogen → Neon (bổ sung trước khi thực thi)

1. **Cổng phủ dạng Lớp 5 (`scripts/phu_dang_gate.py --khoi 5`):** Đòi hỏi `on1..on3` đủ 13 dạng dễ ≥ 30% đề trường, gồm cả `D04` (số đo STP, thuộc Bài 12 KNTT) và `D14`, `D15`. Không xoá sạch `D04` khỏi `on1..on3` mà lồng gọn 1–2 ý `D04` cùng `D05` (diện tích) ở câu Điền khuyết `C5` để vừa chuẩn CV 6950 vừa qua cổng `phu_dang_gate.py --khoi 5` (`exit 0`).
2. **Cổng phủ dạng Lớp 9 (`inputs/refs/ngan-hang-sheet/lop-9/ck1/bo-de.json`):** CV 6950 bỏ hẳn mục Căn dạng số (`D11/D12/D13`) và chỉ có 1 slot `Câu II.1` (PT hoặc BPT). Cập nhật `bo-de.json` trung thực theo 11 ý mới; không sửa gian lận `phu_dang_gate.py` (ghi rõ CV 6950 đè luật cũ 12/11 cho các dạng đã bị Sở loại).
3. **Bẫy kiến thức HK2 ở Câu IV Lớp 9:** CẤM dùng bài hình dùng góc nội tiếp/tứ giác nội tiếp HK2 (ví dụ `l9-ck1-2526-chuvanan`). Chỉ dùng bài thuần HK1 (hai tiếp tuyến, góc vuông nội tiếp chắn nửa đường tròn chứng minh qua trung tuyến bằng nửa cạnh huyền / 2 tam giác vuông chung cạnh huyền, đồng dạng, Thalès) và bảo đảm `kiem_nguon()` (≥ 4 quận/đề, ≤ 40%/quận/đề, ≤ 25%/quận/bộ, ≤ 15%/trường/bộ).
4. **Dây chuyền thực thi (`scripts/gemini/tho.py` + `~/.gemini/bin/agy`):**
   ```text
   Gemini Hydrogen (gemini-4-hydrogen-high, --song-song 3)  ──▶  Tích hợp & Sinh 24 seed JSON
                                                                        │
                                                                        ▼
   Gemini Neon (gemini-4-neon-high, Trưởng phòng duyệt PDF) ◀──  SymPy / Toạ độ / Validate / Pytest / Build PDF
         │
         └── nếu còn lỗi chặn (dat=false) ──▶ Sửa / Chạy lại Hydrogen ──▶ Build & Duyệt lại đến dat=true
   ```

---

## 2. Công việc cụ thể (chia thành 2 phiên để dễ soát và không quá tải)

### Phiên 1: Chuẩn hoá toàn bộ 6 đề + 6 ma trận Lớp 5

1. **Khôi phục đồng bộ trước (tránh mất dấu):**
   - Kiểm tra nguyên nhân `de-kiem-tra-cuoi-ki-1-de-1.json` bị ghi đè trong commit `9973f354`.
   - Chạy thử `scripts/de_ck1_lop5.py` để xác nhận khôi phục khớp với ma trận hiện tại trước khi sửa khung mới.
2. **Cập nhật kế hoạch câu trong `scripts/ck1_lop5_ke_hoach.py` & `scripts/ck1_lop5_de.json`:**
   - Bổ sung/thay thế câu từ ngân hàng `inputs/refs/ngan-hang-sheet/tieu-hoc/lop-5/ban-ghi/l5-ck1-*.json` (hoặc `gk1` đúng tiến độ) để:
     - Phần I của **mọi đề** (`on1..3`, `ct1..3`) đều có đúng **8 câu × 0,5đ** với đủ 3 dạng: **5 TN 4 lựa chọn + 2 Điền khuyết + 1 Đúng–Sai** (6 câu M1 + 2 câu M2).
     - Phần II rút gọn từ 5 bài thành **04 bài tự luận** (`Bài 1`: 2,0đ · `Bài 2`: 1,0đ · `Bài 3`: 2,0đ · `Bài 4`: 1,0đ).
     - Loại bỏ câu đổi thời gian (`giờ/phút`) ở `ct2 Câu 8`, giảm đổi độ dài/khối lượng, ưu tiên **đổi đơn vị diện tích ($\text{ha}, \text{km}^2, \text{m}^2$)**.
     - Thay câu HV/HCN ở `ct2` bằng câu Tam giác/Hình thang; bổ sung Đường tròn vào `ct3`; đảm bảo mọi đề có đủ Phân số, Hỗn số, Số thập phân.
     - Đảm bảo **không trùng tham chiếu câu giữa 6 đề** (đề chính thức không lặp đề ôn).
3. **Cập nhật `scripts/de_ck1_lop5.py`:**
   - Sửa bố cục trang in PDF cho 4 bài tự luận (điều chỉnh `OLY`, ngắt trang `P1` hợp lý để đề HS gọn 3–4 trang thoáng đẹp, không đứt bảng).
   - Cập nhật bảng ma trận: kiểm assert đúng **M1 = 5,0đ (50%), M2 = 3,0đ (30%), M3 = 2,0đ (20%)**, đúng **4 bài TL**, tổng điểm **10,0đ**, thời lượng $\le 40'$.
   - Đảm bảo không còn cảnh báo `schema_validator` (`count`, v.v.).
4. **Kiểm tra & build Lớp 5:**
   - Chạy `.venv/bin/python scripts/de_ck1_lop5.py`
   - Chạy `phu_dang_gate.py --khoi 5 --md storage/phu-dang/lop-5-ck1.md`
   - Chạy `validate` trên toàn bộ 12 JSON trong `inputs/seeds/lop-5/de-cuoi-ki-1/`
   - Chạy `build-folder inputs/seeds/lop-5/de-cuoi-ki-1`
   - Render PDF ra PNG (`pdftoppm -png -r 80`) và đọc mắt từng trang để soi bố cục, hình vẽ TikZ, khung ô ly, đáp án.

---

### Phiên 2: Chuẩn hoá toàn bộ 6 đề + 6 ma trận Lớp 9

1. **Dọn cấu trúc script Lớp 9 (không chồng vá 3 tầng cũ lên nữa):**
   - Viết module/script sạch (hoặc cập nhật `scripts/de_on_tap_ck1_lop9.py` và `scripts/de_chinh_thuc_ck1_lop9.py` bỏ qua lớp vá `ck1_lop9_can_bo_sung` / `ck1_ct_lop9_khung_a` / `ck1_lop9_phu_dang` vốn thuộc khung cũ) để sinh trực tiếp cấu trúc **5 câu — 11 ý** theo mục 1.2 ở trên.
2. **Điều chỉnh nội dung từng câu cho cả 6 đề (`on1..3`, `ct1..3`):**
   - **Câu I (2,0đ — 3 ý):** Giữ 3 ý `a, b, c` (bỏ hẳn ý căn dạng số ở `ct1..3`).
   - **Câu II (3,0đ — 2 ý):**
     - Ý 1 (1,0đ): Lấy 1 bài PT (PT tích hoặc PT chứa ẩn ở mẫu) hoặc BPT bậc nhất 1 ẩn (rải đều: 3 đề ra PT, 3 đề ra BPT để cả bộ ôn/chính thức phủ cả PT và BPT).
     - Ý 2 (2,0đ): Giữ nguyên bài toán lập hệ PT/PT thực tế đang có (hoặc dành 1 đề ôn cho giải hệ PT biến đổi/đặt ẩn phụ nếu muốn phủ dạng giải hệ). Cập nhật barem chấm từ `1,5đ` (`on1..3`) lên `2,0đ` chuẩn.
   - **Câu III (1,5đ — 2 ý — Hình học thực tiễn):**
     - Nâng cấp 6 bài Hình thực tiễn hiện có (vốn chỉ 1 ý 0,5đ hoặc 1,0đ) thành **bài toán 2 ý gắn trên cùng 1 mô hình hình học**:
       - `1) (0,5đ — NB)`: Áp dụng trực tiếp tỉ số lượng giác / hệ thức lượng / cung–quạt.
       - `2) (1,0đ — VD)`: Câu hỏi thực tiễn mở rộng trên chính mô hình đó (ví dụ: tìm thời gian/vận tốc/khoảng cách giai đoạn 2, góc nghiêng an toàn mới, tổng chi phí vật liệu, phần diện tích dư…).
     - Kiểm tra hình TikZ minh hoạ cho cả 2 ý và đối chiếu kết quả bằng Python/SymPy.
   - **Câu IV (3,0đ — 3 ý — Hình học phẳng):**
     - Chia đều `1,0đ + 1,0đ + 1,0đ`.
     - Sửa `on2` ý `IV.1` thành chứng minh **4 điểm cùng thuộc một đường tròn** (thay cho $\triangle AEB$ vuông tại $E$).
     - Gộp `on1`, `on2` từ 4 ý `a,b,c,d` về đúng **3 ý**.
     - Với `ct1`, `ct2`, `ct3` (và `on3` nếu đang là tiếp tuyến): rà lại **ý 3 (1,0đ)** sao cho đúng nhóm nâng cao của CV 6950 (**ba điểm thẳng hàng / đồng quy / điểm cố định / quỹ tích**), đảm bảo nguồn từ kho đề thật 47 đề Hà Nội và kiểm toạ độ bằng `de_*_hinh.py`.
   - **Câu V (0,5đ — 1 ý):** Giữ nguyên (bài BĐT/tối ưu thực tế).
3. **Kiểm tra thời lượng, luật lời giải & dọn build cũ:**
   - Cân lại cột `Phút` trong ma trận 6 đề đảm bảo **$\le 90'$** cho **cả 3 đề ôn và 3 đề chính thức** (kéo `on1..3` từ 102–105′ về 85–90′).
   - Tuân thủ 100% `loi_giai_thi_gate` (cấm `⇔`, cấm hệ thức lượng trực tiếp ở chứng minh hình, có hình TikZ đầu lời giải Câu IV, đủ `Nguồn đề` & phân bố $\ge 4$ quận/huyện).
   - Chạy kiểm tra SymPy toàn bộ đáp số đại số và script kiểm tra toạ độ hình.
   - Xoá hoặc dọn thư mục build cũ `outputs/lop-9/bo-de/de-on-tap-cuoi-ki-1/` (ngày 06/11) để tránh nhầm với `outputs/lop-9/de-on-tap-cuoi-ki-1/`.
   - Chạy `validate`, `pytest tests/test_loi_giai_thi_gate.py`, `build-folder inputs/seeds/lop-9/de-on-tap-cuoi-ki-1`, render PNG (`pdftoppm -r 60`) và soi từng trang PDF (đảm bảo đề HS gọn đúng 2 trang, không tràn chữ/đè điểm `(0,25đ)`).

---

## 3. Điều kiện nghiệm thu chung (sau khi xong cả 2 phiên)

- [ ] **Lớp 5:** 6/6 đề có 8 câu TN (đủ 3 hình thức) + 4 bài TL, tỉ lệ đúng **50% M1 — 30% M2 — 20% M3**, phạm vi kiến thức đúng CV 6950, Đề 1 khớp 100% ma trận–đáp án, `validate` sạch (0 error, 0 cảnh báo schema).
- [ ] **Lớp 9:** 6/6 đề có đúng **5 câu — 11 ý** khớp cấu trúc CV 6950 (`I: 2,0 · II: 3,0 · III: 1,5 · IV: 3,0 · V: 0,5`), tổng thời lượng ma trận $\le 90'$, `loi_giai_thi_gate` + `validate` + SymPy sạch 100%.
- [ ] **Bản in:** Toàn bộ PDF HS/GV/Slide build mới khớp 100% JSON nguồn, đã soi PNG từng trang không tràn trang hay đè chữ.
