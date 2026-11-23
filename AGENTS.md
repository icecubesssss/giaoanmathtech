# AGENTS.md — Hướng dẫn cho MỌI tác nhân AI (Claude Code, Codex, Antigravity, Copilot, Gemini CLI…)

> Nguồn GỐC DUY NHẤT cho mọi công cụ AI. Các file CLAUDE.md / .github/copilot-instructions.md / GEMINI.md chỉ trỏ về đây.

Đây là **MathTech Engine**: soạn phiếu học tập Toán lớp 9 (ôn thi vào 10) từ PDF nguồn của Thầy → render ra 3 bản PDF (handout HS / guide GV / slide).

> **NGUỒN LUẬT (Thầy chốt 03/11/2026):** bộ nguyên tắc / quy chuẩn / quy trình nằm ở Google Sheet
> **"Các đầu việc học liệu"** (`1NCJHzp0…6erDs`); bản tóm tắt các quyết định đã chốt ở
> **[docs/quy-chuan-hoc-lieu.md](docs/quy-chuan-hoc-lieu.md)** — đọc file đó TRƯỚC khi soạn/chấm câu.
> Hai tài liệu nói khác nhau thì theo thứ tự **Sheet quy chuẩn > docs/quy-chuan-hoc-lieu.md > AGENTS.md > HUONG-DAN-*.md**.
>
> **BẢN ĐỒ TÀI LIỆU (quy hoạch 03/11/2026 — mỗi việc đọc đúng một file):**
>
> | File | Dùng khi |
> |---|---|
> | [docs/quy-chuan-hoc-lieu.md](docs/quy-chuan-hoc-lieu.md) | luật chọn câu, chấm câu, hình thức câu hỏi, thời lượng, nguồn, lớp A/B/C/X |
> | [docs/quy-trinh-template-sheets.md](docs/quy-trinh-template-sheets.md) | 4 template sheet mẫu (ngân hàng 47 cột, thuyết minh, đề thi, tiến độ) |
> | [HUONG-DAN-BAT-DAU.md](HUONG-DAN-BAT-DAU.md) | người mới / máy Windows: cài đặt, phím tắt build |
> | [HUONG-DAN-DONG-BO.md](HUONG-DAN-DONG-BO.md) | đồng bộ repo giữa các thầy cô qua GitHub |
> | [docs/quy-trinh-ngan-hang-chuong.md](docs/quy-trinh-ngan-hang-chuong.md) | Bước 0 mỗi chương: tab phân dạng → snapshot → thuyết minh |
> | [HUONG-DAN-THUYET-MINH-LOP-C.md](HUONG-DAN-THUYET-MINH-LOP-C.md) | soạn thuyết minh (7 loại câu §4b áp MỌI tầng) |
> | [HUONG-DAN-PHAN-TANG-LOP.md](HUONG-DAN-PHAN-TANG-LOP.md) | chuẩn giờ / tỉ lệ theo tầng A/B/C/X |
> | [HUONG-DAN-SOAN-PHIEU-B.md](HUONG-DAN-SOAN-PHIEU-B.md) | soạn phiếu tầng B (trần điểm, VDC) |
> | [HUONG-DAN-SOAN-BAI.md](HUONG-DAN-SOAN-BAI.md) | luật điền lesson JSON (5 chặng, block, trình bày) |
> | [docs/quy-trinh-khoi-678.md](docs/quy-trinh-khoi-678.md) | soạn khối 6–8 (đội agent) |
> | [docs/quy-trinh-bo-de-on-tap.md](docs/quy-trinh-bo-de-on-tap.md) | dựng bộ đề ôn tập + đề kiểm tra |
> | [docs/quy-trinh-dang-bai/](docs/quy-trinh-dang-bai/README.md) | tài liệu quy trình giải theo dạng (bản giao tổ 22/08) |
> | [PROJECT_MAP.md](PROJECT_MAP.md) | bản đồ code (`make map` sinh lại) |
>
> Tiến độ từng buổi KHÔNG nằm trong repo: xem tab tiến độ trên sheet nhóm (vd "TIẾN ĐỘ 9C - 2026 - ThaiTD").

> **LUẬT HÌNH THỨC CÂU + BẢN CHẤT 40-40-20 (Thầy chốt 16/11/2026, áp từ chương VI 9C bản 2 — ĐÈ các luật cũ ghi bên dưới khi nói khác).**
> Chi tiết + nguồn: [docs/quy-chuan-hoc-lieu.md §15](docs/quy-chuan-hoc-lieu.md). Tóm tắt:
> 1. **Điền khuyết CHỈ dùng trong Ví dụ** (`[[fill:]]` ở ví dụ GV làm mẫu). Thầy: *"bài tập điền khuyết nhiều quá, HS bị thụ động … Điền khuyết chắc là chỉ cho VD thôi"*. Bài tập (trên lớp, BTVN) KHÔNG có khung "hoàn thành bài giải", không `[[blank:]]` trong lời giải.
> 2. **NB (40% phút) = câu NHỎ gắn với đề**: nhắc công thức, điều kiện, phân biệt trường hợp, "đề cho gì / cần để ý gì / làm bước nào trước". Hình thức: trắc nghiệm A–D, Đúng/Sai, trả lời ngắn (vd *"PT có hai nghiệm cần xét gì? → $\Delta\ge 0$"*). Thẻ `[NB]` trên từng câu nhỏ, 1,5′/câu (đại số 9C).
> 3. **TH (40%) = bài gọn + câu hỏi gợi ý bước** (a) Tính $\Delta$, b) So sánh với 0, c) Kết luận) — HS tự trình bày vào vở. **Bài VD tách lẻ thành các bước cỡ TH bằng câu hỏi định hướng cũng là TH** (lớp C hạ VD theo cách này, không mớm bằng điền khuyết). 6′/câu.
> 4. **VD (20%) = CHỈ ĐỀ**, không gợi ý, không câu dẫn, HS tự giải như đi thi. 12′/câu.
> 5. **Bài đã tách ⇒ giờ = tổng giờ các câu nhỏ**, KHÔNG cộng thêm giờ bài gốc.
> 6. **Quỹ 120′ = 32 NB + 8 TH + 2 VD**; phiếu không VD (P1 ch.VI) = 32 NB + 12 TH.
> 7. **Bài tập đề gọn** kiểu phiếu mẫu `inputs/refs/2012 (Đ). Ôn tập định lí Viète.pdf`: một yêu cầu, nhiều phương trình a)–h); BTVN cùng kiểu, KHÔNG ghi điểm từng bài.
> 8. **Phân dạng = phương pháp giải** (chuỗi bước), danh sách dạng ĐÓNG mỗi chương; bối cảnh/số liệu là biến thể. Chỉ tách dạng khi biết làm dạng này vẫn không tự làm được dạng kia. Lớp C không VDC (phân dạng vẫn giữ VDC cho lớp B/A).
> 9. **Phạm vi:** phiếu ĐẠI SỐ từ ch.VI 9C bản 2. Phiếu HÌNH chứng minh vẫn theo khuôn điền khuyết trên hình (mục 5 bên dưới) cho tới khi Thầy nói khác — hỏi trước khi áp.
> 10. **Cờ `luat_16_11: true`** (cổng đã sửa 16/11/2026) — khai ở thuyết minh (cấp chương) VÀ ở từng phiếu; `new-lesson` tự chép cờ + `khuon` từ `thuyet-minh.json` cạnh bên, `spec_gate` kêu khi lệch. Có cờ thì: `dan_dat_gate` **CHẶN** ô điền/khung "hoàn thành bài giải" trong bài tập (cả BTVN) và **CHẶN** `hints`/sơ đồ ngược/lời "Gợi ý" ở bài VD (thẻ toàn [VD], hoặc không thẻ mà level 3); `vi_du_gate` nhận câu hỏi dẫn `a) [NB] …` trong đề TH thay cho `hints`; `thuyetminh_gate` bỏ mốc "NB tách TH 30–40%". Phiếu cố ý không VD khai `khuon: "khong_vd"` (soi 40-60-0) ở phiếu và dòng phiếu TM. Không cờ ⇒ cổng cũ y nguyên (phiếu cũ không bị đánh trượt).

> **LUẬT CHECKLIST 23/11/2026 — MỞ MÀN, LÝ THUYẾT & ẨN NGUỒN ĐỀ (Thầy chốt 23/11/2026, áp từ chương VI 9C trở đi — [docs/quy-chuan-hoc-lieu.md §16](docs/quy-chuan-hoc-lieu.md)).**
> 1. **Ẩn nguồn đề thi trên bản HS (BẮT BUỘC):** MỌI trích dẫn nguồn đề (`HK2 THCS…`, `GK2…`, `SGK…`, `tách từ…`) trong đề bài, ví dụ mẫu, lựa chọn, câu Đúng/Sai phải bọc bằng **`[[nguon:...]]`** — renderer tự ẩn trên Phiếu HS / Phiếu BTVN / Slide và chỉ hiện in nghiêng ở **Sổ tay GV**. Không ghi tên trường/đề nguồn trần trong đoạn `"Đích của buổi học"` (`para`) hay tờ đề kiểm tra HS. Cổng `check_an_nguon_hs` **CHẶN** khi `luat_16_11: true` hoặc tờ đề kiểm tra HS (`theme: "de_thi"`).
> 2. **Quy trình Mở màn (3–5 phút):**
>    - Phiếu **đầu chương**: `opener` đặt `"title": "MỞ MÀN THỰC TẾ (3--5 phút)"` — gắn kiến thức cũ để dẫn sang kiến thức mới, KHÔNG đi sâu kiến thức mới.
>    - Các phiếu **sau**: `opener` đặt `"title": "KIỂM TRA BÀI CŨ (3--5 phút)"` — 2–3 câu NB nhanh bài trước hoặc chữa nhanh BTVN tiêu biểu.
>    - Xem 3 ví dụ demo chuẩn trong [docs/quy-chuan-hoc-lieu.md §16.2](docs/quy-chuan-hoc-lieu.md). Cổng `check_mo_man_23_11` soi tự động.
> 3. **Lý thuyết trực quan & chuẩn SGK:** đóng khung từng mục bằng `noted` (`variant: "theory"`, có `title`), viết ngắn gọn mỗi ý 1 dòng; **bỏ từ `"biệt thức"`** (`sgk_style_gate` soi tự động); **phiếu Hình học BẮT BUỘC có hình minh họa TikZ/`figure`** trong chặng `concept` (`check_hinh_ly_thuyet_hinh_hoc`).
> 4. **Giảm dần gợi ý & đề kiểm tra dễ → khó:** giảm dần các bước gợi ý a, b, c về cuối phiếu để HS tự lập luận; đề kiểm tra HS xếp câu hỏi theo chiều tăng độ khó (`NB → TH → VD`, `check_de_thi_de_den_kho`).
> 5. **Quy trình kiểm chốt trước khi giao (Lần 1 · Người làm tự duyệt):** `validate` 0 lỗi chặn → build PDF → chạy `pdftotext` kiểm tra 0 lộ nguồn trên toàn bộ `*-Phieu-HS.pdf` / `*-Phieu-BTVN.pdf` → `sync-drive` → tích cột **Lần 1** (cols `D–Z`, chỉ tích tiêu chí áp dụng, ghi chú rõ ở cột `Z`) trên Google Sheet checklist trước khi gửi duyệt Lần 2.

## ⚡ Bắt đầu nhanh (agent land-and-go — đọc cái này là chạy được)

0. **Chạy trên máy WINDOWS?** Đọc [HUONG-DAN-BAT-DAU.md §4](HUONG-DAN-BAT-DAU.md) trước khi gõ lệnh đầu tiên: Python là `.venv\Scripts\python.exe` (không phải `.venv/bin/python`), **không có `make`**, đường dẫn có `[C]…` phải bọc nháy kép, và script mới phải ép stdout sang UTF-8 kẻo nổ `UnicodeEncodeError`.
1. **Đọc [PROJECT_MAP.md](PROJECT_MAP.md) TRƯỚC** (bản đồ module + symbol, tự sinh) — biết code nằm đâu mà khỏi mở từng file. Cũ thì `make map`.
2. **SỬA NHANH 1–2 CHỖ rồi in lại** (việc làm nhiều nhất — khỏi gõ đường dẫn dài):

   **Trong VS Code, gọn nhất:** mở file phiếu JSON → bấm **⌘⇧B** là ra 3 PDF. Chạy trên
   **tab đang chọn** (`${file}`), không phải mọi tab đang mở. Bấm nhầm file khác thì nó
   báo rõ chứ không nổ. Hai task nữa ở ⌘⇧P → "Tasks: Run Task": *Xem bản đọc (Markdown)*
   và *Build CẢ TUẦN*. Cấu hình: [.vscode/tasks.json](.vscode/tasks.json).

   **Ngoài terminal:**
   ```bash
   make md Q="hinh binh hanh"   # JSON → Markdown dễ đọc (bấm ⌘⇧V xem, công thức $…$ render luôn)
   # …sửa JSON…
   make b                       # validate + build 3 PDF cho phiếu VỪA LÀM (~9 giây)
   make b Q="tuan07 phieu-b"    # hoặc chỉ đích danh; Q là mẩu tên bất kỳ, gõ không dấu cũng ra
   make f Q="hbh"               # chỉ muốn biết file nằm đâu
   make prune                   # liệt kê outputs/ mồ côi (YES=1 để xoá)
   ```
   Khớp nhiều phiếu quá thì nó in danh sách cho chọn chứ không đoán bừa. Cài đặt ở [scripts/quick.py](scripts/quick.py).
3. **Menu việc đầy đủ:** `make help` (hoặc xem [Makefile](Makefile)). Quy trình 1 phiếu:
   ```bash
   # (MỚI · phân tầng) CHỐT SỐ CÂU TRƯỚC bằng phiếu thuyết minh (spec-first):
   make spec FOLDER="inputs/seeds/lop-9/dai-so/.../[C]tuanNN-<chu-de>" TIER=C
   make check-tm SPEC="<…>/thuyet-minh.json"     # gác giờ VÔ LÝ trước khi chốt (thuyetminh_gate)
   make thuyetminh SPEC="<…>/thuyet-minh.json"   # → PDF Thầy đọc, chỉnh số câu & KHOÁ
   # rồi soạn phiếu bám spec đó:
   make new FOLDER="inputs/seeds/lop-9/dai-so/.../tuanNN-<chu-de>"   # sinh khung
   # → điền nội dung bám PDF nguồn (HUONG-DAN-SOAN-BAI.md) + ĐÚNG số câu spec
   make validate FILE=<file.json>        # gác cổng (FAST=1 bỏ SymPy lúc nháp); spec_gate so số câu với thuyết minh
   make build FILE=<file.json>           # 3 PDF song song (ONLY=handout xem nhanh)
   python -m src.main approve <slug>     # Thầy xem PDF rồi DUYỆT
   make audit                            # SOI CẢ KHO trước khi giao (xem dưới)
   make drive FOLDER="<folder-seed>"     # chép PDF sang Google Drive (DRY=1 để thử trước)
   ```
3. Lệnh đầy đủ: `python -m src.main -h`. Tiến độ: `make progress`. Bank đủ câu không: `make coverage`.

