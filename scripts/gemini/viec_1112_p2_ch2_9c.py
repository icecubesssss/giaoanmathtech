#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 2 ch.II Đại số 9C (bất đẳng thức, luật 30/11) — 11/12/2026.

Năm việc (đề nguyên văn + đáp số đúng do Claude kiểm SymPy, nhúng sẵn vào prompt):
  p2ch2-1112-nb1 : câu NB trên lớp (Bài 1–19) → LaTeX hoá đề, lời giải ngắn.
  p2ch2-1112-nb2 : câu NB BTVN (Bài 30–44).
  p2ch2-1112-th  : bài TH, VD trên lớp (Bài 20–29) → LaTeX hoá đề + lời giải đầy đủ.
  p2ch2-1112-bt  : bài TH, VD BTVN (Bài 45–52).
  p2ch2-1112-vd  : 5 ví dụ điền khuyết + mở màn (KTBC) + 3 thẻ lý thuyết (LT1–LT3).

  .venv/bin/python scripts/gemini/viec_1112_p2_ch2_9c.py
  python3 scripts/gemini/tho.py --tien-to p2ch2-1112- --song-song 5
scripts/dung_phieu_2_ch2_9c.py đọc lại storage/gemini/xong/<id>.json.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import dung_phieu_2_ch2_9c as P  # noqa: E402

SCHEMA = "scripts/gemini/schema/p2-ch1-9c.json"   # cùng khuôn {sua:[{label,statement,options,answer,phan_tich,solution}], ghi_chu}

CHUNG = r'''
## Quy ước chung (bắt buộc)
- KHÔNG chạy lệnh, KHÔNG mở file. Trả về đúng JSON theo schema (gạch chéo ngược nhân đôi trong chuỗi JSON).
- LaTeX: mọi số, chữ biến, biểu thức đặt trong $…$. Dấu $\le$, $\ge$, $<$, $>$; luỹ thừa $x^2$, $23^{50}$; căn $\sqrt{11}$; phân số $\dfrac{1}{2}$; số thập phân dùng dấu phẩy $4{,}2$; số có hàng nghìn $2\,023$; $\pi$. Dấu trừ là "-" trong $…$. Kí tự %, & và # phải viết \%, \& và \#.
- Các dòng nối bằng [[br]]. Không văn nói, không chữ IN HOA để nhấn, không ";" nối hai bước. Mỗi phép biến đổi một dòng.
- CẤM dùng: dấu ⇔ hoặc \Leftrightarrow, chữ "tương đương", "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy". Sách giáo viên không dùng khái niệm "bất đẳng thức tương đương".
- Nối hai bước dùng các khuôn: "Vì … nên …", "Nhân hai vế của bất đẳng thức … với số dương $3$ ta được …", "Nhân hai vế của bất đẳng thức … với số âm $-4$ thì bất đẳng thức đổi chiều, ta được …", "Cộng $4$ vào hai vế của bất đẳng thức … ta được …", "Theo tính chất bắc cầu, …", "Xét hiệu …".
- Chứng minh $A\ge B$ bằng xét hiệu: "Xét hiệu $A-B=\ldots$" → biến đổi từng dòng ra bình phương hoặc tổng các bình phương (hoặc tích có dấu biết trước) → "Vì $(x-y)^2\ge 0$ với mọi $x$, $y$ nên $A-B\ge 0$." → "Vậy $A\ge B$." KHÔNG biến đổi từ điều phải chứng minh ngược về hệ thức đúng.
- Lời giải trình bày như bài thi được trọn điểm: có căn cứ trước kết quả sau, kết luận "Vậy …" đúng MỘT lần ở cuối (bài nhiều ý: mỗi ý một câu "Vậy …").
- Đáp số ĐÚNG đã cho sẵn ở từng bài (Claude đã kiểm bằng SymPy). Lời giải phải ra đúng đáp số đó; tự tính lại từng phép tính, thấy lệch thì ghi vào "ghi_chu", KHÔNG tự đổi đáp số.
'''

DE_NGUYEN_VAN = r'''
## "statement" = đề NGUYÊN VĂN
- Giữ nguyên từng chữ, từng số của đề gốc; chỉ được: (1) đưa số và biểu thức vào $…$ theo quy ước; (2) xuống dòng các ý a), b) bằng [[br]]; (3) bỏ chữ "Câu 1.", "Bài 13.", "Câu 3." ở đầu đề.
- KHÔNG thêm thẻ [NB]/[TH]/[VD] (trừ khi bài nói rõ), KHÔNG thêm [[nguon:…]], KHÔNG thêm lời dẫn, gợi ý, ô trống.
'''


