#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 6 ch.IX 9C (Hệ thức tích có tiếp tuyến), luật 30/11, Thầy góp ý 01/12.

Claude chốt: thứ tự bài, mức, nguồn, CÁCH GIẢI và đáp số từng bài (đã kiểm toạ độ:
storage/preview/ch9-p6-0112/kiem_so.py). Gemini viết: câu NB trắc nghiệm, lời giải đi thi, lời giải ví dụ
điền khuyết, KTBC, thẻ lý thuyết, sơ đồ tư duy. Không dùng góc tạo bởi tiếp tuyến và dây cung.
  .venv/bin/python scripts/gemini/viec_0112_p6_ch9_9c.py → .venv/bin/python scripts/gemini/tho.py --mot dung-0112-p6-ch9-9c
scripts/dung_phieu_6_ch9_9c.py đọc lại storage/gemini/xong/dung-0112-p6-ch9-9c.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/phieu-6-ch9-9c.json"
ID = "dung-0112-p6-ch9-9c"

P = r'''Bạn viết chữ cho một phiếu bài tập Hình học lớp 9 (lớp HỌC SINH YẾU, SGK Kết nối tri thức), chủ đề "Hệ thức tích có tiếp tuyến". KHÔNG chạy lệnh, KHÔNG mở file. Trả về JSON đúng schema.

## Luật bắt buộc
- CẤM dùng "góc tạo bởi tia tiếp tuyến và dây cung" (không có trong SGK). Tiếp tuyến chỉ dùng: (1) tiếp tuyến vuông góc với bán kính tại tiếp điểm; (2) tính chất hai tiếp tuyến cắt nhau (MA = MB, MO là tia phân giác góc AMB, OM là tia phân giác góc AOB). Được dùng: góc nội tiếp chắn nửa đường tròn bằng 90°, góc nội tiếp cùng chắn một cung, tam giác cân, hai góc cùng phụ một góc, các trường hợp đồng dạng g.g, c.g.c, tam giác vuông có một góc nhọn bằng nhau.
- KHÔNG dùng hệ thức lượng trong tam giác vuông trực tiếp: mọi tích phải qua "Xét △… và △…: … ⇒ △… ∽ △… (g.g) ⇒ tỉ số ⇒ tích".
- Viết thứ tự đỉnh tam giác đồng dạng ĐÚNG tương ứng (đã cho sẵn ở dưới, giữ nguyên).
- Nhịp lời giải đi thi: nêu cấu hình → căn cứ ngắn → kết quả. Mỗi bước một dòng, các dòng nối bằng [[br]]. Dòng cuối "Vậy …" một lần.
- KHÔNG dùng dấu ⇔. KHÔNG dùng "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy", dấu ";" nối bước, không văn nói ("nhớ là", "chú ý", "— hệ quả"). Được dùng "$\Rightarrow$", "nên", "mà", "Xét".
- LaTeX: $\widehat{ABC}$, $90^\circ$, $\triangle ABC \backsim \triangle DEF$, $\perp$, $R^2$, $OH\cdot OM$, phân số \dfrac và thêm \rule[-1.2ex]{0pt}{3.7ex} ở cuối dòng có \dfrac. Không escape lạ; JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).
- Không ghi "Hình N" trong đề bài tập TH/VD (HS tự vẽ). Bài TH/VD CHỈ có đề, không chia ý a) b), không gợi ý.
- Không viết A. B. C. D. trong statement trắc nghiệm (phương án để ở "options").

## Việc 1 — 9 câu Nhận biết (NB) dạng trắc nghiệm hoặc Đúng/Sai
Mỗi câu trả về {"label", "statement", "options", "answer", "dung_sai", "solution"}.
- statement bắt đầu bằng "[NB] ", ngắn, tự đủ (đủ giả thiết, không cần hình bài khác).
- Câu trắc nghiệm: "options" đúng 4 chuỗi ngắn (không ghi A./B.), một phương án đúng, nhiễu là lỗi HS hay mắc, không hai phương án cùng đúng; "answer" là chữ cái; "dung_sai" = [].
- Câu Đúng/Sai: "options" = [], "dung_sai" = [một khẳng định], "answer" = "Đúng" hoặc "Sai"; statement = "[NB] Xét tính Đúng/Sai của khẳng định sau:".
- "solution": 1–3 dòng, căn cứ trước kết quả sau, dòng cuối "Vậy chọn X." (hoặc "Vậy khẳng định Đúng.").
- Vị trí phương án đúng rải đều A, B, C, D (không quá 3 câu cùng một chữ).
Danh sách (nội dung và đáp án Claude đã chốt, GIỮ ĐÚNG):
1. "Bài 1." (trắc nghiệm) Điền vào chỗ trống: "Nếu một đường thẳng đi qua một điểm của đường tròn và … với bán kính đi qua điểm đó thì đường thẳng ấy là một tiếp tuyến của đường tròn." Đáp án: vuông góc. (SGK Toán 9 tập một, Bài 16, Định lí 1)
2. "Bài 2." (trắc nghiệm) Hai tiếp tuyến $MA$, $MB$ của $(O)$ cắt nhau tại $M$ ($A$, $B$ là tiếp điểm). Khẳng định nào đúng? Đáp án đúng: "$MA = MB$ và $MO$ là tia phân giác của $\widehat{AMB}$". Nhiễu: $MA = MO$ và $MO$ là phân giác của $\widehat{AOB}$…; $MA = MB$ và $MA$ là tia phân giác của $\widehat{OMB}$; $OA = MA$ và $MO \perp AB$ (sai vì OA = MA không luôn đúng).
3. "Bài 3." (Đúng/Sai) Khẳng định: "Nếu $MA$, $MB$ là hai tiếp tuyến của đường tròn $(O)$ ($A$, $B$ là tiếp điểm) thì đường thẳng $MO$ vuông góc với dây $AB$ tại trung điểm của $AB$." Đáp án: Đúng. Lời giải: $MA = MB$ (tính chất hai tiếp tuyến cắt nhau), $OA = OB$ (bán kính) nên $MO$ là đường trung trực của $AB$.
4. "Bài 4." (trắc nghiệm, có hình riêng) Cho $KT$ là tiếp tuyến của đường tròn $(O)$ tại $T$, $H$ là chân đường vuông góc kẻ từ $T$ đến $KO$ (xem hình bên — được ghi "(Hình 1)" trong statement). Muốn chứng minh $KT^2 = KH\cdot KO$, ta cần chứng minh hai tam giác nào đồng dạng? Đáp án: $\triangle KHT \backsim \triangle KTO$. Nhiễu: $\triangle KHT \backsim \triangle KOT$ (sai thứ tự đỉnh), $\triangle KHT \backsim \triangle THO$, $\triangle KTO \backsim \triangle THO$.
5. "Bài 5." (trắc nghiệm) Cho $\triangle OMN \backsim \triangle ONP$. Hệ thức nào đúng? Đáp án: $ON^2 = OM\cdot OP$. Nhiễu: $OM^2 = ON\cdot OP$; $ON^2 = MN\cdot NP$; $OP^2 = OM\cdot ON$.
6. "Bài 6." (trắc nghiệm) Cho $\triangle EHF$ vuông tại $H$ và $\triangle EFK$ vuông tại $F$ có chung góc $\widehat{E}$ (góc nhọn). Khẳng định nào đúng? Đáp án: $\triangle EHF \backsim \triangle EFK$. Nhiễu: $\triangle EHF \backsim \triangle EKF$; $\triangle EFH \backsim \triangle EFK$; "Hai tam giác không đồng dạng".
7. "Bài 7." (trắc nghiệm) Muốn chứng minh $PA^2 = PB\cdot PC$ ($B$ nằm giữa $P$ và $C$) bằng tam giác đồng dạng, ta cần chứng minh hai tam giác nào đồng dạng? Đáp án: $\triangle PAB \backsim \triangle PCA$ (vì $\dfrac{PA}{PC} = \dfrac{PB}{PA}$). Nhiễu: $\triangle PAB \backsim \triangle PAC$; $\triangle PBC \backsim \triangle PAC$; $\triangle PAB \backsim \triangle ABC$.
8. "Bài 8." (trắc nghiệm) Hai đường thẳng cùng vuông góc với một đường thẳng thứ ba thì: Đáp án: song song với nhau. Nhiễu: vuông góc với nhau; cắt nhau; trùng nhau.
9. "Bài 12." (BTVN, trắc nghiệm) Hai tiếp tuyến của $(O)$ tại $A$ và $B$ cắt nhau tại $M$. Biết $\widehat{AOB} = 120^\circ$. Số đo $\widehat{AMB}$ là: Đáp án $60^\circ$ (tứ giác $MAOB$ có $\widehat{MAO} = \widehat{MBO} = 90^\circ$, tổng bốn góc $360^\circ$). Nhiễu $120^\circ$, $90^\circ$, $30^\circ$.

## Việc 2 — 5 bài TH/VD: chỉ đề + lời giải đi thi
Mỗi bài trả về {"label", "statement", "solution"} (options=[], dung_sai=[], answer=""). Statement mở bằng thẻ mức "[TH] " hoặc "[VD] ", viết lại GỌN đề gốc dưới đây, GIỮ đúng giả thiết, MỘT yêu cầu, cuối statement giữ nguyên thẻ [[nguon:…]] đã cho. Bài HS tự vẽ nên mở bằng "Cho …" bình thường, không nhắc "hình vẽ".
(a) "Bài 9." [TH] Đề: Cho đường tròn $(O;R)$ đường kính $AB$, lấy điểm $M$ trên đường tròn ($M$ khác $A$ và $B$). Tiếp tuyến tại $A$ và tiếp tuyến tại $M$ của $(O)$ cắt nhau tại $C$. Qua $O$ kẻ đường thẳng vuông góc với dây $MB$, cắt tia $CM$ tại $D$ và cắt $MB$ tại $H$. Chứng minh $OH\cdot OD = R^2$. [[nguon:Đề kiểm tra học kì I Cụm chuyên môn số 14 (Hà Nội), 2025--2026, Bài 4.2b]]
   Cách giải: $OD \perp MB$ tại $H$ ⇒ $\widehat{OHM} = 90^\circ$. $CD$ là tiếp tuyến tại $M$ ⇒ $OM \perp MD$ ⇒ $\widehat{OMD} = 90^\circ$. Xét $\triangle OHM$ và $\triangle OMD$: $\widehat{OHM} = \widehat{OMD} = 90^\circ$, $\widehat{MOD}$ chung ⇒ $\triangle OHM \backsim \triangle OMD$ (g.g) ⇒ $\dfrac{OH}{OM} = \dfrac{OM}{OD}$ ⇒ $OH\cdot OD = OM^2 = R^2$.
(b) "Bài 10." [TH] Đề: Cho đường tròn $(O;R)$ và điểm $M$ nằm ngoài đường tròn. Từ $M$ kẻ các tiếp tuyến $MA$, $MB$ tới $(O)$ ($A$, $B$ là các tiếp điểm). Gọi $H$ là giao điểm của $MO$ và $AB$. Chứng minh $MO \perp AB$ và $OH\cdot OM = R^2$. [[nguon:Đề kiểm tra học kì I phường Ba Đình (Hà Nội), 2025--2026, Bài IV.2b]]
   Cách giải: $MA = MB$ (tính chất hai tiếp tuyến cắt nhau), $OA = OB = R$ ⇒ $MO$ là đường trung trực của $AB$ ⇒ $MO \perp AB$ tại $H$. $MA$ là tiếp tuyến ⇒ $\widehat{OAM} = 90^\circ$. Xét $\triangle OHA$ và $\triangle OAM$: $\widehat{OHA} = \widehat{OAM} = 90^\circ$, $\widehat{AOM}$ chung ⇒ $\triangle OHA \backsim \triangle OAM$ (g.g) ⇒ $\dfrac{OH}{OA} = \dfrac{OA}{OM}$ ⇒ $OH\cdot OM = OA^2 = R^2$.
(c) "Bài 11." [VD] Đề: Cho đường tròn $(O;R)$ và điểm $H$ cố định nằm ngoài đường tròn. Qua $H$ kẻ đường thẳng $d$ vuông góc với $OH$. Từ điểm $M$ nằm trên $d$ ($M$ khác $H$), kẻ các tiếp tuyến $MA$, $MB$ với $(O)$ ($A$, $B$ là các tiếp điểm). Gọi $I$, $K$ lần lượt là giao điểm của $AB$ với $OM$, $OH$. Biết bốn điểm $M$, $H$, $O$, $A$ cùng thuộc một đường tròn. Chứng minh $\triangle OIA \backsim \triangle OAM$ và $OH\cdot OK = R^2$. [[nguon:Đề kiểm tra học kì II THCS Mai Dịch (Hà Nội), 2025--2026, Bài 4.2b]]
   Cách giải: $MA = MB$, $OA = OB$ ⇒ $OM$ là trung trực của $AB$ ⇒ $OM \perp AB$ tại $I$. $\widehat{OAM} = 90^\circ$ (tiếp tuyến). Xét $\triangle OIA$ và $\triangle OAM$: $\widehat{OIA} = \widehat{OAM} = 90^\circ$, $\widehat{AOM}$ chung ⇒ $\triangle OIA \backsim \triangle OAM$ (g.g) ⇒ $\dfrac{OI}{OA} = \dfrac{OA}{OM}$ ⇒ $OI\cdot OM = OA^2 = R^2$ (1). Xét $\triangle OIK$ và $\triangle OHM$: $\widehat{OIK} = \widehat{OHM} = 90^\circ$ ($OM \perp AB$, $d \perp OH$), $\widehat{HOM}$ chung ⇒ $\triangle OIK \backsim \triangle OHM$ (g.g) ⇒ $\dfrac{OI}{OH} = \dfrac{OK}{OM}$ ⇒ $OH\cdot OK = OI\cdot OM$ (2). Từ (1), (2) ⇒ $OH\cdot OK = R^2$.
(d) "Bài 13." (BTVN) [VD] Đề: Cho đường tròn $(O;R)$ đường kính $AB$. Trên đường tròn lấy điểm $M$ ($MA < MB$). Tiếp tuyến tại $A$ của $(O)$ cắt đường thẳng $BM$ tại $E$. Kẻ $MH \perp AB$ ($H \in AB$). Chứng minh $ME\cdot MB = AH\cdot AB$. [[nguon:Đề kiểm tra học kì I THCS Cầu Diễn (Hà Nội), 2025--2026, Bài 4.2b]]
   Cách giải: $\widehat{AMB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $AM \perp BE$, $\widehat{AME} = 90^\circ$. $AE$ là tiếp tuyến ⇒ $\widehat{EAB} = 90^\circ$. $\widehat{MAE} = \widehat{MBA}$ (cùng phụ $\widehat{MAB}$: $\widehat{MAE} + \widehat{MAB} = 90^\circ$, $\widehat{MBA} + \widehat{MAB} = 90^\circ$). Xét $\triangle MAE$ và $\triangle MBA$: $\widehat{AME} = \widehat{BMA} = 90^\circ$, $\widehat{MAE} = \widehat{MBA}$ ⇒ $\triangle MAE \backsim \triangle MBA$ (g.g) ⇒ $\dfrac{MA}{MB} = \dfrac{ME}{MA}$ ⇒ $MA^2 = ME\cdot MB$ (1). Xét $\triangle AHM$ và $\triangle AMB$: $\widehat{AHM} = \widehat{AMB} = 90^\circ$, $\widehat{MAB}$ chung ⇒ $\triangle AHM \backsim \triangle AMB$ (g.g) ⇒ $\dfrac{AH}{AM} = \dfrac{AM}{AB}$ ⇒ $AM^2 = AH\cdot AB$ (2). Từ (1), (2) ⇒ $ME\cdot MB = AH\cdot AB$.
(e) "Bài 14." (BTVN) [VD] Đề: Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Đường thẳng qua $O$ vuông góc với $BC$ tại $M$ cắt cung nhỏ $BC$ tại $K$. Gọi $D$ là giao điểm của $AK$ và $BC$. Chứng minh $KB^2 = KD\cdot KA$. [[nguon:Đề kiểm tra học kì II THCS Trưng Vương (Hà Nội), 2025--2026, Bài IV.2b]]
   Cách giải: $\triangle OBC$ cân tại $O$ ($OB = OC$), $OM$ là đường cao ⇒ $OM$ là đường trung trực của $BC$ ⇒ $K$ thuộc trung trực của $BC$ ⇒ $KB = KC$ ⇒ $\triangle KBC$ cân tại $K$ ⇒ $\widehat{KBC} = \widehat{KCB}$. $\widehat{KCB} = \widehat{KAB}$ (hai góc nội tiếp cùng chắn cung $KB$) ⇒ $\widehat{KBD} = \widehat{KAB}$. Xét $\triangle KBD$ và $\triangle KAB$: $\widehat{BKD}$ chung, $\widehat{KBD} = \widehat{KAB}$ ⇒ $\triangle KBD \backsim \triangle KAB$ (g.g) ⇒ $\dfrac{KB}{KA} = \dfrac{KD}{KB}$ ⇒ $KB^2 = KD\cdot KA$.
   (Bài 14 KHÔNG có tiếp tuyến; giữ đúng cách giải trên.)

## Việc 3 — 2 ví dụ mẫu ĐIỀN KHUYẾT (chỉ phần lời giải)
Mỗi ví dụ trả về {"label", "solution"}: CHỈ phần sau chữ "Lời giải" (không ghi chữ "Lời giải", không bắt đầu bằng [[br]]).
Quy tắc khoét: chỉ in KHUNG câu ("Xét …", "có", "nên", "và", "chung", "Vậy", dấu "=", "$\Rightarrow$"). KHOÉT bằng [[fill:đáp án]]: căn cứ (vd [[fill:góc nội tiếp chắn nửa đường tròn]], [[fill:tiếp tuyến vuông góc với bán kính]], [[fill:g.g]], [[fill:c.g.c]], [[fill:tính chất hai tiếp tuyến cắt nhau]]), tên góc/tam giác cần chọn ($[[fill:\triangle MCA]]$), tỉ số, kết quả trung gian ($[[fill:4R^2]]$), kết luận. Mỗi dòng ≥ 2 ô (trừ dòng mở "Xét …:" ngắn được 1 ô); dòng có ≥ 3 ô liền nhau thì tách thành 2 dòng. Ví dụ 1 có 12–16 ô, Ví dụ 2 có 16–20 ô. Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại. Ô trong công thức đặt TRONG $…$ (vd $\widehat{CAB} = [[fill:90^\circ]]$), đáp án ô không chứa $ , ] , |. Ô là chữ đặt ngoài $…$. Câu "Vậy …" có ô.
- "Ví dụ 1." Đề: Cho nửa đường tròn $(O;R)$ đường kính $BC$ và tiếp tuyến $Bx$ của nửa đường tròn. Lấy điểm $A$ trên nửa đường tròn ($A$ khác $B$, $C$). Tia $CA$ cắt $Bx$ tại $E$. Chứng minh $CA\cdot CE = 4R^2$.
  Cách giải: $\widehat{CAB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). $Bx$ là tiếp tuyến ⇒ $\widehat{CBE} = 90^\circ$. Xét $\triangle CAB$ và $\triangle CBE$: $\widehat{CAB} = \widehat{CBE} = 90^\circ$, $\widehat{ACB}$ chung ⇒ $\triangle CAB \backsim \triangle CBE$ (g.g) ⇒ $\dfrac{CA}{CB} = \dfrac{CB}{CE}$ ⇒ $CA\cdot CE = CB^2 = (2R)^2 = 4R^2$. Vậy $CA\cdot CE = 4R^2$.
- "Ví dụ 2." Đề: Cho đường tròn $(O;R)$ và điểm $M$ nằm ngoài đường tròn. Kẻ hai tiếp tuyến $MA$, $MB$ ($A$, $B$ là tiếp điểm) và đường kính $AD$. Đoạn $MD$ cắt $(O)$ tại $C$ khác $D$. Chứng minh $MA^2 = MC\cdot MD$ và $\triangle MBD \backsim \triangle MCB$.
  Cách giải: $\widehat{ACD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $\widehat{ACM} = 90^\circ$. $MA$ là tiếp tuyến ⇒ $\widehat{MAD} = 90^\circ$. Xét $\triangle MCA$ và $\triangle MAD$: $\widehat{MCA} = \widehat{MAD} = 90^\circ$, $\widehat{AMD}$ chung ⇒ $\triangle MCA \backsim \triangle MAD$ (g.g) ⇒ $\dfrac{MC}{MA} = \dfrac{MA}{MD}$ ⇒ $MA^2 = MC\cdot MD$. $MA = MB$ (tính chất hai tiếp tuyến cắt nhau) ⇒ $MB^2 = MC\cdot MD$ ⇒ $\dfrac{MB}{MC} = \dfrac{MD}{MB}$. Xét $\triangle MBD$ và $\triangle MCB$: $\widehat{BMD}$ chung, $\dfrac{MB}{MC} = \dfrac{MD}{MB}$ ⇒ $\triangle MBD \backsim \triangle MCB$ (c.g.c). Vậy $MA^2 = MC\cdot MD$ và $\triangle MBD \backsim \triangle MCB$.

## Việc 4 — Kiểm tra bài cũ, thẻ lý thuyết, sơ đồ tư duy
- "ktbc": 3 câu hỏi nhanh nối bằng [[br]], mở bằng "Trả lời nhanh (xem hình bên):[[br]]". Hình: đường tròn $(O)$, tiếp tuyến tại $A$, điểm $M$ trên tiếp tuyến, $OA = 3$ cm, $MA = 4$ cm. Câu 1) $MA$ và $OA$ có quan hệ gì? Câu 2) Tính $OM$. Câu 3) Ở buổi trước, muốn chứng minh một hệ thức tích như $MA\cdot MB = MC\cdot MD$ ta thường làm gì? "ktbc_gv": đáp án cho GV (MA ⊥ OA; OM = 5 cm theo định lí Pythagore; đưa về tỉ lệ thức rồi chứng minh hai tam giác đồng dạng).
- "nhac_lai": 3–4 gạch đầu dòng "$\bullet$\; …" nối bằng [[br]], mở "\textbf{Nhắc lại kiến thức đã học.}[[br]]": tổng bốn góc tứ giác $360^\circ$ (lớp 8); hai góc cùng phụ một góc thì bằng nhau (lớp 7); đường trung trực (điểm cách đều hai đầu đoạn thẳng thì thuộc trung trực, lớp 7); định lí Pythagore (lớp 8).
- "the": 3 thẻ lý thuyết {"title","text"}; text dùng "\nhanly{…}" cho tên mục (như "\nhanly{Tính chất.}"), dòng nối [[br]], dòng cuối ghi nguồn in nghiêng:
  1. title "1. Tiếp tuyến của đường tròn": Tính chất: đường thẳng $a$ tiếp xúc với $(O)$ tại $H$ thì $OH \perp a$. Dấu hiệu nhận biết (Định lí 1): đường thẳng đi qua một điểm của đường tròn và vuông góc với bán kính đi qua điểm đó là tiếp tuyến. Nguồn "\textit{(SGK Toán 9 tập một, Bài 16, tr.100)}".
  2. title "2. Hai tiếp tuyến cắt nhau": Định lí 2: hai tiếp tuyến của $(O)$ cắt nhau tại $M$ thì $M$ cách đều hai tiếp điểm ($MA = MB$), $MO$ là tia phân giác của góc tạo bởi hai tiếp tuyến, $OM$ là tia phân giác của góc tạo bởi hai bán kính qua hai tiếp điểm. Hệ quả hay dùng (SGK Ví dụ 2): $MO \perp AB$ tại trung điểm $H$ của $AB$ (vì $MA = MB$, $OA = OB$ nên $MO$ là trung trực của $AB$). Nguồn "\textit{(SGK Toán 9 tập một, Bài 16, tr.102)}".
  3. title "3. Chứng minh hệ thức tích": Phương pháp: viết hệ thức thành tỉ lệ thức ($MA^2 = MB\cdot MC$ thành $\dfrac{MA}{MC} = \dfrac{MB}{MA}$), chọn hai tam giác chứa các cạnh đó, chứng minh đồng dạng. Góc vuông thường có từ: tiếp tuyến vuông góc bán kính, góc nội tiếp chắn nửa đường tròn, đường vuông góc trong đề. Hai tam giác vuông có một góc nhọn bằng nhau (thường là góc chung) thì đồng dạng. Trường hợp c.g.c: hai cạnh tỉ lệ và góc xen giữa bằng nhau. Nguồn "\textit{(SGK Toán 8 tập hai, tr.85, tr.88, Bài 36 tr.98; SGK Toán 9 tập hai, Bài 27)}".
- "mindmap": {"root": "Hệ thức tích có tiếp tuyến", "branches": [3 nhánh, mỗi nhánh {"label", "children":[2 {"label"}]}]}, mỗi lá có một ô trống [[blank:1.6cm]] cho HS điền (tiếp tuyến ⊥ …; hai tiếp tuyến: $MA$ = …; hệ thức tích ⇒ … đồng dạng…).

## Đầu ra JSON
{"nb": [9 câu], "bai": [5 bài], "vidu": [2], "ktbc": "...", "ktbc_gv": "...", "nhac_lai": "...", "the": [3], "mindmap": {...}, "ghi_chu": "tự kiểm: số ô mỗi ví dụ, vị trí đáp án đúng các câu NB, chỗ nghi ngờ"}
'''


