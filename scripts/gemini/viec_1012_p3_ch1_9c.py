#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 3 ch.I Đại số 9C (lập hệ — làm chung, làm riêng) theo luật 30/11 (10/12/2026).

Bốn việc (đề, đáp số do Claude chốt, lấy từ scripts/dung_phieu_3_ch1_9c.py):
  p3c1-nb    : 9 câu NB — lời giải ngắn; Bài TM1, TM3 thêm 4 phương án trắc nghiệm.
  p3c1-lop   : lời giải 10 bài TH + 3 bài VD trên lớp + 2 ví dụ mẫu điền khuyết.
  p3c1-btvn  : lời giải 7 bài TH + 4 bài VD BTVN.
  p3c1-nb2   : (lượt 3, Thầy 10/12) lời giải 3 câu NB thay câu sai mức (tm="moi…").
  p3c1-nb3   : (lượt 4, Thầy 10/12) lời giải câu NB tàu lửa thay Bài 22 trồng cây (tm="moi4").
  p3c1-nb4   : (lượt 5) lời giải 2 câu NB bổ sung: trắc nghiệm phép tính phân số (moi5), xí nghiệp Quý I (moi6).
  p3c1-khung : kiểm tra bài cũ, nhắc lại kiến thức, thẻ lý thuyết, mẹo, sơ đồ tư duy.

  .venv/bin/python scripts/gemini/viec_1012_p3_ch1_9c.py
  python3 scripts/gemini/tho.py --tien-to p3c1- --song-song 4
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import dung_phieu_3_ch1_9c as D  # noqa: E402

CHUNG = r'''Quy ước chung (BẮT BUỘC):
- KHÔNG chạy lệnh, KHÔNG mở file. Mọi dữ liệu đã có trong đề việc.
- JSON hợp lệ: gạch chéo ngược LaTeX nhân đôi trong chuỗi JSON ("\\dfrac"). Các dòng nối bằng [[br]] (không xuống dòng thật).
- Toán trong $...$. Phân số dùng \dfrac. Số có từ 4 chữ số viết $1\,540$. Phần trăm viết \% (ví dụ $20\%$). Số thập phân dùng dấu phẩy $1{,}2$.
- Hệ phương trình viết $\begin{cases} x+y=28 \\ x-y=20 \end{cases}$ (trong JSON là \\begin{cases} ... \\\\ ... \\end{cases}).
- KHÔNG dùng dấu ⇔, KHÔNG dùng \Leftrightarrow, \iff, \implies. Được dùng $\Rightarrow$ hoặc chữ "nên", "suy ra".
- Không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", không ";" nối bước, không lời bình ("dễ thấy", "rõ ràng", "ta thấy ngay"). Không dòng nháp, không tự sửa giữa chừng.
- Không dùng kiến thức ngoài chương: chỉ giải hệ bằng phương pháp thế hoặc cộng đại số, đặt ẩn phụ $u=\dfrac1x$, $v=\dfrac1y$ (như SGK Toán 9 Kết nối tri thức tập một, Bài 3, Ví dụ 2).
- Đáp số ĐÃ ĐƯỢC KIỂM, bắt buộc ra đúng đáp số đã cho. Tự tính lại từng bước; thấy mâu thuẫn thì ghi vào "ghi_chu", không tự đổi đáp số.'''

NHIP = r'''Nhịp lời giải bài toán bằng cách lập hệ (như barem đề thi, HS chép theo):
1. Dòng chọn ẩn: "Gọi $x$ (đơn vị) là … và $y$ (đơn vị) là … (điều kiện: …)." Ẩn là thời gian làm riêng thì điều kiện lớn hơn thời gian làm chung (ví dụ $x>18$, $y>18$).
2. Đổi đơn vị (phút ra giờ, phần trăm ra phân số) nếu có, một dòng.
3. Mỗi phương trình một hoặc hai dòng: nêu đại lượng theo ẩn rồi "nên ta có phương trình …". Bài làm chung: "Trong $1$ ngày, đội I làm được $\dfrac1x$ (công việc), đội II làm được $\dfrac1y$ (công việc)."
4. "Ta có hệ phương trình $\begin{cases}…\end{cases}$"
5. Giải hệ: mỗi phép biến đổi một dòng, ghi rõ "Trừ từng vế hai phương trình, ta được …", "Thế … vào …, ta được …". Hệ có $\dfrac1x$, $\dfrac1y$: "Đặt $u=\dfrac1x$, $v=\dfrac1y$ ($u>0$, $v>0$), hệ trở thành $\begin{cases}…\end{cases}$", giải ra $u$, $v$, rồi "Suy ra $x=…$, $y=…$".
6. "Các giá trị $x=…$, $y=…$ thỏa mãn điều kiện."
7. "Vậy …" một lần ở cuối, trả lời đúng câu hỏi của đề, có đơn vị.
Tổng 8–14 dòng một bài. Không thụt dòng, không đánh "Bước 1", không ghi chữ "Lời giải".'''