> **SPEC-FIRST (Thầy chốt 2026-06-21, cập nhật 2026-07-07):** số câu NB/TH/VD/VDC theo tầng A/B/C/X **cố định trong [config/tier_spec.json](config/tier_spec.json)** (đổi khi mở tầng/khối mới, soạn từng tuần không đụng). `new-thuyetminh` tự tính số câu mục tiêu từ đó; `build-thuyetminh` render PDF cho Thầy chốt — **nay tự chạy `thuyetminh_gate` và CHẶN nếu giờ vô lý** (vượt quỹ buổi >±10%, một dạng nuốt >60% quỹ onclass, VDC ở tầng cấm, phiếu rỗng); soi riêng bằng `make check-tm SPEC=…` (lệnh `validate-thuyetminh`), cần build nháp khi chưa sạch thì thêm `--force`. `spec_gate` (trong `validate`) so phiếu JSON với spec (±1 câu/band, opt-in khi có `thuyet-minh.json` cạnh bên). `duration_gate` cũng đọc tier_spec (hết số cứng). **VDC = band 4**; bài giàu **cắt bước (scaffold-decompose)** sinh NB/TH (xem HUONG-DAN-PHAN-TANG-LOP).
>
> **Quy định thuyết minh chốt ngày 2026-07-07 (Cập nhật 2026-07-22):**
> 1. *Không dùng NB nhận dạng hình thức, rời rạc hoặc tính toán máy móc*: Không liệt kê các dạng nhận biết chỉ để "nhận diện kiểu đây là phương trình/bất phương trình/ký hiệu", "kiểm tra một cặp số/giá trị có là nghiệm hay không", hoặc tính toán các số học rời rạc không xuất hiện trong đề thi (ví dụ: tính $\sqrt{0{,}01}$, $\sqrt[3]{-125}$, so sánh hai căn số không dùng máy tính...). NB **bắt buộc phải được bóc tách/trích làm bước đệm kỹ năng trực tiếp từ chính câu hỏi TH và VD của Đề thi Vào 10** (như tìm ĐKXĐ, phân tích mẫu thức $x-a = (\sqrt{x}-\sqrt{a})(\sqrt{x}+\sqrt{a})$, quy đồng từng cụm phân thức, phá ngoặc thu gọn tử thức, trục căn thức dạng biến $x$, thay $x=x_0$ vào biểu thức, lập BPT $P<k$, v.v.). Tránh tuyệt đối các câu NB vụn vặt, rời rạc không phục vụ trực tiếp cho việc làm Bài I đề thi Vào 10.
> 2. *Tối đa 3 câu NB cho 1 dạng*: Để giữ luật này, thay vì tạo 3-4 dạng NB lớn mỗi dạng 8 câu, hãy **chia nhỏ ra 11-12 dạng NB cụ thể** (mỗi dạng chỉ có 2-3 câu). Điều này giúp spec chi tiết, sát đề thi thực tế hơn.
> 3. *Escape toán trong spec*: Mọi biểu thức toán học trong tên dạng thuyết minh bắt buộc phải bọc trong `$ ... $` (ví dụ: `$A^2 - B^2$`, `$ax + b = 0$`) để biên dịch LaTeX không bị lỗi `Missing $ inserted`.
> 4. *Công thức vàng cho Tầng C (40% NB / 40% TH / 20% VD - 120 phút)*: Để thiết kế một phiếu học tập tầng C vừa tuân thủ quy tắc tối đa 3 câu NB/dạng vừa khớp tuyệt đối các mốc thời gian, áp dụng cấu trúc phân bổ sau:
>    * **NB (40% - 48 phút)**: Thiết kế đúng **16 dạng nhận biết cụ thể** (mỗi dạng có `onclass: 2`, `vidu: 1`). Để thời gian BTVN cân bằng, phân bổ 8 dạng có `btvn: 2` và 8 dạng có `btvn: 1` xen kẽ.
>    * **TH (40% - 48 phút)**: Thiết kế đúng **4 dạng thông hiểu cụ thể** (mỗi dạng có `onclass: 2`, `btvn: 2`, `vidu: 1`).
>    * **VD (20% - 24 phút)**: Thiết kế đúng **2 dạng vận dụng cụ thể** (mỗi dạng có `onclass: 1`, `btvn: 1`, `vidu: 1`).
>    * **Tổng cộng**: Onclass đạt đúng **120.0 phút**, BTVN đạt đúng **93.6 phút** (nằm trong khoảng ±10% của 90 phút), và Ví dụ đạt **48.0 phút** (nằm trong khoảng ±10% của 45 phút) $\rightarrow$ 0 lỗi, 0 cảnh báo.
> 4b. ***7 LOẠI CÂU HỎI — khai `loai` cho MỌI DÒNG spec (Thầy chốt 2026-08-05, nhắc lại 2026-08-12).*** Luật viết ở [HUONG-DAN-THUYET-MINH-LOP-C.md §4b](HUONG-DAN-THUYET-MINH-LOP-C.md) nhưng **áp cho MỌI TẦNG, MỌI KHỐI** — đừng thấy tên file "LOP-C" mà bỏ qua. Bảy nhãn (gõ ĐÚNG chữ, renderer in ra cột "Loại"):
>    `NB lẻ LT` · `NB tách TH` · `NB ghép bài` · `TH lẻ LT` · `TH ghép bài` · `TH tách VD` · `VD lẻ`
>    * Khai kèm `decompose`: dòng **VD** $\to$ `"vd"`, **TH ghép bài / TH tách VD** $\to$ `"th2nb"`, **TH lẻ LT** và mọi dòng **NB** $\to$ `"none"`.
>    * Nhãn nằm ở **cột riêng**, KHÔNG nhét vào `dang` (luật CẤM CHỮ THỪA).
>    * ⚠️ **Vì sao luật này từng bị bỏ quên suốt 39/41 spec:** `loai` chỉ được đọc ở renderer để quyết định *có in cột hay không* — không khai thì cột **lặng lẽ biến mất**, gate im, PDF vẫn đẹp. Nay `thuyetminh_gate.check_loai_4b()` cảnh báo dòng thiếu/sai nhãn/lệch band, khung `new-thuyetminh` sinh sẵn ô `"loai": "TODO §4b"`, và PDF in dòng đỏ "CHƯA KHAI LOẠI CÂU HỎI (§4b)" khi còn thiếu. **Thấy dòng đỏ đó là chưa xong việc.**
>
> 4c. ***ĐA DẠNG HÌNH THỨC CÂU HỎI — 5 HÌNH THỨC (Thầy chốt 2026-08-12; phạm vi chốt lại 03/11/2026, mục 3 sheet quy chuẩn).*** **Tiểu học: bắt buộc trên MỌI phiếu. THCS: dùng ở chặng Khám phá và phiếu ôn tập**; các chặng Luyện tập THCS giữ Nguyên tắc §9 (không NB rời rạc). Không phiếu nào được 100% tự luận tính toán thuần túy. Năm hình thức:
>    1. **Trắc nghiệm 4 lựa chọn (A/B/C/D)**: Kiểm tra nhanh khái niệm, công thức, thương đơn thức/tích đa thức.
>    2. **Điền khuyết (Điền chỗ chấm `\dots` / ô trống / điền số mũ $n$ / điền hệ số $k$)**: Kiểm tra biến đổi công thức, tìm yếu tố còn thiếu, đổi dấu.
>    3. **Khẳng định Đúng / Sai (hoặc Trả lời ngắn)**: Đánh bẫy các lỗi sai thường gặp (`loisai` trong spec) như dấu âm, số mũ 0, phân số. Khai bằng trường **`dung_sai`** của `problem` (danh sách khẳng định; đáp án ở `answer`), template tự kẻ bảng Đ/S.
>    4. **Bảng Nối 2 Cột (Matching table)**: khai **`noi_cot_trai`** + **`noi_cot_phai`** (cột B đã xáo) trong `problem`, template tự kẻ bảng; không gõ `tabular` tay, không kèm `writelines`.
>    5. **Tự luận ngắn & Bài toán thực tế**: Dành cho bài Thông hiểu, Vận dụng (rút gọn tính giá trị, tìm $x$, bài toán thực tế có lời văn).
>
> 4d. ***QUY TRÌNH BÓC TÁCH HẠ BẬC (VD → TH → NB) TỪ KHÂU PHÂN DẠNG (Thầy chốt 10/11/2026):***
>    - Xuất phát từ **1 bài toán đích VD** (đề thi thật Vào 10 / HK1), người làm phân dạng **quét cẩn thận và GIẢI LUÔN chi tiết đáp án**.
>    - Dựa vào lời giải chi tiết, **tách các bước/câu hỏi trung gian** để đưa VD $\to$ TH (ý chứng minh lớn), rồi tiếp tục đưa TH $\to$ NB (kỹ năng đệm nhỏ, trắc nghiệm, điền khuyết trên hình vẽ sẵn) như khuôn mẫu các bài Chương V.
>    - Khi biên soạn phiếu, người soạn **chỉ việc ghép các bước đã giải sẵn** vào các chặng của bài học (Khám phá $\to$ Luyện tập 1 $\to$ Luyện tập 2).
>    - **Quy tắc cấp độ bài toán (Level Consistency):** Bài toán tổng thể thuộc Dạng nào thì giữ nguyên sao cấp độ đó (`level: 2` tương ứng 2 sao ★★☆ cho bài Thông hiểu), dù bên trong có chẻ các ý nhỏ `[NB] ★` làm bước đệm cho HS tiếp cận (như Bài 3 & BTVN 3 Phiếu 2 Chương V). Không hạ sao cả bài xuống 1 sao làm lệch thang đo độ khó.
>    - **Tỉ lệ của phiếu chứng minh chẻ ý (Thầy chốt 10/11/2026):** NB đo theo PHÚT nên phiếu khuôn này không đạt 40% NB. Khai `"khuon": "chung_minh"` ở gốc phiếu VÀ ở dòng phiếu trong `thuyet-minh.json` ⇒ cổng soi **NB 15 – TH 55 – VD 30, lệch ±10 điểm** (`ratio_khuon` trong `config/tier_spec.json`, hiện có ở lớp 9 hình tầng C). Không khai thì vẫn 40-40-20; phiếu đo lường (vd P1 ch.V) không khai. Buổi có `kiem_tra_phut` không soi tỉ lệ. Quỹ giờ KHÔNG nới.
>    - **Hộp "Quy trình giải" (`quy_trinh`) giữ ở bài đích Luyện tập 2** (Thầy 10/11/2026: bài đó không tách câu nên cần quy trình).
>
> 5. *(2026-07-27) Khung THAY THẾ, ít dạng vụn hơn — dùng cho thuyết minh CẤP CHƯƠNG*: **11 dạng NB** (10 dạng `onclass: 3` $+$ 1 dạng `onclass: 2` $=$ 32 câu $\Rightarrow$ 48′) · **4 dạng TH** (`onclass: 2` $\Rightarrow$ 48′) · **2 dạng VD** (`onclass: 1` $\Rightarrow$ 24′) $=$ 120′, đúng 40-40-20. Ví dụ: 9 dạng NB $+$ 4 TH $+$ 2 VD mỗi dạng `vidu: 1` $=$ 41′. **`lythuyet` CHỈ gắn cho 4 dạng NB** ($=$ 4′) $\Rightarrow$ GV giảng $41+4=45′$ khớp quỹ. BTVN: NB 26 câu, TH 8, VD 2 $=$ 96′. Thầy phản biện bản 16 dạng NB×2 là "chi tiết quá, luyện tập cần tăng lên".
>    * ⚠️ **`thuyetminh_gate` KHÔNG cộng giờ cột Lý thuyết vào quỹ, nhưng dòng "Cân buổi" trên PDF thì CÓ.** Gắn `lythuyet: 1` cho MỌI dòng ⇒ PDF in "GV giảng 96′ (quỹ 45′)" mà gate vẫn báo OK — buổi học không thể dạy kịp. Chỉ gắn `lythuyet` cho vài mục lý thuyết thật.

> **BẢN MẪU THUYẾT MINH THẦY ĐÃ DUYỆT = `inputs/seeds/lop-7/` (chương 3 Hình 7, xuất từ Google Sheets).** Chương mới bám đúng 4 khối của bản đó: (1) **THỜI LƯỢNG** — mỗi bài mấy *ca* $+$ dòng tổng ĐỐI CHIẾU SGK ("4 ca = 16 tiết, SGK 13 tiết"), khai bằng field `thoiluong` của `ThuyetMinhSpec`; (2) **MỤC TIÊU / yêu cầu cần đạt** kèm **chuẩn đầu ra ĐIỂM SỐ thật** (`lythuyet`) — không hứa "ăn trọn N điểm" khi HS chưa đủ căn cứ; (3) **VẤN ĐỀ HS** (`loisai`); (4) **NỘI DUNG PHIẾU** — bảng dạng bài × (Lý thuyết / Ví dụ / BT trên lớp / BTVN). Tên phiếu **bám tên bài SGK** ("Bài 7 $+$ Bài 8: …"), KHÔNG tự đặt tên khác sách.

