#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 3 ch.II Đại số 9C (bất phương trình bậc nhất một ẩn) theo luật 30/11 (11/12/2026).

Đề, đáp số do Claude chốt (scripts/dung_phieu_3_ch2_9c.py, kiểm SymPy bằng --kiem). Việc:
  p3ch2-1112-nb    : lời giải 31 câu NB (21 lớp + 10 BTVN).
  p3ch2-1112-th    : lời giải 15 bài TH (8 lớp + 7 BTVN) + Ví dụ 1, Ví dụ 2 điền khuyết.
  p3ch2-1112-vd    : lời giải 4 bài VD (2 lớp + 2 BTVN) + Ví dụ 3 điền khuyết.
  p3ch2-1112-sua   : (12/12 khung lượt 3) lời giải 4 câu NB thay.
  p3ch2-1112-khung : kiểm tra bài cũ, nhắc lại kiến thức, thẻ "Giải bài toán bằng cách lập BPT", mẹo, sơ đồ tư duy.

  .venv/bin/python scripts/gemini/viec_1112_p3_ch2_9c.py [id…]
  python3 scripts/gemini/tho.py --tien-to p3ch2-1112- --song-song 4
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import dung_phieu_3_ch2_9c as D  # noqa: E402

CHUNG = r'''Quy ước chung (BẮT BUỘC):
- KHÔNG chạy lệnh, KHÔNG mở file. Mọi dữ liệu đã có trong đề việc.
- JSON hợp lệ: gạch chéo ngược LaTeX nhân đôi trong chuỗi JSON ("\\dfrac"). Các dòng nối bằng [[br]] (không xuống dòng thật).
- Toán trong $...$. Phân số dùng \dfrac. Số có từ 4 chữ số viết $1\,500$. Phần trăm viết \% (ví dụ $4{,}5\%$). Số thập phân dùng dấu phẩy $0{,}35$. Dấu lớn hơn hoặc bằng: \ge, nhỏ hơn hoặc bằng: \le.
- KHÔNG dùng dấu ⇔, \Leftrightarrow, \iff, \implies, KHÔNG dùng chữ "tương đương". Bất phương trình biến đổi mỗi bước MỘT DÒNG, dòng sau không có mũi tên ở đầu (chỉ xuống dòng).
- Nhân hoặc chia hai vế với số âm thì ghi rõ trên dòng đó: "Chia hai vế cho $-3<0$, đổi chiều bất phương trình:" rồi dòng sau là kết quả. Nhân, chia với số dương: "Nhân hai vế với $15>0$:" (giữ nguyên chiều).
- Kết luận bài giải bất phương trình: "Vậy nghiệm của bất phương trình là $x>2$." (đúng mẫu câu này).
- Không văn nói, không chữ IN HOA để nhấn, KHÔNG dùng các chữ "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", không ";" nối bước, không lời bình ("dễ thấy", "rõ ràng", "ta thấy ngay"). Không dòng nháp, không tự sửa giữa chừng.
- Không dùng kiến thức ngoài chương: KHÔNG biểu diễn tập nghiệm trên trục số, KHÔNG viết tập nghiệm dạng $\{x \mid …\}$ hay khoảng $(2;+\infty)$. Chỉ dùng quy tắc chuyển vế và quy tắc nhân (SGK Toán 9, Bài 6).
- Đáp số ĐÃ ĐƯỢC KIỂM, bắt buộc ra đúng đáp số đã cho. Tự tính lại từng bước; thấy mâu thuẫn thì ghi vào "ghi_chu", không tự đổi đáp số.'''

NHIP_GIAI = r'''Nhịp lời giải bài GIẢI bất phương trình (HS chép theo, như barem đề thi):
- Có mẫu số: dòng đầu "Nhân hai vế với $30>0$ (mẫu số chung), ta được:" rồi dòng sau là bất phương trình đã khử mẫu (giữ ngoặc), dòng sau bỏ ngoặc.
- Mỗi phép biến đổi một dòng: bỏ ngoặc; chuyển vế (hạng tử chứa $x$ sang một vế, số sang vế kia); thu gọn; chia hai vế cho hệ số (ghi rõ dấu của số chia và đổi chiều nếu âm).
- Dòng cuối "Vậy nghiệm của bất phương trình là …". Bài hỏi nghiệm tự nhiên/nguyên thì thêm một dòng chọn giá trị rồi "Vậy …" trả lời đúng câu hỏi.
- Tổng 4–8 dòng. Không đánh "Bước 1", không ghi chữ "Lời giải".'''

