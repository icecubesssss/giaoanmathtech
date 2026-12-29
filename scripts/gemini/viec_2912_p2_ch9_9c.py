#!/usr/bin/env python3
"""Giao Gemini: soạn chữ phần sửa P2 ch.IX 9C (29/12/2026) — 8 NB trên lớp, 2 NB BTVN,
Ví dụ 2 khôi phục đủ ý tích, lời giải BTVN VD (Cụm THCS công lập HN 2026–2027 IV.2b1).

Claude đã chốt khung (bài nào, đề gốc, mức, kiến thức từng NB, đáp án đúng); Gemini chỉ viết câu chữ.
  .venv/bin/python scripts/gemini/viec_2912_p2_ch9_9c.py  →  python3 scripts/gemini/tho.py --mot p2-2912-ch9-9c --tu-duyet
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/p2-2912-ch9.json"

P = r'''Bạn là giáo viên Toán soạn phiếu Hình học lớp 9 (SGK Kết nối tri thức), lớp học sinh yếu–trung bình. KHÔNG chạy lệnh, KHÔNG mở file. Chỉ trả JSON đúng schema.

## Luật chung
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC \backsim \triangle DEF$, $\cdot$, $\perp$, $\dfrac{a}{b}$, $\text{sđ}\stackrel{\frown}{AM}$. Xuống dòng trong lời giải bằng [[br]]. JSON hợp lệ (gạch chéo nhân đôi).
- KHÔNG dùng "⇒" Unicode (dùng $\Rightarrow$), không viết tắt "ĐT", "TGNT", "cmt". Không dùng góc tạo bởi tiếp tuyến và dây, không dùng dấu hiệu đảo tứ giác nội tiếp.
- Lời giải nhịp đi thi: "Xét $(O)$: $\widehat{…} = \widehat{…}$ (hai góc nội tiếp cùng chắn cung …)", nêu điểm thuộc đoạn khi đổi tên góc (vd "($I \in AD$)"), kết thúc "Vậy …".
- Câu NB (Nhận biết): nhắc kiến thức TỔNG QUÁT, một bước tư duy, đọc riêng vẫn hiểu. Câu trắc nghiệm có đúng 4 phương án, chỉ MỘT phương án đúng (soát kĩ: phương án sai phải SAI thật, kể cả lí do). Đề NB bắt đầu bằng "[NB] ". Lời giải NB ngắn 1–3 dòng, cuối "Vậy chọn X." (hoặc với Đúng/Sai: liệt kê a) Đúng — lí do …).
- Hình TikZ (nếu yêu cầu): một dòng, khung \begin{tikzpicture}[line width=0.8pt, font=\small] … \end{tikzpicture}, đường tròn \draw[ink] (0,0) circle (1.1); toạ độ \coordinate có 3 chữ số thập phân, tính ĐÚNG để điểm nằm trên đường tròn/đường thẳng; nét \draw[ink]; chấm \foreach \p in {...}{\fill[ink] (\p) circle (1.2pt);}; nhãn \node[<hướng>=1pt] at (X) {$X$}; đặt hướng nhãn RA NGOÀI, không để nhãn nằm trên nét vẽ (nhãn tâm $O$ đặt ở góc trống, vd below right=2pt khi không có nét đi qua đó). Kí hiệu góc vuông bằng \draw[ink, line width=0.55pt] (…) -- (…) -- (…);

## Các khối cần viết (key — yêu cầu)

nb1 — [TỰ SOẠN] Trắc nghiệm có hình (Hình 1): bốn điểm $A, B, C, D$ cùng thuộc đường tròn $(O)$, $C$ và $D$ cùng nằm trên cung lớn $AB$ (vẽ dây $AB$, $CA$, $CB$, $DA$, $DB$; KHÔNG vẽ hai dây cắt nhau kiểu $AB$ cắt $CD$). Hỏi góc nào bằng $\widehat{ACB}$. Đáp án đúng: $\widehat{ADB}$ (hai góc nội tiếp cùng chắn cung $AB$). Ba phương án sai: $\widehat{CAD}$, $\widehat{ABD}$, $\widehat{CBD}$ (đảm bảo trên hình các góc này KHÔNG bằng $\widehat{ACB}$). Đáp án đặt ở vị trí A.

nb5 — [TỰ SOẠN] Trả lời ngắn, không hình: Cho đường tròn $(O)$ đường kính $AB$, điểm $C$ thuộc $(O)$ ($C \ne A, B$). Trên tia đối của tia $CA$ lấy điểm $E$. Tính số đo $\widehat{BCE}$. Đáp án $90^\circ$ ($\widehat{ACB} = 90^\circ$ góc nội tiếp chắn nửa đường tròn; $\widehat{BCE}$ kề bù với $\widehat{ACB}$).

nb6 — [TỰ SOẠN] Trắc nghiệm không hình (chiều: đồng dạng ⇒ hệ thức tích): "Biết $\triangle MAB \backsim \triangle MCD$. Hệ thức nào sau đây ĐÚNG?" Đáp án đúng $MA \cdot MD = MB \cdot MC$ (từ $\dfrac{MA}{MC} = \dfrac{MB}{MD}$). Ba phương án sai: $MA \cdot MB = MC \cdot MD$; $MA \cdot MC = MB \cdot MD$; $MA \cdot MD = MC \cdot AB$. Đáp án ở vị trí B.

nb7 — [TỰ SOẠN] Trắc nghiệm không hình (chiều: hệ thức tích ⇒ cặp tam giác): "Để chứng minh $EA \cdot EB = EC \cdot ED$, ta viết tỉ lệ thức $\dfrac{EA}{EC} = \dfrac{ED}{EB}$. Cặp tam giác nào sau đây viết ĐÚNG thứ tự đỉnh tương ứng để chứng minh đồng dạng?" Đáp án đúng $\triangle EAD \backsim \triangle ECB$. Ba phương án sai: $\triangle EAD \backsim \triangle EBC$; $\triangle EAC \backsim \triangle EBD$; $\triangle EAB \backsim \triangle ECD$. Đáp án ở vị trí C.

nb8 — [TỰ SOẠN] Trắc nghiệm không hình (hệ thức bình phương ⇒ cặp tam giác): "Để chứng minh $PT^2 = PU \cdot PV$, ta viết tỉ lệ thức $\dfrac{PT}{PV} = \dfrac{PU}{PT}$. Cặp tam giác nào …?" Đáp án đúng $\triangle PTU \backsim \triangle PVT$. Ba phương án sai: $\triangle PTU \backsim \triangle PTV$; $\triangle PUT \backsim \triangle PVT$; $\triangle PTU \backsim \triangle VPT$. Đáp án ở vị trí D.

bt_nb1 — [TỰ SOẠN] Trắc nghiệm có hình (Hình 7): đường tròn $(O)$, dây $AB$ (không qua $O$), $P$ là điểm chính giữa cung lớn $AB$, đường kính $PQ$ cắt $AB$ tại $D$ (vẽ $OA$, $OB$, $AB$, $PQ$). Hỏi khẳng định nào ĐÚNG. Đáp án đúng: "$PQ \perp AB$ tại $D$". Lời giải: $\text{sđ}\stackrel{\frown}{PA} = \text{sđ}\stackrel{\frown}{PB}$ ($P$ là điểm chính giữa cung lớn $AB$) $\Rightarrow \widehat{AOP} = \widehat{BOP}$ (hai góc ở tâm chắn hai cung bằng nhau); $\triangle OAB$ cân tại $O$ ($OA = OB$) có $OD$ là đường phân giác nên đồng thời là đường cao $\Rightarrow PQ \perp AB$ tại $D$. Ba phương án sai hợp lí: "$D$ là trung điểm của $OP$"; "$\widehat{PAB} = 90^\circ$"; "$DA = DO$". Đáp án ở vị trí A.

bt_nb2 — [TỰ SOẠN] Trắc nghiệm không hình (đồng dạng ⇒ hệ thức bình phương): "Biết $\triangle NXY \backsim \triangle NYZ$. Hệ thức nào sau đây ĐÚNG?" Đáp án đúng $NY^2 = NX \cdot NZ$ (từ $\dfrac{NX}{NY} = \dfrac{NY}{NZ}$). Ba phương án sai: $NX^2 = NY \cdot NZ$; $NZ^2 = NX \cdot NY$; $XY^2 = NX \cdot NZ$. Đáp án ở vị trí C.

vd2_loigiai — Lời giải cho ví dụ (đề GỐC, chép đúng): "Cho nửa đường tròn $(O; R)$, đường kính $AB$ và điểm $M$ là trung điểm của đoạn $OA$. Đường thẳng qua $M$ và vuông góc với $AB$, cắt nửa đường tròn $(O)$ tại $C$. Lấy điểm $I$ bất kì thuộc đoạn $MC$. Tia $AI$ cắt nửa đường tròn $(O)$ tại điểm thứ hai $D$. Tia $MC$ cắt tia $BD$ tại $K$. Chứng minh tam giác $AMI$ đồng dạng với tam giác $KMB$ và $MI \cdot MK = \dfrac{3R^2}{4}$."
  Viết lời giải ĐIỀN KHUYẾT (dùng [[fill:đáp án]] cho chỗ HS điền, khoảng 10–14 chỗ). Giữ ý đồ: (1) $\widehat{AMI} = \widehat{KMB} = 90^\circ$; (2) $\widehat{ADB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn); (3) $\widehat{MAI} = \widehat{MKB}$ (cùng phụ với $\widehat{KBM}$, ghi rõ $I \in AD$, $D \in BK$); (4) $\triangle AMI \backsim \triangle KMB$ (g.g); (5) $\Rightarrow \dfrac{AM}{KM} = \dfrac{MI}{MB} \Rightarrow MI \cdot MK = AM \cdot MB$; (6) $M$ là trung điểm của $OA$ nên $AM = \dfrac{R}{2}$, $MB = MO + OB = \dfrac{R}{2} + R = \dfrac{3R}{2}$; (7) $MI \cdot MK = \dfrac{R}{2} \cdot \dfrac{3R}{2} = \dfrac{3R^2}{4}$. Vậy …. Sau mỗi dòng có phân số thêm \rule[-1.2ex]{0pt}{3.7ex} ở cuối dòng.

bt_vd_loigiai — Lời giải đầy đủ (không điền khuyết) cho bài VD: "Cho đường tròn $(O)$ và dây cung $AB$ khác đường kính. Trên tia đối của tia $AB$ lấy điểm $C$. Từ điểm chính giữa $P$ của cung lớn $AB$ kẻ đường kính $PQ$ của đường tròn $(O)$ cắt dây $AB$ tại $D$. Tia $CP$ cắt đường tròn $(O)$ tại điểm $I$ (điểm $I$ khác điểm $P$). Các dây $AB$ và $QI$ cắt nhau tại $K$. Chứng minh rằng $CI \cdot CP = CK \cdot CD$."
  Ý đồ: dòng đầu "Vẽ hình đúng."; (1) chứng minh $PQ \perp AB$ tại $D$ (như bt_nb1: hai cung $PA$, $PB$ bằng nhau $\Rightarrow$ hai góc ở tâm $\widehat{AOP} = \widehat{BOP}$, $\triangle OAB$ cân tại $O$ $\Rightarrow$ $OD$ là phân giác đồng thời đường cao) $\Rightarrow \widehat{CDP} = 90^\circ$ ($C \in AB$); (2) Xét $(O)$ đường kính $PQ$: $\widehat{PIQ} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn); vì $C, I, P$ thẳng hàng ($I$ nằm giữa $C$ và $P$) và $K \in IQ$ nên $\widehat{CIK} = 90^\circ$ (kề bù với $\widehat{PIK}$ hoặc lập luận tương đương, CHÍNH XÁC); (3) Xét $\triangle CIK$ và $\triangle CDP$: $\widehat{CIK} = \widehat{CDP} = 90^\circ$, $\widehat{ICK} = \widehat{DCP}$ (góc chung) $\Rightarrow \triangle CIK \backsim \triangle CDP$ (g.g) $\Rightarrow \dfrac{CI}{CD} = \dfrac{CK}{CP}$ $\Rightarrow CI \cdot CP = CK \cdot CD$. Vậy ….

## Đầu ra
{"khoi": [{"key": "nb1", "statement": "...", "options": ["...","...","...","..."], "answer": "A", "solution": "...", "tikz": "..."}, ...], "ghi_chu": "..."}
- Câu không có hình: "tikz": "". Câu trả lời ngắn / lời giải: "options": [], "answer" = đáp án ngắn (với vd2_loigiai, bt_vd_loigiai: "answer": "", "statement": "").
- Đủ 9 key: nb1, nb5, nb6, nb7, nb8, bt_nb1, bt_nb2, vd2_loigiai, bt_vd_loigiai.
'''


def main():
    item = {"type": "object", "required": ["key", "statement", "options", "answer", "solution", "tikz"],
            "properties": {"key": {"type": "string"}, "statement": {"type": "string"},
                           "options": {"type": "array", "items": {"type": "string"}},
                           "answer": {"type": "string"}, "solution": {"type": "string"}, "tikz": {"type": "string"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["khoi", "ghi_chu"], "properties": {
        "khoi": {"type": "array", "items": item}, "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    viec = {"id": "p2-2912-ch9-9c", "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", viec["id"])


main()