def khoi_bai(so_list, them=None):
    them = them or {}
    out = []
    for so, muc, tier, dang, ma, ht, the, dap in P.BAI:
        if so not in so_list:
            continue
        _, raw = P.nguon_raw(ma)
        out.append(f"### Bài {so}. (mức {muc}, hình thức {ht}, số ý {the})\nĐề gốc:\n{raw}\nĐáp số đúng: {dap}\n"
                   + (f"Lưu ý riêng: {them[so]}\n" if so in them else ""))
    return "\n".join(out)


NB_LUU_Y = {
    3: "Phương án gốc có dấu \" ;\" cuối: bỏ dấu đó trong options.",
    5: "Ba ý: 'a) [NB] …', 'b) [NB] …', 'c) [NB] …' trên ba dòng, giữ câu dẫn của đề.",
    6: "Bốn ý a)–d), mỗi ý có thẻ [NB] sau chữ ý, giữ câu dẫn.",
    7: "Trả lời ngắn: nêu hai cặp ví dụ và câu giải thích ngắn thế nào là hai bất đẳng thức cùng chiều.",
    9: "Hai ý a) [NB], b) [NB]. a) $(a+c)-(b+c)=a-b$, vì $a>b$ nên hiệu dương. b) $a+c>b+c$.",
    10: "Hai ý a) [NB], b) [NB].",
    11: "Hình thức tn_goc: statement chỉ là câu hỏi \"Trong các suy luận sau, suy luận nào đúng?\"; options 4 phương án nguyên văn (bỏ chữ \"A.\"…), answer \"B\".",
    13: "Hình thức tn_goc, answer \"B\". Lời giải nêu vì sao B sai (nhân với số âm thì đổi chiều).",
    14: "Hai ý a) [NB], b) [NB]. Giữ dấu ? như đề, viết mỗi ý một dòng: 'a) [NB] $4>1$, $4+15$ ? $1+15$'. Không dùng ô trống.",
    15: "Một ý. Viết $23^{50}$.",
    16: "Bốn ý a)–d) có thẻ [NB], giữ dấu ? như đề (ví dụ 'a) [NB] $3>2$, $3\\cdot 17$ ? $2\\cdot 17$'). Lời giải mỗi ý: nhân hai vế với số dương thì giữ chiều / số âm thì đổi chiều, rồi dấu điền.",
    17: "Ba ý a)–c) có thẻ [NB]; giữ câu dẫn. Phân số $\\dfrac12$, $-\\dfrac32x$, $-\\dfrac23$.",
    19: "Một ý, giữ nguyên câu \"Khẳng định sau đây đúng hay sai? Vì sao?\" rồi khẳng định. Lời giải: vì $x^2\\ge 0$ với mọi $x$, nhân hai vế với số âm $-3$ thì đổi chiều, được $-3x^2\\le 0$. Vậy khẳng định đúng.",
    1: "Hình thức tn_goc, answer \"C\".",
    2: "Hình thức tn_goc, answer \"D\".",
    30: "Hình thức tn_goc, answer \"C\". Bỏ dấu \".:\" thừa cuối câu hỏi, chỉ giữ \":\". Bỏ dấu \" .\" thừa ở phương án D.",
    32: "Bốn ý 1)–4) (giữ đánh số 1), 2)…), mỗi ý có thẻ [NB] sau số ý, giữ câu dẫn.",
    33: "Như Bài 32.",
    34: "Một ý: trả lời hai bất đẳng thức (hiện tại và sau ba năm). Lời giải: Toàn lớn tuổi hơn Na nên $b>a$; cộng $3$ vào hai vế được $b+3>a+3$.",
    35: "Hai ý a) [NB], b) [NB].",
    37: "Hình thức tn_goc, answer \"C\".",
    44: "Hình thức tn_goc, answer \"A\". Lời giải: vì $a>0$ nên $a^2>0$, vì $b<0$ nên $b^2>0$, cộng lại $a^2+b^2>0$.",
    39: "Viết $2\\,023+(-2^{29})>2\\,022+(-2^{29})$.",
}


