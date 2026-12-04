# Luật phiếu HÌNH

Chỉ đọc khi soạn phiếu hình. Chép nguyên văn từ AGENTS.md ngày 30/11/2026.

> **01/12/2026 — mọi phiếu hình mới (mọi tầng) theo [luat-dung-phieu.md](luat-dung-phieu.md)** (hết NB → hết TH → VD,
> **một bài một mức**, TH/VD chỉ đề). Với phiếu đó, các mục dưới đây **KHÔNG còn áp**: "dồn về trắc nghiệm /
> điền khuyết" (27/07) cho bài tập; luật 5 "Chặng 3 bắt buộc điền khuyết"; 5g (ô trống trong bài tập);
> 5i phần (3) sơ đồ ngược trong bài HS và "không bắt buộc NB tách TH"; mục 2 "dễ → khó trong mạch, nhịp
> nhớ → ví dụ → khung bài giải" (thay bằng thứ tự trên cả phiếu); mục 6 `dang_id: "TH2+VD1"` (tách thành
> bài riêng); "MỌI dạng TH phải có ví dụ" (ví dụ ưu tiên VD, TH tuỳ bài). Điền khuyết, khung bài giải,
> sơ đồ ngược chỉ còn ở Ví dụ. Luật vẽ hình, hình nền, mỗi bài một hình, nhịp lời giải, suy luận từ giả
> thiết vẫn giữ.

## Ra đề, bố cục, vẽ hình

**THẦY CHỐT 01/12/2026 (phiếu D ch.IX 9C) — ĐÈ các luật khung vẽ bên dưới cho phiếu mới:** *"HS vẽ hình vào vở nhé, những cái nào có hình hay nhắc lại kiến thức thì cần có hình, hình cần to hơn nhé, vs cả … căn chỉnh nó k cân đối gì cả???"*
- Bật `ve_vao_vo: true` ở phiếu: KHÔNG in khung vẽ `\drawbox` (bài vẫn giữ `draw: true` để cộng phút vẽ và qua cổng LT2/BTVN).
- Bật `hinh_to: true`: hình dưới đề 0,55 bề ngang (trần 6 cm), thẻ lý thuyết và hộp mở đầu trần 4,6 cm.
- Câu nêu cấu hình có sẵn (kiểm tra bài cũ, câu NB đọc hình, tính góc trên hình) và hộp nhắc lại kiến thức PHẢI có hình. Bài chứng minh HS tự vẽ vào vở thì không in hình.
- Soi ảnh PDF: không trang nào trống quá ~5 cm trừ trang cuối; hộp cao không ngắt được thì thu hình/bỏ chữ lặp trong hình. Mẫu: phiếu 4 ch.IX 9C + `scripts/sua_0112_phieu_4_ch9_9c.py`; đo trang `scripts/do_trang_phieu.py`.

