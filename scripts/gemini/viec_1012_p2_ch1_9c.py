#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 2 ch.I Đại số 9C (lập hệ trực tiếp, luật 30/11) — 10/12/2026.

Bốn việc (đề nguyên văn + đáp số đúng do Claude tính SymPy, nhúng sẵn vào prompt):
  dung-1012-p2-ch1-9c-nb : câu NB (lớp Bài 1–12, BTVN Bài 25–29) → LaTeX hoá đề, phương án trắc nghiệm, lời giải ngắn.
  dung-1012-p2-ch1-9c-th : bài TH/VD trên lớp (Bài 13–24) → LaTeX hoá đề + lời giải đầy đủ.
  dung-1012-p2-ch1-9c-bt : bài TH/VD BTVN (Bài 30–41) + 2 bài mở rộng (42, 43) → như trên.
  dung-1012-p2-ch1-9c-vd : 4 ví dụ điền khuyết + Khám phá (KTBC) + thẻ công thức thường dùng.

  .venv/bin/python scripts/gemini/viec_1012_p2_ch1_9c.py
  python3 scripts/gemini/tho.py --mot dung-1012-p2-ch1-9c-nb   (… -th, -bt, -vd)
scripts/dung_phieu_2_ch1_9c.py đọc lại storage/gemini/xong/<id>.json.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import dung_phieu_2_ch1_9c as P  # noqa: E402

SCHEMA = "scripts/gemini/schema/p2-ch1-9c.json"

CHUNG = r'''
## Quy ước chung (bắt buộc)
- KHÔNG chạy lệnh, KHÔNG mở file. Trả về đúng JSON theo schema (gạch chéo ngược nhân đôi trong chuỗi JSON).
- LaTeX: mọi số, ẩn, biểu thức đặt trong $…$. Số có hàng nghìn viết $13\,500$, $10\,000\,000$; số thập phân dùng dấu phẩy $10{,}5$, $1{,}5$; phần trăm $15\%$ (luôn có gạch chéo trước %, kể cả ngoài $…$: "15\%"); phân số $\dfrac{2}{15}$; hệ phương trình $\begin{cases}x+y=25\\8x+6y=180\end{cases}$; tập số tự nhiên $\mathbb N$, $\mathbb N^*$. Kí tự & và # phải viết \& và \#.
- Các dòng nối bằng [[br]]. KHÔNG dùng dấu ⇔ (học sinh không dùng). Không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", "Ta thấy rằng", không ";" nối hai bước. Mỗi phép biến đổi một dòng.
- Lời giải trình bày như bài thi được trọn điểm: có căn cứ trước kết quả sau, đủ đơn vị ở mọi số đo, kết luận "Vậy …" đúng MỘT lần ở cuối.
- Đáp số ĐÚNG đã cho sẵn ở từng bài (Claude đã tính bằng SymPy). Lời giải phải ra đúng đáp số đó; tự tính lại từng phép tính, thấy lệch thì ghi vào "ghi_chu", KHÔNG tự đổi đáp số.
'''

