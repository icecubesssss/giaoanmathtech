#!/usr/bin/env python3
"""30/12: sửa lượt ngắt dòng máy móc ở thẻ Kiến thức cần nhớ P7, P9, P12 chuyên đề vào 10.
Công thức/gạch đầu dòng: mỗi cái một dòng; cụm chữ ngắn trong cùng một ý: nối bằng dấu phẩy (không ";").
Chạy lại an toàn (thay chuỗi cụ thể, không thấy thì báo)."""
import json, glob, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
BR = "[[br]]"
SUA = {
 7: [("với sản phẩm/người[[br]]$x > 0$ với vận tốc/quãng đường[[br]]$x > v_{\\text{nước}}$ với ca nô[[br]]$0 < x",
      "với sản phẩm/người, $x > 0$ với vận tốc/quãng đường, $x > v_{\\text{nước}}$ với ca nô, $0 < x"),
     ("(trừ thời gian nghỉ nếu có)[[br]]năng suất", "(trừ thời gian nghỉ nếu có).[[br]]Năng suất"),
     ("\\text{Năng suất}}$[[br]]HCN", "\\text{Năng suất}}$.[[br]]HCN")],
 9: [("$V = \\frac{4}{3}\\pi R^3$[[br]]nửa cầu:", "$V = \\frac{4}{3}\\pi R^3$, nửa cầu:")],
 12: [("đường cao tam giác cân[[br]]đồng vị,", "đường cao tam giác cân, đồng vị,"),
      ("góc trung gian[[br]]giao hai đường chéo hình bình hành[[br]]hình thang",
       "góc trung gian, giao hai đường chéo hình bình hành, hình thang")],
}
loi = 0
for n, ds in SUA.items():
    f = Path(glob.glob(str(R / f"inputs/seeds/lop-9/on-thi-vao-10/lop-c/phieu-{n}-cd*.json"))[0])
    s = json.loads(f.read_text()); b = s["stages"][1]["blocks"][0]
    for cu, moi in ds:
        if cu in b["text"]:
            b["text"] = b["text"].replace(cu, moi); print(f"✓ P{n}: {moi[:60]}")
        elif moi in b["text"]:
            print(f"= P{n}: đã sửa")
        else:
            print(f"✗ P{n}: không thấy {cu[:60]}"); loi += 1
    f.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n")
sys.exit(1 if loi else 0)