def khoi(ds, kem_huong=True):
    out = []
    for x in ds:
        out.append(f"### {x['key']}\nĐề: {x['de']}\nĐáp số đã kiểm (cách đặt ẩn gợi ý): {x['dap']}\n")
    return "\n".join(out)


def nb_viec():
    tn = [x for x in D.NB_LOP if x.get("opt")]
    tl = [x for x in D.NB_LOP if not x.get("opt")] + D.NB_BTVN
    return r'''Bạn viết lời giải câu Nhận biết (NB) cho phiếu Đại số lớp 9 (lớp học sinh yếu). Câu NB là câu ôn kiến thức một bước, đề lấy nguyên văn SGK, KHÔNG được sửa đề.

## Phần 1 — hai câu trắc nghiệm (TM1, TM3)
- "options": đúng 4 chuỗi ngắn trong $...$ (không ghi "A." ở đầu). ĐÚNG MỘT phương án đúng. Ba nhiễu là lỗi HS yếu hay mắc: cộng tử với tử, mẫu với mẫu ($\dfrac{2}{12}$); nhân thay cộng; cộng thời gian thay cho cộng phần công việc ($\dfrac{1}{7+5}$); nhầm $x-2$ với $x+2$; quên nhân số giờ ($\dfrac1x+\dfrac1{x-2}$). Không trùng nhau, không hai phương án cùng đúng (kể cả sau khi rút gọn).
- Phương án đúng TM1 đặt ở vị trí C, TM3 ở vị trí B.
- "answer": chữ cái phương án đúng.
- "solution": 2–3 dòng, căn cứ trước, kết quả sau, dòng cuối "Vậy chọn X."
- "statement": để chuỗi rỗng "".

## Phần 2 — bảy câu trả lời ngắn (có ý a, b, c)
- "solution": mỗi ý một dòng bắt đầu "a) ", "b) ", "c) ": một câu căn cứ ngắn rồi biểu thức, có đơn vị trong ngoặc. Ví dụ: "a) Tốc độ ca nô khi xuôi dòng là $x+3$ (km/h) nên thời gian ca nô đi xuôi dòng từ A đến B là $\dfrac{20}{x+3}$ (giờ)."
- "answer": các biểu thức đáp án ngắn gọn, ví dụ "a) $\dfrac34$ giờ; b) $\dfrac56$ giờ".
- "options": [] ; "statement": "".

''' + CHUNG + "\n\n## Câu trắc nghiệm\n" + khoi(tn) + "\n## Câu trả lời ngắn\n" + khoi(tl) + '''
## Đầu ra JSON
{"sua": [{"label": "TM1", "statement": "", "options": ["...","...","...","..."], "answer": "C", "solution": "..."}, ... đủ 9 câu theo đúng nhãn TM1, TM3, TM4, TM2, TM5, TM6, TM20, TM21, TM22], "ghi_chu": "tự kiểm từng đáp án; nghi ngờ nếu có"}'''