DE_NGUYEN_VAN = r'''
## "statement" = đề NGUYÊN VĂN
- Giữ nguyên từng chữ, từng số của đề gốc; chỉ được: (1) đưa số và biểu thức vào $…$ theo quy ước; (2) xuống dòng các ý a), b) bằng [[br]]; (3) bỏ câu mở đầu kiểu "Giải bài toán sau bằng cách lập hệ phương trình:" / "Giải toán bằng cách lập phương trình hoặc hệ phương trình" và bỏ "(2,0 điểm)." (phiếu đã có tiêu đề chung); (4) sửa đúng các lỗi in được nêu ở bài đó.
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


# ---------------- Việc NB ----------------
NB_LUU_Y = {
    1: "Trắc nghiệm. statement giữ nguyên lời đề, kết thúc bằng dấu hai chấm hoặc câu hỏi \"Nghiệm của hệ là\". "
       "4 phương án là 4 cặp số $(x;y)$; nhiễu: đổi dấu một thành phần, đảo thứ tự $x$, $y$.",
    2: "Trắc nghiệm, như Bài 1 (phương án là cặp phân số).",
    3: "Hai ý a), b); viết 'a) [NB] $\\begin{cases}…\\end{cases}$' và 'b) [NB] …' trên hai dòng.",
    4: "Ba ý: a) [NB] Tìm số $x$ khi biết $12\\%$ của $x$ là $500$. b) [NB] (câu ti vi) c) [NB] (câu điện thoại). Bỏ chữ "
       "\"Thực hành 2\", \"Vận dụng 2\". Lời giải: a) và c) cho kết quả phân số đúng rồi ghi giá trị làm tròn như đáp số.",
    5: "Hai ý a) [NB], b) [NB]. Lời giải đổi $3\\,500\\,000$ đồng $=3{,}5$ triệu đồng trước.",
    6: "Trắc nghiệm một ý (bỏ chữ \"a)\" của đề). 4 phương án là số tiền: đúng $10\\,600\\,000$ đồng; nhiễu: chỉ tiền lãi "
       "$600\\,000$ đồng; $10\\,060\\,000$ đồng; $16\\,000\\,000$ đồng.",
    7: "Một ý, trả lời ngắn.",
    8: "Trắc nghiệm HAI phương án đúng như đề: options = [\"$2\\cdot 5+6$ (cm)\", \"$2\\cdot(5+6)$ (cm)\"], answer \"B\". "
       "statement là câu hỏi, không chép lại hai phương án.",
    9: "Hai ý: a) [NB] tính độ dài đoạn đường; b) [NB] tính vận tốc khi chạy hết trong $5$ phút. Giữ nguyên lời gốc, chỉ "
       "tách câu thành hai ý.",
    10: "Hai ý a) [NB] $15$ phút; b) [NB] $20$ phút (giữ câu dẫn của đề).",
    11: "Một ý (bỏ chữ \"a)\" của đề), trả lời ngắn. Giữ tên giống nho như đề (NH01-48, NH01-152).",
    12: "Trắc nghiệm: 4 phương án $35\\%$ (đúng), $3{,}5\\%$, $65\\%$, $25{,}9\\%$. statement giữ nguyên lời đề, kể cả "
        "\"(theo https://vi.wikipedia.org/wiki/)\" viết như chữ thường.",
    25: "Hai ý: a) [NB] Tính $40\\%$ của $\\dfrac{20}{9}$. b) [NB] Tìm một số, biết $30\\%$ của nó bằng $90$.",
    26: "Hai ý a) [NB] (quãng đường), b) [NB] (tổng diện tích), câu dẫn \"Viết biểu thức biểu thị:\".",
    27: "Hai ý a) [NB] $20$ kg; b) [NB] $55$ kg (giữ câu dẫn).",
    28: "Một ý (bỏ chữ \"a)\" của đề), trả lời ngắn.",
    29: "Hai ý a) [NB], b) [NB]. Số $5{,}6$.",
}


# 10/12 Thầy bắt lỗi mức: cắt ý sai mức ở Bài 5, 9, 26 (viết lại một ý) + 3 câu NB thay thế (44, 45, 46).
NB2_SO = [5, 9, 26, 44, 45, 46]
NB2_LUU_Y = {
    5: "Một ý (đề chỉ còn ý a — bỏ chữ \"a)\"), trả lời ngắn. Lời giải đổi $3\\,500\\,000$ đồng $=3{,}5$ triệu đồng trước.",
    9: "Một ý (chỉ hỏi độ dài đoạn đường), không thẻ, không \"a)\". Lời giải đổi $8$ phút ra giờ rồi dùng $s=v\\cdot t$.",
    26: "Một ý: statement \"Viết biểu thức biểu thị quãng đường ô tô đi được trong thời gian $x$ (h), nếu vận tốc là $60$ "
        "km/h.\" (bỏ \"a)\" và gạch đầu dòng). Lời giải dùng $s=v\\cdot t$.",
    44: "Hình thức tn_goc: statement \"Giá trị $25\\%$ của $80$ là:\", options là 4 phương án nguyên văn $250$, $25$, $200$, $20$ "
        "(đúng thứ tự (A)–(D), bỏ chữ \"(A)\"…), answer \"D\". Lời giải một dòng tính $80\\cdot 25\\%$ rồi \"Vậy chọn D.\"",
    45: "Một ý (đề chỉ giữ ý b — bỏ chữ \"b)\"), trả lời ngắn. Lời giải: phần doanh thu vượt mức $159-150=9$ (tỉ đồng), "
        "tỉ số phần trăm so với mục tiêu $\\dfrac{9}{150}\\cdot 100\\%=6\\%$, rồi \"Vậy …\".",
    46: "Một ý (bỏ chữ \"a)\"): giữ nguyên lời đề, kết thúc \"…với số lượng $1$ bộ.\". Lời giải: số tiền phải trả khi mua "
        "$1$ bộ là $x-30\\%x=0{,}7x$ (đồng), rồi \"Vậy …\".",
}


def nb_viec(so=None, luu_y=None):
    so = so or [b[0] for b in P.BAI if b[1] == "NB" and b[0] < 44]
    luu_y = luu_y or NB_LUU_Y
    return (r'''Bạn viết câu Nhận biết (NB) cho phiếu Toán 9 lớp học sinh yếu, buổi "Giải bài toán bằng cách lập hệ phương trình". Câu NB ôn công thức dùng trong bài lời văn (MTCT giải hệ, phần trăm, lãi suất, chuyển động, đổi phút ra giờ, viết biểu thức), lấy NGUYÊN VĂN từ SGK.

