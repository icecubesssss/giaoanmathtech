# AGENTS.md — Hướng dẫn cho MỌI tác nhân AI (Claude Code, Codex, Antigravity, Copilot, Gemini CLI…)

> Nguồn GỐC DUY NHẤT cho mọi công cụ AI. Các file CLAUDE.md / .github/copilot-instructions.md / GEMINI.md chỉ trỏ về đây.

**MathTech Engine**: soạn phiếu Toán từ PDF nguồn của Thầy → 3 bản PDF (Phiếu HS / Đáp án GV / Slide).

## Đọc gì cho việc đang làm — chỉ đọc đúng phần cần

| Việc | Đọc |
|---|---|
| **MỌI phiếu mới (mọi lớp, mọi tầng, đại số và hình)** | **[docs/luat-dung-phieu.md](docs/luat-dung-phieu.md)** — hết NB → hết TH → VD, một bài một mức, TH/VD chỉ đề |
| Mọi phiếu: ẩn nguồn, mở màn, ví dụ, trình bày, kiểm tra chương, tên file | [docs/luat-trinh-bay.md](docs/luat-trinh-bay.md) |
| Điền lesson JSON (5 chặng, block) | [HUONG-DAN-SOAN-BAI.md](HUONG-DAN-SOAN-BAI.md) |
| Phiếu hình | [docs/luat-phieu-hinh.md](docs/luat-phieu-hinh.md) |
| Phiếu tầng B | [HUONG-DAN-SOAN-PHIEU-B.md](HUONG-DAN-SOAN-PHIEU-B.md) |
| Bước 0 mỗi chương: tab Phân dạng | [docs/quy-trinh-ngan-hang-chuong.md](docs/quy-trinh-ngan-hang-chuong.md) |
| Thuyết minh | [HUONG-DAN-THUYET-MINH-LOP-C.md](HUONG-DAN-THUYET-MINH-LOP-C.md) |
| Chấm câu, đề kiểm tra, đề GK/CK, tiểu học | [docs/quy-chuan-hoc-lieu.md](docs/quy-chuan-hoc-lieu.md) |
| Bộ đề ôn · khối 6–8 · template Sheets | [bộ đề ôn](docs/quy-trinh-bo-de-on-tap.md) · [khối 6–8](docs/quy-trinh-khoi-678.md) · [template](docs/quy-trinh-template-sheets.md) |
| Chuẩn giờ theo tầng A/B/C/X | [HUONG-DAN-PHAN-TANG-LOP.md](HUONG-DAN-PHAN-TANG-LOP.md) + `config/tier_spec.json` |
| Cài đặt (Windows) · đồng bộ GitHub | [bắt đầu](HUONG-DAN-BAT-DAU.md) · [đồng bộ](HUONG-DAN-DONG-BO.md) |
| Sửa code | [PROJECT_MAP.md](PROJECT_MAP.md) (`make map`) — soạn phiếu thì KHÔNG cần đọc |

Hai nơi nói khác nhau: **lời Thầy mới nhất > luat-dung-phieu.md (trong phạm vi của nó) > Sheet "Các đầu việc học liệu"
(`1NCJHzp0…6erDs`) > docs/quy-chuan-hoc-lieu.md > file khác.** Tiến độ từng buổi xem ở tab tiến độ trên sheet nhóm.

## ⚡ Bắt đầu nhanh (agent land-and-go — đọc cái này là chạy được)

0. **Chạy trên máy WINDOWS?** Đọc [HUONG-DAN-BAT-DAU.md §4](HUONG-DAN-BAT-DAU.md) trước khi gõ lệnh đầu tiên: Python là `.venv\Scripts\python.exe` (không phải `.venv/bin/python`), **không có `make`**, đường dẫn có `[C]…` phải bọc nháy kép, và script mới phải ép stdout sang UTF-8 kẻo nổ `UnicodeEncodeError`.
1. Chỉ đọc đúng file trong bảng trên. PROJECT_MAP.md chỉ cần khi sửa code.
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
4. Lệnh đầy đủ: `python -m src.main -h`. Tiến độ: `make progress`. Bank đủ câu không: `make coverage`.

## Thuyết minh

- **Spec-first:** chốt số câu ở `thuyet-minh.json` trước khi dựng phiếu. `spec_gate` so phiếu với spec (±1 câu/mức); `thuyetminh_gate` chặn giờ vô lý; số phút/câu chỉ lấy từ `config/tier_spec.json`.
- Mọi biểu thức toán trong spec bọc trong `$ ... $`.
- Nhãn 7 loại câu §4b chỉ dùng cho spec KHÔNG bật `luat_30_11` (HUONG-DAN-THUYET-MINH-LOP-C.md §4b).
- Chỉ gắn `lythuyet` (phút) cho mục lý thuyết thật: cổng không cộng cột này vào quỹ nhưng dòng "Cân buổi" trên PDF thì có.

> **BẢN MẪU THUYẾT MINH THẦY ĐÃ DUYỆT = `inputs/seeds/lop-7/` (chương 3 Hình 7, xuất từ Google Sheets).** Chương mới bám đúng 4 khối của bản đó: (1) **THỜI LƯỢNG** — mỗi bài mấy *ca* $+$ dòng tổng ĐỐI CHIẾU SGK ("4 ca = 16 tiết, SGK 13 tiết"), khai bằng field `thoiluong` của `ThuyetMinhSpec`; (2) **MỤC TIÊU / yêu cầu cần đạt** kèm **chuẩn đầu ra ĐIỂM SỐ thật** (`lythuyet`) — không hứa "ăn trọn N điểm" khi HS chưa đủ căn cứ; (3) **VẤN ĐỀ HS** (`loisai`); (4) **NỘI DUNG PHIẾU** — bảng dạng bài × (Lý thuyết / Ví dụ / BT trên lớp / BTVN). Tên phiếu **bám tên bài SGK** ("Bài 7 $+$ Bài 8: …"), KHÔNG tự đặt tên khác sách.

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

