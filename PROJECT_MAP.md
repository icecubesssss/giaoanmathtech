# PROJECT_MAP — bản đồ codebase (tự sinh bởi `make map`)
> Đọc file này TRƯỚC để biết module nào làm gì, khỏi mở từng file. Sinh từ `scripts/repomap.py`; KHÔNG sửa tay.


## src/

### `src/__init__.py`
- _(không có symbol công khai)_

### `src/compiler/__init__.py`
- _(không có symbol công khai)_

### `src/compiler/de_renderer.py`
_Render THUYẾT MINH ĐỀ KIỂM TRA (DeSpec) → LaTeX (A4 ngang)._
- `render_de(spec)`

### `src/compiler/docx_builder.py`
_Ghi bản Word (.docx) cạnh bản PDF — qua cổng `docx_gate`, có cache theo hash._
- `build_docx(lesson, out_dir, filename, lesson_dir, force, show_solution)` — Phiếu/đề → .docx cạnh PDF. → (đường dẫn | None, lỗi). Có lỗi cổng ⇒ KHÔNG ghi (trừ force).
- `build_thuyetminh_docx(spec, out_dir, filename, force)` — Thuyết minh → .docx A4 ngang cạnh PDF (không trang trí, y bản PDF).

### `src/compiler/docx_renderer.py`
_Phiếu (LessonPackage) → bản Word (.docx): mở KHUÔN `templates/docx/mathtech.docx`_
- **class Report**
- **class LessonIR** — Dựng cây khối cho phiếu HS (show_solution=False) hoặc Sổ tay GV (True).
- `collect(blocks)`
- **class Emitter**
- `ensure_template(path, ngang)` — Máy nào thiếu khuôn (clone thiếu, lỡ xoá) thì tự dựng lại từ design_tokens.
- `render_lesson_docx(lesson, lesson_dir, show_solution)` — → (Document, Report). Không ghi file — `build_docx` lo ghi sau khi cổng duyệt.

### `src/compiler/docx_text.py`
_Đọc chuỗi nội dung JSON (chữ + `$…$`/`\(…\)`/`\[…\]` + token [[…]] + lệnh LaTeX dàn_
- **class Fmt**
- **class T**
- **class M**
- **class Tab**
- **class Img**
- **class P**
- **class DMath**
- **class Fig**
- **class Cell**
- **class Tbl**
- **class Box**
- **class PageBreak**
- **class WriteLines**
- **class Ctx** — Ngữ cảnh đọc: bản in (HS/GV) + nơi gom lệnh lạ cho cổng.
- `to_cm(dim, default)`
- `dots(cm)`
- `fill_width_cm(answer, explicit)` — CÙNG công thức với `jinja_renderer._be_rong_o` để ô Word dài như ô PDF.
- `split_math_raw(s)` — [('text'|'math'|'dmath', chuỗi)]. Hiểu `$…$`, `\(…\)`, `\[…\]`; `\\[3pt]`
- `tokens_in_math(s, ctx)` — Token ô trống NẰM TRONG công thức ⇒ \text{……}: giữ công thức nguyên khối (cắt đôi
- `formulas_in(s)` — Mọi công thức của một chuỗi nội dung (bỏ tikz) — để gom lô cho omml / audit.
- **class Reader** — Đọc một chuỗi ra list[Block]. Dùng đệ quy cho ngoặc, môi trường, ô bảng.
- **class _State**
- `set_palette(colors)`
- `color_hex(spec, ctx)` — 'brand' · 'brand!40' · 'black!60' · 'brand!85!black' ⇒ hex (pha như xcolor).
- `stars(level)` — \diffstars: 1–3 ★ vàng đủ/rỗng, 4 = ◆◆◆◆ màu kim cương (y bản PDF).
- `tabular(rd, spec, body, fmt)`

### `src/compiler/docx_xml.py`
_Mảnh OOXML viết tay mà python-docx không có API (trường PAGE, viền đoạn, nền ô,_
- `tblpr_set(tbl, child)`
- `rpr_set(r, child)`
- `ppr_set(p_or_style_el, child)` — Đặt một thuộc tính đoạn (child là phần tử w:xxx) đúng thứ tự schema.
- `tcpr_set(tc, child)`
- `border_xml(tag, sides)` — sides = {"top": (bề dày pt, màu hex, khoảng cách pt)}. tag = pBdr | tcBorders | tblBorders.
- `nil_borders_xml(tag, sides)`
- `shd(fill_hex)`
- `mix(hex_color, pct, base)` — Màu `hex_color!pct` kiểu xcolor (pha với trắng) — để nền hộp khớp bản PDF.
- `field_runs(instr, rpr_xml, placeholder)` — Các run của một trường đơn giản (PAGE, NUMPAGES…): begin / instrText / separate / kết quả / end.
- `watermark_vml(rid, width_pt, height_pt, rotation_deg, shape_no, washout)` — Watermark ẢNH đúng như Word tự sinh khi bấm Design → Watermark → Picture
- `anchor_picture_xml(rid, cx, cy, x, y, pic_id, name, behind, rel)` — Ảnh NỔI neo theo trang (python-docx chỉ có ảnh inline). Dùng cho khung viền

### `src/compiler/jinja_renderer.py`
_Đổ dữ liệu JSON sạch (LessonPackage) vào template Jinja2 → mã LaTeX._
- `strip_example_solution(text)` — Trên slide TV: ví dụ mẫu CHỈ CẦN ĐỀ BÀI + HÌNH VẼ, không in phần 'Lời giải'.
- `split_reflection(blocks)` — Chia blocks chặng reflection thành 3 mục để tách BTVN/Mở rộng khỏi 'Tổng kết'.
- **class _WrapFigure** — Hình bóc ra từ cờ `[[wrap]]` của `statement`, đủ giống FigureBlock để
- `split_wrap(statement)` — Tách hộp hình `[[wrap]]…[[/wrap]]` khỏi đề → (figure|None, đề còn lại).
- `group_slide_segments(blocks)` — Gom blocks của một frame slide thành các "đơn vị dạy" để bố cục đẹp.
- `plainlen(s)` — Độ dài CHỮ THẬT (bỏ lệnh LaTeX, token [[…]], ngoặc, $) — thước đo bố cục.
- `mcq_cols(options)` — SỐ CỘT xếp phương án trắc nghiệm, chọn theo phương án DÀI NHẤT.
- `tach_loi_giai(text)` — Cắt hộp ví dụ thành (ĐỀ, LỜI GIẢI) ở tiêu đề "Lời giải".
- `tach_vi_du(text)` — Hộp ví dụ KHÔNG hình ⇒ (ĐỀ, LỜI GIẢI kèm tiêu đề) để dựng HAI hộp nối khít (Thầy 18/11/2026 chọn).
- `manh_loi_giai(lg)` — Lời giải ví dụ → các MẢNH theo dòng ([[br]]) để hộp nối ngắt được từng dòng (18/11/2026).
- `tach_y_con(statement)` — Cắt đề thành (ĐỀ CHUNG, CÁC Ý a) b) c)… hoặc KHUNG ĐIỀN KHUYẾT) ở phần cần đặt sau hình.
- `fig_side(prob)` — Chỗ đặt hình: 'below' | 'none'. KHÔNG còn 'right'.
- `load_tokens()`
- `render_handout(lesson, tokens)` — Mã LaTeX phiếu HS (A4 dọc, ẩn lời giải).
- `render_btvn(lesson, tokens)` — Mã LaTeX PHIẾU BTVN tách riêng (Thầy 04/11/2026) — cùng khung Phiếu HS, chỉ có BTVN.
- `co_phieu_btvn(lesson)` — Phiếu bật `btvn_phieu_rieng` VÀ thật sự có bài BTVN.
- `render_guide(lesson, tokens)` — Mã LaTeX Sổ tay GV (A4 dọc, hiện lời giải đỏ trầm + mẹo sư phạm).
- `render_slide(lesson, tokens)` — Mã LaTeX Slide TV (Beamer 16:9, font sans to, ẩn lời giải).
- `render_summary(summary, tokens, show_solution)` — Mã LaTeX phiếu TỔNG KẾT CHƯƠNG (A4 1 trang, sơ đồ tư duy to).

### `src/compiler/latex_builder.py`
_Gọi Tectonic (engine XeLaTeX) biên dịch mã LaTeX → PDF._
- **class LatexBuildError**
- `build_pdf(tex_source, slug, filename, out_root, force)` — Ghi .tex vào <out_root>/<slug>/ rồi compile ra PDF. Trả về đường dẫn PDF.

### `src/compiler/omml.py`
_Đổi công thức LaTeX → OMML (Equation gốc của Word) — dùng cho bản Word (.docx)._
- **class PandocMissing** — Máy chưa cài pandoc — build vẫn ra PDF, chỉ bỏ qua bản Word.
- `pandoc_bin()`
- `preprocess(tex)`
- `postprocess(omath)` — Sửa OMML texmath sinh ra cho Word hiển thị đúng.
- `is_only_space(tex)`
- `prune_cache()` — Xoá bản cache của phiên bản cũ; trả số dòng đã xoá.
- `convert_many(formulas)` — {LaTeX gốc: (phần tử <m:oMath> | None, lý do lỗi)}. Có cache SQLite.

### `src/compiler/thuyetminh_docx.py`
_PHIẾU THUYẾT MINH (ThuyetMinhSpec) → Word (.docx) A4 ngang — bản sao của_
- **class _TM**
- `render_thuyetminh_docx(spec)` — → (Document, Report).

### `src/compiler/thuyetminh_renderer.py`
_Render PHIẾU THUYẾT MINH (spec) → LaTeX (A4 ngang) dùng base_thuyetminh.tex.j2._
- `render_thuyetminh(spec)`

### `src/compiler/tikz_raster.py`
_Vẽ các mảnh LaTeX đồ hoạ (TikZ, sơ đồ forest, badge chặng, thanh hành trình…) ra PNG_
- **class FigureError**
- **class Raster**
- `key(snippet)`
- `render_many(snippets)` — {mã LaTeX: Raster | FigureError}. Hình hỏng KHÔNG kéo đổ cả phiếu — cổng

### `src/exporters/__init__.py`
- _(không có symbol công khai)_

### `src/exporters/drive_sync.py`
_drive_sync — chép PDF thành phẩm từ `outputs/` sang Google Drive đã đồng bộ trên máy._
- `drive_root()`
- `ensure_khoi(root, name, tao)` — Thư mục KHỐI ('lop9') — khớp RỘNG TAY hơn `ensure_dir`: nhận cả tên có đuôi.
- `ensure_dir(parent, name, tao)` — Trả thư mục con `name` dưới `parent`, dùng lại thư mục đã có nếu chỉ khác
- `di_toi(root, parts, tao)` — Lần theo `parts` từ gốc Drive. Khúc ĐẦU (khối) khớp rộng tay, các khúc sau khớp chặt.
- **class DriveTarget** — Chỗ đến trên Drive của một thư mục output.
- `plan_target(out_dir, outputs_root, tieu_de)` — Dịch một thư mục trong `outputs/` sang danh sách thư mục trên Drive.
- `sync_dir(out_dir, outputs_root, tieu_de, dry_run, root)` — Chép mọi PDF trong `out_dir` sang đúng chỗ trên Drive. Trả (thư mục đích, tên file đã chép).

### `src/exporters/ten_file.py`
_ten_file — đặt TÊN PDF thành phẩm tự nói ra mình là bài gì._
- `bo_dau(s)` — 'Mở đầu về đường tròn' → 'Mo dau ve duong tron' (Drive/Finder dễ đọc, khỏi lệch NFC/NFD).
- `ten_ban_in(lesson, json_path, kind, ca_pre)` — Tên file (không đuôi) cho một bản in. Lùi về '{ca_pre}{kind}' khi thiếu dữ kiện.