def nb_viec_luu_y(so, luu_y):
    global NB_LUU_Y
    cu, NB_LUU_Y = NB_LUU_Y, luu_y
    try:
        return nb_viec(so)
    finally:
        NB_LUU_Y = cu


def nb_viec(so):
    return (r'''Bạn viết câu Nhận biết (NB) cho phiếu Toán 9 lớp học sinh yếu, buổi "Bất đẳng thức và tính chất". Câu NB ôn khái niệm bất đẳng thức, tính chất bắc cầu, liên hệ giữa thứ tự với phép cộng và phép nhân, lấy NGUYÊN VĂN từ SGK, đề thi, tài liệu.

## Yêu cầu mỗi câu
- "label": "Bài N."
- "statement": đề nguyên văn theo mục dưới. Câu NHIỀU ý: mỗi ý viết "a) [NB] …", "b) [NB] …" (có thẻ [NB] sau chữ ý), các ý nối [[br]]. Câu MỘT ý: không có thẻ, không có "a)".
- Hình thức "tn_goc" (trắc nghiệm có sẵn phương án): "statement" chỉ là phần câu hỏi (bỏ các dòng A. B. C. D.), "options" là 4 phương án nguyên văn (bỏ chữ "A." ở đầu, đưa biểu thức vào $…$, bỏ dấu chấm cuối), "answer" là chữ cái đúng. Lời giải 1–3 dòng kết thúc "Vậy chọn X.".
- Hình thức "tl" (trả lời ngắn): KHÔNG có options; "answer" là đáp số ngắn.
- "solution": 1–4 dòng, căn cứ (tính chất) trước, kết quả sau; câu nhiều ý ghi "a) …[[br]]b) …"; câu tự luận kết thúc bằng câu "Vậy …".
''' + DE_NGUYEN_VAN + CHUNG + "\n## Các câu\n" + khoi_bai(so, NB_LUU_Y) + r'''
## Đầu ra JSON
{"sua": [{"label": "Bài 1.", "statement": "...", "options": ["...","...","...","..."], "answer": "C", "solution": "..."}, ... đủ ''' + str(len(so)) + r''' câu theo thứ tự], "ghi_chu": "tự kiểm đáp số từng câu; nghi ngờ nếu có"}''')


LG_MAU = r'''
## Khuôn lời giải (bắt buộc, mỗi dòng một ý, nối [[br]])
(a) So sánh / chứng minh bằng tính chất — ví dụ "Cho $a<b$. Chứng minh $3-2a>3-2b$":
Vì $a<b$ nên nhân hai vế với số âm $-2$ thì bất đẳng thức đổi chiều, ta được $-2a>-2b$.[[br]]
Cộng $3$ vào hai vế của bất đẳng thức $-2a>-2b$ ta được $3-2a>3-2b$.[[br]]
Vậy $3-2a>3-2b$.

(b) Chứng minh bằng xét hiệu — ví dụ "Chứng minh $x^2+1\ge 2x$ với mọi $x$":
Xét hiệu $x^2+1-2x=x^2-2x+1$[[br]]
$=(x-1)^2$.[[br]]
Vì $(x-1)^2\ge 0$ với mọi $x$ nên $x^2+1-2x\ge 0$.[[br]]
Vậy $x^2+1\ge 2x$ với mọi $x$.

- Đề có điều kiện (ví dụ $a\le 1$): xét hiệu, rút gọn ra biểu thức có dấu suy được từ điều kiện, nêu rõ "Vì $a\le 1$ nên $1-a\ge 0$".
- Bài "so sánh" kết luận "Vậy $… > …$."; bài "chứng minh"/"chứng tỏ" kết luận "Vậy $…$ (điều phải chứng minh)." hoặc "Vậy $…$.".
'''