**PHIẾU HÌNH — vẽ SẴN hình, dồn về trắc nghiệm / điền khuyết (Thầy chốt 2026-07-27):** _"1,5 tiếng chỉ chữa được 1–2 bài hình hẳn hoi thôi, còn lại hãy vẽ luôn hình và dồn theo dạng trắc nghiệm hoặc tự luận điền khuyết để hs có mẫu trình bày"_. Bản mẫu cách ra đề = **`inputs/seeds/lop-7/hinh-hoc/chuong-03-.../phieu-a-goc-o-vi-tri-dac-biet.json`** (Thầy đã duyệt): (1) trắc nghiệm A/B/C/D, đề trong `minipage 0.44` bên trái $+$ TikZ trong `minipage 0.36` bên phải kèm nhãn "Hình N"; (2) bài **điền chỗ chấm** nhiều ý a)–f) làm mẫu trình bày; (3) vài bài **"vẽ hình theo yêu cầu"**. *(Bản mẫu cũ kèm `writelines` sau mỗi bài — luật mới: KHÔNG chừa dòng kẻ, xem mục "KHÔNG CHỪA DÒNG KẺ" dưới.)*
- **Bố cục bài có hình — chữ CHẠY QUANH HÌNH (Thầy chốt 2026-07-27):** đặt cờ **`[[wrap]]`** ở đầu `statement` ⇒ `_blocks.j2` phát `\leavevmode\hangafter=-5\hangindent=-0.38\linewidth` TRƯỚC nhãn "Bài N. ★" (đặt sau nhãn thì TeX đã mở đoạn văn và xoá tham số — vô tác dụng). Hộp hình treo góc phải bằng `\makebox[0pt][l]{\hspace{0.66\linewidth}\smash{\vtop{\hbox{…}}}}` — **KHÔNG dùng `\parbox`/`minipage` cho hộp hình** vì chúng kết đoạn bên trong, xoá luôn `\hangindent` làm chữ hết chảy quanh hình.
- Cờ **`figure_given`** (`ProblemBlock`) / **`hinh_san`** (`SpecRow`): câu **NB** trên hình vẽ sẵn tính **`quick_minutes` $=$ 1′/câu** (Thầy chốt: _"với mức độ này thì hs vẫn dùng 1p thôi"_), câu **TH/VD** điền khuyết chỉ giảm **nửa rate** (vẫn phải tính toán). Ngược với `draw`/`ve_hinh` ($+5$′). Nhờ đó một buổi hình 90′ chứa **~29 câu** thay vì 13.
- Dạy TSLG phải bắt đầu từ **nhận diện cạnh đối / cạnh kề theo từng góc** (HS mới chỉ biết cạnh huyền) và có **câu hỏi ngược** "cạnh $AB$ là cạnh đối của góc nào?".
- **MỌI dạng TH và VD phải có ví dụ GV làm mẫu** (Thầy: _"TH, vận dụng GV không hướng dẫn thì HS làm thế nào được?"_); **bài hình hẳn hoi chỉ làm TẠI LỚP**, không giao BTVN. Quỹ hình lớp 9: giảng 25′ $+$ luyện 55′ $+$ giải lao 10′ $=$ 90′, BTVN 40′ (soạn dày hơn quỹ để HS đủ lượng mà nhớ).
**QUY CHUẨN VẼ HÌNH TIKZ & BÀI TẬP ĐIỀN KHUYẾT (Thầy chốt 09/09/2026):**
1. **Vị trí nhãn tâm $O$ tại giao điểm 2 đường chéo:** Tuyệt đối **CẤM đặt `below right`** nếu có đường chéo chạy từ trên-trái xuống dưới-phải (đường chéo sẽ chèn xuyên qua chữ $O$). Bắt buộc đặt `node[below=3pt]{$O$}` hoặc `node[left=3pt]{$O$}` vào vùng tam giác trống giữa các đường chéo.
2. **Ký hiệu góc vuông tại giao điểm đường chéo nghiêng $45^\circ$:** Tuyệt đối **CẤM dùng `-|`** (vẽ ngang/dọc làm góc vuông bị xoay lệch thành hình mũi tên). Bắt buộc dùng tọa độ xoay $45^\circ$ ôm theo hai đường chéo: `\draw[ink] (x0-d, y0+d) -- (x0, y0+2d) -- (x0+d, y0+d);`.
3. **Tọa độ hình học phải khớp giải tích chính xác:** Nếu điểm $D$ thuộc cạnh huyền $BC$ của tam giác vuông $ABC$, tọa độ $D$ phải thỏa mãn phương trình đường thẳng $BC$, tuyệt đối không vẽ ước lượng làm đường thẳng không chạm đỉnh ("k chạm đỉnh $D$").
4. **Không vẽ ký hiệu góc vuông bị đường khác cắt qua:** Không vẽ ô vuông góc vuông tại đỉnh xuất phát của đường chéo hoặc đoạn thẳng phân giác (bị đường nối cắt đôi trông lem nhem).
5. **LUẬT CỨNG BÀI CHỨNG MINH & TỰ VẼ HÌNH (Luyện tập 2 & BTVN — Thầy chốt 04/11/2026):**
   - **Chặng 3 (Luyện tập 1):** BẮT BUỘC có bài tập điền khuyết (`[[blank:...]]`) trên hình in sẵn cho các câu lập luận chứng minh hình học để HS nắm cấu trúc, từ khóa trọng tâm, mẫu trình bày và các bước suy luận trước khi tự làm bài tự luận độc lập.
   - **LUẬT CỨNG LUYỆN TẬP 2 & BTVN TỰ LUẬN (CHỈ CÓ ĐỀ & BẮT BUỘC TỰ VẼ HÌNH):**
     * **Chỉ có đề:** Tuyệt đối KHÔNG có khung điền khuyết (`[[blank:...]]`)! HS bắt buộc phải tự trình bày lời giải trọn vẹn từng bước như đi thi. Ở BTVN, HS phải tự đọc lại bài học trên lớp để làm độc lập. Lời giải mẫu chuẩn được lưu ở `answer` (dành cho Sổ tay GV và chấm tự động).
     * **Bắt buộc tự vẽ hình & Khung vẽ hình chuẩn 5.0 cm:** Các bài chứng minh hình học ở Luyện tập 2 và BTVN tự luận bắt buộc phải bật **`draw: true`** (tự động cộng $+5$′ vào quỹ giờ). Khung vẽ hình chuẩn cao **5.0 cm** (`\drawbox[5.0]`, không dùng 3.5 cm quá bé cho compa và thước kẻ). Với các bài hình đường tròn thi vào 10, in sẵn đường tròn nền $(O)$ và tâm $O$ cố định vùng vẽ (`\drawbox[5.0]{...}` với nhãn *"Vẽ tiếp vào hình trong khung này"*), tuyệt đối KHÔNG in sẵn hình vẽ hoàn chỉnh cho HS nhìn chép! Hình vẽ chuẩn chỉ in ở Sổ tay GV.
     * **Tiêu chuẩn kích thước hình nền cố định ($R = 1.5$ cm, độ rộng $0.5\linewidth$ — Thầy chốt 04/11/2026):** Với các bài HS phải vẽ hình (Ví dụ mẫu vẽ cùng GV, bài điền khuyết Luyện tập 1 / BTVN vẽ tiếp vào hình nền `b.figure.tikz_gv`, và hình nền trong khung `\drawbox[5.0]`), đường tròn nền cố định chuẩn có bán kính **$R = 1.5$ cm** (đường kính $3.0$ cm), khi xếp dưới đề dùng tỉ lệ chuẩn **`[5cm]{0.5}`** để mở rộng thoáng đạt, đủ chỗ cho HS dùng thước/compa vẽ tiếp tuyến, dây cung, góc vuông. Với bài KHÔNG phải vẽ hình (trắc nghiệm nhận biết, hình thực tế...), giữ kích thước gọn (`0.44\linewidth` hoặc cột phải) để tiết kiệm giấy.
     * Cổng `dan_dat_gate.check_luyen_tap_2_va_btvn_chung_minh` tự động CHẶN nếu Luyện tập 2 hoặc bài chứng minh BTVN có điền khuyết hoặc thiếu `draw: true`.
   - **TIÊU ĐỀ NGUỒN ĐỀ THI:** Tiêu đề trước bài Luyện tập 2 phải ghi rõ nguồn đề thi thật (ví dụ: `Đề thi Học kì I — THCS Ái Mộ (Long Biên)`), BỎ HOÀN TOÀN cụm từ nội bộ `— đích của buổi học`.
