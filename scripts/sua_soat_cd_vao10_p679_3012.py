#!/usr/bin/env python3
"""Sửa lỗi khách quan P6, P7, P9 chuyên đề ôn vào 10 lớp 9C sau đợt soát 30/12/2026.

Nguồn lỗi: việc Gemini cd6/cd7/cd9-soat-3012 (+b: đối chiếu ảnh đề gốc), Claude đã soi lại ảnh đề gốc.
Mỗi thay thế phải khớp ĐÚNG 1 lần, không thì dừng. Sao lưu ở storage/thung-rac/2026-12-30-soat-cd-vao10/.
    .venv/bin/python scripts/sua_soat_cd_vao10_p679_3012.py [--ghi]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"

SUA = {
    "phieu-6-cd6-lap-he-phuong-trinh.json": [
        # Ví dụ 1 — chép nguyên văn đề gốc THCS Lê Lợi (ngân hàng đã tóm tắt), đổi theo dòng "Đổi" trong lời giải
        ("Ví dụ 1.", "text",
         r"\textbf{Ví dụ 1.} Một trường cần mua $2000$ quyển vở và $400$ cây bút với tổng giá niêm yết $18{,}4$ triệu đồng. Do mua nhiều nên được giảm $5\%$ mỗi quyển vở và $6\%$ mỗi cây bút, tổng tiền phải trả còn $17{,}456$ triệu đồng.",
         r"\textbf{Ví dụ 1.} Để chuẩn bị trao thưởng cho học sinh có thành tích Xuất Sắc trong học kì I. Một trường THCS cần mua $2000$ quyển vở và $400$ cây bút để làm phần thưởng. Nhà trường dự tính để mua với giá niêm yết cần $18$ triệu $400$ nghìn đồng. Do mua với số lượng lớn nên đại lí bán quyết định giảm giá $5\%$ cho mỗi quyển vở và $6\%$ cho mỗi cây bút, vì thế nhà trường chỉ phải trả $17$ triệu $456$ nghìn đồng."),
        ("Ví dụ 1.", "text", r"Đổi $18{,}4$ triệu đồng $=", r"Đổi $18$ triệu $400$ nghìn đồng $="),
        ("Ví dụ 1.", "text", r"Đổi $17{,}456$ triệu đồng $=", r"Đổi $17$ triệu $456$ nghìn đồng $="),
        # Bài 5 — nguyên văn đề Phúc Diễn
        ("Bài 5.", "statement",
         r"Hai người thợ làm chung một công việc thì sau $15$ giờ xong. Nếu người thứ nhất làm một mình trong $3$ giờ rồi nghỉ, người thứ hai làm tiếp trong $5$ giờ thì cả hai làm được $\dfrac{1}{4}$ công việc. Hỏi làm một mình thì mỗi người cần bao lâu để xong công việc?",
         r"Hai người thợ nếu làm chung một công việc thì sau $15$ giờ sẽ xong công việc. Nếu người thứ nhất làm một mình trong $3$ giờ rồi nghỉ, sau đó người thứ hai làm tiếp trong $5$ giờ thì cả hai người làm được $\dfrac{1}{4}$ công việc. Hỏi nếu làm một mình thì mỗi người cần bao lâu để xong công việc đó?"),
        # Bài 6 — đề gốc ghi "Hôm nay", nhưng cổng dan_dat_gate chặn chữ "Hôm nay" (coi là lời xưng hô) ⇒ GIỮ "Trong một ngày", báo Thầy
        # Bài 8 — dấu câu như đề gốc
        ("Bài 8.", "statement", r"như sau: giá mỗi chiếc", r"như sau: Giá mỗi chiếc"),
        ("Bài 8.", "statement", r"so với giá niêm yết, giá mỗi quyển vở", r"so với giá niêm yết. Giá mỗi quyển vở"),
    ],
    "phieu-7-cd7-lap-phuong-trinh.json": [
        # Ví dụ 2 — nguyên văn đề Phúc Diễn Bài III.1 (ngân hàng đã tóm tắt)
        ("Ví dụ 2.", "text",
         r"\textbf{Ví dụ 2.} Ô tô đi quãng đường $AB$ dài $100\text{ km}$. Lúc về từ $B$ về $A$ trên đường cũ, vận tốc giảm $10\text{ km/h}$ nên thời gian về nhiều hơn thời gian đi $30$ phút. Tính vận tốc lúc đi từ $A$ đến $B$.",
         r"\textbf{Ví dụ 2.} Anh Hùng đi ô tô trên quãng đường $AB$ dài $100\text{ km}$. Khi đi từ $B$ trở về $A$ trên con đường cũ, anh Hùng giảm vận tốc so với lúc đi mỗi giờ $10\text{ km}$. Vì vậy thời gian lúc về nhiều hơn lúc đi là $30$ phút. Tính vận tốc lúc anh Hùng đi từ $A$ đến $B$."),
    ],
    "phieu-9-cd9-hinh-tru-non-cau-khoi-ghep.json": [
        ("Bài 2.", "statement", r"nước có bị tràn ra ngoài ly không?", r"nước có bị trào ra ngoài ly không?"),
        ("Bài 9.", "statement", r"$4$ viên bi sắt hình cầu, mỗi viên", r"$4$ viên bi sắt, mỗi viên"),
        # Hình kiến thức cần nhớ — dời nhãn khỏi nét (cảnh báo nhan_hinh)
        ("theory", "figure", r"\node[brand] at (0.38,-1.02) {$R$};", r"\node[brand] at (0.38,-0.90) {$R$};"),
        ("theory", "figure", r"\node[brand] at (-0.34,-0.68) {$h$};", r"\node[brand] at (-0.15,-0.62) {$h$};"),
        ("theory", "figure", r"\node[brand] at (0.36,-1.02) {$R$};", r"\node[brand] at (0.32,-0.90) {$R$};"),
        ("theory", "figure", r"\node at (0.72,-0.45) {$l$};", r"\node at (0.52,-0.40) {$l$};"),
    ],
}


def tim(seed, vi_tri):
    for s in seed["stages"]:
        for b in s.get("blocks", []):
            if vi_tri == "theory" and b.get("type") == "noted" and b.get("variant") == "theory":
                return b
            if b.get("type") == "problem" and b.get("label") == vi_tri:
                return b
            if b.get("type") == "noted" and b.get("text", "").startswith(r"\textbf{" + vi_tri + "}"):
                return b
    raise SystemExit(f"Không thấy {vi_tri}")


def main():
    ghi = "--ghi" in sys.argv
    for ten, ds in SUA.items():
        p = D / ten
        seed = json.loads(p.read_text())
        for vi_tri, truong, cu, moi in ds:
            b = tim(seed, vi_tri)
            if truong == "figure":
                goc = b["figure"]["tikz"]
            else:
                goc = b[truong]
            n = goc.count(cu)
            if n != 1:
                raise SystemExit(f"{ten} {vi_tri} {truong}: khớp {n} lần — {cu[:60]}")
            goc = goc.replace(cu, moi)
            if truong == "figure":
                b["figure"]["tikz"] = goc
            else:
                b[truong] = goc
            print(f"✓ {ten[:8]} {vi_tri} {truong}: {cu[:50]}… → {moi[:50]}…")
        if ghi:
            p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
            print("Đã ghi", p.relative_to(REPO))


if __name__ == "__main__":
    main()