NHIP_LAP = r'''Nhịp lời giải bài toán bằng cách LẬP bất phương trình (như barem đề thi):
1. "Gọi $x$ (đơn vị) là … (điều kiện: …)." Điều kiện theo đề: số thùng, số câu, số quyển là số tự nhiên ($x\in\mathbb N$), có thể kèm cận trên ($x\le20$); số tiền thì $x>0$.
2. Đổi đơn vị nếu có (nghìn đồng ra triệu đồng, dm$^2$ ra cm$^2$, tỉ ra triệu), một dòng.
3. Biểu diễn các đại lượng theo $x$, mỗi đại lượng một dòng có đơn vị trong ngoặc.
4. Dịch lời: "ít nhất", "từ … trở lên", "không dưới" là $\ge$; "nhiều nhất", "không quá", "tối đa" là $\le$. Viết: "Vì … ít nhất $30$ điểm nên ta có bất phương trình: $…\ge30$."
5. Giải bất phương trình: mỗi phép biến đổi một dòng (như nhịp giải ở trên; chia số âm phải ghi đổi chiều).
6. Đối chiếu điều kiện: "Kết hợp điều kiện $x\in\mathbb N$, … nên …" (chọn giá trị nhỏ nhất / lớn nhất cần tìm).
7. "Vậy …" một lần ở cuối, trả lời đúng câu hỏi của đề, có đơn vị.
Tổng 8–14 dòng. Không đánh "Bước 1", không ghi chữ "Lời giải".'''

DIEN_KHUYET = r'''Ví dụ mẫu ĐIỀN KHUYẾT: là bài giải trình bày như đi thi; GV làm cùng lớp, HS điền ô. Ô điền viết [[fill:đáp án]].
- "solution" của ví dụ bắt đầu bằng "[[br]]", gồm hai đoạn:
  [[br]]{\sffamily\bfseries\color{brand}Phân tích}[[br]]\hspace*{1.4em}… (2–3 dòng câu hỏi dẫn, mỗi dòng có ô)
  [[br]]{\sffamily\bfseries\color{brand}Lời giải}[[br]]\hspace*{1.4em}…[[br]]\hspace*{1.4em}…
  (mọi dòng sau tiêu đề mở đầu bằng \hspace*{1.4em}). Lời giải theo đúng nhịp ở trên.
- In sẵn khung câu; KHOÉT ở mắt xích then chốt: hạng tử sau khi bỏ ngoặc, mẫu số chung, dấu bất phương trình sau khi đổi chiều ($[[fill:<]]$), biểu thức theo ẩn, bất phương trình lập được, giá trị trong câu "Vậy". Tổng 8–14 ô mỗi ví dụ, mỗi dòng Lời giải tối đa 2 ô.
- Ô trong công thức đặt TRONG $…$: $-3x[[fill:>]]-6$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án ô không chứa "]" hay "|". Ô ghi dấu thì viết [[fill:\ge]] hoặc [[fill:<]].'''


def khoi(ds):
    return "\n".join(f"### {x['key']}\nĐề: {x['de']}\nĐáp số đã kiểm: {x['dap']}\n" for x in ds)