def nb2_viec():
    moi = [x for x in D.NB_LOP + D.NB_BTVN if x["tm"] in ("moi1", "moi2", "moi3")]
    return r'''Bạn viết lời giải câu Nhận biết (NB) cho phiếu Đại số lớp 9 (lớp học sinh yếu). Câu NB là câu ôn kiến thức một bước, đề lấy nguyên văn SGK, KHÔNG được sửa đề.

Ba câu trả lời ngắn:
- "solution": 1–3 dòng nối bằng [[br]]. Câu có ý a), b) thì mỗi ý một dòng bắt đầu "a) ", "b) ". Mỗi dòng một câu căn cứ ngắn rồi kết quả, có đơn vị trong ngoặc. Ví dụ: "a) $45$ phút $=\dfrac{45}{60}$ giờ $=\dfrac34$ (giờ)."
- Câu máy bơm: căn cứ "bơm đầy bể trong $3$ giờ nên sau $1$ giờ bơm được $\dfrac13$ bể"; máy hút nước ra biểu thị bằng phân số có tử âm. Hai dòng, mỗi máy một dòng.
- Câu lập bảng: thay từng giá trị của $v$ vào $t=\dfrac{20}{v}$ (một dòng), rồi dòng cuối ghi bảng gọn dạng "$v$ (km/h): $10$; $20$; $40$; $80$ — $t$ (giờ): …" (KHÔNG dùng môi trường tabular).
- "answer": đáp án ngắn gọn; "options": []; "statement": "".

''' + CHUNG + "\n\n## Câu trả lời ngắn\n" + khoi(moi) + '''
## Đầu ra JSON
{"sua": [{"label": "TMmoi1", "statement": "", "options": [], "answer": "...", "solution": "..."}, ... đủ 3 câu theo đúng nhãn TMmoi1, TMmoi2, TMmoi3], "ghi_chu": "tự kiểm từng đáp án; nghi ngờ nếu có"}'''


def nb3_viec():
    moi = [x for x in D.NB_BTVN if x["tm"] == "moi4"]
    return r'''Bạn viết lời giải một câu Nhận biết (NB) cho phiếu Đại số lớp 9 (lớp học sinh yếu). Câu NB là câu ôn kiến thức một bước, đề lấy nguyên văn SGK, KHÔNG được sửa đề.

- "solution": 2 dòng nối bằng [[br]]. Dòng 1: quãng đường bằng vận tốc nhân thời gian nên $v\cdot t=200$ (hằng số), do đó $v$ và $t$ tỉ lệ nghịch với nhau (hệ số tỉ lệ $200$). Dòng 2: tính $t$ theo $v$, có đơn vị trong ngoặc.
- "answer": đáp án ngắn gọn; "options": []; "statement": "".

''' + CHUNG + "\n\n## Câu trả lời ngắn\n" + khoi(moi) + '''
## Đầu ra JSON
{"sua": [{"label": "TMmoi4", "statement": "", "options": [], "answer": "...", "solution": "..."}], "ghi_chu": "tự kiểm đáp án; nghi ngờ nếu có"}'''


def nb4_viec():
    moi = [x for x in D.NB_LOP if x["tm"] in ("moi5", "moi6")]
    tn = "\n".join(f"{chr(65 + i)}. {o}" for i, o in enumerate(moi[0]["options"]))
    return r'''Bạn viết lời giải hai câu Nhận biết (NB) cho phiếu Đại số lớp 9 (lớp học sinh yếu). Câu NB là câu ôn kiến thức một bước, đề lấy nguyên văn SGK, KHÔNG được sửa đề, KHÔNG đổi phương án.

- TMmoi5 là câu trắc nghiệm, phương án đã cố định (đúng là C):
''' + tn + r'''
  "solution": 2 dòng nối bằng [[br]]. Dòng 1: tính phương án C (quy đồng mẫu rồi trừ). Dòng 2: "Các phép tính A, B, D sai vì …" nêu kết quả đúng của từng phép tính (A ra $0$, B ra $\dfrac{-2}{15}$, D ra $-1$), rồi "Vậy chọn C." "options": []; "answer": "C".
- TMmoi6: "solution" 1–2 dòng: cả quý là $1$ (kế hoạch), phần kế hoạch tháng Ba bằng $1$ trừ phần đã đạt của tháng Giêng và tháng Hai, quy đồng mẫu $56$; kết quả có đơn vị "(kế hoạch)". "options": []; "answer": đáp án ngắn.
- "statement": "".

''' + CHUNG + "\n\n## Hai câu\n" + khoi(moi) + '''
## Đầu ra JSON
{"sua": [{"label": "TMmoi5", "statement": "", "options": [], "answer": "C", "solution": "..."}, {"label": "TMmoi6", ...}], "ghi_chu": "tự kiểm đáp án; nghi ngờ nếu có"}'''