## Yêu cầu mỗi câu
- "label": "Bài N."
- "statement": đề nguyên văn theo mục dưới. Câu NHIỀU ý: mỗi ý viết "a) [NB] …", "b) [NB] …" (có thẻ [NB] sau chữ ý), các ý nối [[br]]. Câu MỘT ý: không có thẻ, không có "a)".
- Hình thức "tn" (trắc nghiệm): thêm "options" (chuỗi ngắn, không ghi "A." ở đầu) và "answer" (chữ cái A/B/C/D). ĐÚNG MỘT phương án đúng, nhiễu là lỗi học sinh hay mắc, không trùng nhau. Phương án đúng không dồn một chữ cái giữa các câu. statement KHÔNG chép phương án.
- Hình thức "tl" (trả lời ngắn): KHÔNG có options; "answer" là đáp số ngắn.
- "solution": 1–4 dòng, căn cứ (công thức) trước, kết quả sau; câu nhiều ý ghi "a) …[[br]]b) …"; trắc nghiệm kết thúc "Vậy chọn X." (X = answer); câu tự luận kết thúc bằng câu "Vậy …".
- Lời giải câu MTCT: "Dùng máy tính cầm tay, chọn chương trình giải hệ hai phương trình bậc nhất hai ẩn, nhập các hệ số …, máy cho kết quả …".
''' + DE_NGUYEN_VAN + CHUNG + "\n## Các câu\n" + khoi_bai(so, luu_y) + r'''
## Đầu ra JSON
{"sua": [{"label": "Bài 1.", "statement": "...", "options": ["...","...","...","..."], "answer": "C", "solution": "..."}, ... đủ ''' + str(len(so)) + r''' câu theo thứ tự], "ghi_chu": "tự kiểm đáp số từng câu; nghi ngờ nếu có"}''')


# ---------------- Việc lời giải TH/VD ----------------
LG_MAU = r'''
## Khuôn lời giải bài lập hệ (bắt buộc, mỗi dòng một ý, nối [[br]])
Gọi số bông hoa hồng là $x$ (bông), số bông hoa cúc là $y$ (bông). Điều kiện: $x, y\in\mathbb N^*$, $x<25$, $y<25$.[[br]]
Vì người đó mua $25$ bông hoa nên ta có phương trình $x+y=25$. $\quad(1)$[[br]]
Vì tổng số tiền là $180$ nghìn đồng nên ta có phương trình $8x+6y=180$. $\quad(2)$[[br]]
Từ $(1)$ và $(2)$ ta có hệ phương trình $\begin{cases}x+y=25\\8x+6y=180\end{cases}$.[[br]]
Từ $(1)$ ta có $y=25-x$. Thế vào $(2)$ ta được $8x+6(25-x)=180$[[br]]
$2x+150=180$[[br]]
$x=15$.[[br]]
Thay $x=15$ vào $y=25-x$ ta được $y=10$.[[br]]
Giá trị $x=15$, $y=10$ thỏa mãn điều kiện.[[br]]
Vậy người đó mua $15$ bông hoa hồng và $10$ bông hoa cúc.

