#!/usr/bin/env python3
"""Sửa lỗi KHÁCH QUAN phiếu chương II 9C sau đợt soát 30/12/2026 (quy trình mới).

Nguồn lỗi: việc Gemini ch2-p<k>-soat-3012 + Claude tự đọc từng bài (SymPy kiểm đáp số ở
storage/preview/soat-ch1-5-9c-3012/ch2/kiem_dap_so.py). Chỉ sửa: dấu ";" nối ý ở lý thuyết/nhắc lại/
lời dặn GV (mục 10), số bài tham chiếu sai trong Đích/teacher_note, thiếu căn cứ trong lời giải,
dấu ngoặc kép LaTeX, văn nói. Không đổi bài, không đổi mức.
Mỗi thay thế phải khớp ĐÚNG 1 lần, không thì dừng. Sao lưu: storage/thung-rac/2026-12-30-soat-ch1-5-9c/ch2/.
    .venv/bin/python scripts/sua_soat_ch2_3012.py [--ghi]
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
TR = REPO / "storage/thung-rac/2026-12-30-soat-ch1-5-9c/ch2"
BR = "[[br]]"
B = r"$\bullet$\; "

# (vị trí, trường, cũ, mới). Vị trí: "Bài k." | ("khoi", stage, block) | ("note", stage)
SUA: dict[str, list] = {
    "phieu-1-phuong-trinh-quy-ve-phuong-trinh-bac-nhat-mot-an.json": [
        (("khoi", 1, 4), "text",
         r"Bước 1: Chọn ẩn, đặt đơn vị và điều kiện; biểu diễn các đại lượng chưa biết theo ẩn; lập phương trình.",
         r"Bước 1: Chọn ẩn, đặt đơn vị và điều kiện, biểu diễn các đại lượng chưa biết theo ẩn, lập phương trình."),
        (("khoi", 1, 4), "text",
         r"Công thức hay dùng: quãng đường $=$ vận tốc $\times$ thời gian, thời gian $=\dfrac{\text{quãng đường}}{\text{vận tốc}}$; thời gian làm $=\dfrac{\text{số sản phẩm}}{\text{năng suất}}$.",
         r"Công thức hay dùng:" + BR + r"\hspace*{1.4em}quãng đường $=$ vận tốc $\times$ thời gian" + BR
         + r"\hspace*{1.4em}thời gian $=\dfrac{\text{quãng đường}}{\text{vận tốc}}$" + BR
         + r"\hspace*{1.4em}thời gian làm $=\dfrac{\text{số sản phẩm}}{\text{năng suất}}$."),
        # teacher_note: số bài tham chiếu sai (Bài 4 là PT tích, Bài 5 nhân tử, ví dụ chuẩn bị cho Bài 11, 12; không có Bài 28, 53, 55)
        (("note", 2), "teacher_note",
         r"Bài 3, 4 ôn giải phương trình bậc nhất; Bài 1, 2, 5–9 ôn phương trình tích dạng sẵn; Bài 4 ôn phân tích nhân tử phục vụ Bài 5; Bài 6–10 ôn ĐKXĐ và mẫu thức chung phục vụ Bài 5.",
         BR + r"Bài 3 ôn giải phương trình bậc nhất." + BR + r"Bài 1, 2, 4 ôn phương trình tích dạng sẵn." + BR
         + r"Bài 5 ôn phân tích đa thức thành nhân tử, phục vụ Bài 11." + BR
         + r"Bài 6–10 ôn ĐKXĐ và mẫu thức chung, phục vụ Bài 12."),
        (("note", 3), "teacher_note",
         r"Ví dụ 1 chuẩn bị cho Bài 5, Ví dụ 2 chuẩn bị cho Bài 5, Ví dụ 3 và 4 chuẩn bị cho Bài 13–14; lưu ý Bài 12, 28 có giá trị bị loại và Bài 14 làm cá nhân rồi gọi lên bảng.",
         BR + r"Ví dụ 1 chuẩn bị cho Bài 11, Ví dụ 2 chuẩn bị cho Bài 12, Ví dụ 3 và 4 chuẩn bị cho Bài 13–14." + BR
         + r"Lưu ý Bài 12c, 12d có giá trị bị loại." + BR + r"Bài 14 làm cá nhân rồi gọi lên bảng."),
        (("note", 4), "teacher_note", r"buổi sau chữa Bài 24, 53, 55 trước.", r"buổi sau chữa Bài 24, 25, 26 trước."),
    ],
    "phieu-2-bat-dang-thuc-va-tinh-chat.json": [
        (("khoi", 1, 0), "text",
         r"là bất đẳng thức; $a$ là vế trái, $b$ là vế phải.", r"là bất đẳng thức, $a$ là vế trái, $b$ là vế phải."),
        (("khoi", 1, 0), "text",
         r'\textit{Đọc.} $a\ge b$: $a$ lớn hơn hoặc bằng $b$ ($a$ không nhỏ hơn $b$); $a\le b$: $a$ nhỏ hơn hoặc bằng $b$ ($a$ không lớn hơn $b$); "ít nhất", "tối thiểu" ứng với $\ge$; "không vượt quá", "tối đa" ứng với $\le$; $x$ không âm: $x\ge 0$; $x$ không dương: $x\le 0$.',
         r"\textit{Đọc.}" + BR + r"$a\ge b$: $a$ lớn hơn hoặc bằng $b$ ($a$ không nhỏ hơn $b$)." + BR
         + r"$a\le b$: $a$ nhỏ hơn hoặc bằng $b$ ($a$ không lớn hơn $b$)." + BR
         + r"``ít nhất'', ``tối thiểu'' ứng với $\ge$." + BR + r"``không vượt quá'', ``tối đa'' ứng với $\le$." + BR
         + r"$x$ không âm: $x\ge 0$, $x$ không dương: $x\le 0$."),
        (("khoi", 1, 0), "text",
         r"\textit{So sánh bằng hiệu.} $a>b$ khi $a-b>0$; $a<b$ khi $a-b<0$.",
         r"\textit{So sánh bằng hiệu.} $a>b$ khi $a-b>0$, $a<b$ khi $a-b<0$."),
        (("khoi", 1, 0), "text", r"(SGK Toán 9 tập một, Cánh Diều; Chân trời sáng tạo)",
         r"(SGK Toán 9 tập một, Cánh Diều, Chân trời sáng tạo)"),
        (("khoi", 1, 1), "text",
         r"\textit{Chú ý.} Các tính chất trên vẫn đúng với $<$, $\ge$, $\le$; chia hai vế cho $c\ne 0$ chính là nhân với $\dfrac{1}{c}$.",
         r"\textit{Chú ý.} Các tính chất trên vẫn đúng với $<$, $\ge$, $\le$." + BR
         + r"Chia hai vế cho $c\ne 0$ chính là nhân với $\dfrac{1}{c}$."),
        (("khoi", 1, 2), "text",
         r"\textit{Nhớ.} $(a+b)^2=a^2+2ab+b^2$; $(a-b)^2=a^2-2ab+b^2$; $(x-y)^2\ge 0$; tổng các số không âm là số không âm.",
         r"\textit{Nhớ.}" + BR + r"$(a+b)^2=a^2+2ab+b^2$" + BR + r"$(a-b)^2=a^2-2ab+b^2$" + BR
         + r"$(x-y)^2\ge 0$" + BR + r"Tổng các số không âm là số không âm."),
        (("khoi", 2, 0), "text",
         r"Bài 1--17 ôn khái niệm và tính chất của bất đẳng thức; Bài 18--25 so sánh và chứng minh bất đẳng thức bằng tính chất, xét hiệu có điều kiện; Bài 26--27 vận dụng thực tế.",
         r"Bài 1--17 ôn khái niệm và tính chất của bất đẳng thức." + BR
         + r"Bài 18--25 so sánh và chứng minh bất đẳng thức bằng tính chất, xét hiệu có điều kiện." + BR
         + r"Bài 26--27 vận dụng thực tế."),
        # thiếu dòng nêu biểu thức quãng đường trước khi kết luận
        ("Bài 26.", "solution", r"Vận tốc ca nô khi chạy ngược dòng là $v - 3$ (km/h).",
         r"Vận tốc ca nô khi chạy ngược dòng là $v - 3$ (km/h).[[br]]Quãng đường ca nô đi được là $1{,}5(v - 3)$ (km)."),
        ("Bài 44.", "solution", r"ta được $6x>30$.[[br]]Vậy phát biểu",
         r"ta được $6x>30$, tức là chu vi của hình chữ nhật lớn hơn $30$ cm.[[br]]Vậy phát biểu"),
        ("Bài 45.", "solution", r"Tốc độ của ca nô khi đi xuôi dòng là $v + 5$ (km/h).",
         r"Tốc độ của ca nô khi đi xuôi dòng là $v + 5$ (km/h).[[br]]Quãng đường ca nô đi được trong $3$ giờ là $3(v + 5)$ (km)."),
        (("note", 2), "teacher_note",
         r"Bài 1--8 đọc, viết bất đẳng thức từ lời (lớn hơn, không lớn hơn, tối thiểu); Bài 9--15 cộng một số vào hai vế, nhân (chia) hai vế với số dương, số âm (dùng ở Bài 18--25); Bài 16--17 tính chất bắc cầu.",
         BR + r"Bài 1--8 đọc, viết bất đẳng thức từ lời (lớn hơn, không lớn hơn, tối thiểu)." + BR
         + r"Bài 9--15 cộng một số vào hai vế, nhân (chia) hai vế với số dương, số âm (dùng ở Bài 18--25)." + BR
         + r"Bài 16--17 tính chất bắc cầu."),
        (("note", 3), "teacher_note",
         r"Bài 18--19 (so sánh, nhân rồi cộng) HS làm ngay sau phần nhận biết; Ví dụ 1 cho Bài 20--21 (nhân, cộng rồi bắc cầu); Ví dụ 2 cho Bài 22--23 (cộng biểu thức vào hai vế, xét hiệu); Ví dụ 3 cho Bài 24--25 (xét hiệu có điều kiện, bất đẳng thức kép).",
         BR + r"Bài 18--19 (so sánh, nhân rồi cộng) HS làm ngay sau phần nhận biết." + BR
         + r"Ví dụ 1 cho Bài 20--21 (nhân, cộng rồi bắc cầu)." + BR
         + r"Ví dụ 2 cho Bài 22--23 (cộng biểu thức vào hai vế, xét hiệu)." + BR
         + r"Ví dụ 3 cho Bài 24--25 (xét hiệu có điều kiện, bất đẳng thức kép)." + BR),
    ],
    "phieu-3-bat-phuong-trinh-bac-nhat-mot-an.json": [
        (("khoi", 0, 0), "text", r"Hôm nay ta dùng hai tính chất này để giải bất phương trình.",
         r"Hai tính chất này được dùng để giải bất phương trình."),
        (("khoi", 1, 0), "text",
         r"ta phải: giữ nguyên chiều bất phương trình nếu số đó dương; đổi chiều bất phương trình nếu số đó âm.",
         r"ta phải:" + BR + r"\hspace*{1.4em}giữ nguyên chiều bất phương trình nếu số đó dương," + BR
         + r"\hspace*{1.4em}đổi chiều bất phương trình nếu số đó âm."),
        (("khoi", 1, 1), "text",
         r"\textit{Dịch lời sang dấu.} ``ít nhất'', ``từ … trở lên'', ``không dưới'' là $\ge$; ``nhiều nhất'', ``tối đa'', ``không quá'' là $\le$.",
         r"\textit{Dịch lời sang dấu.}" + BR + r"``ít nhất'', ``từ … trở lên'', ``không dưới'' là $\ge$." + BR
         + r"``nhiều nhất'', ``tối đa'', ``không quá'' là $\le$."),
        # thiếu căn cứ phép chia
        ("Bài 22.", "solution", r"$800x\ge10\,400$[[br]]\hspace*{1.4em}$x\ge13$",
         r"$800x\ge10\,400$[[br]]\hspace*{1.4em}Chia hai vế cho $800>0$, ta được:[[br]]\hspace*{1.4em}$x\ge13$"),
        ("Bài 36.", "solution", r"$3x\ge45$[[br]]\hspace*{1.4em}$x\ge15$",
         r"$3x\ge45$[[br]]\hspace*{1.4em}Chia hai vế cho $3>0$, ta được:[[br]]\hspace*{1.4em}$x\ge15$"),
        ("Bài 37.", "solution", r"$3x\ge30$[[br]]\hspace*{1.4em}$x\ge10$",
         r"$3x\ge30$[[br]]\hspace*{1.4em}Chia hai vế cho $3>0$, ta được:[[br]]\hspace*{1.4em}$x\ge10$"),
        (("note", 1), "teacher_note",
         r"nhấn: nhân, chia hai vế với số âm phải đổi chiều; ``ít nhất'', ``không dưới'' là $\ge$; ``nhiều nhất'', ``không quá'' là $\le$.",
         r"nhấn:" + BR + r"Nhân, chia hai vế với số âm phải đổi chiều." + BR
         + r"``ít nhất'', ``không dưới'' là $\ge$." + BR + r"``nhiều nhất'', ``không quá'' là $\le$."),
        (("note", 2), "teacher_note",
         r"Bài 1--6: câu chọn (trắc nghiệm, Đúng/Sai) về khái niệm, nghiệm, hai quy tắc; Bài 7--10: nhận biết bất phương trình bậc nhất, kiểm tra nghiệm; Bài 11: giải một, hai bước (dùng ở Bài 17--18); Bài 12--13: bỏ ngoặc, nhân đơn thức với đa thức, BCNN để khử mẫu; Bài 14--16: viết bất đẳng thức từ câu nói (``không lớn hơn'' là $\le$), phần trăm và tiền lãi (dùng ở Bài 19--21 và Bài 22--23).",
         BR + r"Bài 1--6: câu chọn (trắc nghiệm, Đúng/Sai) về khái niệm, nghiệm, hai quy tắc." + BR
         + r"Bài 7--10: nhận biết bất phương trình bậc nhất, kiểm tra nghiệm." + BR
         + r"Bài 11: giải một, hai bước (dùng ở Bài 17--18)." + BR
         + r"Bài 12--13: bỏ ngoặc, nhân đơn thức với đa thức, BCNN để khử mẫu." + BR
         + r"Bài 14--16: viết bất đẳng thức từ câu nói (``không lớn hơn'' là $\le$), phần trăm và tiền lãi (dùng ở Bài 19--21 và Bài 22--23)."),
        (("note", 3), "teacher_note",
         r"không gợi ý: Ví dụ 1 cho Bài 17--18 (giải bất phương trình: bỏ ngoặc, khử mẫu, đổi chiều khi chia số âm); Ví dụ 2 cho Bài 19--21 (lập bất phương trình một bước); Ví dụ 3 cho Bài 22--23 (lập bất phương trình nhiều đại lượng, đổi đơn vị).",
         r"không gợi ý:" + BR + r"Ví dụ 1 cho Bài 17--18 (giải bất phương trình: bỏ ngoặc, khử mẫu, đổi chiều khi chia số âm)." + BR
         + r"Ví dụ 2 cho Bài 19--21 (lập bất phương trình một bước)." + BR
         + r"Ví dụ 3 cho Bài 22--23 (lập bất phương trình nhiều đại lượng, đổi đơn vị)." + BR),
    ],
    "phieu-4-on-tap-chuong-ii.json": [
        (("khoi", 1, 2), "text",
         r"Lập phương trình: chọn ẩn và đặt điều kiện; biểu diễn các đại lượng chưa biết theo ẩn; lập phương trình.",
         r"Lập phương trình: chọn ẩn và đặt điều kiện, biểu diễn các đại lượng chưa biết theo ẩn, lập phương trình."),
        (("khoi", 1, 3), "text",
         r"$a\le b$; có tính chất bắc cầu ($a<b$ và $b<c$ thì $a<c$).[[br]]$\bullet$\; Cộng cùng một số vào hai vế thì giữ nguyên chiều; nhân hai vế với số dương thì giữ chiều, với số âm thì đổi chiều.",
         r"$a\le b$." + BR + B + r"Tính chất bắc cầu: $a<b$ và $b<c$ thì $a<c$." + BR
         + B + r"Cộng cùng một số vào hai vế thì giữ nguyên chiều." + BR
         + B + r"Nhân hai vế với số dương thì giữ chiều, với số âm thì đổi chiều."),
        (("khoi", 1, 4), "text",
         r'với $a\ne0$; $x_0$ là nghiệm nếu thay vào được khẳng định đúng.[[br]]$\bullet$\; Giải bằng chuyển vế (đổi dấu) và nhân/chia hai vế (số âm thì đổi chiều); kết luận: "Nghiệm của bất phương trình là \dots".',
         r"với $a\ne0$." + BR + B + r"$x_0$ là nghiệm nếu thay vào được khẳng định đúng." + BR
         + B + r"Giải bằng chuyển vế (đổi dấu) và nhân/chia hai vế (số âm thì đổi chiều)." + BR
         + B + r"Kết luận: ``Nghiệm của bất phương trình là \dots''."),
        # Đích: "Bài 9 giải phương trình" sai số bài (Bài 9 là giải BPT NB, Bài 10 mới là PT)
        (("khoi", 2, 0), "text",
         r"Bài 1--2 ôn phương trình tích và điều kiện xác định; Bài 3--5 ôn bất đẳng thức và tính chất; Bài 6--9 ôn bất phương trình bậc nhất một ẩn và nghiệm của nó; Bài 9 giải phương trình quy về bậc nhất; Bài 11--12 giải và lập bất phương trình; Bài 13 vận dụng.",
         r"Bài 1--2 ôn phương trình tích và điều kiện xác định." + BR + r"Bài 3--5 ôn bất đẳng thức và tính chất." + BR
         + r"Bài 6--9 ôn bất phương trình bậc nhất một ẩn và nghiệm của nó." + BR
         + r"Bài 10 giải phương trình quy về phương trình bậc nhất." + BR
         + r"Bài 11--12 giải và lập bất phương trình." + BR + r"Bài 13 vận dụng."),
        # Bài 10b: quy đồng ngay mà không đổi dấu -4/(2-x)
        ("Bài 10.", "solution",
         r"Quy đồng mẫu hai vế, ta được: $\dfrac{3(x-2)}{(x-2)(x+2)}",
         r"Đổi dấu $-\dfrac{4}{2-x}=\dfrac{4}{x-2}$ và $x^2-4=(x-2)(x+2)$, ta được $\dfrac{3}{x+2}+\dfrac{4}{x-2}=\dfrac{7}{(x-2)(x+2)}$.[[br]]Quy đồng mẫu hai vế, ta được: $\dfrac{3(x-2)}{(x-2)(x+2)}"),
        (("note", 2), "teacher_note",
         r"Bài 1--2: phương trình tích $A\cdot B=0$ thì $A=0$ hoặc $B=0$; điều kiện xác định là mọi mẫu khác $0$. Bài 3--5: viết bất đẳng thức, cộng cùng một số vào hai vế. Bài 6--9:",
         BR + r"Bài 1--2: phương trình tích $A\cdot B=0$ thì $A=0$ hoặc $B=0$, điều kiện xác định là mọi mẫu khác $0$." + BR
         + r"Bài 3--5: viết bất đẳng thức, cộng cùng một số vào hai vế, nhân hai vế với số âm." + BR + r"Bài 6--9:"),
        (("note", 3), "teacher_note",
         r'Bài 9 giải phương trình (Bài 10 chuyển vế, đặt nhân tử chung; Bài 10 điều kiện xác định, quy đồng, đối chiếu); Bài 11--12 bất phương trình (Bài 12 chọn ẩn, điều kiện, lập bất phương trình theo "ít nhất"). Bài 13' + "",
         BR + r"Bài 10 giải phương trình (ý a chuyển vế, đặt nhân tử chung, ý b điều kiện xác định, quy đồng, đối chiếu)." + BR
         + r"Bài 11--12 bất phương trình (Bài 12 chọn ẩn, điều kiện, lập bất phương trình theo ``ít nhất'')." + BR + r"Bài 13"),
    ],
    "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-ii.json": [
        # Câu 13 (xét hiệu) đã bỏ 12/12 ⇒ phạm vi không còn "xét hiệu"
        (("khoi", 0, 0), "text", r"chứng minh bất đẳng thức (tính chất, xét hiệu)",
         r"chứng minh bất đẳng thức bằng tính chất"),
    ],
}


def lay(seed: dict, vt):
    if isinstance(vt, str):
        for s in seed["stages"]:
            for b in s.get("blocks", []):
                if b.get("type") == "problem" and b.get("label") == vt:
                    return b
        raise SystemExit(f"Không thấy {vt}")
    if vt[0] == "khoi":
        return seed["stages"][vt[1]]["blocks"][vt[2]]
    if vt[0] == "note":
        return seed["stages"][vt[1]]
    raise SystemExit(vt)


def main():
    ghi = "--ghi" in sys.argv
    for ten, ds in SUA.items():
        p = D / ten
        seed = json.loads(p.read_text())
        for vt, truong, cu, moi in ds:
            o = lay(seed, vt)
            goc = o[truong]
            n = goc.count(cu)
            if n != 1:
                raise SystemExit(f"{ten} {vt} {truong}: khớp {n} lần — {cu[:70]}")
            o[truong] = goc.replace(cu, moi)
            print(f"✓ {ten[:9]} {vt} {truong}: {cu[:45]}…")
        if ghi:
            dich = TR / ten
            dich.parent.mkdir(parents=True, exist_ok=True)
            if not dich.exists():
                shutil.copy2(p, dich)
            p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
            print("Đã ghi", p.relative_to(REPO))


if __name__ == "__main__":
    main()