def nb_viec():
    tn = [x for x in D.NB_LOP + D.NB_BTVN if x.get("options")]
    tl = [x for x in D.NB_LOP + D.NB_BTVN if not x.get("options")]
    def tn_khoi():
        out = []
        for x in tn:
            pa = "; ".join(f"{chr(65 + i)}. {o}" for i, o in enumerate(x["options"]))
            out.append(f"### {x['key']}\nĐề: {x['de']}\nPhương án: {pa}\nĐáp án: {x['answer']}\nĐáp số đã kiểm: {x['dap']}\n")
        return "\n".join(out)
    nhan = ", ".join(x["key"] for x in tn + tl)
    return r'''Bạn viết lời giải câu Nhận biết (NB) cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 6 "Bất phương trình bậc nhất một ẩn". Câu NB là câu ôn kiến thức một bước, đề lấy nguyên văn, KHÔNG được sửa đề, KHÔNG đổi phương án.

## Phần 1 — câu trắc nghiệm (phương án và đáp án đã cố định)
- "solution": 1–3 dòng nối [[br]]: căn cứ trước (thay số hoặc đối chiếu định nghĩa $ax+b<0$, $a\ne0$), kết quả sau; câu kiểm nghiệm thì nêu phép thay số của phương án đúng và vì sao các phương án kia sai (gọn một dòng). Dòng cuối "Vậy chọn X."
- "answer": chữ cái đáp án đã cho; "options": [].

## Phần 2 — câu trả lời ngắn (có thể có ý a), b), … hoặc 1), 2), …)
- "solution": mỗi ý một dòng bắt đầu bằng nhãn ý ("a) ", "1) "); câu không có ý thì 1–3 dòng. Mỗi dòng một câu căn cứ ngắn rồi kết quả, có đơn vị trong ngoặc nếu có.
- Câu kiểm tra nghiệm: "Thay $x=-1$ vào vế trái: $2\cdot(-1)-1=-3$." rồi "Vì $-3\ge-5$ là khẳng định đúng nên $x=-1$ là một nghiệm của bất phương trình."
- Câu nhận biết bất phương trình bậc nhất: mỗi ý một dòng "a) Là bất phương trình bậc nhất một ẩn ($a=5$, $b=2$)." hoặc "c) Không là bất phương trình bậc nhất một ẩn vì có $y^2$."
- Câu giải bất phương trình một hai bước: mỗi phép biến đổi một dòng, chia số âm ghi rõ đổi chiều, kết luận "Vậy nghiệm của bất phương trình là …". Câu có nhiều ý 1)…6): mỗi ý MỘT dòng dạng "1) $x-3>0$, chuyển vế: $x>3$."
- Câu phần trăm: "Giá mới sau khi giảm $25\%$ bằng $100\%-25\%=75\%$ giá cũ: $48\,000\cdot75\%=36\,000$ (đồng)."
- Câu Đúng/Sai: mỗi ý một dòng "a) Đúng: chia hai vế cho $a>0$, giữ chiều." / "b) Sai: khi $a<0$ phải đổi chiều."
- "answer": đáp án ngắn gọn; "options": [].
- "statement": luôn để chuỗi rỗng "".

''' + CHUNG + "\n\n## Câu trắc nghiệm\n" + tn_khoi() + "\n## Câu trả lời ngắn\n" + khoi(tl) + '''
## Đầu ra JSON
{"sua": [{"label": "TM1", "statement": "", "options": [], "answer": "D", "solution": "..."}, ... đủ 31 câu theo đúng nhãn ''' + nhan + r'''], "ghi_chu": "tự kiểm từng đáp án; nghi ngờ nếu có"}'''


def sua_viec():
    """12/12 khung lượt 3: lời giải 4 câu NB thay (tm="m…")."""
    moi = [x for x in D.NB_LOP + D.NB_BTVN if str(x["tm"]).startswith("m")]
    nhan = ", ".join(x["key"] for x in moi)
    return r'''Bạn viết lời giải 4 câu Nhận biết (NB) cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 6 "Bất phương trình bậc nhất một ẩn". Đề lấy nguyên văn, KHÔNG được sửa đề.

- "solution": câu không có ý thì 1–3 dòng nối [[br]]; câu có ý 1), 2), … thì mỗi ý một dòng bắt đầu bằng nhãn ý. Mỗi dòng một câu căn cứ ngắn rồi kết quả, có đơn vị trong ngoặc nếu có.
- Câu kiểm tra nghiệm: mỗi giá trị một dòng "Thay $x=1$ vào vế trái: $3\cdot1-4=-1$, vì $-1\le0$ là khẳng định đúng nên $x=1$ là nghiệm của bất phương trình." Dòng cuối "Vậy …".
- Câu viết bất đẳng thức từ câu nói: mỗi ý một dòng, nêu dấu: "2) ``Không lớn hơn'' nghĩa là nhỏ hơn hoặc bằng: $x\le y$."
- Câu giải bất phương trình: mỗi phép biến đổi một dòng, chia số dương ghi "Chia hai vế cho $3>0$:", kết luận "Vậy nghiệm của bất phương trình là $x>2$."
- Câu phần trăm: một dòng "Khối lượng bột ngọt có trong gói $20$ g bột nêm là $20\cdot60\%=12$ (g)."
- "answer": đáp án ngắn gọn; "options": []; "statement": "".

''' + CHUNG + "\n\n## Câu trả lời ngắn\n" + khoi(moi) + '''
## Đầu ra JSON
{"sua": [{"label": "...", "statement": "", "options": [], "answer": "...", "solution": "..."}, … đủ 4 câu theo đúng nhãn ''' + nhan + r'''], "ghi_chu": "tự kiểm từng đáp án; nghi ngờ nếu có"}'''