- Điều kiện của ẩn đúng bản chất: số người, số xe, số vé, số sách $\in\mathbb N^*$ (kèm chặn trên khi có tổng); tiền, khối lượng, vận tốc, độ dài $>0$ (kèm chặn trên khi có tổng); chữ số: $0<a\le 9$, $0<b\le 9$, $a, b\in\mathbb N$.
- Giải hệ bằng phương pháp thế hoặc cộng đại số (chọn cách gọn), viết ĐỦ từng phép biến đổi, không viết "giải hệ ta được" suông. Hệ số thập phân thì nhân hai vế với $10$ hoặc $100$ trước, ghi rõ.
- Bài phần trăm: viết rõ đại lượng sau khi giảm/tăng, ví dụ "Giá ba lô sau khi giảm $20\%$ là $x-20\%x=0{,}8x$ (nghìn đồng)." trước khi lập phương trình.
- Bài trắc nghiệm có sẵn phương án (hình thức tn_goc): "statement" chỉ gồm phần câu hỏi (bỏ các dòng A. B. C. D.), "options" là 4 phương án nguyên văn (bỏ chữ "A." ở đầu, đưa vào $…$), "answer" là chữ cái đúng; lời giải lập luận ngắn rồi "Vậy chọn X.".
'''

TH_LUU_Y = {
    13: "Giải bằng hai ẩn là chữ số hàng chục $a$ và chữ số hàng đơn vị $b$; số ban đầu $\\overline{ab}=10a+b$, số mới $\\overline{ba}=10b+a$.",
    18: "Lời giải dùng $6\\%=0{,}06$, $8\\%=0{,}08$.",
    19: "Số khẩu trang tổ I may được thực tế là $x+12\\%x=1{,}12x$ (chiếc). Kết luận theo câu hỏi: số khẩu trang mỗi tổ "
        "phải may theo kế hoạch trong một ngày. Đề không có dấu chấm hỏi ở cuối: giữ nguyên dấu chấm.",
    20: "Hình thức tn_goc.",
    21: "Viết đơn vị \"m\" ngoài $…$ như đề: $300$ m, $110$ m.",
    22: "Đáp án Sở: hệ $x+y=885$, $0{,}8x+0{,}75y=682$.",
    23: "Tổng vốn và lãi sau một năm của khoản thứ nhất là $x+5\\%x=1{,}05x$ (triệu đồng).",
    24: "Đề viết giá vé \"100.000 đồng\", \"47.750.000 đồng\" — trong statement giữ chữ số nhưng viết theo quy ước $100\\,000$, "
        "$47\\,750\\,000$. Lời giải có thể đổi đơn vị nghìn đồng cho gọn, ghi rõ.",
}
BT_LUU_Y = {
    33: "Lỗi in: thiếu dấu cách sau \"khác nhau.\" — sửa thành \"khác nhau. Một\". Câu hỏi chỉ hỏi giá vé trẻ em; kết luận nêu giá vé trẻ em.",
    34: "Lỗi in: \"5%năm\", \"6%năm\" — sửa thành $5\\%$/năm, $6\\%$/năm.",
    35: "Tổng tiền phải trả của ấm là $x+10\\%x=1{,}1x$ (triệu đồng). Kết luận ghi cả đổi ra nghìn đồng.",
    37: "Hình thức tn_goc. Lập hệ $x+y=140$, $10\\%x+35\\%y=30\\%\\cdot140$.",
    38: "Hai ẩn là vận tốc xe khách $x$ và xe tải $y$ (km/h); sau $2$ giờ hai xe gặp nhau nên $2x+2y=200$. Kết luận nêu "
        "quãng đường mỗi xe đi được.",
    39: "Gọi năng suất lúa giống mới, giống cũ trên 1 ha là $x$, $y$ (tấn). Kết luận năng suất lúa giống mới.",
    40: "Lỗi in: không có. Giá sau giảm của ti vi là $x-30\\%x=0{,}7x$ (triệu đồng).",
    42: "Bài mở rộng (liên môn Hoá). Theo khuôn SGK: \"Gọi $x$, $y$ lần lượt là hệ số của NO và O$_2$ thỏa mãn cân bằng phương "
        "trình hoá học $x\\text{NO}+y\\text{O}_2\\to\\text{NO}_2$.\" → cân bằng số nguyên tử N, số nguyên tử O ở hai vế → hệ → "
        "giải → đưa hệ số vào phương trình → hệ số phải là số nguyên nên nhân hai vế với $2$. Viết công thức hoá học bằng "
        "$\\text{NO}_2$, $\\text{O}_2$ trong $…$. Không có điều kiện ẩn kiểu $\\mathbb N^*$.",
    43: "Bài mở rộng (liên môn Hoá), hai ý a) [VD], b) [VD] (statement có thẻ [VD] sau chữ ý). Cân bằng số nguyên tử Fe, Cl ở hai "
        "vế, lập hệ, giải. Viết $2\\text{Fe}+y\\text{Cl}_2\\to x\\text{FeCl}_3$.",
}


TH2_SO = [19, 47]   # 10/12: Bài 19 thay câu, Bài 47 BTVN thêm
TH2_LUU_Y = {19: TH_LUU_Y[19],
             47: "Bỏ dòng dẫn \"Giải bài toán bằng cách lập phương trình hoặc hệ phương trình\". Giải bằng HAI ẩn: chiều dài $x$ (m), "
                 "chiều rộng $y$ (m), điều kiện $x>3$, $y>0$. Phương trình (1): $x-y=3$. Diện tích mới $(x+2)(y+3)$ (m$^2$), "
                 "diện tích tăng $100$ m$^2$ nên $(x+2)(y+3)-xy=100$, thu gọn từng bước thành $3x+2y=94$ (2). Giải hệ."}


def lg_viec(so_list, them, mo):
    return (mo + DE_NGUYEN_VAN + LG_MAU + CHUNG + "\n## Các bài\n" + khoi_bai(so_list, them) + r'''