> **PHIẾU HÌNH — vẽ SẴN hình, dồn về trắc nghiệm / điền khuyết (Thầy chốt 2026-07-27):** _"1,5 tiếng chỉ chữa được 1–2 bài hình hẳn hoi thôi, còn lại hãy vẽ luôn hình và dồn theo dạng trắc nghiệm hoặc tự luận điền khuyết để hs có mẫu trình bày"_. Bản mẫu cách ra đề = **`inputs/seeds/lop-7/hinh-hoc/chuong-03-.../phieu-a-goc-o-vi-tri-dac-biet.json`** (Thầy đã duyệt): (1) trắc nghiệm A/B/C/D, đề trong `minipage 0.44` bên trái $+$ TikZ trong `minipage 0.36` bên phải kèm nhãn "Hình N"; (2) bài **điền chỗ chấm** nhiều ý a)–f) làm mẫu trình bày; (3) vài bài **"vẽ hình theo yêu cầu"**. *(Bản mẫu cũ kèm `writelines` sau mỗi bài — luật mới: KHÔNG chừa dòng kẻ, xem mục "KHÔNG CHỪA DÒNG KẺ" dưới.)*
> - **Bố cục bài có hình — chữ CHẠY QUANH HÌNH (Thầy chốt 2026-07-27):** đặt cờ **`[[wrap]]`** ở đầu `statement` ⇒ `_blocks.j2` phát `\leavevmode\hangafter=-5\hangindent=-0.38\linewidth` TRƯỚC nhãn "Bài N. ★" (đặt sau nhãn thì TeX đã mở đoạn văn và xoá tham số — vô tác dụng). Hộp hình treo góc phải bằng `\makebox[0pt][l]{\hspace{0.66\linewidth}\smash{\vtop{\hbox{…}}}}` — **KHÔNG dùng `\parbox`/`minipage` cho hộp hình** vì chúng kết đoạn bên trong, xoá luôn `\hangindent` làm chữ hết chảy quanh hình.
> - Cờ **`figure_given`** (`ProblemBlock`) / **`hinh_san`** (`SpecRow`): câu **NB** trên hình vẽ sẵn tính **`quick_minutes` $=$ 1′/câu** (Thầy chốt: _"với mức độ này thì hs vẫn dùng 1p thôi"_), câu **TH/VD** điền khuyết chỉ giảm **nửa rate** (vẫn phải tính toán). Ngược với `draw`/`ve_hinh` ($+5$′). Nhờ đó một buổi hình 90′ chứa **~29 câu** thay vì 13.
> - Dạy TSLG phải bắt đầu từ **nhận diện cạnh đối / cạnh kề theo từng góc** (HS mới chỉ biết cạnh huyền) và có **câu hỏi ngược** "cạnh $AB$ là cạnh đối của góc nào?".
> - **MỌI dạng TH và VD phải có ví dụ GV làm mẫu** (Thầy: _"TH, vận dụng GV không hướng dẫn thì HS làm thế nào được?"_); **bài hình hẳn hoi chỉ làm TẠI LỚP**, không giao BTVN. Quỹ hình lớp 9: giảng 25′ $+$ luyện 55′ $+$ giải lao 10′ $=$ 90′, BTVN 40′ (soạn dày hơn quỹ để HS đủ lượng mà nhớ).
> **QUY CHUẨN VẼ HÌNH TIKZ & BÀI TẬP ĐIỀN KHUYẾT (Thầy chốt 09/09/2026):**
> 1. **Vị trí nhãn tâm $O$ tại giao điểm 2 đường chéo:** Tuyệt đối **CẤM đặt `below right`** nếu có đường chéo chạy từ trên-trái xuống dưới-phải (đường chéo sẽ chèn xuyên qua chữ $O$). Bắt buộc đặt `node[below=3pt]{$O$}` hoặc `node[left=3pt]{$O$}` vào vùng tam giác trống giữa các đường chéo.
> 2. **Ký hiệu góc vuông tại giao điểm đường chéo nghiêng $45^\circ$:** Tuyệt đối **CẤM dùng `-|`** (vẽ ngang/dọc làm góc vuông bị xoay lệch thành hình mũi tên). Bắt buộc dùng tọa độ xoay $45^\circ$ ôm theo hai đường chéo: `\draw[ink] (x0-d, y0+d) -- (x0, y0+2d) -- (x0+d, y0+d);`.
> 3. **Tọa độ hình học phải khớp giải tích chính xác:** Nếu điểm $D$ thuộc cạnh huyền $BC$ của tam giác vuông $ABC$, tọa độ $D$ phải thỏa mãn phương trình đường thẳng $BC$, tuyệt đối không vẽ ước lượng làm đường thẳng không chạm đỉnh ("k chạm đỉnh $D$").
> 4. **Không vẽ ký hiệu góc vuông bị đường khác cắt qua:** Không vẽ ô vuông góc vuông tại đỉnh xuất phát của đường chéo hoặc đoạn thẳng phân giác (bị đường nối cắt đôi trông lem nhem).
> 5. **LUẬT CỨNG BÀI CHỨNG MINH & TỰ VẼ HÌNH (Luyện tập 2 & BTVN — Thầy chốt 04/11/2026):**
>    - **Chặng 3 (Luyện tập 1):** BẮT BUỘC có bài tập điền khuyết (`[[blank:...]]`) trên hình in sẵn cho các câu lập luận chứng minh hình học để HS nắm cấu trúc, từ khóa trọng tâm, mẫu trình bày và các bước suy luận trước khi tự làm bài tự luận độc lập.
>    - **LUẬT CỨNG LUYỆN TẬP 2 & BTVN TỰ LUẬN (CHỈ CÓ ĐỀ & BẮT BUỘC TỰ VẼ HÌNH):**
>      * **Chỉ có đề:** Tuyệt đối KHÔNG có khung điền khuyết (`[[blank:...]]`)! HS bắt buộc phải tự trình bày lời giải trọn vẹn từng bước như đi thi. Ở BTVN, HS phải tự đọc lại bài học trên lớp để làm độc lập. Lời giải mẫu chuẩn được lưu ở `answer` (dành cho Sổ tay GV và chấm tự động).
>      * **Bắt buộc tự vẽ hình & Khung vẽ hình chuẩn 5.0 cm:** Các bài chứng minh hình học ở Luyện tập 2 và BTVN tự luận bắt buộc phải bật **`draw: true`** (tự động cộng $+5$′ vào quỹ giờ). Khung vẽ hình chuẩn cao **5.0 cm** (`\drawbox[5.0]`, không dùng 3.5 cm quá bé cho compa và thước kẻ). Với các bài hình đường tròn thi vào 10, in sẵn đường tròn nền $(O)$ và tâm $O$ cố định vùng vẽ (`\drawbox[5.0]{...}` với nhãn *"Vẽ tiếp vào hình trong khung này"*), tuyệt đối KHÔNG in sẵn hình vẽ hoàn chỉnh cho HS nhìn chép! Hình vẽ chuẩn chỉ in ở Sổ tay GV.
>      * **Tiêu chuẩn kích thước hình nền cố định ($R = 1.5$ cm, độ rộng $0.5\linewidth$ — Thầy chốt 04/11/2026):** Với các bài HS phải vẽ hình (Ví dụ mẫu vẽ cùng GV, bài điền khuyết Luyện tập 1 / BTVN vẽ tiếp vào hình nền `b.figure.tikz_gv`, và hình nền trong khung `\drawbox[5.0]`), đường tròn nền cố định chuẩn có bán kính **$R = 1.5$ cm** (đường kính $3.0$ cm), khi xếp dưới đề dùng tỉ lệ chuẩn **`[5cm]{0.5}`** để mở rộng thoáng đạt, đủ chỗ cho HS dùng thước/compa vẽ tiếp tuyến, dây cung, góc vuông. Với bài KHÔNG phải vẽ hình (trắc nghiệm nhận biết, hình thực tế...), giữ kích thước gọn (`0.44\linewidth` hoặc cột phải) để tiết kiệm giấy.
>      * Cổng `dan_dat_gate.check_luyen_tap_2_va_btvn_chung_minh` tự động CHẶN nếu Luyện tập 2 hoặc bài chứng minh BTVN có điền khuyết hoặc thiếu `draw: true`.
>    - **TIÊU ĐỀ NGUỒN ĐỀ THI:** Tiêu đề trước bài Luyện tập 2 phải ghi rõ nguồn đề thi thật (ví dụ: `Đề thi Học kì I — THCS Ái Mộ (Long Biên)`), BỎ HOÀN TOÀN cụm từ nội bộ `— đích của buổi học`.
> 6. **QUY TRÌNH XỬ LÝ SLIDE TRÌNH CHIẾU & CHUẨN FOOTER (Thầy chốt 09/09/2026):**
>    - **Triết lý:** Slide Beamer (16:9) là công cụ để Thầy tương tác và viết bảng, không phải sách giải. Tuyệt đối không chiếu sẵn lời giải làm lộ đáp án và làm học sinh mất tập trung.
>    - **Ví dụ mẫu:** Tự động cắt bỏ phần Lời giải (`strip_example_solution`), chỉ chiếu đề bài + hình vẽ TikZ. Nếu cần tùy biến, khai `text_slide` trong `NotedBlock`.
>    - **Bài tập điền khuyết dài:** Bản in Handout HS và Guide GV giữ 100% khung điền khuyết `[[blank:...]]`. Trên Slide, khai `statement_slide` trong `ProblemBlock` để rút gọn thành câu hỏi toán học thuần túy (Cho... Chứng minh a... b...) kèm hình vẽ TikZ.
>    - **Footer Slide chuẩn:** Dùng logo compact `logo_mathtech_compact.png` (không dùng `Logo4.png` dài gây overfull làm dính chữ "MathTechSlide N"), có đường kẻ ngang mảnh `\color{rule}\rule` phía trên, căn trái logo + tên bài + tác giả, căn phải `Slide \insertframenumber`.

> **LUẬT CỨNG: CUỐI MỖI CHƯƠNG CÓ BÀI KIỂM TRA CHƯƠNG 45 PHÚT (Thầy chốt 26/09/2026).** Góp ý chương V lớp 9C:
> *"Thời gian ca này là 45p + 45p kiểm tra"*, rồi Thầy chốt *"thêm luật cứng là sẽ có kiểm tra chương 45 phút cuối
> mỗi chương"*. Mọi kế hoạch chương (spec ≥ 3 phiếu) phải có đủ ba thứ, thiếu là **CHẶN** `build-thuyetminh`:
> 1. **Phiếu cuối khai `kiem_tra_phut: 45`** — cả trong `thuyet-minh.json` (`SpecPhieu`) lẫn phiếu JSON (`LessonPackage`).
>    Quỹ ví dụ / luyện tập / giờ trên lớp của buổi đó co theo phần còn lại (`he_so_con_lai`: buổi 90′ − 45′ ⇒ ×0,5),
>    BTVN giữ nguyên. Phiếu buổi đó soạn cho **~45′**: ~10 NB + 2 TH + 1 VD điền khuyết (bản mẫu: phiếu 6 ch.V 9C, thư mục `chuong-05-duong-tron-ban-2`).
> 2. **Khối `thoiluong` ghi rõ** "… 45 phút luyện tập $+$ 45 phút kiểm tra chương" ở dòng buổi cuối.
> 3. **Đề thật + ma trận**: `de-kiem-tra.json` (DeSpec, `make check-de`/`make de`) cạnh thuyết minh, và thư mục
>    `kiem-tra-chuong/` chứa tờ đề HS + ma trận-đáp án GV (`theme: de_thi`) — bản mẫu `lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/`.
>    Số liệu đề KHÔNG trùng bài trên lớp; câu hình bám khuôn đề vào 10 (Câu IV.1 đo lường, Câu IV.2 hai tiếp tuyến).
> Cổng: `thuyetminh_gate.check_kiem_tra_chuong`. Nợ lúc chốt luật: **17 spec chương khác chưa có bài kiểm tra** (`make audit` mục 3).
>
> **NĂM LỖI TRÌNH BÀY người chấm gạch ở chương V 9C (26/09/2026) — nay có cổng, soạn phiếu mới khỏi phải nhắc:**
> 1. *"Vẫn còn các chữ NB, TH, VD bên cạnh các bài"* — thẻ `[NB]`/`[TH]`/`[VD]` là dữ liệu cho cổng đếm câu, renderer
>    (`_texify`) nay XOÁ khi in. Cứ gắn thẻ trong JSON như cũ.
> 2. *"Các bài ví dụ phần kết luận chính là phần học sinh cần điền"* — câu "Vậy …" của ví dụ PHẢI có `[[fill:]]`
>    (`vi_du_gate.check_vi_du_ket_luan`).
> 3. *"Phần trên hỏi, phần dưới cho đáp án"* — ô `[[fill:15]]` ở trên mà dòng dưới in trần `25 - 15` là vô nghĩa; khoét
>    luôn chỗ dưới (`check_vi_du_lo_dap_an`).
> 4. *"Tránh để tên điểm bị đường thẳng đè qua"* — `nhan_hinh_gate` đọc TikZ, ước hộp chữ từng nhãn và báo nét cắt qua.
>    Nhãn điểm trên đường tròn đặt RA NGOÀI theo bán kính; số mặt đồng hồ dùng `fill=white` vẽ SAU kim. Dựng hình
>    mới thì tính toạ độ + đặt nhãn bằng máy — `scripts/tikz_geo.py` (lớp `Fig`, tự kiểm bằng chính cổng này), đừng gõ `above right` bằng mắt.
> 5. *"Để đủ khoảng … để học sinh điền"* — chỗ điền trong ĐỀ dùng `[[blank:W]]` (1,1 cm ký hiệu · 2,4 cm biểu thức ·
>    3,2 cm cụm từ), KHÔNG dùng `\ldots\ldots` (in ra chưa tới 1 cm).
> Kèm hai bài học nội dung: **(a)** tính độ dài cung / diện tích quạt thì lời giải chỉ "xác định $R$, $n$ → thay vào
> $l = \frac{n}{360}\cdot 2\pi R$"; câu "góc $n^\circ$ chiếm mấy phần" chỉ để GIẢI THÍCH ở lý thuyết. **(b)** Phiếu phải
> phủ đủ mục SGK: Bài 13 có *tính đối xứng*, Bài 14 có *góc ở tâm – số đo cung* — tra ảnh SGK trước khi soạn, đừng
> chỉ bám thuyết minh cũ. **(c)** BTVN mỗi phiếu có ≥ 1 bài VẬN DỤNG. **(d)** Không để hai bài chỉ khác số (đổi chiều
> dữ kiện hoặc bỏ). **(e)** Dạy thử thấy phiếu dài thì cắt câu, chấp nhận cảnh báo "luyện tập 48′ lệch quỹ 55′" —
> rate 1′/câu NB hình sẵn đang lạc quan so với lớp thật.
> 6. *(Thầy nhắc 27/09/2026)* *"Chưa xuống dòng, trình bày không như HS đi thi"* — `trinh_bay_gate.check_nhip_loi_giai`
>    soi lời giải ví dụ + đáp án bài TH/VD: **mỗi bước một dòng** (`[[br]]`), câu "Vậy …" **dòng riêng**, tính cạnh bằng
>    bình phương phải nêu **"Xét △… vuông tại …, theo định lí Pythagore:"** ngay trước, bỏ nối dài "Do đó / Mặt khác /
>    suy ra" (dùng ⇒), luôn có câu kết "Vậy". Dòng khung điền khuyết dài quá bề ngang thì bẻ bằng `[[br]]$\quad$ `.
>    Bài khung điền khuyết (đề có `[[blank`) chỉ soi ĐỀ, không soi `answer` (đáp án từng ô). Toàn kho còn **862 cảnh báo
>    ở 75 phiếu** (27/09) — chương V 9C đã về 0.
>
> **DẪN DẮT PHIẾU (Thầy 04/11/2026, phiếu 2 ch.V 9C):** *"sao các câu sắp xếp lộn xộn và không nhất quán thế? bài ở dưới
> lại dùng hình ở trên là sao? chọn được bài có hình tương tự không được hả? … tạo thêm thành cổng … dẫn dắt từ dễ đến khó …
> HS lớp C không kịp học, tôi không kịp dạy"*. Cổng [src/validators/dan_dat_gate.py](src/validators/dan_dat_gate.py) — **CHẶN**
> phiếu có đoạn "Đích của buổi học" (khuôn thang dẫn dắt), phiếu cũ chỉ cảnh báo:
> 1. **Mỗi bài một hình riêng** — cấm "dùng Hình 5 ở Bài 5", "tiếp tục với Hình…", "tự trình bày lại Bài 4", trỏ hình bài khác
>    (`check_muon_hinh`). Muốn luyện lại cùng khuôn thì bốc **bài KHÁC có hình tương tự** trong tab phân dạng (đề cuối kì
>    cùng khuôn rất nhiều: Lý Sơn / Cụm 14 / Tân Triều / Ái Mộ đều "tiếp tuyến tại A và C cắt nhau").
> 2. **Dễ → khó** (`check_de_den_kho`): trong một chặng (và trong BTVN) mức không tụt; trong một mạch hình thức đi
>    chọn (trắc nghiệm, Đ/S) → điền khuyết → tự trình bày. Mỗi mạch cùng một nhịp: nhớ → ví dụ → khung bài giải.
> 3. **Khuôn bốn điểm duy nhất** (`check_khuon_bon_diem`): △ABC vuông tại A ⇒ A, B, C cùng thuộc đường tròn đường kính BC —
>    cấm "Gọi … trung điểm", "nửa cạnh huyền", "cách đều" (trừ ví dụ nền có "Ghi nhớ").
> 4. **Điền khuyết bài chứng minh = khung bài giải đi thi** (`check_khung_bai_giai`, cả BTVN): có "hoàn thành bài giải",
>    ≥ 3 dòng, dòng "Vậy …" riêng, **mỗi dòng tối đa một ⇒**.
> 5. Không đặt tiêu đề ngay trước bài BTVN đầu (`check_tieu_de_truoc_btvn`); "Đích của buổi học" phải trỏ đúng bài cuối LT2.
> 5b. **Đề ghi ĐẦY ĐỦ, không xưng hô** (Thầy 04/11/2026): cấm đề cụt "làm tiếp ý b của Bài 7" (ghi lại đủ giả thiết) và lời dặn "em…", "hôm nay", "ở lớp" trong đề (`check_loi_xung_ho`).
> 5c. **Hình nền + HS vẽ tiếp** (Thầy 04/11/2026): hình in cho HS chỉ là nền (tam giác, đường tròn, điểm ngoài đường tròn); `figure.tikz` = hình nền (giữ khung toạ độ hình đầy đủ để có chỗ vẽ), `figure.tikz_gv` = hình đầy đủ chỉ in ở Sổ tay GV; bài khai `ve_tiep` = 2–4 (phút, tuỳ số yếu tố phải vẽ), dòng thuyết minh khai `ve_tiep: {đoạn: phút}`.
> 5d. **Ví dụ: HS vẽ cùng GV** (Thầy 04/11/2026): ví dụ có `figure.tikz_gv` thì phiếu HS in hình NỀN TO (`\figbelow[5cm]{0.5}`), Sổ tay GV in hình đầy đủ; câu đề thêm "Vẽ tiếp vào Hình N các yếu tố còn thiếu theo đề."; phút vẽ cùng khai ở dòng thuyết minh `ve_tiep: {vidu: 2–3}`. Hộp ví dụ không cắt trang được — hình to dễ đẩy hộp sang trang sau, soi ảnh PDF sau khi build.
> 5e. **LUẬT CỨNG: KHÔNG TRÙNG ĐỀ TRONG MỘT PHIẾU** (Thầy 04/11/2026, phiếu 3 ch.V 9C: *"Thêm luật cứng không được trùng"*): mỗi bài và ví dụ bốc một đề gốc khác; câu khung bài giải không chép đề đích hay đề bài khác rồi đổi lời dẫn, đổi tên điểm (`check_khong_trung_de`, chặn phiếu khuôn mới). Luyện cùng khuôn thì bốc ĐỀ KHÁC trong tab Phân dạng. Luật này đè lên cách làm cũ "NB làm trên hình đề đích" và "đề đích chia ý trên lớp, về nhà".
5f. **Hình nền đúng thứ tự vẽ** (Thầy 04/11/2026: *"sao tự dưng HS lại có điểm C rồi? vẽ phải theo thứ tự chứ nhỉ???"*): hình nền chỉ in yếu tố đề cho TRƯỚC bước dựng đầu tiên (Kẻ, Vẽ, Lấy, Gọi, Từ…), không in tiếp tuyến, không nối đoạn đề chưa nhắc (`check_hinh_nen_thu_tu` soi nhãn điểm; đoạn thẳng thừa phải tự soi mắt).
5g. **Ô trống đúng chỗ, đủ dày** (Thầy 04/11/2026: *"điền khuyết của bạn hơi random, và cũng ít phải điền quá"*): ô rơi vào **từ khoá cần nhớ** (tiếp tuyến, cắt nhau, bán kính, đường trung trực, trung tuyến, vuông góc) hoặc **chỗ phải suy ra** (đỉnh góc vuông, đường kính nào). Không khoét ô mà đáp án đã nằm trong đề ý đó hoặc dòng dưới. Ít nhất 6 ô cho 10 dòng (`check_mat_do_o_trong` cảnh báo; chỗ khoét đúng hay sai vẫn phải đọc).
5h. **Góc vuông từ đường kính** (Thầy hỏi bằng chứng 04/11/2026, đã tra ảnh): *SGK Toán 8 KNTT tập 1, Bài 13, tr.66, Nhận xét: "Nếu tam giác có một đường trung tuyến bằng nửa cạnh tương ứng thì tam giác đó là tam giác vuông."* Lời giải viết đủ: `CO là trung tuyến của △BCD` → `OC = OB = OD ⇒ CO = BD/2` → `△BCD vuông tại C`. Không dùng "nội tiếp", "góc nội tiếp chắn nửa đường tròn" trước khi học chương IX.
5i. **Sơ đồ ngược cho phiếu chứng minh** (Thầy 05/11/2026, bản mẫu phiếu 2 ch.V 9C): khai `so_do_nguoc` (mã TikZ) ở ba chỗ. (1) Thẻ Dạng: sơ đồ ngay dưới các bước phương pháp. (2) Ví dụ: sơ đồ trước Lời giải; ô `[[fill:]]` trong sơ đồ trùng ô của lời giải, in đủ là lộ đáp án. (3) Bài HS trình bày vào vở (Luyện tập 1, BTVN): đề, hình, sơ đồ đầy đủ, không khung điền khuyết; `answer` là lời giải đủ; BTVN vẫn `draw: true`. Ô trên cùng là điều cần chứng minh, mũi tên từ ô dưới lên ô trên, ô xám là điều có ngay từ giả thiết, tên điểm đúng theo hình. **Sơ đồ là giàn giáo điền khuyết, bài vẫn là câu TH vì HS còn phải đọc sơ đồ** (`level: 2`, thẻ `[TH]`, sơ đồ thay `hints`); phiếu lớp C có bài theo sơ đồ thì không bắt buộc câu `NB tách TH`. **Phút tính bằng công thức, không theo cảm nhận:** `scripts/phut_so_do.py <phiếu> --ghi` lấy mô hình `phut_chuan_bc`, bỏ phần nghĩ, thêm phần đọc sơ đồ, ghi `phut_so_do` vào bài; dòng thuyết minh khai `phut_so_do: {đoạn: phút}`. Vẽ hình cộng riêng (`ve_tiep`, `draw`).
5j. **Bốc câu phải rõ ý** (Thầy 05/11/2026: *"k thấy bạn ghi là câu a hay b hay cả hai"*): `source_refs` của bài nhiều ý ghi hậu tố `.a`, `.b`; `make ppd-de-xuat` in `(ý a)`, không ghi thì in `(cả bài)`. Sửa thuyết minh xong phải ghi lại cột `Đề xuất thuyết minh` trên tab.
6. **Giờ thực**: câu NB trong khung bài giải tính **`khung_minutes` = 3′/thẻ** (tier_spec), không phải 1′ như trắc nghiệm;
>    dòng thuyết minh khai `khung: true`. Bài đề thi nhiều ý khác mức khai `dang_id: "TH2+VD1"`. Với lớp C **đừng nhồi bài
>    để lấp quỹ 55′** khi giờ thực đã đầy — ghi kịch bản phút thực vào `thoiluong` của thuyết minh.
>
> **PHIẾU BTVN TÁCH RIÊNG (Thầy chốt 04/11/2026):** *"phiếu nào tạo từ giờ cũng sẽ cắt phần BTVN thành phiếu riêng nhé,
> gọi là phiếu BTVN luôn"*. Phiếu khai `btvn_phieu_rieng: true` (khung `new-lesson` bật sẵn; cổng `dan_dat_gate.check_phieu_btvn`
> chặn phiếu khuôn mới quên bật) ⇒ build ra bản thứ tư `…-Phieu-BTVN.pdf` (hộp tiêu đề PHIẾU BÀI TẬP VỀ NHÀ + bài BTVN,
> `components/btvn_rieng.tex.j2`); Phiếu HS KHÔNG còn BTVN; Đáp án GV VẪN giữ BTVN có lời giải; Slide giữ nguyên.
> Phiếu cũ không khai ⇒ bản in không đổi.
>
> **BƯỚC 2a — TẦN SUẤT DẠNG Ý TRONG ĐỀ THẬT (Thầy 04/11/2026):** *"Ví dụ 2 và bài 7 có phải là những bài hay thi … theo
> thống kê thì nó ít thi á? … thêm 1 bước thống kê tỉ lệ các câu VD vào tab phân dạng và ưu tiên bốc các bài đó"*. Trước
> khi chấm T1–T8 chạy `python scripts/thong_ke_dang_vd.py <lớp> <môn> <chương> --json …` (luật dạng ý ở khoá `dang_y`,
> kỹ thuật gắn tay ở `ky_thuat` trong `config/khung-phan-dang/…`); kết quả lên tab "Thống kê dạng <chương>" + 3 cột tra
> cứu ở tab Phân dạng. **Đích/VD của phiếu lấy dạng ≥ 30% đề của kỳ thi; dạng < 20% không làm đích;** T7 = 2/1/0 theo
> ≥30% / 10–30% / <10%. Ch.V Kì I (66 đề): bốn điểm 68%, đẳng thức tích 59%, vuông góc/trung trực 39%, **tiếp tuyến 18%**.
>
> **LỚP C: CÂU VD ƯU TIÊN HAI DẠNG TỈ LỆ CAO NHẤT, NHƯNG VẪN DẠY ĐỦ KIẾN THỨC SGK (Thầy 05/11/2026):** *"Chỉ lấy tỉ lệ cao nhất và cao nhì thôi nhé, HS C k có nhiều thời gian học VD lắm"*, phạm vi *"tất cả Kì 1"*; rồi *"tôi vẫn cần dạy kiến thức cần thiết trong SGK nhé, nên tạm thời cứ để đó"*. Luật chỉ dùng để chọn câu VD, không dùng để cắt kiến thức SGK hay bỏ buổi; khung chương hiện có giữ nguyên, chưa dựng lại phiếu nào vì luật này. Thống kê dạng thì tách theo kỹ thuật: nhãn gộp "Tích 59%" che mất việc khuôn đề Tạ Quang Bửu chỉ 6%.
>
> **ĐỊNH MỨC LỚP 9 HÌNH TẦNG C (Thầy duyệt 04/11/2026):** HS C chậm ~1,5× HS B (mô hình `config/phut_thuc.json` + `scripts/phut_chuan_bc.py`, đối chiếu giờ phòng thi CK1). `tier_spec` tầng C khai `rates_override` riêng: ví dụ 1,5/7/10, trên lớp 2,5/10/16, BTVN 2,2/8,7/14, NB trên hình sẵn 2,5′ (khoá `_quick_minutes` trong rate). Tab Phân dạng có cột phút HS B/C. **Hệ quả: mọi thuyết minh hình 9C cũ (ch. IV, V, IX, X) vượt quỹ buổi** — dựng phiếu mới phải cân theo định mức này.
>
> **HAI KHỐI BẮT BUỘC của phiếu thuyết minh: `kien_thuc_nen` + `thoiluong` (Thầy chốt 19/08/2026).** Thầy hỏi *"sang chat mới soạn lại chương 6 thì có ra đúng output như chương 4, 5 không?"* — trước đó là KHÔNG, vì hai khối này **không cổng nào soi** và khung `new-thuyetminh` cũng không sinh ra ⇒ **70/75 spec lớp 8+9 thiếu**. Nay:
> 1. **`kien_thuc_nen`** — kiến thức LỚP DƯỚI dùng lại (bản mẫu: chương IV có Pythagore $+$ tam giác đồng dạng; chương V có Pythagore $+$ trung tuyến ứng cạnh huyền $+$ đường trung trực). Spec có dòng mà bỏ trống ⇒ **CHẶN**. `goi_y_kien_thuc_nen()` **tự dò trên chính chữ của spec** và in ra nền đang dùng chùa — chạy `make check-tm SPEC=…` là biết phải thêm gì; thứ vốn là nội dung chính của chương (dò trong `title`) thì không gợi ý.
> 2. **`thoiluong`** — mỗi buổi mấy ca $+$ dòng TỔNG đối chiếu số tiết SGK. **CẤM giả định "kiểm tra 15′ đầu buổi"** (Thầy bỏ 19/08/2026: mọi buổi là 1 ca ĐỦ GIỜ) và **dòng TỔNG phải khớp phép cộng** — bản chương V cũ ghi 90+55+75×5 $=$ 520′ mà dòng tổng vẫn để 630′.
> 3. Khung `new-thuyetminh` nay sinh sẵn hai khối kèm TODO, `tests/test_thuyetminh_nen_thoiluong.py` gác 11 test.