6. **QUY TRÌNH XỬ LÝ SLIDE TRÌNH CHIẾU & CHUẨN FOOTER (Thầy chốt 09/09/2026):**
   - **Triết lý:** Slide Beamer (16:9) là công cụ để Thầy tương tác và viết bảng, không phải sách giải. Tuyệt đối không chiếu sẵn lời giải làm lộ đáp án và làm học sinh mất tập trung.
   - **Ví dụ mẫu:** Tự động cắt bỏ phần Lời giải (`strip_example_solution`), chỉ chiếu đề bài + hình vẽ TikZ. Nếu cần tùy biến, khai `text_slide` trong `NotedBlock`.
   - **Bài tập điền khuyết dài:** Bản in Handout HS và Guide GV giữ 100% khung điền khuyết `[[blank:...]]`. Trên Slide, khai `statement_slide` trong `ProblemBlock` để rút gọn thành câu hỏi toán học thuần túy (Cho... Chứng minh a... b...) kèm hình vẽ TikZ.
   - **Footer Slide chuẩn:** Dùng logo compact `logo_mathtech_compact.png` (không dùng `Logo4.png` dài gây overfull làm dính chữ "MathTechSlide N"), có đường kẻ ngang mảnh `\color{rule}\rule` phía trên, căn trái logo + tên bài + tác giả, căn phải `Slide \insertframenumber`.

## Dẫn dắt, đề không trùng, hình nền, sơ đồ ngược

