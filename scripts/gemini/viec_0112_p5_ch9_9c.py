#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 5 ch.IX 9C (Chứng minh hệ thức tích bằng tam giác đồng dạng), luật 30/11.

Claude chốt: bố cục bài (khớp TM phiếu 5, 15 dòng), đề gốc, ĐÁP ÁN + cặp tam giác + căn cứ từng góc (đã kiểm
số bằng storage/preview/ch9-p5-0112/kiem_so.py), TikZ. Gemini viết: đề LaTeX, phương án nhiễu, lời giải đi thi,
lời giải điền khuyết 2 ví dụ, sơ đồ tư duy, lời dặn GV.
  .venv/bin/python scripts/gemini/viec_0112_p5_ch9_9c.py → .venv/bin/python scripts/gemini/tho.py --mot dung-0112-p5-ch9-9c
scripts/dung_phieu_5_ch9_9c.py đọc lại storage/gemini/xong/dung-0112-p5-ch9-9c.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/phieu-5-ch9-9c.json"
ID = "dung-0112-p5-ch9-9c"

P = r'''Bạn viết CHỮ cho phiếu bài tập Hình học lớp 9 (lớp học sinh yếu–trung bình, chương IX, buổi "Chứng minh hệ thức tích bằng tam giác đồng dạng"). KHÔNG chạy lệnh, KHÔNG mở file. Mọi đáp án, cặp tam giác đồng dạng, căn cứ từng góc đã được kiểm bằng tọa độ — bám ĐÚNG, không đổi cách giải, không thêm ý.

## Luật soạn (bắt buộc)
1. Câu NB (Bài 1–8, 12, 13): câu hỏi ngắn, tự đủ, nhắc KIẾN THỨC TỔNG QUÁT. Dạng trắc nghiệm 4 phương án (trường "options", 4 chuỗi KHÔNG có chữ "A." "B." ở đầu; "answer" là một chữ A/B/C/D) — trừ Bài 7 là Đúng/Sai (trường "dung_sai" = danh sách 1 khẳng định, "answer" = "Đúng" hoặc "Sai", "options" = []). KHÔNG viết A–D trong "statement". Statement bắt đầu bằng "[NB] ". Phương án nhiễu hợp lí (lỗi HS hay mắc: sai thứ tự đỉnh, nhân sai chéo), đúng 1 phương án đúng, rải đáp án đúng ở các vị trí khác nhau (không dồn một chữ).
2. Bài TH/VD (Bài 9, 10, 11, 14, 15): statement = CHỈ ĐỀ, bắt đầu bằng "[TH] " hoặc "[VD] ", chép đúng đề gốc tôi đưa (đã bỏ ý khác), không gợi ý, không chia ý a) b), không nhắc "Hình". Học sinh tự vẽ hình. Mở bằng "Cho …" hoặc "Xét …" đều được.
3. Lời giải (solution) mọi bài: trình bày như đi thi, gọn. Nhịp: nêu cấu hình → căn cứ ngắn trong ngoặc → kết quả. Mỗi bước một dòng, nối dòng bằng [[br]]. Khuôn chứng minh đồng dạng:
   "Xét $\triangle … $ và $\triangle …$ có:[[br]]$\widehat{…} = \widehat{…} = 90^\circ$ (…)[[br]]$\widehat{…}$ chung[[br]]$\Rightarrow \triangle … \backsim \triangle …$ (g.g)[[br]]$\Rightarrow \dfrac{…}{…} = \dfrac{…}{…}$\rule[-1.2ex]{0pt}{3.7ex}[[br]]$\Rightarrow … \cdot … = … \cdot …$."
   Câu cuối "Vậy …" MỘT lần. Câu NB trắc nghiệm: 1–2 dòng căn cứ rồi "Vậy chọn X." (X là chữ của đáp án đúng). Câu Đúng/Sai: căn cứ rồi "Vậy khẳng định \textbf{Đúng}."
   CẤM: dấu ⇔ và \Leftrightarrow; các từ "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy"; dấu ";" nối bước; văn nói; chữ in hoa để nhấn; KHÔNG dùng hệ thức lượng trong tam giác vuông trực tiếp (phải qua tam giác đồng dạng).
   Dòng có \dfrac thì thêm \rule[-1.2ex]{0pt}{3.7ex} cuối dòng. Kí hiệu đồng dạng: \backsim. Tích: \cdot. Góc: \widehat{ABC}. Độ: 90^\circ. Số thập phân: 2{,}5.
4. Hai VÍ DỤ (Ví dụ 1, Ví dụ 2) là bài giải mẫu ĐIỀN KHUYẾT: "solution" là phần sau chữ "Lời giải" (không ghi chữ "Lời giải", không mở đầu bằng [[br]]). Chỉ in sẵn KHUNG câu ("Xét", "có", "(", ")", "nên", "cùng chắn cung", "Vậy", dấu =, \Rightarrow). KHOÉT thành ô [[fill:đáp án]]: căn cứ/tên định lí (vd [[fill:góc nội tiếp chắn nửa đường tròn]], [[fill:góc chung]], [[fill:cùng chắn cung PD]]), tên góc/tam giác phải chọn ($[[fill:\triangle INC]]$, $[[fill:\widehat{INC}]]$), số đo ($[[fill:90^\circ]]$), tỉ số, kết luận. Mỗi dòng ≥ 2 ô (dòng mở đầu ngắn "Xét …:" được 1 ô). Dòng nào có ≥ 3 ô liền nhau thì tách dòng. Ví dụ 1: 12–15 ô. Ví dụ 2: 16–20 ô. Ô trong công thức đặt TRONG $…$; ô là chữ đặt NGOÀI $…$; không lồng $ trong [[fill:…]]. Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại. Câu "Vậy …" có ô.
5. JSON hợp lệ (gạch chéo ngược LaTeX nhân đôi trong JSON). Không bịa nguồn, KHÔNG ghi [[nguon:…]] (tôi tự gắn).

## Nội dung từng bài (đáp án Claude đã chốt)

### Bài 1 (NB, trắc nghiệm, có Hình 1 sẵn: đường tròn (O), góc nội tiếp BAC chắn cung BC tô màu, cung BC có số đo 120°)
Đề: góc nội tiếp $\widehat{BAC}$ trong Hình 1 chắn cung $BC$ có số đo $120^\circ$. Hỏi số đo góc $\widehat{BAC}$. Đáp án đúng $60^\circ$ (bằng nửa số đo cung bị chắn). Nhiễu: $30^\circ$, $120^\circ$, $240^\circ$.

### Bài 2 (NB) — kiến thức: tỉ số đồng dạng và hệ thức tích
Ý câu: Cho $\triangle ABC \backsim \triangle MNP$. Hệ thức nào đúng? Đáp án: $AB \cdot MP = AC \cdot MN$ (từ $\dfrac{AB}{MN} = \dfrac{AC}{MP}$). Lời giải nêu dãy tỉ số $\dfrac{AB}{MN} = \dfrac{AC}{MP} = \dfrac{BC}{NP}$ rồi nhân chéo. Nhiễu: $AB \cdot AC = MN \cdot MP$; $AB \cdot MN = AC \cdot MP$; $AB \cdot NP = BC \cdot MP$.

### Bài 3 (NB) — kiến thức: từ hệ thức tích chọn cặp tam giác
Ý câu: Muốn chứng minh $AB \cdot AC = AD \cdot AE$, ta chứng minh cặp tam giác nào đồng dạng? Đáp án: $\triangle ABD \backsim \triangle AEC$ (vì $\dfrac{AB}{AE} = \dfrac{AD}{AC}$). Nhiễu: $\triangle ABC \backsim \triangle ADE$; $\triangle ABD \backsim \triangle ACE$; $\triangle ABE \backsim \triangle ACD$. (Kiểm: $\triangle ABD \backsim \triangle ACE$ cho $AB\cdot AE = AC\cdot AD$, sai; $\triangle ABE \backsim \triangle ACD$ cho $AB\cdot AD=AC\cdot AE$, sai; $\triangle ABC\backsim\triangle ADE$ cho $AB\cdot AE = AD\cdot AC$, sai.)

### Bài 4 (NB) — kiến thức: trường hợp đồng dạng góc–góc
Ý câu: Hai tam giác đồng dạng theo trường hợp góc – góc khi nào? Đáp án: hai góc của tam giác này lần lượt bằng hai góc của tam giác kia. Nhiễu: chỉ một góc bằng nhau; hai cạnh tương ứng bằng nhau; một góc bằng nhau và một cạnh bằng nhau.

### Bài 5 (NB) — kiến thức: đồng dạng của hai tam giác vuông
Ý câu: Hai tam giác vuông đồng dạng với nhau nếu có thêm điều kiện nào? Đáp án: một góc nhọn của tam giác này bằng một góc nhọn của tam giác kia. Nhiễu: một cạnh góc vuông bằng nhau; chu vi bằng nhau; cạnh huyền bằng nhau.

### Bài 6 (NB) — kiến thức: đồng dạng suy ra hệ thức có bình phương
Ý câu: Cho $\triangle MAB \backsim \triangle MCA$. Hệ thức nào đúng? Đáp án: $MA^2 = MB \cdot MC$ (vì $\dfrac{MA}{MC} = \dfrac{MB}{MA}$). Nhiễu: $MB^2 = MA \cdot MC$; $MC^2 = MA \cdot MB$; $MA^2 = AB \cdot AC$.

### Bài 7 (NB, Đúng/Sai) — kiến thức: góc nội tiếp chắn nửa đường tròn
Khẳng định: "Cho $MN$ là một đường kính của đường tròn $(O)$ và $P$ là một điểm thuộc $(O)$ khác $M$, $N$. Khi đó $\widehat{MPN} = 90^\circ$." Đáp án Đúng (góc nội tiếp chắn nửa đường tròn). statement: "[NB] Xét tính Đúng/Sai của khẳng định sau:".

### Bài 8 (NB) — kiến thức: hai góc nội tiếp cùng chắn một cung
Ý câu: Tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Góc nào bằng $\widehat{DAC}$? Đáp án $\widehat{DBC}$ (cùng chắn cung $DC$). Nhiễu: $\widehat{DCA}$, $\widehat{ABD}$, $\widehat{BDC}$. (Kiểm: $\widehat{ABD}$ chắn cung $AD$, $\widehat{BDC}$ chắn cung $BC$, $\widehat{DCA}$ chắn cung $DA$.)

### Ví dụ 1 (mẫu cho nhóm TH) — đề (đã có, tôi tự in): đường tròn (O), dây AB không là đường kính, đường kính IK ⊥ AB tại N, I thuộc cung lớn AB, M thuộc cung lớn AB, MK cắt AB tại D, IM cắt đường thẳng AB tại C. Chứng minh $IM \cdot IC = IN \cdot IK$.
Cách giải (chốt): $\widehat{IMK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$, $IK$ là đường kính). $\widehat{INC} = 90^\circ$ ($IK \perp AB$ tại $N$). Xét $\triangle IMK$ và $\triangle INC$: $\widehat{IMK} = \widehat{INC} = 90^\circ$, $\widehat{MIK} = \widehat{NIC}$ (góc chung) ⇒ $\triangle IMK \backsim \triangle INC$ (g.g) ⇒ $\dfrac{IM}{IN} = \dfrac{IK}{IC}$ ⇒ $IM \cdot IC = IN \cdot IK$. Vậy $IM \cdot IC = IN \cdot IK$.

### Bài 9 (TH) — đề gốc (Ngôi Sao HK1 2024–2025, chỉ lấy ý b, ý "OA ⊥ BC" đưa vào giả thiết):
"Cho hai tiếp tuyến $AB$, $AC$ của đường tròn $(O)$ ($B$, $C$ là hai tiếp điểm). $AO$ cắt $BC$ tại $H$. Vẽ đường kính $BD$. Biết $OA \perp BC$ tại $H$. Chứng minh $\triangle DBC \backsim \triangle BAH$."
Cách giải (chốt): $\widehat{BCD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). $\widehat{BHA} = 90^\circ$ ($OA \perp BC$ tại $H$). $AB$ là tiếp tuyến tại $B$ nên $AB \perp OB$, $\triangle ABO$ vuông tại $B$: $\widehat{BAO} + \widehat{BOA} = 90^\circ$. $\triangle OBH$ vuông tại $H$: $\widehat{OBH} + \widehat{BOH} = 90^\circ$. Nên $\widehat{OBH} = \widehat{BAO}$, tức $\widehat{DBC} = \widehat{BAH}$ ($D$ thuộc tia $BO$, $H$ thuộc $BC$ và $AO$). Xét $\triangle DBC$ và $\triangle BAH$: $\widehat{DCB} = \widehat{BHA} = 90^\circ$, $\widehat{DBC} = \widehat{BAH}$ ⇒ $\triangle DBC \backsim \triangle BAH$ (g.g).

### Bài 10 (TH) — đề gốc (thi thử vào 10 Quốc Oai lần 2, 2024–2025, Câu 4; đã bỏ ý khác):
"Cho nửa đường tròn $(O)$ đường kính $AB$, kẻ tiếp tuyến $Ax$ cùng phía với nửa đường tròn. Trên tia $Ax$ lấy điểm $C$ sao cho $AC = AB$. Gọi $D$ là giao điểm của $BC$ với nửa đường tròn $(O)$. Lấy điểm $M$ bất kì thuộc đoạn thẳng $AD$. Kẻ $MH$ vuông góc với $AB$ tại $H$. Chứng minh $AD \cdot AM = AH \cdot AB$."
Cách giải (chốt): $\widehat{ADB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). Xét $\triangle AHM$ và $\triangle ADB$: $\widehat{AHM} = \widehat{ADB} = 90^\circ$, $\widehat{HAM} = \widehat{DAB}$ (góc chung) ⇒ $\triangle AHM \backsim \triangle ADB$ (g.g) ⇒ $\dfrac{AH}{AD} = \dfrac{AM}{AB}$ ⇒ $AD \cdot AM = AH \cdot AB$.

### Ví dụ 2 (mẫu cho nhóm VD) — đề (đã có): $\triangle ABC$ nhọn nội tiếp $(O)$, $P$ thuộc cung nhỏ $AC$, $D$, $E$ là chân đường vuông góc kẻ từ $P$ đến $AC$, $BC$ (trên hình $E$ nằm trên tia đối của tia $CB$). Biết tứ giác $PDEC$ nội tiếp. Chứng minh $PD \cdot AB = PA \cdot DE$.
Cách giải (chốt, đúng thứ tự này):
- Đường tròn ngoại tiếp tứ giác $PDEC$: $\widehat{PED} = \widehat{PCD}$ (hai góc nội tiếp cùng chắn cung $PD$).
- Đường tròn $(O)$: $\widehat{PCA} = \widehat{PBA}$ (hai góc nội tiếp cùng chắn cung $PA$). Mà $\widehat{PCD} = \widehat{PCA}$ ($D$ thuộc đoạn $AC$) nên $\widehat{PED} = \widehat{PBA}$ (1).
- Tứ giác $ABCP$ nội tiếp $(O)$: $\widehat{PAB} + \widehat{PCB} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp). $\widehat{PCE} + \widehat{PCB} = 180^\circ$ (hai góc kề bù). Nên $\widehat{PCE} = \widehat{PAB}$.
- Đường tròn ngoại tiếp tứ giác $PDEC$: $\widehat{PDE} = \widehat{PCE}$ (hai góc nội tiếp cùng chắn cung $PE$). Nên $\widehat{PDE} = \widehat{PAB}$ (2).
- Xét $\triangle PDE$ và $\triangle PAB$: từ (1), (2) ⇒ $\triangle PDE \backsim \triangle PAB$ (g.g) ⇒ $\dfrac{PD}{PA} = \dfrac{DE}{AB}$ ⇒ $PD \cdot AB = PA \cdot DE$. Vậy …

### Bài 11 (VD, đích) — đề gốc (GK2 Nguyễn Bỉnh Khiêm, Long Biên 2024–2025, ý b; bỏ ý a, bỏ đường cao BE không dùng):
"Cho đường tròn $(O; R)$ và dây $BC$ cố định không đi qua tâm. Gọi $A$ là một điểm bất kì trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn ($AB < AC$). Kẻ đường cao $AD$ của tam giác $ABC$ và đường kính $AK$ của đường tròn $(O)$. Chứng minh $AB \cdot AC = AK \cdot AD$."
Cách giải (chốt): $\widehat{ACK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). $\widehat{ADB} = 90^\circ$ ($AD \perp BC$). $\widehat{ABD} = \widehat{AKC}$ (hai góc nội tiếp cùng chắn cung $AC$ của $(O)$; $\widehat{ABD}$ chính là $\widehat{ABC}$). Xét $\triangle ABD$ và $\triangle AKC$: $\widehat{ADB} = \widehat{ACK} = 90^\circ$, $\widehat{ABD} = \widehat{AKC}$ ⇒ $\triangle ABD \backsim \triangle AKC$ (g.g) ⇒ $\dfrac{AB}{AK} = \dfrac{AD}{AC}$ ⇒ $AB \cdot AC = AK \cdot AD$.

### Bài 12 (NB, BTVN, có Hình 4 sẵn: tứ giác $ABCD$ nội tiếp, $\widehat{BAD} = 56^\circ$, góc $\widehat{BCD} = \alpha$)
Đề: tìm $\alpha$. Đáp án $\alpha = 124^\circ$ (tổng hai góc đối của tứ giác nội tiếp bằng $180^\circ$: $\alpha = 180^\circ - 56^\circ$). Nhiễu: $56^\circ$, $34^\circ$, $112^\circ$.

### Bài 13 (NB, BTVN) — kiến thức: hệ thức tích từ tam giác đồng dạng
Ý câu: Tam giác $ABC$ vuông tại $A$, đường cao $AH$, cho biết $\triangle HBA \backsim \triangle ABC$. Hệ thức nào đúng? Đáp án $AB^2 = BH \cdot BC$ (vì $\dfrac{HB}{AB} = \dfrac{BA}{BC}$). Nhiễu: $AB^2 = AH \cdot BC$; $AB^2 = BH \cdot HC$; $AB \cdot BH = AH \cdot BC$.

### Bài 14 (VD, BTVN) — đề gốc (GK2 Ngọc Lâm 2025–2026, mã T901, ý b1; bỏ ý a và ý OA = 3OH):
"Cho đường tròn $(O; R)$ có hai đường kính $AB$ và $CD$ vuông góc với nhau tại $O$. Gọi $I$ là trung điểm của $OB$. Tia $CI$ cắt đường tròn $(O)$ tại $E$. Gọi $H$ là giao điểm của $AE$ và $CD$. Chứng minh $AH \cdot AE = 2R^2$."
Cách giải (chốt): $\widehat{AEB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). $\widehat{AOH} = 90^\circ$ ($AB \perp CD$ tại $O$). Xét $\triangle AOH$ và $\triangle AEB$: $\widehat{AOH} = \widehat{AEB} = 90^\circ$, $\widehat{OAH} = \widehat{EAB}$ (góc chung) ⇒ $\triangle AOH \backsim \triangle AEB$ (g.g) ⇒ $\dfrac{AO}{AE} = \dfrac{AH}{AB}$ ⇒ $AH \cdot AE = AO \cdot AB = R \cdot 2R = 2R^2$.

### Bài 15 (VD, BTVN) — đề gốc (tài liệu Mathtech «Góc ở tâm. Góc nội tiếp», Dạng 2, Bài 6):
"Cho tam giác $ABC$ vuông tại $A$ có $AB < AC$. Vẽ đường tròn tâm $A$ bán kính $AB$ cắt $BC$ tại $D$, cắt $AC$ tại $E$. Chứng minh $DB \cdot CB = EB^2$."
Cách giải (chốt): Trong đường tròn $(A; AB)$: $\widehat{BED}$ là góc nội tiếp, $\widehat{BAD}$ là góc ở tâm, cùng chắn cung $BD$ nên $\widehat{BED} = \dfrac{1}{2}\widehat{BAD}$. $AB = AD$ (cùng bằng bán kính) nên $\triangle ABD$ cân tại $A$: $\widehat{BAD} = 180^\circ - 2\widehat{ABC}$, nên $\widehat{BED} = 90^\circ - \widehat{ABC}$. $\triangle ABC$ vuông tại $A$: $\widehat{ACB} = 90^\circ - \widehat{ABC}$. Nên $\widehat{BED} = \widehat{BCE}$. Xét $\triangle BDE$ và $\triangle BEC$: $\widehat{DBE} = \widehat{EBC}$ (góc chung), $\widehat{BED} = \widehat{BCE}$ ⇒ $\triangle BDE \backsim \triangle BEC$ (g.g) ⇒ $\dfrac{BD}{BE} = \dfrac{BE}{BC}$ ⇒ $DB \cdot CB = EB^2$.

## Thêm
- "mindmap": sơ đồ tư duy cuối buổi, gốc "Hệ thức tích bằng đồng dạng", 3 nhánh (Đổi tích thành tỉ số · Tìm hai cặp góc bằng nhau · Kết luận), mỗi nhánh 2 con; mỗi con có MỘT ô [[blank:1.6cm]] (độ rộng 1.2–2cm) cho HS điền; "dap_an" liệt kê đáp án các ô theo thứ tự, ngăn bằng " · ".
- "ghi_chu_gv": 3 lời dặn GV (chuỗi), mỗi chuỗi 1–2 câu, viết cho GV đọc, không văn nói:
  "luyen_tap_1" (khoảng 20 phút: Bài 1–8 HS làm nhanh, chữa miệng; nhấn Bài 2, 3, 6 là ba chiều đi giữa đồng dạng và hệ thức tích),
  "luyen_tap_2" (khoảng 35 phút: Ví dụ 1 mẫu cho Bài 9–10; Ví dụ 2 mẫu cho Bài 11; HS tự vẽ hình, tự làm như đi thi),
  "tong_ket" (sơ đồ tư duy 2 phút; BTVN Bài 12–15 phiếu riêng khoảng 40 phút; Bài 14, 15 HS tự vẽ hình vào vở).

## Đầu ra JSON
{"bai": [{"label": "Bài 1.", "statement": "...", "options": [...], "answer": "...", "dung_sai": [], "solution": "..."}, … đủ Bài 1 → Bài 15 trừ không có Ví dụ],
 "vidu": [{"label": "Ví dụ 1", "solution": "..."}, {"label": "Ví dụ 2", "solution": "..."}],
 "mindmap": {"root": "...", "branches": [{"label": "...", "children": [{"label": "..."}, {"label": "..."}]}, …], "dap_an": "..."},
 "ghi_chu_gv": {"luyen_tap_1": "...", "luyen_tap_2": "...", "tong_ket": "..."},
 "ghi_chu": "tự đếm số ô mỗi ví dụ; ghi nghi ngờ nếu có"}
Bài TH/VD: "options" = [], "answer" = "", "dung_sai" = [].
'''


def main():
    s = {"type": "string"}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["bai", "vidu", "mindmap", "ghi_chu_gv", "ghi_chu"], "properties": {
        "bai": {"type": "array", "items": {"type": "object", "required": ["label", "statement", "options", "answer", "dung_sai", "solution"],
                                           "properties": {"label": s, "statement": s, "options": {"type": "array", "items": s},
                                                          "answer": s, "dung_sai": {"type": "array", "items": s}, "solution": s}}},
        "vidu": {"type": "array", "items": {"type": "object", "required": ["label", "solution"], "properties": {"label": s, "solution": s}}},
        "mindmap": {"type": "object", "required": ["root", "branches", "dap_an"], "properties": {
            "root": s, "dap_an": s, "branches": {"type": "array", "items": {"type": "object", "required": ["label", "children"], "properties": {
                "label": s, "children": {"type": "array", "items": {"type": "object", "required": ["label"], "properties": {"label": s}}}}}}}},
        "ghi_chu_gv": {"type": "object", "required": ["luyen_tap_1", "luyen_tap_2", "tong_ket"],
                       "properties": {"luyen_tap_1": s, "luyen_tap_2": s, "tong_ket": s}},
        "ghi_chu": s}}, ensure_ascii=False, indent=1))
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
