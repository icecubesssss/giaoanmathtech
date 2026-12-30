#!/usr/bin/env python3
"""Soát CĐ vào 10 (30/12): sửa lỗi khách quan phiếu 4, 8 (thay chuỗi chính xác, mỗi chuỗi phải có đúng 1 lần).
Sao lưu seed vào storage/thung-rac/2026-12-30-soat-cd-vao10/ trước khi ghi.
"""
import json, shutil, glob
from pathlib import Path
R = Path(__file__).resolve().parents[1]
BK = R / "storage/thung-rac/2026-12-30-soat-cd-vao10"; BK.mkdir(parents=True, exist_ok=True)
SUA = {
    4: [  # Ví dụ 2: đề gốc v10-085 (ảnh) ghi "Tìm x ∈ R", seed bỏ mất "∈ R"
        ("3) Tìm $x$ để $Q = A \\cdot B$ nhận giá trị nguyên.", "3) Tìm $x \\in \\mathbb{R}$ để $Q = A \\cdot B$ nhận giá trị nguyên."),
    ],
    8: [  # Bài 9: kí hiệu a_0, c_0 không được định nghĩa (tham số đã tên a)
        ("có $a_0 \\cdot c_0 = 1 \\cdot (-2) = -2 < 0$ nên", "có hệ số của $x^2$ và hệ số tự do trái dấu ($1 \\cdot (-2) = -2 < 0$) nên"),
    ],
}
for n, ds in SUA.items():
    p = Path(glob.glob(str(R / f"inputs/seeds/lop-9/on-thi-vao-10/lop-c/phieu-{n}-cd{n}-*.json"))[0])
    raw = p.read_text()
    d = json.loads(raw)
    s = json.dumps(d, ensure_ascii=False)
    for cu, moi in ds:
        k = s.count(json.dumps(cu, ensure_ascii=False)[1:-1])
        assert k == 1, (n, cu, k)
        s = s.replace(json.dumps(cu, ensure_ascii=False)[1:-1], json.dumps(moi, ensure_ascii=False)[1:-1])
    d2 = json.loads(s)
    if not (BK / p.name).exists(): shutil.copy2(p, BK / p.name)
    indent = 2 if raw.startswith("{\n  \"") else 1
    p.write_text(json.dumps(d2, ensure_ascii=False, indent=indent) + ("\n" if raw.endswith("\n") else ""))
    print("đã sửa", p.name, len(ds))
