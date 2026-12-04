#!/usr/bin/env python3
"""Giao Gemini (phiếu 1 ch.VI 9C dựng lại theo luật 30/11, 04/12/2026):
viết LỜI GIẢI cho các câu NB mới / trả lại lời nguồn. Claude đã chép nguyên văn đề
(từ ảnh scan SGK, tài liệu S2) và chốt đáp số bằng SymPy; Gemini chỉ viết chữ lời giải.

  .venv/bin/python scripts/gemini/viec_0412_p1_ch6_9c.py → python3 scripts/gemini/tho.py --mot dung-0412-p1-ch6-9c
Kết quả được scripts/dung_phieu_1_ch6_9c.py đọc lại.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/loi-giai-label.json"
ID = "dung-0412-p1-ch6-9c"

# label · đề (đúng như in phiếu) · đáp số Claude đã kiểm
CAU = [
    ("Bài 1.", r"Tròn nói: ``Phương trình (ẩn $x$) $mx^2+2x+1=0$ ($m$ là một số cho trước) là một phương trình bậc hai với $a=m$, $b=2$, $c=1$''. Ý kiến của em thế nào?",
     "Tròn nói chưa đúng: chỉ khi $m\\ne 0$ thì đó là phương trình bậc hai với $a=m$, $b=2$, $c=1$; khi $m=0$ phương trình thành $2x+1=0$, không phải phương trình bậc hai."),
    ("Bài 2.", r"Anh Pi hỏi: ``Có thể nói gì về nghiệm của phương trình bậc hai $ax^2+bx+c=0$ nếu $a$ và $c$ trái dấu?'' Em hãy trả lời câu hỏi của anh Pi.",
     "$a$, $c$ trái dấu ⇒ $ac<0$ ⇒ $-4ac>0$, mà $b^2\\ge 0$ nên $\\Delta=b^2-4ac>0$ ⇒ phương trình có hai nghiệm phân biệt."),
    ("Bài 3.", r"Các nghiệm của phương trình $x^2+7x+12=0$ là  A. $x_1=3$; $x_2=4$.  B. $x_1=-3$; $x_2=-4$.  C. $x_1=3$; $x_2=-4$.  D. $x_1=-3$; $x_2=4$.",
     "B. $a=1$, $b=7$, $c=12$, $\\Delta=49-48=1>0$, $x_1=\\dfrac{-7+1}{2}=-3$, $x_2=\\dfrac{-7-1}{2}=-4$."),
    ("Bài 5.", r"Không cần giải phương trình, hãy xác định các hệ số $a$, $b$, $c$, tính biệt thức $\Delta$ và xác định số nghiệm của mỗi phương trình sau: a) $11x^2+13x-1=0$; b) $9x^2+42x+49=0$; c) $x^2-2x+3=0$.",
     "a) $a=11$, $b=13$, $c=-1$, $\\Delta=169+44=213>0$: hai nghiệm phân biệt. b) $a=9$, $b=42$, $c=49$, $\\Delta=1764-1764=0$: nghiệm kép. c) $a=1$, $b=-2$, $c=3$, $\\Delta=4-12=-8<0$: vô nghiệm."),
    ("Bài 10.", r"Cho phương trình $4x^2-4x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho? A. Phương trình vô nghiệm. B. Phương trình có nghiệm kép. C. Phương trình có hai nghiệm phân biệt. D. Phương trình vô số nghiệm.",
     "B. $a=4$, $b=-4$, $c=1$, $\\Delta=16-16=0$."),
    ("Bài 11.", r"Phương trình $x^2-7x+m=0$ ($m$ là tham số) nhận $x=2$ là nghiệm thì giá trị $m$ là: A. $m=-10$. B. $m=18$. C. $m=10$. D. $m=-18$.",
     "C. Thay $x=2$: $4-14+m=0$, $m=10$."),
    ("Bài 12.", r"Cho phương trình $x^2-2(m+1)x+m^2-3=0$. Giải phương trình với $m=0$.",
     "$m=0$: $x^2-2x-3=0$; $a=1$, $b=-2$, $c=-3$, $\\Delta=4+12=16>0$; $x_1=\\dfrac{2+4}{2}=3$, $x_2=\\dfrac{2-4}{2}=-1$."),
    ("Bài 15.", r"a) Điều kiện của tham số $m$ để phương trình $x^2+2mx+m^2-m=0$ có hai nghiệm phân biệt là: A. $m\ge 0$. B. $m\le 0$. C. $m>0$. D. $m<0$.  b) Các giá trị của tham số $m$ để phương trình $x^2-mx+m=0$ có nghiệm kép là: A. $m=0$; $m=-4$. B. $m=0$. C. $m=4$. D. $m=0$; $m=4$.",
     "a) C. $\\Delta=(2m)^2-4(m^2-m)=4m>0$ ⇔ $m>0$. b) D. $\\Delta=m^2-4m=m(m-4)=0$ ⇔ $m=0$ hoặc $m=4$."),
    ("Bài 16.", r"Thay [?] bằng biểu thức thích hợp. c) $x^2+8xy+[?]=([?]+4y)^2$; d) $[?]-12xy+9y^2=(2x-[?])^2$.",
     "c) $x^2+8xy+16y^2=(x+4y)^2$ (ô 1: $16y^2$, ô 2: $x$). d) $4x^2-12xy+9y^2=(2x-3y)^2$ (ô 1: $4x^2$, ô 2: $3y$)."),
    ("Bài 17.", r"Giải các bất phương trình sau: c) $-2x-6>0$; d) $4x-12<0$.",
     "c) $-2x>6$, $x<-3$ (chia cho số âm đổi chiều). d) $4x<12$, $x<3$."),
    ("Bài 18.", r"Cho phương trình: $x^2-(m-1)x-m=0$ ($m$ là tham số) (1). Chứng tỏ phương trình (1) luôn có hai nghiệm $x_1$; $x_2$ với mọi $m$.",
     "$a=1$, $b=-(m-1)$, $c=-m$; $\\Delta=(m-1)^2+4m=m^2+2m+1=(m+1)^2\\ge 0$ với mọi $m$ ⇒ luôn có hai nghiệm (khi $m=-1$ hai nghiệm trùng nhau)."),
    ("Bài 19.", r"Viết biểu thức sau dưới dạng bình phương của một tổng: $x^2+4x+4$.",
     "$x^2+4x+4=x^2+2\\cdot x\\cdot 2+2^2=(x+2)^2$."),
    ("Bài 35.", r"Cho phương trình $x^2+x+1=0$. Kết luận nào sau đây là đúng về phương trình đã cho? A. Phương trình vô nghiệm. B. Phương trình có nghiệm kép. C. Phương trình có hai nghiệm phân biệt. D. Phương trình vô số nghiệm.",
     "A. $a=1$, $b=1$, $c=1$, $\\Delta=1-4=-3<0$."),
    ("Bài 36.", r"a) Các giá trị của tham số $m$ để phương trình $x^2-2mx+m+2=0$ có nghiệm kép là: A. $m=1$; $m=-2$. B. $m=2$. C. $m=-1$. D. $m=2$; $m=-1$.  b) Điều kiện của tham số $m$ để phương trình $x^2-2x+m=0$ có hai nghiệm phân biệt là: A. $m<1$. B. $m\le 1$. C. $m>1$. D. $m\ge 1$.",
     "a) D. $\\Delta=4m^2-4(m+2)=4(m^2-m-2)=4(m-2)(m+1)=0$ ⇔ $m=2$ hoặc $m=-1$. b) A. $\\Delta=4-4m>0$ ⇔ $m<1$."),
]

P = r'''Bạn viết LỜI GIẢI cho Sổ tay giáo viên của phiếu bài tập Toán 9 (lớp học sinh trung bình, SGK Kết nối tri thức, Bài 19 phương trình bậc hai một ẩn). KHÔNG chạy lệnh, KHÔNG mở file. KHÔNG sửa đề.

Mỗi câu dưới đây có: nhãn · đề · ĐÁP SỐ ĐÚNG (đã kiểm bằng máy, bắt buộc giữ nguyên). Viết "solution" trình bày như bài thi:
- Mỗi bước một dòng, các dòng nối bằng [[br]]; dòng tiếp theo của cùng một ý bắt đầu bằng \hspace*{1.4em}.
- Câu nhiều ý: mỗi ý mở đầu "a) ", "b) " … ở đầu dòng (không thụt).
- Tính $\Delta$ ghi đủ: $\Delta=b^2-4ac=\ldots$ rồi so sánh với $0$, rồi kết luận số nghiệm. Dùng công thức nghiệm $x_1=\dfrac{-b+\sqrt{\Delta}}{2a}$ (không dùng $\Delta'$).
- Câu trắc nghiệm: 1–3 dòng lập luận, dòng cuối "Vậy chọn X." (X là chữ cái đáp án đã cho).
- Câu tự luận: dòng cuối bắt đầu bằng "Vậy …".
- Câu "ý kiến của em thế nào": trả lời rõ đúng/sai rồi giải thích.
- KHÔNG dùng: "⇒" bằng chữ, "Do đó", "Suy ra", "Mặt khác", "Như vậy", dấu ";" nối hai bước. Dùng "nên", "Ta có", "Vì … nên …".
- LaTeX trong $…$; phân số \dfrac; số thập phân dùng {,}. JSON hợp lệ (gạch chéo ngược nhân đôi).
Trả thêm "answer": đáp án gọn một dòng (trắc nghiệm: "B"; nhiều ý: "a) C · b) D"; tự luận: kết quả ngắn).
Tự soát: tính lại từng đáp số; thấy đáp số đã cho sai thì vẫn giữ nhưng ghi rõ vào "ghi_chu".

Các câu:
{CAU}

Đầu ra JSON: {"sua": [{"label": "Bài 1.", "solution": "...", "answer": "..."}, ...], "ghi_chu": ""} — đủ {N} mục, đúng thứ tự.
'''


def main():
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["sua", "ghi_chu"], "properties": {
        "sua": {"type": "array", "items": {"type": "object", "required": ["label", "solution", "answer"],
                                           "properties": {"label": {"type": "string"}, "solution": {"type": "string"},
                                                          "answer": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    cau = "\n".join(f"- {l}\n  Đề: {d}\n  Đáp số: {a}" for l, d, a in CAU)
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.replace("{CAU}", cau).replace("{N}", str(len(CAU)))}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID, len(CAU), "câu")


main()
