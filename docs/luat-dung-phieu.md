# Luật dựng phiếu (Thầy chốt 30/11/2026, mở rộng 01/12/2026, cập nhật 12/12/2026)

**Phạm vi (Thầy 01/12/2026: "Tất cả các phiếu luôn"):** **mọi phiếu mới** — mọi lớp (tiểu học, THCS),
mọi tầng A/B/C/X, đại số lẫn hình, cả phiếu ôn tập. Khai `luat_30_11: true` ở thuyết minh và ở từng phiếu
(`new-thuyetminh` / `new-lesson` tự điền; thuyết minh cũ chưa bật thì `spec_gate` báo lệch). Phiếu đã duyệt
giữ nguyên; phiếu cũ chưa duyệt mà dựng lại thì bật cờ và soạn theo file này. Chỉ **đề thi / đề kiểm tra**
(`theme: de_thi`) đứng ngoài: chúng xếp câu như đề thi thật.

Trong phạm vi trên, file này **thay** các luật cũ về hình thức câu và chia bước
(cách hiểu 40-40-20 ngày 16/11 "NB là ý đệm trong bài TH", "bóc tách hạ bậc VD → TH → NB", nhãn §4b, "NB tách TH", sao/thẻ mức từng ý,
"bớt giàn giáo dần", gợi ý bắt buộc ở câu TH, phiếu hình "dồn về điền khuyết", "Luyện tập 1 bắt buộc
điền khuyết", sơ đồ ngược trong bài HS, nhịp "nhớ → ví dụ → khung bài giải" theo từng mạch).
Các luật khác (nguồn đề, đáp án, ẩn nguồn, trình bày, vẽ hình, kiểm tra chương) giữ nguyên.

## 0. Vì sao (Thầy 01/12/2026)
> *"Có các câu NB để ôn tập lại kiến thức sau khi học hoặc ôn tập lại kiến thức các năm trước hay bài trước
> đã học, sau đó là vào bài TH hay VD thì HS sẽ cần tự tư duy và tự làm. Làm như thế này (chia ý NB trong
> bài TH, ý TH trong bài VD) sẽ mất đi khả năng tự tư duy của HS."*

## 1. Thứ tự và MỘT BÀI MỘT MỨC
- Đi **hết NB, rồi hết TH, rồi đến VD** trên cả phiếu. Không quay lại NB theo từng mạch.
  Ví dụ: Bài 1, 2, 3 là NB · Bài 4, 5, 6 là TH · Bài 7 là VD. Chỉ thế thôi.
- **Mỗi bài chỉ một mức.** Mọi ý trong bài cùng mức, thẻ trong đề khớp `level`, `dang_id` chỉ một mã
  (cấm `NB2+TH1`, `TH3+VD1`).
- Đề gốc có ý khác mức (ví dụ ý a TH, ý b VD): **tách** ý a thành một bài TH đặt ở nhóm TH, ý b thành
  bài VD đặt ở nhóm VD. Mỗi bài **ghi đủ giả thiết**. Bài VD được dùng kết quả ý trước bằng cách đưa vào
  giả thiết ("Cho … biết tứ giác $BFEC$ nội tiếp. Chứng minh …") hoặc giữ nguyên ý đó nếu nó cũng là VD.
- BTVN xếp theo cùng thứ tự.

## 1b. Gộp bài cùng lệnh, sao đầu bài và căn 2 cột (Thầy chốt 12/12/2026)
- **Sao ở đầu bài:** bài có các ý nhỏ mang sao riêng (`a) [NB]…`) thì nhãn `Bài N.` **KHÔNG in sao** — sao chỉ ghi ở từng ý (mẫu in `templates/_blocks.j2` tự xử lí qua `co_sao_y`, áp cho mọi phiếu).
- **Gộp các bài cùng lệnh** (cả trên lớp lẫn BTVN): các bài tự luận liên tiếp **cùng lệnh, cùng mức, cùng mạch** (và cùng dạng nhỏ, vd tách riêng PT bậc nhất với PT tích) được gộp thành một bài có các ý `a), b), c)…`. **Không** gộp bài khác mức, khác mạch, trắc nghiệm với tự luận, bài lời văn hay ví dụ. Mã `dang_id` nối bằng `+` cùng mức (`NB3+NB4`, `TH1+TH2+…`) — `spec_gate` tự chia định mức theo hợp đồng thuyết minh; cập nhật lại toàn bộ tham chiếu `Bài X--Y` trong `Đích của buổi học` và `teacher_note`.
- **Định dạng 2 cột thẳng hàng + dãn nhẹ dòng phân số:** mọi bài gộp và **ví dụ có nhiều ý** (`a), b)…`) trình bày **2 ý/dòng** bằng hai cột cố định `\parbox[t]{0.48\linewidth}` (`a, c, e…` thẳng cột trái; `b, d, f…` thẳng cột phải). Dòng có phân số (`\dfrac`/`\frac`) thêm đệm nhẹ trên–dưới (`\rule{0pt}{14pt}` + `\vspace{3pt}`, bỏ đệm dưới ở dòng cuối) để thoáng mắt, dễ đọc. Mẫu cài đặt tham chiếu: `scripts/gop_bai_ch2_9c.py`.

## 2. Nhận biết (NB): ôn kiến thức
- Nhắc lại hoặc ôn **kiến thức quan trọng vừa học ở lý thuyết**, hoặc kiến thức bài trước / năm trước
  mà phiếu sẽ dùng: định nghĩa, định lí, công thức, điều kiện, đọc hình, phân biệt trường hợp.
- **Không cắt bước của một bài TH/VD** thành câu NB. NB là câu đứng riêng, không phải ý a) của bài khác.
- Mỗi câu một bước. Hình thức: trắc nghiệm, Đúng/Sai, trả lời ngắn, tính góc trên hình có sẵn. Được tự soạn.
- Không hỏi lặp cùng một ý trong phiếu.
- **Kiến thức cũ:** chỉ đưa câu khi quan trọng. HS đã luyện nhiều trên lớp thì bỏ, GV tự nhắc.

