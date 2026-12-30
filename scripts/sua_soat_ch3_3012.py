#!/usr/bin/env python3
"""Sửa lỗi khách quan phiếu ch.III 9C sau đợt soát 30/12/2026 (Gemini ch3-p<k>-soat-3012 + Claude tự soát).
Mỗi thay thế phải khớp ĐÚNG số lần khai báo (mặc định 1), không thì dừng.
Sao lưu: storage/thung-rac/2026-12-30-soat-ch1-5-9c/ch3/.
    .venv/bin/python scripts/sua_soat_ch3_3012.py [--ghi]
"""
from __future__ import annotations
import json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
BR = "[[br]]"
DIEM = r"$\bullet$\; "

# (vị trí, trường, cũ, mới, số lần)  vị trí: "Bài k." | "theory:<đầu chữ>" | "note" | "dich" | "stage<i>"
SUA = {
    "phieu-1-can-bac-hai-va-khai-phuong.json": [
        ("theory:Căn bậc hai của số thực", "text",
         r"và $-\sqrt{a}$; số $0$ có đúng một căn bậc hai là $0$; số âm không có căn bậc hai.",
         r"và $-\sqrt{a}$." + BR + DIEM + r"Số $0$ có đúng một căn bậc hai là $0$." + BR + DIEM + "Số âm không có căn bậc hai.", 1),
        ("theory:Căn bậc hai của số thực", "text", r"không viết $\sqrt{9}=\pm 3$; phải viết", r"không viết $\sqrt{9}=\pm 3$, phải viết", 1),
        ("Bài 18.", "solution", r"Áp dụng hằng đẳng thức hiệu hai bình phương: $=\sqrt{3^2",
         r"Áp dụng hằng đẳng thức hiệu hai bình phương, ta được $\sqrt{(3+\sqrt{5})(3-\sqrt{5})}=\sqrt{3^2", 1),
        ("stage1", "teacher_note", "theo mạch Bài 6 + Bài 8 SGK KNTT", "theo mạch Bài 7 + Bài 8 SGK KNTT", 1),
        ("stage4", "teacher_note", "của Bài 6 và Bài 8", "của Bài 7 và Bài 8", 1),
        ("stage3", "teacher_note", "Ví dụ 1 chuẩn bị cho Bài 13;", "Ví dụ 1 chuẩn bị cho Bài 17;", 1),
    ],
    "phieu-2-bien-doi-don-gian-va-phuong-trinh-chua-can.json": [
        ("note", "text", r"$\sqrt{A}$ xác định khi $A \ge 0$; hằng đẳng thức $\sqrt{A^2} = |A|$.",
         r"$\sqrt{A}$ xác định khi $A \ge 0$." + BR + DIEM + r"Hằng đẳng thức $\sqrt{A^2} = |A|$.", 1),
        ("dich", "text", "phương trình căn cơ bản; Bài 10--12 luyện", "phương trình căn cơ bản." + BR + "Bài 10--12 luyện", 1),
        ("dich", "text", "giải phương trình chứa căn; Bài 13--14 vận dụng.", "giải phương trình chứa căn." + BR + "Bài 13--14 vận dụng.", 1),
        ("Bài 10.", "solution", r"|1 - \sqrt{3}| = \sqrt{3} - 1$." + BR + r"$= \dfrac{2(\sqrt{3} - 1)}{3 - 1}",
         r"|1 - \sqrt{3}| = \sqrt{3} - 1$." + BR + r"Do đó biểu thức bằng $\dfrac{2(\sqrt{3} - 1)}{3 - 1}", 1),
        ("stage4", "teacher_note", "giải PT chứa căn", "giải phương trình chứa căn", 1),
    ],
    "phieu-3-rut-gon-bieu-thuc-va-cau-phu-so-sanh.json": [
        ("Bài 3.", "solution", "(TMĐK)", "(thỏa mãn ĐKXĐ)", 7),
        ("Bài 4.", "solution", "(TMĐK)", "(thỏa mãn ĐKXĐ)", 7),
        ("Bài 5.", "solution", "(TMĐK)", "(thỏa mãn ĐKXĐ)", 7),
        ("Bài 20.", "solution", "(TMĐK)", "(thỏa mãn ĐKXĐ)", 3),
        ("theory:\\textit{Tính giá trị", "text", r"làm nhân tử chung); đổi dấu nếu gặp mẫu", r"làm nhân tử chung), đổi dấu nếu gặp mẫu", 1),
        ("Bài 32.", "solution", "Bất phương trình xảy ra khi và chỉ khi", "Do đó bất phương trình đúng khi và chỉ khi", 1),
        ("stage1", "teacher_note", "không nhân chéo BPT khi", "không nhân chéo bất phương trình khi", 1),
    ],
    "phieu-4-can-bac-ba-va-on-tap-chuong-iii.json": [
        ("note", "text", r"Căn bậc hai số học $\sqrt{a}$ ($a \ge 0$); hằng đẳng thức $\sqrt{A^2} = |A|$.",
         r"Căn bậc hai số học $\sqrt{a}$ ($a \ge 0$)." + BR + DIEM + r"Hằng đẳng thức $\sqrt{A^2} = |A|$.", 1),
        ("note", "text", r"3ab^2 \pm b^3$; $a^3 + b^3", r"3ab^2 \pm b^3$." + BR + DIEM + r"Hằng đẳng thức tổng hai lập phương (Toán 8): $a^3 + b^3", 1),
        ("theory:$\\bullet$\\; Điều kiện xác định", "text", r"xác định khi $A \ge 0$; phân thức xác định khi mẫu thức khác $0$.",
         r"xác định khi $A \ge 0$." + BR + DIEM + r"Phân thức xác định khi mẫu thức khác $0$.", 1),
        ("theory:$\\bullet$\\; Điều kiện xác định", "text", r"($B \ge 0$); trục căn thức ở mẫu",
         r"($B \ge 0$)." + BR + DIEM + r"Trục căn thức ở mẫu", 1),
        ("dich", "text", "căn thức bậc ba; Bài 3--6 ôn nhanh căn bậc hai; Bài 7--10 thông hiểu",
         "căn thức bậc ba." + BR + "Bài 3--6 ôn nhanh căn bậc hai." + BR + "Bài 7--10 thông hiểu", 1),
        ("dich", "text", "bài toán thực tế hình cầu); Bài 11 vận dụng.", "bài toán thực tế hình cầu)." + BR + "Bài 11 vận dụng.", 1),
        ("Ví dụ 1.", "text",
         r"Với $x \in \mathbb{Z}$ và $x \ge 0$, để $P \in \mathbb{Z}$ thì $\sqrt{x} + 1$ là [[fill:ước nguyên dương]] của $2$ (vì $\sqrt{x} + 1 \ge 1$).",
         r"Với $x \in \mathbb{Z}$ và $x \ge 0$: nếu $x$ không là số chính phương thì $\sqrt{x}$ là số vô tỉ, khi đó $P$ không là số nguyên." + BR
         + r"\hspace*{1.4em}Do đó $x$ là số chính phương, $\sqrt{x} + 1$ là số nguyên và để $P \in \mathbb{Z}$ thì $\sqrt{x} + 1$ là [[fill:ước nguyên dương]] của $2$ (vì $\sqrt{x} + 1 \ge 1$).", 1),
        ("Bài 27.", "solution",
         r"thì $\sqrt{x} - 1$ phải là số nguyên (vì $3 \ne 0$) và là ước của $3$.",
         r"thì $\dfrac{3}{\sqrt{x} - 1} = k$ với $k \in \mathbb{Z}$, $k \ne 0$, suy ra $\sqrt{x} = 1 + \dfrac{3}{k}$ là số hữu tỉ." + BR
         + r"Mà $x \in \mathbb{Z}$ nên $\sqrt{x}$ là số nguyên, do đó $\sqrt{x} - 1$ là ước của $3$.", 1),
    ],
}