def lop_viec():
    return r'''Bạn viết lời giải cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 3 "Giải bài toán bằng cách lập hệ phương trình", buổi làm chung – làm riêng. Ba phần.

## Phần 1 — lời giải đầy đủ 13 bài (in ở Sổ tay GV)
Đề lấy nguyên văn đề thi, KHÔNG sửa đề. Mỗi bài giải bằng cách lập HỆ hai phương trình hai ẩn (kể cả bài có thể giải một ẩn), theo cách đặt ẩn đã gợi ý.
''' + NHIP + r'''

## Phần 2 — hai ví dụ mẫu ĐIỀN KHUYẾT (Ví dụ 1, Ví dụ 2)
Ví dụ mẫu là bài giải trình bày như đi thi; GV làm cùng lớp, HS điền ô. Ô điền viết [[fill:đáp án]].
- "solution" của ví dụ gồm hai đoạn, nối bằng [[br]], bắt đầu bằng "[[br]]":
  [[br]]{\sffamily\bfseries\color{brand}Phân tích}[[br]]\hspace*{1.4em}Đề hỏi gì? [[fill:…]][[br]]\hspace*{1.4em}Chọn ẩn: … [[br]]\hspace*{1.4em}Hai dữ kiện nào cho hai phương trình? [[fill:…]] …
  [[br]]{\sffamily\bfseries\color{brand}Lời giải}[[br]]\hspace*{1.4em}Gọi …[[br]]\hspace*{1.4em}…
  (mọi dòng sau tiêu đề mở đầu bằng \hspace*{1.4em}). Phân tích 3 dòng, Lời giải 10–14 dòng theo đúng nhịp ở trên.
- In sẵn chỉ khung câu ("Gọi", "Đổi", "Trong $1$ giờ", "nên ta có phương trình", "Ta có hệ phương trình", "Đặt", "Trừ từng vế", "thỏa mãn điều kiện", "Vậy"). KHOÉT: điều kiện của ẩn, biểu thức theo ẩn (vận tốc xuôi $[[fill:x+y]]$, phần công việc $[[fill:\dfrac1x]]$), kết quả đổi đơn vị, phương trình, hệ sau khi đặt ẩn phụ, kết quả trung gian, giá trị trong câu "Vậy".
- Mỗi dòng Lời giải có ít nhất 1 ô, tổng 12–16 ô mỗi ví dụ. Dòng có từ 3 ô trở lên thì tách hai dòng. Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét.
- Ô trong công thức đặt TRONG $…$: $\dfrac32(x+y)=[[fill:42]]$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án ô không chứa "]" hay "|". Không đặt cả môi trường cases trong một ô (khoét từng vế).
- Ví dụ 2 PHẢI đặt ẩn phụ $u=\dfrac1x$, $v=\dfrac1y$ rồi giải hệ theo $u$, $v$ bằng phương pháp thế hoặc cộng, rồi thay ngược.

''' + CHUNG + "\n\n## Bài thông hiểu\n" + khoi(D.TH_LOP) + "\n## Bài vận dụng\n" + khoi(D.VD_LOP) + \
        "\n## Ví dụ\n" + f"### Ví dụ 1\nĐề: {D.VIDU1['de']}\nĐáp số đã kiểm: {D.VIDU1['dap']}\n\n" \
        f"### Ví dụ 2\nĐề: {D.VIDU2['de']}\nĐáp số đã kiểm: {D.VIDU2['dap']}\n" + '''
## Đầu ra JSON
{"sua": [{"label": "TM7", "solution": "..."}, ... TM8 … TM19 (13 bài), {"label": "Ví dụ 1", "solution": "[[br]]{\\\\sffamily…"}, {"label": "Ví dụ 2", "solution": "..."}], "ghi_chu": "số ô từng ví dụ; nghi ngờ nếu có"}'''