**DẪN DẮT PHIẾU (Thầy 04/11/2026, phiếu 2 ch.V 9C):** *"sao các câu sắp xếp lộn xộn và không nhất quán thế? bài ở dưới
lại dùng hình ở trên là sao? chọn được bài có hình tương tự không được hả? … tạo thêm thành cổng … dẫn dắt từ dễ đến khó …
HS lớp C không kịp học, tôi không kịp dạy"*. Cổng [src/validators/dan_dat_gate.py](../src/validators/dan_dat_gate.py) — **CHẶN**
phiếu có đoạn "Đích của buổi học" (khuôn thang dẫn dắt), phiếu cũ chỉ cảnh báo:
1. **Mỗi bài một hình riêng** — cấm "dùng Hình 5 ở Bài 5", "tiếp tục với Hình…", "tự trình bày lại Bài 4", trỏ hình bài khác
   (`check_muon_hinh`). Muốn luyện lại cùng khuôn thì bốc **bài KHÁC có hình tương tự** trong tab phân dạng (đề cuối kì
   cùng khuôn rất nhiều: Lý Sơn / Cụm 14 / Tân Triều / Ái Mộ đều "tiếp tuyến tại A và C cắt nhau").
2. **Dễ → khó** (`check_de_den_kho`): trong một chặng (và trong BTVN) mức không tụt; trong một mạch hình thức đi
   chọn (trắc nghiệm, Đ/S) → điền khuyết → tự trình bày. Mỗi mạch cùng một nhịp: nhớ → ví dụ → khung bài giải.
3. **Khuôn bốn điểm duy nhất** (`check_khuon_bon_diem`): △ABC vuông tại A ⇒ A, B, C cùng thuộc đường tròn đường kính BC —
   cấm "Gọi … trung điểm", "nửa cạnh huyền", "cách đều" (trừ ví dụ nền có "Ghi nhớ").
4. **Điền khuyết bài chứng minh = khung bài giải đi thi** (`check_khung_bai_giai`, cả BTVN): có "hoàn thành bài giải",
   ≥ 3 dòng, dòng "Vậy …" riêng, **mỗi dòng tối đa một ⇒**.
