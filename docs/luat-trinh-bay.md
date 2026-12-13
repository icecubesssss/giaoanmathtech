# Luật trình bày và hệ thống (mọi phiếu)

> **30/11/2026:** **mọi phiếu mới (mọi lớp, mọi tầng A/B/C/X, đại số và hình — Thầy mở rộng 01/12/2026)** theo [luat-dung-phieu.md](luat-dung-phieu.md); mục "giảm dần gợi ý", gợi ý bắt buộc ở câu Thông hiểu và giàn giáo NB dưới đây KHÔNG áp cho phạm vi đó.

Chép nguyên văn từ AGENTS.md ngày 30/11/2026.

## Ẩn nguồn, mở màn, lý thuyết, kiểm trước khi giao

**LUẬT CHECKLIST 23/11/2026 — MỞ MÀN, LÝ THUYẾT & ẨN NGUỒN ĐỀ (Thầy chốt 23/11/2026, áp từ chương VI 9C trở đi — [docs/quy-chuan-hoc-lieu.md §16](quy-chuan-hoc-lieu.md)).**
1. **Ẩn nguồn đề thi trên bản HS (BẮT BUỘC):** MỌI trích dẫn nguồn đề (`HK2 THCS…`, `GK2…`, `SGK…`, `tách từ…`) trong đề bài, ví dụ mẫu, lựa chọn, câu Đúng/Sai phải bọc bằng **`[[nguon:...]]`** — renderer tự ẩn trên Phiếu HS / Phiếu BTVN / Slide và chỉ hiện in nghiêng ở **Sổ tay GV**. Không ghi tên trường/đề nguồn trần trong đoạn `"Đích của buổi học"` (`para`) hay tờ đề kiểm tra HS. Cổng `check_an_nguon_hs` **CHẶN** khi `luat_16_11: true` hoặc tờ đề kiểm tra HS (`theme: "de_thi"`).
2. **Quy trình Mở màn (3–5 phút):**
   - Phiếu **đầu chương**: `opener` đặt `"title": "MỞ MÀN THỰC TẾ (3--5 phút)"` — gắn kiến thức cũ để dẫn sang kiến thức mới, KHÔNG đi sâu kiến thức mới.
   - Các phiếu **sau**: `opener` đặt `"title": "KIỂM TRA BÀI CŨ (3--5 phút)"` — 2–3 câu NB nhanh bài trước hoặc chữa nhanh BTVN tiêu biểu.
   - Xem 3 ví dụ demo chuẩn trong [docs/quy-chuan-hoc-lieu.md §16.2](quy-chuan-hoc-lieu.md). Cổng `check_mo_man_23_11` soi tự động.
3. **Lý thuyết trực quan & chuẩn SGK:** đóng khung từng mục bằng `noted` (`variant: "theory"`, có `title`), viết ngắn gọn mỗi ý 1 dòng; **bỏ từ `"biệt thức"`** (`sgk_style_gate` soi tự động); **phiếu Hình học BẮT BUỘC có hình minh họa TikZ/`figure`** trong chặng `concept` (`check_hinh_ly_thuyet_hinh_hoc`).
4. **Giảm dần gợi ý & đề kiểm tra dễ → khó:** giảm dần các bước gợi ý a, b, c về cuối phiếu để HS tự lập luận; đề kiểm tra HS xếp câu hỏi theo chiều tăng độ khó (`NB → TH → VD`, `check_de_thi_de_den_kho`).
5. **Quy trình kiểm chốt trước khi giao (Lần 1 · Người làm tự duyệt):** `validate` 0 lỗi chặn → build PDF → chạy `pdftotext` kiểm tra 0 lộ nguồn trên toàn bộ `*-Phieu-HS.pdf` / `*-Phieu-BTVN.pdf` → `sync-drive` → tích cột **Lần 1** (cols `D–Z`, chỉ tích tiêu chí áp dụng, ghi chú rõ ở cột `Z`) trên Google Sheet checklist trước khi gửi duyệt Lần 2.

## Kiểm tra chương và lỗi trình bày