TH_LUU_Y = {
    20: "Dùng khuôn (a): nhân hai vế với số dương $3$ rồi cộng $4$.",
    21: "Đề không có dấu chấm cuối: giữ nguyên. Khuôn (a): nhân với số âm $-4$ đổi chiều, rồi cộng $3$.",
    22: "Khuôn (a).",
    23: "Cộng $a+7$ vào hai vế của $a\\ge 2b$. Đề không có dấu chấm cuối: giữ nguyên.",
    24: "Cộng $5$ vào hai vế của $m>n$ được $m+5>n+5$; vì $5>4$ nên $n+5>n+4$; theo tính chất bắc cầu $m+5>n+4$. Giữ chữ \"thoả mãn\", \"Chứng tỏ\".",
    25: "Khuôn (b) dạng hiệu: $(a+c)-(b+d)=(a-b)+(c-d)$; vì $a>b$ nên $a-b>0$, vì $c>d$ nên $c-d>0$; tổng hai số dương là số dương.",
    26: "Đề có hai dòng: \"Cho $a\\le 1$. Chứng minh:\" rồi bất đẳng thức — viết liền một dòng. Khuôn (b) có điều kiện: $(a-1)^2-(a^2-1)=a^2-2a+1-a^2+1=2-2a=2(1-a)$; vì $a\\le 1$ nên $1-a\\ge 0$.",
    27: "Nhân các vế của $4{,}2<a<4{,}3$ với số dương $3$ được $12{,}6<3a<12{,}9$, cộng $1{,}2$ vào các vế được $13{,}8<3a+1{,}2<14{,}1$.",
    28: "Khuôn (b): $x^2+y^2-2xy=(x-y)^2$.",
    29: "Khuôn (b): $x^2+y^2+z^2+3-2(x+y+z)=(x^2-2x+1)+(y^2-2y+1)+(z^2-2z+1)=(x-1)^2+(y-1)^2+(z-1)^2$, mỗi bước một dòng.",
    45: "Khuôn (a): nhân với số dương $3$ rồi cộng $-2$.",
    46: "Sửa \"a > b ,\" thành \"$a>b$,\" (lỗi gõ). Đề không có dấu chấm cuối: giữ nguyên. Khuôn (a).",
    47: "Khuôn (a): nhân với $3$ rồi cộng $2\\,024$ — trong đề giữ $2024$ như đề gốc (không tách nghìn) cho khớp nguyên văn.",
    48: "Cộng $2-b$ vào hai vế của $-2+a\\ge -3+b$ được $a-b\\ge -1$; nhân hai vế với số âm $-1$ thì đổi chiều được $b-a\\le 1$.",
    49: "Hai ý: 'a) [TH] $a^2\\ge 2a$;' và 'b) [TH] $(a+1)^2\\ge 4a+1$.' (có thẻ [TH] sau chữ ý). Mỗi ý xét hiệu, ra $a(a-2)$; vì $a\\ge 2$ nên $a>0$ và $a-2\\ge 0$, tích $a(a-2)\\ge 0$. Mỗi ý một câu \"Vậy\".",
    50: "Gọi chiều rộng là $x$ (cm), $x>5$; chiều dài $2x$ (cm); chu vi $2(x+2x)=6x$ (cm). Nhân hai vế của $x>5$ với số dương $6$ được $6x>30$. Vậy bạn Mai nói đúng.",
    51: "Khuôn (b), nhân 2 cho khỏi phân số: \"Xét hiệu $a^2+b^2-ab$. Ta có $2(a^2+b^2-ab)=2a^2+2b^2-2ab=(a^2-2ab+b^2)+a^2+b^2=(a-b)^2+a^2+b^2$.\" Vì $(a-b)^2\\ge 0$, $a^2\\ge 0$, $b^2\\ge 0$ nên $2(a^2+b^2-ab)\\ge 0$, chia hai vế cho số dương $2$ được $a^2+b^2-ab\\ge 0$. Vậy $a^2+b^2\\ge ab$.",
    52: "Khuôn (b): $2a^2+b^2+c^2-2a(b+c)=2a^2+b^2+c^2-2ab-2ac=(a^2-2ab+b^2)+(a^2-2ac+c^2)=(a-b)^2+(a-c)^2$.",
}


def lg_viec(so_list, mo):
    return (mo + DE_NGUYEN_VAN + LG_MAU + CHUNG + "\n## Các bài\n" + khoi_bai(so_list, TH_LUU_Y) + r'''
## Đầu ra JSON
{"sua": [{"label": "Bài 20.", "statement": "...", "solution": "..."}, ...], "ghi_chu": "tự kiểm đáp số từng bài; nghi ngờ nếu có"}''')