## Đầu ra JSON
{"sua": [{"label": "Bài 13.", "statement": "...", "solution": "..."}, ... (bài tn_goc thêm "options", "answer")], "ghi_chu": "tự kiểm đáp số từng bài; nghi ngờ nếu có"}''')


MO_TH = r'''Bạn viết LỜI GIẢI cho các bài Thông hiểu (TH) và Vận dụng (VD) trên lớp của phiếu Toán 9 lớp học sinh yếu, buổi "Giải bài toán bằng cách lập hệ phương trình". Lời giải in ở Sổ tay giáo viên, học sinh chép theo khi chữa bài nên phải trình bày như bài thi được trọn điểm. Mỗi bài trả về đề đã LaTeX hoá ("statement") và lời giải ("solution"); bài không có ô điền, không gợi ý.
'''
MO_BT = r'''Bạn viết LỜI GIẢI cho bài tập về nhà (TH, VD) và hai bài mở rộng (cân bằng phương trình hoá học) của phiếu Toán 9 lớp học sinh yếu, buổi "Giải bài toán bằng cách lập hệ phương trình". Lời giải in ở Sổ tay giáo viên, trình bày như bài thi được trọn điểm. Mỗi bài trả về đề đã LaTeX hoá ("statement") và lời giải ("solution"); không có ô điền, không gợi ý.
'''

# ---------------- Việc ví dụ + Khám phá + lý thuyết ----------------
KHAM_PHA = ("Hai lớp 9A và 9B có tổng số 82 học sinh. Trong dịp tết trồng cây năm 2022, mỗi học sinh lớp 9A trồng được "
            "3 cây; mỗi học sinh lớp 9B trồng được 4 cây nên cả hai lớp trồng được tổng số 288 cây.\nGọi x, y lần lượt là "
            "số học sinh lớp 9A và lớp 9B (x ∈ ℕ*, y ∈ ℕ*).\na) Từ dữ liệu đã cho, lập hai phương trình bậc nhất hai ẩn "
            "biểu thị số học sinh của hai lớp và số cây trồng.\nb) Giải hệ hai phương trình bậc nhất hai ẩn và cho biết "
            "mỗi lớp có bao nhiêu học sinh.")


def vd_viec():
    vd = []
    for ten, truoc, ma, dap in P.VIDU:
        _, raw = P.nguon_raw(ma)
        vd.append(f"### {ten} (làm mẫu cho Bài {truoc} trở đi)\nĐề gốc:\n{raw}\nĐáp số đúng: {dap}\n")
    return (r'''Bạn viết VÍ DỤ MẪU điền khuyết và hai khối lý thuyết cho phiếu Toán 9 lớp học sinh yếu, buổi "Giải bài toán bằng cách lập hệ phương trình". Ví dụ là nơi DUY NHẤT có giàn giáo: giáo viên làm cùng lớp, học sinh điền ô.