> **`make audit` — SOI CẢ KHO, chạy trước mỗi lần giao Thầy (Thầy bắt 2026-08-19).** Thầy hỏi *"sao thuyết minh chương V khác chương IV vậy? chưa tuân thủ quy trình hay là quy trình có vấn đề?"* — hoá ra **quy trình có lỗ thật**: `validate` chỉ soi PHIẾU ĐANG SỬA, nên hai loại hỏng dưới đây không ai thấy, và `sync-drive` thì chép mù lên Drive.
> 1. **BẢN IN LỖI THỜI** — `src/validators/staleness_gate.py` dựng lại `.tex` từ seed bằng template HIỆN TẠI rồi so hash với sidecar `<file>.tex.sha256`. Ba lý do: `noi-dung` (seed/template đã đổi mà chưa build lại → `make rebuild`), `thieu-dau` (build từ thời chưa ghi hash), `mat-nguon` (output mồ côi → `make prune`). **`sync-drive` nay TỪ CHỐI đẩy bản lỗi thời** (`FORCE=1` để vượt). Ca gốc: thuyết minh chương V nằm trên Drive 6 ngày ở bản build 12/08 trong khi renderer sửa 16/08 ⇒ ô "Tên bài"/"Thời lượng" in ra chảy liền một khối thay vì xuống dòng từng gạch đầu dòng.
> 2. ⚠️ **ĐO BẰNG HASH, KHÔNG ĐO `mtime`** — `git stash`/`checkout` sờ vào file là đổi mtime dù nội dung y nguyên; bản đầu đo mtime báo oan ngay 4 phiếu vừa build xong.
> 3. **Thêm luật mới vào cổng thì PHẢI quét lại cả kho ngay** (`make audit`), đừng chỉ sửa phiếu đang làm. Luật "ví dụ = bài giải mẫu" thêm ngày 18/08 mà hôm sau vẫn còn **156 cảnh báo ở 38 phiếu** chưa ai đụng; luật giàn giáo NB làm **38/79 phiếu thuyết minh** trượt cổng mà PDF cũ vẫn nằm trên Drive.

> **VÍ DỤ LÀ BÀI GIẢI MẪU, KHÔNG PHẢI LỜI HƯỚNG DẪN (Thầy chốt 2026-08-18, chấm "Không đạt" cả 4 phiếu chương IV Hình 9C):** _"Phiếu đang cho là ví dụ là cách giải, cách hướng dẫn => Phiếu cần: Ví dụ là bài giải, trình bày chuẩn, làm mẫu"_. Mỗi khối `noted` `variant: "example"` phải viết đúng khuôn HS chép được vào vở:
> 1. **Đề** (`\textbf{Ví dụ N.} …`) $\to$ **tiêu đề `{\sffamily\bfseries\color{brand}Lời giải}` trên DÒNG RIÊNG** $\to$ **mỗi phép tính một dòng thụt lề** `\hspace*{1.4em}` $\to$ **câu "Vậy …" kèm đơn vị**.
> 2. **Bỏ lời bình giảng xen giữa bài giải** ("$AC$ là cạnh góc vuông đối với góc $B$, $BC$ là cạnh huyền nên…"). Phần dạy *cách nghĩ* để ở khối Kiến thức cần nhớ hoặc `teacher_note`, không trộn vào lời giải.
> 3. **Cấm ví dụ trỏ sang ví dụ khác thay cho lời giải** ("vẫn đúng ba bước như Ví dụ 2, chỉ thay bằng cặp tam giác khác") — phải trình bày trọn vẹn từng ý a), b), c).
> 4. Cổng `check_vi_du_style()` (trong `sgk_style_gate`) gác ba luật trên. **Cổng cũ chỉ soi block `problem`** nên ví dụ trôi tự do suốt nhiều tháng — sửa ví dụ xong nhớ chạy `validate`.
> 5. **KHÔNG gọi tên cạnh đối / cạnh kề / cạnh huyền trước khi viết tỉ số** (Thầy chốt 2026-08-18): *"trong bài thi chỉ cần xét tam giác vuông là nói được tỉ số lượng giác luôn"*. Viết `Xét tam giác $ABC$ vuông tại $A$, ta có: $AC = BC\cdot\sin B = \ldots$`, KHÔNG viết *"$AC$ là cạnh đối của góc $B$ nên…"*. Cũng không ghi $\dfrac{\text{cạnh đối}}{\text{cạnh huyền}}$ trong một phép TÍNH — cách viết đó chỉ dùng khi nêu định nghĩa. **Luật này áp cho cả LỜI GIẢI từng bài trong Sổ tay GV**, không riêng ví dụ; cổng `check_goi_ten_canh()` gác. Ngoại lệ: câu NB mà chính ĐỀ hỏi *"cạnh đối của góc $B$ là cạnh nào?"* thì đáp án đương nhiên phải gọi tên. Chuẩn để đối chiếu là **đáp án ngân hàng đề** (`inputs/refs/de-thi/`): `$\tan\alpha = \frac{325}{600} \implies \alpha \approx 28^\circ$`.
> 5. **Bẫy bố cục:** ví dụ CÓ HÌNH nằm trong `minipage` nên KHÔNG cắt trang được; ví dụ dài đứng sau ví dụ ngắn sẽ bỏ trắng nửa trang. Xếp ví dụ NGẮN trước, và trong cột hẹp `0.58` thì tách "suy ra …" ra dòng riêng cho khỏi ngắt dòng xấu.

> **VÍ DỤ MẪU NẰM TRONG PHẦN LUYỆN TẬP (SONG SONG VỚI BÀI TẬP) CHO PHIẾU B+C (Thầy chốt 08/09/2026):**
> 1. **Không dồn các khối Ví dụ mẫu (`variant: "example"`) thành một chuỗi ở Chặng 2 (Kiến thức cần nhớ).** Chặng 2 chỉ giữ lại định nghĩa, công thức cốt lõi, bảng tóm tắt, bẫy điểm (`callouttrap`), đích thi vào 10 (`callouttarget`).
> 2. **Chuyển các khối Ví dụ mẫu xuống Chặng 3 (`practice1`) hoặc Chặng 4 (`practice2`), đặt ngay trước nhóm bài tập của dạng bài đó.**
> 3. **Luồng sư phạm song song trên lớp:** GV giảng và phân tích bài giải mẫu trong khung `VÍ DỤ MẪU` $\to$ HS áp dụng làm ngay các bài tập tương tự của dạng đó $\to$ tiếp tục sang dạng bài kế tiếp.