MO_TH = r'''Bạn viết LỜI GIẢI cho các bài Thông hiểu (TH) và Vận dụng (VD) trên lớp của phiếu Toán 9 lớp học sinh yếu, buổi "Bất đẳng thức và tính chất; chứng minh bất đẳng thức". Lời giải in ở Sổ tay giáo viên, học sinh chép theo khi chữa bài nên phải trình bày như bài thi được trọn điểm. Mỗi bài trả về đề đã LaTeX hoá ("statement") và lời giải ("solution"); bài không có ô điền, không gợi ý.
'''
MO_BT = r'''Bạn viết LỜI GIẢI cho bài tập về nhà (TH, VD) của phiếu Toán 9 lớp học sinh yếu, buổi "Bất đẳng thức và tính chất; chứng minh bất đẳng thức". Lời giải in ở Sổ tay giáo viên, trình bày như bài thi được trọn điểm. Mỗi bài trả về đề đã LaTeX hoá ("statement") và lời giải ("solution"); không có ô điền, không gợi ý.
'''

VD_LUU_Y = {
    "Ví dụ 1": "Ví dụ cho dạng so sánh bằng tính chất. phan_tich 3 dòng: \"Từ $a>b$, nhân hai vế với [[fill:2]] được …\", \"Vế phải $2b-3$ khác $2b+1$ ở chỗ nào? [[fill:…]]\", \"Nối hai bất đẳng thức bằng tính chất [[fill:bắc cầu]]\". solution: $2a>2b$ → $2a+1>2b+1$ → vì $1>-3$ nên cộng $2b$ được $2b+1>2b-3$ → bắc cầu → \"Vậy bất đẳng thức đúng.\" (khoét các vế, chiều dấu và chữ \"đúng\").",
    "Ví dụ 2": "Ví dụ cho dạng chứng minh bằng tính chất. phan_tich 2–3 dòng: \"Vế trái $a+b$ và vế phải $2a=a+a$ giống nhau ở số hạng [[fill:a]]\", \"Cộng [[fill:a]] vào hai vế của $a<b$\". solution: cộng $a$ vào hai vế của $a<b$ được $a+a<b+a$ hay $2a<a+b$ → \"Vậy $a+b>2a$.\" (khoét).",
    "Ví dụ 3": "Ví dụ cho dạng xét hiệu có điều kiện. phan_tich: \"Xét hiệu [[fill:(a+1)^2-(2a+2)]]\" (đặt ô trong $…$), \"Khai triển rồi rút gọn được [[fill:a^2-1]]\", \"Dấu của hiệu suy ra từ điều kiện [[fill:a^2\\le 1]]\". solution khuôn (b) có điều kiện; khoét các bước rút gọn, chiều dấu, kết luận.",
    "Ví dụ 4": "Ví dụ cho dạng VD ghép nhóm thành tổng hai bình phương. phan_tich: \"Nhóm các hạng tử chứa $x$: $x^2-2x+$[[fill:1]]\", \"Nhóm các hạng tử chứa $y$: $y^2-4y+$[[fill:4]]\", \"Vì $1+4=$[[fill:5]] nên vừa đủ hằng số\". solution: viết $x^2-2x+y^2-4y+5=(x^2-2x+1)+(y^2-4y+4)=(x-1)^2+(y-2)^2$; vì $(x-1)^2\\ge 0$, $(y-2)^2\\ge 0$ nên tổng $\\ge 0$; Vậy … (khoét).",
    "Ví dụ 5": "Ví dụ cho dạng VD xét hiệu nhân 2. phan_tich: \"Xét hiệu [[fill:…]]\", \"Nhân hiệu với [[fill:2]] để mỗi tích $xy$, $yz$, $zx$ thành $2xy$, $2yz$, $2zx$\", \"Ghép thành ba bình phương [[fill:(x-y)^2]], …\". solution: $2(x^2+y^2+z^2-xy-yz-zx)=(x^2-2xy+y^2)+(y^2-2yz+z^2)+(z^2-2zx+x^2)=(x-y)^2+(y-z)^2+(z-x)^2\\ge 0$ → chia hai vế cho số dương $2$ → Vậy … (khoét).",
}

KHAM_PHA = "So sánh:\na) 3 1/7 và 3,14;\nb) 4 và √17."