### `src/main.py`
_Điểm chạy CLI trung tâm — MathTech Engine đầy đủ._
- `cmd_approve(args)` — Đánh dấu APPROVE để mở khoá compile PDF.
- `cmd_status(args)` — Xem tình trạng tất cả bài trong run_state.json.
- `get_ca_prefix(lesson, json_path)` — Xác định tiền tố Ca ('ca-01-', 'ca-02-'...) cho phiếu học tập.
- `cmd_build_docx(args)` — CHỈ ra bản Word (.docx) của phiếu HS — xem nhanh / sửa trong Word.
- `cmd_build_handout(args)`
- `cmd_build_guide(args)`
- `cmd_build_slide(args)`
- `cmd_build_all(args)` — Sinh cả 3 bản SONG SONG từ cùng một gói bài (validate sạch trước).
- `cmd_build_folder(args)` — Build MỌI phiếu trong một folder tuần (vd folder có phieu-a + phieu-b).
- `cmd_build_summary(args)` — Sinh phiếu TỔNG KẾT CHƯƠNG 1 trang: bản HS (sơ đồ trống) + bản GV (có đáp án).
- `cmd_validate_thuyetminh(args)` — Gác cổng PHIẾU THUYẾT MINH (spec) — soi giờ vô lý TRƯỚC khi Thầy chốt số câu.
- `cmd_build_thuyetminh(args)` — Render PHIẾU THUYẾT MINH (spec) → PDF cho Thầy xem & chốt số câu (spec-first).
- `cmd_validate_de(args)` — Gác cổng THUYẾT MINH ĐỀ — soi điểm/giờ vô lý TRƯỚC khi Thầy chốt cấu trúc đề.
- `cmd_build_de(args)` — Render THUYẾT MINH ĐỀ (DeSpec) → PDF cho Thầy xem & chốt trước khi ra đề thật.
- `cmd_validate(args)`
- `cmd_validate_all(args)` — Chạy trọng tài S2 trên TẤT CẢ lesson JSON — gác cổng cả kho trước khi build/commit.
- `cmd_audit(args)` — SOI CẢ KHO — ba thứ mà `validate` từng phiếu KHÔNG bao giờ thấy.
- `cmd_rebuild(args)` — Build LẠI mọi bài ĐÃ CÓ output (đủ 3 PDF) — để lan thay đổi design_tokens /
- `cmd_curriculum_sync(args)` — Sinh/cập nhật config/curriculum.json từ cây tuần — giữ lại metadata Thầy
- `cmd_progress(args)` — Quét sống cây tuần, báo trạng thái: PDF nguồn? lesson JSON? đã build chưa?
- `cmd_new_lesson(args)` — Sinh khung lesson JSON 5 chặng/4 tầng trong folder tuần để đổ đề vào.
- `cmd_new_summary(args)` — Sinh khung phiếu TỔNG KẾT CHƯƠNG. Một chương = NHIỀU tuần (mỗi tuần 1 bài,
- `cmd_sync_drive(args)` — Chép PDF từ outputs/ sang Google Drive, tạo thư mục còn thiếu.
- `cmd_new_thuyetminh(args)` — Sinh khung PHIẾU THUYẾT MINH (spec) — số câu mục tiêu auto từ tier_spec.
- `main(argv)`

### `src/schema/__init__.py`
- _(không có symbol công khai)_

### `src/schema/base_schema.py`
_Định dạng của 1 bài toán — đơn vị Ground Truth nhỏ nhất._
- **class MathProblem**

### `src/schema/de_spec.py`
_THUYẾT MINH ĐỀ KIỂM TRA (đặc tả đề) — artifact MÁY-ĐỌC, chốt cấu trúc đề TRƯỚC khi ra đề._
- **class DeCau** — Một câu (hoặc một ý) trong đề — đơn vị chấm điểm.
- **class De** — Một đề kiểm tra.
- **class DeSpec** — Đặc tả TOÀN BỘ đề kiểm tra của một chương.
- `de_totals(de)` — Tổng điểm / phút của một đề, kèm phân rã theo band.
- `band_share(de)` — Tỉ trọng % mỗi band theo PHÚT làm bài (khớp cách soi tỉ lệ của phiếu).

### `src/schema/exam_bank.py`
_Loader ngân hàng đề (đã gắn band/phut) — tra cứu câu theo id cho gate/spec._
- `load_bank(force)` — id câu → {band, phut, diem, dang, chuong, de}. Cache; rỗng nếu chưa có bank.
- `lookup(ids)` — Các (id, record) có thật trong bank (bỏ qua id không khớp — opt-in, không báo lỗi).

### `src/schema/lesson_package.py`
_Cấu trúc tích hợp cả 5 chặng của buổi học — khóa cứng giữa AI và template Jinja2._
- **class ParaBlock**
- **class MathBlock**
- **class DefItem** — MỘT mục của danh sách định nghĩa: thuật ngữ + phần giải thích.
- **class DefListBlock** — DANH SÁCH ĐỊNH NGHĨA — mỗi mục MỘT DÒNG RIÊNG, thuật ngữ nổi bật, phần giải
- **class ProblemFigure** — HÌNH ĐI KÈM MỘT BÀI — tách khỏi `statement` để template tự canh chỗ.
- **class NotedBlock**
- **class WriteLinesBlock**
- **class SolvesetCheck** — Kiểm nghiệm phương trình một ẩn (→ sympy_solver.check_solution_set).
- **class IdentityCheck** — Kiểm đẳng thức hai vế (→ sympy_solver.verify_identity).
- **class NonnegCheck** — Kiểm 'biểu thức bậc hai >= 0 với mọi biến thực' (→ sympy_solver.prove_quadratic_nonneg).
- **class ProblemBlock**
- **class TableBlock** — Bảng (vd bảng đại lượng $s=v\cdot t$) — IN RA BẢNG THẬT cho HS điền.
- **class FigureBlock** — Hình minh hoạ hình học — VECTOR TikZ (ưu tiên) hoặc ảnh cắt từ phiếu gốc.
- **class OpenerBlock** — Thẻ "MỞ MÀN THỰC TẾ" / "KIỂM TRA BÀI CŨ" — mở đầu phiếu (3–5 phút).
- **class MindmapNode** — Một nút trong sơ đồ tư duy điền khuyết. label có thể chứa [[blank:W]] để HS điền.
- **class MindmapBlock** — Sơ đồ tư duy điền khuyết — khung kiến thức bài học, HS điền các nút trống.
- **class Stage**
- **class LessonPackage**
- **class ChapterSummary** — Phiếu TỔNG KẾT CHƯƠNG (1 trang) — gom nhiều phiếu của một chương/tuần thành

### `src/schema/ngan_hang_quy_trinh.py`
_Quy trình dựng NGÂN HÀNG BÀI theo chương (Bước 0, trước thuyết minh — Thầy chốt 22/10/2026)._
- `khung_path(grade, subject, chuong)`
- `load_khung(grade, subject, chuong)`
- `chuong_dir(grade, subject, chuong)`
- `out_dir(grade, subject, chuong)`
- `kiem_ke(khung)` — Mọi file nguồn phải mở cho chương: [{file, nhom, viec}]. Không lọc trước bằng từ khoá.
- `kiem_ban_ghi(recs, co_san)` — Lỗi chặn: thiếu khoá, band lạ, fmt lạ, uu lạ, id trùng (trong lô hoặc với tab), file không tồn tại.
- `kiem_log(items, logs)` — Mỗi file kiểm kê phải có dòng trong log của việc (kể cả 0 bài + lý do).
- `tong_hop(r)`
- `gan_phieu(r, khung)` — Luật trong khung: chạy theo thứ tự; luật `dung` khớp ⇒ trả ngay nhãn đó; còn lại GOM nhiều nhãn
- `phut(r)`
- `dung_hang(recs, khung)` — Bản ghi → hàng 13 cột của tab (A Bài cụ thể … M Mã câu), sắp mức cao trước rồi ưu tiên nguồn.
- `nen(rows, nguong, min_len, tu_them)` — Thay cụm lặp bằng mã `~XX~` (gõ ít token hơn khi ghi), trả (rows_nen, [(mã, chữ)]).
- `giai_nen(rows, pairs)`
- `chia_khoi(rows, start_row, max_bytes)`
- `find_replace_requests(pairs, sheet_tab_id, r0, r1)` — Lệnh batchUpdate bung mã → chữ, chỉ trong vùng dòng [r0, r1] (đánh số 1 như Sheets).
- `doi_chieu(values, expected)` — So tab (get_values, hàng 1 = tiêu đề) với hàng mong đợi THEO MÃ CÂU (tab có thể đã sắp lại).
- `ma_con_sot(values)`

### `src/schema/ngan_hang_sheet.py`
_NGÂN HÀNG ĐỀ THEO CHƯƠNG = tab "Phân dạng …" trên Google Sheets (Thầy chốt 22/10/2026)._
- `snapshot_path(grade, subject, chuong)`
- `chuong_of_slug(text)` — 'thuyet-minh-lop-9c-chuong-05-duong-tron-ban-2' → 5.
- `parse_muc_y(s)` — 'a) TH · b) VD · c) VDC' → [('a','TH'),('b','VD'),('c','VDC')]; 'TH' → [('', 'TH')].
- `phieu_so(s)` — 'Phiếu 2 (bốn điểm, tiếp tuyến); luyện tập P5–P6' → {2, 5, 6}. 'Chưa có phiếu' → {}.
- `uu_so(s)`
- `from_values(values, sheet_id, tab, pulled_at)` — Bảng `get_values` thô (hàng 1 = tiêu đề) → snapshot dict. Bỏ hàng không có Mã câu.
- `load(grade, subject, chuong)` — Snapshot của chương, hoặc None nếu chương chưa có tab phân dạng.
- `index(snap)`
- `resolve(ma, idx)` — Tìm 1 ref trong tab. Cho phép trỏ một Ý của bài: 'ck1-ai-mo-2.b' / 'ck1-ai-mo-2b'.

### `src/schema/thuyetminh_spec.py`
_PHIẾU THUYẾT MINH (spec) — artifact MÁY-ĐỌC, là HỢP ĐỒNG chốt số câu trước khi soạn._
- **class SpecRow** — Một DẠNG bài trong phiếu, gắn band + số câu mỗi đoạn. Thời gian tự tính.
- **class SpecPhieu** — Một phiếu trong buổi (A = kỹ thuật, B = thực tế…).
- **class ThuyetMinhSpec** — Đặc tả 1 buổi học (≥1 phiếu) — hợp đồng số câu + nội dung khung.
- `row_minutes(row, rates)` — Phút mỗi đoạn của 1 dòng = số câu × phút/câu(đoạn, band) + số hình HS tự vẽ
- `phieu_band_counts(phieu)` — Tổng số câu theo {đoạn: {band: count}} của 1 phiếu (để so spec_gate sau).
- `phieu_band_minutes(phieu, rates)` — Phút theo {đoạn: {band: phút}} — ĐÃ gồm phút vẽ hình (`ve_hinh`), cộng vào
- `phieu_totals(phieu, rates)` — Tổng số câu + phút mỗi đoạn của phiếu.
- `rates_for_spec(spec)` — Phút/câu áp cho spec này (theo lớp/môn của spec).
- `he_so_con_lai(session_minutes, so_ca, kiem_tra_phut)` — Phần buổi CÒN LẠI cho phiếu sau khi cắt giờ kiểm tra chương (1.0 = cả buổi).
- `session_info(spec)` — Thông tin buổi (phút buổi, giải lao, ngân sách) từ tier_spec.

### `src/schema/tier_spec.py`
_Đọc `config/tier_spec.json` — RATE CARD cố định theo tầng lớp._
- `load_tier_spec(path)` — Đọc (và cache) tier_spec.json.
- `subject_block(spec, grade, subject)` — Khối cấu hình của (lớp, môn), vd ('lop-9','dai-so'). KeyError nếu chưa khai báo.
- `rates_for(spec, grade, subject, tier)` — Phút/câu mỗi đoạn×band cho (lớp, môn[, tầng]): gộp `rates` toàn cục với
- `draw_minutes(spec)` — Phút CỘNG THÊM cho mỗi hình HS phải TỰ VẼ (Thầy chốt 2026-07-26: 5′).
- `quick_minutes(spec)` — Phút/câu cho câu NHẬN BIẾT trắc nghiệm / điền chỗ chấm trên HÌNH VẼ SẴN
- `khung_minutes(spec)` — Phút/thẻ cho câu NHẬN BIẾT là KHUNG BÀI GIẢI đi thi (Thầy 04/11/2026: "HS sẽ không
- `load_ban_do(path)` — Đọc (và cache) `config/ban_do_vd_vdc.json` — chương nào CÓ bài VD/VDC trong đề.
- `phan_bo_vdc(grade, chuong)` — Chia khối 55% VD+VDC theo TẦN SUẤT VDC của chương (Thầy chốt 04/09/2026).
- `muc_tieu_vdc(grade, chuong)` — (mục tiêu VDC, trần điểm) của chương — "an-tron" cho kỳ I (trần 10,0),
- `chuong_co_vd(grade, chuong)` — Chương này có bài VD/VDC trong đề kiểm tra định kì không?
- `so_ca_yeu_cau(spec, grade, subject, tier, chuong)` — Số CA (buổi) mà một phiếu của tầng này phải trải, theo chương.
- `gop_vd_vdc(spec, grade, subject, tier)` — Tầng này soi tỉ lệ với VD và VDC GỘP làm một khối (Thầy chốt 30/08/2026)?
- `tier_ratio(spec, grade, subject, tier, chuong)` — Tỉ lệ NB-TH-VD-VDC (%) của tầng; None nếu tầng chưa chốt (vd X chuyên).
- `khuon_ratio(spec, grade, subject, tier, khuon)` — Tỉ lệ riêng theo KHUÔN phiếu (Thầy chốt 10/11/2026: phiếu chứng minh hình lớp C
- `target_counts(spec, grade, subject, tier, chuong)` — Số câu MỤC TIÊU mỗi đoạn×band cho (lớp, môn, tầng). {} nếu tầng chưa có tỉ lệ.

### `src/validators/__init__.py`
_Tầng trọng tài — kiểm thử KHÔNG ba phải trước khi cho compile._
- _(không có symbol công khai)_

### `src/validators/answer_gate.py`
_Cổng đáp án — chạy SymPy đối chiếu trường `check` (máy-đọc) của từng ProblemBlock._
- `check_answers(lesson)` — Trả (fails, inconclusive). `fails` CHẶN build; `inconclusive` chỉ cảnh báo.

### `src/validators/bank_gate.py`
_bank_gate — cổng CHẤT LƯỢNG tab phân dạng (Thầy chốt 03/11/2026, mục 8 sheet quy chuẩn)._
- `check_bank(snap)` — Trả (errors, warnings) cho một snapshot tab phân dạng.

### `src/validators/dan_dat_gate.py`
_Cổng DẪN DẮT phiếu — gom các góp ý Thầy nhắc đi nhắc lại khi duyệt phiếu 2 ch.V 9C_
- **class _OTrong**
- `check_muon_hinh(lesson)`
- `check_de_den_kho(lesson)`
- `check_khuon_bon_diem(lesson)`
- `check_khung_bai_giai(lesson)`
- `check_tieu_de_truoc_btvn(lesson)`
- `check_dich_buoi(lesson)`
- `la_khuon_moi(lesson)` — Phiếu dựng theo khuôn thang dẫn dắt (03/11/2026): có btvn_phieu_rieng hoặc có stage practice2.
- `check_loi_xung_ho(lesson)`
- `check_luyen_tap_2_va_btvn_chung_minh(lesson)` — Luyện tập 2 (Chặng 4 - practice2) và bài chứng minh tự luận BTVN:
- `check_phieu_btvn(lesson)` — Thầy chốt 04/11/2026: phiếu tạo từ giờ (khuôn mới) phải tách BTVN thành Phiếu BTVN riêng.
- `check_khong_trung_de(lesson)` — Hai bài (hoặc ví dụ và bài) trong một phiếu không được cùng một đề.
- `check_hinh_nen_thu_tu(lesson)` — Hình nền (có `tikz_gv`) chỉ in điểm đề CHO SẴN, trước bước dựng đầu tiên.
- `check_mat_do_o_trong(lesson)`
- `check_dien_khuyet_chi_vi_du(lesson)` — CHẶN (luat_16_11): bài tập — mọi chặng, cả BTVN — không có ô điền / khung "hoàn thành
- `check_vd_chi_de(lesson)` — CHẶN (luat_16_11): bài VD (mọi thẻ trong đề là [VD]/[VDC], hoặc không thẻ mà level ≥ 3)
- `check_an_nguon_hs(lesson)` — CHẶN (luat_16_11 hoặc đề thi HS, §16 — 23/11/2026): bản HS không được in nguồn đề trần.
- `check_khung_ly_thuyet(lesson)` — CẢNH BÁO (luat_16_11, §16 — 23/11/2026): chặng Kiến thức cần nhớ nên chia khung `noted`
- `check_mo_man_23_11(lesson)` — CẢNH BÁO (luat_16_11, §16 — 23/11/2026): đầu chặng `review` phải có `opener` 3–5 phút,
- `check_hinh_ly_thuyet_hinh_hoc(lesson)` — CẢNH BÁO (luat_16_11, §16 — 23/11/2026, cột E checklist): phiếu Hình học phải có hình
- `check_de_thi_de_den_kho(lesson)` — CẢNH BÁO (§16 — 23/11/2026): đề kiểm tra HS nên sắp câu hỏi theo thứ tự từ dễ đến khó
- `check_dan_dat_chan(lesson)`
- `check_dan_dat_canh_bao(lesson)`

### `src/validators/de_gate.py`
_de_gate — soi ĐỀ VÔ LÝ trong thuyết minh đề TRƯỚC khi Thầy chốt & người ra đề viết đề._
- `check_de(spec)` — Trả (errors, warnings). errors CHẶN build; warnings chỉ cảnh báo.

### `src/validators/difficulty_gate.py`
_Cổng gác SÀN độ khó — chống đẻ ra phiếu ngây ngô dưới tầm học sinh._
- **class DifficultyProfile**
- **class DifficultyReject**
- `load_profile(path)`
- `check_difficulty(lesson, profile)`
- `check_ramp(lesson, profile)` — Cổng ĐỘ DỐC (cảnh báo, KHÔNG chặn build): tầng Mở rộng phải là thang nhiều

### `src/validators/docx_gate.py`
_Cổng soát bản Word (.docx) TRƯỚC khi giao — chạy trên file đã ghi ra, đối chiếu nguồn JSON._
- `check_order(root, part)`
- `check_docx(path, expect_problems, expect_maths, min_images, branded)` — `branded=False`: tài liệu KHÔNG có header/footer (thuyết minh — y bản PDF).

### `src/validators/duration_gate.py`
_duration_gate — kiểm thời lượng & tỉ lệ NB-TH-VD(-VDC) cho phiếu PHÂN TẦNG._
- `band_counts(lesson)` — Đếm số câu LUYỆN TẬP theo {onclass|btvn: {band: n}} — đơn vị ý nhỏ/thẻ mức.
- `figure_given_counts(lesson)` — Trong số câu trên, bao nhiêu câu làm trên HÌNH VẼ SẴN (`figure_given`) —
- `khung_counts(lesson)` — Trong số câu trên, bao nhiêu câu nằm trong KHUNG BÀI GIẢI đi thi (đề có "hoàn thành
- `draw_counts(lesson)` — Đếm số BÀI phải TỰ VẼ HÌNH theo {onclass|btvn: {band: n}} — mỗi bài 1 hình
- `so_do_tally(lesson)` — Bài có `phut_so_do` (Thầy 05/11/2026): {đoạn: {band: [số bài, tổng phút]}}, thay định mức của band.
- `ve_tiep_minutes(lesson)` — Phút HS VẼ TIẾP lên hình nền in sẵn (`ve_tiep`, Thầy 04/11/2026: +2–4′ mỗi câu),
- `check_vdc_cuoi_bai(lesson)` — VDC chỉ được nằm ở Ý CUỐI của bài — mỗi bài tối đa MỘT thẻ [VDC].
- `check_duration(lesson)` — Cảnh báo khi phiếu tầng lệch quỹ phút hoặc tỉ lệ (đọc chuẩn từ tier_spec).

### `src/validators/figure_gate.py`
_Cổng gác ĐỀ ↔ HÌNH — chặn hai lỗi đã lọt tới Thầy ở phiếu B/C chương III lớp 7._
- **class FigureViolation**
- `check_figure_symbols(lesson)` — Đề nhắc ký hiệu nào thì hình phải dán đủ ký hiệu đó.
- `check_clone_problems(lesson, max_clones)` — Cùng một đề chép quá `max_clones` lần → lấp chỗ, phải dệt lại.
- `check_hinh_thieu(lesson)` — Hai lỗi Thầy đã bắt ở phiếu B, còn sót ở phiếu E:
- `check_image_paths(lesson_path)` — Ảnh phải trỏ ĐƯỜNG DẪN TƯƠNG ĐỐI theo folder phiếu, và file phải có thật.
- `check_figures(lesson)` — VI PHẠM CHẶN — hai lỗi đã có bằng chứng Thầy trả phiếu, kho hiện sạch nên
- `warn_figures(lesson)` — CẢNH BÁO (chưa chặn) — `check_hinh_thieu` bắt đúng nhưng đang dính ~60 chỗ ở

### `src/validators/geometry_gate.py`
_Cổng hình học — SymPy YẾU với hình học tổng hợp nên KHÔNG được "duyệt mù"._
- `is_geometry(problem)`
- **class GeometryViolation**
- `check_geometry_problems(problems)` — Trả về danh sách vi phạm: bài hình chưa có nhãn human_verified (rỗng = đạt).

### `src/validators/latex_sanitizer.py`
_Chốt bảo mật LaTeX — quét và TỪ CHỐI mọi lệnh có thể thực thi mã / đọc-ghi file._
- **class UnsafeLatexError** — Phát hiện lệnh LaTeX nguy hiểm trong nội dung — từ chối, không tự sửa.
- `find_unsafe(text)` — Trả về danh sách tên lệnh nguy hiểm tìm thấy (rỗng nếu sạch).
- `sanitize(text)` — Trả lại `text` y nguyên nếu an toàn; ném UnsafeLatexError nếu phát hiện vi phạm.

### `src/validators/loi_giai_thi_gate.py`
_loi_giai_thi_gate — gác ĐÁP ÁN đề kiểm tra / đề ôn tập phải trình bày như HS ĐI THI._
- `check_loi_giai_thi(lesson)` — CHẶN (đề `de_thi`): ⇔ trong lời giải, hệ thức lượng dùng trực tiếp, bài hình thiếu hình.
- `check_tuong_duong_phieu(lesson)` — CHẶN (phiếu học tập, mọi theme trừ `de_thi` — đã có check_loi_giai_thi): dấu ⇔ ở BẤT KÌ

### `src/validators/nhan_hinh_gate.py`
_Cổng NHÃN HÌNH BỊ NÉT VẼ ĐÈ — góp ý chương V lớp 9C (26/09/2026)._
- `nhan_bi_de(tikz)` — Danh sách nhãn (chữ) bị nét vẽ cắt ngang trong một hình TikZ.
- `check_nhan_hinh(lesson)` — Cảnh báo nhãn điểm bị đoạn thẳng / đường tròn cắt ngang.

### `src/validators/print_gate.py`
_print_gate — soi BẢN IN sau khi build: trang loãng, tiêu đề chặng mồ côi._
- `check_print_layout(pdf, dau_muc)` — Cảnh báo bố cục bản in. [] khi sạch hoặc không soi được.

### `src/validators/schema_validator.py`
_Kiểm toàn vẹn cấu trúc GÓI BÀI ngoài Pydantic._
- **class SchemaReport**
- `check_khoa_la(raw)` — Soi JSON THÔ tìm trường không có trong schema — pydantic sẽ ÂM THẦM VỨT ĐI.
- `validate_lesson_structure(lesson)`

### `src/validators/sgk_style_gate.py`
_sgk_style_gate — soi LỜI GIẢI có trình bày theo đúng khuôn SGK không._
- `check_sgk_style(lesson)` — Cảnh báo trình bày lệch chuẩn SGK. Trả list chuỗi (rỗng = sạch).
- `check_vi_du_style(lesson)` — Mỗi khối `noted variant=example` chứa "Ví dụ N." phải là một BÀI GIẢI đầy đủ:
- `check_goi_ten_canh(lesson)` — Cảnh báo dòng vừa gọi tên cạnh đối/kề/huyền vừa viết tỉ số lượng giác.

### `src/validators/spec_gate.py`
_spec_gate — so số câu phiếu (JSON) với HỢP ĐỒNG thuyet-minh.json cạnh bên._
- `check_spec_conformance(lesson, lesson_path)` — [] nếu không có spec cạnh bên (opt-in) hoặc khớp; ngược lại list cảnh báo.
- `check_co_luat(lesson, spec, phieu)` — Cờ luật của phiếu phải khớp thuyết minh cạnh bên.
- `check_dang_mapping(lesson, phieu, tol)` — Soi phiếu thật có TƯƠNG ỨNG THẬT RÕ với thuyết minh không (Thầy chốt 14/08/2026).

### `src/validators/staleness_gate.py`
_staleness_gate — PDF trong `outputs/` có còn khớp nguồn sinh ra nó không?_
- **class Stale**
- `check_stale(out_dirs)` — Soi mọi PDF trong các thư mục output đã cho. [] = mọi bản in còn khớp nguồn.
- `tom_tat(stales)` — Một dòng đếm theo lý do, để in ở cuối bản audit.

### `src/validators/sympy_solver.py`
_Trọng tài Đại số — giải ĐỘC LẬP bằng SymPy rồi đối chiếu với đáp án con người._
- **class VerdictStatus**
- **class Verdict**
- `to_expr(latex_or_text)` — Phân tích LaTeX (hoặc biểu thức sympy text) thành biểu thức SymPy.
- `solve_equation(equation, symbol)` — Giải độc lập phương trình một ẩn. Chấp nhận 'lhs = rhs' hoặc biểu thức = 0.
- `check_solution_set(equation, claimed, symbol)` — So khớp tập nghiệm SymPy giải được với tập nghiệm con người tuyên bố.
- `verify_identity(lhs, rhs)` — Chứng minh đẳng thức: rút gọn (lhs - rhs) về 0 thì OK.
- `prove_quadratic_nonneg(expr, symbols)` — Chứng minh `expr >= 0 với mọi biến thực` cho biểu thức BẬC HAI thuần nhất.

### `src/validators/thuyetminh_gate.py`
_thuyetminh_gate — soi GIỜ VÔ LÝ trong phiếu THUYẾT MINH (spec) TRƯỚC khi Thầy chốt._
- `check_thuyetminh(spec)` — Trả (errors, warnings). errors CHẶN build; warnings chỉ cảnh báo.
- `check_scaffold_rails(spec)` — Mỗi phiếu phải có ĐỦ hai giàn giáo NB: 've-hinh' (môn hình) và 'dien-khuyet'.
- `check_source_refs(spec)` — KHÔNG BỊA ĐỀ: mọi dòng phải trỏ nguồn, TRỪ dòng loại 'NB lẻ LT' (câu hỏi thẳng
- `check_nguon_sheet(spec)` — CHỈ BỐC BÀI TỪ SHEET PHÂN DẠNG (Thầy chốt 22/10/2026): chương nào đã có tab phân
- `check_bai_goc(spec)` — LỖI: bốc câu đã ghi 'Bỏ' ở cột Trạng thái. CẢNH BÁO: trong một phiếu, hai dòng
- `check_ti_le_nguon(spec)` — Cảnh báo phiếu lớp C THCS lệch tỉ lệ nguồn: đề thi ≥50% · SGK ≥20% · STK ≤30%.
- `check_chuong_level(spec)` — Thầy chốt 14/08/2026: TỪ GIỜ CHỈ LÀM THUYẾT MINH CẤP CHƯƠNG, mọi khối.
- `check_kiem_tra_chuong(spec)` — Spec cả chương phải chừa ≥45′ kiểm tra chương ở PHIẾU CUỐI (`kiem_tra_phut`)
- `check_meta_wrap(tex)` — Soi BẢNG ĐẦU của thuyết minh ĐÃ RENDER: ô nào nhiều mục mà không xuống dòng,
- `check_loai_4b(spec)` — Cảnh báo dòng spec chưa khai `loai`, hoặc khai nhãn không thuộc 7 loại §4b,
- `check_nb_theo_ppd(spec)` — Trả (errors, warnings) theo quy trình tạo phiếu thuyết minh từ phiếu phân dạng.
- `goi_y_kien_thuc_nen(spec)` — Nền mà spec CÓ DÙNG nhưng CHƯA KHAI. Bỏ qua thứ chính là nội dung của chương
- `check_kien_thuc_nen(spec)` — Spec CÓ nội dung thì bắt buộc có khối KIẾN THỨC NỀN (bản mẫu chương IV/V).
- `check_thoiluong(spec)` — Khối THỜI LƯỢNG phải có, không giả định kiểm tra 15′, và TỔNG phải khớp phép cộng.

### `src/validators/trinh_bay_gate.py`
_trinh_bay_gate — gác CÁCH TRÌNH BÀY phiếu (Thầy chốt 24/09/2026)._
- `check_lenh_dinh_chu(lesson)` — CHẶN: lệnh LaTeX trần dính liền chữ → Tectonic gãy ngay lúc build.
- `check_trinh_bay(lesson)` — Cảnh báo về cách trình bày (không chặn).
- `check_nhip_loi_giai(lesson)` — Cảnh báo lời giải không theo nhịp bài thi: dồn nhiều bước một dòng, "Vậy" dính dòng

### `src/validators/vi_du_gate.py`
_Cổng VÍ DỤ MẪU ↔ BÀI TẬP — Thầy chốt 21/09/2026 (chấm phiếu chương V Hình 9B)._
- `check_vi_du_trung_bai(lesson, nguong)` — Ví dụ mẫu KHÔNG được là bài tập chép lại đổi số.
- `check_vi_du_di_cung_bai(lesson)` — Mỗi ví dụ phải đứng NGAY TRƯỚC nhóm bài của dạng đó (Thầy chốt 08/09 + 21/09).
- `check_vi_du_dien_khuyet(lesson, toi_thieu)` — Ví dụ mẫu = BÀI ĐIỀN KHUYẾT thầy trò cùng làm (Thầy chốt 21/09/2026).
- `check_goi_y_thong_hieu(lesson)` — Phiếu luyện tập chương: MỌI câu Thông hiểu (level 2) phải có `hints`.
- `check_fill_math_long_nhau(lesson)` — Ô nằm TRONG $…$ mà đáp án lại tự bọc $…$ ⇒ Tectonic chết "Missing } inserted".
- `check_so_tren_hinh_vi_du(lesson)` — Viết lại đề ví dụ mà quên sửa số ghi trên hình ⇒ đề một đằng, hình một nẻo.
- `check_vi_du_ket_luan(lesson)` — Câu "Vậy …" của ví dụ phải có ô [[fill:]] — kết luận là thứ HS cần điền.
- `check_vi_du_lo_dap_an(lesson)` — Ô [[fill:số]] ở trên mà dòng dưới (kể cả câu "Vậy") lại in trần con số đó.
- `check_vi_du(lesson)` — Chạy cả bốn luật một lượt (dùng trong `validate` / `audit`).

### `src/validators/visual_linter.py`
_Trọng tài Thị giác — xử lý BẰNG CODE XÁC ĐỊNH (không giao LLM)._
- `find_text_escape_issues(text, loc)` — Cảnh báo escape (%/# thô mọi nơi, & thô ngoài $...$, glyph tofu) cho MỘT chuỗi
- `find_presentation_warnings(lesson)` — Cảnh báo trình bày (không chặn build): chú thích GV lọt phiếu HS; nhiều ý
- `wrap_long_math(latex, max_len)` — Nếu công thức dài hơn `max_len` ký tự, bẻ tại quan hệ thành aligned.
- **class BuildLogReport**
- `scan_build_log(log_text)`


## config/

### `config/settings.py`
_Cấu hình tập trung — đọc biến môi trường từ .env (KHÔNG hardcode key)._
- _(không có symbol công khai)_


## scripts/

### `scripts/ap_bo_delta_phay_ch6_9c.py`
_Áp kết quả Gemini "bỏ Δ′" (Thầy 16/11/2026) vào hai script nguồn ch.VI 9C bản 2._
- `thay(src, cu, moi, ten)`
- `esc(s)`
- `main()`

### `scripts/audit_l1_l5.py`
_KIỂM ĐỊNH CHẤT LƯỢNG NGÂN HÀNG CÂU HỎI LỚP 9: QUÉT BỘ LỌC L1–L5,_
- `clean_text(s)` — Chuẩn hoá văn bản đề bài để so khớp trùng lặp.
- `mask_digits(s)` — Thay toàn bộ số bằng <N> để phát hiện bài clone đổi số.
- `audit_bank()`

### `scripts/batch_score_bank.py`
_CHẤM T1-T8 VÀ ĐIỀN DẠNG ĐỀ THI HÀNG LOẠT CHO TAB 'NGÂN HÀNG CÂU' — ĐỢT 3._
- `get_chapter_key(ch_str)`
- `score_row(r)`
- `main()`

### `scripts/bo_cau_ck1_lop7.py`
_BỐC CÂU bộ đề CUỐI HỌC KÌ I TOÁN 7 (KNTT, Hà Nội) — BẢN 2 (12/11/2026, Thầy giao lại):_
- `key(de, q)`
- `ok(q, de)`
- `sach(q)`
- `chuan(nd)`
- `na_na(q)`
- `la_tim_x(q)`
- `la_tinh(q)`
- `mo_ta(de, q)`
- `nhan(de, q)`
- `chon_y(dang_list, ht_ok, loc)` — Một ý lẻ theo dạng (ưu tiên dạng đứng trước); trong dạng: câu sạch, đã chép, đề nguồn ít dùng.
- `nhom_bai(d, cap1)` — Gom ý theo bài: 'II.4a' → 'II.4'; 'II.4.2a' → 'II.4.2' (cap1: → 'II.4', gộp cả bài lớn).
- `chon_bai(nhom_dang, dmin, dmax, can_co, uu_tien, muc_tieu, cap1)` — Nguyên một bài tự luận của một đề: mọi ý thuộc nhom_dang, có đủ các dạng can_co.
- `chon_vdc(dang_list)` — VDC: nguyên bài (bài 5a, 5b lấy cả), dạng theo thứ tự ưu tiên.
- `bai(k, ten, loai, tong, items)`
- `de_on(so, vdc)`
- `de_ct(so, vdc)`
- `refs(D)`
- `main()`

### `scripts/bo_lap_pt_viete_9c.py`
_Cắt dạng "lập phương trình bậc hai nhận hai số làm nghiệm" khỏi phiếu C Viète ch.VI 9C,_
- `kiem(pt, x1, x2, c_sym, c_val)` — pt = 0 phải nhận x1, x2 làm nghiệm (thay c nếu có).
- `nb_dien(nhan, pt, x1, tong, x2)`
- `nb_tu(nhan, pt, x1, tong, x2)`
- `th(nhan, de_dong, x1, tong, x2_bt, x2, he, tich_bt, gia_tri, nguon)`
- `ghep(dan, cap)`
- `main()`

### `scripts/build_ban_do_vd_vdc.py`
_Dựng PDF 'BẢN ĐỒ VD/VDC THEO CHƯƠNG' từ config/ban_do_vd_vdc.json — cho Thầy & sếp duyệt._
- `tex(s, n)` — Escape sang LaTeX; `n` cắt bớt độ dài (trích dẫn đề bài in trong ô bảng).
- `bang_khoi(ma_khoi, khoi, so_mt)`
- `main()`

### `scripts/build_beamer_pdf.py`
_Script dựng file Beamer LaTeX và biên dịch ra PDF cho bài thuyết trình hướng dẫn Giáo viên mới._
- _(không có symbol công khai)_

### `scripts/build_ch9_p1_p2.py`
_Sinh Phiếu 1 (phieu-a) và Phiếu 2 (phieu-b) Chương IX lớp 9C theo Luật 16/11 + Checklist 23/11._
- `pt(r, deg)`
- `inter(p1, p2, p3, p4)`
- `side_by_side(intro, body, tikz_code, fig_label, max_h)`
- `centered_fig(intro, tikz_code, fig_label, max_h, max_w)`
- `right_angle_mark(v, p1, p2, size)`
- `build_phieu_a()`
- `build_phieu_b()`
- `main()`

### `scripts/build_ch9_p3_p4.py`
_Sinh Phiếu 3 (phieu-c) và Phiếu 4 (phieu-d) Chương IX lớp 9C theo Luật 16/11 + Checklist 23/11._
- `pt(r, deg)`
- `ptv(r, deg)`
- `inter(p1, p2, p3, p4)`
- `proj(p, a, b)` — Foot of perpendicular from p to line ab.
- `right_angle_mark(v, p1, p2, size)`
- `side_by_side(intro, body, tikz_code, fig_label, max_h)`
- `centered_fig(intro, tikz_code, fig_label, max_h, max_w)`
- `build_phieu_c()`
- `build_phieu_d()`
- `main()`

### `scripts/build_ch9_p5_p6.py`
_Sinh Phiếu 5 (phieu-e) và Phiếu 6 (phieu-f) Chương IX lớp 9C theo Luật 16/11 + Checklist 23/11._
- `ptv(r, deg)`
- `inter(p1, p2, p3, p4)`
- `proj(p, a, b)`
- `sec_inter(p_on, p_dir)`
- `right_angle_mark(v, p1, p2, size)`
- `side_by_side(intro, body, tikz_code, fig_label, max_h)`
- `build_phieu_e()`
- `build_phieu_f()`
- `main()`

### `scripts/build_exam_weights.py`
_Sinh file WEIGHT dẫn xuất từ ngân hàng đề (đã gắn band/phut) — "trọng số tần suất"._
- `build()`
- `main()`

### `scripts/build_lop8_bank_data.py`
_TRÍCH XUẤT, CHUẨN HOÁ VÀ CHẤM ĐIỂM SƯ PHẠM TOÀN BỘ KHO ĐỀ LỚP 8 (3.141 CÂU)._
- `get_ch_key_8(ch_str)`
- `normalize_school(name)`
- `extract_and_score()`

### `scripts/build_luoi_dang_ck1_lop9.py`
_Tạo LƯỚI DẠNG đề CUỐI KÌ 1 Toán 9 Hà Nội — gắn dạng theo kho đề thực tế._
- `clean_school_name(raw_slug, text)`
- `parse_exam_problems(raw_slug, text)` — Phân loại từng bài của đề thi dựa vào văn bản OCR và từ khóa chuẩn.
- `main()`

### `scripts/build_ngan_hang_678.py`
_NGÂN HÀNG CÂU lớp 6-7-8 (TẦNG 1 — máy dựng) từ kho đề Hà Nội đã tải._
- `nfc(s)`
- `nhan_file(p)`
- `duong_txt(p)`
- `tao_text(p)` — Như ocr_kho_de.job nhưng nhận cả đề ở de-thi-lech-kntt/ (cùng cây lop-N/<kỳ>/).
- `lay_text(p)`
- `tach_y(text)` — [(nhãn ý, đoạn)] — '' khi bài không có ý. Hỗ trợ bài chia phần 1., 2. rồi a), b).
- `dong_dau(text, n)`
- `phan_hdc(raw, het_de)`
- `dap_an_tn(hdc)` — {số câu: chữ} từ bảng 'Câu 1 2 3…' / 'Đáp án B C A…' hoặc dạng '1.B 2.C'.
- `barem_bai(hdc)` — {số bài: khối HDC thô} — chỉ phần sau bảng trắc nghiệm, cắt theo mốc Bài/Câu.
- `doc_vdc_mat()` — (lớp, kỳ, 50 kí tự đầu tên file) → chương (số La Mã) của CÂU CUỐI ĐỀ đã phân loại bằng mắt.
- `nhan_chuong(lop)` — số La Mã → nhãn đầy đủ ('II' → 'II. Chia hết').
- `chon_chuong(lop, ky, thuong, la_hinh, chs, nhan)` — (nhãn chương, cờ đoán). Ưu tiên chương từ khoá NẰM TRONG phạm vi kỳ; không có thì
- `so_trang(raw, doan)`
- `dung_mot_de(lop, ky, p, nguon, raw, lech)`
- `giu_tang2(dich, d)` — Chép trường tầng 2 của bản cũ (cùng id câu) sang bản vừa dựng.
- `main(argv)`

### `scripts/build_on_tap_thi_thu.py`
_ÔN TẬP THEO PHẦN — gom đề bài từ CÁC ĐỀ THI THỬ VÀO 10 Hà Nội, mỗi phần một tệp._
- `tex(s)`
- `phan_de(t)`
- `cat_anh(pdf, i_moc, moc, cao, het)` — Cắt dải ảnh của bài thứ `i_moc` — một tệp PNG cho mỗi trang mà bài đó trải qua.
- `tach_bai(pdf)` — [(nhãn bài, nguyên văn)] của phần ĐỀ. [] nếu PDF không có lớp text.
- `gan_phan(bais)` — (phần, nhãn, nguyên văn). Đề đúng 5 bài thì gán theo THỨ TỰ (khuôn đề Sở);
- `gom()` — Gom theo phần, LẤY MỐC TỪ BBOX làm nguồn duy nhất.
- `render(ph, muc)`
- `main()`

### `scripts/build_phieu_3.py`
_Dựng lại Phiếu 3 ch.V lớp 9C (Bài 16 SGK: Tính chất hai tiếp tuyến cắt nhau)._
- `fig(f, cap)`
- `mcq(stem, opts, tag, cols)`
- `P(label, dang, tier, statement, answer, level, figure, slide, draw, hints, quy_trinh)`
- `card(text, cap, f)`
- `h_khampha()`
- `h_concept1()`
- `h_concept2()`
- `h_concept3()`
- `h_concept4()`
- `h_bai1()`
- `h_bai2()`
- `khung(tikz)`
- `nen(f, full_tikz)`
- `h_vidu1_gv()`
- `h_vidu1_nen()`
- `h_bai3_gv()`
- `h_bai3_nen()`
- `h_vidu2_gv()`
- `h_vidu2_nen()`
- `h_bai4_gv()`
- `h_bai4_nen()`
- `h_bai5_gv()`
- `h_bai5_nen()`
- `h_btvn1()`
- `h_btvn2_gv()`
- `h_btvn2_nen()`
- `h_bai6_gv()`
- `h_bai6_nen()`
- `h_btvn3_gv()`
- `h_btvn3_nen()`
- `main()`

### `scripts/build_so_dang_bai.py`
_SỔ DẠNG BÀI — mỗi (tiểu) dạng trong đề Hà Nội: tần suất · nhận dạng · các bước · lỗi hay gặp ·_
- `kiem_bai(k)` — Trả danh sách lỗi (rỗng = đúng).
- `kiem_tat_ca(muc)`
- `tan_suat(lop)`
- `dong_tan_suat(ts, chi_ky)`
- `xuong_dong(dong)` — Một bước lời giải → nhiều dòng: câu văn mới xuống dòng; chuỗi biến đổi dài xuống dòng
- `esc(s)` — Thoát kí tự đặc biệt cho chuỗi THUẦN VĂN BẢN (nguồn, tên file).
- `render(lop, muc)`
- `main(argv)`

### `scripts/build_template_sheets.py`
_Script dựng trọn bộ 4 Tab Template Google Sheets mẫu chuẩn cho MathTech:_
- `run_raw_batch(requests, desc)`
- `run_write_batch(operations, desc)`
- `setup_grids_and_widths()` — Thiết lập số hàng cột, frozen panes, tab colors và độ rộng cột cho 3 tab.
- `populate_tab1_data()` — Đổ dữ liệu và công thức chuẩn cho Tab 1: 01_Template_Phan_Dang.
- `populate_tab2_data()` — Đổ dữ liệu và công thức chuẩn cho Tab 2: 02_Template_Thuyet_Minh (Spec).
- `populate_tab3_data()` — Đổ dữ liệu và công thức chuẩn cho Tab 3: 03_Template_De_Thi_KTC.
- `populate_tab4_data()` — Đổ dữ liệu và công thức chuẩn cho Tab 4: 04_Template_Quan_Tri_Tien_Do.
- `format_all_tabs()` — Áp dụng màu sắc, viền kẻ, căn lề và conditional formatting chuyên nghiệp.
- `main()`

### `scripts/build_trich_vdc.py`
_Dựng PDF 'TRÍCH XUẤT CÂU VDC' — in NGUYÊN VĂN đề bài để Thầy kiểm có thật là VDC không._
- `tex(s, n)`
- `tu_bank()` — Câu VDC của lớp 9 HK1 từ ngân hàng — chỉ lấy ĐỀ ĐẦY ĐỦ (tổng 9-10,5đ).
- `tu_text()` — Câu cuối đề của cả 4 khối, trích từ text PDF.
- `bang_trich(rows)`
- `bang_phan_loai(rows)` — Chương nào chỉ TH · TH+VD · TH+VD+VDC — VDC lấy từ chính bảng trích trên.
- `main()`

### `scripts/build_vd_vdc_tab.py`
_TẠO & ĐỊNH DẠNG TAB 'Thống kê VD - VDC' TRÊN GOOGLE SHEETS LỚP 9._
- `run_raw_batch(requests, desc)`
- `step1_expand_grid_and_tab_color()`
- `build_dashboard_rows()`
- `build_list_header_rows()`
- `make_vd_formulas(row_num, offset)`
- `step2_write_dashboard_and_header()`
- `step3_populate_vd_vdc_rows()`
- `step4_format_and_style()`
- `main()`

### `scripts/cat_gio_phieu_f_9c.py`
_Lượt 2 phiếu F ch.VI 9C (12/11/2026): cắt ~20′ cho vừa 135′ (buổi có KT chương 45′)._
- `bo_y_c(s)` — Cắt từ '[[br]]c) ' đến hết (ý c luôn là ý cuối).
- `doi_so(s)`
- `di(o)`

### `scripts/chia_lo_lop8.py`
_LẬP KẾ HOẠCH CHIA LÔ QUÉT VÀ SOÁT ĐỀ LỚP 8 TỪ ẢNH PDF GỐC._
- `main()`

### `scripts/chon_cau_ch10_9c.py`
- `loai_nguon(uu, ma)`
- `phut(vai, muc, n, nb)`
- `dung()`
- `bao_cao(out)`

### `scripts/chon_cau_ch6_9c.py`
- `loai_nguon(uu, ma)`
- `phut(vai, muc, n, nb)`
- `dung()`
- `bao_cao(out)`

### `scripts/chon_cau_ch7_9c.py`
- `ma_de_kt()` — Mã câu đề KT gộp VII+VIII (dựng 16/11) dùng — phiếu không được dùng lại (18/11).
- `loai_nguon(uu, ma)`
- `phut(vai, muc, n, nb)`
- `dung()`
- `bao_cao(out)`

### `scripts/chon_cau_ch8_9c.py`
- `load_bank()`
- `ma_de_kt()`
- `loai_nguon(uu)`
- `diem_tu_T(T)`
- `check()`
- `ghi()`

### `scripts/chon_cau_ch9_9c.py`
_Chọn câu chương IX lớp 9C — bản 25/11/2026 (cân giờ thật, bỏ trùng cấu hình, đúng tiến độ)._
- `loai_nguon(uu, ma)`
- `dung()`
- `kiem(rows)`
- `main()`

### `scripts/chuan_bi_boc_vao_10.py`
_Tiền xử lý kho đề Vào 10 Hà Nội: khử trùng với Sheet cũ, tách trang ĐỀ (bỏ HDC), xuất ảnh PNG & chia lô._
- `main(argv)`

### `scripts/ck1_lop5_ke_hoach.py`
_KẾ HOẠCH Ô — 3 đề ÔN TẬP + 3 đề CHÍNH THỨC cuối HK1 Toán 5 KNTT (Claude chốt 15/11/2026)._
- _(không có symbol công khai)_

### `scripts/ck1_lop8_phu_dang.py`
_Lớp vá CK1 lớp 8 — BỎ PHÂN THỨC, khung 6 bài theo đề thật (Thầy chốt 13/11/2026)._
- `ap_dung(DE, QUAN)`
- `bang_moi(DE, tien_bo, theo_doi)` — Bảng 'Bản đồ dạng bài' + 'Phiếu theo dõi' trong ma trận: dựng lại theo khung 6 bài (đề cũ viết cứng phân thức).
- `ghi_bo_de()` — Mã dạng từng ý (Gemini gắn khi dựng, Claude soát) ⇒ bo-de.json cho phu_dang_gate --khoi 8.

### `scripts/ck1_lop9_can_bo_sung.py`
_BỔ SUNG CÂU CĂN THỨC DẠNG SỐ cho 6 đề CK1 lớp 9 (3 đề ôn + 3 đề chính thức)._
- `tong_diem(chuoi)`
- `ap_dung(DE, y, BR)` — Sửa tại chỗ từng đề trong DE (dict khoá on-1…/ct1…).
- `ban_do_dang(DE, nhom)` — Bảng 'bản đồ dạng bài qua 3 đề' sinh thẳng từ ma trận ⇒ không bao giờ lệch đề.

### `scripts/ck1_lop9_phu_dang.py`
_PHỦ DẠNG cho 3 đề ÔN TẬP CK1 lớp 9 (lớp vá thứ ba, chạy SAU ck1_lop9_can_bo_sung.ap_dung)._
- `kiem_y(k, a)` — Tổng mốc chấm của một ý = điểm ghi ở đầu ý.
- `ap_dung_phu_dang(DE, QUAN)`

### `scripts/danh_muc_dang_ch10_9.py`
_Danh mục dạng ĐÓNG chương X Hình học 9 (Một số hình khối trong thực tiễn) — phân dạng theo PHƯƠNG PHÁP._
- `danh_muc()`
- `main()`

### `scripts/danh_muc_dang_ch6_9.py`
_Danh mục dạng ĐÓNG chương VI Đại số 9 — phân dạng theo PHƯƠNG PHÁP (Thầy 16/11/2026)._
- `danh_muc()`
- `main()`

### `scripts/danh_muc_dang_ch7_9.py`
_Danh mục dạng ĐÓNG chương VII Đại số 9 (Tần số, tần số tương đối) — phân dạng theo PHƯƠNG PHÁP._
- `danh_muc()`
- `main()`

### `scripts/danh_muc_dang_ch8_9.py`
_Danh mục dạng ĐÓNG chương VIII Đại số 9 (Xác suất của biến cố) — phân dạng theo PHƯƠNG PHÁP._
- `danh_muc()`
- `main()`

### `scripts/danh_muc_dang_ch9_9.py`
_Danh mục dạng ĐÓNG chương IX Hình học 9 (Đường tròn ngoại tiếp và đường tròn nội tiếp) — phân dạng theo PHƯƠNG PHÁP._
- `danh_muc()`
- `main()`

### `scripts/day_ngan_hang_vao_10_sheet.py`
_Gộp, kiểm định & đẩy ngân hàng đề Vào 10 Hà Nội lên tab 47 cột của Google Sheet 'Phân dạng lớp 9'._
- `validate_and_normalize(records)`
- `build_sheet_rows(records)`
- `push_to_google_sheet(rows)`
- `main(argv)`

### `scripts/de_chinh_thuc_ck1_lop5_kntt.py`
_BỘ ĐỀ KIỂM TRA CHÍNH THỨC CUỐI HỌC KÌ 1 (CK1) TOÁN 5 KẾT NỐI TRI THỨC (KNTT) - NĂM HỌC 2024-2025 & 2025-2026._
- `d(x)`
- `format_bai1_text(statement)`
- `format_bai2_text(statement)`
- `format_bai3_text(statement)`
- `make_de_json(k, D)`
- `make_mt_json(k, D)`

### `scripts/de_chinh_thuc_ck1_lop8.py`
_3 ĐỀ KIỂM TRA CUỐI HỌC KÌ I CHÍNH THỨC — TOÁN 8 (90 PHÚT - KẾT NỐI TRI THỨC)._
- `d(x)`
- `st(text, diem)`
- `bo_tuong_duong(t)` — HS đi thi KHÔNG dùng dấu ⇔ (Thầy 01/10/2026): mỗi phép biến đổi xuống một dòng.
- `y(nhan, diem, steps)`
- `tn(cau, de, options, dap, giai, nd, ch, muc, nguon, level)`
- `kiem_nguon()`
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_bay(rows)`
- `bang_dap_an_tn(D)`
- `bang_tien_bo()`
- `bang_theo_doi()`
- `khoi_tn(c, co_loi_giai)`
- `khoi_bai(b)`
- `de_json(k, D)` — Khung 6 bài (13/11/2026, bỏ phân thức): TN · Bài 1–2 · Bài 3–4 · Bài 5 hình · Bài 6 VDC.
- `khoi_dap_an_bai(D, j)`
- `mt_json(k, D)`

### `scripts/de_chinh_thuc_ck1_lop9.py`
_3 ĐỀ KIỂM TRA CUỐI HỌC KÌ I CHÍNH THỨC — TOÁN 9 (90 PHÚT)_
- `d(x)`
- `st(text, diem)`
- `bo_tuong_duong(t)`
- `y(ten, diem, buoc)`
- `hinh_ct1_da()`
- `hinh_ct2_da()`
- `hinh_ct3_da()`
- `kiem_nguon()`
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_bay(rows)`
- `bang_tien_bo_ct()`
- `bang_theo_doi_ct()`
- `de_json(k, D)`
- `mt_json(k, D)`
- `main()`

### `scripts/de_chinh_thuc_ck1_lop9_hinh.py`
_Toạ độ giải tích chính xác 100% cho 3 bài hình ĐỀ KIỂM TRA CHÍNH THỨC CK1 LỚP 9._
- `build_hinh_ct1()`
- `build_hinh_ct2()`
- `build_hinh_ct3()`

### `scripts/de_ck1_lop3.py`
_Sinh 3 ĐỀ CHÍNH THỨC + 3 ĐỀ ÔN TẬP cuối HK1 Toán 3 (KNTT) và MA TRẬN kèm đáp án._
- `cau(ref)`
- `ng(ref, note)`
- `ops(opts, n)`
- `y(letter, text)`
- `fig(text, tikz, w)`
- `Q(label, level, diem, body, ans, sol, src, meta)` — meta = (nội dung ngắn, [ref bank] | dict thủ công, mức, phút).
- `ds(items)`
- `dien(n, dai)`
- `htron(diem_tren, doan, extra)` — Hình tròn tâm O bán kính 1,3; diem_tren = [(tên, góc)], doan = [(tên1, tên2)].
- `tugiac(P, doan)`
- `giai(*dong)`
- `dat_tinh(cac)`
- `dt_sol(cac)`
- `slug_de(k)`
- `dung_de(k)`
- `pct(refs)`
- `so(x)`
- `tab(rows, head, cols)`
- `dung_ma_tran(k)`

### `scripts/de_ck1_lop4.py`
_Sinh Đề 2, Đề 3 CK1 Toán 4 theo barem đề trung tâm (8 TN × 0,5 + TL 1,5/2/2/0,5), khung trang lấy từ Đề 1._
- `tn(label, level, stmt, opts, ans, sol, src)`
- `tl(label, level, diem, stmt, sol, src)`
- `ds(label, level, stmt, items, ans, sol, src)` — Câu Đúng/Sai: mỗi ý một dòng có ô vuông.
- `hai_cot(a, b)`
- `dung(so, tns, b1, b2, b3, b4, kiem, p1)` — p1 = số câu TN ở trang 1 (5 khi đáp án dài làm tràn trang).

### `scripts/de_ck1_lop5.py`
_Sinh 3 ĐỀ ÔN TẬP + 3 ĐỀ CHÍNH THỨC cuối HK1 Toán 5 (KNTT) và MA TRẬN kèm đáp án (dựng lại 15/11/2026)._
- `cau(ref)`
- `nguon(ref)`
- `ops(opts)`
- `fig(text, tikz, w)`
- `cot(ys, n, chu)`
- `so(x)`
- `than(o, q)` — Thân câu (statement) theo hình thức. Câu có hình: chỉ lời dẫn đặt cạnh hình, ý/phương án xuống dưới.
- `lam_cau(k, o, q, so_cau)`
- `slug_de(k)`
- `slug_mt(k)`
- `dung_de(k, qs)`
- `pct(refs)`
- `tab(rows, head, cols)`
- `dung_ma_tran(k, qs)`
- `gom()`
- `main()`

### `scripts/de_ck1_lop6.py`
_BỘ ĐỀ CUỐI HỌC KÌ I TOÁN 6 (KNTT, Hà Nội): 3 ĐỀ ÔN TẬP + 3 ĐỀ CHÍNH THỨC, mỗi đề kèm MA TRẬN + ĐÁP ÁN._
- `cau(ref)`
- `nguon(ref, ghi)`
- `d(x)`
- `dung(ref, o)`
- `T(ref, stem, opts, dap, giai, nd, ghi)`
- `Y(nhan, diem, de, steps, ref, nd, phut, ghi)` — Một ý tự luận. steps: list (văn bản, điểm) hoặc văn bản không điểm.
- `B(so, ten, mo, ys, hinh, note, hinh_pos, hinh_w, ys_canh, cot, het_cung_dong)` — ys_canh: xếp cả các ý vào cột chữ cạnh hình (đỡ khoảng trắng cạnh hình cao — đề ôn 3 tràn trang).
- `buoc(steps)`
- `diem_steps(steps)`
- `hinh_4_hinh()`
- `hinh_san_truong()`
- `hinh_ba_hinh_thoi()`
- `hinh_thang_can_dong_anh()`
- `hinh_vuon_ao()`
- `hinh_hbh_aecf()`
- `hinh_hbh_cum14()`
- `hinh_loi_di()`
- `bang_nhiet(ten, so, cot, hang)`
- `kiem()`
- `chuong(ref)`
- `muc(ref)`
- `ten_de(D)`
- `slug(D, mt)`
- `so_tn(D)` — Khung Thầy chốt 13/11/2026: đề ÔN 10 câu TN (2,5đ, Bài 1 còn 3 ý) để phủ đủ dạng dễ; đề chính thức 8 câu.
- `tn_dau(D)`
- `tl_dau(D)`
- `khoi_tn(i, c)`
- `de_bai(b)`
- `loi_giai_bai(b)`
- `khoi_bai(b)`
- `bai5_het(b)`
- `de_json(D)`
- `hang_mt(D)`
- `bang_mt(rows)`
- `bang_tong(rows)`
- `mt_json(D)`
- `main()`

### `scripts/de_ck1_lop7.py`
_BỘ ĐỀ CUỐI HỌC KÌ I TOÁN 7 (KNTT, Hà Nội): 3 ĐỀ ÔN TẬP + 3 ĐỀ CHÍNH THỨC, mỗi đề kèm MA TRẬN + ĐÁP ÁN._
- `d(x)`
- `ban_ghi(ref)`
- `chep(ref)`
- `doi(x)` — Áp THAY: câu bị thay ⇒ lấy câu mới cùng dạng/mức từ bản ghi.
- `nguon(ref)`
- `sach(s)` — Chuẩn hoá chữ Gemini: bỏ nhãn đầu, $$..$$ → \[..\], xuống dòng NGOÀI công thức → [[br]]
- `dep(s)` — Trình bày (soi PDF 11/11, Thầy chê "lộn xộn"):
- `bao_aligned(s)` — Bọc $..$ cho \begin{aligned} nằm NGOÀI chế độ toán (Gemini quên).
- `chia_diem(steps, tong)` — steps: list (text, diem|None). Phân lại `tong` theo bội 0,25, tỉ lệ với điểm gốc; bước 0đ gộp vào bước sau.
- `buoc(steps)`
- `steps_cua(g)`
- `tikz(g)`
- `tn(x)`
- `plainlen(s)`
- `luoi_pa(opts, rong)` — Lưới phương án dựng THẲNG trong đề (không qua trường `options` của template: môi
- `ten_dang(ma)`
- `chuong(ma)`
- `bai_le(b, so)`
- `bai_nguyen(b, so)`
- `dung_de(D, i)`
- `kiem(DS)`
- `tn_dau(n)`
- `tl_dau(n)`
- `ten_de(D)`
- `slug(D, mt)`
- `khoi_tn(i, c)`
- `de_bai(b)`
- `loi_giai_bai(b)`
- `khoi_bai(b, het)`
- `de_json(D)`
- `hang_mt(D)`
- `bang_mt(rows)`
- `bang_tong(rows)`
- `mt_json(D)`
- `main()`

### `scripts/de_ck1_lop8_hinh.py`
_Toạ độ giải tích và hình vẽ TikZ chính xác 100% cho 6 bài hình học BỘ ĐỀ CUỐI KÌ 1 TOÁN 8 (KNTT)._
- `build_hinh_on1()`
- `build_hinh_on2()`
- `build_hinh_on3()`
- `build_hinh_ct1()`
- `build_hinh_ct2()`
- `build_hinh_ct3()`
- `hinh_draw(pts, segs, extra, scale, dashed)`
- `vg(P, Q, R, s)` — kí hiệu góc vuông tại Q (giữa QP và QR)
- `get_tikz_on1(bo)` — bo: điểm bỏ khỏi hình (("H",) khi ý b đổi sang BDEM là HBH — 13/11/2026).
- `get_tikz_on2(bo)` — bo: các điểm bỏ khỏi hình (vd ("Q",) khi ý b đổi sang APDE là HBH — 13/11/2026).
- `get_tikz_on3(bo)` — bo: các điểm bỏ khỏi hình (vd ("H",) khi ý c đổi sang ABMK là HBH — 13/11/2026).
- `get_tikz_ct1()`
- `get_tikz_ct2()`
- `get_tikz_ct3()`

### `scripts/de_gk1_lop9_60_phut.py`
_ĐỀ KIỂM TRA GIỮA HỌC KÌ I LỚP 9 — BẢN 60 PHÚT, KHÔNG CÓ VDC (20/10/2026)._
- `d(x)`
- `st(text, diem)`
- `xuong_dong(t)` — Câu văn mới (sau dấu chấm, chữ kế là chữ HOA) xuống dòng — như bo_tuong_duong của bản 90 phút.
- `y(nhan, diem, steps)`
- `goc(cx, cy, a0, a1, r, nhan, rn)`
- `vuong(x, y_, dx, dy, s)` — kí hiệu góc vuông tại (x,y), hai cạnh theo hướng (dx,0) và (0,dy)
- `vg(P, Q, R, s)` — kí hiệu góc vuông tại Q (giữa QP và QR) — vẽ theo toạ độ
- `hinh(pts, segs, extra, scale)`
- `kiem_nguon()`
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_so_sanh()`
- `bang_theo_doi()`
- `de_json()`
- `mt_json()`

### `scripts/de_on_tap_ck1_lop5_kntt.py`
_BỘ ĐỀ ÔN TẬP CUỐI KÌ 1 (CK1) TOÁN 5 KẾT NỐI TRI THỨC (KNTT) - NĂM HỌC 2024-2025 & 2025-2026._
- `d(x)`
- `format_bai1_text(statement)`
- `format_bai2_text(statement)`
- `format_bai3_text(statement)`
- `make_de_json(k, D)`
- `make_mt_json(k, D)`

### `scripts/de_on_tap_ck1_lop8.py`
_BỘ ĐỀ ÔN TẬP CUỐI KÌ 1 (CK1) TOÁN 8 (Chương trình mới GDPT 2018 - Kết nối tri thức - Hà Nội)._
- `d(x)`
- `st(text, diem)`
- `bo_tuong_duong(t)` — HS đi thi KHÔNG dùng dấu ⇔ (Thầy 01/10/2026): mỗi phép biến đổi xuống một dòng.
- `y(nhan, diem, steps)`
- `tn(cau, de, options, dap, giai, nd, ch, muc, nguon, level)`
- `kiem_nguon()`
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_bay(rows)`
- `bang_dap_an_tn(D)`
- `bang_tien_bo()`
- `bang_theo_doi()`
- `khoi_tn(c, co_loi_giai)`
- `khoi_bai(b)`
- `de_json(k, D)` — Khung 6 bài (13/11/2026, bỏ phân thức): TN · Bài 1–2 · Bài 3–4 · Bài 5 hình · Bài 6 VDC.
- `khoi_dap_an_bai(D, j)`
- `mt_json(k, D)`

### `scripts/de_on_tap_ck1_lop9.py`
_BỘ ĐỀ ÔN TẬP CUỐI KÌ 1 (CK1) TOÁN 9 (Chương trình mới GDPT 2018 - Hà Nội)._
- `d(x)`
- `st(text, diem)`
- `bo_tuong_duong(t)` — HS đi thi KHÔNG dùng dấu ⇔ (Thầy 01/10/2026): mỗi phép biến đổi xuống một dòng.
- `y(nhan, diem, steps)`
- `goc(cx, cy, a0, a1, r, nhan, rn)`
- `vuong(x, y, dx, dy, s)`
- `hinh_draw(pts, segs, ticks, extra, scale, dashed)`
- `vg(P, Q, R, s)` — kí hiệu góc vuông tại Q (giữa QP và QR)
- `kiem_nguon()`
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_bay(rows)`
- `bang_tien_bo()`
- `bang_theo_doi()`
- `de_json(k, D)`
- `mt_json(k, D)`

### `scripts/de_on_tap_ck1_lop9_hinh.py`
_Toạ độ và kiểm tra hình học cho Bộ Đề ôn Cuối kì 1 (CK1) Toán 9._
- _(không có symbol công khai)_

### `scripts/de_on_tap_gk1_lop8.py`
_BỘ ĐỀ ÔN GK1 LỚP 8 (10/10/2026) — 3 đề ôn + 1 đề GK1 chính thức, theo đúng quy trình_
- `d(x)`
- `st(text, diem)`
- `y(nhan, diem, steps)`
- `hinh(pts, segs, extra, scale, dashed)`
- `vg(P, Q, R, s)` — kí hiệu góc vuông tại Q (giữa QP và QR)
- `gach(P, Q, n, s)` — n gạch nhỏ đánh dấu đoạn bằng nhau ở trung điểm PQ
- `cung(P, Q, R, r, nhan, dn)` — cung đánh dấu góc PQR tại Q (+ nhãn số đo đặt trên tia phân giác)
- `ao(cx, cy, rx, ry)` — vật cản (ao, chướng ngại vật) — đường cong kín tô xám quanh (cx, cy)
- `nhan_doan(P, Q, txt, pos, t)`
- `dem(tikz, cx, rong)` — bản HÌNH TRONG ĐỀ: thêm lề trắng hai bên (\path) cho khung rộng `rong` — \figbelow ép hình theo bề
- `tn(cau, de, options, dap, giai, nd, ch, muc, nguon, level)`
- `dong_mt(D)` — mọi dòng ma trận của đề: 8 câu TN + các ý tự luận, dạng (câu, nội dung, chương, mức, điểm, phút, nguồn)
- `kiem_nguon()`
- `kiem_diem()` — tổng điểm = 10; điểm từng ý trong đáp án (\hfill (xđ)) cộng đúng bằng điểm ý trong ma trận
- `bang_mt(rows, tieu_de)`
- `bang_muc(rows)`
- `bang_dap_an_tn(D)`
- `bang_tien_bo()`
- `bang_theo_doi()`
- `khoi_tn(c, co_loi_giai)`
- `khoi_bai(b)`
- `de_json(k, D)`
- `mt_json(k, D)`

### `scripts/de_on_tap_gk1_lop8_hinh.py`
_TOẠ ĐỘ hình bài hình học của bộ đề ôn GK1 lớp 8 (scripts/de_on_tap_gk1_lop8.py)._
- `tru(P, Q)`
- `tv(P, Q)`
- `cham(u, v)`
- `chan(P, A, B)` — chân đường vuông góc từ P xuống đường thẳng AB
- `giao(A, B, C, D)` — giao điểm hai đường thẳng AB, CD
- `dx(P, Q)`
- `bang(a, b, e)`
- `vuong_goc(P, Q, R, S)`
- `song_song(P, Q, R, S)`
- `thang_hang(P, Q, R)`
- `hbh(P, Q, R, S)`
- `hcn(P, Q, R, S)`
- `la(P)`
- `goc(P, Q, R)` — số đo góc PQR (độ)

### `scripts/de_on_tap_gk1_lop9.py`
_BỘ ĐỀ ÔN GK1 LỚP 9 — sinh 4 đề (Ôn 1, Ôn 2, Ôn 3, GK1 chính thức) + 4 file "Ma trận đề và_
- `d(x)`
- `st(text, diem)`
- `bo_tuong_duong(t)` — HS đi thi KHÔNG dùng dấu ⇔ (Thầy 01/10/2026): mỗi phép biến đổi xuống một dòng.
- `y(nhan, diem, steps)`
- `goc(cx, cy, a0, a1, r, nhan, rn)`
- `vuong(x, y, dx, dy, s)` — kí hiệu góc vuông tại (x,y), hai cạnh theo hướng (dx,0) và (0,dy)
- `hinh(pts, segs, ticks, extra, scale, dashed)`
- `vg(P, Q, R, s)` — kí hiệu góc vuông tại Q (giữa QP và QR) — vẽ theo toạ độ
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_tien_bo(gk)`
- `bang_theo_doi()`
- `de_json(k, D)`
- `mt_json(k, D)`

### `scripts/de_on_tap_gk1_lop9_hinh.py`
_Toạ độ hình của bộ đề ôn GK1 lớp 9 — TÍNH và KIỂM bằng giải tích (tính chất cần chứng minh_
- `foot(P, A, B)`
- `inter(P1, P2, P3, P4)`
- `ang(A, O, B)`

### `scripts/de_on_tap_gk1_lop9_hinh_v2.py`
_Toạ độ hình của bộ đề ôn GK1 lớp 9 — TÍNH và KIỂM bằng giải tích (tính chất cần chứng minh_
- `foot(P, A, B)`
- `inter(P1, P2, P3, P4)`
- `ang(A, O, B)`

### `scripts/de_on_tap_gk1_lop9_v2.py`
_BỘ ĐỀ ÔN GK1 LỚP 9 — PHIÊN BẢN 2 (03/10/2026: rải nguồn theo trường/quận, lưới dạng gắn tay 54 đề;_
- `d(x)`
- `st(text, diem)`
- `bo_tuong_duong(t)` — HS đi thi KHÔNG dùng dấu ⇔ (Thầy 01/10/2026): mỗi phép biến đổi xuống một dòng.
- `y(nhan, diem, steps)`
- `goc(cx, cy, a0, a1, r, nhan, rn)`
- `vuong(x, y, dx, dy, s)` — kí hiệu góc vuông tại (x,y), hai cạnh theo hướng (dx,0) và (0,dy)
- `hinh(pts, segs, ticks, extra, scale, dashed)`
- `vg(P, Q, R, s)` — kí hiệu góc vuông tại Q (giữa QP và QR) — vẽ theo toạ độ
- `kiem_nguon()`
- `bang_mt(rows)`
- `bang_muc(rows)`
- `bang_tien_bo(gk)`
- `bang_theo_doi()`
- `de_json(k, D)`
- `mt_json(k, D)`

### `scripts/docx_audit_all.py`
_Dựng THỬ bản Word cho MỌI phiếu trong kho (không ghi vào outputs/), gom lỗi cổng._
- `one(path, out_dir)`
- `main(argv)`

### `scripts/docx_math_audit.py`
_Đổi THỬ toàn bộ công thức của kho seed sang Equation Word, báo công thức hỏng._
- `walk(node, key)`
- `collect(root)`
- `main(argv)`

### `scripts/dung_lai_phieu_f_9c.py`
_Dựng lại phần bài phiếu F chương VI 9C (12/11/2026)._
- `lines(*ls)`
- `ex(n, de, *sol)`
- `pb(n, stmt, sol, tier, level, dang, **kw)`
- `y(tag, lv, de, *khung)` — Một ý: 'a) [NB] đề' + các dòng khung thụt vào.
- `ys(tag, *ls)` — Một ý của lời giải: dòng đầu sau 'a)', dòng sau thụt.
- `br(*parts)`
- `vi(s, p)`

### `scripts/dung_p3_ch6_9c_checklist.py`
_Dựng lại Phiếu 3 Chương VI lớp 9C đạt 100% Checklist 23/11/2026 + thuyet-minh.json mới._
- `wrap_nguon(s)`
- `verify_math()` — Kiểm tra SymPy các bài mới/đổi chỗ của Phiếu 3.
- `strip_scaffolding_head(stmt)`
- `main()`

### `scripts/dung_p5_ch6_9c_checklist.py`
_Dựng lại Phiếu 5 Chương VI lớp 9C đạt 100% Checklist 23/11/2026 + thuyet-minh.json mới._
- `wrap_nguon(s)`
- `strip_scaffolding_head(stmt)`
- `verify_math()`
- `load_boxed_concept()`
- `clean_single_sol(raw_sol)`
- `main()`

### `scripts/exam_annotate.py`
_Gắn `band` (NB/TH/VD/VDC) + `phut` (thời gian HS làm, ước) vào từng câu trong_
- `cmd_ensure_ids(args)` — Ghi trường `id` (tổng hợp từ bai+y) vào câu nào còn thiếu — chuẩn hoá bank.
- `cmd_extract(args)` — In mọi câu CHƯA có band (hoặc --all) để chấm. Mặc định format người-đọc;
- `cmd_apply(args)` — Đổ phán đoán {id: {band, phut}} vào các đề; gắn cờ _band_auto/_phut_auto.
- `cmd_report(args)` — Phút/câu THỰC theo band (đối chiếu tier_spec) + độ phủ band/phut.
- `cmd_check(args)` — Gác cổng ngân hàng đề: Σdiem≠tong_diem, thiếu band/phut, trùng id, band lạ.
- `cmd_fix_headers(args)` — Backfill thoi_gian_phut/tong_diem còn thiếu; cảnh báo Σdiem ≠ tong_diem.
- `main(argv)`

### `scripts/fetch_de_thi.py`
_Tải ĐỀ THI Toán 9 HÀ NỘI (giữa kì II / cuối kì II) từ TOANMATH về inputs/refs/de-thi/._
- `thu_thap()` — Quét sitemap → (danh sách slug giữa kì 2, danh sách slug cuối kì 2).
- `tai(urls, thu_muc, so)`
- `main(argv)`

### `scripts/fetch_de_thi_khoi.py`
_Tải ĐỀ THI Toán HÀ NỘI cho CẢ 4 KHỐI 6-7-8-9 × 4 KỲ (GK1, CK1, GK2, CK2) từ TOANMATH._
- `quet_sitemap(dung_cache)` — Danh sách URL bài viết của thcs.toanmath.com (cache ra file cho lần sau).
- `phan_loai(url)` — (lớp, kỳ, năm) của một URL đề, hoặc None nếu không phải đề định kì Hà Nội hợp lệ.
- `phan_loai_thi_thu(url)` — Năm học của một URL ĐỀ THI THỬ VÀO 10 Hà Nội, hoặc None nếu không phải.
- `dem_hien_co(lop, ky)`
- `tai(urls, thu_muc, so)` — Tải tối đa `so` PDF vào thư mục; bỏ qua file đã có.
- `main(argv)`

### `scripts/fetch_de_thi_tieu_hoc.py`
_Tải ĐỀ THI Toán TIỂU HỌC (lớp 3, 4) — đề CHÍNH THỨC của trường/phòng, năm học 2025-2026+._
- `get(url, timeout)`
- `text(url)`
- `sach(s)`
- `khong_dau(s)`
- `phan_tich_ten(ten)` — 'Đề thi Học kì 1 Toán lớp 4 năm 2025-2026 trường Tiểu học Đồng Hòa (Hải Phòng)'.
- `khoa(lop, ky, truong)`
- `quet_jsp()`
- `quet_online()`
- `quet_chi_tiet()`
- `gop(*nguon)`
- `ten_file(d)`
- `tai(d)`
- `main()`

### `scripts/fetch_de_vao_10_ha_noi.py`
_Tải toàn bộ đề thi vào 10, đề thi thử, đề KSCL & tuyển tập Vào 10 HÀ NỘI (2025–2026)._
- `classify_url(url)` — Trả (nhóm_thư_mục, slug) nếu URL thuộc bộ đề Vào 10 / Thi thử / KSCL Hà Nội.
- `main(argv)`

### `scripts/fetch_de_violet.py`
_Thêm đề TIỂU HỌC lấy từ thư viện Violet (dethi.violet.vn) vào kho + manifest tieu-hoc-nguon-tai.json._
- `get(url, ca, binary, tries)`
- `main()`

### `scripts/fetch_sgv.py`
_Tải SÁCH GIÁO VIÊN (SGV) Toán Kết nối tri thức khối 6-12 về inputs/refs/sgv/._
- `jpeg_size(data)` — (rộng, cao) tính bằng pixel, đọc từ marker SOF của JPEG.
- `jpegs_to_pdf(pages, dest)` — Ghép danh sách ảnh JPEG thành PDF, mỗi ảnh một trang, khổ ngang A4.
- `fetch_grade(grade)`
- `main(argv)`

### `scripts/format_lop8_sheets_phase4.py`
_ÁP DỤNG CONDITIONAL FORMATTING VÀ CĂN LỀ CHUYÊN NGHIỆP CHO 13 TAB LỚP 8._
- `run_raw_batch(requests, desc)`
- `main()`

### `scripts/format_tabs_beautifully.py`
_THIẾT KẾ & ĐỊNH DẠNG ĐẸP CHO CÁC TAB TRÊN GOOGLE SHEETS PHÂN DẠNG LỚP 9._
- `run_raw_batch(requests, desc)`
- `phase1_tab_colors_and_frozen_panes()`
- `phase2_column_widths()`
- `phase3_header_and_data_styling()`
- `phase4_conditional_formatting()`
- `main()`

### `scripts/gemini/ap_goi_y_phieu_d_9c.py`
_Áp việc goi-y-9c-ch6-phieu-d (hints Polya) vào seed phiếu D.   [--ghi]_
- `main()`

### `scripts/gemini/ap_phu_dang_on_ck1_lop3.py`
_Áp kết quả việc Gemini pd3-on1..3 vào scripts/de_ck1_lop3.py + bản ghi đề trung tâm._
- `khoi(src, k)` — (đầu, cuối) của khối DE["k"]: từ dòng DE["k"] = tới trước dòng chú thích/DE kế tiếp ở đầu dòng.
- `main()`

### `scripts/gemini/ap_sua_phieu.py`
_Áp kết quả việc Gemini "sửa bài phiếu" vào seed._
- `nguyen_tu(s)` — Các mẩu công thức: $…$ bỏ cases/khoảng trắng, tách theo \\ và ;.
- `main()`

### `scripts/gemini/cat_phieu_8b_9c.py`
_Cắt phiếu 8.2 (phiếu B ch.VIII 9C) về 135′ để nhường 45′ kiểm tra gộp VII+VIII (15/11/2026)._
- `heading(n)`
- `main()`

### `scripts/gemini/cham_ck1_lop6.py`
_Chấm bài chạy thử của thợ Gemini (bóc đề CK1 Toán 6) so với bản ghi chuẩn._
- `nhan(s)`
- `ty_le(a, b)`
- `pct(x)`
- `cham_de(chuan, tho)`
- `main()`

### `scripts/gemini/doi_so_phieu_d_9c.py`
_Phiếu D ch.VI 9C (13/11/2026) — bù giờ: chèn bài TH mới, đánh lại số bài._
- `cho(label, tier)`
- `main()`

### `scripts/gemini/ghep_de_ck1_lop8.py`
_Ghép 6 kết quả Gemini de8-ck1-* thành scripts/ck1_lop8_phu_dang.json + các chỗ Claude SOÁT SỬA (13/11/2026)._
- `bang_tu_bieu_do(b, tikz, cau_dan)` — Thay bảng trong đề bằng biểu đồ; barem ý a: 0,25 cho khung bảng + 0,25 cho đủ số liệu.
- `dang_tn(R, nhan)` — nhan = {số câu: mã} — Gemini gắn nhãn câu GIỮ khá ẩu (vd HĐT ra D04, tổng góc tứ giác ra D11).
- `dang(R, nhan)` — nhan = {(bài, ý-index): mã} — sửa nhãn dạng Gemini gắn sai.
- `va_on2(R)`
- `va_on3(R)`
- `va_ct2(R)`
- `va_ct3(R)`
- `va_on1(R)`
- `va_ct1(R)`
- `main()`

### `scripts/gemini/gon_trang_gg_p2_ch6_9c.py`
_Gọn trang Phiếu 2 ch.VI 9C sau đợt 6 (23/11/2026): HS 11 trang (trang 5 trắng 8,8cm vì Luyện tập 2 không vừa)._
- `main()`

### `scripts/gemini/hinh_phieu_g_ch9_9c.py`
_Hình (TikZ, toạ độ TÍNH) cho phiếu G ch.IX 9C — buổi 9.6 "Góc nội tiếp cùng chắn một cung"._
- `goc(a, v, b)` — Số đo góc a-v-b (độ).
- `giao_dt(p1, p2, p3, p4)` — Giao điểm hai đường thẳng p1p2, p3p4.
- `giao_tron(p, q, c, r)` — Giao điểm thứ hai (khác p) của đường thẳng pq với đường tròn (c, r); p nằm trên đường tròn.
- `khung(tz_gv_pts, tikz)` — Chèn \path rectangle phủ khung của hình đầy đủ vào hình nền (giữ chỗ cho HS vẽ tiếp).
- `bang(ten, g1, g2)`
- `lt_goc_noi_tiep()`
- `lt_bon_diem()`
- `lt_dang1()` — Bốn điểm A, B, D, E (hai góc vuông nhìn AB) ⇒ góc EAD = góc EBD (cùng chắn ED).
- `lt_dang2()` — Bắc cầu: góc ABD = góc ACD (đường tròn đường kính BC), góc ACD = góc MED (đường tròn đường kính MC).
- `kham_pha()`
- `bai1_nhat_tan()`
- `vd1_my_dinh_2()`
- `bai2_cau_giay()`
- `vd2_nguyen_truong_to()`
- `bai3_cau_dien()`
- `son_tay_fig(full, cung)`
- `bai4_son_tay()`
- `btvn1_dong_anh()`
- `btvn2_lomonoxop()`
- `btvn3_ha_dong()`
- `btvn4_ngoc_thuy()`
- `tat_ca()` — {khoá: figure dict} — khoá = nhãn khối trong phiếu.

### `scripts/gemini/hinh_phieu_h_ch9_9c.py`
_Hình (TikZ, toạ độ TÍNH) cho phiếu H ch.IX 9C — buổi 9.7_
- `bang(ten, g1, g2)`
- `tich(ten, a, b)`
- `dong_dang(P, t1, t2)` — △t1 ∽ △t2 theo đúng thứ tự đỉnh (so ba góc).
- `giua(p, a, b)` — p nằm giữa a và b (trên đoạn ab).
- `kham_pha()`
- `bai1_ngoc_thuy()`
- `vd1_ban_mai()`
- `bai2_gia_lam()`
- `vd2_cau_giay()`
- `bai3_thang_long()`
- `bai4_tho_loc()`
- `btvn1_lomonoxop()`
- `btvn2_mai_dich()`
- `btvn3_hat_mon()`
- `btvn4_son_tay()`
- `tat_ca()`

### `scripts/gemini/hinh_thong_ke.py`
_Vẽ bảng / biểu đồ thống kê (TikZ thuần) cho phiếu chương VII — số liệu do máy đặt, không giao Gemini vẽ._
- `vn(x)` — Số kiểu Việt Nam trong $…$: 12.5 → 12{,}5 ; Fraction → thập phân hữu hạn.
- `bang(hang, dam_cot1, co)` — Bảng ngang: hang = [[tiêu đề, ô…], …]; ô là chuỗi LaTeX hoặc số (tự bọc $…$).
- `luoi(so, moi_dong, co)` — Dãy số liệu thô xếp thành lưới (bảng không tiêu đề).
- `cot(nhan, gt, tx, ty, ymax, buoc, sat, tren, tieu_de, mau, rong, bw, gap, nhan_rong)` — Biểu đồ cột. sat=True: biểu đồ ghép nhóm, `nhan` là các MỐC (len = len(gt)+1), cột sát nhau.
- `doan(nhan, gt, tx, ty, ymax, buoc, tieu_de, mau, rong, step, nhan_rong)` — Biểu đồ đoạn thẳng.
- `quat(pt, chu, tieu_de, rong)` — Biểu đồ hình quạt tròn: pt = phần trăm (tổng 100), chu = chú thích từng quạt.
- `tranh(nhom, so, chu_thich, rong)` — Biểu đồ tranh: mỗi biểu tượng người = 1 đơn vị.
- `canh(*khoi, rong, cach)` — Đặt nhiều hình (kết quả cot/doan/…) cạnh nhau trong một khối center.
- `ruot(k)` — Bỏ vỏ center + adjustbox của một khối hình, trả về TikZ trần.
- `ben_phai(trai, hinh, rong_hinh)` — Câu hỏi bên trái, hình bên phải (18/11: hình chiếm trọn ngang trang làm phiếu nhiều khoảng trắng).
- `dia(nhan, R, kim, rong, to_mau, ten)` — Đĩa quay chia len(nhan) hình quạt bằng nhau. kim="tam": mũi tên ở tâm (SGK H.8.1, 8.2);
- `ban_co(n, o, rong)` — Bảng n×n ô vuông tô xen kẽ trắng / đen như bàn cờ.
- `cot_kep(nhan, a, b, chu, tx, ty, ymax, buoc, tieu_de, rong, bw, gap)` — Biểu đồ cột kép: mỗi nhóm hai cột a (stage2) và b (stage4), chú thích chu = (tên a, tên b).

### `scripts/gemini/lap_bo_de_tu_gan_dang.py`
_Kết quả việc gan-dang-l<lop>-<ky> (Gemini) ⇒ inputs/refs/ngan-hang-sheet/lop-<lop>/<ky>/bo-de.json_
- `khoa(ten)`
- `main()`

### `scripts/gemini/lap_boc_them_phieu_e_9c.py`
_Áp 2 việc boc-them-9c-ch6-phieu-e-{lop,btvn}: kiểm SymPy, xếp bài theo mạch, đánh lại số._
- `kieu_nb(b)`
- `mach_cu(b)`
- `nghiem(eq)`
- `kiem(b)`
- `lay(vid)`
- `main()`

### `scripts/gemini/lap_btgg_p4_ch6_9c.py`
_Lắp kết quả việc Gemini "bớt giàn giáo dần" vào seed Phiếu 4 ch.VI 9C (23/11/2026)._
- `kq(v)`
- `tex2sp(s, bien)`
- `nghiem(sol)`
- `kiem_pt(nhan, sol)` — PT bậc hai cuối cùng ($…x^2…=0$) có đúng hai nghiệm như dòng 'hai nghiệm'.
- `main()`

### `scripts/gemini/lap_checklist_c.py`
_Ráp kết quả Gemini (storage/gemini/xong/checklist-<k>.json) thành lô lệnh Sheets cho tab checklist 4C/5C/7C._
- `bang(cu, moi, cfg)`
- `ngay(v)`
- `cot_cu(cu_rows)` — Tên cột tab cũ theo dòng 4 → chữ cột.
- `co_chu(c)`
- `manh_cu(cells, cc)` — Các mảnh nhận xét của một dòng CU: [(nhãn, cột)] + chuỗi kết quả ngắn.
- `nhan_cu(cells)`
- `can_gan(ma, so, T, cc)`
- `gom_theo_chuong(dong)` — 7C dạy xen ĐS/HH ⇒ gom lại: ôn hè đầu · chương 1→10 (phiếu theo số) · ôn/KT theo kì · ôn hè cuối.
- `q(s)`
- `main()`
- `gr(sid, r0, r1, c0, c1)`
- `lo_lenh(k, cfg, hang)`

### `scripts/gemini/lap_dung_lai_phieu_d_9c.py`
_Ráp 3 việc Gemini dung-9c-ch6-phieu-d-{lt,lop,btvn} thành seed phiếu D mới._
- `lay(vid)`
- `latex_so(v)`
- `dap_so()` — nhãn → các đáp số cuối (chuỗi LaTeX) phải xuất hiện trong lời giải.
- `main()`

### `scripts/gemini/lap_dung_lai_phieu_e_9c.py`
_Áp 2 việc dung-9c-ch6-phieu-e-{lop,btvn}: thay chặng practice1, practice2 và phần BTVN của reflection._
- `lay(vid)`
- `main()`

### `scripts/gemini/lap_gian_giao_p2_ch6_9c.py`
_Ráp việc Gemini gg-p2-ch6-9c-{lt,lop,btvn} (đợt 6, 23/11/2026 — bớt giàn giáo) vào seed Phiếu 2 ch.VI 9C._
- `kiem_sympy()` — Đáp số các bài MỚI / đổi cách giải, tính trên nghiệm thật.
- `lay(vid)`
- `chuan(s)`
- `khoi_moi(nh, v, giai)`
- `main()`

### `scripts/gemini/lap_gop_phieu_ch10_9c.py`
_Ráp 2 kết quả Gemini (gop-9c-ch10-p1-tren-lop + gop-9c-ch10-p1-btvn) thành seed phiếu A gộp ch.X 9C._
- `lay(vid)`
- `main()`

### `scripts/gemini/lap_gop_phieu_ch7_9c.py`
_Ráp 3 kết quả Gemini (gop-9c-ch7-tren-lop + gop-9c-ch7-btvn + gop-9c-ch7-btvn-them) thành seed phiếu ch.VII 9C_
- `lay(vid)`
- `thay(s, loi, dung)`
- `duyet(x, loi, dung)`
- `main()`

### `scripts/gemini/lap_gopy_p1_ch6_9c.py`
_Ráp 3 việc Gemini gopy-p1-ch6-9c-{lt,lop,btvn} vào seed Phiếu 1 ch.VI 9C HIỆN CÓ + soát đầu ra (23/11/2026)._
- `thay_mot(s, cu, moi, noi)`
- `ket_qua(vid)`
- `main()`

### `scripts/gemini/lap_kt_ch10_9c.py`
_Ráp 2 kết quả Gemini (kt-9c-ch10-de + kt-9c-ch10-dap-an) → đề kiểm tra chương X 9C (40′)._
- `lay(vid)`
- `so(x)`
- `bang_ma_tran()`
- `soat(de_st, da_st)`
- `de_spec(tong)`
- `main()`

### `scripts/gemini/lap_kt_ch6_9c_ban2.py`
_Ráp 2 kết quả Gemini (kt2-9c-ch6-de + kt2-9c-ch6-dap-an) -> đề kiểm tra chương VI 9C bản 2 (90 phút)._
- `lay(vid)`
- `so(x)`
- `chuan(s)`
- `bang_ma_tran()`
- `soat(de_st, da_st)`
- `main()`

### `scripts/gemini/lap_kt_chuong_6_9c.py`
_Ráp 2 kết quả Gemini (kt-9c-ch6-de + kt-9c-ch6-dap-an) → đề kiểm tra chương VI 9C._
- `lay(vid)`
- `so(x)`
- `bang_ma_tran()`
- `soat(de_st, da_st)`
- `main()`

### `scripts/gemini/lap_kt_gop_7_8_9c.py`
_Ráp 2 kết quả Gemini (kt-9c-ch78-de + kt-9c-ch78-dap-an) → đề kiểm tra gộp chương VII + VIII 9C._
- `lay(vid)`
- `so(x)`
- `bang_ma_tran()`
- `soat(de_st, da_st)`
- `main()`

### `scripts/gemini/lap_ly_thuyet_phieu_f_9c.py`
_Áp việc ly-thuyet-9c-ch6-phieu-f vào phiếu F ch.VI 9C (Thầy 12/11/2026: bỏ hết "khuôn")._
- `la_bai_khuon(b)`
- `main()`

### `scripts/gemini/lap_nb_ngan_phieu_e_9c.py`
_Áp việc nb-ngan-9c-ch6-phieu-e: thay chặng Luyện tập 1 + 2 bài NB của BTVN, đánh lại số bài._
- `main()`

### `scripts/gemini/lap_on_78_9c.py`
_Ráp 3 việc Gemini dung-on78-9c-{lt,lop,btvn} vào seed Phiếu 2 ch.VIII 9C — Ôn tập chương VII + VIII (19/11/2026)._
- `lay(vid)`
- `doi_bang(s)` — [[bang: a | b / c | d]] → tabular (đếm cặp [[ ]] để ô [[fill:…]] lồng bên trong không làm gãy).
- `gian_phan_so(s)` — Dòng có \dfrac (ô điền ở tử/mẫu) bị sát dòng trên dưới (Thầy 18/11) ⇒ thêm thanh chống vô hình CUỐI dòng
- `sach(s)` — Bỏ [[br]] / \hspace* sát khối center (TeX: "There's no line here to end").
- `chuan(s)`
- `thay(nhan, s, bang)`
- `doi_nhan(sua)` — Gemini viết theo nhãn cũ; sơ đồ đã đổi thứ tự BTVN (DOI_NHAN_BTVN).
- `dung(sua)`
- `soat(stages, lt, tho)`
- `kien_thuc()` — Kiến thức cần nhớ = nguyên văn SGK đã dựng ở hai Phiếu 1: ch.VII mục 1, 3, 4 + ch.VIII mục 1–4 (đánh số lại).
- `khung()`
- `main()`

### `scripts/gemini/lap_p1_ch10_9c.py`
_Ráp 3 việc Gemini dung-p1-ch10-9c-{lt,lop,btvn} vào seed Phiếu 1 ch.X 9C (19/11/2026) + soát đầu ra._
- `lay(vid)`
- `gian_phan_so(s)` — Dòng có \dfrac (ô điền ở tử/mẫu) bị sát dòng trên dưới ⇒ thanh chống vô hình CUỐI dòng.
- `thut_dong(s)` — BTVN Gemini để dòng chữ sát lề, dòng công thức thụt ⇒ đồng bộ kiểu trên lớp: mọi dòng con thụt 1,4em
- `nhom_so(s)` — Số nguyên ≥ 5 chữ số trong $…$ ⇒ tách lớp nghìn bằng \, như SGK (75360 → 75\,360); bỏ phần thập phân.
- `sach(s)`
- `chuan(s)`
- `thay(nhan, s, bang)`
- `nhung(de, fig)` — Renderer luôn hạ `figure` xuống dưới đề trọn ngang (luật 22/09) ⇒ hình khối nhỏ để trơ trắng, hộp ví dụ có
- `dung(sua)`
- `soat(stages, lt, tho)`
- `khung()`
- `main()`

### `scripts/gemini/lap_p1_ch6_9c.py`
_Ráp 3 việc Gemini dung-p1-ch6-9c-{lt,lop,btvn} vào seed Phiếu 1 ch.VI 9C bản 2 + soát đầu ra._
- `ap_sua(stages)`
- `lay(vid)`
- `chuan(s)`
- `nhan_cua(b)`
- `soat(stages, lt)`
- `sua_vd(nhan, text)`
- `dung_theo_so_do(moi)` — Xếp khối practice1/2 đúng thứ tự KHOI: bài lấy từ lượt 1 (đổi nhãn Mạch 1), ví dụ + bài sửa lấy từ đợt 2.
- `ap_sua_bai(stages)`
- `gon_mindmap(mm)` — Thầy 16/11 "gọn được thì gọn": sơ đồ 11 lá đẩy Tổng kết sang trang mới (trắng 8,7cm) ⇒ gộp lá
- `main()`

### `scripts/gemini/lap_p1_ch7_9c.py`
_Ráp 3 việc Gemini dung-p1-ch7-9c-{lt,lop,btvn} vào seed Phiếu 1 ch.VII 9C + soát đầu ra._
- `lay(vid)`
- `doi_bang(s)` — [[bang: a | b / c | d]] → tabular (đếm cặp [[ ]] để ô [[fill:…]] lồng bên trong không làm gãy).
- `gian_phan_so(s)` — Dòng có \dfrac (ô điền ở tử/mẫu) bị sát dòng trên dưới (Thầy 18/11) ⇒ thêm thanh chống vô hình CUỐI dòng
- `sach(s)` — Bỏ [[br]] / \hspace* sát khối center (TeX: "There's no line here to end").
- `chuan(s)`
- `thay(nhan, s, bang)`
- `doi_nhan(sua)` — 18/11: tách Ví dụ 5 gộp (B23 VD1 + 7.19) thành Ví dụ 5, Ví dụ 6, đổi chỗ Bài 13 ↔ 14, ví dụ sau +1.
- `dung(sua)`
- `soat(stages, lt, tho)`
- `khung()`
- `main()`

### `scripts/gemini/lap_p1_ch8_9c.py`
_Ráp 3 việc Gemini dung-p1-ch8-9c-{lt,lop,btvn} vào seed Phiếu 1 ch.VIII 9C (19/11/2026) + soát đầu ra._
- `lay(vid)`
- `doi_bang(s)` — [[bang: a | b / c | d]] → tabular (đếm cặp [[ ]] để ô [[fill:…]] lồng bên trong không làm gãy).
- `gian_phan_so(s)` — Dòng có \dfrac (ô điền ở tử/mẫu) bị sát dòng trên dưới (Thầy 18/11) ⇒ thêm thanh chống vô hình CUỐI dòng
- `sach(s)` — Bỏ [[br]] / \hspace* sát khối center (TeX: "There's no line here to end").
- `chuan(s)`
- `thay(nhan, s, bang)`
- `doi_nhan(sua)`
- `dung(sua)`
- `soat(stages, lt, tho)`
- `khung()`
- `main()`

### `scripts/gemini/lap_p2_ch10_9c.py`
_Ráp 3 việc Gemini dung-p2-ch10-9c-{lt,lop,btvn} vào seed Phiếu 2 ch.X 9C (20/11/2026) + soát đầu ra._
- `dung(sua)`
- `soat(stages, lt, tho)`
- `main()`

### `scripts/gemini/lap_p2_ch6_9c.py`
_Ráp 3 việc Gemini dung-p2-ch6-9c-{lt,lop,btvn} vào seed Phiếu 2 ch.VI 9C bản 2 + soát đầu ra._
- `lay(vid)`
- `chuan(s)`
- `nhan_cua(b)`
- `soat(stages, lt)`
- `gon_vd(t)`
- `thay(nhan, s, bang)`
- `dung_theo_so_do(moi)` — Xếp khối practice1/2 đúng thứ tự KHOI (bài theo nhãn, ví dụ theo "Ví dụ N.").
- `ap_sua(stages)`
- `ap_de_moi(stages)` — Đề do Claude chốt (viec_clean_p2_ch6_9c.DE_MOI) là nguồn sự thật cho statement / dung_sai / options.
- `ap_dot2(stages)` — Đè bản đợt 2 (Gemini sửa theo validate lượt 1) lên bài/ví dụ cùng nhãn; giữ dung_sai, options cũ.
- `main()`

### `scripts/gemini/lap_p3_ch6_9c.py`
_Ráp 3 việc Gemini dung-p3-ch6-9c-{lt,lop,btvn} vào seed Phiếu 3 ch.VI 9C bản 2 + soát đầu ra._
- `lay(vid)`
- `chuan(s)`
- `thay(nhan, s, bang)`
- `tach_vd1(sua)` — 17/11 soi PDF: Gemini trả Ví dụ 1 ba ý ⇒ tách ý c thành Ví dụ 2, các ví dụ sau +1.
- `dung(sua)` — Khối theo KHOI: đề Claude + lời giải Gemini.
- `soat(stages, lt)`
- `main()`

### `scripts/gemini/lap_p4_ch6_9c.py`
_Ráp 3 việc Gemini dung-p4-ch6-9c-{lt,lop,btvn} vào seed Phiếu 4 ch.VI 9C bản 2 + soát đầu ra._
- `lay(vid)`
- `chuan(s)`
- `thay(nhan, s, bang)`
- `dung(sua)` — Khối theo KHOI: đề Claude + lời giải Gemini.
- `soat(stages, lt)`
- `main()`

### `scripts/gemini/lap_p5_ch6_9c.py`
_Ráp 3 việc Gemini dung-p5-ch6-9c-{lt,lop,btvn} vào seed Phiếu 5 ch.VI 9C bản 2 + soát đầu ra._
- `lay(vid)`
- `chuan(s)`
- `thay(nhan, s, bang)`
- `concept()`
- `dung(sua)` — Khối theo KHOI: đề Claude + lời giải Gemini.
- `soat(stages, lt)`
- `khung()` — Seed mới theo khung Phiếu 4 (cùng cờ luat_16_11, btvn_phieu_rieng).
- `main()`

### `scripts/gemini/lap_phieu_g_ch9_9c.py`
_Ráp seed phiếu G ch.IX 9C (buổi 9.6) từ kết quả Gemini + hình tính toạ độ._
- `lay()`
- `main()`

### `scripts/gemini/lap_phieu_h_ch9_9c.py`
_Ráp seed phiếu G ch.IX 9C (buổi 9.6) từ kết quả Gemini + hình tính toạ độ._
- `lay()`
- `main()`

### `scripts/gemini/lap_sua_phieu_a_9c.py`
_Ráp 3 việc Gemini sua-9c-ch6-phieu-a-{lt,lop,btvn} vào seed phiếu A ch.VI 9C._
- `lay(vid)`
- `nghiem_nguyen(nhan)`
- `le_dola(s)`
- `soat(f)`
- `main()`

### `scripts/gemini/lap_sua_phieu_b_9c.py`
_Ráp 3 việc Gemini sua-9c-ch6-phieu-b-{lt,lop,btvn} vào seed phiếu B ch.VI 9C._
- `lay(vid)`
- `nghiem_nguyen(nhan)` — Nghiệm NHẬN nguyên của từng ý — phải có mặt trong lời giải.
- `le_dola(s)`
- `soat(f)`
- `main()`

### `scripts/gemini/lap_sua_phieu_e_9c.py`
_Áp 2 việc Gemini sua-9c-ch6-phieu-e-{a,b} vào phiếu E ch.VI 9C + phần máy móc (12/11/2026)._
- `doc(vid)`
- `main()`

### `scripts/gemini/sap_btvn_viete_9c.py`
_Phần máy móc khi sửa phiếu C Viète ch.VI 9C cho qua dan_dat_gate (Thầy duyệt 12/11/2026)._
- _(không có symbol công khai)_

### `scripts/gemini/so_do_gopy_p1_ch6_9c.py`
_Sơ đồ sửa Phiếu 1 ch.VI 9C theo góp ý checklist 23/11/2026 (Thầy duyệt hướng sửa)._
- `B(stmt, dang, level, tier, **kw)`
- `kiem_sympy()`
- `dem_the(blocks)`
- `so_tm(dem)`

### `scripts/gemini/so_do_on_78_9c.py`
_Sơ đồ Phiếu 2 ch.VIII 9C (19/11/2026) — "Ôn tập chương VII và VIII" (135′ + 45′ kiểm tra gộp VII+VIII, t33)._
- `xep(s)` — Đề có đúng MỘT hình (không bảng) và có chữ sau hình ⇒ hình sang phải, chữ bên trái.
- `latex(s, nhan)`
- `cho_tho(s)`
- `B(*hang, dam)`
- `L(so, k)`
- `C(nhan, gt, tx, ty, ymax, buoc, sat, tieu_de, **kw)`
- `K(nhan, a, b, chu, tx, ty, ymax, buoc, tieu_de)`
- `Q(pt, chu, tieu_de)`
- `DQ(nhan, kim, R, rong, ten)`
- `BC()`
- `P2(*tok, rong, cach)` — Hai hình cạnh nhau ở giữa dòng (19/11 Thầy: \hfill đẩy hình lệch ra hai bên).
- `tn(*o)` — Bốn phương án A–D chia cột đều: ngắn 4 cột, vừa 2 cột, dài 1 cột.
- `q(s)`
- `fr(a, b)`
- `y(*ds)`
- `D(nhan, gt, tx, ty, ymax, buoc, tieu_de, **kw)`
- `T(nhom, so, chu_thich)`
- `ng(k)`
- `sgk(s)`
- `le(*ds)` — Dòng con thụt vào (liệt kê biến cố).
- `nt(n)`
- `p(tu, mau)`
- `kiem()`
- `kiem_trung()` — Mã câu không được trùng chon-cau ch.VII/VIII, đề KT gộp, nhóm TRUNG / KHONG_BOC của hai script chọn câu.
- `dem_the()`

### `scripts/gemini/so_do_p1_ch10_9c.py`
_Sơ đồ Phiếu 1 ch.X 9C (19/11/2026) — "Bài 31--32. Hình trụ, hình nón, hình cầu" (t32, 90′)._
- `tru(r, d, h, nuoc, nuoc_chu, bi, da, truc, H, rx, x0)` — Hình trụ đứng: r = nhãn bán kính (đoạn từ tâm đáy trên), d = nhãn đường kính, h = nhãn chiều cao (đo bên phải),
- `non(r, h, l, dinh, tam, A, H, rx, vuong, nguoc)` — Hình nón đỉnh trên: r = nhãn bán kính (đoạn tâm → A bên phải), h = nhãn chiều cao, l = nhãn đường sinh (SA).
- `non_vd1()` — SGK H.10.10: nón đỉnh S, tâm O, MN đường kính, P trên đường tròn đáy.
- `kem(d, h)` — Kem ốc quế: hình nón đỉnh dưới, viên kem trên miệng.
- `cau(R_chu, d_chu, tam, diem, R)`
- `hai_ly(H1, H2)` — Đích: Hình H1 ly đang chứa nước cao 10, Hình H2 thả 5 bi nước dâng tới miệng.
- `hinh(tikz_dong, mota, pos, width)`
- `tn(*o)` — Bốn phương án A–D chia cột đều: ngắn 4 cột, vừa 2 cột (khuôn ch.VIII).
- `y(*ds)`
- `ng(k)`
- `sgk(s)`
- `khoi_bai()`
- `danh_so_hinh()` — Đánh số Hình 1, 2, … theo thứ tự xuất hiện; trả {nhãn: [số hình]}.
- `de_in(k, so)`
- `hinh_in(k, so)` — → dict ProblemFigure (hoặc None).
- `cho_tho(k, so)`
- `kiem()`
- `dem_the()`

### `scripts/gemini/so_do_p1_ch6_9c.py`
_Sơ đồ Phiếu 1 ch.VI 9C bản 2 (16/11/2026) — "Bài 19. Phương trình bậc hai một ẩn — biện luận số nghiệm"._
- `pt(trai, phai)` — (a, b, c, Δ, tập nghiệm thực) của phương trình bậc hai trai = phai (ẩn x).
- `kiem()`
- `dem_the()`

### `scripts/gemini/so_do_p1_ch7_9c.py`
_Sơ đồ Phiếu 1 ch.VII 9C (18/11/2026) — "Bảng tần số, tần số tương đối, ghép nhóm (Bài 22–24)"._
- `xep(s)` — Đề có đúng MỘT biểu đồ (không bảng) và có câu hỏi sau hình ⇒ hình sang phải, câu hỏi bên trái.
- `latex(s, nhan)`
- `cho_tho(s)`
- `B(*hang, dam)`
- `L(so, k)`
- `C(nhan, gt, tx, ty, ymax, buoc, sat, tren, tieu_de, **kw)`
- `D(nhan, gt, tx, ty, ymax, buoc, tieu_de, **kw)`
- `Q(pt, chu, tieu_de)`
- `T(nhom, so, chu)`
- `P(*tok, rong)` — Hai hình cạnh nhau: gộp các token đã tạo thành một token.
- `tn(*o)` — Bốn phương án A–D chia cột đều (18/11 Thầy: phương án "ríu vào nhau"): ngắn 4 cột, vừa 2 cột, dài 1 cột.
- `y(*ds)`
- `ng(k)`
- `sgk(s)`
- `dem(ds, nhom)`
- `pt(m, n)`
- `kiem()`
- `dem_the()`

### `scripts/gemini/so_do_p1_ch8_9c.py`
_Sơ đồ Phiếu 1 ch.VIII 9C (19/11/2026) — "Phép thử ngẫu nhiên, không gian mẫu và xác suất của biến cố (Bài 25–26)"._
- `xep(s)` — Đề có đúng MỘT hình (không bảng) và có chữ sau hình ⇒ hình sang phải, chữ bên trái.
- `latex(s, nhan)`
- `cho_tho(s)`
- `B(*hang, dam)`
- `L(so, k)`
- `C(nhan, gt, tx, ty, ymax, buoc, sat, tieu_de, **kw)`
- `K(nhan, a, b, chu, tx, ty, ymax, buoc, tieu_de)`
- `Q(pt, chu, tieu_de)`
- `DQ(nhan, kim, R, rong, ten)`
- `BC()`
- `P2(*tok, rong, cach)` — Hai hình cạnh nhau ở giữa dòng (19/11 Thầy: \hfill đẩy hình lệch ra hai bên).
- `tn(*o)` — Bốn phương án A–D chia cột đều: ngắn 4 cột, vừa 2 cột, dài 1 cột.
- `q(s)`
- `fr(a, b)`
- `y(*ds)`
- `ng(k)`
- `sgk(s)`
- `nt(n)`
- `p(tu, mau)`
- `kiem()`
- `dem_the()`

### `scripts/gemini/so_do_p2_ch10_9c.py`
_Sơ đồ Phiếu 2 ch.X 9C (20/11/2026) — "Luyện tập chung chương X" (t33, 45′ luyện tập + 45′ kiểm tra chương)._
- `hop(a, b, c)` — Hình hộp chữ nhật: a = chiều dài đáy (mặt trước, ngang), b = chiều rộng (sâu), c = chiều cao.
- `tru_khoan_non()` — SGK H.10.28: hình trụ, khoan hình nón đáy là đáy trên, đỉnh tại tâm đáy dưới.
- `ly_vang()` — Ly: thành trụ cao 3 cm trên nửa khối cầu đường kính 6 cm (phần đựng rượu cao 6 cm), có chân ly.
- `chai_ab(d, h_nuoc, h_trong, cap_a, cap_b, s)` — Hình a: chai đứng, nước cao h_nuoc trong thân trụ. Hình b: lật ngược, phần trụ không chứa nước cao h_trong.
- `hai_lo()` — Bài 5: lọ thứ nhất r 7, h 8 đầy nước · lọ thứ hai r 8, h 6 rỗng.
- `vong_bi()` — SGK H.10.30: hai hình trụ cùng trục cao 10 cm, bán kính 7 cm và 5 cm.
- `qua_doi()` — Quả dọi: thân trụ đường kính 3,6 cm cao 4 cm, đầu nhọn hình nón cao 3,5 cm (đỉnh ở dưới), dây treo.
- `ng(k)`
- `hinh2(fn, mota, width, pos)`
- `tn(*o, bon)`
- `tn4(*o)` — Bốn phương án ngắn trên MỘT hàng (tn() của P1 chia 2 cột khi > 9 ký tự).
- `khoi_bai()`
- `danh_so_hinh()`
- `de_in(k, so)`
- `hinh_in(k, so)`
- `cho_tho(k, so)`
- `kiem()`
- `dem_the()`

### `scripts/gemini/so_do_p2_ch6_9c.py`
_Sơ đồ Phiếu 2 ch.VI 9C bản 2 (16/11/2026) — "Bài 20. Định lí Viète — biểu thức đối xứng của hai nghiệm"._
- `nghiem(trai)`
- `gt(trai, bieu_thuc)` — Giá trị biểu thức của hai nghiệm (tính trên nghiệm thật, không qua Viète).
- `kiem()`
- `dem_the()`

### `scripts/gemini/so_do_p3_ch6_9c.py`
_Sơ đồ Phiếu 3 ch.VI 9C bản 2 (17/11/2026) — "Bài 20 (tiếp). Định lí Viète — biểu thức không đối xứng"._
- `y(*ds)`
- `heso(trai)`
- `hai_nghiem(trai)`
- `kiem()`
- `ng(k)`
- `dem_the()`

### `scripts/gemini/so_do_p4_ch6_9c.py`
_Sơ đồ Phiếu 4 ch.VI 9C bản 2 (17/11/2026) — "Bài 21. Giải bài toán bằng cách lập phương trình"._
- `y(*ds)`
- `kiem()`
- `ng(k)`
- `dem_the()`

### `scripts/gemini/so_do_p5_ch6_9c.py`
_Sơ đồ Phiếu 5 ch.VI 9C bản 2 (17/11/2026) — "Luyện tập chung, bài tập cuối chương VI"._
- `y(*ds)`
- `heso(trai)`
- `kiem()`
- `ng(k)`
- `dem_the()`

### `scripts/gemini/so_do_phieu_a_9c.py`
_Sơ đồ phiếu A ch.VI 9C — "Bài 19. Phương trình bậc hai một ẩn" (sửa 13/11/2026)._
- `chuan(vt, vp)` — Đa thức chuẩn hoá (hệ số nguyên, a > 0 nếu bậc 2) của vt - vp.
- `tex_nghiem(r)`
- `mo_ta(vt, vp, loai)`
- `tom_tat()` — (dict nhãn → các dòng mô tả, danh sách trùng).
- `main()`

### `scripts/gemini/so_do_phieu_b_9c.py`
_Sơ đồ phiếu B ch.VI 9C — "Phương trình chứa ẩn ở mẫu quy về phương trình bậc hai" (sửa 13/11/2026)._
- `chuan(vt, vp)` — (ĐKXĐ, đa thức sau khử mẫu đã chuẩn hoá, nghiệm, nghiệm nhận, nghiệm loại).
- `L(r)`
- `mo_ta(vt, vp, loai)`
- `tom_tat()` — (dict nhãn → các dòng mô tả, danh sách trùng — trong phiếu B và với phiếu A).
- `main()`

### `scripts/gemini/so_do_phieu_c_9c_khu_trung.py`
_Sơ đồ thay phương trình phiếu C (Viète) ch.VI 9C — khử trùng đề (15/11/2026)._
- `tex(a, b, c)`
- `norm(e)`
- `eq_chuong()`
- `main()`
- `kiem_dot3()`

### `scripts/gemini/so_do_phieu_d_9c.py`
_Sơ đồ phiếu D ch.VI 9C — "Tính giá trị biểu thức chứa hai nghiệm" (dựng lại 13/11/2026)._
- `pt(abc)`
- `viete(abc)`
- `ha_bac(abc)`
- `gia_tri(abc, bt)`
- `dau(abc)`
- `can(abc, bt_nghiem)`
- `tom_tat()` — Trả về dict nhãn → danh sách dòng đáp số (chuỗi) để nhúng vào prompt Gemini.

### `scripts/gemini/so_do_phieu_f_9c_khu_trung.py`
_Sơ đồ thay phương trình phiếu F (luyện tập chung) ch.VI 9C — khử trùng đề (15/11/2026)._
- `tex(a, b, c)`
- `da_dung()` — {phương trình chuẩn hoá (vế trái): {file:nhãn}} cho cả chương, trừ các ý F sắp thay.
- `tinh(a, b, c, loai, lab)`
- `main()`

### `scripts/gemini/soat_boc_de.py`
_Soát tự động kết quả bóc đề của thợ Gemini + ghi bản ghi nháp cho Claude duyệt._
- `so_trang(pdf)`
- `main()`

### `scripts/gemini/soat_checklist_c.py`
_So tab checklist đã ghi (bản xuất xlsx) với kỳ vọng của lap_checklist_c.py._
- `chuan(s)`
- `main()`

### `scripts/gemini/sua_2511_p3_ch6_9c.py`
_Sửa Phiếu 3 ch.VI 9C sau soát 25/11/2026 (Thầy chốt cùng ngày)._
- `ng(s)`
- `kiem()`
- `bai(seed)`
- `lap_de(b, nhan)`
- `viec()`
- `lap(ghi)`

### `scripts/gemini/sua_2511_p5_ch6_9c.py`
_Sửa Phiếu 5 ch.VI 9C sau soát 25/11/2026 (Thầy chốt cùng ngày, theo khuôn sua_2511_p3_ch6_9c.py)._
- `ng(s)`
- `kiem()`
- `bai(seed)`
- `lap_de(b, nhan)`
- `viec()`
- `lap(ghi)`

### `scripts/gemini/sua_tay_phieu_a_9c.py`
_Sửa tay phiếu A ch.VI 9C sau khi ráp Gemini (13/11/2026). Idempotent — chạy lại không hỏng._
- `tach_fill(m)`
- `blank(m)`
- `main()`

### `scripts/gemini/sua_tay_phieu_b_9c.py`
_Sửa tay phiếu B ch.VI 9C sau khi ráp Gemini (13/11/2026). Idempotent._
- `bo_dong(s, pat)`
- `sua_chuoi(s)`
- `main()`

### `scripts/gemini/sua_tay_phieu_d_9c.py`
_Sửa máy móc sau khi ráp phiếu D ch.VI 9C (13/11/2026) — lỗi Gemini để lại, không đổi nội dung toán._
- `so_dola(s)`
- `sua_dong(line)`
- `sua_chuoi(s, nhan)`
- `main()`

### `scripts/gemini/sua_tay_phieu_g_ch9_9c.py`
_Sửa tay sau soát đầu ra Gemini — phiếu G ch.IX 9C (mỗi thay thế assert khớp đúng 1 lần)._
- `main()`

### `scripts/gemini/sua_tay_phieu_h_ch9_9c.py`
_Sửa tay sau soát đầu ra Gemini — phiếu G ch.IX 9C (mỗi thay thế assert khớp đúng 1 lần)._
- `main()`

### `scripts/gemini/tho.py`
_Thợ Gemini — chạy hàng đợi việc bằng Antigravity CLI (agy)._
- `boc_json(text)` — Lấy JSON kết quả từ stdout của agy (json hoặc text).
- `lenh(viec, wd)`
- `chay(path, thu, tu_duyet)`
- `main()`

### `scripts/gemini/thu_gon_trang_gopy_p1_ch6_9c.py`
_Thu gọn trang Phiếu 1 ch.VI 9C sau đợt góp ý 23/11 (sửa tay nhỏ có assert, không đổi nội dung toán)._
- `main()`

### `scripts/gemini/thu_gon_trang_p2_ch6_9c.py`
_Thử gọt trang trên BẢN NHÁP (17/11/2026, Phiếu 2 ch.VI 9C): áp vài phương án thay chữ vào bản sao seed, build_
- `do(pdf)`

### `scripts/gemini/toi_uu_trang_p1_ch7_9c.py`
_Quét lấp trang trắng Phiếu 1 ch.VII 9C (18/11/2026) — Thầy: "soi thấy trắng thì phóng hình cho choán chỗ"._
- `mac_dinh()` — PHONG đang có trong so_do (bản không kèm file quét) — để bước phóng đi LÊN từ mức hiện tại.
- `loai_bai()` — nhãn bài → 'hinh' | 'bang' (không tính ví dụ: hộp cứng, phóng dễ đẩy cả hộp sang trang).
- `build()`
- `do()`
- `diem(trang)`
- `main()`

### `scripts/gemini/toi_uu_trang_p1_ch8_9c.py`
_Quét lấp trang trắng Phiếu 1 ch.VIII 9C (19/11/2026, chép khuôn ch.VII) — Thầy: "soi thấy trắng thì phóng hình cho choán chỗ"._
- `mac_dinh()` — ch.VIII: chưa phóng sẵn bài nào; đĩa quay xếp cạnh chữ bắt đầu nhỏ (0,31 ⇒ +0,12 = 0,43).
- `loai_bai()` — nhãn bài → 'hinh' | 'bang' (không tính ví dụ: hộp cứng, phóng dễ đẩy cả hộp sang trang).
- `build()`
- `do()`
- `diem(trang)`
- `main()`

### `scripts/gemini/viec_2511_tm_ch9_9c.py`
_Giao Gemini: (1) chữ thuyết minh ch.IX 9C bản 25/11, (2) chấm T1–T7 sáu câu mới. Claude chốt khung, Gemini viết._
- `main()`

### `scripts/gemini/viec_boc_de.py`
_Sinh việc "bóc đề" cho thợ Gemini — dùng chung mọi khối/kì (không cần bản ghi chuẩn)._
- `ma_de(lop, ky, pdf)`
- `main()`

### `scripts/gemini/viec_boc_de_tieu_hoc.py`
_Sinh việc "bóc đề" TIỂU HỌC cho thợ Gemini (khởi đầu: lớp 5, 15/11/2026)._
- `ma_de(lop, ky, pdf)`
- `main()`

### `scripts/gemini/viec_boc_them_phieu_e_9c.py`
_Việc Gemini: bốc thêm bài cho phiếu E ch.VI 9C đủ giờ, tỉ lệ 40-40-20 (Thầy 13/11/2026: "bốc thêm bài thôi")._
- `main()`

### `scripts/gemini/viec_btgg_p4_ch6_9c.py`
_Việc Gemini — Phiếu 4 ch.VI 9C: LUẬT BỚT GIÀN GIÁO DẦN (Thầy duyệt 23/11/2026)._
- `de_moi(seed_blocks, nhan_cu)` — Statement mới của bài cũ (máy lắp, không viết chữ mới): đề gốc + câu dẫn giữ lại + ý cuối.
- `bai_cu(seed)`
- `mo_ta_cu(seed_blocks, nhan_cu)`
- `mo_ta_moi(m)`
- `main()`

### `scripts/gemini/viec_bu_gio_ch6_9c.py`
_Bù giờ phiếu B và D ch.VI 9C (13/11/2026) — Thầy giao Claude tự quyết._
- `khoi(seed, nhan)`
- `so_do_b(*nhan)`
- `main()`

### `scripts/gemini/viec_bu_nb_phieu_d_9c.py`
_Phiếu D ch.VI 9C (13/11/2026) — lượt 2 bù giờ: sau lượt 1 (viec_bu_gio_ch6_9c.py) trên lớp 105′ nhưng_
- `main()`

### `scripts/gemini/viec_cat_phieu_8b_9c.py`
_Việc Gemini: viết lại CHỮ cho phiếu 8.2 (phiếu B ch.VIII 9C) sau khi cắt về 135′ (15/11/2026)._
- `mot_dong(b)`
- `so_do(d)`
- `prompt(d)`
- `sinh()`
- `diff(nhan, cu, moi)`
- `ap(ghi)`

### `scripts/gemini/viec_checklist_c.py`
_Sinh việc Gemini: dựng danh sách dòng cho tab checklist duyệt phiếu 4C / 5C / 7C._
- `rut(s, n)`
- `dong_tab(rows, ma, bo_dau, n)` — In mỗi dòng: MA:row | col:giá trị [LINK] ...
- `dong_cu(rows)`
- `dong_nx(rows, a, b)`
- `main()`

### `scripts/gemini/viec_chep_cau.py`
_Sinh việc "chép nguyên văn + giải" cho thợ Gemini từ danh sách câu đã bốc._
- `refs_cua(x)`
- `da_chep(xong)` — Các ý đã có bản chép (mọi lượt chep-*/chepb*-*).
- `main()`

### `scripts/gemini/viec_chon_cau_ch10_9c.py`
_Việc Gemini cho chương X lớp 9C (19/11/2026), luật giao Gemini lần 3 (16/11):_
- `bang_dang()`
- `ghi_schema()`
- `main()`

### `scripts/gemini/viec_chon_cau_ch7_9c.py`
_Việc Gemini cho chương VII lớp 9C (18/11/2026), luật giao Gemini lần 3 (16/11):_
- `bang_dang()`
- `ghi_schema()`
- `main()`

### `scripts/gemini/viec_chon_cau_ch8_9c.py`
_Sinh việc Gemini cho Bước Chọn câu + Thuyết minh chương VIII lớp 9C (18/11/2026)._
- `main()`

### `scripts/gemini/viec_chon_cau_ch9_9c.py`
_Việc Gemini chấm T1–T7 + lí do + đề xuất + nghi ngờ cho bảng Chọn câu chương IX lớp 9C (23/11/2026)._
- `bang_dang()`
- `main()`

### `scripts/gemini/viec_ck1_lop6.py`
_Sinh 24 việc chạy thử cho thợ Gemini: bóc lại đề CK1 Toán 6 Hà Nội._
- `main()`

### `scripts/gemini/viec_clean_p2_ch6_9c.py`
_Việc Gemini đợt 4 — Phiếu 2 ch.VI 9C bản 2 (17/11/2026): CLEAN câu hỏi (bỏ lời thừa, rõ mục tiêu → output)._
- `y(*ds)`
- `khoi_moi(nhan)`
- `ban_cu(nhans)`
- `main()`

### `scripts/gemini/viec_de_ck1_lop5.py`
_6 việc Gemini: chép câu nguồn + viết lời giải cho 6 đề CK1 Toán 5 theo scripts/ck1_lop5_ke_hoach.py._
- `main()`

### `scripts/gemini/viec_de_ck1_lop8_bo_phan_thuc.py`
_6 việc Gemini: DỰNG LẠI 6 đề CK1 lớp 8 (3 ôn + 3 chính thức) theo khung đề thật, BỎ PHÂN THỨC._
- `doan_de(script, k)`
- `main()`

### `scripts/gemini/viec_de_xuat_chon_cau_ch6_9c.py`
_Sinh việc Gemini (Thầy 16/11/2026, sau Phiên 1 ch.VI 9C bản 2):_
- `bang_dang()`
- `ghi_schema()`
- `doan_tm()` — Các đoạn chữ TM (trong scripts/tm_ch6_9c_ban2.py) nhắc Δ′ / b′ / thu gọn.
- `main()`

### `scripts/gemini/viec_delta_p2_ch6_9c.py`
_Việc Gemini đợt 5 — Phiếu 2 ch.VI 9C (17/11/2026): Thầy "Bài 11–16 cần tính Delta xác định nghiệm trước rồi mới_
- `main()`

### `scripts/gemini/viec_dien_khuyet_viete_9c.py`
_Sinh việc Gemini: đưa NB Luyện tập 1 phiếu C Viète (ch.VI 9C) về điền khuyết._
- `main()`

### `scripts/gemini/viec_dung_lai_phieu_d_9c.py`
_Dựng lại phiếu D ch.VI 9C (13/11/2026) — "Tính giá trị biểu thức chứa hai nghiệm"._
- `so_do(*nhan)`
- `ban_cu()`
- `main()`

### `scripts/gemini/viec_dung_lai_phieu_e_9c.py`
_Dựng lại 3 chặng luyện tập phiếu E ch.VI 9C theo MẠCH DẠNG TOÁN (Thầy 12/11/2026)._
- `nguon()`
- `main()`

### `scripts/gemini/viec_dung_on_78_9c.py`
_Giao Gemini dựng Phiếu 2 ch.VIII 9C — Ôn tập chương VII + VIII (19/11/2026). 3 việc: mở đầu + ghi chú GV,_
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_dung_p1_ch10_9c.py`
_Giao Gemini dựng Phiếu 1 ch.X 9C (19/11/2026) — 3 việc: lý thuyết + mở đầu, trên lớp, BTVN._
- `so_do(chang)`
- `anh(ds)`
- `main()`

### `scripts/gemini/viec_dung_p1_ch6_9c.py`
_Giao Gemini dựng Phiếu 1 ch.VI 9C bản 2 (16/11/2026) — 3 việc: lý thuyết, trên lớp, BTVN._
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_dung_p1_ch7_9c.py`
_Giao Gemini dựng Phiếu 1 ch.VII 9C (18/11/2026) — 3 việc: lý thuyết + mở đầu, trên lớp, BTVN._
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_dung_p1_ch8_9c.py`
_Giao Gemini dựng Phiếu 1 ch.VIII 9C (19/11/2026) — 3 việc: lý thuyết + mở đầu, trên lớp, BTVN._
- `so_do(chang)`
- `anh(ds)`
- `main()`

### `scripts/gemini/viec_dung_p2_ch10_9c.py`
_Giao Gemini dựng Phiếu 2 ch.X 9C (20/11/2026) — 3 việc: mở đầu + ghi chú GV, trên lớp, BTVN._
- `so_do(chang)`
- `anh(ds)`
- `main()`

### `scripts/gemini/viec_dung_p2_ch6_9c.py`
_Giao Gemini dựng Phiếu 2 ch.VI 9C bản 2 (16/11/2026) — 3 việc: lý thuyết, trên lớp, BTVN._
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_dung_p3_ch6_9c.py`
_Giao Gemini dựng Phiếu 3 ch.VI 9C bản 2 (17/11/2026) — 3 việc: lý thuyết, trên lớp, BTVN + làm thêm._
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_dung_p4_ch6_9c.py`
_Giao Gemini dựng Phiếu 4 ch.VI 9C bản 2 (17/11/2026) — 3 việc: lý thuyết, trên lớp, BTVN._
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_dung_p5_ch6_9c.py`
_Giao Gemini dựng Phiếu 5 ch.VI 9C bản 2 (17/11/2026) — 3 việc: mở đầu + ghi chú GV, trên lớp, BTVN._
- `so_do(chang)`
- `main()`

### `scripts/gemini/viec_gan_dang_bo_de.py`
_Sinh việc Gemini: GẮN MÃ DẠNG (khung mới) cho từng ý của các đề ĐÃ DỰNG (seed JSON) — để cổng phủ dạng_
- `main()`

### `scripts/gemini/viec_gian_giao_p2_ch6_9c.py`
_Việc Gemini đợt 6 — Phiếu 2 ch.VI 9C (23/11/2026): góp ý checklist + LUẬT BỚT GIÀN GIÁO DẦN (Thầy duyệt 23/11)._
- `y(*ds)`
- `ban_cu(nhans)`
- `main()`

### `scripts/gemini/viec_goi_y_phieu_d_9c.py`
_Việc Gemini: viết lại "hints" 8 bài TH/VD phiếu D ch.VI 9C theo Polya §17 (13/11/2026)._
- `main()`

### `scripts/gemini/viec_gop_phieu_ch10_9c.py`
_Sinh 2 việc Gemini: GỘP phiếu A (trụ + nón) và phiếu B (cầu) ch.X 9C thành MỘT phiếu 90′._
- `mau_khoi()`
- `main()`

### `scripts/gemini/viec_gop_phieu_ch7_9c.py`
_Sinh 2 việc Gemini: phiếu GỘP chương VII lớp 9C (Bài 22 + 23 + 24 trong MỘT buổi 180′)._
- `bang(dong)` — dong[0] = dòng tiêu đề (in đậm). Mỗi ô là chuỗi LaTeX.
- `bieu_do_cot(nhan, gia_tri, truc_x, truc_y, sat, nhan_cot)` — Biểu đồ cột: sat=False cột rời (Bài 22, 23); sat=True cột liền (ghép nhóm, Bài 24).
- `bieu_do_quat(nhan, phan_tram)`
- `o(w)`
- `nhom(a, b)`
- `mau_khoi()`
- `main()`

### `scripts/gemini/viec_gopy_p1_ch6_9c.py`
_Việc Gemini — sửa Phiếu 1 ch.VI 9C theo góp ý checklist 23/11/2026 (3 việc: lt, lop, btvn)._
- `seed()`
- `bai_cu()`
- `mo_ta_bai(nhan, cu)`
- `prompt_lop()`
- `prompt_btvn()`
- `prompt_lt()`
- `main()`

### `scripts/gemini/viec_khu_trung_phieu_c_9c.py`
_Sinh việc Gemini: KHỬ TRÙNG ĐỀ phiếu C (Viète) ch.VI 9C — 15/11/2026._
- `bang()`
- `dot2()`
- `dot3()`
- `main()`

### `scripts/gemini/viec_khu_trung_phieu_f_9c.py`
_Sinh việc Gemini: KHỬ TRÙNG ĐỀ phiếu F (luyện tập chung) ch.VI 9C — 15/11/2026._
- `sau(ghi)`
- `ghi_viec(seed, vid, labels, prompt, hints)`
- `main()`

### `scripts/gemini/viec_khuon_3_buoc_phieu_e_9c.py`
_Việc Gemini: đưa phiếu E ch.VI 9C về MỘT bộ xương "bảng phân tích → Bước 1 → Bước 2 → Bước 3" (Thầy chốt 12/11/2026)._
- `main()`

### `scripts/gemini/viec_kt_ch10_9c.py`
_Sinh 2 việc Gemini: ĐỀ KIỂM TRA CHƯƠNG X 9C (40′, Thầy chốt 21/11/2026) — tờ đề + đáp án/barem._
- `main()`

### `scripts/gemini/viec_kt_ch6_9c_ban2.py`
_ĐỀ KIỂM TRA CHƯƠNG VI 9C — BẢN 2 (90 phút, 17/11/2026, phiên Phiếu 5) — sơ đồ + SymPy + 2 việc Gemini._
- `kiem()`
- `khuon_p5()`
- `main()`

### `scripts/gemini/viec_kt_chuong_6_9c.py`
_Sinh 2 việc Gemini: ĐỀ KIỂM TRA CHƯƠNG VI 9C (45′) — tờ đề + đáp án/barem._
- `khuon_f()`
- `main()`

### `scripts/gemini/viec_kt_gop_7_8_9c.py`
_Sinh 2 việc Gemini: ĐỀ KIỂM TRA GỘP CHƯƠNG VII + VIII 9C (45′) — tờ đề + đáp án/barem._
- `main()`

### `scripts/gemini/viec_ly_thuyet_phieu_f_9c.py`
_Việc Gemini: phiếu F ch.VI 9C — bỏ hết "khuôn", Kiến thức cần nhớ = tổng hợp lý thuyết cả chương._
- `main()`

### `scripts/gemini/viec_nb_ngan_phieu_e_9c.py`
_Việc Gemini: bài NB phiếu E ch.VI 9C = MỖI ĐỀ HỎI 1–2 CÂU (Thầy chốt 12/11/2026)._
- `main()`

### `scripts/gemini/viec_on_ck1_ds_9c.py`
_Sinh 3 việc Gemini: PHIẾU ÔN TẬP CUỐI KÌ I — ĐẠI SỐ, lớp 9C (tầng C), CN 22/11/2026 (tuần 23), 180′._
- `mau()` — Hai khối đã duyệt (phiếu B, E chương VI 9C) để Gemini xem khuôn — không chép nội dung.
- `main()`
- `viec_sua_vi_du()`
- `viec_sua_bai_4()`

### `scripts/gemini/viec_phan_dang_y_ch10_9.py`
_Sinh việc Gemini: PHÂN DẠNG LẠI tab "Phân dạng Ch.X lớp 9C" theo danh mục dạng đóng._
- `ghi_schema(dm)`
- `main()`

### `scripts/gemini/viec_phan_dang_y_ch6_9.py`
_Sinh việc Gemini: PHÂN DẠNG LẠI tab "Phân dạng Ch.VI lớp 9C" theo danh mục dạng đóng (Thầy 16/11/2026)._
- `bang_danh_muc(dm)`
- `ghi_schema(dm)`
- `main()`

### `scripts/gemini/viec_phan_dang_y_ch7_9.py`
_Sinh việc Gemini: PHÂN DẠNG LẠI tab "Phân dạng Ch.VII lớp 9C" theo danh mục dạng đóng._
- `ghi_schema(dm)`
- `main()`

### `scripts/gemini/viec_phan_dang_y_ch8_9.py`
_Sinh việc Gemini: PHÂN DẠNG LẠI tab "Phân dạng Ch.VIII lớp 9C" theo danh mục dạng đóng._
- `ghi_schema(dm)`
- `main()`

### `scripts/gemini/viec_phan_dang_y_ch9_9.py`
_Sinh việc Gemini: PHÂN DẠNG LẠI tab "Phân dạng Ch.IX lớp 9C" theo danh mục dạng đóng._
- `ghi_schema(dm)`
- `main()`

### `scripts/gemini/viec_phieu_g_ch9_9c.py`
_Việc Gemini: dựng chữ phiếu G ch.IX 9C — buổi 9.6 (t28, 27/12/2026, ca 90′)_
- `main()`

### `scripts/gemini/viec_phieu_h_ch9_9c.py`
_Việc Gemini: dựng chữ phiếu H ch.IX 9C — buổi 9.7 (t29, 03/01/2027, ca 90′)_
- `main()`

### `scripts/gemini/viec_phu_dang_on_ck1_lop3.py`
_3 việc Gemini: PHỦ DẠNG cho 3 đề ÔN TẬP CK1 lớp 3 (phu_dang_gate --khoi 3 đang ❌ 12 lỗi)._
- `main()`

### `scripts/gemini/viec_phu_dang_on_ck1_lop6.py`
_Việc Gemini: PHỦ DẠNG cho 3 đề ÔN TẬP CK1 lớp 6 (phu_dang_gate --khoi 6 đang ❌ 10 lỗi)._
- `main()`

### `scripts/gemini/viec_phu_dang_on_ck1_lop9.py`
_3 việc Gemini: PHỦ DẠNG cho 3 đề ÔN TẬP CK1 lớp 9 (phu_dang_gate --khoi 9 đang ❌)._
- `nap_de()` — DE của de_on_tap_ck1_lop9.py SAU khi vá căn bổ sung (đúng như seed hiện hành).
- `mo_ta_bai(b)`
- `main()`

### `scripts/gemini/viec_sua2_p1_ch6_9c.py`
_Việc Gemini đợt 3 — Phiếu 1 ch.VI 9C bản 2 (16/11/2026): THÊM Ô ĐIỀN cho 7 ví dụ._
- `vi_du_hien_tai()`
- `main()`

### `scripts/gemini/viec_sua2_p1_ch7_9c.py`
_Đợt sửa 2 Phiếu 1 ch.VII 9C (18/11/2026) — Thầy duyệt phương án (a): câu NB đổi hình thức_
- `mot(n)`

### `scripts/gemini/viec_sua3_p1_ch7_9c.py`
_Đợt sửa 3 Phiếu 1 ch.VII 9C (18/11/2026) — rút gọn lời giải Ví dụ 2 (hộp ví dụ cao gần 1 trang, không ngắt trang_
- _(không có symbol công khai)_

### `scripts/gemini/viec_sua3_p2_ch6_9c.py`
_Việc Gemini đợt 3 — Phiếu 2 ch.VI 9C bản 2 (17/11/2026): mỗi câu [NB] chỉ MỘT bước._
- `so_do_moi()`
- `ban_cu()`
- `main()`

### `scripts/gemini/viec_sua_ct1_iv2b_lop9.py`
_Việc Gemini: sửa Bài IV.2b (+ dọn 2c) đề CHÍNH THỨC CK1 lớp 9 số 1._
- _(không có symbol công khai)_

### `scripts/gemini/viec_sua_p1_ch10_9c.py`
_Việc sửa nhỏ Phiếu 1 ch.X 9C (19/11/2026, Thầy duyệt lượt 1): lời giải Bài 15 mới (tl-tcnc-23-tr9 thay sgk-10.23)._
- `main()`

### `scripts/gemini/viec_sua_p1_ch6_9c.py`
_Việc Gemini đợt 2 — Phiếu 1 ch.VI 9C bản 2 (16/11/2026): viết lại 7 ví dụ theo sơ đồ đã gộp + sửa Bài 9, 10, 24._
- `ban_cu()`
- `main()`

### `scripts/gemini/viec_sua_p1_ch7_9c.py`
_Đợt sửa 1 Phiếu 1 ch.VII 9C (18/11/2026) — theo cảnh báo vi_du_gate sau lượt dựng:_
- _(không có symbol công khai)_

### `scripts/gemini/viec_sua_p2_ch10_9c.py`
_Việc sửa Phiếu 2 ch.X 9C lượt 2 (21/11/2026) — Thầy: "Có mấy câu là TH hay VD r mà trắc nghiệm vẫn là NB"._
- `main()`

### `scripts/gemini/viec_sua_p2_ch6_9c.py`
_Việc Gemini đợt 2 — Phiếu 2 ch.VI 9C bản 2 (16/11/2026): sửa theo validate lượt 1._
- `ban_cu(vid, nhan)`
- `main()`

### `scripts/gemini/viec_sua_p3_ch6_9c.py`
_Việc Gemini nhỏ — Phiếu 3 ch.VI 9C (17/11/2026): lời giải Bài 15 thay câu._
- `main()`

### `scripts/gemini/viec_sua_p4_ch6_9c.py`
_Việc sửa Phiếu 4 ch.VI 9C (17/11/2026, lượt 3) — bỏ hẳn phần phương trình chứa ẩn ở mẫu._
- `so_do(nhan)`
- `main()`

### `scripts/gemini/viec_sua_phieu_a_9c.py`
_Sửa phiếu A ch.VI 9C (13/11/2026) — "Bài 19. Phương trình bậc hai một ẩn"._
- `so_do(*nhan)`
- `ban_cu()`
- `main()`

### `scripts/gemini/viec_sua_phieu_b_9c.py`
_Sửa phiếu B ch.VI 9C (13/11/2026) — "Phương trình chứa ẩn ở mẫu quy về phương trình bậc hai"._
- `so_do(*nhan)`
- `ban_cu()`
- `main()`

### `scripts/gemini/viec_sua_phieu_c_ch10_9c.py`
_Sinh 2 việc Gemini cho buổi 2 chương X lớp 9C (12/11/2026)._
- `ghi(vid, prompt, du_lieu, labels, seed)`
- `main()`

### `scripts/gemini/viec_sua_phieu_e_9c.py`
_Sinh 2 việc Gemini sửa phiếu E ch.VI 9C (Bài 21. Giải bài toán bằng cách lập phương trình) — 12/11/2026._
- `khoi(seed)`
- `goc(seed, labels)`
- `main()`

### `scripts/gemini/viec_sua_phieu_viete_9c.py`
_Sinh việc Gemini: sửa đề "ngược" + đáp án sai ở phiếu C (Viète) ch.VI 9C._
- `main()`

### `scripts/gemini/viec_sua_y_cuoi_on_ck1_lop9.py`
_Việc Gemini: sửa 3 lời giải ý cuối bài hình đề ôn CK1 lớp 9 (Claude soát đầu ra phu-dang-l9-on-N, 12/11/2026)._
- `da(k, nhan)`

### `scripts/gemini/viec_vay_phieu_b_9c.py`
_Phiếu B ch.VI 9C (13/11/2026) — sửa 5 cảnh báo spec_gate nhỏ, KHÔNG đổi đề/đáp số:_
- `ban_hien_tai()`
- `main()`

### `scripts/gemini/viec_xuong_dong_viete_9c.py`
_Sinh việc Gemini: trình bày lại phiếu C Viète ch.VI 9C — bỏ chấm phẩy, mỗi bước một dòng._
- `khoi_can_sua(seed)`
- `main()`

### `scripts/generate_slide_deck.py`
_Script sinh file slide trình chiếu HTML tương tác và Markdown cho buổi hướng dẫn Giáo viên mới:_
- _(không có symbol công khai)_

### `scripts/gom_de_xuat_ch6_9c.py`
_Gom kết quả Gemini dx-ch6-9c-P1…P5 (cột ĐỀ XUẤT tab "Chọn câu Ch.VI lớp 9C")._
- `main()`

### `scripts/gom_de_xuat_ch6_9c_soat.py`
_Claude soát đầu ra Gemini dx-ch6-9c-* (16/11/2026): ghi đè các đề xuất thợ hiểu sai luật,_
- `main()`

### `scripts/gom_phan_dang_y.py`
_Gom kết quả Gemini phân dạng theo ý (chương VI Đại số 9) → kiểm → bảng ý + thống kê._
- `ky_thi(ma)`
- `de_id(r)`
- `doc_ket_qua(lo)`
- `main()`

### `scripts/khung_viete_9c.py`
_Dựng lại khung điền khuyết (NB) + lời giải theo ĐÚNG các bước của ví dụ mẫu — phiếu C Viète ch.VI 9C._
- `L(v)`
- `P(v)` — Số trong biểu thức: bọc ngoặc khi âm hoặc là tổng/phân số.
- `dieu_kien(a, b, c, dien)`
- `viete(S, Pp, dien)`
- `buoc(kind, S, Pp, dien)`
- `y(nhan, header, abc, kind, dien)`
- `dung(label, dan, kind, tren_lop, ds)`
- `main()`

### `scripts/lop6_ck1_phan_dang.py`
_PHÂN DẠNG ĐỀ CUỐI HỌC KÌ I TOÁN 6 (Hà Nội, 2025-2026, KNTT) → một file .xlsx để tải lên Google Sheets._
- `doc()`
- `bang(khung, des)`
- `ghi(tabs)`
- `main()`

### `scripts/lop7_ck1_phan_dang.py`
_PHÂN DẠNG ĐỀ CUỐI HỌC KÌ I TOÁN 7 (Hà Nội, 2024-2025 + 2025-2026, KNTT) → .xlsx để tải lên Google Sheets._
- `truong(d)`
- `doc()`
- `bang(khung, des)`
- `main()`

### `scripts/ma_tran_ck1_lop4.py`
_Sinh MA TRẬN + ĐÁP ÁN cho 3 đề CK1 Toán 4 (theme de_thi), đọc thẳng từ JSON đề._
- `so(x)`
- `tab(rows, head, cols)`
- `nguon(sol)`
- `build(n)`

### `scripts/make_docx_template.py`
_Dựng KHUÔN Word `templates/docx/mathtech.docx` (header · footer · watermark · styles)_
- `tokens()`
- `watermark_png(src, opacity)` — Nhân kênh alpha với `opacity` (PDF vẽ ảnh 20% mực với opacity 0.45).
- `frame_png(rule_hex, brand_hex, dpi)` — Khung trang + 4 góc L — toạ độ chép đúng từ \AddToShipoutPictureBG của PDF:
- `setup_styles(doc, C)`
- `build_header(hdr, C, B, banner, wm_bytes, frame_bytes, n, text_w_in)`
- `build_footer(ftr, C, B, text_w_in)`
- `build(out, ngang)` — `ngang=False`: phiếu/đề A4 dọc CÓ header·footer·watermark.
- `main()`

### `scripts/ngan_hang_sheet.py`
_Ngân hàng bài theo chương = tab phân dạng trên Google Sheets (Thầy chốt 22/10/2026)._
- `cmd_nap(a)`
- `cmd_du(a)`
- `cmd_giao(a)`
- `cmd_gop(a)`
- `cmd_doi_chieu(a)`
- `cmd_de_xuat(a)` — Bước 2 quy trình phân dạng: CHẠY THỬ thuyết minh ra CỘT ĐỀ XUẤT trên tab.
- `cmd_soat(a)` — Soi chất lượng snapshot tab phân dạng; còn LỖI thì trả mã 1.
- `main()`

### `scripts/ocr_kho_de.py`
_OCR KHO ĐỀ — dựng kho text cho mọi đề hợp lệ ở inputs/refs/de-thi/lop-{6..9}/<kỳ>/._
- `job(p)`

### `scripts/phu_dang_gate.py`
_Cổng PHỦ DẠNG cho bộ đề ôn tập (luật Thầy 12/11/2026)._
- `doc_ngan_hang(cfg, lay_ngoai)`
- `ten_dang(c)`
- `thong_ke(recs, ngoai)`
- `de_cua_script(path)`
- `de_cua_bo_cau(cfg)`
- `tra_ref(ref, recs)` — 'cum14#II.1a' -> (mã đề, câu). Khớp mã tắt theo đuôi; nhãn ý khớp đúng hoặc theo tiền tố.
- `la_on(k)`
- `main()`

### `scripts/phut_chuan_bc.py`
_PHÚT THỰC HS B / HS C TỰ LÀM TỪNG BÀI của tab phân dạng — và phản biện rate card._
- `so_diem_hinh(de)` — Số điểm (chữ in hoa đứng riêng) xuất hiện trong đề — ước độ phức tạp của hình.
- `la_trac_nghiem(r)`
- `phut_bai(r, tang, luat)`
- `doi_chieu_de_thi(luat, rows_by_ma)` — Mô hình B cho ý a, b (và c) bài hình CK1 so với giờ phòng thi (9′/điểm).
- `main()`

### `scripts/phut_so_do.py`
_PHÚT HS C LÀM BÀI CÓ SƠ ĐỒ NGƯỢC, tính từ chính bài đó (Thầy 05/11/2026)._
- `so_ki_tu_so_do(tikz)` — Số kí tự HS phải đọc trong các ô của sơ đồ.
- `phut_co_so_do(statement, tikz, muc, luat, tang)`
- `main()`

### `scripts/populate_lop8_sheets.py`
_ĐỔ DỮ LIỆU VÀ ĐỊNH DẠNG HOÀN CHỈNH CHO GOOGLE SPREADSHEET 'Phân dạng lớp 8'._
- `run_raw_batch(requests, desc)`
- `make_formulas_row6(row_num)`
- `make_formulas_vd_vdc(row_num)`
- `build_tab_data(rows, is_vd_vdc_tab)`
- `populate_tab_data(tab_name, tab_data, start_row)`
- `populate_header_standard(tab_name, title_note, template)`
- `build_vd_vdc_dashboard()`
- `format_all_sheets()`
- `main()`

### `scripts/prune_outputs.py`
_prune_outputs — soi thư mục `outputs/` mồ côi (bản in cũ của phiếu đã đổi tên/xoá)._
- `expected_dirs()` — slug → các thư mục output hợp lệ (mirror cây seeds, xem src/main.py::_out_root).
- `scan_stray()` — PDF/DOCX nằm ngoài outputs/ (chỉ LIỆT KÊ — không có seed thì không dựng lại được).
- `scan()` — (lạc chỗ — seed còn nhưng đã chuyển folder, mất gốc — không seed nào khớp).
- `scan_obsolete_files()` — Các file ca-*.pdf và sidecar cũ nằm trong folder ĐÃ CÓ bản in tên mô tả (*-Phieu-HS.pdf...).
- `main(argv)`

### `scripts/quick.py`
_quick — gõ ngắn cho 2 việc làm nhiều nhất: build lại nhanh & đọc phiếu dạng dễ nhìn._
- `loai_file(p)` — 'phieu' (gói bài học) | 'spec' (phiếu thuyết minh) | '' (không phải cả hai).
- `resolve(query)` — Mẩu chữ HOẶC đường dẫn file → đúng 1 file phiếu.
- `to_markdown(path)`
- `main(argv)`

### `scripts/remove_so_do_nguoc.py`
_Chuyển đổi toàn bộ sơ đồ ngược sang các câu hỏi giàn giáo a), b) (NB, TH) cho Chương V._
- `clean_so_do_from_blocks(stages)`
- `update_phieu_3()`
- `update_phieu_4()`
- `update_phieu_5()`
- `update_phieu_6()`

### `scripts/render_lo_images.py`
_RENDER ẢNH TỪ PDF CHO MỘT LÔ ĐỀ THI LỚP 8._
- `render_batch(lo_name)`
- `main()`

### `scripts/repomap.py`
_Sinh PROJECT_MAP.md — bản đồ codebase TIẾT KIỆM TOKEN cho agent/người._
- `main()`

### `scripts/seed_exam_bands.py`
_Seed band (NB/TH/VD/VDC) + phut (thời gian HS làm, ước) cho ngân hàng đề lớp 9._
- `judge(dangs, do_kho)`
- `main()`

### `scripts/sheets_chon_cau_ch8_9c.py`
_Tạo & đổ dữ liệu tab 'Chọn câu Ch.VIII lớp 9C' (sheetId=9084) trên sheet Phân dạng lớp 9._
- `run_gs(*args)`
- `main()`

### `scripts/sheets_chon_cau_ch9_9c.py`
_Tạo & đổ dữ liệu tab 'Chọn câu Ch.IX lớp 9C' (sheetId=9094) trên sheet Phân dạng lớp 9._
- `run_gs(*args)`
- `main()`

### `scripts/sheets_phan_dang_y_ch10_9.py`
_Dựng mảng giá trị/công thức cho 3 tab phân dạng theo phương pháp chương X Hình học (khuôn chương VI, VII, VIII)._
- `q(t)`
- `main()`

### `scripts/sheets_phan_dang_y_ch7_9.py`
_Dựng mảng giá trị/công thức cho 3 tab phân dạng theo phương pháp chương VII (khuôn chương VI 16/11/2026)._
- `q(t)`
- `main()`

### `scripts/sheets_phan_dang_y_ch8_9.py`
_Dựng mảng giá trị/công thức cho 3 tab phân dạng theo phương pháp chương VIII (khuôn chương VI & VII)._
- `q(t)`
- `main()`

### `scripts/sheets_phan_dang_y_ch9_9.py`
_Dựng mảng giá trị/công thức cho 3 tab phân dạng theo phương pháp chương IX Hình học (khuôn chương VI, VII, VIII, X)._
- `q(t)`
- `main()`

### `scripts/so_dang_bai_lop9.py`
_NỘI DUNG SỔ DẠNG BÀI TOÁN 9 (Hà Nội, KNTT) — dữ liệu cho scripts/build_so_dang_bai.py._
- _(không có symbol công khai)_

### `scripts/soat_lech_kntt.py`
_SOÁT LỆCH TIẾN ĐỘ KNTT — đánh dấu đề Hà Nội có CHƯƠNG KNTT dạy ở kỳ khác (trường đảo PPCT_
- `luat(lop, ky)`

### `scripts/soi_ma_tran_de.py`
_Trích MA TRẬN (bảng 'câu → kiến thức → mức độ') từ kho đề THCS đã tải về._
- `bo_sach(t)`
- `ky_thi(pdf)`
- `trich_ma_tran(t)` — Các dòng ma trận khuôn (1). Trả [] nếu đề không kèm ma trận.
- `quet()`
- `main(argv)`

### `scripts/spike_coverage.py`
_SPIKE de-risk (Bước 2): bank có đủ câu để 'bốc' cho 1 phiếu tầng không?_
- `load_bank_cau()`
- `main()`

### `scripts/split_bank_tabs.py`
_TÁCH NGÂN HÀNG CÂU LỚP 9 THÀNH 3 TAB RIÊNG: ĐỀ THI, SGK, SÁCH THAM KHẢO._
- `make_formulas(row_num, offset)`
- `build_tab_data(rows, tab_title)`
- `populate_sheet(tab_name, title_note, raw_rows, header_template)`
- `main()`

### `scripts/sua_de15_14_ch6_9c.py`
_Đề 15 phút số 14 (de-kiem-tra.json, ch.VI 9C) đang dùng lại đúng Bài 13a (Cầu Giấy) và Bài 14a (Đống Đa)_
- _(không có symbol công khai)_

### `scripts/sua_kt_cau7_ch6_9c.py`
_15/11/2026 — Đề KT chương VI 9C, Câu 7 trùng Ví dụ phiếu E (cùng x^2+15x-2700=0, đáp số 45)._
- `sua(path, rules, chi_khoi)`

### `scripts/sua_nho_phieu_c_9c.py`
_Phiếu C (Viète) ch.VI 9C — phiên nhỏ 13/11/2026 theo luật "lý thuyết chỉ là lý thuyết"._
- `stage(d, kind)`
- `bai(d, label)`
- `main()`

### `scripts/sua_tm_chuong6_9c.py`
_Sửa thuyết minh chương VI 9C cho KHỚP 6 phiếu A–F đã sửa (12–13/11/2026)._
- `R(band, loai, dang, bai, vidu, lythuyet, refs, gian_giao)` — Một dòng TM. `bai` = số thứ tự bài trong phiếu (trên lớp lẫn BTVN).
- `build(ghi)`

### `scripts/tan_suat_vdc.py`
_TẦN SUẤT VDC theo chương — đếm ở ĐÚNG HAI VỊ TRÍ, mỗi bài chỉ tính CÂU CUỐI._
- `tan_suat_678(lop)` — Tần suất VDC theo chương cho khối 6/7/8 — cùng luật với lớp 9.
- `nhom_va_phan_bo(p)`
- `de_du_diem()` — (tên đề, kỳ, dữ liệu) của các đề TỔNG 9–10,5đ — chỉ đề đủ mới biết câu nào cuối.
- `dem_hk1()` — Đếm hai vị trí VDC trên mẫu HK1. Trả (cuối đề, ý cuối hình, số đề mỗi kỳ, chi tiết).
- `dem_hk2()` — Đếm hai vị trí VDC trên mẫu HK2 (file phân loại bằng mắt) + xếp hạng DẠNG.
- `cach_giai_toan_bo()` — Xếp hạng CÁCH GIẢI của mọi câu cuối đề (HK1 + HK2) + danh sách câu NGOÀI SGK.
- `tong_hop()`
- `cuc_tri_ca_4_ky(chi_tiet, dang2)` — Câu cuối đề là bài CỰC TRỊ/TỐI ƯU trong bao nhiêu đề của cả bốn kỳ?
- `main()`

### `scripts/thong_ke_dang_de.py`
_THỐNG KÊ DẠNG BÀI trong đề kiểm tra Toán Hà Nội, khối 6-9 × 4 kỳ → 4 file Excel._
- `chuan(t)` — Chữ thường, gộp khoảng trắng; đưa chữ toán nghiêng 𝑥 → x (pdftotext hay nhân đôi 𝑥𝑥) và
- `khoi_de(text)` — [(phan, dòng)] của KHỐI ĐỀ đầu tiên; phan = 'TN' | 'TL' | '?'.
- `tach_cau(dong_de)`
- `ten_de(stem)`
- `doc_kho(lop)`
- `gan_dang(lop, de)`
- `xuat(lop, de, dest)`
- `main(argv)`

### `scripts/thong_ke_dang_vd.py`
_THỐNG KÊ TẦN SUẤT DẠNG Ý trong đề thi thật của một chương — bước 2a của quy trình dựng bài._
- `tach_y(de, muc_y)` — [(nhãn, mức, chữ của ý)] — bài không có nhãn ý thì cả bài là một ý.
- `phan_hoi(chu)` — Phần CÂU HỎI của một ý (bỏ câu dựng hình phía trước: "Qua O kẻ đường thẳng vuông góc…").
- `gan_dang(chu, luat)`
- `gop_trung(rows, nguong)` — mã → mã đại diện (đề trùng nguyên văn gộp về một).
- `thong_ke(lop, mon, chuong)`
- `main()`

### `scripts/thong_ke_luoi_dang.py`
_Thống kê dạng từ LƯỚI DẠNG gắn tay (inputs/refs/de-thi/lop-9/luoi-dang/<ky>.json)._
- `thong_ke(du_lieu)`
- `main()`

### `scripts/tien-do-lop-c/_data.py`
_Tiến độ tầng C — Lớp 9. Đại số 180′ · Hình học 90′._
- `t15(what, n)`
- `kt45(ch)`
- `sundays(n)`

### `scripts/tien-do-lop-c/audit.py`
_Soi lỗi logic tiến độ tầng C — CHẠY TRƯỚC KHI XUẤT FILE cho Thầy._
- `add(k, s)`
- `muc_day(r)`
- `ch_of(nd)`

### `scripts/tien-do-lop-c/gen_xlsx.py`
_Xuất tiến độ tầng C ra .xlsx — định dạng bám file PDF gốc của trung tâm._
- `muc_day(r)` — Mức dạy — chỉ có nghĩa với dòng có tiết SGK. Mặc định 'Đầy đủ'.
- `fill(c)`
- `style_row(ws, r, ncol, bg, bold, color, size)`
- `banner(ws, r, text, bg, ncol, color)`
- `row_bg(hm, lkt, nd)`
- `build(weeks, path, title, buoi_label)`

### `scripts/tien_do_2026.py`
_Đọc 2 file TIẾN ĐỘ 2026-2027 (Thầy chốt 15/09/2026) → JSON máy đọc được._
- `doc_c(lop)`
- `doc_b(lop, bai_chuong)`
- `dung()`
- `check()`

### `scripts/tieu_hoc_phan_dang.py`
_Dựng dữ liệu các tab Sheets PHÂN DẠNG TIỂU HỌC (lớp 3, 4) từ bản ghi đã đọc ảnh._
- `khong_dau(s)`
- `ma_de(d)`
- `link(url, nhan)`
- `dung(lop)`
- `main()`

### `scripts/tieu_hoc_xlsx.py`
_Ghép các tab-*.json của tieu_hoc_phan_dang.py thành một .xlsx (để tải lên Drive, chuyển Google Sheets)._
- `main()`

### `scripts/tikz_geo.py`
_Sinh TikZ hình học có TOẠ ĐỘ TÍNH + NHÃN TỰ ĐẶT vào góc trống (không bị nét đè)._
- `polar(deg, r, c)`
- `f4(p)`
- `sub(a, b)`
- `add(a, b)`
- `mul(a, k)`
- `norm(v)`
- `dist(a, b)`
- `foot(p, a, b)` — Chân đường vuông góc từ p xuống đường thẳng ab.
- `lerp(a, b, t)`
- `tangent_points(o, r, a)` — Hai tiếp điểm từ điểm a ngoài (o, r).
- **class Fig**

### `scripts/tm_ch10_9c.py`
- `sua_chu(d)`
- `nhom_dong(rows)` — Gom dòng chọn câu thành nhóm (dạng, KTC|NB|TACH|TH|VD) theo thứ tự dạy.
- `dung_phieu(rows, chu)`
- `dung()`

### `scripts/tm_ch6_9c_ban2.py`
- `dung_phieu(rows, pk)`
- `dung()`

### `scripts/tm_ch7_9c.py`
- `sua_chu(d)`
- `nhom_dong(rows)` — Gom dòng chọn câu thành nhóm (dạng, NB|TACH|TH|KTC) theo thứ tự dạy.
- `dung_phieu(rows, chu)`
- `dung()`

### `scripts/tm_ch8_9c.py`
- `gom_dong(d_text)`
- `dung()`
- `main()`

### `scripts/tm_ch9_9c.py`
_Thuyết minh chương IX lớp 9C — bản 25/11/2026._
- `nhom(rows)` — {phiếu: OrderedDict khoá dòng → list dòng chọn câu}, đúng thứ tự NB → TH → VD.
- `ma_dang(rows)` — {(phiếu, khoá dòng): 'NB1'/'TH2'/'VD1'} — mã dang_id phiếu phải khai.
- `dung()`

### `scripts/trich_cau_cuoi_de.py`
_Trích CÂU CUỐI ĐỀ (ứng viên VDC) từ kho đề đã tải — để Thầy soi đề bài thật._
- `phan_de(t)` — Phần ĐỀ: cắt trước mốc đáp án/ma trận đầu tiên nằm sau 20% đầu văn bản.
- `cau_cuoi(t)` — Mốc cuối cùng của phần tự luận. Ưu tiên 'Bài' — phần trắc nghiệm đánh 'Câu 1..12'
- `y_cuoi_bai_hinh(t)` — Ý CUỐI của BÀI HÌNH — vị trí VDC thứ hai theo quy ước anh An.
- `hop_le_de_thi(pdf)` — File này có phải ĐỀ THI định kì dùng để chấm mức độ được không?
- `quet(lop, ky, so)`
- `main(argv)`

### `scripts/update_all_examples_and_khampha.py`
_Cập nhật toàn bộ Ví dụ mẫu và Khám phá cho Chương V Toán 9C theo yêu cầu của Thầy:_
- `update_phieu_1()`
- `update_phieu_2()`
- `update_phieu_3()`
- `update_phieu_4()`
- `update_phieu_5()`
- `update_phieu_6()`

### `scripts/update_scaffold_and_fix_vai.py`
_CẬP NHẬT CỘT GIÀN GIÁO (SCAFFOLD), SỬA LỖI PHÂN LOẠI CÂU VÀ ĐỒNG BỘ MỨC ĐỘ / THỜI LƯỢNG._
- `fix_vai(muc, vai)`
- `update_phan_dang_ch5()`
- `update_de_thi()`
- `update_cache_json()`
- `main()`

### `scripts/upload_ck1_lop8_lop5.py`
_Đồng bộ toàn bộ Đề ôn tập & Đề kiểm tra Cuối Kì 1 Lớp 8 và Lớp 5 lên Google Drive._
- `sync_collection(title, dst_root, mapping)`
- `get_drive_link(path)`
- `main()`

### `scripts/upload_ck1_to_drive.py`
_Đồng bộ toàn bộ Đề ôn tập & Đề kiểm tra Cuối Kì 1 lên Google Drive._
- `main()`

### `scripts/workflow_boc_vao_10.py`
_Workflow script cho tool `run_workflow`: chia cụm subagent đọc ẢNH trang đề Vào 10 Hà Nội song song,_
- _(không có symbol công khai)_
