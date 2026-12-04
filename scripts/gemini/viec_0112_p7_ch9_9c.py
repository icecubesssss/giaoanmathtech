#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 7 chương IX 9C (ôn tập 45′ + kiểm tra chương 45′), luật 30/11.

Hai việc (chạy song song):
  dung-0112-p7-ch9-9c   chữ phiếu ôn tập (KTBC, thẻ ôn, 4 câu NB trắc nghiệm, Bài 5 TH, Ví dụ điền khuyết, 3 bài BTVN)
  dung-0112-kt-ch9-9c   tờ đề kiểm tra chương IX + đáp án, biểu điểm

Claude đã chốt khung (thuyết minh chương IX, phiếu 7 + khung đề KT mục 2b, đổi 3 câu NB sang câu có nguồn
không trùng phiếu 1–6) và đã kiểm số 2000 hình mỗi bài (storage/preview/ch9-p7-0112/kiem_so.py).
  .venv/bin/python scripts/gemini/viec_0112_p7_ch9_9c.py
  .venv/bin/python scripts/gemini/tho.py --mot dung-0112-p7-ch9-9c   (và --mot dung-0112-kt-ch9-9c)
scripts/dung_phieu_7_ch9_9c.py đọc lại storage/gemini/xong/<id>.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/phieu-7-ch9-9c.json"

CHUNG = r'''
## Luật trình bày (bắt buộc, Thầy chốt)
- Lời giải "như đi thi", nhịp: nêu cấu hình (mệnh đề cụt) → $\Rightarrow$ → chuỗi đẳng thức → dừng. Mỗi bước MỘT dòng, nối dòng bằng [[br]].
  Mỗi bước suy luận có căn cứ NGẮN trong ngoặc, ví dụ "(cùng chắn cung $AC$)", "(kề bù)", "(góc nội tiếp chắn nửa đường tròn)".
- Hai tam giác đồng dạng viết: "Xét $\triangle ...$ và $\triangle ...$ có:[[br]]$\widehat{...} = \widehat{...}$ (...)[[br]]$\widehat{...} = \widehat{...}$ (...)[[br]]$\Rightarrow \triangle ... \backsim \triangle ...$ (g.g)". Thứ tự đỉnh tương ứng PHẢI ĐÚNG.
- KHÔNG dùng hệ thức lượng trực tiếp (phải qua tam giác đồng dạng). KHÔNG dùng dấu $\Leftrightarrow$. KHÔNG dùng "Do đó", "Mặt khác", "Như vậy", "Ta thấy".
- Câu kết "Vậy …" đúng MỘT lần ở cuối mỗi lời giải.
- Tứ giác nội tiếp: SGK KNTT chỉ có định lí THUẬN (tứ giác nội tiếp thì tổng hai góc đối bằng $180^\circ$). KHÔNG dùng dấu hiệu đảo, KHÔNG dùng "góc ngoài bằng góc trong đối". Chứng minh bốn điểm cùng thuộc một đường tròn CHỈ bằng khuôn: hai tam giác vuông chung cạnh huyền ⇒ cùng thuộc đường tròn đường kính cạnh huyền (KHÔNG gọi trung điểm, KHÔNG dùng trung tuyến).
- Không văn nói, không giải thích định nghĩa, không chữ thừa ("ăn chắc điểm", "trọn bộ", "chặng", "mẹo"). Không nhắc "Hình N" trong đề bài TH/VD (HS tự vẽ).
- LaTeX: $\widehat{ABC}$, $90^\circ$, $\triangle$, $\backsim$, số thập phân $2{,}5$. Phân số \dfrac và thêm \rule[-1.2ex]{0pt}{3.7ex} ở cuối dòng có \dfrac. JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).
- Mọi đáp số phải đúng (Claude đã kiểm số, dữ kiện đúng ở dưới). Tự giải lại; nghi ngờ gì ghi vào ghi_chu, KHÔNG tự đổi đề.
'''