> **BỘ ĐỀ ÔN TẬP + ĐỀ KIỂM TRA (Thầy chốt 01/10/2026) — quy trình 9 bước ở [docs/quy-trinh-bo-de-on-tap.md](docs/quy-trinh-bo-de-on-tap.md)** (kho đề Hà Nội → OCR → bỏ đề lệch KNTT → thống kê dạng → khung theo đề trường → lời giải đi thi → khung đề tháng → cổng + soát PDF → Drive). Cổng [src/validators/loi_giai_thi_gate.py](src/validators/loi_giai_thi_gate.py) **CHẶN** mọi tài liệu `theme: de_thi` có: dấu ⇔ trong lời giải (*"HS k được dùng, chỉ đơn giản là xuống dòng"*), hệ thức lượng dùng trực tiếp (*"phải chứng minh tam giác đồng dạng"*), "Vẽ hình đúng" mà không kèm hình. Chép đề từ **ẢNH** đề gốc, không từ ngân hàng `exams/*.json` (còn câu chép sai). Góp ý về chữ thì chỉ sửa chữ — **không đụng template**.
>
> **ĐỀ ÔN PHỦ HẾT DẠNG DỄ (Thầy 12/11/2026):** mỗi đề ôn có đủ dạng dễ (≥50% ý NB/TH) xuất hiện ở ≥30% đề thật; cả bộ ôn có đủ dạng dễ ≥10% (và ≥2 đề). Khung dạng dựng từ đề thật đọc từng ý (Gemini bóc), không dùng danh sách định sẵn + regex. Cổng `scripts/phu_dang_gate.py --khoi N` phải sạch trước khi build bộ đề ôn. Chi tiết: docs/quy-trinh-bo-de-on-tap.md Bước 5.

> **LUẬT CỨNG VỀ VÍ DỤ MẪU VÀ GỢI Ý (Thầy chốt 21/09/2026, khi chấm 7 phiếu chương V Hình 9B — _"Lỗi ví dụ giống hệt bài · Lỗi ví dụ không đi cùng bài"_).** Cổng [src/validators/vi_du_gate.py](src/validators/vi_du_gate.py) gác đủ 6 luật dưới đây, chạy trong `validate` lẫn `make audit` — **soạn phiếu mới là phải theo, khỏi chờ nhắc lại**:
> 1. **VÍ DỤ KHÔNG ĐƯỢC GIỐNG HỆT BÀI.** Cấm chép đề của bài rồi đổi số/đổi tên điểm. Ví dụ phải **cùng DẠNG nhưng khác CẤU HÌNH**: đổi **chiều dữ kiện** (bài cho $R$ và dây để tìm khoảng cách thì ví dụ cho khoảng cách và dây để tìm $R$), hoặc đổi **bối cảnh** (bài là hồ nước thì ví dụ là mặt bàn), hoặc đổi **thứ phải tìm**. Cổng `check_vi_du_trung_bai` so đề sau khi bỏ số, giống $\ge 75\%$ là trượt.
> 2. **VÍ DỤ PHẢI ĐI CÙNG BÀI.** Mỗi ví dụ đứng **ngay trước nhóm bài của đúng dạng đó**, không được dồn 2–3 ví dụ thành chuỗi rồi mới tới bài, cũng không để ví dụ ở chặng này mà bài của nó ở chặng khác. Thiếu chỗ thì **chuyển ví dụ sang chặng có bài** (như Ví dụ 4 phiếu 3 & 6 chương V). Cổng `check_vi_du_di_cung_bai`.
> 3. **VÍ DỤ LÀ BÀI ĐIỀN KHUYẾT** (Thầy chốt cùng ngày: _"Fix lại các ví dụ để thành bài điền khuyết"_). Vẫn đủ khuôn đề $\to$ "Lời giải" $\to$ từng dòng thụt lề $\to$ "Vậy …", nhưng **các mắt xích then chốt và đáp số ở câu "Vậy" để trống cho thầy trò cùng điền**. Dùng token **`[[fill:đáp án]]`**: phiếu HS và slide in ô gạch, **Sổ tay GV in sẵn đáp án** (gạch chân màu brand) — đừng dùng `[[mblank]]` nữa vì nó làm `guide.pdf` trắng đáp án. Ô rộng tự tính theo độ dài đáp án, ép tay bằng `[[fill:đáp án|1.3cm]]`. Cổng `check_vi_du_dien_khuyet` đòi $\ge 2$ ô mỗi ví dụ.
> 4. **CÂU THÔNG HIỂU: phiếu luyện tập chương CÓ gợi ý, phiếu ôn tập GK/CK BỎ gợi ý.** Mọi bài `level: 2` của phiếu luyện tập (kể cả BTVN) phải có `hints` định hướng — hỏi chứ không gọi tên công cụ (Polya §17). Phiếu ôn giữa kì / cuối kì và đề kiểm tra thì ngược lại: **bỏ sạch `hints`** để HS tự làm như đi thi. Cổng `check_goi_y_thong_hieu` nhận loại phiếu theo slug/tiêu đề/`theme`.
> 5. **CÂU VẬN DỤNG trong phiếu luyện tập chương phải CÓ ví dụ mẫu** cùng dạng đứng trước nó (ngoài `quy_trinh` in tại bài).
> 6. **Hai bẫy kỹ thuật đã vấp, cổng gác sẵn:** (a) ô `[[fill:…]]` nằm **trong** `$…$` thì đáp án **không được bọc `$`** (math lồng math $\Rightarrow$ Tectonic chết "Missing } inserted") — `check_fill_math_long_nhau`; (b) **sửa đề ví dụ thì phải sửa cả nhãn số trên hình** (viết lại đề mà quên hình là đề một đằng hình một nẻo) — `check_so_tren_hinh_vi_du`.