## Phần 1 — bốn ví dụ (label "Ví dụ 1" … "Ví dụ 4")
- "statement": đề nguyên văn (quy ước dưới).
- "phan_tich": 3 dòng câu hỏi dẫn, nối [[br]], mỗi dòng có ô: "Đề hỏi gì? [[fill:…]]" · "Chọn hai ẩn: gọi … là $x$ (…), … là $y$ (…)" có ô ở đơn vị hoặc điều kiện · "Hai câu nào cho hai phương trình? [[fill:…]] và [[fill:…]]". Ví dụ 4 (hoá học): "Đề hỏi gì?", "Chọn hai ẩn", "Cân bằng số nguyên tử của những nguyên tố nào? [[fill:P]] và [[fill:O]]".
- "solution": lời giải mẫu như đi thi theo ĐÚNG khuôn lời giải bài lập hệ (chọn ẩn + điều kiện → hai câu "Vì … nên ta có phương trình …" → hệ → giải từng bước → đối chiếu điều kiện → "Vậy …"), các dòng nối [[br]], KHÔNG viết chữ "Lời giải" ở đầu.
- Ô điền: [[fill:đáp án]]. In sẵn CHỈ khung câu ("Gọi … là", "Điều kiện:", "Vì … nên ta có phương trình", "Từ (1) và (2) ta có hệ", "Thế vào", "thỏa mãn điều kiện", "Vậy"). KHOÉT: điều kiện của ẩn, biểu thức đại lượng (ví dụ $0{,}8x$), vế phải/vế trái của mỗi phương trình, kết quả trung gian khi giải, giá trị $x$, $y$, kết luận "Vậy" (khoét các số).
- Tổng số ô trong phan_tich + solution: Ví dụ 1 từ 10 đến 14, Ví dụ 2 từ 12 đến 16, Ví dụ 3 từ 12 đến 16, Ví dụ 4 từ 8 đến 12. Mỗi dòng lời giải có ít nhất 1 ô, dòng có 3 ô trở lên thì tách hai dòng. Câu "Vậy …" có ô.
- Ô trong công thức đặt TRONG $…$: $x+y=[[fill:400]]$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án trong ô không chứa "]", "|" và không chứa \begin{cases}.
- Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại.
- Ví dụ 4 bám đúng cách giải SGK: "Gọi $x$, $y$ lần lượt là hệ số của P và O$_2$ thỏa mãn cân bằng phương trình hoá học $x\text{P}+y\text{O}_2\to\text{P}_2\text{O}_5$. Cân bằng số nguyên tử P, số nguyên tử O ở hai vế, ta được hệ $\begin{cases}x=2\\2y=5\end{cases}$ … ta được $x=2$, $y=\dfrac52$ … $2\text{P}+\dfrac52\text{O}_2\to\text{P}_2\text{O}_5$ … Do các hệ số của phương trình hoá học phải là số nguyên nên nhân hai vế với $2$, ta được $4\text{P}+5\text{O}_2\to 2\text{P}_2\text{O}_5$." (khoét số).