P_PHIEU = r'''Bạn là giáo viên Toán viết nội dung PHIẾU HỌC TẬP Hình học lớp 9 (lớp học sinh trung bình yếu, tầng C), chương IX
"Đường tròn ngoại tiếp và đường tròn nội tiếp" (SGK Kết nối tri thức tập hai, Bài 27–29). Đây là phiếu 7: buổi 90 phút =
45 phút ôn tập bài hình đề thi vào 10 + 45 phút kiểm tra chương (đề kiểm tra in riêng, KHÔNG viết ở việc này).
KHÔNG chạy lệnh, KHÔNG mở file. Chỉ trả về JSON.
''' + CHUNG + r'''
## Luật phiếu (Thầy chốt 30/11 và 01/12/2026)
- Cả phiếu đi hết Nhận biết (NB) → hết Thông hiểu (TH) → Vận dụng (VD). Mỗi bài MỘT mức.
- Câu NB = nhắc kiến thức TỔNG QUÁT, tự đủ, dạng TRẮC NGHIỆM 4 phương án: viết "statement" (câu dẫn, KHÔNG chứa A. B. C. D.)
  + "options" (đúng 4 chuỗi, không ghi chữ A./B. ở đầu, mỗi phương án ngắn ≤ 45 kí tự, kết thúc bằng dấu chấm) + "answer" (A/B/C/D).
  Phương án nhiễu phải là lỗi HS hay mắc, không vô lí. "solution" của câu NB: 1–2 dòng nêu căn cứ rồi "Vậy chọn X."
- Bài TH, VD: CHỈ ĐỀ (không gợi ý, không chia ý dẫn bước, không nhắc hình). HS tự vẽ hình. Mở đề bằng "Cho …" hoặc "Xét …"
  nhưng KHÔNG viết "Cho hình …".
- Điền khuyết CHỈ có ở Ví dụ mẫu: lời giải in sẵn KHUNG câu, khoét 14–20 ô dạng [[fill:đáp án]]: căn cứ/lí do, tên định lí,
  tên góc/tam giác cần chọn, kết quả trung gian, kết luận. Mỗi dòng có ≥ 2 ô (dòng "Xét …:" mở đầu ngắn được 1 ô). Dòng có
  ≥ 3 ô liền nhau thì tách thành hai dòng. Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại.
  Ô trong công thức đặt TRONG $…$: $\widehat{KED} + [[fill:\widehat{KBD}]] = 180^\circ$. Ô là chữ đặt NGOÀI $…$:
  ([[fill:cùng chắn cung $AC$]] là SAI vì lồng $ trong ô) ⇒ viết (cùng chắn cung $[[fill:AC]]$) hoặc ([[fill:kề bù]]).
  Đáp án trong ô không chứa ] hay |.

## Việc cần viết (mỗi mục là một phần tử của mảng "muc", đúng "label" như dưới)

### label "KTBC" — Kiểm tra bài cũ 3 phút, có hình in sẵn (Claude vẽ):
Hình: đường tròn $(O)$ đường kính $AC$; $B$, $D$ nằm trên đường tròn, $B$ và $D$ ở hai phía của $AC$; tứ giác $ABCD$.
Viết "statement" = 3 câu hỏi miệng đánh số 1) 2) 3) (nối bằng [[br]], mở đầu "Quan sát hình bên, trả lời nhanh:[[br]]"):
1) Góc $\widehat{ABC}$ bằng bao nhiêu độ? Vì sao? 2) Góc nào trên hình bằng góc $\widehat{BAC}$? (gợi: cùng chắn một cung)
3) Tổng $\widehat{BAD} + \widehat{BCD}$ bằng bao nhiêu?
"solution" = ghi chú GV (1–3 dòng): đáp án 3 câu ($90^\circ$ góc nội tiếp chắn nửa đường tròn; $\widehat{BDC}$ cùng chắn cung $BC$; $180^\circ$ tứ giác nội tiếp).

### label "LT" — Một thẻ "Kiến thức cần nhớ" ôn chương IX (title + text), có hình tứ giác nội tiếp $ABCD$ trong $(O)$ do Claude vẽ.
"statement" = tiêu đề thẻ, ví dụ "Ôn tập kiến thức chương IX".
"solution" = nội dung thẻ, 4 mục, mỗi mục bắt đầu bằng \nhanly{…} và cách nhau [[br]], chép sát chữ SGK KNTT, ngắn gọn:
\nhanly{Góc nội tiếp.} số đo bằng nửa số đo cung bị chắn; các góc nội tiếp cùng chắn một cung thì bằng nhau; góc nội tiếp chắn nửa đường tròn là góc vuông.
\nhanly{Tam giác vuông.} tam giác vuông nội tiếp đường tròn đường kính là cạnh huyền ⇒ hai tam giác vuông chung cạnh huyền thì bốn đỉnh cùng thuộc đường tròn đường kính là cạnh huyền chung.
\nhanly{Tứ giác nội tiếp.} trong một tứ giác nội tiếp, tổng số đo hai góc đối nhau bằng $180^\circ$ (chỉ định lí thuận).
\nhanly{Hệ thức tích.} muốn có $MA\cdot MB = MC\cdot MD$ thì đổi thành $\dfrac{MA}{MC} = \dfrac{MD}{MB}$ và chứng minh hai tam giác đồng dạng chứa các cạnh đó.
Cuối thẻ: [[br]]\textit{(SGK Toán 9 tập hai, Bài 27--29)}

### label "Bài 1." — NB trắc nghiệm (có hình in sẵn: tứ giác $ABCD$ nội tiếp, ghi $57^\circ$ ở góc $B$, $93^\circ$ ở góc $C$).
Đề gốc: "Tính số đo các góc chưa biết của tứ giác $ABCD$ nội tiếp đường tròn trong hình bên, biết $\widehat B = 57^\circ$, $\widehat C = 93^\circ$."
Chuyển thành trắc nghiệm: "Số đo hai góc $\widehat{A}$, $\widehat{D}$ lần lượt là" — đáp án đúng $\widehat A = 87^\circ$, $\widehat D = 123^\circ$.
Nhiễu gợi ý: $123^\circ$ và $87^\circ$ (đảo cặp đối); $93^\circ$ và $57^\circ$ (nhầm hai góc đối bằng nhau); $33^\circ$ và $87^\circ$.
Câu dẫn nhắc "(xem hình bên)".

### label "Bài 2." — NB trắc nghiệm, câu tự soạn (kiến thức: bốn điểm cùng thuộc một đường tròn):
"Khi bài cho hai góc vuông, ta thường chứng minh bốn điểm cùng thuộc một đường tròn bằng cách nào? Đường tròn đó có đường kính là đoạn nào?"
Đáp án: chỉ ra hai tam giác vuông có chung cạnh huyền; bốn điểm thuộc đường tròn đường kính là cạnh huyền chung.
Viết thành câu trắc nghiệm tổng quát (ví dụ dẫn: "Hai tam giác $ABC$ vuông tại $B$ và $ADC$ vuông tại $D$ có chung cạnh $AC$. Khẳng định nào đúng?"),
phương án nhiễu: đường kính $BD$; tâm là giao điểm $AC$ và $BD$; chỉ khi $AB = AD$ …

### label "Bài 3." — NB trắc nghiệm, câu tự soạn (kiến thức: chứng minh hệ thức tích):
"Muốn chứng minh hệ thức tích $PQ \cdot RN = PM \cdot RS$, ta cần chứng minh cặp tam giác nào đồng dạng?" Đáp án $\triangle PQM \backsim \triangle RSN$
(vì $PQ \cdot RN = PM \cdot RS$ ⇔ $\dfrac{PQ}{RS} = \dfrac{PM}{RN}$, viết trong lời giải KHÔNG dùng dấu ⇔: "đổi thành tỉ lệ thức").
Nhiễu: $\triangle PQR \backsim \triangle MNS$; $\triangle PQN \backsim \triangle RSM$; $\triangle QPM \backsim \triangle RNS$ (sai thứ tự). Kiểm kĩ chỉ MỘT đáp án đúng.

### label "Bài 4." — NB trắc nghiệm, câu tự soạn (góc nội tiếp cùng chắn một cung):
"Khi đã chứng minh được tứ giác $ABCD$ nội tiếp, ta có thể suy ra ngay hai góc nào bằng nhau nhờ cùng chắn cung $CD$?"
Phương án: $\widehat{BAC}$ và $\widehat{BDC}$; $\widehat{DAC}$ và $\widehat{DBC}$; $\widehat{ABD}$ và $\widehat{ACD}$; $\widehat{ADB}$ và $\widehat{ACB}$. Đáp án B.

### label "Bài 5." — TH (một bài hai ý cùng mức TH), HS tự vẽ, đề tuyển sinh 10 Hà Nội 2026–2027 (bỏ điểm $F$, $M$ và ý $\widehat{EMH}$):
"Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$) nội tiếp đường tròn tâm $O$, đường kính $BC$. Lấy điểm $H$ thuộc đoạn thẳng $AB$ sao cho $HB > HA$
($H$ khác $A$). Kẻ đường thẳng qua $H$ vuông góc với đường thẳng $BC$ tại điểm $D$ và cắt đường thẳng $AC$ tại điểm $E$.[[br]]
a) Chứng minh bốn điểm $A$, $H$, $D$, $C$ cùng thuộc một đường tròn.[[br]]b) Chứng minh $AE \cdot BC = EH \cdot AB$."
Dữ kiện đã kiểm số: $D$ thuộc đoạn $BC$; $A$ nằm giữa $E$ và $C$ (E trên tia đối của tia $AC$); $H$ nằm giữa $E$ và $D$.
Lời giải: a) $\widehat{HAC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn, hoặc vì $\triangle ABC$ vuông tại $A$), $\widehat{HDC} = 90^\circ$ ($HD \perp BC$) ⇒ $\triangle HAC$, $\triangle HDC$ vuông chung cạnh huyền $HC$ ⇒ $A$, $H$, $D$, $C$ cùng thuộc đường tròn đường kính $HC$.
b) $\widehat{EAH} = 90^\circ$ (kề bù với $\widehat{HAC}$). $\triangle EDC$ vuông tại $D$ ⇒ $\widehat{AEH} = 90^\circ - \widehat{ACB}$; $\triangle ABC$ vuông tại $A$ ⇒ $\widehat{ABC} = 90^\circ - \widehat{ACB}$ ⇒ $\widehat{AEH} = \widehat{ABC}$.
Xét $\triangle AEH$ và $\triangle ABC$: $\widehat{EAH} = \widehat{BAC} = 90^\circ$, $\widehat{AEH} = \widehat{ABC}$ ⇒ $\triangle AEH \backsim \triangle ABC$ (g.g) ⇒ $\dfrac{AE}{AB} = \dfrac{EH}{BC}$ ⇒ $AE \cdot BC = EH \cdot AB$.
"statement" = đúng đề trên (giữ a), b) như đề gốc, KHÔNG thêm gợi ý). "solution" = lời giải đủ hai ý.

### label "Ví dụ 1" — Ví dụ mẫu mức VD (GV giảng), có hình in sẵn, đề tuyển sinh 10 Hà Nội 2025–2026 (bỏ điểm $S$ và hệ thức $AB\cdot AC = AE\cdot AS$):
"statement": "Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Đường cao $AD$ của tam giác $ABC$ cắt đường tròn $(O)$ tại điểm $E$ ($E$ khác $A$). Gọi $K$ là chân đường vuông góc kẻ từ $E$ đến đường thẳng $AB$. Chứng minh bốn điểm $E$, $D$, $B$, $K$ cùng thuộc một đường tròn và $EA$ là tia phân giác của góc $\widehat{CEK}$."
Dữ kiện đã kiểm số (2000 hình): $B$ luôn nằm giữa $A$ và $K$; $D$ nằm giữa $A$ và $E$; $\widehat{KED} + \widehat{KBD} = 180^\circ$ (KHÔNG phải bằng nhau).
Lời giải đúng (viết thành khung điền khuyết 14–20 ô, hai phần "Bước 1." và "Bước 2." mỗi phần mở bằng chữ đậm \textbf{Bước 1.} … ):
Bước 1: $AD \perp BC$ ⇒ $\widehat{EDB} = 90^\circ$; $EK \perp AB$ ⇒ $\widehat{EKB} = 90^\circ$ ⇒ $\triangle EDB$, $\triangle EKB$ vuông chung cạnh huyền $EB$ ⇒ $E$, $D$, $B$, $K$ cùng thuộc đường tròn đường kính $EB$.
Bước 2: tứ giác $EDBK$ nội tiếp ⇒ $\widehat{KED} + \widehat{KBD} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp).
$\widehat{KBD} + \widehat{ABC} = 180^\circ$ (kề bù, vì $B$ nằm giữa $A$ và $K$) ⇒ $\widehat{KED} = \widehat{ABC}$, tức $\widehat{AEK} = \widehat{ABC}$.
Trong $(O)$: $\widehat{AEC} = \widehat{ABC}$ (hai góc nội tiếp cùng chắn cung $AC$) ⇒ $\widehat{AEK} = \widehat{AEC}$.
Vậy $EA$ là tia phân giác của góc $\widehat{CEK}$.
"solution" = CHỈ phần lời giải điền khuyết (không ghi chữ "Lời giải", không bắt đầu bằng [[br]]).

### label "Bài 6." — BTVN, TH, HS tự vẽ (SGK Luyện tập chung sau Bài 28, Ví dụ 1):
"Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, tâm $O$ nằm trong tam giác. Biết $\widehat{OAB} = 30^\circ$, $\widehat{OAC} = 40^\circ$. Tính số đo các góc $\widehat{ABC}$ và $\widehat{ACB}$."
Lời giải: $\triangle OAB$ cân tại $O$ ($OA = OB$) ⇒ $\widehat{OBA} = 30^\circ$ ⇒ $\widehat{AOB} = 120^\circ$ ⇒ $\widehat{ACB} = \dfrac{1}{2}\widehat{AOB} = 60^\circ$ (góc nội tiếp và góc ở tâm cùng chắn cung $AB$).
Tương tự $\widehat{AOC} = 100^\circ$ ⇒ $\widehat{ABC} = 50^\circ$. Vậy $\widehat{ABC} = 50^\circ$, $\widehat{ACB} = 60^\circ$.

### label "Bài 7." — BTVN, VD, HS tự vẽ (GK2 THCS Lê Ngọc Hân 2025–2026, ý b; ý a đưa vào giả thiết, bỏ hệ thức $KD\cdot KM$ và ý c):
"Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp đường tròn $(O)$, các đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$. Gọi $K$ là giao điểm của hai đường thẳng $BC$ và $EF$. Biết bốn điểm $A$, $F$, $D$, $C$ cùng thuộc một đường tròn. Chứng minh $FB$ là tia phân giác của góc $\widehat{DFK}$."
Dữ kiện đã kiểm số: $F$ nằm giữa $E$ và $K$; $K$ nằm trên tia đối của tia $BC$; tia $FB$ nằm giữa hai tia $FD$, $FK$.
Lời giải: tứ giác $AFDC$ nội tiếp ⇒ $\widehat{AFD} + \widehat{ACD} = 180^\circ$; $\widehat{AFD} + \widehat{BFD} = 180^\circ$ (kề bù) ⇒ $\widehat{BFD} = \widehat{ACB}$.
$\widehat{BFC} = \widehat{BEC} = 90^\circ$ ⇒ $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính $BC$ ⇒ tứ giác $BFEC$ nội tiếp ⇒ $\widehat{BFE} + \widehat{BCE} = 180^\circ$; $\widehat{BFE} + \widehat{AFE} = 180^\circ$ (kề bù) ⇒ $\widehat{AFE} = \widehat{ACB}$.
$\widehat{BFK} = \widehat{AFE}$ (đối đỉnh) ⇒ $\widehat{BFK} = \widehat{BFD}$. Vậy $FB$ là tia phân giác của góc $\widehat{DFK}$.

### label "Bài 8." — BTVN, VD, HS tự vẽ (HK2 THCS Phan Đình Phùng, Đà Nẵng, 2025–2026, ý b; ý a đưa vào giả thiết):
"Cho tam giác $ABC$ ($AB < AC$) có ba góc nhọn nội tiếp đường tròn $(O)$. Các đường cao $AI$ và $BE$ của tam giác $ABC$ cắt nhau tại $H$. Tia $AI$ cắt đường tròn $(O)$ tại điểm $F$ ($F$ khác $A$). Biết bốn điểm $A$, $B$, $I$, $E$ cùng thuộc một đường tròn. Chứng minh tam giác $BHF$ cân."
Dữ kiện đã kiểm số: $I$ nằm giữa $H$ và $F$; $BH = BF$.
Lời giải (dùng giả thiết bốn điểm): trong đường tròn qua $A$, $B$, $I$, $E$: $\widehat{IBE} = \widehat{IAE}$ (cùng chắn cung $IE$), tức $\widehat{HBI} = \widehat{FAC}$.
Trong $(O)$: $\widehat{FBC} = \widehat{FAC}$ (cùng chắn cung $FC$), tức $\widehat{FBI} = \widehat{FAC}$ ⇒ $\widehat{HBI} = \widehat{FBI}$.
Xét $\triangle BIH$ và $\triangle BIF$: $\widehat{BIH} = \widehat{BIF} = 90^\circ$, $BI$ chung, $\widehat{HBI} = \widehat{FBI}$ ⇒ $\triangle BIH = \triangle BIF$ (g.c.g) ⇒ $BH = BF$. Vậy $\triangle BHF$ cân tại $B$.

## Đầu ra JSON
{"muc": [{"label": "KTBC", "statement": "...", "options": [], "answer": "", "solution": "..."}, … đủ 11 mục theo thứ tự trên], "ghi_chu": "..."}
Mục không có trắc nghiệm để "options": [] và "answer": "". Trong "ghi_chu" ghi số ô [[fill:]] của Ví dụ 1 và mọi nghi ngờ.
'''