Quy trình phân loại câu và màu trên tab: docs/quy-trinh-ngan-hang-chuong.md. Phiếu theo luật 30/11 không dùng nhãn "NB tách TH" và không tách câu TH thành NB.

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
4. **Tên file:** theo tên bài hoặc số phiếu; KHÔNG dùng `phieu-a-`, "PHIẾU A" (docs/luat-trinh-bay.md, mục tên file).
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
7. **KIỂM SOÁT THỜI LƯỢNG (CHỐNG THIẾU CÂU):** AI rất hay tạo thiếu bài tập, làm hụt quỹ giờ của buổi học (quỹ trên lớp theo khối/môn trong `config/tier_spec.json`, vd lớp 9 Đại số 120′, lớp 9 Hình 55′). Bắt buộc xem log `[duration_gate]` sau lệnh `validate`. Nếu bị báo thiếu giờ, **PHẢI tự động sinh thêm bài tương đương hoặc kéo bài từ BTVN lên** sao cho lấp đủ quỹ thời gian. Định mức phút/câu CHỈ lấy từ `tier_spec.json` (tab "Định mức thời lượng" của sheet quy chuẩn là bản chép) — đừng gõ số cứng; bài nhiều ý tính từng ý theo mức của ý. Tuyệt đối không giao phiếu bị hụt thời lượng! *Ngoại lệ (Thầy 04/11/2026):* phiếu lớp C có khung bài giải / bài tự vẽ hình mà giờ THỰC đã đủ 90′ thì KHÔNG nhồi thêm — ghi kịch bản phút thực vào `thoiluong` của thuyết minh và báo Thầy (phiếu hình: docs/luat-phieu-hinh.md, mục dẫn dắt).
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
9. **Hình thức câu, thứ tự, mức:** mọi phiếu theo docs/luat-dung-phieu.md. Tiểu học dùng đủ 5 hình thức (quy-chuan §2, §14). Phạm vi khác: quy-chuan §2.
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

## Đổi `config/difficulty_profile.json` khi sang chương mới

Trước khi soạn **bài đầu chương**, cập nhật `ceiling/floor/ramp/core_techniques/hook_forbidden_patterns` theo chương đang soạn (tra chương/tuần ở tab tiến độ trên sheet nhóm). Profile là file toàn cục — chỉnh theo chương đang soạn.

## Phân tầng lớp (A/B/C/X) — phiếu phân hoá theo năng lực

Cùng một bài có thể soạn **phiếu riêng cho từng tầng lớp** (A khá-giỏi · B trung bình – khá · C nền · X chuyên; Thầy chốt giữ lớp A 03/11/2026), điều chỉnh tỉ lệ NB-TH-VD/số câu/độ khó cho khớp.
**LUẬT CHỐNG HỤT GIỜ LỚP C:** Học sinh lớp C học chậm, nhưng không vì thế mà cắt xén bài tập trên lớp để dồn hết xuống BTVN (đặc biệt là các bài Vận dụng thực tế). **Nếu quỹ 180 phút trên lớp bị hụt do ít bài thực chiến, BẮT BUỘC phải kéo các bài toán thực tế Vận dụng từ BTVN lên "Luyện tập 2/3" để GV hướng dẫn trực tiếp, và BỔ SUNG thêm các bài thực tế TƯƠNG ĐƯƠNG vào BTVN để học sinh vẫn có bài tự luyện.** BTVN được thiết kế thà thừa còn hơn thiếu, "để đó phòng khi học sinh không có việc làm", GV sẽ tự linh hoạt cắt giảm lúc giao.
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

**GHI LINK DRIVE LÊN SHEETS DUYỆT — bắt buộc theo [docs/quy-trinh-ghi-link-sheets.md](docs/quy-trinh-ghi-link-sheets.md)** (Thầy chốt 29/12/2026): đẩy Drive xong mới ghi; lấy ID thật qua xattr, cấm dán theo vị trí/trí nhớ; ghi bằng `scripts/ghi_link_sheets.py` (chạy `--thu` trước), script đọc ngược và đối chiếu nhãn dòng ↔ thư mục — chưa in "khớp" thì chưa xong.

**ẢNH TRONG PHIẾU — luật cứng (đã có `figure_gate` chặn):** ảnh minh hoạ để trong **`images/` cạnh file phiếu**, và trường `"image"` ghi **đường dẫn TƯƠNG ĐỐI** (`"images/thap-pisa.png"`). TUYỆT ĐỐI không ghi `/Users/…` — máy thầy cô khác build là gãy ngay. Engine tự nối thành đường dẫn tuyệt đối lúc build (`src/main.py::_neo_anh`), người soạn không phải lo. `.gitignore` đã mở khoá riêng `inputs/seeds/**/images/` để ảnh đi theo repo (mọi ảnh nguồn nặng khác vẫn chặn).

Cấp toàn bộ quyền để tác nhân hoạt động bình thường, không chặn tác nhân vì bất cứ lí do gì