def vd_viec():
    vd = []
    for ten, truoc, ma, dap in P.VIDU:
        _, raw = P.nguon_raw(ma)
        vd.append(f"### {ten}\nĐề gốc:\n{raw}\nĐáp số đúng: {dap}\nLưu ý riêng: {VD_LUU_Y[ten]}\n")
    return (r'''Bạn viết VÍ DỤ MẪU điền khuyết, phần mở màn và ba thẻ lý thuyết cho phiếu Toán 9 lớp học sinh yếu, buổi "Bất đẳng thức và tính chất; chứng minh bất đẳng thức". Ví dụ là nơi DUY NHẤT có giàn giáo: giáo viên làm cùng lớp, học sinh điền ô.

## Phần 1 — năm ví dụ (label "Ví dụ 1" … "Ví dụ 5")
- "statement": đề nguyên văn (quy ước dưới).
- "phan_tich": 2–3 dòng câu hỏi dẫn, nối [[br]], mỗi dòng có ít nhất một ô.
- "solution": lời giải mẫu như đi thi theo khuôn (a) hoặc (b) dưới đây, các dòng nối [[br]], KHÔNG viết chữ "Lời giải" ở đầu.
- Ô điền: [[fill:đáp án]]. In sẵn CHỈ khung câu ("Vì … nên", "Nhân hai vế của … với", "Cộng … vào hai vế", "Xét hiệu", "Vì … $\ge 0$ với mọi … nên", "Vậy"). KHOÉT: biểu thức sau khi biến đổi, chiều dấu, số nhân/cộng, bình phương ghép được, kết luận.
- Tổng số ô trong phan_tich + solution: mỗi ví dụ từ 6 đến 10. Mỗi dòng lời giải có ít nhất 1 ô. Câu "Vậy …" có ô.
- Ô trong công thức đặt TRONG $…$: $2a+1>[[fill:2b+1]]$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án trong ô không chứa "]", "|".
- Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại.

## Phần 2 — label "KTBC": mở màn đầu buổi (học sinh trả lời miệng)
- "statement": đề nguyên văn dưới đây (hỗn số viết $3\dfrac{1}{7}$, căn $\sqrt{17}$), các ý a), b) xuống dòng bằng [[br]], không thẻ, không ô.
- "solution": a) $3\dfrac17=3+\dfrac17$, $\dfrac17=0{,}142\ldots>0{,}14$ nên $3\dfrac17>3{,}14$. b) $4=\sqrt{16}$, vì $16<17$ nên $\sqrt{16}<\sqrt{17}$, tức $4<\sqrt{17}$. Mỗi ý một câu "Vậy …".
Đề gốc (SGK Toán 9 tập một, Cánh Diều, Chương II §1, Ví dụ 1):
''' + KHAM_PHA + r'''

## Phần 3 — ba thẻ lý thuyết (chỉ "solution" = nội dung thẻ, các dòng nối [[br]], mỗi dòng mở bằng tên in nghiêng \textit{…}; viết như SGK Cánh Diều / Chân trời sáng tạo 9, ngắn gọn)
- label "LT1" (thẻ "Bất đẳng thức"): \textit{Khái niệm.} Ta gọi hệ thức dạng $a>b$ (hay $a<b$, $a\ge b$, $a\le b$) là bất đẳng thức; $a$ là vế trái, $b$ là vế phải · \textit{Đọc.} $a\ge b$: $a$ lớn hơn hoặc bằng $b$ (a không nhỏ hơn b); $a\le b$: $a$ nhỏ hơn hoặc bằng $b$ (a không lớn hơn b); "ít nhất", "tối thiểu" ứng với $\ge$; "không vượt quá", "tối đa" ứng với $\le$; $x$ không âm: $x\ge 0$; $x$ không dương: $x\le 0$ · \textit{Cùng chiều.} Hai bất đẳng thức $a>b$ và $c>d$ (hay $a<b$ và $c<d$) gọi là hai bất đẳng thức cùng chiều · \textit{So sánh bằng hiệu.} $a>b$ khi $a-b>0$; $a<b$ khi $a-b<0$ · \textit{Bình phương.} $x^2\ge 0$ với mọi số thực $x$. Cuối thẻ ghi \textit{(SGK Toán 9 tập một, Cánh Diều; Chân trời sáng tạo)}.
- label "LT2" (thẻ "Tính chất của bất đẳng thức"): \textit{Bắc cầu.} Nếu $a>b$ và $b>c$ thì $a>c$ · \textit{Cộng.} Nếu $a>b$ thì $a+c>b+c$ với mọi số $c$ (cộng cùng một số vào hai vế thì được bất đẳng thức cùng chiều) · \textit{Nhân với số dương.} Nếu $a>b$ và $c>0$ thì $ac>bc$ (giữ nguyên chiều) · \textit{Nhân với số âm.} Nếu $a>b$ và $c<0$ thì $ac<bc$ (đổi chiều) · một dòng ghi chú: các tính chất trên vẫn đúng với $<$, $\ge$, $\le$; chia hai vế cho $c\ne 0$ chính là nhân với $\dfrac1c$.
- label "LT3" (thẻ "Chứng minh bất đẳng thức bằng cách xét hiệu"): \textit{Cách làm.} Muốn chứng minh $A\ge B$: xét hiệu $A-B$, biến đổi hiệu về bình phương, tổng các bình phương hoặc biểu thức có dấu biết trước, chỉ ra $A-B\ge 0$, kết luận $A\ge B$ · \textit{Nhớ.} $(a+b)^2=a^2+2ab+b^2$; $(a-b)^2=a^2-2ab+b^2$; $(x-y)^2\ge 0$; tổng các số không âm là số không âm. Không viết dấu ⇔.
''' + DE_NGUYEN_VAN + LG_MAU + CHUNG + "\n## Các ví dụ\n" + "\n".join(vd) + r'''
## Đầu ra JSON
{"sua": [{"label": "Ví dụ 1", "statement": "...", "phan_tich": "...", "solution": "..."}, ... "Ví dụ 5", {"label": "KTBC", "statement": "...", "solution": "..."}, {"label": "LT1", "solution": "..."}, {"label": "LT2", "solution": "..."}, {"label": "LT3", "solution": "..."}], "ghi_chu": "số ô từng ví dụ; nghi ngờ nếu có"}''')