## 3. Thông hiểu (TH): HS tự làm
- Nguồn: **câu TH lẻ**, **ý TH tách từ một đề VD** (mục 1), hoặc **tách một bài VD thành 2–3 bài TH theo
  bước làm / cách giải** (Thầy 01/12/2026: *"ý bài VD tách thành 2-3 TH theo bước làm hay cách giải thì vẫn
  được"*). Mỗi bài TH tách ra là **một bài riêng ở nhóm TH**: ghi đủ giả thiết, một yêu cầu (một bước
  trung gian, ví dụ "Chứng minh tứ giác $BFEC$ nội tiếp", rồi "Chứng minh $\triangle AEF \backsim
  \triangle ABC$"). Bài VD gốc vẫn đứng ở nhóm VD, chỉ có đề, không ghi lại các bước đó thành ý.
  Khác với điều bị cấm: chia ý a), b) dẫn bước **ngay trong** bài VD/TH.
- **Chỉ có đề.** Không chia ý nhỏ, không câu hỏi dẫn, không gợi ý, không sơ đồ ngược, không điền khuyết.
  HS tự tìm các bước.
- Đề gốc có nhiều ý cùng mức TH thì giữ nguyên các ý đó.
- Ví dụ cho TH là **tuỳ bài** (khi gặp cách làm mới), đặt trước nhóm bài của nó.

## 4. Vận dụng (VD): HS tự làm
- HS thường tắc ở đây ⇒ **ví dụ ưu tiên cho VD**: mỗi dạng VD có ví dụ, đặt trước nhóm bài VD của dạng đó.
- **Chỉ có đề, chỉ còn các ý VD.** Ý mức thấp hơn đã tách ra ở nhóm NB/TH.
- Các **bước** bên trong một ý là việc của HS, không tách thành ý. Ví dụ bài Viète tính giá trị biểu thức:
  HS phải tự tìm m để phương trình có hai nghiệm phân biệt rồi mới dùng Viète và tính.
- Thẻ trong đề: chỉ `[VD]` / `[VDC]`.
- **Bám đề thi thật, đúng tầm tầng (Thầy 12/12/2026):** không đưa dạng HS tầng đó không thi vào mục VD (vd lớp 9C chương II bỏ chứng minh BĐT bình phương 2–3 biến — không thi vào 10 CT 2018, ở trường chỉ là câu 0,5đ VDC). Với phiếu kiến thức nền (như Bài 5 BĐT), chọn bài **đánh giá thực tế chiều xuôi** (dùng trực tiếp tính chất để đánh giá, chưa cần giải BPT) để dễ hơn và làm bước đệm trước phiếu sau (Bài 6 BPT) mà không trùng dạng.

## 5. Ví dụ mẫu (cập nhật 12/12/2026)
- Khác bài (khác cấu hình hoặc chiều hỏi, không chỉ đổi số), đứng cùng nhóm bài của nó. Nếu ví dụ có nhiều ý `a), b)…` thì cũng căn **2 cột thẳng hàng** và dãn nhẹ dòng phân số như mục 1b.
- **Bản Phiếu HS (`Phieu-HS.pdf`) và Slide:** **bỏ phần `Phân tích` và `Lời giải`** trong hộp `VÍ DỤ MẪU`, chỉ in đề bài (và hình nếu có) để GV tự giải trực tiếp trên bảng hướng dẫn HS (`templates/_blocks.j2` tự ẩn qua `strip_example_solution`).
- **Bản Đáp án GV (`Dap-an-GV.pdf`):** vẫn giữ đầy đủ `Phân tích` + `Lời giải` chuẩn bài thi (có `[[fill:…]]` hiện đáp án) để GV tham khảo khi giảng.
- Điền khuyết, khung bài giải, sơ đồ ngược **chỉ có trong phần GV của ví dụ** (và thẻ Dạng ở lý thuyết). Bài tập và BTVN không có ô điền.