**LUẬT CỨNG: CUỐI MỖI CHƯƠNG CÓ BÀI KIỂM TRA CHƯƠNG 45 PHÚT (Thầy chốt 26/09/2026).** Góp ý chương V lớp 9C:
*"Thời gian ca này là 45p + 45p kiểm tra"*, rồi Thầy chốt *"thêm luật cứng là sẽ có kiểm tra chương 45 phút cuối
mỗi chương"*. Mọi kế hoạch chương (spec ≥ 3 phiếu) phải có đủ ba thứ, thiếu là **CHẶN** `build-thuyetminh`:
1. **Phiếu cuối khai `kiem_tra_phut: 45`** — cả trong `thuyet-minh.json` (`SpecPhieu`) lẫn phiếu JSON (`LessonPackage`).
   Quỹ ví dụ / luyện tập / giờ trên lớp của buổi đó co theo phần còn lại (`he_so_con_lai`: buổi 90′ − 45′ ⇒ ×0,5),
   BTVN giữ nguyên. Phiếu buổi đó soạn cho **~45′**: ~10 NB + 2 TH + 1 VD điền khuyết (bản mẫu: phiếu 6 ch.V 9C, thư mục `chuong-05-duong-tron-ban-2`).
2. **Khối `thoiluong` ghi rõ** "… 45 phút luyện tập $+$ 45 phút kiểm tra chương" ở dòng buổi cuối.
3. **Đề thật + ma trận**: `de-kiem-tra.json` (DeSpec, `make check-de`/`make de`) cạnh thuyết minh, và thư mục
   `kiem-tra-chuong/` chứa tờ đề HS + ma trận-đáp án GV (`theme: de_thi`) — bản mẫu `lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/`.
   Số liệu đề KHÔNG trùng bài trên lớp; câu hình bám khuôn đề vào 10 (Câu IV.1 đo lường, Câu IV.2 hai tiếp tuyến).
Cổng: `thuyetminh_gate.check_kiem_tra_chuong`. Nợ lúc chốt luật: **17 spec chương khác chưa có bài kiểm tra** (`make audit` mục 3).

**NĂM LỖI TRÌNH BÀY người chấm gạch ở chương V 9C (26/09/2026) — nay có cổng, soạn phiếu mới khỏi phải nhắc:**
1. *"Vẫn còn các chữ NB, TH, VD bên cạnh các bài"* — thẻ `[NB]`/`[TH]`/`[VD]` là dữ liệu cho cổng đếm câu, renderer
   (`_texify`) nay XOÁ khi in. Cứ gắn thẻ trong JSON như cũ.
2. *"Các bài ví dụ phần kết luận chính là phần học sinh cần điền"* — câu "Vậy …" của ví dụ PHẢI có `[[fill:]]`
   (`vi_du_gate.check_vi_du_ket_luan`).
3. *"Phần trên hỏi, phần dưới cho đáp án"* — ô `[[fill:15]]` ở trên mà dòng dưới in trần `25 - 15` là vô nghĩa; khoét
   luôn chỗ dưới (`check_vi_du_lo_dap_an`).
4. *"Tránh để tên điểm bị đường thẳng đè qua"* — `nhan_hinh_gate` đọc TikZ, ước hộp chữ từng nhãn và báo nét cắt qua.
   Nhãn điểm trên đường tròn đặt RA NGOÀI theo bán kính; số mặt đồng hồ dùng `fill=white` vẽ SAU kim. Dựng hình
   mới thì tính toạ độ + đặt nhãn bằng máy — `scripts/tikz_geo.py` (lớp `Fig`, tự kiểm bằng chính cổng này), đừng gõ `above right` bằng mắt.
5. *"Để đủ khoảng … để học sinh điền"* — chỗ điền trong ĐỀ dùng `[[blank:W]]` (1,1 cm ký hiệu · 2,4 cm biểu thức ·
   3,2 cm cụm từ), KHÔNG dùng `\ldots\ldots` (in ra chưa tới 1 cm).
