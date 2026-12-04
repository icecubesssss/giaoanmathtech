#!/usr/bin/env python3
"""Giao Gemini viết CHỮ cho phiếu 4 ch.IX 9C dựng mới theo khung Thầy chốt 02/12/2026:
vuông góc (IX-15) + đoạn bằng nhau / trung điểm / tam giác cân (IX-16) + song song (IX-14).
Claude đã chốt khung bài, mã câu, cách giải (kiểm số bằng Python); Gemini chỉ viết chữ.
  python3 scripts/gemini/viec_0212_p4_ch9_9c.py → python3 scripts/gemini/tho.py --mot dung-0212-p4-ch9-9c
  scripts/dung_0212_phieu_4_ch9_9c.py đọc storage/gemini/xong/dung-0212-p4-ch9-9c.json + dựng hình ⇒ seed.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/dung-0212-p4-ch9.json"
ID = "dung-0212-p4-ch9-9c"

P = r'''Bạn viết NỘI DUNG CHỮ cho một phiếu học tập Hình học lớp 9 (KNTT), lớp học sinh YẾU (lớp C), chương IX "Đường tròn ngoại tiếp và nội tiếp", Phiếu 4: "Chứng minh vuông góc, đoạn thẳng bằng nhau, song song". KHÔNG chạy lệnh, KHÔNG mở file. Hình vẽ người khác lo, bạn chỉ viết chữ.

Khung bài, nguồn đề và cách giải đã chốt bên dưới (đã kiểm hình bằng máy) — bạn KHÔNG đổi bài, KHÔNG đổi cách giải, KHÔNG thêm/bớt bài. Việc của bạn: viết đề bằng LaTeX gọn đúng, viết lời giải trình bày như bài thi, viết lời giải điền khuyết cho ví dụ, phương án trắc nghiệm, thẻ phương pháp, ghi chú GV.

## Quy ước chung (bắt buộc)
- LaTeX trong $…$: $\widehat{ABC}$, $\triangle ABC$, $90^\circ$, $AH \perp BC$, $GD \parallel BC$, $(O)$, $\Rightarrow$. Dấu "%", "&", "#" phải viết \%, \&, \#. JSON hợp lệ (gạch chéo ngược nhân đôi khi ghi JSON).
- Xuống dòng bằng [[br]]. Mỗi bước lời giải MỘT dòng: căn cứ trước, kết quả sau, lí do trong ngoặc. Kết thúc bằng câu "Vậy …".
- Văn viết chuẩn, không văn nói, không viết tắt ("đt", "tg", "cmt" cấm). Không dùng "Do đó", "Mặt khác", "Như vậy", không dùng dấu ";" nối hai bước. Được dùng "$\Rightarrow$" đầu dòng.
- Gọi tên định lí đúng: "góc nội tiếp chắn nửa đường tròn", "hai góc nội tiếp cùng chắn cung …", "tổng hai góc đối của tứ giác nội tiếp", "hai góc kề bù", "tính chất hai tiếp tuyến cắt nhau", "ba đường cao của tam giác cùng đi qua một điểm", "đường trung tuyến ứng với cạnh huyền của tam giác vuông".
- Bài TH, VD: CHỈ có đề, không gợi ý, không chia ý a), b), không nhắc "Hình …" (học sinh tự vẽ hình). Đề mở bằng "Cho …" như đề thi. KHÔNG ghi nguồn, KHÔNG ghi thẻ [TH]/[VD] (máy tự thêm).
- Câu NB: đề ngắn, tự đủ, KHÔNG viết A., B., C., D. trong đề (phương án để ở mảng options, đúng 4 phương án, mỗi phương án ngắn, không hai phương án cùng đúng, không phương án trùng nhau). Lời giải NB 1–3 dòng, kết thúc "Vậy chọn X." (hoặc "Vậy khẳng định \textbf{Đúng}." với câu Đúng/Sai).
- Ví dụ: "de" là đề (không ghi "Ví dụ N.", không ghi nguồn), cuối đề ghi "(Hình N)" theo số đã cho. "loi_giai" là lời giải ĐIỀN KHUYẾT trình bày như bài thi: in sẵn CHỈ khung câu ("Xét …", "Theo …", "có", "nên", "và", "cùng chắn cung", "Vậy", dấu "=", "$\Rightarrow$", tên điểm đã có trong đề); KHOÉT bằng [[fill:đáp án]] mọi căn cứ / tên định lí, tên góc–cung–tam giác–đường tròn phải chọn, số đo, kết quả trung gian và kết luận. Mỗi dòng ÍT NHẤT 2 ô (dòng mở đầu ngắn được 1 ô), mỗi ví dụ 12–20 ô. Không để "dòng trên hỏi, dòng dưới in đáp án": giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét. Ô trong công thức đặt TRONG $…$: $\widehat{BEC} = [[fill:90^\circ]]$; ô là chữ đặt NGOÀI $…$: ([[fill:góc nội tiếp chắn nửa đường tròn]]). Không lồng $ trong [[fill:…]]. Không để quá 2 ô liền nhau trên cùng một dòng mà không có chữ in sẵn xen giữa. Đáp án trong ô phải đúng.
- Thẻ phương pháp (ly_thuyet): gọn như sách tham khảo: 2–4 gạch đầu dòng ngắn, mỗi gạch một dòng, mở bằng "$\bullet$\; ". Không ví dụ trong thẻ.

## Khung phiếu (theo thứ tự in)

### Kiểm tra bài cũ (id "ktbc") — có hình sẵn: tam giác $ABC$ nhọn, hai đường cao $BE$, $CF$, đường tròn đường kính $BC$ vẽ nét đứt.
3 câu hỏi nhanh, mỗi câu một dòng đánh số 1) 2) 3), mở đầu "Trả lời nhanh (xem hình bên):[[br]]":
1) $\widehat{BEC}$ và $\widehat{BFC}$ bằng bao nhiêu độ? 2) Bốn điểm $B$, $C$, $E$, $F$ cùng thuộc đường tròn nào? 3) $\widehat{AFE}$ bằng góc nào của $\triangle ABC$? Vì sao?
teacher_note: đáp án (90°; đường tròn đường kính $BC$; $\widehat{AFE} = \widehat{ACB}$ vì cùng bù với $\widehat{BFE}$ — kề bù và tổng hai góc đối của tứ giác nội tiếp $BFEC$) + một câu "GV chốt: câu 3 là chìa khoá của bài vận dụng hôm nay."

### Kiến thức cần nhớ — 3 thẻ phương pháp + 1 thẻ lỗi hay gặp
- lt1, title "Dạng 1. Chứng minh hai đường thẳng vuông góc". Phương pháp giải: (1) dùng góc nội tiếp chắn nửa đường tròn là góc vuông; (2) dùng tính chất ba đường cao của một tam giác cùng đi qua một điểm (trực tâm): có hai đường cao cắt nhau tại $H$ thì đường thẳng qua $H$ và đỉnh thứ ba vuông góc với cạnh còn lại; (3) bắc cầu góc qua góc nội tiếp, tứ giác nội tiếp để chứng minh hai góc của một tam giác có tổng bằng $90^\circ$. (Hình bên thẻ: trực tâm $H$ của $\triangle ABC$, đường cao $BD$, $CE$, $AK$.)
- lt2, title "Dạng 2. Chứng minh đoạn thẳng bằng nhau, trung điểm, tam giác cân". (1) Bắc cầu góc (hai góc nội tiếp cùng chắn một cung) để chỉ ra tam giác có hai góc bằng nhau ⇒ tam giác cân ⇒ hai cạnh bằng nhau; (2) tam giác vuông có một góc $45^\circ$ là tam giác vuông cân; (3) trong tam giác cân, đường cao ứng với cạnh đáy cũng là đường trung tuyến ⇒ trung điểm. (Hình: $\triangle ABC$ có $\widehat{B} = \widehat{C}$ ⇒ $AB = AC$.)
- lt3, title "Dạng 3. Chứng minh hai đường thẳng song song". (1) Chỉ ra hai đường thẳng cùng vuông góc với một đường thẳng thứ ba (góc vuông lấy từ góc nội tiếp chắn nửa đường tròn, đường cao, tính chất hai tiếp tuyến cắt nhau); (2) hoặc chỉ ra một cặp góc so le trong, đồng vị bằng nhau (bắc cầu qua góc nội tiếp). (Hình: $a \perp c$, $b \perp c$ ⇒ $a \parallel b$.)
- bay (thẻ lỗi hay gặp, 3–4 gạch "- …" nối [[br]]): viết $90^\circ$ mà không nêu "góc nội tiếp chắn nửa đường tròn nào"; kết luận trực tâm khi mới có một đường cao; kết luận tam giác cân mà không nói cân tại đỉnh nào; từ tổng hai góc bằng $90^\circ$ phải chỉ rõ trong tam giác nào.
- concept_note (ghi chú GV chặng Kiến thức cần nhớ, 1–2 câu): khoảng 8 phút, chốt 3 dạng, mỗi dạng một câu "muốn chứng minh … thì đi tìm …".

### Luyện tập 1 — Nhận biết (trên lớp, trắc nghiệm, tự soạn, kiến thức tổng quát)
- b1: Góc nội tiếp chắn nửa đường tròn có số đo bằng bao nhiêu? options: $45^\circ$, $60^\circ$, $180^\circ$, $90^\circ$; answer "D".
- b2: Cho $\triangle ABC$ có hai đường cao $BD$ và $CE$ cắt nhau tại $H$. Khẳng định nào sau đây đúng? options: "$AH \parallel BC$", "$AH \perp BC$", "$H$ là trung điểm của $BC$", "$AH = BC$"; answer "B". Lời giải: $H$ là trực tâm (ba đường cao cùng đi qua một điểm) ⇒ $AH \perp BC$.
- b3: Cho $\triangle MNP$ có $\widehat{M} + \widehat{N} = 90^\circ$. Khẳng định nào sau đây đúng? options: "$MN \perp NP$", "$MN \perp MP$", "$MP \perp NP$", "$\widehat{P} = 45^\circ$"; answer "C". Lời giải: tổng ba góc ⇒ $\widehat{P} = 90^\circ$ ⇒ $MP \perp NP$.
- b4 (CÓ HÌNH, gọi là Hình 1): Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$, điểm $E$ nằm trên tia đối của tia $BA$ (Hình 1). Góc nào sau đây bằng $\widehat{CBE}$? options: "$\widehat{ABC}$", "$\widehat{ADC}$", "$\widehat{BCD}$", "$\widehat{BAD}$"; answer "B". Lời giải 3 dòng: $\widehat{CBE} + \widehat{ABC} = 180^\circ$ (hai góc kề bù); $\widehat{ADC} + \widehat{ABC} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp); Vậy $\widehat{CBE} = \widehat{ADC}$ (cùng bù với $\widehat{ABC}$), chọn B.
- b5: Cho $\triangle ABC$ có $\widehat{ABC} = \widehat{ACB}$. Khẳng định nào sau đây đúng? options: "$AB = BC$", "$AC = BC$", "$AB = AC$", "$\widehat{BAC} = 90^\circ$"; answer "C". (tam giác có hai góc bằng nhau là tam giác cân tại $A$.)
- b6 (Đúng/Sai, dùng dung_sai, statement "Xét tính Đúng/Sai của khẳng định sau:"): dung_sai = ["Trong tam giác cân, đường cao ứng với cạnh đáy đồng thời là đường trung tuyến và đường phân giác."]; answer "Đúng".
- b7: Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì hai đường thẳng đó như thế nào? options: "cắt nhau", "vuông góc với nhau", "song song với nhau", "trùng nhau"; answer "C".
- b8 (CÓ HÌNH, Hình 2): Từ điểm $A$ nằm ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB$, $AC$ ($B$, $C$ là các tiếp điểm) (Hình 2). Khẳng định nào sau đây đúng? options: "$AO \perp BC$", "$AO \parallel BC$", "$AB \perp AC$", "$AO = BC$"; answer "A". Lời giải: $AB = AC$ (tính chất hai tiếp tuyến cắt nhau), $OB = OC$ (bán kính) ⇒ $AO$ là đường trung trực của $BC$ ⇒ $AO \perp BC$.

### Luyện tập 2 — Thông hiểu (trên lớp)
- vd1 (Ví dụ 1, Hình 3). Đề (Tài liệu Chủ đề 8, Dạng 3, Ví dụ 4): Cho tam giác $ABC$ nhọn. Đường tròn tâm $O$, đường kính $BC$ cắt các cạnh $AB$, $AC$ lần lượt tại $E$ và $D$. Gọi $H$ là giao điểm của $BD$ và $CE$. Chứng minh $AH \perp BC$. Cách giải: xét $(O)$ đường kính $BC$: $\widehat{BEC} = 90^\circ$, $\widehat{BDC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $CE \perp AB$, $BD \perp AC$ ⇒ $BD$, $CE$ là hai đường cao của $\triangle ABC$ ⇒ $H$ là trực tâm (ba đường cao cùng đi qua một điểm) ⇒ $AH \perp BC$. 12–15 ô.
- b9 (TH, HS tự vẽ). Đề (SGK 9.5): Cho đường tròn $(O)$, đường kính $AB$ và điểm $S$ nằm ngoài $(O)$. Hai đường thẳng $SA$, $SB$ lần lượt cắt $(O)$ tại $M$ ($M$ khác $A$) và $N$ ($N$ khác $B$). Gọi $P$ là giao điểm của $BM$ và $AN$. Chứng minh $SP \perp AB$. Lời giải: $\widehat{AMB} = \widehat{ANB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) ⇒ $BM \perp SA$, $AN \perp SB$ ⇒ $BM$, $AN$ là hai đường cao của $\triangle SAB$ cắt nhau tại $P$ ⇒ $P$ là trực tâm ⇒ $SP \perp AB$.
- vd2 (Ví dụ 2, Hình 4). Đề (Chủ đề 8, Dạng 5, Ví dụ 6): Cho tam giác $ABC$ cân tại $A$ ($\widehat{BAC} < 90^\circ$), đường tròn tâm $O$ đường kính $AB$ cắt $BC$, $AC$ lần lượt tại $D$ và $E$. Chứng minh $DB = DE$. Cách giải (BẮC CẦU GÓC, không dùng cung): xét $(O)$: $\widehat{ADB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $AD \perp BC$ ⇒ $AD$ là đường cao của $\triangle ABC$ cân tại $A$ nên cũng là đường phân giác ⇒ $\widehat{BAD} = \widehat{DAE}$. Xét $(O)$: $\widehat{DBE} = \widehat{DAE}$ (hai góc nội tiếp cùng chắn cung $DE$), $\widehat{DEB} = \widehat{DAB}$ (hai góc nội tiếp cùng chắn cung $DB$) ⇒ $\widehat{DBE} = \widehat{DEB}$ ⇒ $\triangle DBE$ cân tại $D$. Vậy $DB = DE$. 14–18 ô.
- b10 (TH, HS tự vẽ). Đề (tài liệu Góc nội tiếp): Cho tam giác nhọn $ABC$ có $\widehat{B} = 45^\circ$. Vẽ đường tròn tâm $O$ đường kính $AC$, đường tròn này cắt cạnh $BC$ tại $E$ ($E$ khác $C$). Chứng minh $AE = EB$. Lời giải: $\widehat{AEC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) ⇒ $AE \perp BC$ ⇒ $\triangle AEB$ vuông tại $E$; có $\widehat{B} = 45^\circ$ ⇒ $\widehat{BAE} = 90^\circ - 45^\circ = 45^\circ$ (hai góc nhọn của tam giác vuông phụ nhau) ⇒ $\widehat{BAE} = \widehat{B}$ ⇒ $\triangle AEB$ vuông cân tại $E$. Vậy $AE = EB$.
- vd3 (Ví dụ 3, Hình 5). Đề (HK II Phúc Lợi, ý b phần đầu): Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Kẻ đường kính $AD$ của đường tròn $(O)$ và $AH$ vuông góc với $BC$ tại $H$. Gọi $G$ là giao điểm của $AH$ với đường tròn $(O)$ ($G$ khác $A$). Chứng minh $GD \parallel BC$. Cách giải: xét $(O)$: $\widehat{AGD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $GD \perp AG$; $AH \perp BC$ và $G$ thuộc đường thẳng $AH$ ⇒ $BC \perp AG$ ⇒ $GD \parallel BC$ (cùng vuông góc với $AG$). 12–14 ô.
- b11 (TH, HS tự vẽ). Đề (thi thử vào 10 Thọ Lộc lần 2): Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB$ và $AC$ với đường tròn $(O)$ ($B$, $C$ là các tiếp điểm). Kẻ đường kính $BD$ của đường tròn $(O)$. Gọi $H$ là giao điểm của $AO$ và $BC$. Chứng minh $HO \parallel CD$. Lời giải: $AB = AC$ (tính chất hai tiếp tuyến cắt nhau), $OB = OC = R$ ⇒ $AO$ là đường trung trực của $BC$ ⇒ $AO \perp BC$ tại $H$ ⇒ $HO \perp BC$; $\widehat{BCD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) ⇒ $CD \perp BC$. Vậy $HO \parallel CD$ (cùng vuông góc với $BC$).

### Luyện tập 2 — Vận dụng (trên lớp)
- vd4 (Ví dụ 4, Hình 6, mức Vận dụng). Đề (HK II THCS Thăng Long): Cho đường tròn $(O)$ và dây $BC$ không đi qua tâm $O$. Điểm $A$ thuộc cung lớn $BC$ sao cho tam giác $ABC$ nhọn ($AB < AC$). Kẻ đường cao $AD$ của $\triangle ABC$ và đường kính $AK$ của đường tròn $(O)$. Gọi $F$ là hình chiếu của điểm $B$ trên $AK$. Chứng minh $DF \perp AC$. Cách giải (đã kiểm hình: thứ tự $A$, $B$, $D$, $F$ trên đường tròn đường kính $AB$; đường thẳng $DF$ cắt $AC$ tại $P$, $F$ nằm giữa $D$ và $P$):
  (1) $\widehat{ADB} = 90^\circ$, $\widehat{AFB} = 90^\circ$ ⇒ $D$, $F$ thuộc đường tròn đường kính $AB$ ⇒ tứ giác $ABDF$ nội tiếp.
  (2) $\widehat{BDF} + \widehat{BAF} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp $ABDF$), $\widehat{BDF} + \widehat{FDC} = 180^\circ$ (hai góc kề bù) ⇒ $\widehat{FDC} = \widehat{BAF} = \widehat{BAK}$.
  (3) $\widehat{ABK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) ⇒ $\widehat{BAK} + \widehat{AKB} = 90^\circ$.
  (4) $\widehat{AKB} = \widehat{ACB}$ (hai góc nội tiếp cùng chắn cung $AB$ của $(O)$).
  (5) ⇒ $\widehat{FDC} + \widehat{ACB} = 90^\circ$. Gọi $P$ là giao điểm của $DF$ và $AC$: $\triangle PDC$ có $\widehat{PDC} + \widehat{PCD} = 90^\circ$ ⇒ $\widehat{DPC} = 90^\circ$. Vậy $DF \perp AC$.
  16–20 ô.
- b12 (VD, HS tự vẽ) — BÀI ĐÍCH của buổi. Đề (thi thử vào 10 Thọ Lộc lần 4, 2026--2027): Cho $\triangle ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$ đường kính $AS$. Các đường cao $BE$, $CF$ của $\triangle ABC$ cắt nhau tại $H$. Biết tứ giác $BFEC$ nội tiếp. Chứng minh $AS \perp EF$. Lời giải: $\widehat{BFE} + \widehat{BCE} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp $BFEC$), $\widehat{BFE} + \widehat{AFE} = 180^\circ$ (kề bù) ⇒ $\widehat{AFE} = \widehat{BCE} = \widehat{ACB}$; $\widehat{ASB} = \widehat{ACB}$ (hai góc nội tiếp cùng chắn cung $AB$) ⇒ $\widehat{AFE} = \widehat{ASB}$; $\widehat{ABS} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $\widehat{BAS} + \widehat{ASB} = 90^\circ$ ⇒ $\widehat{FAI} + \widehat{AFI} = 90^\circ$ với $I$ là giao điểm của $AS$ và $EF$ ($F$ thuộc cạnh $AB$, $I$ thuộc đoạn $AS$) ⇒ $\widehat{AIF} = 90^\circ$. Vậy $AS \perp EF$.

### Bài tập về nhà (thứ tự in)
- b13 (NB, CÓ HÌNH, Hình 7: đường tròn $(O)$, bốn điểm $M$, $N$, $P$, $Q$ trên đường tròn, $\widehat{PMQ}$ và $\widehat{PNQ}$ cùng chắn cung $PQ$): Trong Hình 7, hai góc nội tiếp $\widehat{PMQ}$ và $\widehat{PNQ}$ cùng chắn cung $PQ$ của đường tròn $(O)$. Khẳng định nào sau đây đúng? options: "$\widehat{PMQ} + \widehat{PNQ} = 180^\circ$", "$\widehat{PMQ} = \widehat{PNQ}$", "$\widehat{PMQ} = 2\widehat{PNQ}$", "$\widehat{PMQ} + \widehat{PNQ} = 90^\circ$"; answer "B".
- b14 (NB): Trong tam giác vuông, đường trung tuyến ứng với cạnh huyền có độ dài như thế nào? options: "bằng cạnh huyền", "bằng nửa cạnh huyền", "bằng cạnh góc vuông nhỏ hơn", "bằng hai lần cạnh huyền"; answer "B".
- b15 (NB): Cho $\triangle ABC$ vuông tại $A$, $\widehat{B} = 35^\circ$. Số đo $\widehat{C}$ bằng bao nhiêu? options: "$35^\circ$", "$45^\circ$", "$55^\circ$", "$145^\circ$"; answer "C". (hai góc nhọn của tam giác vuông phụ nhau.)
- b16 (TH, tự vẽ). Đề (GK I Ban Mai School): Cho đường tròn tâm $O$ bán kính $OM$ và đường tròn tâm $I$ đường kính $OM$. Dây $MD$ của đường tròn $(O)$ cắt đường tròn $(I)$ tại $C$ ($C$ khác $M$). Chứng minh $MC = CD$. Lời giải: $\widehat{OCM} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(I)$) ⇒ $OC \perp MD$; $OM = OD$ (bán kính $(O)$) ⇒ $\triangle OMD$ cân tại $O$ có $OC$ là đường cao nên cũng là đường trung tuyến ⇒ $C$ là trung điểm của $MD$. Vậy $MC = CD$.
- b17 (TH, tự vẽ). Đề (HK I Ba Đình): Cho nửa đường tròn $(O)$ đường kính $AB = 2R$. Kẻ tiếp tuyến $Ax$ của nửa đường tròn. Trên tia $Ax$ lấy điểm $C$ sao cho $AC > R$. Từ $C$ kẻ tiếp tuyến $CD$ của nửa đường tròn $(O)$ ($D$ là tiếp điểm). Chứng minh $OC \parallel BD$. Lời giải: $CA = CD$ (tính chất hai tiếp tuyến cắt nhau), $OA = OD = R$ ⇒ $OC$ là đường trung trực của $AD$ ⇒ $OC \perp AD$; $\widehat{ADB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $BD \perp AD$. Vậy $OC \parallel BD$ (cùng vuông góc với $AD$).
- b18 (VD, tự vẽ). Đề (thi thử vào 10 Chương Mỹ lần 2): Cho tam giác $ABC$ có ba góc nhọn. Kẻ các đường cao $AF$, $BD$, $CE$ cắt nhau tại $H$. Gọi $O$, $I$ thứ tự là trung điểm của $BC$, $AH$. Chứng minh $EI \perp EO$. Lời giải (đã kiểm hình): $\triangle AEH$ vuông tại $E$ có $EI$ là đường trung tuyến ứng với cạnh huyền ⇒ $IE = IA$ ⇒ $\triangle IAE$ cân tại $I$ ⇒ $\widehat{IEA} = \widehat{IAE}$; $\triangle ABF$ vuông tại $F$ ⇒ $\widehat{IAE} = \widehat{FAB} = 90^\circ - \widehat{ABC}$; $\triangle BEC$ vuông tại $E$ có $EO$ là đường trung tuyến ứng với cạnh huyền ⇒ $OE = OB$ ⇒ $\widehat{OEB} = \widehat{OBE} = \widehat{ABC}$; $E$ nằm giữa $A$ và $B$ ⇒ $\widehat{IEA} + \widehat{IEO} + \widehat{OEB} = 180^\circ$ ⇒ $\widehat{IEO} = 180^\circ - (90^\circ - \widehat{ABC}) - \widehat{ABC} = 90^\circ$. Vậy $EI \perp EO$.

### Ghi chú GV các chặng (notes)
- "nb": khoảng 20 phút, HS làm Bài 1–8, GV chốt từng kiến thức sẽ dùng ở Bài 9–12 (nêu ngắn bài nào dùng kiến thức nào).
- "luyen2": Ví dụ 1, 2, 3 mẫu cho Bài 9, 10, 11 (mỗi dạng: GV chữa ví dụ, HS điền khuyết, rồi tự vẽ hình, tự làm bài); Ví dụ 4 mẫu bắc cầu góc cho Bài 12 (bài đích). Nhắc HS tự vẽ hình vào vở.
- "tongket": sơ đồ tư duy 2 phút; BTVN Bài 13–18 in phiếu riêng, Bài 16–18 HS tự vẽ hình vào vở.

## Tự soát trước khi trả
Tự đếm ô mỗi ví dụ, tự kiểm mỗi lời giải đúng cách giải đã cho, không chữ nháp ("viết lại", "à", "hmm", "TODO"). Ghi số ô và nghi ngờ (nếu có) vào ghi_chu.

## Đầu ra JSON
{"ktbc": {"text": "...", "teacher_note": "..."},
 "ly_thuyet": [{"id": "lt1", "title": "...", "text": "..."}, {"id": "lt2", ...}, {"id": "lt3", ...}],
 "bay": "...", "concept_note": "...",
 "bai": [{"id": "b1", "statement": "...", "options": ["...","...","...","..."], "answer": "D", "dung_sai": [], "solution": "..."}, ... đủ b1..b18 (bài TH/VD: options = [], dung_sai = [], answer = "")],
 "vi_du": [{"id": "vd1", "de": "...", "loi_giai": "..."}, ... vd1..vd4],
 "notes": {"nb": "...", "luyen2": "...", "tongket": "..."},
 "ghi_chu": "..."}
'''

SCHEMA_OBJ = {
    "type": "object",
    "required": ["ktbc", "ly_thuyet", "bay", "concept_note", "bai", "vi_du", "notes", "ghi_chu"],
    "properties": {
        "ktbc": {"type": "object", "required": ["text", "teacher_note"],
                 "properties": {"text": {"type": "string"}, "teacher_note": {"type": "string"}}},
        "ly_thuyet": {"type": "array", "items": {"type": "object", "required": ["id", "title", "text"],
                                                  "properties": {"id": {"type": "string"}, "title": {"type": "string"},
                                                                 "text": {"type": "string"}}}},
        "bay": {"type": "string"}, "concept_note": {"type": "string"},
        "bai": {"type": "array", "items": {"type": "object",
                                            "required": ["id", "statement", "options", "answer", "dung_sai", "solution"],
                                            "properties": {"id": {"type": "string"}, "statement": {"type": "string"},
                                                           "options": {"type": "array", "items": {"type": "string"}},
                                                           "answer": {"type": "string"},
                                                           "dung_sai": {"type": "array", "items": {"type": "string"}},
                                                           "solution": {"type": "string"}}}},
        "vi_du": {"type": "array", "items": {"type": "object", "required": ["id", "de", "loi_giai"],
                                              "properties": {"id": {"type": "string"}, "de": {"type": "string"},
                                                             "loi_giai": {"type": "string"}}}},
        "notes": {"type": "object", "required": ["nb", "luyen2", "tongket"],
                  "properties": {"nb": {"type": "string"}, "luyen2": {"type": "string"}, "tongket": {"type": "string"}}},
        "ghi_chu": {"type": "string"},
    },
}


def main():
    SCHEMA.write_text(json.dumps(SCHEMA_OBJ, ensure_ascii=False, indent=1))
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "1200s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