## Phần 2 — label "KTBC": Khám phá đầu buổi (học sinh trả lời miệng)
- "statement": đề nguyên văn dưới đây, các ý a), b) xuống dòng bằng [[br]], không có thẻ mức, không ô.
- "solution": lời giải ngắn: a) hai phương trình $x+y=82$, $3x+4y=288$; b) giải hệ (thế hoặc cộng, mỗi bước một dòng) được $x=40$, $y=42$; "Vậy lớp 9A có $40$ học sinh, lớp 9B có $42$ học sinh."
Đề gốc (SGK Toán 9 tập một, Chân trời sáng tạo, tr.~19, Khám phá 3):
''' + KHAM_PHA + r'''

## Phần 3 — label "LT2": thẻ lý thuyết "Các công thức thường dùng" (chỉ "solution" = nội dung thẻ)
Các dòng nối [[br]], mỗi dòng mở bằng tên in nghiêng \textit{…}. Chỉ ghi các công thức dùng trong buổi này, phát biểu như SGK lớp 6–8:
\textit{Phần trăm.} $a\%$ của $b$ là $b\cdot\dfrac{a}{100}$; biết $a\%$ của một số là $c$ thì số đó là $c:\dfrac{a}{100}$ · \textit{Giảm giá, tăng giá.} giá sau khi giảm $a\%$ là giá gốc $\cdot(100\%-a\%)$; vượt mức (tăng) $a\%$ là $\cdot(100\%+a\%)$ · \textit{Lãi suất.} tiền lãi một năm $=$ tiền gửi $\cdot$ lãi suất; cả vốn lẫn lãi $=$ tiền gửi $\cdot(100\%+\text{lãi suất})$ · \textit{Đơn giá.} thành tiền $=$ đơn giá $\times$ số lượng · \textit{Cấu tạo số.} $\overline{ab}=10a+b$ ($0<a\le9$, $0\le b\le9$) · \textit{Chuyển động.} $s=v\cdot t$; đổi phút ra giờ: $1$ phút $=\dfrac1{60}$ giờ · \textit{Hình chữ nhật.} chu vi $P=2(a+b)$. Cuối thẻ ghi \textit{(Toán 6, Toán 7, Toán 8)}.
''' + DE_NGUYEN_VAN + CHUNG + "\n## Các ví dụ\n" + "\n".join(vd) + r'''
## Đầu ra JSON
{"sua": [{"label": "Ví dụ 1", "statement": "...", "phan_tich": "...", "solution": "..."}, ... "Ví dụ 4", {"label": "KTBC", "statement": "...", "solution": "..."}, {"label": "LT2", "solution": "..."}], "ghi_chu": "số ô từng ví dụ; nghi ngờ nếu có"}''')


def main():
    hd = REPO / "storage/gemini/hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    th_so = [b[0] for b in P.BAI if b[2] == "onclass" and b[1] != "NB"]
    bt_so = [b[0] for b in P.BAI if b[2] in ("btvn", "extend") and b[1] != "NB"]
    if "--th2" in sys.argv:  # 10/12: chỉ việc thay Bài 19 + thêm Bài 47
        viec = (("dung-1012-p2-ch1-9c-th2", lg_viec(TH2_SO, TH2_LUU_Y, MO_TH)),)
    elif "--nb2" in sys.argv:  # 10/12: chỉ việc sửa mức NB, không ghi lại 4 việc đã xong
        viec = (("dung-1012-p2-ch1-9c-nb2", nb_viec(NB2_SO, NB2_LUU_Y)),)
    else:
      viec = (("dung-1012-p2-ch1-9c-nb", nb_viec()),
            ("dung-1012-p2-ch1-9c-th", lg_viec(th_so, TH_LUU_Y, MO_TH)),
            ("dung-1012-p2-ch1-9c-bt", lg_viec(bt_so, BT_LUU_Y, MO_BT)),
            ("dung-1012-p2-ch1-9c-vd", vd_viec()))
    for id_, prompt in viec:
        v = {"id": id_, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "1200s", "schema": SCHEMA,
             "prompt": prompt}
        (hd / f"{id_}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(prompt), "ký tự")


if __name__ == "__main__":
    main()