Kèm hai bài học nội dung: **(a)** tính độ dài cung / diện tích quạt thì lời giải chỉ "xác định $R$, $n$ → thay vào
$l = \frac{n}{360}\cdot 2\pi R$"; câu "góc $n^\circ$ chiếm mấy phần" chỉ để GIẢI THÍCH ở lý thuyết. **(b)** Phiếu phải
phủ đủ mục SGK: Bài 13 có *tính đối xứng*, Bài 14 có *góc ở tâm – số đo cung* — tra ảnh SGK trước khi soạn, đừng
chỉ bám thuyết minh cũ. **(c)** BTVN mỗi phiếu có ≥ 1 bài VẬN DỤNG. **(d)** Không để hai bài chỉ khác số (đổi chiều
dữ kiện hoặc bỏ). **(e)** Dạy thử thấy phiếu dài thì cắt câu, chấp nhận cảnh báo "luyện tập 48′ lệch quỹ 55′" —
rate 1′/câu NB hình sẵn đang lạc quan so với lớp thật.
6. *(Thầy nhắc 27/09/2026)* *"Chưa xuống dòng, trình bày không như HS đi thi"* — `trinh_bay_gate.check_nhip_loi_giai`
   soi lời giải ví dụ + đáp án bài TH/VD: **mỗi bước một dòng** (`[[br]]`), câu "Vậy …" **dòng riêng**, tính cạnh bằng
   bình phương phải nêu **"Xét △… vuông tại …, theo định lí Pythagore:"** ngay trước, bỏ nối dài "Do đó / Mặt khác /
   suy ra" (dùng ⇒), luôn có câu kết "Vậy". Dòng khung điền khuyết dài quá bề ngang thì bẻ bằng `[[br]]$\quad$ `.
   Bài khung điền khuyết (đề có `[[blank`) chỉ soi ĐỀ, không soi `answer` (đáp án từng ô). Toàn kho còn **862 cảnh báo
   ở 75 phiếu** (27/09) — chương V 9C đã về 0.

## Phiếu BTVN tách riêng

**PHIẾU BTVN TÁCH RIÊNG (Thầy chốt 04/11/2026):** *"phiếu nào tạo từ giờ cũng sẽ cắt phần BTVN thành phiếu riêng nhé,
gọi là phiếu BTVN luôn"*. Phiếu khai `btvn_phieu_rieng: true` (khung `new-lesson` bật sẵn; cổng `dan_dat_gate.check_phieu_btvn`
chặn phiếu khuôn mới quên bật) ⇒ build ra bản thứ tư `…-Phieu-BTVN.pdf` (hộp tiêu đề PHIẾU BÀI TẬP VỀ NHÀ + bài BTVN,
`components/btvn_rieng.tex.j2`); Phiếu HS KHÔNG còn BTVN; Đáp án GV VẪN giữ BTVN có lời giải; Slide giữ nguyên.
Phiếu cũ không khai ⇒ bản in không đổi.

## Thuyết minh: hai khối bắt buộc; make audit

**HAI KHỐI BẮT BUỘC của phiếu thuyết minh: `kien_thuc_nen` + `thoiluong` (Thầy chốt 19/08/2026).** Thầy hỏi *"sang chat mới soạn lại chương 6 thì có ra đúng output như chương 4, 5 không?"* — trước đó là KHÔNG, vì hai khối này **không cổng nào soi** và khung `new-thuyetminh` cũng không sinh ra ⇒ **70/75 spec lớp 8+9 thiếu**. Nay:
1. **`kien_thuc_nen`** — kiến thức LỚP DƯỚI dùng lại (bản mẫu: chương IV có Pythagore $+$ tam giác đồng dạng; chương V có Pythagore $+$ trung tuyến ứng cạnh huyền $+$ đường trung trực). Spec có dòng mà bỏ trống ⇒ **CHẶN**. `goi_y_kien_thuc_nen()` **tự dò trên chính chữ của spec** và in ra nền đang dùng chùa — chạy `make check-tm SPEC=…` là biết phải thêm gì; thứ vốn là nội dung chính của chương (dò trong `title`) thì không gợi ý.
2. **`thoiluong`** — mỗi buổi mấy ca $+$ dòng TỔNG đối chiếu số tiết SGK. **CẤM giả định "kiểm tra 15′ đầu buổi"** (Thầy bỏ 19/08/2026: mọi buổi là 1 ca ĐỦ GIỜ) và **dòng TỔNG phải khớp phép cộng** — bản chương V cũ ghi 90+55+75×5 $=$ 520′ mà dòng tổng vẫn để 630′.
3. Khung `new-thuyetminh` nay sinh sẵn hai khối kèm TODO, `tests/test_thuyetminh_nen_thoiluong.py` gác 11 test.