> **BẢN MẪU CHUẨN = `inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/phieu-1-do-dai-cung-dien-tich-quat-vanh-khuyen.json`**
> (phiếu 1 chương V 9C bản 2, Thầy đã duyệt; bản mẫu cũ 24/09/2026 là phiếu 1 của bản 1 — bản 1 đã xoá khỏi repo 03/11/2026, xem git lịch sử nếu cần). Soạn phiếu mới thì MỞ FILE ĐÓ RA XEM
> trước, đừng chép phiếu cũ. Bảy luật dưới đây rút từ chính lần dựng lại đó (luật 8–9 thêm 24/09); bốn luật đầu
> đã thành cổng `trinh_bay_gate` (chạy trong `validate`), ba luật sau người phải tự giữ.
>
> 1. **NHỊP LỜI GIẢI = ĐI THI.** Nêu **cấu hình** (mệnh đề cụt) → `\Rightarrow` → **chuỗi
>    đẳng thức** → **dừng**. Thầy đưa mẫu: *"chỉ cần xét tam giác vuông ABC, trung tuyến AM
>    / Suy ra AM = 1/2 BC = MB = MC / Đó thế thôi."*
>    ✅ `Xét $\triangle ABC$ vuông tại $A$, trung tuyến $AO$.[[br]]$\Rightarrow AO = \dfrac{BC}{2} = OB = OC$.`
>    ❌ "Vì △ABC vuông tại A nên AO là đường trung tuyến ứng với cạnh huyền, suy ra… Do đó…
>    Mặt khác… Vậy…" — cấm `Do đó`, `Mặt khác`, `Như vậy`, cấm giải thích định nghĩa
>    ("cạnh huyền là cạnh đối diện góc vuông"). Nhưng **đừng nhảy cóc căn cứ**: mỗi bước
>    suy luận vẫn phải có lý do NGẮN đi kèm. Chuẩn đối chiếu = **barem đề thi thật** ở
>    `inputs/refs/de-thi/lop-9/exams/*.json` (trường `dap_an`), đừng tự nghĩ ra độ dài.
> 2. **KHUNG ĐIỀN KHUYẾT PHẢI CÙNG NHỊP VỚI VÍ DỤ MẪU**, và **ô trống phải bắt ÁP DỤNG
>    CÔNG THỨC, không phải bấm máy.** Thầy: *"HS gần như chỉ bấm máy tính, kp áp dụng công
>    thức hay điền cạnh… bạn làm điền khuyết như thế này k nhất quán với cách trình bày mẫu
>    của ví dụ hay như HS đi thi!"*
>    ❌ `BC^2 = AB^2 + AC^2 = 6^2 + 8^2 = ……` rồi tách riêng ý `Suy ra BC = …… cm`
>    ✅ `BC^2 = …… = …… \Rightarrow BC = …… cm` — HS tự viết $AB^2+AC^2$.
>    Chuỗi tính bán kính phải ĐỦ: gọi trung điểm → xét tam giác vuông, trung tuyến nào →
>    các điểm cùng thuộc đường tròn → mới suy ra $R$.
> 3. **`answer` và `solution` KHÔNG được cùng nội dung** — Sổ tay GV sẽ in lời giải HAI LẦN.
>    Bài chỉ cần một. (`answer` = đáp án gọn một dòng; `solution` = lời giải đầy đủ.)
> 4. **PHIẾU HÌNH HỌC: chặng Kiến thức cần nhớ PHẢI CÓ HÌNH** — mỗi mục lý thuyết kèm một
>    hình, chèn bằng block `figure` đặt ngay sau mục. Caption viết MÔ TẢ, KHÔNG đánh số
>    "Hình N" (dãy số đó dành cho bài tập).
> 5. **KHÔNG CHỪA DÒNG KẺ** — HS trình bày vào VỞ. Bỏ hết `writelines` (kể cả `count: 0`,
>    nó vẫn sinh `\vspace{5mm}`); chỉ giữ `variant: "draw"` là khung HS tự vẽ hình.
> 6. **THỨ TỰ CỐ ĐỊNH: đề bài → HÌNH → phương án / ý điền khuyết.** Khai `options` và
>    `figure` thành TRƯỜNG, đừng gõ `\parbox`/`\makebox` vào `statement`.
> 7. **GIỮ NGUYÊN DIỆN MẠO** (Thầy bác ba lần khi tôi tự lột): khung viền trang, watermark,
>    hộp tiêu đề, thanh hành trình, hộp chặng có huy hiệu màu, **hộp ví dụ đóng khung**,
>    chân trang đỏ, chữ nền 12pt. *"màu thì vẫn cần để"*. Muốn đổi diện mạo thì HỎI TRƯỚC;
>    chê bố cục thì sửa CÁCH TỔ CHỨC NỘI DUNG, đừng đụng khung.
>
> 8. **MỖI DẤU ⇒ PHẢI TRUY NGƯỢC ĐƯỢC VỀ GIẢ THIẾT HOẶC ĐỊNH LÍ SGK KNTT** (Thầy bác phiếu 2
>    ch.V 9C hai lần ngày 24/09/2026: *"Có những cái k từ giả thiết mà bạn vẫn suy được ra"*,
>    rồi *"Vuông góc đâu có suy ra được luôn H là trung điểm đâu?"*). Hai họ lỗi:
>    - **Dùng điều ĐỀ KHÔNG CHO** vì nhìn hình thấy hiển nhiên ("D là điểm thấp nhất ⇒ O, H, D
>      thẳng hàng"; "K là trung điểm ⇒ xét △OMK vuông tại K"). Thiếu dữ kiện thì **sửa ĐỀ**
>      ("bán kính OD ⊥ AB tại H", "kẻ OK ⊥ MN tại K"), đừng lách trong lời giải; điều đọc từ
>      hình (thứ tự điểm) thì ghi "(Hình N)".
>    - **Dùng định lí sách CŨ mà KNTT không có.** KNTT 9 Bài 14 chỉ có "đường kính là dây lớn
>      nhất" — KHÔNG có "đường kính ⊥ dây ⇒ qua trung điểm", KHÔNG có "dây bằng nhau ⇔ cách đều
>      tâm". Mỗi lần dùng phải viết: `OA = OB = R ⇒ △OAB cân tại O; OH ⊥ AB ⇒ OH là đường cao
>      đồng thời là trung tuyến ⇒ H là trung điểm AB` (chiều ngược: trung tuyến đồng thời là
>      đường cao). "Cách đều tâm" chỉ là hệ quả của OH² = R² − AH². Nghi ngờ định lí nào thì
>      **tra ảnh SGK** `inputs/refs/sgk/lop-9/` trước khi dùng.
>      Đã tra sẵn (tập 1, tr. 87–107): Bài 16 có vị trí theo $d$–$R$, "tiếp tuyến ⊥ bán kính tại
>      tiếp điểm", Định lí 1 (dấu hiệu tiếp tuyến), Định lí 2 (hai tiếp tuyến cắt nhau); Bài 17
>      có bảng vị trí hai đường tròn và "tiếp điểm nằm trên đường nối tâm" — KHÔNG có "đường nối
>      tâm là trung trực của dây chung". **Hệ thức lượng** ($AB^2 = AH \cdot AO$,
>      $BH = \frac{AB \cdot OB}{AO}$) KNTT không cho dùng thẳng: chứng minh bằng tam giác đồng dạng
>      (lớp 8), tính đường cao qua hai lần diện tích. Căn cứ lớp dưới dùng được: tính chất
>      đường trung trực (lớp 7), trung tuyến ứng cạnh huyền, Pythagore đảo, tam giác đồng dạng.
>    Cổng `check_trinh_bay` (f) cảnh báo hai mẫu định lí trên; lỗi "dùng điều đề không cho"
>    thì cổng KHÔNG bắt được — phải đọc lại từng lời giải trước khi trình.
> 10. **ĐỔI CÁCH DẠY THÌ SỬA THUYẾT MINH TRƯỚC, RỒI MỚI DỰNG PHIẾU** (Thầy hỏi 24/09/2026:
>     *"bạn cập nhật file thuyết minh rồi mới cập nhật về các file khác á chứ?"*). Lần đó tôi làm
>     ngược: dựng lại 7 phiếu theo luật 8 rồi chỉ vá số câu trong `thuyet-minh.json` ⇒ mục
>     `lythuyet` vẫn ghi định lí Thầy vừa bác, `vidu` còn liệt kê ví dụ đã bỏ, và bản đó đã lên
>     Drive. Thứ tự đúng: sửa `lythuyet` · `vidu` · `dang_vd` · `kienthuc_nb` · `kien_thuc_nen` ·
>     `loisai` · câu chữ `rows[].dang` → `make thuyetminh` → dựng phiếu bám theo → đẩy Drive.
>     Trước khi đẩy, `pdftotext` bản thuyết minh và grep lại đúng những cụm vừa bị bác.
> 9. **ĐỀ NGẮN DÍNH CỨNG VỚI HÌNH.** Template tự dùng `\figbelowkeep` (`\nobreak`) cho đề
>    < 200 ký tự để đề không nằm cuối trang còn hình trôi sang trang sau; đề dài vẫn
>    `\figbelow` phạt mềm. Test `test_de_ngan_dinh_cung_voi_hinh_de_dai_phat_mem`.
>
> **Ba bẫy kỹ thuật đã làm gãy build trong phiên đó** (cổng gác `\par`, hai cái sau tự nhớ):
> (a) lệnh LaTeX trần dính chữ Việt — `\parĐáp`, `\bfseriesBán` ⇒ luôn viết `\par{}`,
> `\bfseries{}`; lệnh kết bằng `}` như `\color{brand}` thì an toàn.
> (b) ô `[[fill:…]]` nằm TRONG `$…$` thì đáp án **không được bọc `$`** (math lồng math).
> (c) **sửa đề thì phải sửa cả nhãn số trên hình**, và nhãn hình không được chồng nhau —
> tâm $O$ nằm ngay trên đoạn ghi số thì đừng đặt cả hai nhãn cùng `below`.
>
> **Căn trang trong form hộp thì QUÉT LƯỚI, đừng vặn tay.** Hộp callout là `tcolorbox` lồng
> trong hộp chặng nên mất `breakable` ⇒ mỗi hộp là một khối cứng, việc lấp trang **nhạy và
> hỗn loạn** (đổi lề trong hộp 2pt là lật một trang). Cách làm: đo bằng raster (`pdftoppm
> -gray` + parse PGM P5), lấy TỔNG ĐÁY TRỐNG làm hàm mục tiêu, quét lưới rồi chọn điểm
> GIỮA vùng ổn định. `\stageneedspace` ĂN THEO KHUNG — đổi cỡ chữ / bỏ dòng kẻ / thu sơ đồ
> là phải dò lại. ⚠️ Đừng dùng `print_gate` để dò: luật "tiêu đề mồ côi" đếm ký tự dưới đầu
> mục nên chặng có DÒNG PHỤ ĐỀ thì cổng im dù sơ đồ đã rớt trang — phải tra xem chữ CỦA
> SƠ ĐỒ có cùng trang với tiêu đề không.

> **CẤM CHỮ THỪA trong mọi thứ Thầy/HS đọc (Thầy chốt 2026-07-27: _"Luyện tập thôi chứ luyện tập vừa sức Bài I ????"_)** — áp cho cả `dang` của spec lẫn `statement`/`title`/`eyebrow`/`teacher_note`/tiêu đề phần của phiếu:
> 1. **Cấm nhãn tự khen / tự xếp hạng**: "vừa sức", "vừa sức Tầng C", "trọn bộ", "tổng hợp", "ăn trọn 2 điểm".
> 2. **Cấm thuật ngữ nội bộ của engine lọt ra bản in**: "16 dạng NB 1 bước", "bóc tách", "cầu nối Lớp 8", "(Dạng NB 1 bước)". Nội dung nối lớp dưới thì viết thẳng "Lớp 8 $\to$ Lớp 9".
> 3. **Câu lệnh chỉ nói VIỆC PHẢI LÀM**, không nhắc lại công thức vốn là đáp án của chính câu hỏi: "Thu gọn tử thức sau quy đồng $(\sqrt x+a)+(\sqrt x-a)=2\sqrt x$:" $\to$ "Thu gọn tử thức:".
> 4. **Soi lại trên BẢN IN**, không chỉ trên JSON: `pdftotext <file>.pdf - | grep -iE "vừa sức|ăn trọn|bóc tách|1 bước NB|trọn bộ|16 dạng|cầu nối"`.
> 5. **Sửa chữ xong phải build lại ĐỦ 3 bản** (`build-folder`, không dùng `--only handout`) — nếu không `guide.pdf` và `slide.pdf` vẫn giữ nguyên chữ cũ. Dọn luôn thư mục `outputs/` mồ côi của phiếu đã xoá, kẻo Thầy mở nhầm bản cũ.
> 6. **Tên PDF đầu ra TỰ NÓI RA MÌNH LÀ BÀI GÌ** (Thầy chốt 06/09/2026, mở rộng 12/09/2026, code ở [src/exporters/ten_file.py](src/exporters/ten_file.py)):
>    - Định dạng chuẩn: `<khối><tầng>[-<tuần/thời_gian>]-<tên_bài_hoặc_ý_nghĩa_phiếu>-<bản_in>.pdf`.
>    - Ví dụ phiếu tuần: `Toan8B-Tuan10-On-tap-hinh-binh-hanh-hinh-chu-nhat-Phieu-HS.pdf`.
>    - Ví dụ đề kiểm tra / chuyên đề: `Toan9C-De-kiem-tra-thang-9-tren-lop-Phieu-HS.pdf`, `Toan9C-De-kiem-tra-thang-9-btvn-Phieu-HS.pdf`, `Toan9C-Ma-tran-va-dap-an-thang-9-tren-lop-Dap-an-GV.pdf`.
>    - Ba bản in: `Phieu-HS` (handout) · `Dap-an-GV` (guide) · `Slide`. TUYỆT ĐỐI KHÔNG lùi về tên mù mịt kiểu `ca-01-handout.pdf` khi thư mục đã có tên bài rõ ràng.
>
> 7. **LUẬT CỨNG: TUYỆT ĐỐI CẤM DÙNG "PHIẾU A", "PHIẾU B" (Thầy chốt 12/09/2026):**
>    - **Bỏ hoàn toàn** tiền tố `phieu-a-`, `phieu-b-`, `phieu-c-`, `phieu-d-` ở tên file seed và slug. Tên file seed phải đặt **đúng theo tên bài hoặc ý nghĩa của phiếu** (ví dụ: `de-kiem-tra-thang-9-tren-lop.json`, `de-kiem-tra-thang-9-btvn.json`, `ma-tran-va-dap-an-thang-9-tren-lop.json`).
>    - **Trong nội dung phiếu** (title, eyebrow, header, rubric, teacher_note): Nếu cần phân biệt các phiếu/ca thì chỉ dùng **"Phiếu 1"**, **"Phiếu 2"** (ví dụ: `Đề kiểm tra tháng 9 — Phiếu 1`, `LỚP 9C • PHIẾU 1 (ĐỀ TRÊN LỚP)`, `LỚP 9C • PHIẾU 2 (ĐỀ BTVN)`), hoặc gọi đúng bản chất ("Đề trên lớp", "Đề BTVN").

> **QUY TRÌNH & DẠNG BÀI SOẠN PHIẾU TIỂU HỌC (LỚP 3, LỚP 5 — Thầy chốt 2026-07-30):**
> 1. **Cấu trúc Mạch bài Tiểu học (Khám phá $\to$ Khái niệm $\to$ Luyện tập 1 $\to$ Luyện tập 2 $\to$ BTVN):**
>    - *Chặng 1 (Khám phá):* Mở màn thực tế bằng tình huống hình ảnh hấp dẫn. KHÔNG cho bài tập giải luôn trong phần Khám phá.
>    - *Chặng 2 (Khái niệm):* Đi thẳng vào lý thuyết trọng tâm SGK (bản chất khái niệm, so sánh đại lượng gấp/kém bao nhiêu lần, Bảng đơn vị đo chuẩn SGK, 2 quy tắc vàng gấp 100 lần và $\frac{1}{100}$, sơ đồ TikZ mũi tên $\xrightarrow{\times 100}$ xuôi chiều sang phải & $\xleftarrow{: 100}$ ngược chiều sang trái).
>    - *Chặng 3 (Luyện tập 1):* Bài tập nhận biết, đọc/viết số đo, bài chọn đơn vị đo phù hợp với đối tượng thực tế.
>    - *Chặng 4 (Luyện tập 2):* Bài tập biến đổi phức hợp, phép tính số đo diện tích, so sánh 2 hình/khu vực có số đo ghi ở giữa, bài toán thực tế có lời văn (tính tiền mua gỗ làm kệ sách, lát sàn, sơn tường, sản lượng).
>    - *Chặng 5 (Tổng kết & BTVN):* Sơ đồ tư duy $+$ Bài tập về nhà có đủ các bài tương tự 1-1 với bài học trên lớp.
> 2. **Quy chuẩn Trình bày Dạng bài Nối 2 Cột (Matching table):**
>    - Trình bày dạng bảng 2 cột `\begin{tabular}{p{5.5cm} @{\hspace{3cm}} p{4.5cm}}` với Cột A (Đối tượng/Giá trị) bên trái, Cột B (Số đo/Kết quả) bên phải và đảo thứ tự đáp án.
>    - **KHÔNG tạo cột "Nối" đóng khung ở giữa** (để khoảng trắng rộng $3\text{ cm}$ giữa 2 cột cho HS dùng thước kẻ nối).
>    - **BỎ HOÀN TOÀN `writelines` (dòng ô ly)** bên dưới bài toán dạng nối vì HS làm bài bằng cách nối thẳng trên bảng, không viết xuống dưới.
>
> 3. **LUẬT CỨNG ĐỀ THI & PHIẾU TIỂU HỌC: LÀM TRỰC TIẾP VÀO ĐỀ + LƯỚI Ô LY RỘNG RÃI + GỌN TRONG ĐÚNG 4 TRANG A4 (TỜ ĐÔI A3) (Thầy chốt 08/11/2026):**
>    - **Làm bài trực tiếp vào đề:** Khác với THCS, học sinh Tiểu học (Lớp 1–5) làm bài trực tiếp vào đề (`Em làm bài ngay vào đề.`).
>    - **Bắt buộc có lưới ô ly (`variant: "oly"` / `\olyline`):** Mọi bài tự luận bắt buộc chèn lưới ô ly caro nhỏ $2{,}5\text{ mm}$ bên trong ô vuông lớn $10\text{ mm}$.
>    - **Đảm bảo không gian viết bài rộng rãi cho HS tiểu học:** Học sinh tiểu học chữ to, đặt tính phép tính số thập phân (cộng, trừ, nhân, chia) kéo dài nhiều dòng; bài toán lời văn 2 bước cần 6–8 dòng; toán tư duy cần 5–6 dòng. Cấm ép khung ô ly quá bé khiến học sinh thiếu chỗ viết.
>      * *Bài 1 (Đặt tính rồi tính — 1,0đ):* Đề in 2 dòng gọn, phía dưới là **khung ô ly cao $12\text{ cm}$ (`count: 12`)** phủ kín nửa dưới trang cho HS đặt tính thẳng cột 4 phép tính.
>      * *Bài 2 (Tính giá trị / Phân số — 1,0đ):* Khung ô ly cao $4\text{ cm}$ (`count: 4` = 16 dòng caro).
>      * *Bài 3 (Viết số đo thích hợp vào chỗ chấm — 1,0đ):* 4 ý chia 2 cột điền thẳng vào chỗ chấm `\dots\dots\dots\dots` (không tốn ô ly).
>      * *Bài 4 (Bài toán lời văn thực tế hình học/sản lượng — 2,0đ):* Khung ô ly cao $8\text{ cm}$ (`count: 8` = 32 dòng caro) cho 2 lời giải, 2 phép tính và đáp số.
>      * *Bài 5 (Bài toán tư duy nâng cao M3 — 1,0đ):* Khung ô ly cao $6\text{ cm}$ (`count: 6` = 24 dòng caro).
>      * Cuối đề: `\nopagebreak\centerline{\textbf{--- HẾT ---}}` và lời dặn dò `Em nhớ đọc lại bài trước khi nộp nhé. Chúc em làm bài thật tốt!`.
>    - **CĂN CHỈNH VỪA KHÍT ĐÚNG 4 TRANG A4 (1 TỜ ĐÔI A3 GẬP ĐÔI):** Bản in HS (`Phieu-HS.pdf`) BẮT BUỘC đạt **đúng 4 trang (Pages: 4)**:
>      * *Trang 1 (Bìa trước):* Top Card + Khung Điểm/Nhận xét + Phần I Trắc nghiệm 6 câu đầu tiên (Câu 1 đến Câu 6).
>      * *Trang 2 (Mặt trong trái):* Trắc nghiệm Câu 7, 8 + Phần II Tự luận Bài 1 kèm khung ô ly cao 12 cm.
>      * *Trang 3 (Mặt trong phải):* Bài 2 (ô ly 4 cm) + Bài 3 (điền chỗ chấm) + Bài 4 (ô ly 8 cm).
>      * *Trang 4 (Bìa sau):* Bài 5 (ô ly 6 cm) + Dòng Hết + Lời dặn dò sư phạm.
>      * Ma trận đề theo Thông tư 27 (M1 35% - M2 40% - M3 25%, 40 phút, thang 10 điểm, chỉ lấy SGK Kết nối tri thức).

> **NGÂN HÀNG ĐỀ có band + phút (2026-06-21):** mỗi câu trong `inputs/refs/de-thi/lop-9/exams/*.json` nay gắn `band` (NB/TH/VD/VDC) + `phut` (giờ HS làm, ước) — AI chấm theo Bloom, cờ `_band_auto`/`_phut_auto` để Thầy rà (LƯU Ý: **điểm KHÔNG suy ra giờ** — câu cực trị 0,5đ vẫn ~13′). Công cụ: `make exam-check` (gác Σdiem/band/phut/trùng id), `make exam-report` (phút thực vs rate card), `make exam-weights` (sinh `exam-weights.json` — trọng số tần suất dạng = ty_le_de×diem_tb, để biết dạng nào đáng nhiều giờ). Spec có thể trỏ `source_refs` vào id câu bank → `thuyetminh_gate` cảnh báo nếu câu lệch band ≥2 mức. Tool ngân hàng: `scripts/exam_annotate.py` + `scripts/seed_exam_bands.py` (rubric chấm).

## Luật CỨNG độc lập công cụ — chạy `validate`

Dù bạn là Claude, Codex, Antigravity, Copilot hay người không dùng AI: mọi luật kiểm được tự động đều nằm trong **code Python**, không phải prompt. Chỉ cần chạy `python -m src.main validate <file.json>` (và `python -m pytest`) là nhận **cùng một bộ gác cổng** (sanitizer/schema/difficulty/visual_linter/gradient + SymPy). **Bắt buộc** validate sạch trước khi `approve`/`build`. Các nguyên tắc dưới đây là phần _con người/tác nhân_ phải tự giữ (validator không soi được).

## Bước 0 mỗi chương — NGÂN HÀNG BÀI trên Google Sheets (BẮT BUỘC trước thuyết minh, Thầy chốt 22/10/2026)

Thuyết minh/phiếu **chỉ bốc bài từ tab "Phân dạng" của chương** (sheet dùng chung `1ucQH5yw…2LNOM`, chỉ đụng tab mình). Chi tiết + mẫu prompt agent: **[docs/quy-trinh-ngan-hang-chuong.md](docs/quy-trinh-ngan-hang-chuong.md)**. Tóm tắt:

```bash
# 0. viết khung chương: config/khung-phan-dang/<grade>-<subject>-chuong-NN.json (chép mẫu chương V)
make bank-giao G=lop-9 S=hinh-hoc C=5     # 1. kiểm kê MỌI file inputs + sinh prompt agent cho từng việc
#                                            2. mỗi việc một subagent (song song) đọc ẢNH → ban-ghi/*.json + log/*.txt
make bank-gop  G=lop-9 S=hinh-hoc C=5     # 3. soát + gán phiếu theo khung + nén, chia khối ghi Sheets (CHẶN file chưa mở)
#                                            4. ghi: 1 khối/subagent → find-replace.json → sort.json (connector Sheets)
make bank-doi-chieu RAW=… G=… S=… C=…     # 5. so tab từng ô với bản gộp → chụp snapshot vào repo
make du-bai GRADE=lop-9 SUBJECT=hinh-hoc CHUONG=5 SO_PHIEU=6   # 6. đủ bài chưa — THIẾU thì thêm nguồn vào khung, về 1
#                                            7. ĐỦ ⇒ thuyết minh theo QUY TRÌNH PHÂN DẠNG (A–D dưới)
```

**Quy trình tạo phiếu thuyết minh theo phiếu phân dạng (sếp chốt 30/10/2026, tab "Quy trình tạo phiếu TM theo PPD"):**
A) phân loại từng câu trên tab, cột "Phân loại câu": NB kiến thức cũ / NB của phiếu / NB tách TH / TH của phiếu / TH ghép VD (+ chụp ảnh hình vào `…/chuong-NN/hinh/`) →
B) chạy thử thuyết minh, sinh **VD → TH → NB**, mỗi câu TH tự sinh câu `NB tách TH` cùng bài gốc; `make ppd-de-xuat RAW=… SPEC=…` ra cột "Đề xuất thuyết minh" ghi lên tab →
C) đọc đề xuất từ VD (VDC) → TH → NB, bỏ câu không hay, thay câu (AI gợi ý nếu chưa có) và ghi mã câu thay vào cột Ghi chú →
D) chạy lại thuyết minh. Cổng `check_nb_theo_ppd`: `NB tách TH` ≈ 30–40% câu NB (cảnh báo), phải liên kết câu TH (cảnh báo), **lớp C bắt buộc có `NB tách TH` + `NB kiến thức cũ`** (chặn khi chương có tab). Chi tiết: docs/quy-trinh-ngan-hang-chuong.md.
E) **Quy ước màu sắc chuẩn trên Google Sheets (Thầy chốt 30/10/2026):**
   - **Cam nhạt (`#FCE4D6`)**: câu mức `VD`/`VDC` (đỉnh leo dốc) hoặc câu `Ưu tiên 4` (cảnh báo không chọn).
   - **Vàng kem (`#FFF2CC`)**: cột `THẦY CHỌN` (vùng Thầy nhập: Bỏ / mã thay / ghi chú).
   - **Xanh lá nhạt (`#E2EFDA`)**: cột `CHỐT` (máy tự tính) và các câu đang được chọn vào phiếu (câu dự phòng để trắng).
   - **Tím nhạt Lavender (`#EDE7F6`)**: câu `NB kiến thức cũ`.
   - **Vàng tươi (`#FFE699`)**: mã câu mới soạn (`MỚI·...`, `ch...-lt...`) hoặc câu tách ý con (`·nb1`, `·th1`).
   (Xem chi tiết bảng màu tại docs/quy-trinh-ngan-hang-chuong.md).

**Cấm lọc bằng từ khoá rồi bỏ file 0 hit** (22/10 sót 12 bài/10 đề thi thử ở chương V) — `bank-gop` chặn file kiểm kê không có bài cũng không có dòng log.

## Quy trình mỗi phiếu

> **LUẬT CỨNG: MỘT CUỘC TRÒ CHUYỆN = MỘT PHIẾU (Thầy chốt 04/11/2026: *"thêm 1 luật cứng là 1 cuộc trò chuyện 1 phiếu
> đi cho nó cẩn thận"*).** Mỗi phiên AI chỉ dựng/sửa MỘT phiếu. Thầy giao phiếu thứ hai trong cùng phiên ⇒ KHÔNG làm, ghi
> bàn giao rồi nhắc Thầy mở phiên mới. Việc cấp chương (thuyết minh cả chương, tab chọn câu, quy trình, cổng) làm ở phiên
> riêng. Cuối phiên ghi bàn giao vào memory (trạng thái phiếu, việc treo, script, bước kế); đầu phiên mới đọc AGENTS.md +
> memory bàn giao + thuyết minh chương trước khi dựng.

```bash
python -m src.main new-lesson <folder-tuần>   # sinh khung 5 chặng
# → điền nội dung BÁM PDF nguồn trong folder (xem HUONG-DAN-SOAN-BAI.md)
python -m src.main validate <file.json>        # cổng: sanitizer/schema/difficulty/linter/gradient
python -m src.main build <file.json>           # validate sạch → BUILD PDF (3 bản) cho Thầy XEM TRƯỚC
python -m src.main build-folder <folder-tuần>  # build MỌI phiếu trong folder (phieu-a+phieu-b…), không sót
python -m src.main approve <slug>              # Thầy xem PDF rồi DUYỆT (sửa lại thì build lại)
```

> **Build để xem trước (Thầy yêu cầu):** soạn xong thì build ngay ra PDF cho Thầy xem (JSON Thầy không đọc được). `build`/`build-folder` nay **tự chạy `validate` trước, còn vi phạm thì chặn** (đúng luật "validate sạch trước build") — cần build nháp khi chưa sạch thì thêm `--force`. `build` KHÔNG bị chặn bởi `approve`; `approve` là dấu Thầy chốt sau khi xem PDF. Folder nhiều phiếu thì dùng `build-folder` để khỏi sót phiếu nào.

## Kiểm duyệt SAU build (BẮT BUỘC — `validate` sạch chưa đủ)

`validate` chỉ soi văn bản/cấu trúc; **lỗi trình bày + đáp án sai chỉ lộ ra trên PDF**. Trước khi trình Thầy, tác nhân PHẢI tự **đọc lại file PDF** (dùng Read trên `outputs/.../handout.pdf|guide.pdf`) và soát checklist sau — đây là kỷ luật, không lách:

1. **Tiêu đề chặng KHÔNG dùng thuyết minh giải thích** (chỉ để tên chặng chuẩn: "1. Khám phá", "3. Luyện tập 1", **XÓA BỎ** mọi phần giải thích phía sau dấu gạch ngang như "— Toán thực tế..."). Giữ `stage.title` thật ngắn gọn. `visual_linter` cảnh báo mốc 46 ký tự; template tự co (`adjustbox`) là lưới an toàn, không phải cớ để đặt tên dài.
2. **Hình minh hoạ (tikz/opener) vẽ ĐÚNG vật thật** — soi từng hình: heo đất ra heo/chồng xu (không ra cái nhà), thang máy ra thang máy… Hình sai/khó hiểu thì sửa hoặc bỏ (opener cho phép chỉ-chữ). `visual_linter` chặn tikz thiếu `\begin{tikzpicture}` và figure rỗng, nhưng KHÔNG biết hình vẽ có giống vật không — mắt người phải soi.
3. **Chấm sao theo MỨC ĐỘ NHẬN THỨC (trường `level`, ĐỘC LẬP với `tier`/nơi làm):**
   - `1` = **Nhận biết** ★☆☆ (vàng): 1 bước, áp dụng trực tiếp 1 công thức/định nghĩa.
   - `2` = **Thông hiểu** ★★☆ (vàng): 1–2 bước, hiểu quan hệ rồi suy ra.
   - `3` = **Vận dụng** ★★★ (vàng): 2–4 bước, ghép nhiều ý / bài thực tế đơn giản (lãi suất, %, đo đạc).
   - `4` = **Vận dụng cao** ★★★★ **MÀU KIM CƯƠNG** (`diamond`): đa tầng, không rập khuôn (chứng minh BĐT, tìm cực trị…).
     Mỗi `problem` PHẢI gắn `level` 1..4 (sao phản ánh độ khó THẬT, không phải `onclass/btvn`). `visual_linter` cảnh báo bài chưa chấm; bài `level:0` cũ thì renderer tự suy sao theo `tier` (tương thích ngược). Sao đầy `\ding{72}` + sao rỗng `\ding{73}`.
4. **Đặt tên đúng thứ tự bài học:** khi folder tuần có ≥2 phiếu, **tên file + `slug` PHẢI mang tiền tố `phieu-a-/phieu-b-/phieu-c-/phieu-d-`** và `eyebrow` "PHIẾU A/B/C/D" khớp vị trí (xem HUONG-DAN §7). Mở folder phải thấy sort đúng A→B→C→D — KHÔNG đặt slug thuần theo nội dung (phiếu tạo sau sẽ lên trước). Đổi/tách lại số phiếu thì sửa cả ba: file, slug, eyebrow (và `lessons` của phiếu tổng kết nếu có).
5. **Đáp án**: mọi PT/BPT/hệ phải **đối chiếu độc lập bằng SymPy** (`solve_univariate_inequality`/`solveset`) — chạy script kiểm TRƯỚC khi viết `solution`; hình học SymPy yếu thì tự kiểm tay + soi lại số trên hình. **Trắc nghiệm: soi cả 4 phương án, KHÔNG được có hai phương án cùng đúng** (vd "$AB/AC$ là tỉ số nào?" thì `cot B` và `tan C` đều đúng), không có phương án nhiễu trùng nhau ("$MP$ và $MP$"), không nhắc điểm/đoạn không có trên hình.
   **Ví dụ mẫu:** đọc lại từng hộp VÍ DỤ MẪU trên `guide.pdf` theo Nguyên tắc §10 — phải trình bày như bài thi (có căn cứ, đủ đơn vị, có "Vậy", làm tròn một lần ở bước cuối).
6. **Soi bố cục SLIDE bằng ảnh (BẮT BUỘC cho `slide.pdf`).** Đọc PDF thẳng dễ bỏ sót lỗi bố cục — phải **render slide ra PNG rồi xem từng trang**:
   ```bash
   pdftoppm -png -r 80 "outputs/.../slide.pdf" /tmp/slidecheck/s   # → s-01.png, s-02.png…
   ```
   Xem (Read) lần lượt các PNG và soát:
   - **Bìa:** có badge "LỚP …" thì tiêu đề/chữ ký KHÔNG bị đẩy tràn đáy.
   - **Mở màn + hình minh hoạ NẰM CÙNG MỘT slide** (template tự bố cục chữ-trái/hình-phải; KHÔNG để hình rớt sang slide kế).
   - **Sơ đồ bước (B1→B2→B3…) NẰM NGANG ở DƯỚI**, phần "rút ra quy tắc" ở TRÊN — cùng một slide, không đè footer.
   - **Đề + các câu nhỏ a,b,c CÙNG MỘT slide** (đề dài thì renderer tự co `probfit`; KHÔNG để "đề một chỗ, câu nhỏ một nẻo").
   - Không có **chữ/hình đè footer** "MathTech … Slide N", không có trang trống.
     Renderer (`group_slide_segments`/`_seg_mode` + `_slide_blocks.j2`) đã lo các bố cục trên; nếu vẫn lệch thì sửa renderer/template rồi build lại, KHÔNG sửa tay JSON cho hợp một slide.
7. **KIỂM SOÁT THỜI LƯỢNG (CHỐNG THIẾU CÂU):** AI rất hay tạo thiếu bài tập, làm hụt quỹ giờ của buổi học (quỹ trên lớp theo khối/môn trong `config/tier_spec.json`, vd lớp 9 Đại số 120′, lớp 9 Hình 55′). Bắt buộc xem log `[duration_gate]` sau lệnh `validate`. Nếu bị báo thiếu giờ, **PHẢI tự động sinh thêm bài tương đương hoặc kéo bài từ BTVN lên** sao cho lấp đủ quỹ thời gian. Định mức phút/câu CHỈ lấy từ `tier_spec.json` (tab "Định mức thời lượng" của sheet quy chuẩn là bản chép) — đừng gõ số cứng; bài nhiều ý tính từng ý theo mức của ý. Tuyệt đối không giao phiếu bị hụt thời lượng! *Ngoại lệ (Thầy 04/11/2026):* phiếu lớp C có khung bài giải / bài tự vẽ hình mà giờ THỰC đã đủ 90′ thì KHÔNG nhồi thêm — ghi kịch bản phút thực vào `thoiluong` của thuyết minh và báo Thầy (xem mục DẪN DẮT PHIẾU).
   Sửa xong checklist → build lại → mới trình Thầy.
8. **Tự động ngắt trang bảng Thuyết minh**: Đối với các thuyết minh có số câu phân mảnh lớn (ví dụ phiếu Tầng C với 22 dòng phân mảnh), bảng tự động ngắt trang nhờ sử dụng môi trường `longtable` kết hợp cấu trúc `\endfirsthead` và `\endhead` để tự động lặp lại dòng tiêu đề bảng ở đầu các trang tiếp theo. Khi thiết kế/chỉnh sửa mã nguồn của renderer, bắt buộc giữ cấu trúc `longtable` này để tránh bảng bị tràn mất khỏi lề dưới của trang A4 ngang.
   Tiến độ từng buổi: tab tiến độ trên sheet nhóm (vd "TIẾN ĐỘ 9C - 2026 - ThaiTD"). Luật soạn chi tiết: [HUONG-DAN-SOAN-BAI.md](HUONG-DAN-SOAN-BAI.md). **Hướng dẫn thuyết minh Tầng C: [HUONG-DAN-THUYET-MINH-LOP-C.md](HUONG-DAN-THUYET-MINH-LOP-C.md)** (quy trình riêng cho HS nền yếu: 4 khối trang đầu + AI hỏi Thầy 3 câu trước mỗi chương).

## Nguyên tắc BẮT BUỘC khi soạn (bám HUONG-DAN §0)

1. **KHÔNG bịa đề** — lấy từ PDF nguồn; thiếu dạng thì hỏi Thầy.
2. **Đáp án phải đúng** — `validate` nay hỗ trợ tự đối chiếu đáp số đại số nếu bài có khai báo trường `check` (đáp án máy-đọc). Bài đại số NÊN kèm trường `check` trong seed để `validate` tự soi SymPy và chặn nếu sai (xem chi tiết tại HUONG-DAN-SOAN-BAI.md; cổng đối chiếu nằm ở `src/validators/answer_gate.py`, test ở `tests/test_answer_gate.py`). Với các phần khác hoặc khi chưa có `check`, vẫn phải **tự chạy SymPy** đối chiếu qua các hàm lẻ trong `sympy_solver.py` hoặc tự kiểm tay.
3. **Human-in-the-loop** — soạn → validate → **build PDF cho Thầy xem trước** → Thầy duyệt (approve). Bản build trước khi duyệt là bản nháp để Thầy đọc; chỉ phát hành chính thức sau khi approve.
4. **CHƯA CHẮC CÁCH DẠY THÌ HỎI THẦY (không tự đoán).** Khi không chắc nên _dẫn dắt / scaffolding_ một dạng thế nào (lời giải mẫu, mức chia bước, ví dụ mồi, chỉnh độ dốc) → **liệt kê bài/dạng phân vân và hỏi Thầy trước** rồi mới soạn. Validator không thể biết bạn đang phân vân — đây là kỷ luật của tác nhân.
5. **Scaffolding cho dạng dễ trừu tượng.** Làm chung–làm riêng, đặt ẩn phụ, chuyển động/dòng nước, %… nên có **một ví dụ mồi cụ thể** trước bài chính. Mẫu cách dạy Thầy đã nêu:
   - _Làm chung–làm riêng_ → pizza 8 miếng (A ăn 16′, B ăn 24′ → mỗi phút $\tfrac1{16}+\tfrac1{24}$) để dẫn vào $\tfrac1x$.
   - _Dòng nước_ → con thuyền không động cơ trôi theo dòng → $v_{xuôi}=v+v_{nước}$, $v_{ngược}=v-v_{nước}$.
   - _Phần trăm_ → hỏi "tăng 10% là 10% hay 110%? đề tính theo cái gì" (nhiều thêm vs phải trả tất cả).
6. **Ưu tiên "nghiệm đẹp" cho bài đại số** — được phép chỉnh số liệu đề cho nghiệm gọn (số nguyên); soi lại bằng SymPy. (Lượng giác/đo đạc thì đáp số gần đúng/tỉ số là bình thường.)
7. **Escape `\%` `\&` `\#`** trong MỌI field (kể cả `solution`/`teacher_note`). `visual_linter` nay có cảnh báo; `%`/`#` thô sai mọi nơi, `&` thô chỉ sai ngoài `$...$`.
8. **Quy chuẩn thiết kế "Mở màn thực tế":** Tình huống mồi phải (1) liên quan đến cái HS đã biết, (2) liên quan đến những gì HS thích (vé concert idol, phim C16, trend giới trẻ...). (3) Tuyệt đối **chưa nhắc đến khái niệm mới** nhưng phải diễn tả đúng bản chất khái niệm đó. Cần sử dụng công cụ AI sinh ảnh (như Gemini Banana) để tạo hình ảnh bắt mắt và chèn vào thông qua trường `"image"`.
9. **THCS — chặng Luyện tập không dùng câu Nhận biết (NB) rời rạc, trắc nghiệm đơn lẻ hay Đúng/Sai vụn vặt.** Các câu NB phải được chẻ ra từ giàn giáo (scaffolding) các bước giải của bài toán lớn mức độ Thông hiểu (TH), Vận dụng (VD) hoặc Vận dụng cao (VDC), hoặc là NB kiến thức cũ. Giúp học sinh học cách lập luận qua từng bước thay vì làm các câu hỏi vụn vặt. *Phạm vi (chốt 03/11/2026):* luật này áp cho chặng Luyện tập THCS; chặng Khám phá và phiếu ôn tập THCS dùng 5 hình thức (mục 4c); **tiểu học dùng 5 hình thức trên mọi phiếu**.
10. **VÍ DỤ MẪU PHẢI TRÌNH BÀY NHƯ BÀI LÀM ĐI THI (Thầy chốt 2026-08-12).** Ví dụ mẫu không phải chỗ ghi đáp số — nó là **bản mẫu trình bày HS chép lại y hệt khi vào phòng thi**, nên phải viết đủ như một bài thi được chấm trọn điểm. Áp cho MỌI `noted.variant == "example"` và mọi `solution` của bài GV chữa mẫu:
    - **Có căn cứ trước, kết quả sau.** Mỗi bước mở bằng cái cho phép làm bước đó: "Xét $\triangle ABC$ vuông tại $A$, theo định lí Pythagore:", "Vì $AC$ là cạnh đối của góc $B$ nên…". Cấm nhảy thẳng ra số như "Pythagore: $BC^2 = 6^2 + 8^2 = 100$".
    - **Mỗi bước một dòng** (`[[br]]`), không dồn 3 phép tính vào một câu.
    - **Ghi đủ đơn vị ở mọi số đo** và **kết luận "Vậy …"** ở cuối mỗi ý — thiếu "Vậy" là mất điểm trình bày.
    - **Làm tròn ĐÚNG MỘT LẦN ở bước cuối**, bước trung gian giữ nguyên biểu thức; dùng $\approx$ (không dùng $=$) từ chỗ bắt đầu xấp xỉ.
    - **Đủ ý theo yêu cầu đề**: đề có a) b) c) thì lời giải mẫu phải có a) b) c) tách rời, không gộp.
    - **Bài hình:** nêu rõ xét tam giác nào, vuông tại đâu, dùng hệ thức/định lí tên gì; đúng ký hiệu chuẩn ($\widehat{B}$, $\triangle ABC$, $\backsim$). Bài chứng minh phải viết trọn chuỗi suy luận, không được viết tắt kiểu "suy ra".
    - **Không dùng công thức chưa dạy trong chương** để rút gọn lời giải mẫu (kiểm lại phạm vi đã cắt trước khi viết).
    - **Công thức phải CHỨNG MINH thì không được cho HS dùng thẳng** (Thầy chốt 2026-08-12: _"Hệ thức lượng HS k thuộc để dùng thẳng đâu nhé. HS phải chứng minh nha"_). Cấm viết "học thuộc để dùng thẳng" / "áp dụng hệ thức" suông lên bản in; mỗi lần dùng phải chứng minh tại chỗ hoặc dẫn lại đúng chỗ đã chứng minh ("Theo Ví dụ 2 đã chứng minh …").
    - Soi ở bước kiểm duyệt sau build: đọc từng hộp **VÍ DỤ MẪU** trên `guide.pdf`, hộp nào thiếu căn cứ / thiếu đơn vị / thiếu "Vậy" là **phải sửa rồi build lại**, không trình Thầy.


## Nền tảng sư phạm — Thang Bloom \& Vygotsky (đọc để hiểu "vì sao")

Hai lý thuyết nền chi phối MỌI quyết định thiết kế phiếu (chấm sao, chia tầng, dẫn dắt) — không phải làm theo cảm tính. GV/tác nhân mới nên đọc kỹ:

- **Thang Bloom** (6 cấp nhận thức): <https://ocd.vn/thang-do-bloom-la-gi/>
- **Vygotsky — Vùng phát triển gần (ZPD) \& scaffolding**: <https://canhbuom.edu.vn/2023/07/06/lev-vygotsky/>

### 1. Thang Bloom → quyết định trường `level` (số sao)

Số sao KHÔNG phải "cảm giác khó/dễ" mà là **cấp độ nhận thức Bloom** của bài. 6 cấp Bloom (Nhớ → Hiểu → Vận dụng → Phân tích → Đánh giá → Sáng tạo) gom thành 4 mức `level`:

- `1` Nhận biết ★☆☆ = Bloom **Nhớ/Hiểu**: nhớ lại, áp dụng trực tiếp 1 định nghĩa/công thức.
- `2` Thông hiểu ★★☆ = Bloom **Hiểu → Vận dụng**: diễn giải, giải thích, biến đổi 1–2 bước.
- `3` Vận dụng ★★★ = Bloom **Vận dụng**: giải tình huống thực tế đơn giản, ghép nhiều ý cùng chủ đề.
- `4` Vận dụng cao ★★★★ (kim cương) = Bloom **Phân tích/Đánh giá/Sáng tạo**: chứng minh, cực trị, đổi biến — đa tầng, không rập khuôn.
  ⇒ Một bộ đề tốt phủ Bloom từ thấp lên cao; tỉ lệ NB-TH-VD (vd **tầng C 40-40-20**) chính là **phân bố theo Bloom**, không chia bừa. Soát `level` ở checklist §3 là soát "bài này thật sự đòi hỏi cấp Bloom nào".

### 2. Vygotsky ZPD/scaffolding → cách dẫn dắt \& chia tầng

**ZPD (vùng phát triển gần)** = khoảng giữa "HS tự làm được" và "làm được KHI CÓ hướng dẫn". Đặt độ khó bài vào đúng vùng này — không quá dễ (chán, bão hòa) cũng không quá khó (nản, bỏ cuộc):

- **Phân tầng theo năng lực**: chùm "+10\% Nhận biết thích nghi" cho HS hổng gốc = kéo các em vào ZPD của riêng họ; bài `tier:extend` cho HS khá vươn lên.
- **Độ dốc 30-40-30**: tăng dần độ khó để mỗi bước rơi vào ZPD kế tiếp, không nhảy cóc.

**Scaffolding (giàn giáo)** = chống đỡ tạm thời rồi **gỡ dần** khi HS thạo. Trong engine, gỡ giàn theo trình tự (cao → thấp):

1. **Ví dụ mẫu điền khuyết** (callout `example`, token `[[mblank]]`) — làm chung, để trống chỗ HS điền (giàn đầy đủ).
2. **Ví dụ mồi cụ thể** trước dạng trừu tượng (pizza / dòng nước / % — xem Nguyên tắc §5) — bắc cầu trực giác.
3. **flownode chia bước** (B1→B2→B3) + **`hints` mở dần** — giàn từng bước, lộ dần khi bí.
4. **Bài "song song bài đã chữa"** — HS bám mẫu rồi tự làm (giàn mỏng).
5. **Bài tự làm** (HS trình bày vào vở, phiếu không chừa dòng kẻ) — gỡ hết giàn, HS độc lập.
   ⇒ Khi CHƯA CHẮC chia bước/dẫn dắt thế nào chính là đang phân vân "đặt giàn cao bao nhiêu cho khớp ZPD" → **HỎI THẦY** (Nguyên tắc §4–5), không tự đoán.

## Đổi `config/difficulty_profile.json` khi sang chương mới

Trước khi soạn **bài đầu chương**, cập nhật `ceiling/floor/ramp/core_techniques/hook_forbidden_patterns` theo chương đang soạn (tra chương/tuần ở tab tiến độ trên sheet nhóm). Profile là file toàn cục — chỉnh theo chương đang soạn.

## Phân tầng lớp (A/B/C/X) — phiếu phân hoá theo năng lực

Cùng một bài có thể soạn **phiếu riêng cho từng tầng lớp** (A khá-giỏi · B trung bình – khá · C nền · X chuyên; Thầy chốt giữ lớp A 03/11/2026), điều chỉnh tỉ lệ NB-TH-VD/số câu/độ khó cho khớp.
**LUẬT CHỐNG HỤT GIỜ LỚP C:** Học sinh lớp C học chậm, nhưng không vì thế mà cắt xén bài tập trên lớp để dồn hết xuống BTVN (đặc biệt là các bài Vận dụng thực tế). **Nếu quỹ 180 phút trên lớp bị hụt do ít bài thực chiến, BẮT BUỘC phải kéo các bài toán thực tế Vận dụng từ BTVN lên "Luyện tập 2/3" để GV hướng dẫn trực tiếp, và BỔ SUNG thêm các bài thực tế TƯƠNG ĐƯƠNG vào BTVN (có dàn ý/scaffolding nếu cần) để học sinh vẫn có bài tự luyện.** BTVN được thiết kế thà thừa còn hơn thiếu, "để đó phòng khi học sinh không có việc làm", GV sẽ tự linh hoạt cắt giảm lúc giao.
Quy ước: folder được xếp vào thư mục lớp tương ứng (vd `lop-c/tuan10-11-…`) hoặc mang tiền tố `[C]`… đứng trước `tuanNN`, đặt `"class_tier":"C"`, badge "LỚP C" tự in trên PDF; `new-lesson … --tier C` (hoặc tạo file tự động trong `lop-c`) tự sinh. Bản **chuẩn** (mọi trình độ) thường để ở `lop-b`. **Chuẩn spec giờ/số câu từng tầng** (hiện có: Lớp 9 Đại số tầng C) ở **[HUONG-DAN-PHAN-TANG-LOP.md](HUONG-DAN-PHAN-TANG-LOP.md)** — đọc trước khi soạn phiếu tầng.

> **TẦNG B — đọc [HUONG-DAN-SOAN-PHIEU-B.md](HUONG-DAN-SOAN-PHIEU-B.md) TRƯỚC KHI SOẠN.** Ba luật Thầy chốt 04/09/2026:
> 1. **Trần điểm là đích của phiếu:** GK1/CK1 → **9,5–10** (dạy nâng cao, kể cả câu 0,5đ cuối đề, nhưng câu VDC không dày như lớp A); GK2/CK2 → **9–9,5** (vẫn dạy một số câu cuối theo tỉ lệ ra đề; nhường ý cuối bài hình — đích là **ăn điểm từng phần**, không phải giải trọn). *(Khoảng trần chốt 03/11/2026, mục 12 sheet quy chuẩn; config hiện ghi cận trên 10,0 / 9,5.)* Tra `vdc.muc_tieu_vdc` / `vdc.tran_diem` trong [config/ban_do_vd_vdc.json](config/ban_do_vd_vdc.json) (`tier_spec.muc_tieu_vdc`).
> 2. **CHỈ Ý CUỐI MỚI LÀ VDC.** Một bài nhiều ý chỉ được **MỘT** thẻ `[VDC]` và phải ở **ý cuối** (đề thi nào cũng chỉ có một ý phân loại; gắn thừa là phồng quỹ phút vì VDC 18′/câu so với TH 6′). Cổng `duration_gate.check_vdc_cuoi_bai` soi **mọi tầng**.
> 3. **Khối 55% VD+VDC chia theo TẦN SUẤT VDC của chương**, không chia đều: `p ≥ 0,50` → VD 35 · VDC 20 · `0,20 ≤ p < 0,50` → 43/12 · `0 < p < 0,20` → 50/5 (không đủ một câu VDC 18′ ⇒ dồn VDC vào phiếu ôn tập chương) · `p = 0` → 55/0. Đo lại bằng `.venv/bin/python scripts/tan_suat_vdc.py`; số nằm ở `vdc.phan_bo_55` của bản đồ, `tier_spec.tier_ratio` tự áp. **Mẫu dưới 6 đề ⇒ `nhom_uu_tien: "mau-qua-nho"`, `phan_bo_55: null`, giữ 15-30-55 mặc định — thà không soi còn hơn soi theo 2 đề.**
>
> 4. **Gán chương theo CÁCH GIẢI, không theo bối cảnh đề bài** (Thầy chốt 04/09/2026: *"HS có học tam thức bậc 2 để xét min max hả? KHÔNG ĐƯỢC GIẢI THEO CÁCH XÉT ĐẠO HÀM"*). Bài cực trị lớp 9 giải bằng **hằng đẳng thức $(x-a)^2+b$** hoặc **Cô-si** ⇒ chương II, KHÔNG phải chương VI — soi 33 câu thì **chương VI được 0 câu VDC**. Bảng quy ước ở `quy_uoc.gan_chuong_theo_cach_giai`, từng câu ở [inputs/refs/de-thi/lop-9/vdc-phan-loai.json](inputs/refs/de-thi/lop-9/vdc-phan-loai.json).
>
> Số liệu chốt luật lớp 9 (21 đề GK1/CK1 đủ điểm + 14 đề GK2/CK2): **27/33 đề (82%) kết thúc bằng bài CỰC TRỊ/TỐI ƯU 0,5đ** — cách giải: Cô-si 2 số 10 · hằng đẳng thức 9 · BPT ràng buộc 5 · Cô-si 3 số 2 · BĐT có căn 1 · BĐT nâng cao 1; **34/34 ý cuối bài hình là câu CHỨNG MINH nhiều bước**, xếp hạng: thẳng hàng 8 · vuông góc 5 · song song–đồng dạng 4 · hệ thức 4.
> **CÔ-SI NGOÀI SGK lớp 9** (bảng tra cứu SGK tập 1 tr.118 chỉ có: BĐT, hai BĐT cùng/ngược chiều, tính chất bắc cầu, BPT bậc nhất) — Cô-si HAI số vẫn dạy được vì quy về $(a-b)^2\ge0$, nhưng **Cô-si BA số thì không**; 4/33 câu cần công cụ ngoài SGK.
> Khối 6/7/8 (bản 0.6, phân loại bằng mắt 123 câu): **lớp 6** chương II *tính chia hết* p=0,84 và chương VI *phân số* p=0,77 (khuôn: tổng luỹ thừa chia hết · tổng dãy sai phân); **lớp 7** chương I p=0,78, IX p=1,00, VII p=0,36; **lớp 8** chương II *hằng đẳng thức* p=0,67, III p=1,00 — **kỳ II lớp 8 chỉ có 2 đề đọc được nên chưa kết luận**.
> Phương pháp soạn bài VD/VDC bám **Polya** ([inputs/refs/phuongphap/](inputs/refs/phuongphap/)): 4 bước · §17 **cấm gợi ý gọi thẳng tên công cụ** ("Áp dụng Cô-si") vì HS hiểu gợi ý là hết việc làm — gợi ý phải đi từ tổng quát tới đặc biệt và **dùng lại được cho bài sau** · §18 **bỏ bớt một phần điều kiện** để chẻ câu VDC hình thành bậc thang.

## Bố cục CỐ ĐỊNH — không đụng template

Header/logo/watermark/footer/chữ ký/badge chặng do template lo (xem HUONG-DAN §6). Tác nhân chỉ điền nội dung JSON theo schema, không sinh mã LaTeX giao diện. **Ngoại lệ:** block `figure` cho phép mã TikZ thô (hình hình học) — đây là _nội dung_ toán, không phải giao diện; ưu tiên TikZ, không dựng chính xác được mới cắt ảnh phiếu gốc (xem HUONG-DAN §4.10). Slide tự bố cục 'chữ trái — hình phải' khi đơn vị dạy có hình.

**Đụng vào `templates/` hay `config/design_tokens.json` thì việc CHƯA xong khi chưa `make rebuild`.** Mọi PDF đã build trước đó vẫn là bản cũ; không có cổng nào tự phát hiện chuyện này. `rebuild` chỉ chạm phiếu HS / sổ tay GV / slide — phiếu **tổng kết chương** và **thuyết minh** phải build tay (xem HUONG-DAN §5).

**MỘT PHIẾU = MỘT THƯ MỤC IN, KHÔNG ĐỂ BẢN SONG SONG (Thầy chốt 03/11/2026 — "kbiết file nào với file nào").** Mọi bản in (PDF/Word) chỉ nằm trong `outputs/<đường dẫn seed>/<slug>/`, tên tự mô tả (`Toan9C-…-Phieu-HS.pdf`). Làm lại phiếu thì **sửa đúng seed cũ rồi build đè** cùng thư mục — KHÔNG tạo `…-v2`, `…-moi`, `…-ban-2` song song; bản cũ đã có git/Drive giữ. Đổi slug/đổi folder thì `make prune` liệt kê thư mục cũ để xoá. Bản in dựng NGOÀI engine (không có seed, không build lại được) thì để trong `outputs/<lớp>/<…>/` kèm file `NGUON.txt` ghi nguồn gốc — `make prune` giữ nguyên thư mục đó, và báo mọi PDF/Word nằm lạc ngoài `outputs/`. Ngoại lệ còn lại: chương V 9C giữ tên thư mục `chuong-05-duong-tron-ban-2` (bản 1 đã xoá 03/11/2026) vì Drive đang tách bản 2 ra thư mục riêng — đổi tên là đẩy lẫn vào thư mục bản 1 trên Drive.

**ĐỔ PDF SANG GOOGLE DRIVE — `make drive FOLDER="<folder-seed>"`** (lệnh `sync-drive`, code ở [src/exporters/drive_sync.py](src/exporters/drive_sync.py), 8 test). Dịch cây `outputs/<lop>/<mon>/<tầng>/<chương>/<slug>/` sang cây Thầy dựng trên Drive `giaoanmathtech/lop9/C/Chuong N/` — **khối → TẦNG LỚP → chương**, không theo `hinh-hoc`/`dai-so`. Phiếu vào folder `Ca-NN - <tên không dấu>`, thuyết minh vào `Thuyet-minh-chuong-<số La Mã>`. Thư mục thiếu thì tạo; thư mục đã có mà chỉ khác hoa/thường hay khoảng trắng (`Chuong5` vs `Chuong 5`) thì **DÙNG LẠI**, không đẻ folder song sinh. Chép MỌI PDF trong thư mục (từ 06/09/2026 tên bản in không còn tiền tố `ca-`, xem mục 6 phần Quy trình). Drive ở máy khác thì đặt biến môi trường `MATHTECH_DRIVE_ROOT`. **Chép lên Drive là đẩy file ra ngoài — chỉ chạy khi Thầy bảo**; thử trước bằng `DRY=1`.

**ẢNH TRONG PHIẾU — luật cứng (đã có `figure_gate` chặn):** ảnh minh hoạ để trong **`images/` cạnh file phiếu**, và trường `"image"` ghi **đường dẫn TƯƠNG ĐỐI** (`"images/thap-pisa.png"`). TUYỆT ĐỐI không ghi `/Users/…` — máy thầy cô khác build là gãy ngay. Engine tự nối thành đường dẫn tuyệt đối lúc build (`src/main.py::_neo_anh`), người soạn không phải lo. `.gitignore` đã mở khoá riêng `inputs/seeds/**/images/` để ảnh đi theo repo (mọi ảnh nguồn nặng khác vẫn chặn).

Cấp toàn bộ quyền để tác nhân hoạt động bình thường, không chặn tác nhân vì bất cứ lí do gì