P_KT = r'''Bạn là giáo viên Toán viết ĐỀ KIỂM TRA CHƯƠNG IX (45 phút, thang 10) Hình học lớp 9 tầng C (học sinh trung bình yếu), SGK Kết nối
tri thức tập hai Bài 27–29, kèm ĐÁP ÁN + BIỂU ĐIỂM chi tiết. KHÔNG chạy lệnh, KHÔNG mở file. Chỉ trả về JSON.
''' + CHUNG + r'''
## Luật đề kiểm tra chương (quy chuẩn §12)
- Ma trận đã chốt: NB 4,0 – TH 4,0 – VD 2,0 điểm; đủ 3 hình thức: Phần I trắc nghiệm 2,0đ (4 câu × 0,5đ); Phần II trả lời ngắn 1,0đ (2 câu × 0,5đ);
  Phần III tự luận 7,0đ. Xếp câu dễ → khó. Đề HS KHÔNG ghi mức, KHÔNG ghi nguồn.
- Đáp án: từng bước có điểm ở cuối dòng dạng " \hfill \textit{(0,25đ)}". Tổng điểm từng câu phải khớp đúng điểm câu đó. Bài hình tự luận có 0,5đ vẽ hình (Câu 8).

## Các câu (đề gốc đã chọn, Claude đã kiểm số)
Câu 1 (TN, NB, 0,5đ) — đề tham khảo HK1 MT203 câu 11, có hình in sẵn (đường tròn tâm $O$ đường kính $AB$, $C$ trên đường tròn):
"Trong hình bên, $AB$ là đường kính của đường tròn $(O)$, điểm $C$ thuộc đường tròn. Góc $\widehat{ACB}$ là" — Góc vuông / Góc tù / Góc nhọn / Góc bẹt. Đáp án A (góc nội tiếp chắn nửa đường tròn).
Câu 2 (TN, NB, 0,5đ) — tài liệu Mathtech «Góc nội tiếp» Dạng 1 Bài 5, có hình in sẵn ($X$, $Y$, $Z$, $M$, $N$ cùng nằm trên một đường tròn, $X$, $Y$, $Z$ cùng nằm trên cung lớn $MN$):
"Một huấn luyện viên cho cầu thủ tập sút bóng vào cầu môn $MN$. Nếu bóng đặt ở điểm $X$ thì $\widehat{MXN}$ gọi là góc sút từ vị trí $X$. Trong hình bên, $X$, $Y$, $Z$, $M$, $N$ cùng nằm trên một đường tròn. So sánh các góc sút $\widehat{MXN}$, $\widehat{MYN}$, $\widehat{MZN}$." Đáp án: ba góc bằng nhau (góc nội tiếp cùng chắn cung $MN$). Tự viết 4 phương án (đúng ở vị trí C), nhiễu hợp lí.
Câu 3 (TN, NB, 0,5đ) — đề cương GK1 THCS Vạn Phúc 2024–2025, Dạng 5 Bài 1: "Cho tam giác $ABC$ vuông tại $A$ có $AB = 5$ cm, $AC = 12$ cm. Bán kính đường tròn đi qua ba điểm $A$, $B$, $C$ bằng" — $6{,}5$ cm (đáp án B); nhiễu $13$ cm, $8{,}5$ cm, $6$ cm. Đáp án: $BC = 13$ cm (Pythagore), tâm là trung điểm cạnh huyền, $R = 6{,}5$ cm.
Câu 4 (TN, TH, 0,5đ) — SGK 9.38: "Cho tứ giác $ABCD$ nội tiếp một đường tròn có $\widehat{A} - \widehat{C} = 100^\circ$. Khẳng định nào sau đây là đúng?" A. $\widehat A = 80^\circ$. B. $\widehat C = 80^\circ$. C. $\widehat B + \widehat D = 100^\circ$. D. $\widehat A = 140^\circ$. Đáp án D ($\widehat A + \widehat C = 180^\circ$ ⇒ $\widehat A = 140^\circ$, $\widehat C = 40^\circ$).
Câu 5 (trả lời ngắn, NB, 0,5đ) — GK2 THCS Chương Dương 2025–2026 Bài IV.1, có hình in sẵn (cửa hình chữ nhật $ABCD$ nội tiếp đường tròn, $A$, $D$ ở trên, $B$, $C$ ở dưới):
"Người ta muốn xây dựng cổng một ngôi nhà có dạng đường tròn ngoại tiếp một hình chữ nhật (hình bên). Nếu cửa ra vào hình chữ nhật $ABCD$ có $AB = 2$ m và $BC = 1{,}2$ m thì diện tích hình tròn đó bằng bao nhiêu mét vuông? (lấy $\pi \approx 3{,}14$, làm tròn kết quả đến chữ số thập phân thứ hai)". Đáp số $\approx 4{,}27$ m² ($AC^2 = 5{,}44$, $R^2 = 1{,}36$, $S = 3{,}14\cdot 1{,}36 = 4{,}2704$).
Câu 6 (trả lời ngắn, NB, 0,5đ) — tài liệu Mathtech «Tứ giác nội tiếp» Dạng 1 Bài 2: "Cho tứ giác $ABCD$ nội tiếp đường tròn có $\widehat{A} = 83^\circ$, $\widehat{B} = 74^\circ$. Tính số đo các góc $\widehat C$, $\widehat D$." Đáp số $\widehat C = 97^\circ$, $\widehat D = 106^\circ$.
Câu 7 (tự luận 2,0đ) — đề cương GK1 THCS Vạn Phúc 2024–2025 Dạng 5 Bài 5: "Cho đường tròn tâm $O$, đường kính $AB$ và một dây $AC$ bằng bán kính của đường tròn." a) (1,0đ, NB) Tính số đo góc $\widehat{ACB}$. b) (1,0đ, TH) Tính số đo các góc $\widehat{CAB}$ và $\widehat{ABC}$.
Đáp án: a) $\widehat{ACB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). b) $OA = OC = AC = R$ ⇒ $\triangle OAC$ đều ⇒ $\widehat{CAB} = \widehat{CAO} = 60^\circ$; $\triangle ABC$ vuông tại $C$ ⇒ $\widehat{ABC} = 90^\circ - 60^\circ = 30^\circ$.
Câu 8 (tự luận 5,0đ) — GK2 THCS Nguyễn Du (Hoàn Kiếm) 2024–2025 Bài 4 (bỏ ý tính tổng tỉ số):
"Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O; R)$. Các đường cao $AD$, $BE$, $CF$ của tam giác $ABC$ cắt nhau tại $H$."
a) (1,5đ gồm 0,5đ vẽ hình đến ý a, NB; 1,0đ chứng minh, TH) Chứng minh bốn điểm $A$, $B$, $D$, $E$ cùng thuộc một đường tròn.
b) (1,5đ, TH) Chứng minh $DB \cdot DC = DH \cdot DA$.
c) (2,0đ, VD) Đường thẳng $AO$ cắt đường tròn $(O; R)$ tại điểm $K$ ($K$ khác $A$). Gọi $I$ là giao điểm của hai đường thẳng $HK$ và $BC$. Chứng minh $I$ là trung điểm của đoạn thẳng $BC$.
Lời giải đã kiểm: a) $\widehat{ADB} = \widehat{AEB} = 90^\circ$ ⇒ $\triangle ADB$, $\triangle AEB$ vuông chung cạnh huyền $AB$ ⇒ cùng thuộc đường tròn đường kính $AB$.
b) Xét $\triangle DBH$ và $\triangle DAC$: $\widehat{BDH} = \widehat{ADC} = 90^\circ$; $\widehat{DBH} = \widehat{DAC}$ (cùng phụ $\widehat{ACB}$: trong $\triangle BEC$ vuông tại $E$ và $\triangle ADC$ vuông tại $D$) ⇒ $\triangle DBH \backsim \triangle DAC$ (g.g) ⇒ $\dfrac{DB}{DA} = \dfrac{DH}{DC}$ ⇒ $DB\cdot DC = DH\cdot DA$.
c) $AK$ là đường kính ⇒ $\widehat{ABK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $KB \perp AB$; $CH \perp AB$ ($CF$ là đường cao) ⇒ $KB \parallel CH$.
Tương tự $\widehat{ACK} = 90^\circ$ ⇒ $KC \perp AC$; $BH \perp AC$ ⇒ $KC \parallel BH$. ⇒ tứ giác $BHCK$ là hình bình hành ⇒ hai đường chéo $HK$, $BC$ cắt nhau tại trung điểm mỗi đường ⇒ $I$ là trung điểm $BC$.

## Việc cần viết (mảng "muc", đúng "label")
- "Câu 1." … "Câu 6.": "statement" = câu dẫn đề HS (Câu 1, 2, 5 nhắc "(hình bên)"), "options" = 4 phương án (Câu 1–4; Câu 5, 6 để []), "answer" = chữ cái (Câu 1–4) hoặc đáp số (Câu 5, 6), "solution" = 1–2 dòng giải thích ngắn cho đáp án.
  Câu 5, 6 (trả lời ngắn): statement kết thúc bằng " Trả lời: [[blank:3cm]]" (Câu 6: "Trả lời: $\widehat C = $ [[blank:2cm]], $\widehat D = $ [[blank:2cm]]").
- "Câu 7.": "statement" = "\textbf{(2,0 điểm)} " + đề + "[[br]]a) \textbf{(1,0 điểm)} …[[br]]b) \textbf{(1,0 điểm)} …"; "solution" = đáp án có điểm từng bước (tổng 2,0đ).
- "Câu 8.": "statement" = "\textbf{(5,0 điểm)} " + đề chung + "[[br]]a) \textbf{(1,5 điểm)} …[[br]]b) \textbf{(1,5 điểm)} …[[br]]c) \textbf{(2,0 điểm)} …"; "solution" = đáp án điểm từng bước, mở đầu "Vẽ hình đúng đến ý a. \hfill \textit{(0,5đ)}" (tổng 5,0đ).
- "LUU-Y": "solution" = 3–5 dòng lưu ý chấm (HS giải cách khác đúng vẫn cho đủ điểm; sai thứ tự đỉnh đồng dạng trừ 0,25đ; dùng hệ thức lượng trực tiếp không cho điểm bước đó; không vẽ hình không chấm phần chứng minh hình; thiếu "Vậy" trừ 0,25đ). "statement" = "".
Đầu ra: {"muc": [{"label": "Câu 1.", "statement": "...", "options": [...], "answer": "...", "solution": "..."}, …], "ghi_chu": "..."}
'''


def main():
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["muc", "ghi_chu"], "properties": {
        "muc": {"type": "array", "items": {"type": "object", "required": ["label", "statement", "options", "answer", "solution"],
                                           "properties": {"label": {"type": "string"}, "statement": {"type": "string"},
                                                          "options": {"type": "array", "items": {"type": "string"}},
                                                          "answer": {"type": "string"}, "solution": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    for vid, p in (("dung-0112-p7-ch9-9c", P_PHIEU), ("dung-0112-kt-ch9-9c", P_KT)):
        viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
                "schema": str(SCHEMA.relative_to(REPO)), "prompt": p}
        (REPO / "storage/gemini/hang-doi" / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print("Đã ghi việc", vid)


main()