**`make audit` — SOI CẢ KHO, chạy trước mỗi lần giao Thầy (Thầy bắt 2026-08-19).** Thầy hỏi *"sao thuyết minh chương V khác chương IV vậy? chưa tuân thủ quy trình hay là quy trình có vấn đề?"* — hoá ra **quy trình có lỗ thật**: `validate` chỉ soi PHIẾU ĐANG SỬA, nên hai loại hỏng dưới đây không ai thấy, và `sync-drive` thì chép mù lên Drive.
1. **BẢN IN LỖI THỜI** — `src/validators/staleness_gate.py` dựng lại `.tex` từ seed bằng template HIỆN TẠI rồi so hash với sidecar `<file>.tex.sha256`. Ba lý do: `noi-dung` (seed/template đã đổi mà chưa build lại → `make rebuild`), `thieu-dau` (build từ thời chưa ghi hash), `mat-nguon` (output mồ côi → `make prune`). **`sync-drive` nay TỪ CHỐI đẩy bản lỗi thời** (`FORCE=1` để vượt). Ca gốc: thuyết minh chương V nằm trên Drive 6 ngày ở bản build 12/08 trong khi renderer sửa 16/08 ⇒ ô "Tên bài"/"Thời lượng" in ra chảy liền một khối thay vì xuống dòng từng gạch đầu dòng.
2. ⚠️ **ĐO BẰNG HASH, KHÔNG ĐO `mtime`** — `git stash`/`checkout` sờ vào file là đổi mtime dù nội dung y nguyên; bản đầu đo mtime báo oan ngay 4 phiếu vừa build xong.
3. **Thêm luật mới vào cổng thì PHẢI quét lại cả kho ngay** (`make audit`), đừng chỉ sửa phiếu đang làm. Luật "ví dụ = bài giải mẫu" thêm ngày 18/08 mà hôm sau vẫn còn **156 cảnh báo ở 38 phiếu** chưa ai đụng; luật giàn giáo NB làm **38/79 phiếu thuyết minh** trượt cổng mà PDF cũ vẫn nằm trên Drive.

## Ví dụ mẫu là bài giải

**VÍ DỤ LÀ BÀI GIẢI MẪU, KHÔNG PHẢI LỜI HƯỚNG DẪN (Thầy chốt 2026-08-18, chấm "Không đạt" cả 4 phiếu chương IV Hình 9C):** _"Phiếu đang cho là ví dụ là cách giải, cách hướng dẫn => Phiếu cần: Ví dụ là bài giải, trình bày chuẩn, làm mẫu"_. Mỗi khối `noted` `variant: "example"` phải viết đúng khuôn HS chép được vào vở:
1. **Đề** (`\textbf{Ví dụ N.} …`) $\to$ **tiêu đề `{\sffamily\bfseries\color{brand}Lời giải}` trên DÒNG RIÊNG** $\to$ **mỗi phép tính một dòng thụt lề** `\hspace*{1.4em}` $\to$ **câu "Vậy …" kèm đơn vị**.
2. **Bỏ lời bình giảng xen giữa bài giải** ("$AC$ là cạnh góc vuông đối với góc $B$, $BC$ là cạnh huyền nên…"). Phần dạy *cách nghĩ* để ở khối Kiến thức cần nhớ hoặc `teacher_note`, không trộn vào lời giải.
3. **Cấm ví dụ trỏ sang ví dụ khác thay cho lời giải** ("vẫn đúng ba bước như Ví dụ 2, chỉ thay bằng cặp tam giác khác") — phải trình bày trọn vẹn từng ý a), b), c).
4. Cổng `check_vi_du_style()` (trong `sgk_style_gate`) gác ba luật trên. **Cổng cũ chỉ soi block `problem`** nên ví dụ trôi tự do suốt nhiều tháng — sửa ví dụ xong nhớ chạy `validate`.
5. **KHÔNG gọi tên cạnh đối / cạnh kề / cạnh huyền trước khi viết tỉ số** (Thầy chốt 2026-08-18): *"trong bài thi chỉ cần xét tam giác vuông là nói được tỉ số lượng giác luôn"*. Viết `Xét tam giác $ABC$ vuông tại $A$, ta có: $AC = BC\cdot\sin B = \ldots$`, KHÔNG viết *"$AC$ là cạnh đối của góc $B$ nên…"*. Cũng không ghi $\dfrac{\text{cạnh đối}}{\text{cạnh huyền}}$ trong một phép TÍNH — cách viết đó chỉ dùng khi nêu định nghĩa. **Luật này áp cho cả LỜI GIẢI từng bài trong Sổ tay GV**, không riêng ví dụ; cổng `check_goi_ten_canh()` gác. Ngoại lệ: câu NB mà chính ĐỀ hỏi *"cạnh đối của góc $B$ là cạnh nào?"* thì đáp án đương nhiên phải gọi tên. Chuẩn để đối chiếu là **đáp án ngân hàng đề** (`inputs/refs/de-thi/`): `$\tan\alpha = \frac{325}{600} \implies \alpha \approx 28^\circ$`.
5. **Bẫy bố cục:** ví dụ CÓ HÌNH nằm trong `minipage` nên KHÔNG cắt trang được; ví dụ dài đứng sau ví dụ ngắn sẽ bỏ trắng nửa trang. Xếp ví dụ NGẮN trước, và trong cột hẹp `0.58` thì tách "suy ra …" ra dòng riêng cho khỏi ngắt dòng xấu.

