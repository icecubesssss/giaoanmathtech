#!/usr/bin/env python3
"""Giao Gemini viết chữ cho phiếu 3 ch.IX 9C (Chứng minh bốn điểm cùng thuộc một đường tròn), luật 30/11.
Claude chốt khung (TM phiếu 3, 16 dòng) + đáp án đúng; Gemini viết:
  - 9 câu NB tự soạn (nb-cau.json) → trắc nghiệm 4 phương án (options + answer) hoặc Đúng/Sai;
  - lời giải điền khuyết 2 ví dụ (Mê Linh ý a — mẫu TH; Nghĩa Tân đề 7 ý b phần đầu — mẫu VD), 12–20 ô;
  - lời giải 3 bài TH (Nam Từ Liêm ý a, Đền Lừ ý b phần đầu, SGK 9.41 tứ giác ANOP);
  - KTBC 3 câu (ôn phiếu 2: tứ giác nội tiếp) + ghi chú GV.
  .venv/bin/python scripts/gemini/viec_0112_p3_ch9_9c.py → .venv/bin/python scripts/gemini/tho.py --mot dung-0112-p3-ch9-9c
scripts/dung_phieu_3_ch9_9c.py đọc lại storage/gemini/xong/dung-0112-p3-ch9-9c.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/nb-trac-nghiem.json"
ID = "dung-0112-p3-ch9-9c"

P = r'''Bạn viết chữ cho phiếu bài tập Hình học lớp 9 (lớp học sinh yếu, SGK Kết nối tri thức, Chương IX). Chủ đề phiếu: CHỨNG MINH BỐN ĐIỂM CÙNG THUỘC MỘT ĐƯỜNG TRÒN. KHÔNG chạy lệnh, KHÔNG mở file.

## Cách chứng minh DUY NHẤT dùng trong phiếu (Thầy chốt, bắt buộc)
Tam giác vuông thì đỉnh góc vuông thuộc đường tròn đường kính là cạnh huyền. Trình bày mỗi tam giác hai dòng:
  "$CH \perp AD$ tại $H \Rightarrow \triangle AHC$ vuông tại $H$"
  "$\Rightarrow A, H, C$ cùng thuộc đường tròn đường kính $AC$."
rồi câu cuối "Vậy bốn điểm … cùng thuộc đường tròn đường kính …". KHÔNG gọi trung điểm, KHÔNG dùng "trung tuyến bằng nửa cạnh huyền", KHÔNG dùng dấu hiệu "tổng hai góc đối bằng $180^\circ$" hay "góc ngoài" (SGK chỉ có định lí thuận). Đề hỏi "tứ giác … nội tiếp" thì kết luận "Vậy bốn điểm … cùng thuộc đường tròn đường kính …, tức tứ giác … nội tiếp đường tròn đó." (định nghĩa tứ giác nội tiếp: bốn đỉnh cùng thuộc một đường tròn).
Không lập luận tắt: mỗi góc vuông phải có căn cứ ngắn (tiếp tuyến ⊥ bán kính tại tiếp điểm; góc nội tiếp chắn nửa đường tròn; giả thiết vuông góc; tam giác cân có trung tuyến đồng thời là đường cao).

## Trình bày chung (bắt buộc)
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\perp$, $\Rightarrow$. Mỗi bước một dòng, các dòng nối bằng [[br]]. KHÔNG dùng dấu ⇔ / \Leftrightarrow.
- Cấm chữ: "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy", "khuôn", "nhắc nhanh", chữ IN HOA để nhấn; không dùng ";" nối hai bước.
- JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).

## Việc 1 — 9 câu Nhận biết (ôn kiến thức tổng quát) → trắc nghiệm hoặc Đúng/Sai
Mỗi câu trả về "statement" (bắt đầu bằng "[NB] ", câu hỏi ngắn rõ, KHÔNG ghi A/B/C/D trong statement), "options" (đúng 4 chuỗi ngắn, không ghi chữ A./B. đầu), "answer" (chữ cái), "solution" (1–2 dòng: căn cứ rồi "Vậy chọn X."). ĐÚNG MỘT phương án đúng; 3 nhiễu là lỗi HS hay mắc; không trùng nhau, không hai phương án cùng đúng. Phân bố chữ của đáp án đúng khác nhau giữa các câu (không dồn một chữ). Riêng câu có ghi "ĐÚNG/SAI" thì: "statement" = "[NB] Xét tính Đúng/Sai của khẳng định sau:", "options" = [ đúng MỘT chuỗi là khẳng định ], "answer" = "Đúng" hoặc "Sai", "solution" = căn cứ + "Vậy khẳng định \textbf{Đúng}." (hoặc Sai).
Câu gốc (giữ đúng ý kiến thức, chỉ viết lại cho thành câu trắc nghiệm):
- "Bài 2." ĐÚNG/SAI: Nếu tứ giác $MNPQ$ có $\widehat{M} = 90^\circ$ và $\widehat{P} = 90^\circ$ thì tứ giác $MNPQ$ nội tiếp đường tròn đường kính $NQ$. Đáp án: Đúng (hai tam giác $MNQ$, $PNQ$ vuông tại $M$, $P$ có chung cạnh huyền $NQ$).
- "Bài 3." Nếu bốn điểm $A, B, C, D$ cùng cách đều một điểm $O$ một khoảng bằng $R$ thì bốn điểm đó nằm trên đường nào? Đáp án đúng: đường tròn tâm $O$, bán kính $R$ (định nghĩa đường tròn).
- "Bài 4." Hai tam giác vuông $ABD$ (vuông tại $B$) và $ACD$ (vuông tại $C$) có chung cạnh huyền $AD$. Tâm đường tròn đi qua bốn điểm $A, B, C, D$ là điểm nào? Đáp án đúng: trung điểm của $AD$. (Nhiễu gợi ý: điểm $A$; điểm $D$; trung điểm của $BC$.)
- "Bài 5." Tiếp tuyến của đường tròn có tính chất gì đối với bán kính đi qua tiếp điểm? Đáp án đúng: vuông góc với bán kính đi qua tiếp điểm.
- "Bài 6." $\widehat{AMB}$ là góc nội tiếp chắn nửa đường tròn đường kính $AB$. Tam giác $AMB$ là tam giác gì? Đáp án đúng: tam giác vuông tại $M$. (Nhiễu: vuông tại $A$; cân tại $M$; đều.)
- "Bài 7." Trong một đường tròn, đường kính vuông góc với một dây (dây không đi qua tâm) thì đi qua điểm nào của dây đó? Đáp án đúng: trung điểm của dây.
- "Bài 8." Tam giác $ABC$ cân tại $A$ có $AH$ là đường cao. Khi đó $AH$ còn là những đường nào của tam giác $ABC$? Đáp án đúng: đường trung tuyến, đường phân giác, đường trung trực (ứng với cạnh $BC$). Nhiễu phải SAI rõ (vd thiếu/sai một đường thì phương án đó phải nói "chỉ là …" để không thành cùng đúng).
- "Bài 13." (bài về nhà) Trong tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng bao nhiêu phần cạnh huyền? Đáp án đúng: bằng nửa cạnh huyền.
- "Bài 14." (bài về nhà) Hai góc kề bù có tổng bằng $180^\circ$. Nếu $\widehat{xOy} + \widehat{yOz} = 180^\circ$ và $\widehat{yOz} + \widehat{tOz} = 180^\circ$ thì khẳng định nào đúng? Đáp án đúng: $\widehat{xOy} = \widehat{tOz}$ (hai góc cùng bù với $\widehat{yOz}$). Solution: $\widehat{xOy} = 180^\circ - \widehat{yOz} = \widehat{tOz}$.

## Việc 2 — lời giải mẫu ĐIỀN KHUYẾT cho 2 ví dụ
Trả về "statement": "", "options": [], "answer": "", "solution": CHỈ phần lời giải (không ghi chữ "Lời giải", không chép đề, không bắt đầu bằng [[br]]).
Quy tắc khoét (Thầy chê bản cũ "mớm quá"): in sẵn CHỈ khung câu ("Xét", "tại", "nên", "là tiếp tuyến", "cùng thuộc đường tròn đường kính", "Vậy", dấu, tên điểm có sẵn trong đề). KHOÉT bằng [[fill:đáp án]]: căn cứ/lí do (vd [[fill:góc nội tiếp chắn nửa đường tròn]], [[fill:đường cao]]), số đo $[[fill:90^\circ]]$, tên tam giác vuông $[[fill:\triangle AHC]]$, đỉnh góc vuông, đường kính $[[fill:AC]]$, kết luận "Vậy …" khoét đường kính. Mỗi dòng ÍT NHẤT 2 ô (dòng ngắn mở đầu được 1 ô). Tổng mỗi ví dụ 12–20 ô. Một dòng có từ 3 ô liền nhau trở lên thì TÁCH thành 2 dòng. Ô trong công thức đặt TRONG $…$ ($\widehat{AIC} = [[fill:90^\circ]]$), ô là chữ đặt NGOÀI $…$; không lồng $ trong ô; đáp án ô không chứa "]" hay "|". Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại.
- "Ví dụ 1" (mẫu cho bài Thông hiểu). Đề: Cho đường tròn $(O; R)$. Tam giác đều $ABC$ nội tiếp đường tròn $(O)$. Trên cung nhỏ $BC$ lấy điểm $D$ sao cho $BD < DC$. Gọi $E$ là giao điểm của $AD$ và $BC$. Vẽ đường cao $AI$ của tam giác $ABC$. Kẻ $CH$ vuông góc với $AD$ tại $H$. Chứng minh bốn điểm $A$, $C$, $I$, $H$ cùng thuộc một đường tròn.
  Lời giải đúng: $AI$ là đường cao của $\triangle ABC$ ⇒ $AI \perp BC$ tại $I$ ⇒ $\widehat{AIC} = 90^\circ$ ⇒ $\triangle AIC$ vuông tại $I$ ⇒ $A, I, C$ cùng thuộc đường tròn đường kính $AC$. $CH \perp AD$ tại $H$ ⇒ $\widehat{AHC} = 90^\circ$ ⇒ $\triangle AHC$ vuông tại $H$ ⇒ $A, H, C$ cùng thuộc đường tròn đường kính $AC$. Vậy bốn điểm $A$, $C$, $I$, $H$ cùng thuộc đường tròn đường kính $AC$.
- "Ví dụ 2" (mẫu cho bài Vận dụng). Đề: Cho nửa đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ trên nửa đường tròn sao cho $AC > BC$. Kẻ $OH \perp AC$ tại $H$. Tia $OH$ cắt tiếp tuyến $Ax$ của nửa đường tròn tại điểm $D$. Gọi $E$ là giao điểm của $BD$ với nửa đường tròn. Chứng minh bốn điểm $A$, $D$, $E$, $H$ cùng thuộc một đường tròn.
  Lời giải đúng: $E$ thuộc nửa đường tròn đường kính $AB$ ⇒ $\widehat{AEB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) ⇒ $AE \perp BD$ tại $E$ ⇒ $\widehat{AED} = 90^\circ$ ⇒ $\triangle AED$ vuông tại $E$ ⇒ $A, E, D$ cùng thuộc đường tròn đường kính $AD$. $OH \perp AC$ tại $H$, $H$ nằm trên đoạn $OD$ ⇒ $\widehat{AHD} = 90^\circ$ ⇒ $\triangle AHD$ vuông tại $H$ ⇒ $A, H, D$ cùng thuộc đường tròn đường kính $AD$. Vậy bốn điểm $A$, $D$, $E$, $H$ cùng thuộc đường tròn đường kính $AD$.

## Việc 3 — lời giải (đáp án cho Sổ tay GV, KHÔNG có ô điền) cho 3 bài Thông hiểu
Trả về "statement": "", "options": [], "answer": "", "solution": lời giải như bài thi, mỗi bước một dòng, dòng đầu "Vẽ hình đúng." KHÔNG có ô [[fill:…]].
- "Bài 9." Đề: Cho đường tròn $(O)$ và điểm $A$ nằm ngoài đường tròn. Từ $A$ kẻ tiếp tuyến $AB$ với đường tròn ($B$ là tiếp điểm) và kẻ đường kính $BC$. Trên đoạn thẳng $CO$ lấy điểm $I$ ($I$ khác $O$, $C$). Đường thẳng $IA$ cắt $(O)$ tại hai điểm $D$ và $E$ ($D$ nằm giữa $A$ và $E$). Gọi $H$ là trung điểm của đoạn thẳng $DE$. Chứng minh tứ giác $ABOH$ là tứ giác nội tiếp.
  Ý giải: $AB$ là tiếp tuyến tại $B$ ⇒ $AB \perp OB$ ⇒ $\triangle ABO$ vuông tại $B$ ⇒ $A, B, O$ cùng thuộc đường tròn đường kính $AO$. $OD = OE$ (bán kính) ⇒ $\triangle ODE$ cân tại $O$, $OH$ là đường trung tuyến ($H$ trung điểm $DE$) nên $OH$ cũng là đường cao ⇒ $OH \perp DE$ ⇒ $\triangle AHO$ vuông tại $H$ ⇒ $A, H, O$ cùng thuộc đường tròn đường kính $AO$. Vậy $A, B, O, H$ cùng thuộc đường tròn đường kính $AO$, tức tứ giác $ABOH$ nội tiếp.
- "Bài 10." Đề: Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Gọi $M$ là trung điểm của $AC$, kẻ $AD \perp BM$ ($D \in BM$). Chứng minh bốn điểm $A$, $B$, $H$, $D$ cùng thuộc một đường tròn.
  Ý giải: $AH \perp BC$ ⇒ $\triangle AHB$ vuông tại $H$ ⇒ $A, H, B$ thuộc đường tròn đường kính $AB$. $AD \perp BM$ tại $D$ ⇒ $\triangle ADB$ vuông tại $D$ ⇒ $A, D, B$ thuộc đường tròn đường kính $AB$. Vậy bốn điểm thuộc đường tròn đường kính $AB$.
- "Bài 15." Đề: Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ (tâm $O$ không nằm trên cạnh nào của tam giác). Gọi $N$, $P$ lần lượt là trung điểm của các cạnh $CA$, $AB$. Chứng minh tứ giác $ANOP$ là tứ giác nội tiếp.
  Ý giải: $OA = OC$ (bán kính) ⇒ $\triangle OAC$ cân tại $O$, $ON$ là đường trung tuyến nên cũng là đường cao ⇒ $ON \perp AC$ ⇒ $\triangle ANO$ vuông tại $N$ ⇒ $A, N, O$ thuộc đường tròn đường kính $AO$. Tương tự $\triangle OAB$ cân tại $O$, $OP$ là trung tuyến nên $OP \perp AB$ ⇒ $\triangle APO$ vuông tại $P$ ⇒ $A, P, O$ thuộc đường tròn đường kính $AO$. Vậy … tứ giác $ANOP$ nội tiếp đường tròn đường kính $AO$.

## Việc 4 — "KTBC": kiểm tra bài cũ 3–5 phút (ôn bài trước: tứ giác nội tiếp), có hình kèm (hình: tứ giác $ABCD$ nội tiếp đường tròn $(O)$, biết $\widehat{BAD} = 70^\circ$)
Trả về "statement" = "Trả lời nhanh (xem hình bên):[[br]]1) …[[br]]2) …[[br]]3) …" gồm 3 câu hỏi miệng ngắn: (1) thế nào là tứ giác nội tiếp; (2) tứ giác $ABCD$ nội tiếp có $\widehat{BAD} = 70^\circ$, tính $\widehat{BCD}$ (đáp số $110^\circ$, định lí: tổng hai góc đối của tứ giác nội tiếp bằng $180^\circ$); (3) tam giác vuông thì ba đỉnh cùng thuộc đường tròn nào (đường tròn đường kính là cạnh huyền). "solution" = ghi chú cho GV: thời lượng + đáp án ba câu + một câu dẫn vào bài "hai tam giác vuông chung cạnh huyền thì bốn đỉnh cùng thuộc một đường tròn". "options": [], "answer": "".

## Tự soát trước khi trả
Mỗi câu trắc nghiệm đúng một phương án đúng, khớp đáp án đã cho; đếm số ô mỗi ví dụ; grep chữ cấm. Ghi nghi ngờ + số ô vào "ghi_chu".

## Đầu ra JSON: {"sua": [{"label": "Bài 2.", "statement": "...", "options": [...], "answer": "...", "solution": "..."}, ...], "ghi_chu": ""} — đủ 15 mục: Bài 2., Bài 3., Bài 4., Bài 5., Bài 6., Bài 7., Bài 8., Bài 13., Bài 14., Ví dụ 1, Ví dụ 2, Bài 9., Bài 10., Bài 15., KTBC.
'''


def main():
    assert SCHEMA.exists(), SCHEMA
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
