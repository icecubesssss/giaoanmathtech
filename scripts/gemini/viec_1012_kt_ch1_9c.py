#!/usr/bin/env python3
"""Sinh việc Gemini: ĐÁP ÁN + BAREM đề kiểm tra chương I Đại số 9C (90′) — 10/12/2026.

Claude chốt đề (nguyên văn ngân hàng, scripts/dung_kt_ch1_9c.py) và đáp số (SymPy); Gemini viết chữ
lời giải từng bước có điểm. Tờ đề + ma trận do dung_kt_ch1_9c.py sinh.

    .venv/bin/python scripts/gemini/viec_1012_kt_ch1_9c.py
    python3 scripts/gemini/tho.py --mot kt-9c-ch1-dap-an
    .venv/bin/python scripts/gemini/viec_1012_kt_ch1_9c.py --cau9   # Câu 9 mới (Thầy duyệt thay câu 10/12)
    python3 scripts/gemini/tho.py --mot kt-9c-ch1-cau9
    .venv/bin/python scripts/gemini/viec_1012_kt_ch1_9c.py --sua4   # lượt 4: thay Câu 1, 3, 5, 6a
    python3 scripts/gemini/tho.py --mot kt-9c-ch1-sua4
    .venv/bin/python scripts/gemini/viec_1012_kt_ch1_9c.py --sua5   # lượt 5: Câu 3 trả lời ngắn ĐKXĐ
    python3 scripts/gemini/tho.py --mot kt-9c-ch1-sua5
    .venv/bin/python scripts/dung_kt_ch1_9c.py --dap-an
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_kt_ch1_9c import TL, TLN, TN  # noqa: E402

VID = "kt-9c-ch1-dap-an"
MAU = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-vi.json"

DE = "\n".join(
    [f"- {c}. {st} Phương án A–D: " + " ; ".join(op) + f". ĐÚNG: {da}." for c, (_m, st, op, da) in TN.items()]
    + [f"- {c}. {TL[c][2]}" for c in TL])

DAP_SO = r'''
## Đáp số ĐÚNG (giáo viên đã giải bằng máy — dùng đúng các số này)
- Câu 1: C ($0x+0y=2$ có $a=0$ và $b=0$ nên không là phương trình bậc nhất hai ẩn). Câu 2: D ($0x-4y=3$ tức $y=-\dfrac{3}{4}$). Câu 3: D (thay $x=1$, $y=1$: $3\cdot 1-1=2$ đúng; đường thẳng $y=3x-2$ không song song trục nào, không qua gốc vì $3\cdot 0-0\ne 2$). Câu 4: A (cộng hai phương trình: $2x=8$, $x=4$, $y=5$).
- Câu 5: a) là phương trình bậc nhất hai ẩn, $a=3$, $b=5$, $c=-3$; b) là, $a=0$, $b=-2$, $c=7$; c) là, $a=-4$, $b=0$, $c=5$; d) không là phương trình bậc nhất hai ẩn vì $a=b=0$.
- Câu 6a: $(2;1)$: $2\cdot 2+3\cdot 1=7$ đúng và $2-3\cdot 1=-1$ đúng nên là nghiệm. $(-1;3)$: $2\cdot(-1)+3\cdot 3=7$ đúng nhưng $-1-3\cdot 3=-10\ne -1$ nên không là nghiệm. Vậy cặp số $(2;1)$.
- Câu 6b: trừ từng vế: $2y=4$, $y=2$; thay vào $x+y=2$: $x=0$. Nghiệm $(x;y)=(0;2)$.
- Câu 7a: PT thứ nhất: $xy+3x-2y-6=xy$, tức $3x-2y=6$. PT thứ hai: $xy-x+2y-2=xy$, tức $-x+2y=2$. Cộng từng vế: $2x=8$, $x=4$; thay vào $-x+2y=2$: $2y=6$, $y=3$. Nghiệm $(x;y)=(4;3)$.
- Câu 7b: nhân hai vế PT thứ nhất với $6$: $3(x+1)+2(y+3)=18$, tức $3x+2y=9$. Nhân hai vế PT thứ hai với $42$: $14(2x+1)-3(3y-2)=21$, tức $28x-9y=1$. Nhân PT $3x+2y=9$ với $9$ và PT $28x-9y=1$ với $2$: $27x+18y=81$, $56x-18y=2$; cộng: $83x=83$, $x=1$; thay vào: $2y=6$, $y=3$. Nghiệm $(x;y)=(1;3)$.
- Câu 8: gọi giá niêm yết một quyển từ điển là $x$ (nghìn đồng), một chiếc máy tính cầm tay là $y$ (nghìn đồng), điều kiện $0<x<950$, $0<y<950$. Hệ: $x+y=950$ và $0{,}9x+0{,}8y=790$ (giảm $10\%$ thì trả $90\%$ giá, tức $0{,}9x$; giảm $20\%$ thì trả $0{,}8y$). Từ PT đầu $y=950-x$; thay: $0{,}9x+0{,}8(950-x)=790$, $0{,}1x+760=790$, $0{,}1x=30$, $x=300$; $y=650$ (thoả mãn). Vậy từ điển $300$ nghìn đồng, máy tính cầm tay $650$ nghìn đồng.
- Câu 9: điều kiện $x\ne 2$, $y\ne 1$. Đặt $u=\dfrac{1}{x-2}$, $v=\dfrac{1}{y-1}$ ($u\ne 0$, $v\ne 0$): hệ $u-v=2$, $2u+3v=1$. Nhân PT đầu với $3$ rồi cộng: $5u=7$, $u=\dfrac{7}{5}$; $v=u-2=-\dfrac{3}{5}$. Suy ra $x-2=\dfrac{5}{7}$, $x=\dfrac{19}{7}$; $y-1=-\dfrac{5}{3}$, $y=-\dfrac{2}{3}$ (thoả mãn điều kiện). Nghiệm $(x;y)=\left(\dfrac{19}{7};-\dfrac{2}{3}\right)$.
- Câu 10: gọi thời gian đội I, đội II làm riêng xong công việc lần lượt là $x$, $y$ (ngày), điều kiện $x>12$, $y>12$. Một ngày đội I làm $\dfrac{1}{x}$, đội II làm $\dfrac{1}{y}$ công việc; hai đội làm chung $12$ ngày xong nên một ngày làm chung được $\dfrac{1}{12}$ công việc: $\dfrac{1}{x}+\dfrac{1}{y}=\dfrac{1}{12}$. Làm chung $4$ ngày được $4\cdot\dfrac{1}{12}=\dfrac{1}{3}$ công việc; đội II làm $20$ ngày được $\dfrac{20}{y}$ công việc: $\dfrac{1}{3}+\dfrac{20}{y}=1$. Từ PT thứ hai: $\dfrac{20}{y}=\dfrac{2}{3}$, $y=30$; thay vào PT thứ nhất: $\dfrac{1}{x}=\dfrac{1}{12}-\dfrac{1}{30}=\dfrac{1}{20}$, $x=20$ (thoả mãn). Vậy đội I làm riêng hết $20$ ngày, đội II hết $30$ ngày.
'''

BAREM = r'''
## Chia điểm (TỔNG các bước của mỗi ý PHẢI đúng bằng điểm ý)
- Câu 5 (1,0): mỗi ý a), b), c), d) $0{,}25$ (ý a–c: khẳng định là PT bậc nhất hai ẩn + ba hệ số; ý d: khẳng định không là + lí do $a=b=0$).
- Câu 6a (0,5): thử $(2;1)$ $0{,}25$; thử $(-1;3)$ + Vậy $0{,}25$. Câu 6b (0,5): tìm $y=2$ $0{,}25$; tìm $x=0$ + Vậy $0{,}25$.
- Câu 7a (1,0): biến đổi PT thứ nhất $0{,}25$; biến đổi PT thứ hai $0{,}25$; tìm $x$ $0{,}25$; tìm $y$ + Vậy $0{,}25$.
- Câu 7b (1,0): khử mẫu PT thứ nhất $0{,}25$; khử mẫu PT thứ hai $0{,}25$; tìm $x$ $0{,}25$; tìm $y$ + Vậy $0{,}25$.
- Câu 8 (2,0): gọi ẩn + đơn vị + điều kiện $0{,}25$; PT tổng giá niêm yết $0{,}25$; số tiền phải trả sau giảm giá của mỗi thứ $0{,}25$; PT số tiền phải trả $0{,}25$; rút thế (hoặc cộng) đưa về PT một ẩn $0{,}25$; tìm $x$ $0{,}25$; tìm $y$ + đối chiếu điều kiện $0{,}25$; Vậy $0{,}25$.
- Câu 9 (1,0): điều kiện $0{,}25$; đặt ẩn phụ + hệ mới $0{,}25$; giải ra $u$, $v$ $0{,}25$; trả về $x$, $y$ + đối chiếu điều kiện + Vậy $0{,}25$.
- Câu 10 (1,0): gọi ẩn + điều kiện + PT làm chung $0{,}25$; PT thứ hai ($4$ ngày chung + $20$ ngày đội II) $0{,}25$; giải ra $y=30$, $x=20$ $0{,}25$; đối chiếu điều kiện + Vậy $0{,}25$.
'''

PROMPT = r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra Toán 9 (Đại số — chương I "Phương trình và hệ hai phương trình bậc nhất hai ẩn") cho học sinh lớp 9 TẦNG C (học lực trung bình, ôn thi vào 10 Hà Nội). Đề 90 phút, thang 10 điểm. Đề đã chốt (giáo viên lấy nguyên văn từ đề thi, SGK) — KHÔNG đổi đề, KHÔNG đổi số.

KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## ĐỀ (LaTeX, đúng như in cho học sinh)
''' + DE + DAP_SO + BAREM + r'''
## Luật trình bày (giáo viên đã chốt — vi phạm là bị trả lại)
1. Lời giải như bài thi, MỖI BƯỚC MỘT DÒNG, các dòng ngăn bằng [[br]]. Mỗi bước được điểm kết thúc bằng " \\hfill \\textit{(0,25đ)}" (bước $0{,}5$ điểm thì "(0,5đ)"). Bước trung gian không có điểm thì không ghi điểm.
2. KHÔNG dùng dấu ⇔, \Leftrightarrow, \iff, \Rightarrow để nối phép biến đổi: mỗi phép biến đổi xuống một dòng. Không dùng \times — dùng \cdot. Không dùng \smallskip. Hệ phương trình viết $\begin{cases}...\\...\end{cases}$.
3. Không văn nói, không xưng hô: cấm "em", "các em", "Theo em", "hôm nay", "Kiểm" (phải "Xét"/"Kiểm tra"), "Soi". Không viết tắt ("PT", "ĐK", "TM" là cấm — viết "phương trình", "điều kiện", "thoả mãn").
4. Mọi số, biểu thức trong $…$; số thập phân viết $0{,}9$; phân số dùng \dfrac. KHÔNG dùng dấu chấm phẩy ";" nối hai công thức (dùng "và" hoặc xuống dòng). Nghiệm của hệ viết $(x;y)=(4;3)$.
5. Bài lập hệ (Câu 8, Câu 10) đủ 3 bước SGK: lập hệ (gọi ẩn, đơn vị, điều kiện, biểu diễn đại lượng, lập hai phương trình) → giải hệ → đối chiếu điều kiện và trả lời. Kết thúc mỗi câu/ý bằng một câu "Vậy …" duy nhất.
6. Căn cứ ngắn gọn cho từng bước (vd "Cộng từng vế hai phương trình, ta được", "Nhân hai vế với $6$, ta được"), không giảng giải định nghĩa.
7. Chuỗi JSON hợp lệ: gạch chéo ngược LaTeX nhân đôi trong JSON. TỰ TÍNH LẠI mọi số; thấy đáp số trên sai thì ghi vào "ghi_chu" (KHÔNG tự đổi số).

## Việc của bạn — trả về JSON đúng schema
- "phan_1": "\\textbf{PHẦN I (2,0 điểm).} Mỗi câu đúng $0{,}5$ điểm.[[br]]\\textbf{1 – C} (lí do ngắn bằng phép tính)[[br]]\\textbf{2 – D} (…)[[br]]\\textbf{3 – D} (…)[[br]]\\textbf{4 – A} (…)" — đúng dạng "\\textbf{1 – C}" (gạch ngang dài –), mỗi câu một dòng.
- "cau": 6 phần tử theo thứ tự, "ma" là "Câu 5", "Câu 6", "Câu 7", "Câu 8", "Câu 9", "Câu 10"; "text" bắt đầu "\\textbf{Câu 5 (1,0 điểm).}[[br]]…". Câu có ý: mỗi ý bắt đầu bằng "[[br]]a) " / "[[br]]b) " (chữ thường, ngay sau [[br]]); Câu 5 cũng chia "[[br]]a) ", "[[br]]b) ", "[[br]]c) ", "[[br]]d) ".
- "bieu_diem": tóm tắt điểm từng câu/ý, dạng "\\textbf{Phần I (2,0đ):} 4 câu, mỗi câu $0{,}5$đ.[[br]]\\textbf{Câu 5 (1,0đ):} mỗi ý $0{,}25$đ. \\quad \\textbf{Câu 6 (1,0đ):} a) $0{,}5$đ $-$ b) $0{,}5$đ. …"
- "tru_diem": "\\textbf{Tổng: 10,0 điểm.} Học sinh giải cách khác đúng vẫn cho điểm tối đa từng phần." + lỗi trừ điểm đặc thù: bài lập hệ thiếu điều kiện của ẩn hoặc không đối chiếu điều kiện trừ $0{,}25$đ; Câu 9 thiếu điều kiện $x\ne 2$, $y\ne 1$ trừ $0{,}25$đ; thiếu câu "Vậy" trừ $0{,}25$đ mỗi bài; Câu 8 giải bằng cách lập phương trình một ẩn đúng vẫn cho đủ điểm; Câu 6a chỉ thử một phương trình của hệ mà kết luận là nghiệm thì không cho điểm phần đó.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu khuôn chữ (đáp án đề kiểm tra chương VI lớp 9C đã duyệt — CHỈ xem cách trình bày, KHÔNG chép nội dung)
'''


PROMPT_C9 = r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM một câu trong đề kiểm tra Toán 9 (chương I "Hệ hai phương trình bậc nhất hai ẩn"), học sinh lớp 9 tầng C, ôn thi vào 10 Hà Nội. KHÔNG chạy lệnh, KHÔNG mở file. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số.

## ĐỀ (LaTeX)
''' + "Câu 9. " + TL["Câu 9"][2] + r'''

## Đáp số ĐÚNG (giáo viên đã giải bằng máy)
Điều kiện $x\ne -1$, $y\ne 2$. Đặt $u=\dfrac{1}{x+1}$, $v=\dfrac{y}{y-2}$: hệ $3u-2v=-1$ và $2u+v=4$. Nhân hai vế phương trình thứ hai với $2$ rồi cộng từng vế với phương trình thứ nhất: $7u=7$, $u=1$; thay vào $2u+v=4$: $v=2$. Từ $\dfrac{1}{x+1}=1$: $x+1=1$, $x=0$. Từ $\dfrac{y}{y-2}=2$: $y=2(y-2)$, $y=2y-4$, $y=4$. Cả hai thoả mãn điều kiện. Nghiệm $(x;y)=(0;4)$.

## Chia điểm (tổng đúng 1,0)
điều kiện $0{,}25$ · đặt ẩn phụ + hệ mới $0{,}25$ · giải ra $u=1$, $v=2$ $0{,}25$ · trả về $x=0$, $y=4$ + đối chiếu điều kiện + Vậy $0{,}25$.
''' + PROMPT.split("## Luật trình bày")[1].split("## Việc của bạn")[0].join(["## Luật trình bày", ""]) + r'''
## Việc của bạn — JSON đúng schema
- "text": bắt đầu "\\textbf{Câu 9 (1,0 điểm).}[[br]]…", mỗi bước một dòng ngăn bằng [[br]], bước có điểm kết thúc " \\hfill \\textit{(0,25đ)}"; ghi rõ "$u\\ne 0$" khi đặt ẩn phụ; kết thúc bằng một câu "Vậy hệ phương trình có nghiệm $(x;y)=(0;4)$." Không dùng chấm phẩy nối công thức.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu khuôn chữ (Câu 9 bản trước của cùng đề, đề khác — CHỈ xem cách trình bày)
'''


def main_cau9():
    xong = json.loads((REPO / "storage/gemini/xong/kt-9c-ch1-dap-an.json").read_text())
    kq = xong.get("ket_qua") or xong
    mau = next(c["text"] for c in kq["cau"] if c["ma"] == "Câu 9")
    vid = "kt-9c-ch1-cau9"
    viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT_C9 + mau, "files": [],
            "schema": "scripts/gemini/schema/dap-an-kt-ch1-9c-cau9.json", "timeout": "900s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-01 9C kiem-tra-chuong/ Câu 9"}}
    out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(viec['prompt']) // 1000}k ký tự)")


PROMPT_S4 = r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra Toán 9 (chương I "Hệ hai phương trình bậc nhất hai ẩn"), học sinh lớp 9 tầng C. KHÔNG chạy lệnh, KHÔNG mở file. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số.

## ĐỀ (LaTeX) — phần cần viết đáp án
PHẦN I. TRẮC NGHIỆM (mỗi câu 0,5 điểm):
''' + "\n".join(f"- {c}. {st} Phương án A–D: " + " ; ".join(op) + f". ĐÚNG: {da}." for c, (_m, st, op, da) in TN.items()) + r'''
PHẦN II:
- Câu 5. ''' + TL["Câu 5"][2] + r'''
- Câu 6. ''' + TL["Câu 6"][2] + " b) " + TL["Câu 6b"][2] + r'''

## Đáp số ĐÚNG (giáo viên đã giải bằng máy)
- Câu 1: C. Thay toạ độ vào $4x-3y$: $A$: $4\cdot 1-3\cdot 2=-2$; $B$: $4\cdot 5-3\cdot 6=2$; $C$: $4\cdot 2-3\cdot 3=-1$ (đúng); $D$: $4\cdot(-1)-3\cdot(-1)=-1$ (đúng). Đường thẳng đi qua $C$ và $D$.
- Câu 2: D ($0x-4y=3$ tức $y=-\dfrac{3}{4}$).
- Câu 3: B. Nhân hai vế phương trình thứ nhất với $\dfrac{10}{3}$ được $2x+y=6$; hệ gồm $2x+y=6$ và $2x+y=-6$, trừ từng vế được $0x+0y=12$ vô lí, nên hệ vô nghiệm.
- Câu 4: A (cộng hai phương trình: $2x=8$, $x=4$, $y=5$).
- Câu 5: a) $3x^2-1=0$ không là phương trình bậc nhất hai ẩn $x$, $y$ (có $x^2$). b) $y-1=6(z-2)$ không là (ẩn $y$, $z$, không phải $x$, $y$). c) $5x+\dfrac{y}{3}=1$ là, $a=5$, $b=\dfrac{1}{3}$, $c=1$. d) $3(x-1)+y=0$ biến đổi thành $3x+y=3$ nên là, $a=3$, $b=1$, $c=3$. e) $x+0y=5$ là, $a=1$, $b=0$, $c=5$. f) $7x+0y=-1$ là, $a=7$, $b=0$, $c=-1$.
- Câu 6a: $(3;-1)$: $3+2\cdot(-1)=1$ đúng nhưng $3\cdot 3-2\cdot(-1)=11\ne 3$ nên không là nghiệm. $(1;0)$: $1+2\cdot 0=1$ đúng và $3\cdot 1-2\cdot 0=3$ đúng nên là nghiệm. Vậy cặp số $(1;0)$.
- Câu 6b: trừ từng vế phương trình thứ hai cho phương trình thứ nhất: $2y=4$, $y=2$; thay vào $x+y=2$: $x=0$. Nghiệm $(x;y)=(0;2)$.

## Chia điểm
- Câu 5 (1,0): a) và b) (không là, kèm lí do) $0{,}25$ · c) $0{,}25$ · d) (biến đổi $3x+y=3$) $0{,}25$ · e) và f) $0{,}25$. Ý nào là phương trình bậc nhất hai ẩn thì ghi luôn hệ số $a$, $b$, $c$.
- Câu 6a (0,5): thử $(3;-1)$ $0{,}25$ · thử $(1;0)$ + Vậy $0{,}25$. Câu 6b (0,5): tìm $y=2$ $0{,}25$ · tìm $x=0$ + Vậy $0{,}25$.
''' + PROMPT.split("## Luật trình bày")[1].split("## Việc của bạn")[0].join(["## Luật trình bày", ""]) + r'''
## Việc của bạn — JSON đúng schema
- "phan_1": "\\textbf{PHẦN I (2,0 điểm).} Mỗi câu đúng $0{,}5$ điểm.[[br]]\\textbf{1 – C} (lí do ngắn bằng phép tính)[[br]]\\textbf{2 – D} (…)[[br]]\\textbf{3 – B} (…)[[br]]\\textbf{4 – A} (…)" — đúng dạng "\\textbf{1 – C}" (gạch ngang dài –).
- "cau5": bắt đầu "\\textbf{Câu 5 (1,0 điểm).}[[br]]", rồi các dòng "a) … b) …" (dòng có điểm kết thúc " \\hfill \\textit{(0,25đ)}"), đủ 6 ý a)–f), tổng đúng 1,0.
- "cau6": bắt đầu "\\textbf{Câu 6 (1,0 điểm).}[[br]]a) …", ý b) bắt đầu bằng "[[br]]b) ", mỗi ý tổng $0{,}5$.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu khuôn chữ (đáp án bản trước của cùng đề, số liệu khác — CHỈ xem cách trình bày)
'''


def main_sua4():
    xong = json.loads((REPO / "storage/gemini/xong/kt-9c-ch1-dap-an.json").read_text())
    kq = xong.get("ket_qua") or xong
    mau = kq["phan_1"] + "\n\n" + "\n\n".join(c["text"] for c in kq["cau"] if c["ma"] in ("Câu 5", "Câu 6"))
    vid = "kt-9c-ch1-sua4"
    viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT_S4 + mau, "files": [],
            "schema": "scripts/gemini/schema/dap-an-kt-ch1-9c-sua4.json", "timeout": "900s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-01 9C kiem-tra-chuong/ Phần I, Câu 5, Câu 6"}}
    out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(viec['prompt']) // 1000}k ký tự)")


def main_sua5():
    xong = json.loads((REPO / "storage/gemini/xong/kt-9c-ch1-sua4.json").read_text())
    mau = (xong.get("ket_qua") or xong)["phan_1"]
    de = "\n".join(f"- {c}. {st} Phương án A–D: " + " ; ".join(op) + f". ĐÚNG: {da}." for c, (_m, st, op, da) in TN.items())
    prompt = (r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM Phần I đề kiểm tra Toán 9 chương I, học sinh lớp 9 tầng C. KHÔNG chạy lệnh, KHÔNG mở file. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số.

## ĐỀ PHẦN I (2,0 điểm, mỗi câu 0,5 điểm)
''' + de + "\n- Câu 3 (trả lời ngắn). " + TLN["Câu 3"][1] + r'''

## Đáp số ĐÚNG
- Câu 1: C (thay toạ độ vào $4x-3y$: $A$ cho $-2$, $B$ cho $2$, $C$ cho $-1$, $D$ cho $-1$). Câu 2: D ($y=-\dfrac{3}{4}$). Câu 4: A ($x=4$, $y=5$).
- Câu 3: a) phân thức xác định khi $2a+4\ne 0$ hay $a\ne -2$. b) phân thức xác định khi $x-2y\ne 0$ hay $x\ne 2y$. Mỗi ý $0{,}25$ điểm.

## Việc của bạn — JSON đúng schema
- "phan_1": "\\textbf{PHẦN I (2,0 điểm).} Mỗi câu đúng $0{,}5$ điểm.[[br]]\\textbf{1 – C} (lí do ngắn)[[br]]\\textbf{2 – D} (…)[[br]]\\textbf{4 – A} (…)[[br]]\\textbf{Câu 3.}[[br]]a) Phân thức $\\dfrac{1}{2a+4}$ xác định khi $2a+4\\ne 0$ hay $a\\ne -2$. \\hfill \\textit{(0,25đ)}[[br]]b) … \\hfill \\textit{(0,25đ)}" — giữ đúng dạng "\\textbf{1 – C}" (gạch ngang dài –); phần Câu 3 đặt CUỐI chuỗi.
- Luật: không văn nói, không viết tắt, không ⇔/\\Rightarrow, không \\times, số trong $…$, không chấm phẩy nối hai công thức, JSON hợp lệ (gạch chéo ngược nhân đôi).
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu (Phần I bản trước — chỉ xem cách trình bày; lí do Câu 1, 2, 4 có thể giữ)
''' + mau)
    vid = "kt-9c-ch1-sua5"
    viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "prompt": prompt, "files": [],
            "schema": "scripts/gemini/schema/dap-an-kt-ch1-9c-sua5.json", "timeout": "600s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-01 9C kiem-tra-chuong/ Phần I"}}
    out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự)")


def main():
    if "--sua5" in sys.argv:
        return main_sua5()
    if "--sua4" in sys.argv:
        return main_sua4()
    if "--cau9" in sys.argv:
        return main_cau9()
    mau = json.loads(MAU.read_text())
    vi_du = [b["text"] for s in mau["stages"][1:3] for b in s["blocks"]][:4]
    viec = {"id": VID, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT + "\n\n".join(vi_du),
            "files": [], "schema": "scripts/gemini/schema/dap-an-kt-ch1-9c.json", "timeout": "1200s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-01 9C kiem-tra-chuong/"}}
    out = REPO / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(viec['prompt']) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
