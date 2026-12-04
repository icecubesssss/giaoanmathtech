#!/usr/bin/env python3
"""Giao Gemini viết chữ cho phiếu 3 ch.IX 9C dựng lại theo khung Thầy chốt 02/12/2026
(storage/preview/ch9-khung-0212/KHUNG.md): chứng minh bốn điểm cùng thuộc một đường tròn (IX-07, 08, 09)
+ suy ra hai góc bằng nhau, tia phân giác (IX-10). Luật 30/11 (docs/luat-dung-phieu.md).

Claude chốt khung (bài nào, mức nào, nguồn nào, lời giải đúng); Gemini viết chữ:
  - 11 câu NB tự soạn (trắc nghiệm / Đúng-Sai), nhắc kiến thức tổng quát, hai chiều;
  - 2 thẻ lý thuyết "Phương pháp giải" gọn như tài liệu Chủ đề 8;
  - đề LaTeX + lời giải điền khuyết 3 ví dụ (12–20 ô);
  - đề LaTeX + lời giải (Sổ tay GV) 5 bài TH/VD;
  - KTBC 3 câu.
    .venv/bin/python scripts/gemini/viec_0212_p3_ch9_9c.py → python3 scripts/gemini/tho.py --mot dung-0212-p3-ch9-9c
scripts/dung_phieu_3_ch9_9c_0212.py đọc lại storage/gemini/xong/dung-0212-p3-ch9-9c.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/nb-trac-nghiem.json"
ID = "dung-0212-p3-ch9-9c"

P = r'''Bạn viết chữ cho phiếu bài tập Hình học lớp 9 (lớp học sinh YẾU, SGK Kết nối tri thức, Chương IX). Chủ đề phiếu: (Dạng 1) CHỨNG MINH BỐN ĐIỂM CÙNG THUỘC MỘT ĐƯỜNG TRÒN và (Dạng 2) TỪ TỨ GIÁC NỘI TIẾP SUY RA HAI GÓC BẰNG NHAU, TIA PHÂN GIÁC. KHÔNG chạy lệnh, KHÔNG mở file.

Thầy dặn: "trình bày GỌN như tài liệu" — ít chữ thừa, câu ngắn, đúng thuật ngữ SGK.

## Trình bày chung (bắt buộc)
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\perp$, $\Rightarrow$, $(O)$. Mỗi bước một dòng, các dòng nối bằng [[br]]. KHÔNG dùng ⇔ / \Leftrightarrow.
- Cấm chữ: "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy", "Ta có thể", "khuôn", chữ IN HOA để nhấn; không dùng ";" nối hai bước. Dùng "$\Rightarrow$", "nên", "mà", "Vậy".
- Bài hình: luôn nêu "Xét đường tròn …" trước khi nói hai góc nội tiếp cùng chắn một cung; mỗi góc vuông có căn cứ ngắn trong ngoặc hoặc nêu trước (giả thiết vuông góc, đường cao, tiếp tuyến vuông góc với bán kính tại tiếp điểm, góc nội tiếp chắn nửa đường tròn).
- JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON). Ký tự % & # phải viết \% \& \#.

## Việc 1 — 11 câu Nhận biết (ôn kiến thức tổng quát, tự đủ, KHÔNG gắn với hình của bài khác)
Mỗi câu trả về "statement" (bắt đầu bằng "[NB] ", câu hỏi ngắn rõ, KHÔNG ghi A/B/C/D trong statement), "options" (đúng 4 chuỗi ngắn ≤ 60 ký tự, không ghi "A." đầu), "answer" (chữ cái A–D), "solution" (1–2 dòng: căn cứ rồi "Vậy chọn X."). ĐÚNG MỘT phương án đúng; 3 nhiễu là lỗi HS hay mắc; không hai phương án cùng đúng (đọc kĩ cảnh báo ở từng câu). Phân bố chữ đáp án đúng: dùng ĐÚNG chữ ghi ở từng câu.
Câu ghi "ĐÚNG/SAI": "statement" = "[NB] Xét tính Đúng/Sai của khẳng định sau:", "options" = [đúng MỘT chuỗi là khẳng định], "answer" = "Đúng" hoặc "Sai", "solution" = căn cứ + "Vậy khẳng định \textbf{Đúng}." (hoặc Sai).
- "Bài 1." (trắc nghiệm, đáp án đúng ở chữ C) Hai tam giác vuông $ABD$ (vuông tại $A$) và $CBD$ (vuông tại $C$) có chung cạnh huyền $BD$. Bốn điểm $A$, $B$, $C$, $D$ cùng thuộc đường tròn nào? Đúng: đường tròn đường kính $BD$. Nhiễu: đường tròn đường kính $AC$; đường tròn đường kính $AB$; đường tròn tâm $A$ bán kính $AB$.
- "Bài 2." (trắc nghiệm, đáp án đúng ở chữ A) Tứ giác $ABCD$ có $\widehat{A} + \widehat{C} = 180^\circ$. Khẳng định nào sau đây đúng? Đúng: tứ giác $ABCD$ nội tiếp một đường tròn. Nhiễu: $\widehat{A} = \widehat{C}$; $\widehat{A} + \widehat{B} = 180^\circ$; tứ giác $ABCD$ là hình chữ nhật. CẢNH BÁO: KHÔNG dùng nhiễu "$\widehat{B} + \widehat{D} = 180^\circ$" (cũng đúng). Solution: tứ giác có tổng hai góc đối bằng $180^\circ$ thì nội tiếp.
- "Bài 3." ĐÚNG/SAI: "Hai điểm $C$, $D$ nằm cùng phía đối với đường thẳng $AB$ và $\widehat{ACB} = \widehat{ADB}$ thì bốn điểm $A$, $B$, $C$, $D$ cùng thuộc một đường tròn." Đáp án Đúng (tứ giác có hai đỉnh kề cùng nhìn một cạnh dưới hai góc bằng nhau thì nội tiếp).
- "Bài 4." (trắc nghiệm, đáp án đúng ở chữ B) $MA$ là tiếp tuyến của đường tròn $(O)$ tại $A$. Khẳng định nào đúng? Đúng: $MA \perp OA$. Nhiễu: $MA \perp OM$; $MA = OA$; $MA \parallel OA$. Solution: tiếp tuyến vuông góc với bán kính đi qua tiếp điểm.
- "Bài 5." (trắc nghiệm có Hình 1, đáp án đúng ở chữ D) Tứ giác $MNPQ$ nội tiếp đường tròn $(O)$ (Hình 1). Góc nào sau đây bằng $\widehat{MNQ}$? Đúng: $\widehat{MPQ}$ (hai góc nội tiếp cùng chắn cung $MQ$). Nhiễu: $\widehat{MPN}$; $\widehat{NQP}$; $\widehat{PMQ}$ (ba góc này chắn cung khác). Statement phải có "(Hình 1)".
- "Bài 6." (trắc nghiệm, đáp án đúng ở chữ A) Hai điểm $C$, $D$ nằm cùng phía đối với $AB$. Muốn chứng minh $\widehat{ACB} = \widehat{ADB}$ bằng hai góc nội tiếp cùng chắn một cung, ta cần chứng minh điều gì? Đúng: bốn điểm $A$, $B$, $C$, $D$ cùng thuộc một đường tròn. Nhiễu: $AC = BD$; $AB \parallel CD$; tam giác $ACB$ vuông tại $C$.
- "Bài 7." ĐÚNG/SAI: "Nếu hai góc cùng phụ với một góc thứ ba thì hai góc đó bằng nhau." Đáp án Đúng (cùng bằng $90^\circ$ trừ góc thứ ba).
- "Bài 8." (trắc nghiệm, đáp án đúng ở chữ C) Tia $Ox$ nằm giữa hai tia $Oy$ và $Oz$. Tia $Ox$ là tia phân giác của $\widehat{yOz}$ khi nào? Đúng: $\widehat{yOx} = \widehat{xOz}$. Nhiễu: $\widehat{yOx} + \widehat{xOz} = 180^\circ$; $\widehat{yOz} = 90^\circ$; $\widehat{yOx} = \widehat{yOz}$.
- "Bài 12." (bài về nhà; trắc nghiệm, đáp án đúng ở chữ B) Muốn chứng minh tứ giác $MNPQ$ nội tiếp bằng tổng hai góc đối, ta cần chứng minh đẳng thức nào? Đúng: $\widehat{M} + \widehat{P} = 180^\circ$. Nhiễu: $\widehat{M} + \widehat{N} = 180^\circ$; $\widehat{M} = \widehat{P}$; $\widehat{M} + \widehat{P} = 90^\circ$. CẢNH BÁO: KHÔNG dùng "$\widehat{N} + \widehat{Q} = 180^\circ$" (cũng đúng).
- "Bài 13." (bài về nhà; trắc nghiệm, đáp án đúng ở chữ D) Tam giác $OBC$ có $OB = OC$. Khẳng định nào đúng? Đúng: $\widehat{OBC} = \widehat{OCB}$. Nhiễu: $\widehat{OBC} = \widehat{BOC}$; $\widehat{OCB} = 90^\circ$; $\widehat{BOC} = \widehat{OCB}$. Solution: tam giác cân tại $O$ có hai góc ở đáy bằng nhau.
- "Bài 14." (bài về nhà) ĐÚNG/SAI: "Nếu $\widehat{ACB} = \widehat{ADB} = \widehat{AEB} = 90^\circ$ thì năm điểm $A$, $B$, $C$, $D$, $E$ cùng thuộc đường tròn đường kính $AB$." Đáp án Đúng (mỗi tam giác vuông có đỉnh góc vuông thuộc đường tròn đường kính là cạnh huyền $AB$).

## Việc 2 — hai thẻ lý thuyết "Phương pháp giải" (gọn như sách tham khảo)
Trả về "statement" = nội dung thẻ, "options": [], "answer": "", "solution": "". Mỗi gạch đầu dòng một dòng, bắt đầu bằng "$\bullet$\; ", nối bằng [[br]]. Tên cách in đậm bằng \textbf{…}. Tổng mỗi thẻ ≤ 75 chữ (không tính công thức). Không ví dụ, không hình (hình Claude vẽ riêng).
- "LT1" (Dạng 1. Chứng minh bốn điểm cùng thuộc một đường tròn). Nội dung bắt buộc, đúng thứ tự:
  dòng mở: "Chứng minh tứ giác có bốn đỉnh cùng thuộc một đường tròn (tứ giác nội tiếp) bằng một trong ba cách:"
  Cách 1: hai đỉnh $C$, $D$ cùng nhìn đoạn $AB$ dưới góc vuông ($\widehat{ACB} = \widehat{ADB} = 90^\circ$) $\Rightarrow$ $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $AB$. Nhiều điểm cùng nhìn $AB$ dưới góc vuông thì cũng vậy (năm điểm).
  Cách 2: tứ giác có tổng hai góc đối bằng $180^\circ$.
  Cách 3: tứ giác có hai đỉnh kề cùng nhìn cạnh nối hai đỉnh còn lại dưới hai góc bằng nhau.
  dòng cuối "Góc vuông thường có từ:" giả thiết vuông góc, đường cao; tiếp tuyến vuông góc với bán kính tại tiếp điểm; góc nội tiếp chắn nửa đường tròn.
- "LT2" (Dạng 2. Chứng minh hai góc bằng nhau, tia phân giác). Nội dung bắt buộc:
  Tứ giác $ABCD$ nội tiếp $\Rightarrow$ $\widehat{ABD} = \widehat{ACD}$ (hai góc nội tiếp cùng chắn cung $AD$). Ghi rõ đang xét đường tròn nào.
  Hai góc không cùng một đường tròn: tìm góc thứ ba bằng cả hai (bắc cầu), mỗi đẳng thức xét một đường tròn; có thể dùng thêm hai góc cùng phụ, tam giác cân.
  Tia phân giác: chứng minh hai góc bằng nhau và nêu tia nằm giữa hai tia còn lại.

## Việc 3 — ba VÍ DỤ: đề (LaTeX) + lời giải mẫu ĐIỀN KHUYẾT
Trả về "statement" = đề đã chuyển LaTeX (GIỮ NGUYÊN câu chữ đề dưới đây, chỉ bọc ký hiệu vào $…$, thêm "(Hình N)" đúng chỗ ghi), "options": [], "answer": "", "solution" = CHỈ phần lời giải (không chữ "Lời giải", không chép đề, không bắt đầu bằng [[br]]).
Quy tắc khoét (Thầy chê bản cũ "mớm quá"): in sẵn CHỈ khung câu ("Xét", "có", "tại", "nên", "mà", "cùng chắn cung", "cùng thuộc đường tròn", "Vậy", dấu, tên điểm có sẵn). KHOÉT bằng [[fill:đáp án]]: căn cứ/lí do ([[fill:hai góc nội tiếp cùng chắn một cung]], [[fill:giả thiết]], [[fill:bán kính]]…), số đo $[[fill:90^\circ]]$, tên góc $[[fill:\widehat{MBO}]]$, tên cung $[[fill:MO]]$, tên tam giác, đường kính, kết luận "Vậy …" khoét phần chính. Mỗi dòng ÍT NHẤT 2 ô (dòng mở ngắn được 1 ô). Tổng mỗi ví dụ 12–20 ô. Dòng có từ 3 ô liền nhau trở lên thì TÁCH thành 2 dòng. Ô trong công thức đặt TRONG $…$ ($\widehat{AEH} = [[fill:90^\circ]]$), ô là chữ đặt NGOÀI $…$; không lồng $ trong ô; đáp án ô không chứa "]" hay "|". Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại. Giữ đúng các bước dưới đây, không thêm bước, không bớt căn cứ.
- "Ví dụ 1" (mẫu Dạng 1, Cách 2). Đề: Cho tam giác ABC có ba góc nhọn. Kẻ các đường cao AF, BD, CE cắt nhau tại H (Hình 2). Chứng minh bốn điểm A, E, D, H cùng thuộc một đường tròn.
  Lời giải đúng: $CE$ là đường cao của $\triangle ABC$ ⇒ $CE \perp AB$ tại $E$ ⇒ $\widehat{AEH} = 90^\circ$. $BD$ là đường cao của $\triangle ABC$ ⇒ $BD \perp AC$ tại $D$ ⇒ $\widehat{ADH} = 90^\circ$. Xét tứ giác $AEHD$ có $\widehat{AEH} + \widehat{ADH} = 90^\circ + 90^\circ = 180^\circ$, mà $\widehat{AEH}$ và $\widehat{ADH}$ là hai góc đối nhau ⇒ tứ giác $AEHD$ nội tiếp (tứ giác có tổng hai góc đối bằng $180^\circ$). Vậy bốn điểm $A$, $E$, $H$, $D$ cùng thuộc một đường tròn.
- "Ví dụ 2" (mẫu Dạng 2, tia phân giác, một đường tròn). Đề: Cho đường tròn (O) có hai đường kính AB và CD vuông góc với nhau tại O. Trên tia đối của tia CA lấy điểm M (M khác C). Kẻ CH vuông góc với BM tại H (Hình 3). Biết tứ giác BOCH nội tiếp. Chứng minh HO là tia phân giác của góc BHC.
  Lời giải đúng: Xét $\triangle OBC$ có $OB = OC$ (bán kính của $(O)$) ⇒ $\triangle OBC$ cân tại $O$ ⇒ $\widehat{OBC} = \widehat{OCB}$. Xét đường tròn ngoại tiếp tứ giác $BOCH$: $\widehat{BHO} = \widehat{BCO}$ (hai góc nội tiếp cùng chắn cung $BO$); $\widehat{CHO} = \widehat{CBO}$ (hai góc nội tiếp cùng chắn cung $CO$). ⇒ $\widehat{BHO} = \widehat{CHO}$, mà tia $HO$ nằm giữa hai tia $HB$, $HC$. Vậy $HO$ là tia phân giác của $\widehat{BHC}$.
- "Ví dụ 3" (mẫu Dạng 1 + Dạng 2, bắc cầu hai đường tròn; mức vận dụng). Đề: Cho đường tròn (O) có hai đường kính AB và MN vuông góc với nhau. Trên tia đối của tia MA lấy điểm C khác điểm M. Gọi H là chân đường vuông góc kẻ từ điểm M đến đường thẳng BC (Hình 4). Chứng minh góc MHO bằng góc MNA.
  Lời giải đúng (chia hai bước, dòng mở mỗi bước in đậm \textbf{Bước 1.} / \textbf{Bước 2.}): \textbf{Bước 1. Tìm đường tròn.} $AB \perp MN$ tại $O$ ⇒ $\widehat{MOB} = 90^\circ$. $MH \perp BC$ tại $H$ ⇒ $\widehat{MHB} = 90^\circ$. ⇒ $O$, $H$ cùng nhìn $MB$ dưới góc vuông ⇒ bốn điểm $O$, $M$, $H$, $B$ cùng thuộc đường tròn đường kính $MB$. \textbf{Bước 2. Bắc cầu.} Xét đường tròn đường kính $MB$: $\widehat{MHO} = \widehat{MBO}$ (hai góc nội tiếp cùng chắn cung $MO$). Xét $(O)$: $\widehat{MBA} = \widehat{MNA}$ (hai góc nội tiếp cùng chắn cung $MA$). Mà $\widehat{MBO} = \widehat{MBA}$ ($O$ thuộc đoạn $AB$). Vậy $\widehat{MHO} = \widehat{MNA}$ (cùng bằng $\widehat{MBA}$).

## Việc 4 — năm bài Thông hiểu / Vận dụng: đề (LaTeX) + lời giải (Sổ tay GV, KHÔNG ô điền)
Trả về "statement" = đề LaTeX bắt đầu bằng "[TH] " hoặc "[VD] " như ghi, GIỮ NGUYÊN câu chữ đề dưới đây (chỉ bọc ký hiệu $…$; KHÔNG thêm "(Hình …)", KHÔNG thêm gợi ý, KHÔNG chia ý), "options": [], "answer": "", "solution" = lời giải như bài thi, dòng đầu "Vẽ hình đúng.", mỗi bước một dòng, kết luận "Vậy …".
- "Bài 9." [TH] Đề: Cho nửa đường tròn (O; R) đường kính AB. Qua A kẻ tia tiếp tuyến Ax với nửa đường tròn (tia Ax cùng phía với nửa đường tròn đối với AB). Trên tia Ax lấy điểm D. Từ D kẻ tiếp tuyến DC với nửa đường tròn (O) (C là tiếp điểm, C khác A). Chứng minh bốn điểm A, O, C, D cùng thuộc một đường tròn.
  Ý giải: $Ax$ là tiếp tuyến tại $A$, $D \in Ax$ ⇒ $DA \perp OA$ ⇒ $\widehat{OAD} = 90^\circ$. $DC$ là tiếp tuyến tại $C$ ⇒ $DC \perp OC$ ⇒ $\widehat{OCD} = 90^\circ$. Tứ giác $AOCD$ có $\widehat{OAD} + \widehat{OCD} = 180^\circ$, hai góc này đối nhau ⇒ tứ giác $AOCD$ nội tiếp. Vậy bốn điểm $A$, $O$, $C$, $D$ cùng thuộc một đường tròn.
- "Bài 10." [TH] Đề: Cho tam giác ABC có ba góc nhọn nội tiếp đường tròn tâm O bán kính R và AH là đường cao của tam giác ABC. Gọi M, N lần lượt là chân đường vuông góc kẻ từ H đến AB và AC. Biết tứ giác AMHN nội tiếp. Chứng minh góc ABC bằng góc ANM.
  Ý giải: Xét đường tròn ngoại tiếp tứ giác $AMHN$: $\widehat{ANM} = \widehat{AHM}$ (hai góc nội tiếp cùng chắn cung $AM$). $\triangle AHB$ vuông tại $H$ ⇒ $\widehat{ABH} + \widehat{BAH} = 90^\circ$. $\triangle AMH$ vuông tại $M$ ⇒ $\widehat{AHM} + \widehat{MAH} = 90^\circ$. Mà $\widehat{BAH} = \widehat{MAH}$ ($M$ thuộc cạnh $AB$) ⇒ $\widehat{ABH} = \widehat{AHM}$ (cùng phụ với $\widehat{BAH}$). Vậy $\widehat{ABC} = \widehat{ANM}$.
- "Bài 11." [VD] Đề: Cho nửa đường tròn (O), đường kính AB. Trên nửa đường tròn (O) lấy điểm M (M khác A và B). Trên cung MB của nửa đường tròn (O) lấy điểm N (N khác M và B). Gọi H là hình chiếu của điểm M trên đoạn thẳng AB; K là hình chiếu của điểm M trên đoạn thẳng AN. Chứng minh góc KMH bằng góc NMB.
  Ý giải: $MH \perp AB$ tại $H$ ⇒ $\widehat{AHM} = 90^\circ$; $MK \perp AN$ tại $K$ ⇒ $\widehat{AKM} = 90^\circ$ ⇒ $H$, $K$ cùng nhìn $AM$ dưới góc vuông ⇒ bốn điểm $A$, $H$, $K$, $M$ cùng thuộc đường tròn đường kính $AM$. Xét đường tròn đường kính $AM$: $\widehat{KMH} = \widehat{KAH}$ (hai góc nội tiếp cùng chắn cung $KH$). $\widehat{KAH} = \widehat{NAB}$ ($K$ thuộc đoạn $AN$, $H$ thuộc đoạn $AB$). Xét $(O)$: $\widehat{NAB} = \widehat{NMB}$ (hai góc nội tiếp cùng chắn cung $NB$). Vậy $\widehat{KMH} = \widehat{NMB}$ (cùng bằng $\widehat{NAB}$).
- "Bài 15." (bài về nhà) [TH] Đề: Cho đường tròn tâm O, đường kính AB = 2R. Trên tia đối của tia AB lấy điểm H (H khác A), kẻ đường thẳng d vuông góc với AB tại H. Trên d lấy điểm E sao cho HE > R. Vẽ các tiếp tuyến EM, EN với (O) (M, N là các tiếp điểm). Chứng minh năm điểm E, H, N, M, O cùng nằm trên một đường tròn.
  Ý giải: $d \perp AB$ tại $H$, $O \in AB$ ⇒ $\widehat{EHO} = 90^\circ$. $EM$ là tiếp tuyến tại $M$ ⇒ $\widehat{EMO} = 90^\circ$. $EN$ là tiếp tuyến tại $N$ ⇒ $\widehat{ENO} = 90^\circ$. ⇒ $H$, $M$, $N$ cùng nhìn $EO$ dưới góc vuông ⇒ cùng thuộc đường tròn đường kính $EO$. Vậy năm điểm $E$, $H$, $N$, $M$, $O$ cùng nằm trên đường tròn đường kính $EO$.
- "Bài 16." (bài về nhà) [VD] Đề: Cho nửa đường tròn tâm O, đường kính AB. Lấy điểm C thuộc nửa đường tròn (O) sao cho CA < CB và điểm D thuộc đoạn OA (D khác O và A). Đường thẳng qua C vuông góc với CD cắt các tiếp tuyến của nửa đường tròn (O) tại A và B lần lượt tại E và F. Chứng minh góc CFD bằng góc CBA.
  Ý giải: $CD \perp EF$ tại $C$ ⇒ $\widehat{DCF} = 90^\circ$. $BF$ là tiếp tuyến tại $B$, $D \in AB$ ⇒ $\widehat{DBF} = 90^\circ$. ⇒ $C$, $B$ cùng nhìn $DF$ dưới góc vuông ⇒ bốn điểm $B$, $C$, $D$, $F$ cùng thuộc đường tròn đường kính $DF$. Xét đường tròn đường kính $DF$: $\widehat{CFD} = \widehat{CBD}$ (hai góc nội tiếp cùng chắn cung $CD$). $D$ thuộc đoạn $AB$ ⇒ $\widehat{CBD} = \widehat{CBA}$. Vậy $\widehat{CFD} = \widehat{CBA}$.

## Việc 5 — "KTBC": kiểm tra bài cũ 3–5 phút (ôn phiếu trước: tứ giác nội tiếp, góc nội tiếp), có hình kèm: tứ giác $ABCD$ nội tiếp đường tròn $(O)$, có hai đường chéo $AC$, $BD$, biết $\widehat{BAD} = 70^\circ$.
Trả về "statement" = "Trả lời nhanh (xem hình bên):[[br]]1) …[[br]]2) …[[br]]3) …" gồm 3 câu hỏi miệng ngắn: (1) tính $\widehat{BCD}$ (đáp số $110^\circ$, tổng hai góc đối của tứ giác nội tiếp bằng $180^\circ$); (2) so sánh $\widehat{ABD}$ và $\widehat{ACD}$, vì sao (bằng nhau, hai góc nội tiếp cùng chắn cung $AD$); (3) đỉnh góc vuông của một tam giác vuông thuộc đường tròn nào (đường tròn đường kính là cạnh huyền). "solution" = ghi chú cho GV (≤ 60 chữ): "Thời lượng: 3–5 phút." + đáp án ba câu + một câu dẫn vào bài: hôm nay đi theo chiều ngược lại (chứng minh tứ giác nội tiếp) và dùng tứ giác nội tiếp để có hai góc bằng nhau. "options": [], "answer": "".

## Tự soát trước khi trả
Mỗi câu trắc nghiệm đúng một phương án đúng, khớp chữ đáp án đã cho; đếm số ô mỗi ví dụ; grep chữ cấm; kiểm đề giữ đúng câu chữ gốc. Ghi số ô từng ví dụ + mọi nghi ngờ vào "ghi_chu".

## Đầu ra JSON: {"sua": [{"label": "Bài 1.", "statement": "...", "options": [...], "answer": "...", "solution": "..."}, ...], "ghi_chu": ""} — đủ 22 mục theo đúng nhãn: Bài 1. … Bài 8., Bài 12., Bài 13., Bài 14., LT1, LT2, Ví dụ 1, Ví dụ 2, Ví dụ 3, Bài 9., Bài 10., Bài 11., Bài 15., Bài 16., KTBC.
'''


def main():
    assert SCHEMA.exists(), SCHEMA
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "1200s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