5. Không đặt tiêu đề ngay trước bài BTVN đầu (`check_tieu_de_truoc_btvn`); "Đích của buổi học" phải trỏ đúng bài cuối LT2.
5b. **Đề ghi ĐẦY ĐỦ, không xưng hô** (Thầy 04/11/2026): cấm đề cụt "làm tiếp ý b của Bài 7" (ghi lại đủ giả thiết) và lời dặn "em…", "hôm nay", "ở lớp" trong đề (`check_loi_xung_ho`).
5c. **Hình nền + HS vẽ tiếp** (Thầy 04/11/2026): hình in cho HS chỉ là nền (tam giác, đường tròn, điểm ngoài đường tròn); `figure.tikz` = hình nền (giữ khung toạ độ hình đầy đủ để có chỗ vẽ), `figure.tikz_gv` = hình đầy đủ chỉ in ở Sổ tay GV; bài khai `ve_tiep` = 2–4 (phút, tuỳ số yếu tố phải vẽ), dòng thuyết minh khai `ve_tiep: {đoạn: phút}`.
5d. **Ví dụ: HS vẽ cùng GV** (Thầy 04/11/2026): ví dụ có `figure.tikz_gv` thì phiếu HS in hình NỀN TO (`\figbelow[5cm]{0.5}`), Sổ tay GV in hình đầy đủ; câu đề thêm "Vẽ tiếp vào Hình N các yếu tố còn thiếu theo đề."; phút vẽ cùng khai ở dòng thuyết minh `ve_tiep: {vidu: 2–3}`. Hộp ví dụ không cắt trang được — hình to dễ đẩy hộp sang trang sau, soi ảnh PDF sau khi build.
5e. **LUẬT CỨNG: KHÔNG TRÙNG ĐỀ TRONG MỘT PHIẾU** (Thầy 04/11/2026, phiếu 3 ch.V 9C: *"Thêm luật cứng không được trùng"*): mỗi bài và ví dụ bốc một đề gốc khác; câu khung bài giải không chép đề đích hay đề bài khác rồi đổi lời dẫn, đổi tên điểm (`check_khong_trung_de`, chặn phiếu khuôn mới). Luyện cùng khuôn thì bốc ĐỀ KHÁC trong tab Phân dạng. Luật này đè lên cách làm cũ "NB làm trên hình đề đích" và "đề đích chia ý trên lớp, về nhà".
5f. **Hình nền đúng thứ tự vẽ** (Thầy 04/11/2026: *"sao tự dưng HS lại có điểm C rồi? vẽ phải theo thứ tự chứ nhỉ???"*): hình nền chỉ in yếu tố đề cho TRƯỚC bước dựng đầu tiên (Kẻ, Vẽ, Lấy, Gọi, Từ…), không in tiếp tuyến, không nối đoạn đề chưa nhắc (`check_hinh_nen_thu_tu` soi nhãn điểm; đoạn thẳng thừa phải tự soi mắt).
5g. **Ô trống đúng chỗ, đủ dày** (Thầy 04/11/2026: *"điền khuyết của bạn hơi random, và cũng ít phải điền quá"*): ô rơi vào **từ khoá cần nhớ** (tiếp tuyến, cắt nhau, bán kính, đường trung trực, trung tuyến, vuông góc) hoặc **chỗ phải suy ra** (đỉnh góc vuông, đường kính nào). Không khoét ô mà đáp án đã nằm trong đề ý đó hoặc dòng dưới. Ít nhất 6 ô cho 10 dòng (`check_mat_do_o_trong` cảnh báo; chỗ khoét đúng hay sai vẫn phải đọc).
5h. **Góc vuông từ đường kính** (Thầy hỏi bằng chứng 04/11/2026, đã tra ảnh): *SGK Toán 8 KNTT tập 1, Bài 13, tr.66, Nhận xét: "Nếu tam giác có một đường trung tuyến bằng nửa cạnh tương ứng thì tam giác đó là tam giác vuông."* Lời giải viết đủ: `CO là trung tuyến của △BCD` → `OC = OB = OD ⇒ CO = BD/2` → `△BCD vuông tại C`. Không dùng "nội tiếp", "góc nội tiếp chắn nửa đường tròn" trước khi học chương IX.
5i. **Sơ đồ ngược cho phiếu chứng minh** (Thầy 05/11/2026, bản mẫu phiếu 2 ch.V 9C): khai `so_do_nguoc` (mã TikZ) ở ba chỗ. (1) Thẻ Dạng: sơ đồ ngay dưới các bước phương pháp. (2) Ví dụ: sơ đồ trước Lời giải; ô `[[fill:]]` trong sơ đồ trùng ô của lời giải, in đủ là lộ đáp án. (3) Bài HS trình bày vào vở (Luyện tập 1, BTVN): đề, hình, sơ đồ đầy đủ, không khung điền khuyết; `answer` là lời giải đủ; BTVN vẫn `draw: true`. Ô trên cùng là điều cần chứng minh, mũi tên từ ô dưới lên ô trên, ô xám là điều có ngay từ giả thiết, tên điểm đúng theo hình. **Sơ đồ là giàn giáo điền khuyết, bài vẫn là câu TH vì HS còn phải đọc sơ đồ** (`level: 2`, thẻ `[TH]`, sơ đồ thay `hints`); phiếu lớp C có bài theo sơ đồ thì không bắt buộc câu `NB tách TH`. **Phút tính bằng công thức, không theo cảm nhận:** `scripts/phut_so_do.py <phiếu> --ghi` lấy mô hình `phut_chuan_bc`, bỏ phần nghĩ, thêm phần đọc sơ đồ, ghi `phut_so_do` vào bài; dòng thuyết minh khai `phut_so_do: {đoạn: phút}`. Vẽ hình cộng riêng (`ve_tiep`, `draw`).
5j. **Bốc câu phải rõ ý** (Thầy 05/11/2026: *"k thấy bạn ghi là câu a hay b hay cả hai"*): `source_refs` của bài nhiều ý ghi hậu tố `.a`, `.b`; `make ppd-de-xuat` in `(ý a)`, không ghi thì in `(cả bài)`. Sửa thuyết minh xong phải ghi lại cột `Đề xuất thuyết minh` trên tab.
6. **Giờ thực**: câu NB trong khung bài giải tính **`khung_minutes` = 3′/thẻ** (tier_spec), không phải 1′ như trắc nghiệm;
   dòng thuyết minh khai `khung: true`. Bài đề thi nhiều ý khác mức khai `dang_id: "TH2+VD1"`. Với lớp C **đừng nhồi bài
   để lấp quỹ 55′** khi giờ thực đã đầy — ghi kịch bản phút thực vào `thoiluong` của thuyết minh.

## Tần suất dạng và định mức lớp C