**VÍ DỤ MẪU NẰM TRONG PHẦN LUYỆN TẬP (SONG SONG VỚI BÀI TẬP) CHO PHIẾU B+C (Thầy chốt 08/09/2026):**
1. **Không dồn các khối Ví dụ mẫu (`variant: "example"`) thành một chuỗi ở Chặng 2 (Kiến thức cần nhớ).** Chặng 2 chỉ giữ lại định nghĩa, công thức cốt lõi, bảng tóm tắt, bẫy điểm (`callouttrap`), đích thi vào 10 (`callouttarget`).
2. **Chuyển các khối Ví dụ mẫu xuống Chặng 3 (`practice1`) hoặc Chặng 4 (`practice2`), đặt ngay trước nhóm bài tập của dạng bài đó.**
3. **Luồng sư phạm song song trên lớp:** GV giảng và phân tích bài giải mẫu trong khung `VÍ DỤ MẪU` $\to$ HS áp dụng làm ngay các bài tập tương tự của dạng đó $\to$ tiếp tục sang dạng bài kế tiếp.

## Bộ đề ôn, ví dụ và gợi ý

**BỘ ĐỀ ÔN TẬP + ĐỀ KIỂM TRA (Thầy chốt 01/10/2026) — quy trình 9 bước ở [docs/quy-trinh-bo-de-on-tap.md](quy-trinh-bo-de-on-tap.md)** (kho đề Hà Nội → OCR → bỏ đề lệch KNTT → thống kê dạng → khung theo đề trường → lời giải đi thi → khung đề tháng → cổng + soát PDF → Drive). Cổng [src/validators/loi_giai_thi_gate.py](../src/validators/loi_giai_thi_gate.py) **CHẶN** mọi tài liệu `theme: de_thi` có: dấu ⇔ trong lời giải (*"HS k được dùng, chỉ đơn giản là xuống dòng"*), hệ thức lượng dùng trực tiếp (*"phải chứng minh tam giác đồng dạng"*), "Vẽ hình đúng" mà không kèm hình. Chép đề từ **ẢNH** đề gốc, không từ ngân hàng `exams/*.json` (còn câu chép sai). Góp ý về chữ thì chỉ sửa chữ — **không đụng template**.

**ĐỀ ÔN PHỦ HẾT DẠNG DỄ (Thầy 12/11/2026):** mỗi đề ôn có đủ dạng dễ (≥50% ý NB/TH) xuất hiện ở ≥30% đề thật; cả bộ ôn có đủ dạng dễ ≥10% (và ≥2 đề). Khung dạng dựng từ đề thật đọc từng ý (Gemini bóc), không dùng danh sách định sẵn + regex. Cổng `scripts/phu_dang_gate.py --khoi N` phải sạch trước khi build bộ đề ôn. Chi tiết: docs/quy-trinh-bo-de-on-tap.md Bước 5.