def main():
    item = {"type": "object", "properties": {k: {"type": "string"} for k in ("label", "statement", "solution", "answer")}}
    item["properties"]["options"] = {"type": "array", "items": {"type": "string"}}
    item["properties"]["dung_sai"] = {"type": "array", "items": {"type": "string"}}
    leaf = {"type": "object", "properties": {"label": {"type": "string"}}, "required": ["label"]}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["nb", "bai", "vidu", "ktbc", "ktbc_gv", "nhac_lai", "the", "mindmap", "ghi_chu"],
                                  "properties": {
                                      "nb": {"type": "array", "items": item}, "bai": {"type": "array", "items": item},
                                      "vidu": {"type": "array", "items": {"type": "object", "required": ["label", "solution"],
                                                                          "properties": {"label": {"type": "string"}, "solution": {"type": "string"}}}},
                                      "ktbc": {"type": "string"}, "ktbc_gv": {"type": "string"}, "nhac_lai": {"type": "string"},
                                      "the": {"type": "array", "items": {"type": "object", "required": ["title", "text"],
                                                                         "properties": {"title": {"type": "string"}, "text": {"type": "string"}}}},
                                      "mindmap": {"type": "object", "properties": {"root": {"type": "string"}, "branches": {"type": "array", "items": {
                                          "type": "object", "properties": {"label": {"type": "string"}, "children": {"type": "array", "items": leaf}}}}}},
                                      "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "1200s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
