#!/usr/bin/env python3
"""Giao Gemini viết chữ PHIẾU 2 ch.IX 9C theo khung Thầy chốt 02/12/2026
(Tứ giác nội tiếp: tính góc + nhận biết bằng tổng hai góc đối; song song đã chuyển P4).

Claude chốt khung (mã câu, mức, thứ tự, đáp số đúng) trong KHUNG dưới đây; Gemini viết đề, lời giải,
ví dụ điền khuyết, thẻ lý thuyết + phương pháp giải (gọn như tài liệu Chủ đề 8), ghi chú GV.

  .venv/bin/python scripts/gemini/viec_0212_p2_ch9_9c.py
  python3 scripts/gemini/tho.py --mot dung-0212-p2-ch9-9c
  .venv/bin/python scripts/dung_phieu_2_ch9_9c_0212.py --ghi   # đọc storage/gemini/xong/dung-0212-p2-ch9-9c.json
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DE = json.loads((REPO / "storage/preview/ch9-khung-0212/de-cau.json").read_text(encoding="utf-8"))
ID = "dung-0212-p2-ch9-9c"
SCHEMA = REPO / "scripts/gemini/schema/phieu-p2-ch9-0212.json"


def de(ma):
    return DE[ma]["de"]


# (nhãn, mức, kiểu, mã nguồn | None, yêu cầu riêng)
KHUNG = [
    # ---------- Luyện tập 1 — Nhận biết (trên lớp) ----------
    ("Bài 1.", "NB", "tn", "sgk-9.18", "Chỉ lấy ý a): tứ giác nội tiếp $ABCD$ có $\\widehat{A}=60^\\circ$, $\\widehat{B}=80^\\circ$. "
     "Hỏi số đo $\\widehat{C}$, $\\widehat{D}$. Đúng: $\\widehat{C}=120^\\circ$, $\\widehat{D}=100^\\circ$. Nhiễu: (60°, 80°), (100°, 120°), (120°, 80°)."),
    ("Bài 2.", "NB", "tn", "tl-cd8-22-tr70", "Có hình vẽ sẵn (Hình 1): tứ giác $ABCD$ nội tiếp $(O)$, $\\widehat{ABC}=105^\\circ$. Hỏi $\\widehat{ADC}$. "
     "Giữ NGUYÊN 4 phương án và thứ tự của đề gốc: $85^\\circ$; $95^\\circ$; $75^\\circ$; $105^\\circ$. Đáp án C ($75^\\circ$). Đề ghi '(Hình 1)'."),
    ("Bài 3.", "NB", "tn", "sgk-9.38", "Giữ NGUYÊN 4 phương án và thứ tự của SGK. Đáp án D ($\\widehat{A}=140^\\circ$; vì $\\widehat A+\\widehat C=180^\\circ$, $\\widehat A-\\widehat C=100^\\circ$)."),
    ("Bài 4.", "NB", "tn", None, "TỰ SOẠN, ôn nhận xét góc ngoài của tứ giác nội tiếp. Hình 2 vẽ sẵn: tứ giác $ABCD$ nội tiếp $(O)$, $Cx$ là tia đối của tia $CB$, "
     "$\\widehat{BAD}=80^\\circ$. Hỏi $\\widehat{DCx}$. Đúng $80^\\circ$; nhiễu $100^\\circ$, $160^\\circ$, $40^\\circ$. Lời giải đi qua: $\\widehat{BCD}=180^\\circ-80^\\circ=100^\\circ$ (tổng hai góc đối), "
     "$\\widehat{DCx}=180^\\circ-\\widehat{BCD}$ (kề bù)."),
    ("Bài 5.", "NB", "tn", "sgk-b29-lt1", "Chỉ lấy ý b), có hình vẽ sẵn (Hình 3): tam giác $ABC$ có các đường cao $BE$, $CF$, $\\widehat{B}=60^\\circ$, $\\widehat{C}=80^\\circ$, "
     "biết tứ giác $BCEF$ nội tiếp. Hỏi cặp số đo $\\widehat{BFE}$, $\\widehat{CEF}$. Đúng: $\\widehat{BFE}=100^\\circ$, $\\widehat{CEF}=120^\\circ$ "
     "($\\widehat{BFE}$ đối $\\widehat{BCE}$, $\\widehat{CEF}$ đối $\\widehat{CBF}$). Nhiễu: (120°, 100°), (80°, 60°), (60°, 80°)."),
    ("Bài 6.", "NB", "tn", None, "TỰ SOẠN, ôn dấu hiệu nhận biết: 'Tứ giác $ABCD$ có $\\widehat{B}+\\widehat{D}=180^\\circ$. Khẳng định nào đúng?' "
     "Đúng: '$ABCD$ là tứ giác nội tiếp'. Nhiễu: '$\\widehat{A}+\\widehat{B}=180^\\circ$', '$\\widehat{A}=\\widehat{C}$', '$ABCD$ là hình chữ nhật'. "
     "TUYỆT ĐỐI không dùng nhiễu '$\\widehat A+\\widehat C=180^\\circ$' (cũng đúng)."),
    ("Bài 7.", "NB", "ds", "tl-tgnt-28-tr7", "Chỉ lấy ý a), dạng Đúng/Sai một khẳng định: 'Tứ giác $ABCD$ có $\\widehat{A}=100^\\circ$, $\\widehat{C}=75^\\circ$ là tứ giác nội tiếp.' "
     "Đáp án Sai ($100^\\circ+75^\\circ=175^\\circ\\ne180^\\circ$)."),
    ("Bài 8.", "NB", "tn", None, "TỰ SOẠN: 'Tứ giác $ABCD$ có $\\widehat{BAD}=\\widehat{BCD}=90^\\circ$. Đường tròn đi qua bốn đỉnh của tứ giác có đường kính là đoạn nào?' "
     "Đúng $BD$; nhiễu $AC$, $AB$, $CD$. Lời giải: tổng hai góc đối $90^\\circ+90^\\circ=180^\\circ$ nên nội tiếp; $\\triangle ABD$ vuông tại $A$ nên tâm là trung điểm cạnh huyền $BD$."),
    ("Bài 9.", "NB", "tn", None, "TỰ SOẠN, ôn kiến thức chương V: 'Đường thẳng $MB$ là tiếp tuyến của đường tròn $(O)$ tại $B$. Khẳng định nào đúng?' "
     "Đúng: $MB\\perp OB$ tại $B$. Nhiễu: $MB\\parallel OB$; $MB = OB$; $MB\\perp OM$."),
    # ---------- Luyện tập 2 — Thông hiểu ----------
    ("Ví dụ 1", "TH", "vd", "sgk-b29-vd2", "Ví dụ mẫu dạng tính góc, có hình vẽ sẵn (Hình 4). Đáp số: $\\widehat{BCD}=110^\\circ$, $\\widehat{CDA}=50^\\circ$, $\\widehat{BXC}=60^\\circ$ "
     "(xét tổng ba góc $\\triangle AXD$). Đề ghi 'như Hình 4'. Lời giải điền khuyết 12–16 ô."),
    ("Bài 10.", "TH", "tl", "tl-tgnt-8-tr3", "HS tự vẽ. Đáp số $\\widehat{BDC}=130^\\circ$: $\\widehat{BAC}=180^\\circ-60^\\circ-70^\\circ=50^\\circ$ (tổng ba góc $\\triangle ABC$); "
     "$D$ thuộc cung $BC$ không chứa $A$ nên $ABDC$ là tứ giác nội tiếp (bốn đỉnh thuộc $(O)$), $\\widehat{BAC}$ và $\\widehat{BDC}$ là hai góc đối ⇒ $\\widehat{BDC}=180^\\circ-50^\\circ=130^\\circ$."),
    ("Ví dụ 2", "TH", "vd", "tl-tgnt-47-tr10", "Chỉ lấy ý a), viết thành đề cụ thể: 'Cho hình thang cân $ABCD$ ($AB\\parallel CD$) như Hình 5. Chứng minh tứ giác $ABCD$ nội tiếp.' "
     "Lời giải: $\\widehat{ADC}=\\widehat{BCD}$ (hai góc kề một đáy của hình thang cân); $AB\\parallel CD$ ⇒ $\\widehat{BAD}+\\widehat{ADC}=180^\\circ$ (hai góc trong cùng phía) "
     "⇒ $\\widehat{BAD}+\\widehat{BCD}=180^\\circ$ ⇒ tứ giác $ABCD$ nội tiếp (tổng hai góc đối bằng $180^\\circ$). Điền khuyết 12–15 ô."),
    ("Bài 11.", "TH", "tl", "tl-cd8-35-tr72", "Chỉ lấy ý a), HS tự vẽ, ghi đủ giả thiết như đề gốc. Lời giải: $MB$ là tiếp tuyến tại $B$ ⇒ $OB\\perp MB$ ⇒ $\\widehat{OBF}=90^\\circ$ ($F$ thuộc tia $MB$); "
     "$IF\\perp OI$ ⇒ $\\widehat{OIF}=90^\\circ$; tứ giác $OIFB$ có $\\widehat{OIF}+\\widehat{OBF}=180^\\circ$, hai góc này ở hai đỉnh đối nhau ⇒ $OIFB$ nội tiếp ⇒ bốn điểm $O$, $I$, $F$, $B$ cùng thuộc một đường tròn. "
     "(Đã kiểm bằng toạ độ: $I$ và $B$ nằm khác phía đối với $OF$.)"),
    # ---------- Vận dụng ----------
    ("Ví dụ 3", "VD", "vd", "tl-cd8-3-tr65", "Ví dụ mẫu VD, có hình vẽ sẵn (Hình 6). Viết đề đủ giả thiết: 'Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ như Hình 6. Tia $CD$ cắt tia $BA$ tại $E$, "
     "tia $CB$ cắt tia $DA$ tại $F$. Biết $\\widehat{AED}=30^\\circ$, $\\widehat{AFB}=40^\\circ$. Tính số đo các góc của tứ giác $ABCD$.' "
     "Lời giải (KHÔNG dùng 'tính chất góc ngoài của tam giác' — SGK lớp 7 KNTT không có; dùng tổng ba góc + kề bù): đặt $\\widehat{DAE}=\\widehat{BAF}=x$ (đối đỉnh). "
     "Xét $\\triangle ADE$: $\\widehat{ADE}=180^\\circ-x-30^\\circ$ nên $\\widehat{CDA}=180^\\circ-\\widehat{ADE}=x+30^\\circ$ (kề bù). Tương tự xét $\\triangle ABF$: $\\widehat{CBA}=x+40^\\circ$. "
     "$\\widehat{CDA}+\\widehat{CBA}=180^\\circ$ (tứ giác nội tiếp) ⇒ $2x+70^\\circ=180^\\circ$ ⇒ $x=55^\\circ$. Vậy $\\widehat{CDA}=85^\\circ$, $\\widehat{CBA}=95^\\circ$, "
     "$\\widehat{BAD}=180^\\circ-x=125^\\circ$ (kề bù), $\\widehat{BCD}=180^\\circ-125^\\circ=55^\\circ$. Điền khuyết 16–20 ô."),
    ("Bài 12.", "VD", "tl", "sgk-9.32", "HS tự vẽ. Viết đề không nhắc hình, chỉ rõ vị trí điểm: 'Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Tia $AB$ cắt tia $DC$ tại $E$, "
     "tia $AD$ cắt tia $BC$ tại $F$. Biết $\\widehat{BEC}=40^\\circ$, $\\widehat{DFC}=20^\\circ$. Tính số đo các góc của tứ giác $ABCD$.' "
     "Đáp số (đã kiểm bằng cung): $\\widehat{A}=60^\\circ$, $\\widehat{B}=100^\\circ$, $\\widehat{C}=120^\\circ$, $\\widehat{D}=80^\\circ$. Lời giải: xét $\\triangle ADE$: $\\widehat{A}+\\widehat{ADC}=140^\\circ$; "
     "xét $\\triangle ABF$: $\\widehat{A}+\\widehat{ABC}=160^\\circ$; cộng lại và dùng $\\widehat{ABC}+\\widehat{ADC}=180^\\circ$ ⇒ $2\\widehat{A}=120^\\circ$."),
    # ---------- BTVN ----------
    ("Bài 13.", "NB", "tn", "sgk-9.18", "Chỉ lấy ý c): $\\widehat{C}=100^\\circ$, $\\widehat{D}=60^\\circ$. Đúng: $\\widehat{A}=80^\\circ$, $\\widehat{B}=120^\\circ$. Nhiễu: (100°, 60°), (120°, 80°), (80°, 60°)."),
    ("Bài 14.", "NB", "tn", "tl-cd8-25-tr70", "Giữ NGUYÊN 4 phương án và thứ tự đề gốc: $115^\\circ$; $55^\\circ$; $65^\\circ$; $25^\\circ$. Đáp án C. Ghi rõ $M$ nằm trên tia đối của tia $CD$ (cạnh $AB$ và $CD$ kéo dài cắt nhau tại $M$, $C$ nằm giữa $D$ và $M$). "
     "Lời giải: $\\widehat{BCD}=180^\\circ-65^\\circ=115^\\circ$, $\\widehat{BCM}=180^\\circ-115^\\circ=65^\\circ$ (kề bù)."),
    ("Bài 15.", "NB", "ds", "tl-tgnt-28-tr7", "Chỉ lấy ý c), Đúng/Sai một khẳng định: 'Tứ giác $ABCD$ có điểm $O$ thoả mãn $OA=OB=OC=OD$ là tứ giác nội tiếp đường tròn $(O)$.' Đáp án Đúng (bốn đỉnh thuộc đường tròn tâm $O$ bán kính $OA$)."),
    ("Bài 16.", "TH", "tl", "tl-tgnt-7-tr3", "Chỉ lấy ý a): $\\widehat{A}=3\\widehat{C}$, $\\widehat{B}=5\\widehat{D}$. Đáp số $\\widehat{A}=135^\\circ$, $\\widehat{C}=45^\\circ$, $\\widehat{B}=150^\\circ$, $\\widehat{D}=30^\\circ$. Bài không cần vẽ hình."),
    ("Bài 17.", "TH", "tl", "tl-tgnt-9-tr3", "Chỉ lấy ý a), viết thành đề không hình: 'Cho tứ giác $ABCD$ nội tiếp một đường tròn, $Ax$ là tia đối của tia $AB$. Biết $\\widehat{ADC}=78^\\circ$, $\\widehat{DAx}=50^\\circ$. "
     "Tính số đo các góc $\\widehat{ABC}$ và $\\widehat{BCD}$.' Đáp số $\\widehat{ABC}=102^\\circ$, $\\widehat{BCD}=50^\\circ$ (qua $\\widehat{BAD}=130^\\circ$ kề bù)."),
    ("Bài 18.", "TH", "tl", "gk1-chu-van-an-2026-4.2", "Chỉ lấy ý a), HS tự vẽ. Lời giải: $Bx\\perp AB$ ⇒ $\\widehat{ABD}=90^\\circ$; $Cy\\perp AC$ ⇒ $\\widehat{ACD}=90^\\circ$; tứ giác $ABDC$ có hai góc đối $\\widehat{ABD}+\\widehat{ACD}=180^\\circ$ ⇒ nội tiếp ⇒ bốn điểm cùng thuộc một đường tròn."),
]

P = r'''Bạn viết CHỮ cho một phiếu Hình học lớp 9 (lớp HỌC SINH YẾU, SGK Kết nối tri thức, Bài 29 Tứ giác nội tiếp). KHÔNG chạy lệnh, KHÔNG mở file. Thầy dặn: "trình bày GỌN như tài liệu Chủ đề 8" — ít chữ, không lan man, không lời dẫn thừa.

## Luật phiếu (bắt buộc)
- Bài NB: câu ôn kiến thức, tự đủ, ngắn. Kiểu "tn" = trắc nghiệm: "statement" là câu hỏi (KHÔNG ghi A, B, C, D hay phương án vào statement), "options" đúng 4 chuỗi ngắn (không ghi "A." đầu), ĐÚNG MỘT phương án đúng, "answer" = chữ cái; khi khung không bắt giữ thứ tự gốc thì tự xếp sao cho đáp án các câu rải đều A/B/C/D. Kiểu "ds" = Đúng/Sai: "statement" = "[NB] Xét tính Đúng/Sai của khẳng định sau:", "dung_sai" = [khẳng định], "answer" = "Đúng" hoặc "Sai", "options" = [].
- Bài TH/VD (kiểu "tl"): CHỈ CÓ ĐỀ. Một yêu cầu, không chia ý a) b), không gợi ý, không nhắc "hình vẽ"/"Hình N"/"hình bên" (HS tự vẽ vào vở). Ghi đủ giả thiết. KHÔNG mở đầu bằng "Cho hình" (dùng "Cho tứ giác…", "Cho tam giác…", "Từ một điểm…"). "options"=[], "dung_sai"=[], "answer"="".
- "statement" mở đầu bằng thẻ mức: "[NB] ", "[TH] ", "[VD] ". KHÔNG viết [[nguon:…]] (script tự gắn).
- "solution" của Bài: lời giải đầy đủ in ở Sổ tay GV, nhịp đi thi: căn cứ trước, kết quả sau, mỗi bước một dòng nối [[br]], căn cứ ngắn trong ngoặc, dòng cuối "Vậy …". Câu trắc nghiệm: 1–3 dòng, cuối "Vậy chọn X." Câu Đúng/Sai: cuối "Vậy khẳng định \textbf{Đúng}." (hoặc Sai). Không có ô [[fill:…]] trong Bài.
- Ví dụ ("vd"): "de" = đề ví dụ (KHÔNG có chữ "Ví dụ N.", không nguồn, có ghi "như Hình N" đúng số khung cho). "solution" = lời giải MẪU ĐIỀN KHUYẾT: chỉ in KHUNG câu ("Xét …", "Theo …", "ta có", "nên", "Vậy", dấu "=", tên điểm trong đề); KHOÉT bằng [[fill:đáp án]]: căn cứ / tên tính chất ([[fill:tứ giác nội tiếp]], [[fill:kề bù]], [[fill:tổng ba góc của tam giác]]…), tên góc/tam giác cần chọn ($[[fill:\widehat{BCD}]]$, $[[fill:\triangle AXD]]$), số trung gian, kết luận "Vậy …" khoét hết giá trị. Mỗi dòng ≥ 2 ô (dòng "Xét …:" mở đầu được 1 ô). Dòng có ≥ 3 ô liền nhau thì tách 2 dòng. Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét. Ô trong công thức đặt TRONG $…$: $\widehat{BCD} = [[fill:110^\circ]]$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án không chứa "]" hay "|". Không bắt đầu bằng [[br]], không ghi chữ "Lời giải".
- Chỉ dùng kiến thức: định nghĩa tứ giác nội tiếp, tổng hai góc đối bằng $180^\circ$, góc ngoài của tứ giác nội tiếp bằng góc trong ở đỉnh đối diện (luôn kèm lí do kề bù khi dùng trong lời giải), dấu hiệu "tứ giác có tổng hai góc đối bằng $180^\circ$ thì nội tiếp", tổng ba góc tam giác, hai góc kề bù, đối đỉnh, hai góc trong cùng phía, tính chất hình thang cân, tiếp tuyến vuông góc bán kính, tâm đường tròn ngoại tiếp tam giác vuông. KHÔNG dùng "góc ngoài của tam giác bằng tổng hai góc trong không kề", không dùng số đo cung, không dùng góc có đỉnh ngoài đường tròn.
- Văn phong: không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", "Suy ra", "suy ra"; dùng "$\Rightarrow$" hoặc "nên". Không dấu ⇔, không ";" nối bước. LaTeX: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\perp$, $\parallel$, $2{,}5$. Escape \% \& \#. JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).
- Đáp số trong khung đã được kiểm; GIỮ ĐÚNG. Tự tính lại, nếu thấy sai thì ghi vào "ghi_chu" chứ không tự đổi.

## Thẻ lý thuyết + phương pháp (mảng "the", đúng 4 thẻ, theo thứ tự)
1. title "1. Tứ giác nội tiếp — tổng hai góc đối": \nhanly{Định nghĩa.} (SGK: tứ giác có bốn đỉnh nằm trên một đường tròn …) [[br]] \nhanly{Định lí.} Trong một tứ giác nội tiếp, tổng số đo hai góc đối nhau bằng $180^\circ$: $\widehat{A}+\widehat{C}=180^\circ$, $\widehat{B}+\widehat{D}=180^\circ$. [[br]] \nhanly{Nhận xét.} Góc ngoài tại một đỉnh bằng góc trong ở đỉnh đối diện: $\widehat{DCx}=\widehat{BAD}$ ($Cx$ là tia đối của tia $CB$), vì cùng bù với $\widehat{BCD}$. [[br]] dòng cuối "\textit{(SGK Toán 9 tập hai, Bài 29, tr.80--81)}". Hình đi kèm có tia $Cx$ (script vẽ).
2. title "2. Nhận biết tứ giác nội tiếp": \nhanly{Dấu hiệu.} Tứ giác có tổng hai góc đối bằng $180^\circ$ thì nội tiếp được đường tròn. [[br]] \nhanly{Đặc biệt.} Tứ giác $ABCD$ có $\widehat{BAD}=\widehat{BCD}=90^\circ$ thì nội tiếp đường tròn đường kính $BD$. [[br]] dòng cuối "\textit{(Công nhận, không chứng minh)}".
3. title "DẠNG 1. Tính số đo góc": "\nhanly{Phương pháp giải.}" rồi 2–3 gạch đầu dòng ($\bullet$\; …) THẬT NGẮN: lấy $180^\circ$ trừ góc đối; góc ngoài bằng góc trong đối diện; hai cạnh đối kéo dài cắt nhau thì xét thêm tổng ba góc của tam giác tạo thành, đặt ẩn $x$ nếu cần.
4. title "DẠNG 2. Nhận biết tứ giác nội tiếp": "\nhanly{Phương pháp giải.}" rồi 2 gạch đầu dòng ngắn: chỉ ra hai góc ĐỐI nhau (không phải hai góc kề) có tổng $180^\circ$; hay gặp: hai góc đối cùng bằng $90^\circ$ (đường cao, tiếp tuyến, đường vuông góc).
Mỗi thẻ ≤ 5 dòng in.

## Các mục (KHUNG đã chốt — label, mức, kiểu, đề gốc, yêu cầu)
{KHUNG}

## Phần chữ khác
- "dich": một câu "\textbf{Đích của buổi học:} Bài 12 — …" (tính các góc tứ giác nội tiếp khi hai cặp cạnh đối kéo dài cắt nhau).
- "gv": ghi chú GV ngắn (2–3 câu mỗi chặng, có số phút): "concept" (≈7 phút; nói rõ dấu hiệu ở thẻ 2 ngoài SGK KNTT, công nhận), "practice1" (≈23 phút, Bài 1–9 trắc nghiệm, chữa miệng; Bài 9 ôn tiếp tuyến cho Bài 11), "practice2" (Ví dụ 1 mẫu cho Bài 10, Ví dụ 2 mẫu cho Bài 11, Ví dụ 3 mẫu cho Bài 12; HS tự vẽ hình vào vở, tự làm, không gợi ý), "reflection" (sơ đồ tư duy 2 phút; BTVN Bài 13–18 phiếu riêng khoảng 40 phút; Bài 17, 18 HS tự vẽ hình).

## Đầu ra JSON
{"the":[{"title":"…","text":"…"}×4], "dich":"…",
 "bai":[{"label":"Bài 1.","statement":"…","options":[…],"answer":"…","dung_sai":[],"solution":"…"}, … đủ Bài 1 → Bài 18 (trừ Ví dụ)],
 "vi_du":[{"label":"Ví dụ 1","de":"…","solution":"…"}, … Ví dụ 1–3],
 "gv":{"concept":"…","practice1":"…","practice2":"…","reflection":"…"},
 "ghi_chu":"số ô từng ví dụ; nghi ngờ nếu có"}
'''


def main():
    SCHEMA.write_text(json.dumps({
        "type": "object", "required": ["the", "dich", "bai", "vi_du", "gv", "ghi_chu"],
        "properties": {
            "the": {"type": "array", "items": {"type": "object", "required": ["title", "text"],
                                                "properties": {"title": {"type": "string"}, "text": {"type": "string"}}}},
            "dich": {"type": "string"},
            "bai": {"type": "array", "items": {"type": "object",
                                                "required": ["label", "statement", "options", "answer", "dung_sai", "solution"],
                                                "properties": {"label": {"type": "string"}, "statement": {"type": "string"},
                                                               "options": {"type": "array", "items": {"type": "string"}},
                                                               "answer": {"type": "string"},
                                                               "dung_sai": {"type": "array", "items": {"type": "string"}},
                                                               "solution": {"type": "string"}}}},
            "vi_du": {"type": "array", "items": {"type": "object", "required": ["label", "de", "solution"],
                                                  "properties": {"label": {"type": "string"}, "de": {"type": "string"},
                                                                 "solution": {"type": "string"}}}},
            "gv": {"type": "object", "required": ["concept", "practice1", "practice2", "reflection"],
                   "properties": {k: {"type": "string"} for k in ("concept", "practice1", "practice2", "reflection")}},
            "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1), encoding="utf-8")
    khoi = []
    for lab, muc, kieu, ma, yc in KHUNG:
        goc = f"Đề gốc ({ma}): {de(ma)}" if ma else "Đề gốc: (tự soạn)"
        khoi.append(f"### {lab} — mức {muc}, kiểu {kieu}\n{goc}\nYêu cầu: {yc}\n")
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "1200s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P.replace("{KHUNG}", "\n".join(khoi))}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Đã ghi việc", ID, len(viec["prompt"]), "ký tự")


if __name__ == "__main__":
    main()