**LUẬT CỨNG VỀ VÍ DỤ MẪU VÀ GỢI Ý (Thầy chốt 21/09/2026, khi chấm 7 phiếu chương V Hình 9B — _"Lỗi ví dụ giống hệt bài · Lỗi ví dụ không đi cùng bài"_).** Cổng [src/validators/vi_du_gate.py](../src/validators/vi_du_gate.py) gác đủ 6 luật dưới đây, chạy trong `validate` lẫn `make audit` — **soạn phiếu mới là phải theo, khỏi chờ nhắc lại**:
1. **VÍ DỤ KHÔNG ĐƯỢC GIỐNG HỆT BÀI.** Cấm chép đề của bài rồi đổi số/đổi tên điểm. Ví dụ phải **cùng DẠNG nhưng khác CẤU HÌNH**: đổi **chiều dữ kiện** (bài cho $R$ và dây để tìm khoảng cách thì ví dụ cho khoảng cách và dây để tìm $R$), hoặc đổi **bối cảnh** (bài là hồ nước thì ví dụ là mặt bàn), hoặc đổi **thứ phải tìm**. Cổng `check_vi_du_trung_bai` so đề sau khi bỏ số, giống $\ge 75\%$ là trượt.
2. **VÍ DỤ PHẢI ĐI CÙNG BÀI.** Mỗi ví dụ đứng **ngay trước nhóm bài của đúng dạng đó**, không được dồn 2–3 ví dụ thành chuỗi rồi mới tới bài, cũng không để ví dụ ở chặng này mà bài của nó ở chặng khác. Thiếu chỗ thì **chuyển ví dụ sang chặng có bài** (như Ví dụ 4 phiếu 3 & 6 chương V). Cổng `check_vi_du_di_cung_bai`.
3. **VÍ DỤ LÀ BÀI ĐIỀN KHUYẾT** (Thầy chốt 21/09/2026; **cập nhật 12/12/2026** xem [luat-dung-phieu.md §5](luat-dung-phieu.md): trên **Phiếu HS** và **Slide** ẩn phần `Phân tích`/`Lời giải` để GV tự giải trên bảng; **Sổ tay GV** vẫn in đầy đủ bài giải mẫu có đáp án từ `[[fill:đáp án]]`). Vẫn giữ khuôn đề $\to$ "Lời giải" $\to$ từng dòng thụt lề $\to$ "Vậy …" trong JSON nguồn để `Dap-an-GV.pdf` có lời giải chuẩn và qua cổng `check_vi_du_dien_khuyet` ($\ge 2$ ô mỗi ví dụ). Dùng token **`[[fill:đáp án]]`** — đừng dùng `[[mblank]]` nữa vì nó làm `guide.pdf` trắng đáp án. Ô rộng tự tính theo độ dài đáp án, ép tay bằng `[[fill:đáp án|1.3cm]]`.
4. **CÂU THÔNG HIỂU: phiếu luyện tập chương CÓ gợi ý, phiếu ôn tập GK/CK BỎ gợi ý.** Mọi bài `level: 2` của phiếu luyện tập (kể cả BTVN) phải có `hints` định hướng — hỏi chứ không gọi tên công cụ (Polya §17). Phiếu ôn giữa kì / cuối kì và đề kiểm tra thì ngược lại: **bỏ sạch `hints`** để HS tự làm như đi thi. Cổng `check_goi_y_thong_hieu` nhận loại phiếu theo slug/tiêu đề/`theme`.
5. **CÂU VẬN DỤNG trong phiếu luyện tập chương phải CÓ ví dụ mẫu** cùng dạng đứng trước nó (ngoài `quy_trinh` in tại bài).
6. **Hai bẫy kỹ thuật đã vấp, cổng gác sẵn:** (a) ô `[[fill:…]]` nằm **trong** `$…$` thì đáp án **không được bọc `$`** (math lồng math $\Rightarrow$ Tectonic chết "Missing } inserted") — `check_fill_math_long_nhau`; (b) **sửa đề ví dụ thì phải sửa cả nhãn số trên hình** (viết lại đề mà quên hình là đề một đằng hình một nẻo) — `check_so_tren_hinh_vi_du`.

## Chữ trên bản in, tên file