def th_viec():
    giai = D.TH_LOP[:5] + D.TH_BTVN[:5]
    lap = D.TH_LOP[5:] + D.TH_BTVN[5:]
    return r'''Bạn viết lời giải cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 6 "Bất phương trình bậc nhất một ẩn". Ba phần. Đề lấy nguyên văn đề thi, KHÔNG sửa đề.

## Phần 1 — lời giải 10 bài GIẢI bất phương trình (in ở Sổ tay GV)
''' + NHIP_GIAI + r'''
Bài có hai ý a), b): mỗi ý một đoạn, dòng đầu đoạn bắt đầu "a) ", "b) ", mỗi ý có câu "Vậy" riêng.

## Phần 2 — lời giải 5 bài LẬP bất phương trình mức thông hiểu
''' + NHIP_LAP + r'''

## Phần 3 — hai ví dụ mẫu điền khuyết
''' + DIEN_KHUYET + r'''
- Ví dụ 1 có hai ý a), b): đoạn Lời giải tách "a) " và "b) ", mỗi ý có "Vậy nghiệm của bất phương trình là …" (ô ở giá trị). Ý a) nhấn: bỏ ngoặc, $12x^2$ hai vế triệt tiêu, chia số âm đổi chiều. Ý b) nhấn: mẫu số chung $8$, nhân hai vế với $8>0$, chia cho $-7<0$ đổi chiều. Phân tích 2 dòng: "Bất phương trình có ngoặc / có mẫu: việc đầu tiên là [[fill:…]]", "Hệ số của $x$ sau khi thu gọn âm thì khi chia phải [[fill:đổi chiều]]".
- Ví dụ 2 (lập bất phương trình, ẩn $x$ đã cho trong đề, điều kiện $7<x<21$): Phân tích 3 dòng (đề hỏi gì, "không quá" là dấu [[fill:\le]], diện tích phần còn lại bằng [[fill:…]] trừ [[fill:…]]). Lời giải: diện tích khu đất, diện tích mảnh vườn, diện tích phần còn lại theo $x$, lập bất phương trình, giải, kết hợp điều kiện, "Vậy giá trị nhỏ nhất của $x$ là [[fill:13]]".

''' + CHUNG + "\n\n## Bài giải bất phương trình\n" + khoi(giai) + "\n## Bài lập bất phương trình\n" + khoi(lap) + \
        "\n## Ví dụ\n" + f"### Ví dụ 1\nĐề: {D.VIDU1['de']}\nĐáp số đã kiểm: {D.VIDU1['dap']}\n\n" \
        f"### Ví dụ 2\nĐề: {D.VIDU2['de']}\nĐáp số đã kiểm: {D.VIDU2['dap']}\n" + '''
## Đầu ra JSON
{"sua": [{"label": "TM22", "solution": "..."}, … đủ 15 bài TM22 … TM29, TM42 … TM48, {"label": "Ví dụ 1", "solution": "[[br]]{\\\\sffamily…"}, {"label": "Ví dụ 2", "solution": "..."}], "ghi_chu": "số ô từng ví dụ; nghi ngờ nếu có"}'''


