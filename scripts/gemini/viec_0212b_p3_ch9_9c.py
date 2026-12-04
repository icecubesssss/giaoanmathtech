#!/usr/bin/env python3
"""Sửa phiếu 3 ch.IX 9C lần 1 (Thầy duyệt báo cáo 02/12/2026): KHÔNG dùng chiều đảo (tổng hai góc đối 180° ⇒ nội tiếp;
hai đỉnh kề nhìn cạnh dưới góc bằng nhau) vì SGK không có ⇒ chỉ dạy cách hai tam giác vuông chung cạnh huyền.
Gemini viết lại: thẻ LT1, câu NB Bài 2, 3, 12, lời giải điền khuyết Ví dụ 1, lời giải Bài 9.
    .venv/bin/python scripts/gemini/viec_0212b_p3_ch9_9c.py → python3 scripts/gemini/tho.py --mot sua-0212b-p3-ch9-9c
scripts/dung_phieu_3_ch9_9c_0212.py đọc đè các mục này từ storage/gemini/xong/sua-0212b-p3-ch9-9c.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/nb-trac-nghiem.json"
ID = "sua-0212b-p3-ch9-9c"

P = r'''Bạn sửa chữ cho phiếu Hình học lớp 9 (lớp học sinh YẾU, SGK Kết nối tri thức, Chương IX: chứng minh bốn điểm cùng thuộc một đường tròn, hai góc bằng nhau). KHÔNG chạy lệnh, KHÔNG mở file.

## Thầy chốt (bắt buộc)
SGK chỉ có định lí THUẬN (tứ giác nội tiếp thì tổng hai góc đối bằng $180^\circ$). TUYỆT ĐỐI KHÔNG dùng chiều đảo "tứ giác có tổng hai góc đối bằng $180^\circ$ thì nội tiếp", KHÔNG dùng "hai đỉnh kề cùng nhìn một cạnh dưới hai góc bằng nhau". Chỉ một cách chứng minh bốn điểm cùng thuộc một đường tròn: HAI TAM GIÁC VUÔNG CHUNG CẠNH HUYỀN — tam giác vuông thì đỉnh góc vuông thuộc đường tròn đường kính là cạnh huyền (tâm là trung điểm cạnh huyền, cách đều các đỉnh). Trình bày mỗi tam giác hai dòng: "… ⇒ $\triangle AEH$ vuông tại $E$" rồi "⇒ $A$, $E$, $H$ cùng thuộc đường tròn đường kính $AH$.", cuối "Vậy bốn điểm … cùng thuộc đường tròn đường kính …".

## Trình bày chung
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\perp$, $\Rightarrow$. Mỗi bước một dòng, nối bằng [[br]]. Không ⇔.
- Cấm chữ: "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy", "tổng hai góc đối", "nhìn … dưới hai góc bằng nhau"; không dùng ";" nối hai bước.
- JSON hợp lệ (gạch chéo ngược nhân đôi).

## Việc 1 — "LT1": thẻ "Phương pháp giải" Dạng 1 (≤ 60 chữ, không tính công thức). "statement" = nội dung; "options": [], "answer": "", "solution": "".
Các dòng bắt đầu "$\bullet$\; ", nối [[br]], cụm chính in \textbf{…}. Nội dung:
  dòng 1: tìm hai tam giác vuông có chung cạnh huyền: $\widehat{ACB} = \widehat{ADB} = 90^\circ$ $\Rightarrow$ $C$, $D$ cùng thuộc đường tròn đường kính $AB$ $\Rightarrow$ $A$, $B$, $C$, $D$ cùng thuộc đường tròn đường kính $AB$.
  dòng 2: tâm là trung điểm $O$ của cạnh huyền $AB$ ($OA = OB = OC = OD$).
  dòng 3: nhiều điểm (năm điểm) cùng nhìn $AB$ dưới góc vuông thì cùng thuộc đường tròn đường kính $AB$.
  dòng 4: tứ giác có bốn đỉnh cùng thuộc một đường tròn là tứ giác nội tiếp.

## Việc 2 — ba câu Nhận biết trắc nghiệm (ôn kiến thức tổng quát, tự đủ). Mỗi câu: "statement" bắt đầu "[NB] ", không ghi A/B/C/D trong statement; "options" đúng 4 chuỗi ngắn ≤ 55 ký tự; "answer" chữ cái; "solution" 1–2 dòng căn cứ rồi "Vậy chọn X.". Đúng MỘT phương án đúng.
- "Bài 2." (đáp án đúng chữ A) Tam giác $MNP$ vuông tại $M$. Điểm $M$ thuộc đường tròn nào? Đúng: đường tròn đường kính $NP$. Nhiễu: đường tròn đường kính $MN$; đường tròn đường kính $MP$; đường tròn tâm $M$ bán kính $NP$.
- "Bài 3." (đáp án đúng chữ B) $AB$ là đường kính của đường tròn $(O)$, điểm $C$ thuộc $(O)$ ($C$ khác $A$, $B$). Số đo $\widehat{ACB}$ bằng bao nhiêu? Đúng: $90^\circ$ (góc nội tiếp chắn nửa đường tròn). Nhiễu: $45^\circ$; $180^\circ$; $60^\circ$.
- "Bài 12." (bài về nhà; đáp án đúng chữ D) Tam giác $ABC$ vuông tại $A$, $O$ là trung điểm của $BC$. Khẳng định nào đúng? Đúng: $OA = OB = OC$. Nhiễu: $OA = BC$; $OA = AB$; $OA = 2\,OB$. Solution: trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.

## Việc 3 — "Ví dụ 1": lời giải mẫu ĐIỀN KHUYẾT (chỉ phần lời giải, không chữ "Lời giải", không bắt đầu bằng [[br]]). "statement": "", "options": [], "answer": "".
Đề: Cho tam giác $ABC$ có ba góc nhọn. Kẻ các đường cao $AF$, $BD$, $CE$ cắt nhau tại $H$. Chứng minh bốn điểm $A$, $E$, $D$, $H$ cùng thuộc một đường tròn.
Lời giải đúng: $CE$ là đường cao của $\triangle ABC$ ⇒ $CE \perp AB$ tại $E$ ⇒ $\triangle AEH$ vuông tại $E$ ⇒ $A$, $E$, $H$ cùng thuộc đường tròn đường kính $AH$. $BD$ là đường cao của $\triangle ABC$ ⇒ $BD \perp AC$ tại $D$ ⇒ $\triangle ADH$ vuông tại $D$ ⇒ $A$, $D$, $H$ cùng thuộc đường tròn đường kính $AH$. Vậy bốn điểm $A$, $E$, $D$, $H$ cùng thuộc đường tròn đường kính $AH$ (tâm là trung điểm của $AH$).
Quy tắc khoét: in sẵn CHỈ khung câu ("là", "của", "tại", "vuông tại", "cùng thuộc đường tròn đường kính", "Vậy", dấu, tên điểm có sẵn). Khoét bằng [[fill:đáp án]]: [[fill:đường cao]], $[[fill:AB]]$, $[[fill:\triangle AEH]]$, đỉnh góc vuông, đường kính $[[fill:AH]]$, kết luận. Mỗi dòng ≥ 2 ô; tổng 12–16 ô; không có 3 ô liền nhau trong một dòng (tách dòng). Ô trong công thức đặt TRONG $…$; ô là chữ đặt NGOÀI $…$; không lồng $ trong ô.

## Việc 4 — "Bài 9.": lời giải Sổ tay GV (không ô điền). "statement": "", "options": [], "answer": "".
Đề: Cho nửa đường tròn $(O; R)$ đường kính $AB$. Qua $A$ kẻ tia tiếp tuyến $Ax$ với nửa đường tròn. Trên tia $Ax$ lấy điểm $D$. Từ $D$ kẻ tiếp tuyến $DC$ với nửa đường tròn $(O)$ ($C$ là tiếp điểm, $C$ khác $A$). Chứng minh bốn điểm $A$, $O$, $C$, $D$ cùng thuộc một đường tròn.
Ý giải (dòng đầu "Vẽ hình đúng."): Vì $Ax$ là tiếp tuyến của $(O)$ tại $A$, $D \in Ax$ nên $DA \perp OA$ ⇒ $\triangle OAD$ vuông tại $A$ ⇒ $O$, $A$, $D$ cùng thuộc đường tròn đường kính $OD$. $DC$ là tiếp tuyến tại $C$ nên $DC \perp OC$ ⇒ $\triangle OCD$ vuông tại $C$ ⇒ $O$, $C$, $D$ cùng thuộc đường tròn đường kính $OD$. Vậy bốn điểm $A$, $O$, $C$, $D$ cùng thuộc đường tròn đường kính $OD$. (Căn cứ tiếp tuyến: tiếp tuyến vuông góc với bán kính tại tiếp điểm.)

## Đầu ra JSON: {"sua": [{"label": ..., "statement": ..., "options": [...], "answer": ..., "solution": ...}, ...], "ghi_chu": ""} — đủ 6 mục: LT1, Bài 2., Bài 3., Bài 12., Ví dụ 1, Bài 9. Ghi số ô Ví dụ 1 và nghi ngờ vào ghi_chu.
'''


def main():
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