## 6. Phiếu hình
- Luật vẽ hình ở [luat-phieu-hinh.md](luat-phieu-hinh.md) vẫn giữ: HS vẽ vào vở (`ve_vao_vo`), hình to,
  câu NB đọc hình và hộp nhắc lại kiến thức có hình, bài chứng minh HS tự vẽ (`draw: true`), mỗi bài
  một hình riêng, nhịp lời giải đi thi, suy luận từ giả thiết.
- Các tiêu đề "Mạch 1, Mạch 2" không được làm NB quay lại: NB của mọi mạch dồn lên đầu phiếu.

## 6b. Tiểu học
- Vẫn dùng đủ 5 hình thức câu (quy-chuan §2, §14), nhưng xếp hết NB → TH → VD và mỗi bài một mức.

## 7. Số câu và thời gian
- **Tỉ lệ NB-TH-VD vẫn giữ làm MỐC, chỉ không cố định** (Thầy 01/12/2026: *"tỉ lệ thì vẫn giữ chứ? chỉ
  không cố định thôi"*). Mốc theo tầng trong `config/tier_spec.json`: C 40-40-20, B theo chương (15-30-55
  hoặc 30-70), khuôn riêng (`khuon`) theo `ratio_khuon`. Cân số câu cho gần mốc; bài cần thì được lệch, ghi
  lý do ở thuyết minh. Cổng chỉ **cảnh báo** khi lệch quá ±`ratio_tol` (10 điểm), không chặn.
- Giữ **quỹ phút** (phút/câu theo mức). Buổi có kiểm tra chương không soi tỉ lệ.

## 8. Quy trình một phiếu
1. Một cuộc trò chuyện chỉ dựng/sửa **một phiếu**.
2. Chọn bài từ tab "Phân dạng" → thuyết minh (`make thuyetminh`, mỗi dòng một mức, không dòng gộp
   `TH2+VD1`) → Thầy chốt. Đổi cách dạy thì sửa thuyết minh trước.
3. `new-lesson` (tự bật `luat_30_11: true` và `don_trang: true`) → điền → `validate` sạch → `build` (qua `print_gate` ≤ 5,2 cm đáy trắng) → tự soát PDF → Thầy duyệt (`approve`).
   - Khi `print_gate` báo trang bỏ trắng `> 5,2 cm`: đẩy dịch lên (dùng `don_trang: true`, tách ý thẻ lý thuyết bằng `[[br]]` ngoài `minipage` để `theorycard` ngắt trang mượt, thu gọn chiều cao hình/khoảng trống) hoặc chạy `.venv/bin/python scripts/do_trang_phieu.py <file.json> --kinds handout,btvn` để đo chi tiết từng trang.
4. Chỉ đẩy Drive khi Thầy bảo.

## 9. Cổng máy gác luật này
| Luật | Cổng |
|---|---|
| Thứ tự NB→TH→VD; một bài một mức; thẻ khớp `level`; `dang_id` không gộp khác mức (được gộp cùng mức `NB3+NB4` khi gộp bài cùng lệnh) | `dan_dat_gate.check_nb_th_vd_30_11` (chặn), `spec_gate._dem_theo_ma` |
| Bài TH và VD chỉ đề: không `hints`, sơ đồ ngược, lời gợi ý | `dan_dat_gate.check_vd_chi_de` (chặn) |
| Điền khuyết chỉ ở ví dụ, ẩn nguồn đề | `dan_dat_gate` (chặn) |
| Bài TH tách từ đề VD (ý TH hoặc từng bước) được chung đề gốc nếu khác yêu cầu; cùng yêu cầu vẫn là trùng | `dan_dat_gate.check_khong_trung_de` |
| Đẩy dịch trang (`don_trang: true`): `Phieu-HS` + `Phieu-BTVN` không bỏ trắng đáy `> 5,2 cm` (trừ trang cuối), không tiêu đề mồ côi, không chữ đè chữ, không trang cuối thừa vài dòng (`> 21 cm` trắng) | `print_gate.check_print_layout` (chặn `build`, dùng `--force` nếu cần xem nháp) |
| Quỹ phút; tỉ lệ tầng là mốc (cảnh báo khi lệch quá ±10 điểm) | `duration_gate`, `thuyetminh_gate` |
| Dạng VD thiếu ví dụ | `thuyetminh_gate` (cảnh báo) |

Quét phiếu cũ chưa bật cờ xem vướng chỗ nào: `.venv/bin/python scripts/quet_mot_bai_mot_muc.py [thư mục]`.

Ba điều cổng không soi được, người soạn tự đọc lại: câu NB có thật là ôn kiến thức (không phải bước của
bài sau) không, kiến thức cũ có đáng hỏi không, NB có lặp ý không.