**BƯỚC 2a — TẦN SUẤT DẠNG Ý TRONG ĐỀ THẬT (Thầy 04/11/2026):** *"Ví dụ 2 và bài 7 có phải là những bài hay thi … theo
thống kê thì nó ít thi á? … thêm 1 bước thống kê tỉ lệ các câu VD vào tab phân dạng và ưu tiên bốc các bài đó"*. Trước
khi chấm T1–T8 chạy `python scripts/thong_ke_dang_vd.py <lớp> <môn> <chương> --json …` (luật dạng ý ở khoá `dang_y`,
kỹ thuật gắn tay ở `ky_thuat` trong `config/khung-phan-dang/…`); kết quả lên tab "Thống kê dạng <chương>" + 3 cột tra
cứu ở tab Phân dạng. **Đích/VD của phiếu lấy dạng ≥ 30% đề của kỳ thi; dạng < 20% không làm đích;** T7 = 2/1/0 theo
≥30% / 10–30% / <10%. Ch.V Kì I (66 đề): bốn điểm 68%, đẳng thức tích 59%, vuông góc/trung trực 39%, **tiếp tuyến 18%**.

**LỚP C: CÂU VD ƯU TIÊN HAI DẠNG TỈ LỆ CAO NHẤT, NHƯNG VẪN DẠY ĐỦ KIẾN THỨC SGK (Thầy 05/11/2026):** *"Chỉ lấy tỉ lệ cao nhất và cao nhì thôi nhé, HS C k có nhiều thời gian học VD lắm"*, phạm vi *"tất cả Kì 1"*; rồi *"tôi vẫn cần dạy kiến thức cần thiết trong SGK nhé, nên tạm thời cứ để đó"*. Luật chỉ dùng để chọn câu VD, không dùng để cắt kiến thức SGK hay bỏ buổi; khung chương hiện có giữ nguyên, chưa dựng lại phiếu nào vì luật này. Thống kê dạng thì tách theo kỹ thuật: nhãn gộp "Tích 59%" che mất việc khuôn đề Tạ Quang Bửu chỉ 6%.

**ĐỊNH MỨC LỚP 9 HÌNH TẦNG C (Thầy duyệt 04/11/2026):** HS C chậm ~1,5× HS B (mô hình `config/phut_thuc.json` + `scripts/phut_chuan_bc.py`, đối chiếu giờ phòng thi CK1). `tier_spec` tầng C khai `rates_override` riêng: ví dụ 1,5/7/10, trên lớp 2,5/10/16, BTVN 2,2/8,7/14, NB trên hình sẵn 2,5′ (khoá `_quick_minutes` trong rate). Tab Phân dạng có cột phút HS B/C. **Hệ quả: mọi thuyết minh hình 9C cũ (ch. IV, V, IX, X) vượt quỹ buổi** — dựng phiếu mới phải cân theo định mức này.

## Lời giải, bố cục, suy luận từ giả thiết

**BẢN MẪU CHUẨN = `inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/phieu-1-do-dai-cung-dien-tich-quat-vanh-khuyen.json`**
(phiếu 1 chương V 9C bản 2, Thầy đã duyệt; bản mẫu cũ 24/09/2026 là phiếu 1 của bản 1 — bản 1 đã xoá khỏi repo 03/11/2026, xem git lịch sử nếu cần). Soạn phiếu mới thì MỞ FILE ĐÓ RA XEM
trước, đừng chép phiếu cũ. Bảy luật dưới đây rút từ chính lần dựng lại đó (luật 8–9 thêm 24/09); bốn luật đầu
đã thành cổng `trinh_bay_gate` (chạy trong `validate`), ba luật sau người phải tự giữ.

1. **NHỊP LỜI GIẢI = ĐI THI.** Nêu **cấu hình** (mệnh đề cụt) → `\Rightarrow` → **chuỗi
   đẳng thức** → **dừng**. Thầy đưa mẫu: *"chỉ cần xét tam giác vuông ABC, trung tuyến AM
   / Suy ra AM = 1/2 BC = MB = MC / Đó thế thôi."*
   ✅ `Xét $\triangle ABC$ vuông tại $A$, trung tuyến $AO$.[[br]]$\Rightarrow AO = \dfrac{BC}{2} = OB = OC$.`
   ❌ "Vì △ABC vuông tại A nên AO là đường trung tuyến ứng với cạnh huyền, suy ra… Do đó…
   Mặt khác… Vậy…" — cấm `Do đó`, `Mặt khác`, `Như vậy`, cấm giải thích định nghĩa
   ("cạnh huyền là cạnh đối diện góc vuông"). Nhưng **đừng nhảy cóc căn cứ**: mỗi bước
   suy luận vẫn phải có lý do NGẮN đi kèm. Chuẩn đối chiếu = **barem đề thi thật** ở
   `inputs/refs/de-thi/lop-9/exams/*.json` (trường `dap_an`), đừng tự nghĩ ra độ dài.