def vd_viec():
    return r'''Bạn viết lời giải cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 6 "Bất phương trình bậc nhất một ẩn", phần vận dụng: giải bài toán bằng cách lập bất phương trình. Hai phần. Đề lấy nguyên văn, KHÔNG sửa đề.

## Phần 1 — lời giải 4 bài vận dụng (in ở Sổ tay GV)
''' + NHIP_LAP + r'''
- Bài hộp giấy (TM30): $x$ đã cho trong đề, không gọi ẩn lại; tính diện tích xung quanh mỗi loại hộp bằng công thức $S_{xq}=2(\text{dài}+\text{rộng})\cdot\text{cao}$, đổi $175$ dm$^2=17\,500$ cm$^2$.
- Bài điểm tiếng Anh (TM31): tổng điểm ba bài $=3\cdot6{,}7=20{,}1$; lập $\dfrac{20{,}1+x}4\ge7$; kết hợp $x$ là số nguyên từ $0$ đến $10$.

## Phần 2 — Ví dụ 3 điền khuyết
''' + DIEN_KHUYET + r'''
- Ví dụ 3: Phân tích 3 dòng (đề hỏi gì nên gọi ẩn là [[fill:…]]; lợi nhuận $=$ [[fill:doanh thu]] $-$ chi phí; "ít nhất" là dấu [[fill:\ge]]). Lời giải: gọi ẩn + điều kiện, đổi đơn vị ($350$ nghìn đồng $=[[fill:0{,}35]]$ triệu đồng, $1{,}38$ tỉ đồng $=[[fill:1\,380]]$ triệu đồng), doanh thu một tháng, lợi nhuận một tháng, lợi nhuận một năm, lập bất phương trình, giải từng dòng, kết hợp điều kiện, "Vậy …".

''' + CHUNG + "\n\n## Bài vận dụng\n" + khoi(D.VD_LOP + D.VD_BTVN) + \
        f"\n## Ví dụ\n### Ví dụ 3\nĐề: {D.VIDU3['de']}\nĐáp số đã kiểm: {D.VIDU3['dap']}\n" + '''
## Đầu ra JSON
{"sua": [{"label": "TM30", "solution": "..."}, {"label": "TM31", ...}, {"label": "TM49", ...}, {"label": "TM50", ...}, {"label": "Ví dụ 3", "solution": "[[br]]{\\\\sffamily…"}], "ghi_chu": "số ô ví dụ; nghi ngờ nếu có"}'''


def khung_viec():
    return r'''Bạn viết phần mở đầu và tổng kết cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 6 "Bất phương trình bậc nhất một ẩn" (giải bất phương trình và giải bài toán bằng cách lập bất phương trình). Thẻ lý thuyết "Bất phương trình bậc nhất một ẩn" (định nghĩa, nghiệm, quy tắc chuyển vế, quy tắc nhân) đã có, KHÔNG viết lại.

1. "opener_title": "KIỂM TRA BÀI CŨ (3--5 phút)". "opener_text": 2 câu hỏi ngắn đánh số "1)", "2)" nối bằng [[br]], ôn bất đẳng thức (Phiếu 2): (1) "Cho $a<b$. So sánh $a+5$ và $b+5$." (2) "Cho $a<b$. So sánh $-3a$ và $-3b$." Cuối thêm một dòng dẫn: hôm nay dùng hai tính chất này để giải bất phương trình.
   "opener_solution": 2 dòng đáp: 1) $a+5<b+5$ (cộng cùng một số vào hai vế, giữ chiều). 2) $-3a>-3b$ (nhân hai vế với số âm $-3$, đổi chiều).
2. "note_text": bắt đầu "\textbf{Nhắc lại kiến thức đã học.}" rồi 3 dòng, mỗi dòng mở bằng "[[br]]$\bullet$\; ": bỏ dấu ngoặc có dấu trừ đằng trước thì đổi dấu mọi hạng tử trong ngoặc; khử mẫu: nhân hai vế với mẫu số chung (BCNN của các mẫu); $a\%$ của một số $A$ là $A\cdot\dfrac{a}{100}$.
3. "theory": đúng 1 thẻ {"title": "Giải bài toán bằng cách lập bất phương trình", "text": …}: các dòng nối [[br]]: \textit{Bước 1.} Chọn ẩn và đặt điều kiện cho ẩn; biểu diễn các đại lượng chưa biết theo ẩn và các đại lượng đã biết; lập bất phương trình. \textit{Bước 2.} Giải bất phương trình. \textit{Bước 3.} Đối chiếu điều kiện của ẩn rồi trả lời. Thêm một dòng "\textit{Dịch lời sang dấu.}" : "ít nhất", "từ … trở lên", "không dưới" là $\ge$; "nhiều nhất", "tối đa", "không quá" là $\le$.
4. "tip_text": bắt đầu "\textbf{Lưu ý.}" rồi 2 dòng: (a) nhân hoặc chia hai vế với số âm thì đổi chiều: từ $-2x>4$ chia hai vế cho $-2$ được $x<-2$, không phải $x>-2$; (b) bài hỏi số câu, số thùng, số quyển thì nghiệm phải là số tự nhiên: $x\le21{,}14$ thì lấy nhiều nhất $21$, $x\ge7{,}9$ thì lấy ít nhất $8$.
5. "mindmap": {"caption": "Điền các ô trống để tự tóm tắt buổi học", "root": "Bất phương trình[[br]]bậc nhất một ẩn", "branches": 3 nhánh {"label","children":[{"label"}…]}}: nhánh "Dạng" (hai con: $ax+b<0$ với $a$ [[blank:1.2cm]]; nghiệm: thay vào được khẳng định [[blank:1.5cm]]); nhánh "Giải" (hai con: chuyển vế thì [[blank:1.8cm]] hạng tử; nhân, chia số âm thì [[blank:1.8cm]]); nhánh "Lập" (hai con: "ít nhất" là dấu [[blank:1cm]]; đối chiếu [[blank:1.8cm]] rồi trả lời). Ô trống viết [[blank:độ dài]] ĐẶT NGOÀI $…$.

''' + CHUNG + '''
## Đầu ra JSON
{"opener_title": "...", "opener_text": "...", "opener_solution": "...", "note_text": "...", "theory": [{"title": "...", "text": "..."}], "tip_text": "...", "mindmap": {"caption": "...", "root": "...", "branches": [...]}, "ghi_chu": "..."}'''