**CẤM CHỮ THỪA trong mọi thứ Thầy/HS đọc (Thầy chốt 2026-07-27: _"Luyện tập thôi chứ luyện tập vừa sức Bài I ????"_)** — áp cho cả `dang` của spec lẫn `statement`/`title`/`eyebrow`/`teacher_note`/tiêu đề phần của phiếu:
1. **Cấm nhãn tự khen / tự xếp hạng**: "vừa sức", "vừa sức Tầng C", "trọn bộ", "tổng hợp", "ăn trọn 2 điểm".
2. **Cấm thuật ngữ nội bộ của engine lọt ra bản in**: "16 dạng NB 1 bước", "bóc tách", "cầu nối Lớp 8", "(Dạng NB 1 bước)". Nội dung nối lớp dưới thì viết thẳng "Lớp 8 $\to$ Lớp 9".
3. **Câu lệnh chỉ nói VIỆC PHẢI LÀM**, không nhắc lại công thức vốn là đáp án của chính câu hỏi: "Thu gọn tử thức sau quy đồng $(\sqrt x+a)+(\sqrt x-a)=2\sqrt x$:" $\to$ "Thu gọn tử thức:".
4. **Soi lại trên BẢN IN**, không chỉ trên JSON: `pdftotext <file>.pdf - | grep -iE "vừa sức|ăn trọn|bóc tách|1 bước NB|trọn bộ|16 dạng|cầu nối"`.
5. **Sửa chữ xong phải build lại ĐỦ 3 bản** (`build-folder`, không dùng `--only handout`) — nếu không `guide.pdf` và `slide.pdf` vẫn giữ nguyên chữ cũ. Dọn luôn thư mục `outputs/` mồ côi của phiếu đã xoá, kẻo Thầy mở nhầm bản cũ.
6. **Tên PDF đầu ra TỰ NÓI RA MÌNH LÀ BÀI GÌ** (Thầy chốt 06/09/2026, mở rộng 12/09/2026, code ở [src/exporters/ten_file.py](../src/exporters/ten_file.py)):
   - Định dạng chuẩn: `<khối><tầng>[-<tuần/thời_gian>]-<tên_bài_hoặc_ý_nghĩa_phiếu>-<bản_in>.pdf`.
   - Ví dụ phiếu tuần: `Toan8B-Tuan10-On-tap-hinh-binh-hanh-hinh-chu-nhat-Phieu-HS.pdf`.
   - Ví dụ đề kiểm tra / chuyên đề: `Toan9C-De-kiem-tra-thang-9-tren-lop-Phieu-HS.pdf`, `Toan9C-De-kiem-tra-thang-9-btvn-Phieu-HS.pdf`, `Toan9C-Ma-tran-va-dap-an-thang-9-tren-lop-Dap-an-GV.pdf`.
   - Ba bản in: `Phieu-HS` (handout) · `Dap-an-GV` (guide) · `Slide`. TUYỆT ĐỐI KHÔNG lùi về tên mù mịt kiểu `ca-01-handout.pdf` khi thư mục đã có tên bài rõ ràng.

7. **LUẬT CỨNG: TUYỆT ĐỐI CẤM DÙNG "PHIẾU A", "PHIẾU B" (Thầy chốt 12/09/2026):**
   - **Bỏ hoàn toàn** tiền tố `phieu-a-`, `phieu-b-`, `phieu-c-`, `phieu-d-` ở tên file seed và slug. Tên file seed phải đặt **đúng theo tên bài hoặc ý nghĩa của phiếu** (ví dụ: `de-kiem-tra-thang-9-tren-lop.json`, `de-kiem-tra-thang-9-btvn.json`, `ma-tran-va-dap-an-thang-9-tren-lop.json`).
   - **Trong nội dung phiếu** (title, eyebrow, header, rubric, teacher_note): Nếu cần phân biệt các phiếu/ca thì chỉ dùng **"Phiếu 1"**, **"Phiếu 2"** (ví dụ: `Đề kiểm tra tháng 9 — Phiếu 1`, `LỚP 9C • PHIẾU 1 (ĐỀ TRÊN LỚP)`, `LỚP 9C • PHIẾU 2 (ĐỀ BTVN)`), hoặc gọi đúng bản chất ("Đề trên lớp", "Đề BTVN").
