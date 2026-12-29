#!/usr/bin/env python3
"""Việc Gemini sửa Phiếu 4 ch.IX 9C (29/12/2026) — chuyển góc qua tứ giác nội tiếp ⇒ hệ thức tích.

Khung Claude đã chốt (xem storage/preview/ch9-tich-2912/p4-tm.md):
  trên lớp 8 NB + 2 TH + 1 VD; đích = GK2 Phúc Đồng 2024 đề 901 Bài IV.2 b+c.
Gemini viết chữ: câu NB mới (đề, phương án, lời giải), lời giải điền khuyết Ví dụ 1, lời giải các bài mới.

    .venv/bin/python scripts/gemini/viec_2912_p4_ch9_9c.py
    python3 scripts/gemini/tho.py --mot p4-2912-ch9-9c
    .venv/bin/python scripts/sua_2912_p4_ch9_9c.py      # dựng seed + áp kết quả
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
VID = "p4-2912-ch9-9c"

PROMPT = r'''Bạn là giáo viên Toán soạn phiếu Hình học lớp 9 (SGK Kết nối tri thức), lớp học sinh yếu–trung bình (lớp C). KHÔNG chạy lệnh, KHÔNG mở file. Chỉ trả JSON đúng schema.

## Luật chung
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $180^\circ$, $\triangle ABC \backsim \triangle DEF$, $\cdot$, $\perp$, $\dfrac{a}{b}$. Xuống dòng bằng [[br]]. JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).
- KHÔNG dùng "⇒" Unicode (dùng $\Rightarrow$); không viết tắt "ĐT", "TGNT", "cmt", "đpcm". Không dùng góc tạo bởi tiếp tuyến và dây cung, không dùng dấu hiệu đảo của tứ giác nội tiếp, không dùng hệ thức lượng trong tam giác vuông, không dùng phương tích.
- Lời giải nhịp đi thi, mỗi bước một dòng [[br]], căn cứ trước kết quả sau:
  "Xét đường tròn ngoại tiếp tứ giác nội tiếp $BCEF$, ta có $\widehat{…} = \widehat{…}$ (hai góc nội tiếp cùng chắn cung $…$)."
  "Vì tứ giác $…$ nội tiếp nên $\widehat{…} + \widehat{…} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp)." rồi "Mà $\widehat{…} + \widehat{…} = 180^\circ$ (hai góc kề bù, vì $X$ nằm giữa $Y$ và $Z$)."
  Khi đổi tên góc trùng tia phải nêu điểm thuộc đoạn / nằm giữa (vd "Vì $B$ nằm giữa $K$ và $C$ nên $\widehat{BCE} = \widehat{KCE}$.").
  Xét hai tam giác: "Xét $\triangle …$ và $\triangle …$ có: $\widehat{…} = \widehat{…}$ (góc chung) và $\widehat{…} = \widehat{…}$ (chứng minh trên)." → "$\Rightarrow \triangle … \backsim \triangle …$ (g-g)." → "$\Rightarrow \dfrac{…}{…} = \dfrac{…}{…}$." → "Vậy $…$."
- Bài tự luận (không phải ví dụ) mở đầu lời giải bằng "Vẽ hình đúng.[[br]]". KHÔNG viết "Phân tích", không gợi ý.
- Câu NB: đề bắt đầu "[NB] ", nhắc kiến thức TỔNG QUÁT, một bước tư duy, đọc riêng vẫn hiểu, không có hình. Trắc nghiệm đúng 4 phương án, chỉ MỘT phương án đúng (soát kĩ cả 4: phương án sai phải SAI thật). Lời giải NB 1–3 dòng, cuối "Vậy chọn X.". Câu Đúng/Sai: options = [], answer dạng "a) Đúng; b) Đúng; c) Sai.", lời giải mỗi ý một dòng "a) Đúng (lí do).".
- Đề bài tự luận đã chốt dưới đây: CHÉP NGUYÊN VĂN vào "statement" (chỉ đổi dấu chấm nhân "." thành $\cdot$ trong công thức, giữ thẻ [TH]/[VD] và thẻ [[nguon:…]] ở cuối đúng như đưa). Bài tự luận: options = [], answer = "".

## Các khối cần viết (key — yêu cầu)

nb3 — Trắc nghiệm. Kiến thức: bốn điểm cùng thuộc một đường tròn thì tạo thành tứ giác nội tiếp, tổng hai góc đối bằng $180^\circ$. Đề: "[NB] Cho bốn điểm $M$, $N$, $P$, $Q$ cùng thuộc đường tròn $(O)$ theo thứ tự đó. Khẳng định nào sau đây đúng?" Đáp án đúng: $\widehat{MNP} + \widehat{MQP} = 180^\circ$ (tứ giác $MNPQ$ nội tiếp, hai góc đối). Ba phương án sai gợi ý: $\widehat{MNP} = \widehat{MQP}$; $\widehat{MNP} + \widehat{NPQ} = 180^\circ$; $\widehat{NMQ} + \widehat{NPQ} = 90^\circ$. Đáp án đúng ở vị trí C.

nb4 — Trắc nghiệm. Kiến thức: đổi tên góc khi hai tia trùng nhau. Đề: "[NB] Cho ba điểm $K$, $B$, $C$ thẳng hàng, $B$ nằm giữa $K$ và $C$; điểm $E$ không thuộc đường thẳng $KC$. Góc nào sau đây bằng $\widehat{KCE}$?" Đáp án đúng: $\widehat{BCE}$ (tia $CK$ trùng tia $CB$). Ba phương án sai: $\widehat{KBE}$; $\widehat{CBE}$; $\widehat{KEC}$. Đáp án đúng ở vị trí A.

nb5 — Trắc nghiệm (chiều hệ thức tích ⇒ cặp tam giác). Đề: "[NB] Để chứng minh $SA \cdot SB = SC \cdot SD$, ta đổi thành tỉ lệ thức $\dfrac{SA}{SC} = \dfrac{SD}{SB}$. Cặp tam giác đồng dạng nào sau đây được viết đúng thứ tự đỉnh tương ứng?" Đáp án đúng $\triangle SAD \backsim \triangle SCB$. Ba phương án sai: $\triangle SAB \backsim \triangle SCD$; $\triangle SAD \backsim \triangle SBC$; $\triangle SDA \backsim \triangle SCB$. Đáp án đúng ở vị trí B. Lời giải: ghép đỉnh tương ứng $S \leftrightarrow S$, $A \leftrightarrow C$, $D \leftrightarrow B$.

nb6 — Trắc nghiệm (chiều đồng dạng ⇒ hệ thức tích). Đề: "[NB] Biết $\triangle IAB \backsim \triangle IDC$. Hệ thức nào sau đây đúng?" Đáp án đúng $IA \cdot IC = IB \cdot ID$ (từ $\dfrac{IA}{ID} = \dfrac{IB}{IC}$). Ba phương án sai: $IA \cdot ID = IB \cdot IC$; $IA \cdot IB = IC \cdot ID$; $IA \cdot DC = IB \cdot AB$. Đáp án đúng ở vị trí D.

nb7 — Trắc nghiệm. Kiến thức: tìm cặp góc bằng nhau có sẵn (góc chung) trước khi chứng minh đồng dạng. Đề: "[NB] Cho tam giác $ABC$, điểm $D$ thuộc cạnh $AB$, điểm $E$ thuộc cạnh $AC$ ($D$, $E$ khác $A$). Hai tam giác $ADE$ và $ACB$ có sẵn cặp góc bằng nhau nào?" Đáp án đúng $\widehat{DAE} = \widehat{CAB}$ (góc chung). Ba phương án sai: $\widehat{ADE} = \widehat{ACB}$; $\widehat{AED} = \widehat{ABC}$; $\widehat{ADE} = \widehat{ABC}$ (ba cặp này chưa chắc bằng nhau, phải chứng minh hoặc sai). Đáp án đúng ở vị trí C. Lời giải nêu: hai tia $AD$, $AB$ trùng nhau và hai tia $AE$, $AC$ trùng nhau nên $\widehat{DAE} = \widehat{CAB}$.

nb8 — Đúng/Sai (3 ý a, b, c). Đề: "[NB] Phát biểu nào đúng, phát biểu nào sai?[[br]]a) Nếu $\widehat{A_1} = \widehat{M}$ (trong đường tròn ngoại tiếp một tứ giác nội tiếp) và $\widehat{M} = \widehat{B_1}$ (trong đường tròn $(O)$) thì $\widehat{A_1} = \widehat{B_1}$.[[br]]b) Nếu $KB \cdot KC = KE \cdot KF$ và $KB \cdot KC = KA \cdot KM$ thì $KE \cdot KF = KA \cdot KM$.[[br]]c) Khi viết hai góc nội tiếp bằng nhau, chỉ cần ghi \textquotedblleft cùng chắn một cung\textquotedblright{} mà không cần nêu tên đường tròn đang xét." Đáp án a) Đúng (bắc cầu hai góc qua góc trung gian $\widehat{M}$); b) Đúng (hai tích cùng bằng $KB \cdot KC$); c) Sai (phải nêu xét đường tròn nào và cùng chắn cung nào).

vd1 — Ví dụ mẫu mức TH (giáo viên chữa). Đề (statement, chép nguyên): "Cho đường tròn $(O)$ và dây cung $AB$ khác đường kính. Trên tia đối của tia $AB$ lấy điểm $C$. Từ điểm chính giữa $P$ của cung lớn $AB$ kẻ đường kính $PQ$ của đường tròn $(O)$ cắt dây $AB$ tại $D$. Tia $CP$ cắt đường tròn $(O)$ tại điểm $I$ (điểm $I$ khác điểm $P$). Các dây $AB$ và $QI$ cắt nhau tại $K$; biết tứ giác $PDKI$ nội tiếp. Chứng minh rằng $CI \cdot CP = CK \cdot CD$."
  Thứ tự điểm trên hình: $C$, $A$, $K$, $D$, $B$ nằm trên một đường thẳng theo đúng thứ tự đó; $I$ nằm giữa $C$ và $P$; $K$ nằm giữa $I$ và $Q$.
  "solution" = PHẦN LỜI GIẢI dạng điền khuyết (KHÔNG có chữ "Lời giải", KHÔNG có "Vẽ hình đúng"): dùng góc ngoài của tứ giác nội tiếp $PDKI$: $\widehat{PIK} + \widehat{PDK} = 180^\circ$ (tổng hai góc đối), $\widehat{CIK} + \widehat{PIK} = 180^\circ$ (kề bù, vì $I$ nằm giữa $C$ và $P$) $\Rightarrow \widehat{CIK} = \widehat{PDK}$; vì $K$ nằm giữa $C$ và $D$ nên $\widehat{PDK} = \widehat{PDC}$, hay $\widehat{CIK} = \widehat{CDP}$; xét $\triangle CIK$ và $\triangle CDP$ có $\widehat{ICK} = \widehat{DCP}$ (góc chung), $\widehat{CIK} = \widehat{CDP}$ $\Rightarrow \triangle CIK \backsim \triangle CDP$ (g-g) $\Rightarrow \dfrac{CI}{CD} = \dfrac{CK}{CP}$; Vậy $CI \cdot CP = CK \cdot CD$. KHÔNG dùng góc vuông. Đặt khoảng 8–10 ô [[fill:…]] vào các chỗ học sinh cần tự nghĩ (tên tứ giác, góc bằng nhau, căn cứ, cặp tam giác, tỉ lệ thức, kết luận), ví dụ "$\widehat{CIK} = [[fill:\widehat{PDK}]]$", "$[[fill:\triangle CIK \backsim \triangle CDP]]$ (g-g)". Ô fill nằm TRONG $…$ khi là công thức (như mẫu), là chữ thì ngoài $…$.

th1 — Bài TH, đề (chép nguyên): "[TH] Cho tam giác $ABC$ nhọn. Đường tròn $(O)$ đường kính $BC$ cắt $AB$, $AC$ lần lượt tại $E$ và $D$; $BD$ cắt $CE$ tại $H$. Chứng minh $AB \cdot AE = AC \cdot AD$. [[nguon:Đề kiểm tra cuối kỳ II Phòng GD\&ĐT Gia Lâm, 2024--2025, Bài IV.2b]]"
  Lời giải BẮT BUỘC dùng tứ giác nội tiếp: bốn điểm $B$, $E$, $D$, $C$ cùng thuộc $(O)$ nên tứ giác $BEDC$ nội tiếp; dùng góc ngoài tại $D$: $\widehat{EDC} + \widehat{EBC} = 180^\circ$, $\widehat{ADE} + \widehat{EDC} = 180^\circ$ (kề bù, vì $D$ nằm giữa $A$ và $C$) $\Rightarrow \widehat{ADE} = \widehat{EBC} = \widehat{ABC}$ ($E$ nằm giữa $A$ và $B$); xét $\triangle ADE$ và $\triangle ABC$ (góc chung $\widehat{A}$) $\Rightarrow \triangle ADE \backsim \triangle ABC$ (g-g) $\Rightarrow \dfrac{AD}{AB} = \dfrac{AE}{AC}$ $\Rightarrow$ Vậy $AB \cdot AE = AC \cdot AD$. (Thứ tự các điểm trên $(O)$: $B$, $E$, $D$, $C$.)

vd2 — Bài VD đích, đề (chép nguyên): "[VD] Cho đường tròn $(O)$ và dây cung $BC$ cố định không đi qua $O$. Lấy điểm $A$ di động trên cung lớn $BC$ sao cho $AB < AC$ và $\triangle ABC$ nhọn. Các đường cao $BE$, $CF$ của $\triangle ABC$ cắt nhau tại $H$; biết bốn điểm $B$, $C$, $E$, $F$ cùng thuộc một đường tròn. Gọi $K$ là giao điểm của $EF$ và $BC$. Gọi $M$ là giao điểm của $AK$ với đường tròn $(O)$ ($M$ khác $A$). Chứng minh $KB \cdot KC = KE \cdot KF$ và $KE \cdot KF = KA \cdot KM$. [[nguon:Đề giữa kì II THCS Phúc Đồng (Long Biên), 2024--2025, đề số 901, Bài IV.2b--c]]"
  Thứ tự điểm: $K$, $B$, $C$ thẳng hàng với $B$ nằm giữa $K$ và $C$; $K$, $F$, $E$ thẳng hàng với $F$ nằm giữa $K$ và $E$; $K$, $M$, $A$ thẳng hàng với $M$ nằm giữa $K$ và $A$; bốn điểm trên $(O)$ theo thứ tự $A$, $M$, $B$, $C$.
  Lời giải: (1) tứ giác $BCEF$ nội tiếp: $\widehat{BFE} + \widehat{BCE} = 180^\circ$, $\widehat{KFB} + \widehat{BFE} = 180^\circ$ (kề bù) $\Rightarrow \widehat{KFB} = \widehat{BCE} = \widehat{KCE}$; $\triangle KFB \backsim \triangle KCE$ (g-g, góc chung $\widehat{K}$) $\Rightarrow \dfrac{KF}{KC} = \dfrac{KB}{KE} \Rightarrow KB \cdot KC = KE \cdot KF$.
  (2) Bốn điểm $A$, $M$, $B$, $C$ cùng thuộc $(O)$ nên tứ giác $AMBC$ nội tiếp: $\widehat{AMB} + \widehat{ACB} = 180^\circ$; $\widehat{KMB} + \widehat{AMB} = 180^\circ$ (kề bù) $\Rightarrow \widehat{KMB} = \widehat{ACB} = \widehat{KCA}$; $\triangle KMB \backsim \triangle KCA$ (g-g, góc chung $\widehat{AKC}$) $\Rightarrow \dfrac{KM}{KC} = \dfrac{KB}{KA} \Rightarrow KA \cdot KM = KB \cdot KC$. Mà $KB \cdot KC = KE \cdot KF$ (chứng minh trên). Vậy $KB \cdot KC = KE \cdot KF$ và $KE \cdot KF = KA \cdot KM$.

btvn_th1 — Bài TH về nhà, đề (chép nguyên): "[TH] Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O; R)$. Các đường cao $AD$, $BE$, $CF$ của tam giác $ABC$ cắt nhau tại $H$. Chứng minh $DB \cdot DC = DH \cdot DA$. [[nguon:Đề giữa kì II THCS Nguyễn Du (Hoàn Kiếm), 2024--2025, Bài 4b1]]"
  Lời giải BẮT BUỘC qua tứ giác nội tiếp: $\widehat{ADB} = \widehat{AEB} = 90^\circ$ nên $D$, $E$ cùng thuộc đường tròn đường kính $AB$, tứ giác $ABDE$ nội tiếp; trong đường tròn ngoại tiếp tứ giác $ABDE$: $\widehat{DAE} = \widehat{DBE}$ (hai góc nội tiếp cùng chắn cung $DE$); đổi tên ($E \in AC$, $H \in BE$): $\widehat{DAC} = \widehat{DBH}$; $\triangle DBH \backsim \triangle DAC$ (g-g, $\widehat{BDH} = \widehat{ADC} = 90^\circ$) $\Rightarrow \dfrac{DB}{DA} = \dfrac{DH}{DC}$; Vậy $DB \cdot DC = DH \cdot DA$.

btvn_th2 — Bài TH về nhà, đề (chép nguyên): "[TH] Cho $\triangle ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Ba đường cao $AD$, $BE$, $CF$ của $\triangle ABC$ đồng quy tại $H$. Chứng minh $AE \cdot AC = AH \cdot AD$. [[nguon:Đề thi thử vào 10 lần 3 THCS Thọ Lộc (Phúc Thọ), 2026--2027, Bài IV.2b]]"
  Lời giải BẮT BUỘC qua tứ giác nội tiếp: $\widehat{HDC} = \widehat{HEC} = 90^\circ$ nên $D$, $E$ cùng thuộc đường tròn đường kính $HC$, tứ giác $CDHE$ nội tiếp; $\widehat{DHE} + \widehat{DCE} = 180^\circ$ (tổng hai góc đối); $\widehat{AHE} + \widehat{DHE} = 180^\circ$ (kề bù, vì $H$ nằm giữa $A$ và $D$) $\Rightarrow \widehat{AHE} = \widehat{DCE} = \widehat{ACD}$ ($E \in AC$); $\triangle AHE \backsim \triangle ACD$ (g-g, góc chung $\widehat{HAE} = \widehat{CAD}$) $\Rightarrow \dfrac{AH}{AC} = \dfrac{AE}{AD}$; Vậy $AE \cdot AC = AH \cdot AD$.

btvn_vd — Bài VD về nhà, đề (chép nguyên): "[VD] Cho đường tròn tâm $(O)$ và một điểm $A$ nằm ngoài đường tròn. Từ điểm $A$ kẻ tiếp tuyến $AB$ với đường tròn $(O)$ ($B$ là tiếp điểm) và kẻ đường kính $BC$. Trên đoạn thẳng $CO$ lấy điểm $I$ ($I$ khác $O$, $I$ khác $C$). Đường thẳng $IA$ cắt $(O)$ tại hai điểm $D$ và $E$ ($D$ nằm giữa $A$ và $E$). Gọi $H$ là trung điểm của đoạn thẳng $DE$; biết tứ giác $ABOH$ là tứ giác nội tiếp. Từ điểm $E$ kẻ đường thẳng song song với $AO$ và cắt $BC$ tại điểm $K$. Chứng minh $IB \cdot IK = IH \cdot IE$. [[nguon:Đề giữa kì II THCS Nam Từ Liêm, 2025--2026, Bài IV.2b]]"
  Thứ tự điểm: trên đường thẳng $AE$: $A$, $D$, $H$, $I$, $E$ theo thứ tự đó; trên đường thẳng $BC$: $B$, $O$, $I$, $K$, $C$ theo thứ tự đó.
  Lời giải: trong đường tròn ngoại tiếp tứ giác nội tiếp $ABOH$: $\widehat{HAO} = \widehat{HBO}$ (hai góc nội tiếp cùng chắn cung $HO$); đổi tên ($H$, $I$ thuộc tia $AE$ nên $\widehat{HAO} = \widehat{IAO}$; $O$, $I$ thuộc tia $BC$ nên $\widehat{HBO} = \widehat{HBI}$); $EK \parallel AO$ nên $\widehat{IEK} = \widehat{IAO}$ (hai góc so le trong); $\Rightarrow \widehat{IEK} = \widehat{IBH}$; $\widehat{BIH} = \widehat{EIK}$ (hai góc đối đỉnh); $\triangle IBH \backsim \triangle IEK$ (g-g) $\Rightarrow \dfrac{IB}{IE} = \dfrac{IH}{IK}$; Vậy $IB \cdot IK = IH \cdot IE$.

Trả về "khoi" theo đúng thứ tự: nb3, nb4, nb5, nb6, nb7, nb8, vd1, th1, vd2, btvn_th1, btvn_th2, btvn_vd. "ghi_chu": ghi chỗ nào bạn phân vân.
'''


def main():
    v = {"id": VID, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT, "files": [],
         "schema": "scripts/gemini/schema/p4-2912-ch9.json", "timeout": "900s",
         "meta": {"loai": "sua-p4-ch9-9c-2912",
                  "seed": "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
                          "phieu-4-tu-giac-noi-tiep-bac-cau-goc-he-thuc-tich.json"}}
    out = REPO / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(PROMPT) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