# 12/12 khung lượt 3: ba câu NB thay (Bài 10, 36, 40 theo số dòng script) — việc nhỏ p2ch2-1112-sua1.
SUA1_SO = [10, 36, 40]
SUA1_LUU_Y = {
    10: "Ba ý: câu dẫn nguyên văn rồi 'a) [NB] $3<4$ và $11<23$.', 'b) [NB] $\\sqrt{50}>7$ và $6>\\sqrt{34}$.', "
        "'c) [NB] $\\sqrt{17}>\\sqrt{13}$ và $\\sqrt{82}<\\sqrt{97}$.' trên ba dòng. Lời giải mỗi ý chỉ nhìn dấu của hai bất đẳng "
        "thức (cùng dấu $<$ hoặc cùng dấu $>$ thì cùng chiều), KHÔNG tính căn. Mỗi ý một câu \"Vậy …\".",
    36: "Một ý. Lời giải: vì $y<3{,}4$ nên $3{,}4>y$; theo tính chất bắc cầu, $x>3{,}4$ và $3{,}4>y$ nên $x>y$. Vậy $x>y$.",
    40: "Một ý, giữ câu dẫn \"Không thực hiện phép tính, hãy so sánh:\" rồi $-3+2^{50}$ và $-2+2^{50}$. Lời giải: vì $-3<-2$ nên "
        "cộng $2^{50}$ vào hai vế ta được $-3+2^{50}<-2+2^{50}$. Vậy …",
}


def main():
    hd = REPO / "storage/gemini/hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    nb_lop = [b[0] for b in P.BAI if b[1] == "NB" and b[2] == "onclass"]
    nb_nha = [b[0] for b in P.BAI if b[1] == "NB" and b[2] == "btvn"]
    th_so = [b[0] for b in P.BAI if b[2] == "onclass" and b[1] != "NB"]
    bt_so = [b[0] for b in P.BAI if b[2] == "btvn" and b[1] != "NB"]
    viec = [(f"{P.TIEN_TO}nb1", nb_viec(nb_lop)), (f"{P.TIEN_TO}nb2", nb_viec(nb_nha)),
            (f"{P.TIEN_TO}th", lg_viec(th_so, MO_TH)), (f"{P.TIEN_TO}bt", lg_viec(bt_so, MO_BT)),
            (f"{P.TIEN_TO}vd", vd_viec())]
    if "--sua" in sys.argv:
        viec = [(f"{P.TIEN_TO}sua1", nb_viec_luu_y(SUA1_SO, SUA1_LUU_Y))]
    chon = [a for a in sys.argv[1:] if not a.startswith("-")]
    for id_, prompt in viec:
        if chon and id_.rsplit("-", 1)[-1] not in chon:
            continue
        v = {"id": id_, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "1200s", "schema": SCHEMA,
             "prompt": prompt}
        (hd / f"{id_}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(prompt), "ký tự")


if __name__ == "__main__":
    main()