def btvn_viec():
    return r'''Bạn viết lời giải cho 11 bài tập về nhà của phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 3 "Giải bài toán bằng cách lập hệ phương trình". Lời giải in ở Sổ tay GV, HS đối chiếu khi chữa bài.
Đề lấy nguyên văn, KHÔNG sửa đề. Mỗi bài giải bằng cách lập HỆ hai phương trình hai ẩn (kể cả bài có thể giải một ẩn), theo cách đặt ẩn đã gợi ý.
''' + NHIP + "\n\n" + CHUNG + "\n\n## Bài thông hiểu\n" + khoi(D.TH_BTVN) + "\n## Bài vận dụng\n" + khoi(D.VD_BTVN) + '''
## Đầu ra JSON
{"sua": [{"label": "TM23", "solution": "..."}, ... TM24 … TM33 (11 bài)], "ghi_chu": "nghi ngờ nếu có"}'''


def khung_viec():
    return r'''Bạn viết phần mở đầu và tổng kết cho phiếu Đại số lớp 9 (lớp học sinh yếu), Bài 3 "Giải bài toán bằng cách lập hệ phương trình", buổi làm chung – làm riêng (ẩn là thời gian, đặt ẩn phụ $u=\dfrac1x$, $v=\dfrac1y$). Thẻ "Các bước giải bài toán bằng cách lập hệ phương trình" (SGK) đã có, KHÔNG viết lại.

1. "opener_title": "KIỂM TRA BÀI CŨ (3--5 phút)". "opener_text": 2 câu hỏi ngắn đánh số "1)", "2)" nối bằng [[br]]: (1) giải một hệ đơn giản bằng phương pháp cộng đại số: hệ $\begin{cases} u+v=\dfrac14 \\ u+2v=\dfrac13 \end{cases}$ (nghiệm $u=\dfrac16$, $v=\dfrac1{12}$); (2) "Một người làm một mình xong một công việc trong $6$ giờ. Trong $1$ giờ người đó làm được mấy phần công việc? Trong $4$ giờ làm được mấy phần?" (đáp: $\dfrac16$, $\dfrac46=\dfrac23$). Cuối thêm một dòng dẫn: hôm nay giải bài toán hai người (hai vòi) cùng làm một việc bằng cách lập hệ.
2. "note_text": bắt đầu "\textbf{Nhắc lại kiến thức đã học.}" rồi 3 dòng, mỗi dòng mở bằng "$\bullet$\; ": cộng hai phân số khác mẫu (quy đồng); đổi phút ra giờ: $1$ phút $=\dfrac1{60}$ giờ, ví dụ $20$ phút $=\dfrac13$ giờ; giải hệ bằng phương pháp thế hoặc cộng đại số (Phiếu 1).
3. "theory": đúng 2 thẻ {"title","text"}:
   - title "Làm chung, làm riêng": các dòng nối [[br]]: làm một mình xong công việc trong $x$ giờ thì trong $1$ giờ làm được $\dfrac1x$ công việc, trong $a$ giờ làm được $\dfrac ax$ công việc; hai đội cùng làm xong trong $t$ giờ thì $\dfrac1x+\dfrac1y=\dfrac1t$ (cộng phần công việc, không cộng thời gian); cả công việc là $1$, làm được $40\%$ công việc là $\dfrac25$; điều kiện: thời gian làm riêng lớn hơn thời gian làm chung; hệ có $\dfrac1x$, $\dfrac1y$ thì đặt $u=\dfrac1x$, $v=\dfrac1y$ ($u>0$, $v>0$), giải hệ theo $u$, $v$ rồi suy ra $x=\dfrac1u$, $y=\dfrac1v$ \textit{(SGK Toán 9 tập một, Bài 3, Ví dụ 2)}.
   - title "Chuyển động và năng suất": $s=v\cdot t$, $t=\dfrac sv$; vận tốc xuôi dòng $=$ vận tốc riêng $+$ vận tốc dòng nước, vận tốc ngược dòng $=$ vận tốc riêng $-$ vận tốc dòng nước; hai xe đi ngược chiều gặp nhau thì tổng quãng đường hai xe đi bằng khoảng cách ban đầu; xe đi sau đuổi kịp xe đi trước thì hai quãng đường bằng nhau; khối lượng công việc $=$ năng suất $\times$ thời gian; vượt mức $a\%$ thì làm được $(100+a)\%$ kế hoạch.
   Mỗi dòng mở bằng "\textit{…}" tên ngắn hoặc "$\bullet$\; ". Viết gọn, đúng toán, không văn nói.
4. "tip_text": bắt đầu "\textbf{Ví dụ mồi.}" rồi 2 dòng: (a) chiếc pizza $8$ miếng: bạn A ăn hết một mình trong $16$ phút, bạn B trong $24$ phút ⇒ mỗi phút cả hai ăn được $\dfrac1{16}+\dfrac1{24}=\dfrac5{48}$ chiếc, không phải $16+24$ phút; (b) chiếc thuyền không động cơ thả trôi theo dòng nước vẫn đi được, nên xuôi dòng thì vận tốc được cộng thêm vận tốc dòng nước, ngược dòng thì bị trừ đi. Dùng "$\Rightarrow$" thay ⇒.
5. "mindmap": {"caption": "Điền các ô trống để tự tóm tắt buổi học", "root": "Giải bài toán[[br]]làm chung, làm riêng", "branches": 3 nhánh {"label","children":[{"label"}…]}}: nhánh "Chọn ẩn" (ẩn là thời gian làm riêng, điều kiện lớn hơn [[blank:1.8cm]]); nhánh "Lập hệ" (trong $1$ giờ làm được $\dfrac{1}{[[blank:1cm]]}$ công việc; cộng [[blank:2cm]], không cộng thời gian); nhánh "Giải hệ" (đặt $u=\dfrac1x$, $v=[[blank:1cm]]$; đối chiếu [[blank:1.8cm]] rồi kết luận). Mỗi nhánh 2 con. Ô trống viết [[blank:độ dài]] ĐẶT NGOÀI $…$ trừ khi nằm trong \dfrac như mẫu.

''' + CHUNG + '''
## Đầu ra JSON
{"opener_title": "...", "opener_text": "...", "note_text": "...", "theory": [{"title": "...", "text": "..."}, {...}], "tip_text": "...", "mindmap": {"caption": "...", "root": "...", "branches": [...]}, "ghi_chu": "..."}'''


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
    "required": ["opener_title", "opener_text", "note_text", "theory", "tip_text", "mindmap", "ghi_chu"],
    "properties": {
        "opener_title": {"type": "string"}, "opener_text": {"type": "string"}, "note_text": {"type": "string"},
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
    for i, x in enumerate(D.NB_LOP + D.NB_BTVN + D.TH_LOP + D.VD_LOP + D.TH_BTVN + D.VD_BTVN):
        x["key"] = f"TM{x['tm']}"
    sch = REPO / "scripts/gemini/schema"
    (sch / "p3-ch1-9c-sua.json").write_text(json.dumps(SCHEMA_SUA, ensure_ascii=False, indent=1), encoding="utf-8")
    (sch / "p3-ch1-9c-khung.json").write_text(json.dumps(SCHEMA_KHUNG, ensure_ascii=False, indent=1), encoding="utf-8")
    hd = REPO / "storage/gemini/hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    viec = (("p3c1-nb", "p3-ch1-9c-sua.json", nb_viec()), ("p3c1-lop", "p3-ch1-9c-sua.json", lop_viec()),
            ("p3c1-btvn", "p3-ch1-9c-sua.json", btvn_viec()),
            ("p3c1-nb2", "p3-ch1-9c-sua.json", nb2_viec()),
            ("p3c1-nb3", "p3-ch1-9c-sua.json", nb3_viec()),
            ("p3c1-nb4", "p3-ch1-9c-sua.json", nb4_viec()), ("p3c1-khung", "p3-ch1-9c-khung.json", khung_viec()))
    chon = sys.argv[1:]
    for id_, schema, prompt in viec:
        if chon and id_ not in chon:
            continue
        v = {"id": id_, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
             "schema": f"scripts/gemini/schema/{schema}", "prompt": prompt}
        (hd / f"{id_}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(prompt), "ký tự")


if __name__ == "__main__":
    main()