2. **KHUNG ĐIỀN KHUYẾT PHẢI CÙNG NHỊP VỚI VÍ DỤ MẪU**, và **ô trống phải bắt ÁP DỤNG
   CÔNG THỨC, không phải bấm máy.** Thầy: *"HS gần như chỉ bấm máy tính, kp áp dụng công
   thức hay điền cạnh… bạn làm điền khuyết như thế này k nhất quán với cách trình bày mẫu
   của ví dụ hay như HS đi thi!"*
   ❌ `BC^2 = AB^2 + AC^2 = 6^2 + 8^2 = ……` rồi tách riêng ý `Suy ra BC = …… cm`
   ✅ `BC^2 = …… = …… \Rightarrow BC = …… cm` — HS tự viết $AB^2+AC^2$.
   Chuỗi tính bán kính phải ĐỦ: gọi trung điểm → xét tam giác vuông, trung tuyến nào →
   các điểm cùng thuộc đường tròn → mới suy ra $R$.
3. **`answer` và `solution` KHÔNG được cùng nội dung** — Sổ tay GV sẽ in lời giải HAI LẦN.
   Bài chỉ cần một. (`answer` = đáp án gọn một dòng; `solution` = lời giải đầy đủ.)
4. **PHIẾU HÌNH HỌC: chặng Kiến thức cần nhớ PHẢI CÓ HÌNH** — mỗi mục lý thuyết kèm một
   hình, chèn bằng block `figure` đặt ngay sau mục. Caption viết MÔ TẢ, KHÔNG đánh số
   "Hình N" (dãy số đó dành cho bài tập).
5. **KHÔNG CHỪA DÒNG KẺ** — HS trình bày vào VỞ. Bỏ hết `writelines` (kể cả `count: 0`,
   nó vẫn sinh `\vspace{5mm}`); chỉ giữ `variant: "draw"` là khung HS tự vẽ hình.
6. **THỨ TỰ CỐ ĐỊNH: đề bài → HÌNH → phương án / ý điền khuyết.** Khai `options` và
   `figure` thành TRƯỜNG, đừng gõ `\parbox`/`\makebox` vào `statement`.
7. **GIỮ NGUYÊN DIỆN MẠO** (Thầy bác ba lần khi tôi tự lột): khung viền trang, watermark,
   hộp tiêu đề, thanh hành trình, hộp chặng có huy hiệu màu, **hộp ví dụ đóng khung**,
   chân trang đỏ, chữ nền 12pt. *"màu thì vẫn cần để"*. Muốn đổi diện mạo thì HỎI TRƯỚC;
   chê bố cục thì sửa CÁCH TỔ CHỨC NỘI DUNG, đừng đụng khung.