def tim(seed, vt):
    if vt.startswith("stage"):
        return seed["stages"][int(vt[5:])]
    for st in seed["stages"]:
        for b in st.get("blocks", []):
            t = b.get("text", "")
            if vt.startswith("theory:") and b.get("variant") == "theory" and vt[7:] in t[:120]:
                return b
            if vt == "note" and b.get("type") == "noted" and b.get("variant") == "note":
                return b
            if vt == "dich" and t.startswith(r"\textbf{Đích của buổi học:}"):
                return b
            if b.get("type") == "problem" and b.get("label") == vt:
                return b
            if b.get("variant") == "example" and t.startswith(r"\textbf{" + vt + "}"):
                return b
    raise SystemExit(f"Không thấy {vt}")


def main():
    ghi = "--ghi" in sys.argv
    for ten, ds in SUA.items():
        p = D / ten
        seed = json.loads(p.read_text())
        for vt, tr, cu, moi, n in ds:
            b = tim(seed, vt)
            k = b[tr].count(cu)
            if k != n:
                raise SystemExit(f"{ten} {vt} {tr}: khớp {k} lần (cần {n}) — {cu[:70]}")
            b[tr] = b[tr].replace(cu, moi)
            print(f"✓ {ten[:8]} {vt[:22]} {tr}: {cu[:45]}… ×{n}")
        if ghi:
            p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
            print("Đã ghi", p.relative_to(REPO))


if __name__ == "__main__":
    main()