SCHEMA_SUA = {
    "type": "object", "required": ["sua", "ghi_chu"],
    "properties": {"sua": {"type": "array", "items": {
        "type": "object", "required": ["label", "solution"],
        "properties": {"label": {"type": "string"}, "statement": {"type": "string"},
                       "options": {"type": "array", "items": {"type": "string"}},
                       "answer": {"type": "string"}, "solution": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}
SCHEMA_KHUNG = {
    "type": "object",
    "required": ["opener_title", "opener_text", "opener_solution", "note_text", "theory", "tip_text", "mindmap", "ghi_chu"],
    "properties": {
        "opener_title": {"type": "string"}, "opener_text": {"type": "string"}, "opener_solution": {"type": "string"},
        "note_text": {"type": "string"},
        "theory": {"type": "array", "items": {"type": "object", "required": ["title", "text"],
                                              "properties": {"title": {"type": "string"}, "text": {"type": "string"}}}},
        "tip_text": {"type": "string"},
        "mindmap": {"type": "object", "required": ["caption", "root", "branches"], "properties": {
            "caption": {"type": "string"}, "root": {"type": "string"},
            "branches": {"type": "array", "items": {"type": "object", "required": ["label", "children"], "properties": {
                "label": {"type": "string"},
                "children": {"type": "array", "items": {"type": "object", "required": ["label"],
                                                        "properties": {"label": {"type": "string"}}}}}}}}},
        "ghi_chu": {"type": "string"}}}


def main():
    D.gan_khoa()
    sch = REPO / "scripts/gemini/schema"
    (sch / "p3-ch2-9c-sua.json").write_text(json.dumps(SCHEMA_SUA, ensure_ascii=False, indent=1), encoding="utf-8")
    (sch / "p3-ch2-9c-khung.json").write_text(json.dumps(SCHEMA_KHUNG, ensure_ascii=False, indent=1), encoding="utf-8")
    hd = REPO / "storage/gemini/hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    viec = (("nb", "p3-ch2-9c-sua.json", nb_viec()), ("th", "p3-ch2-9c-sua.json", th_viec()),
            ("vd", "p3-ch2-9c-sua.json", vd_viec()), ("khung", "p3-ch2-9c-khung.json", khung_viec()),
            ("sua", "p3-ch2-9c-sua.json", sua_viec()))
    chon = sys.argv[1:]
    for ten, schema, prompt in viec:
        id_ = D.TIEN_TO + ten
        if chon and ten not in chon and id_ not in chon:
            continue
        v = {"id": id_, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
             "schema": f"scripts/gemini/schema/{schema}", "prompt": prompt}
        (hd / f"{id_}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(prompt), "ký tự")


if __name__ == "__main__":
    main()