8. **MỖI DẤU ⇒ PHẢI TRUY NGƯỢC ĐƯỢC VỀ GIẢ THIẾT HOẶC ĐỊNH LÍ SGK KNTT** (Thầy bác phiếu 2
   ch.V 9C hai lần ngày 24/09/2026: *"Có những cái k từ giả thiết mà bạn vẫn suy được ra"*,
   rồi *"Vuông góc đâu có suy ra được luôn H là trung điểm đâu?"*). Hai họ lỗi:
   - **Dùng điều ĐỀ KHÔNG CHO** vì nhìn hình thấy hiển nhiên ("D là điểm thấp nhất ⇒ O, H, D
     thẳng hàng"; "K là trung điểm ⇒ xét △OMK vuông tại K"). Thiếu dữ kiện thì **sửa ĐỀ**
     ("bán kính OD ⊥ AB tại H", "kẻ OK ⊥ MN tại K"), đừng lách trong lời giải; điều đọc từ
     hình (thứ tự điểm) thì ghi "(Hình N)".
   - **Dùng định lí sách CŨ mà KNTT không có.** KNTT 9 Bài 14 chỉ có "đường kính là dây lớn
     nhất" — KHÔNG có "đường kính ⊥ dây ⇒ qua trung điểm", KHÔNG có "dây bằng nhau ⇔ cách đều
     tâm". Mỗi lần dùng phải viết: `OA = OB = R ⇒ △OAB cân tại O; OH ⊥ AB ⇒ OH là đường cao
     đồng thời là trung tuyến ⇒ H là trung điểm AB` (chiều ngược: trung tuyến đồng thời là
     đường cao). "Cách đều tâm" chỉ là hệ quả của OH² = R² − AH². Nghi ngờ định lí nào thì
     **tra ảnh SGK** `inputs/refs/sgk/lop-9/` trước khi dùng.
     Đã tra sẵn (tập 1, tr. 87–107): Bài 16 có vị trí theo $d$–$R$, "tiếp tuyến ⊥ bán kính tại
     tiếp điểm", Định lí 1 (dấu hiệu tiếp tuyến), Định lí 2 (hai tiếp tuyến cắt nhau); Bài 17
     có bảng vị trí hai đường tròn và "tiếp điểm nằm trên đường nối tâm" — KHÔNG có "đường nối
     tâm là trung trực của dây chung". **Hệ thức lượng** ($AB^2 = AH \cdot AO$,
     $BH = \frac{AB \cdot OB}{AO}$) KNTT không cho dùng thẳng: chứng minh bằng tam giác đồng dạng
     (lớp 8), tính đường cao qua hai lần diện tích. Căn cứ lớp dưới dùng được: tính chất
     đường trung trực (lớp 7), trung tuyến ứng cạnh huyền, Pythagore đảo, tam giác đồng dạng.
   Cổng `check_trinh_bay` (f) cảnh báo hai mẫu định lí trên; lỗi "dùng điều đề không cho"
   thì cổng KHÔNG bắt được — phải đọc lại từng lời giải trước khi trình.
10. **ĐỔI CÁCH DẠY THÌ SỬA THUYẾT MINH TRƯỚC, RỒI MỚI DỰNG PHIẾU** (Thầy hỏi 24/09/2026:
    *"bạn cập nhật file thuyết minh rồi mới cập nhật về các file khác á chứ?"*). Lần đó tôi làm
    ngược: dựng lại 7 phiếu theo luật 8 rồi chỉ vá số câu trong `thuyet-minh.json` ⇒ mục
    `lythuyet` vẫn ghi định lí Thầy vừa bác, `vidu` còn liệt kê ví dụ đã bỏ, và bản đó đã lên
    Drive. Thứ tự đúng: sửa `lythuyet` · `vidu` · `dang_vd` · `kienthuc_nb` · `kien_thuc_nen` ·
    `loisai` · câu chữ `rows[].dang` → `make thuyetminh` → dựng phiếu bám theo → đẩy Drive.
    Trước khi đẩy, `pdftotext` bản thuyết minh và grep lại đúng những cụm vừa bị bác.
9. **ĐỀ NGẮN DÍNH CỨNG VỚI HÌNH.** Template tự dùng `\figbelowkeep` (`\nobreak`) cho đề
   < 200 ký tự để đề không nằm cuối trang còn hình trôi sang trang sau; đề dài vẫn
   `\figbelow` phạt mềm. Test `test_de_ngan_dinh_cung_voi_hinh_de_dai_phat_mem`.

**Ba bẫy kỹ thuật đã làm gãy build trong phiên đó** (cổng gác `\par`, hai cái sau tự nhớ):
(a) lệnh LaTeX trần dính chữ Việt — `\parĐáp`, `\bfseriesBán` ⇒ luôn viết `\par{}`,
`\bfseries{}`; lệnh kết bằng `}` như `\color{brand}` thì an toàn.
(b) ô `[[fill:…]]` nằm TRONG `$…$` thì đáp án **không được bọc `$`** (math lồng math).
(c) **sửa đề thì phải sửa cả nhãn số trên hình**, và nhãn hình không được chồng nhau —
tâm $O$ nằm ngay trên đoạn ghi số thì đừng đặt cả hai nhãn cùng `below`.

**Căn trang trong form hộp thì QUÉT LƯỚI, đừng vặn tay.** Hộp callout là `tcolorbox` lồng
trong hộp chặng nên mất `breakable` ⇒ mỗi hộp là một khối cứng, việc lấp trang **nhạy và
hỗn loạn** (đổi lề trong hộp 2pt là lật một trang). Cách làm: đo bằng raster (`pdftoppm
-gray` + parse PGM P5), lấy TỔNG ĐÁY TRỐNG làm hàm mục tiêu, quét lưới rồi chọn điểm
GIỮA vùng ổn định. `\stageneedspace` ĂN THEO KHUNG — đổi cỡ chữ / bỏ dòng kẻ / thu sơ đồ
là phải dò lại. ⚠️ Đừng dùng `print_gate` để dò: luật "tiêu đề mồ côi" đếm ký tự dưới đầu
mục nên chặng có DÒNG PHỤ ĐỀ thì cổng im dù sơ đồ đã rớt trang — phải tra xem chữ CỦA
SƠ ĐỒ có cùng trang với tiêu đề không.
