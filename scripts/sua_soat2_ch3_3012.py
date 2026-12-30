#!/usr/bin/env python3
"""Lượt 2 (30/12/2026): viết lại 4 chỗ sửa lượt 1 cho đúng nhịp đi thi (cổng trinh_bay_gate cấm 'Do đó').
    .venv/bin/python scripts/sua_soat2_ch3_3012.py [--ghi]
"""
import sys
sys.argv += [] 
import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("s1", Path(__file__).with_name("sua_soat_ch3_3012.py"))
s1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s1)
BR = "[[br]]"
s1.SUA = {
    "phieu-2-bien-doi-don-gian-va-phuong-trinh-chua-can.json": [
        ("Bài 10.", "solution", r"Do đó biểu thức bằng $\dfrac{2(\sqrt{3} - 1)}{3 - 1}",
         r"$\dfrac{2}{\sqrt{3} + 1} + \sqrt{(1 - \sqrt{3})^2} = \dfrac{2(\sqrt{3} - 1)}{3 - 1}", 1)],
    "phieu-3-rut-gon-bieu-thuc-va-cau-phu-so-sanh.json": [
        ("Bài 32.", "solution", "Do đó bất phương trình đúng khi và chỉ khi", "Bất phương trình đúng khi và chỉ khi", 1)],
    "phieu-4-can-bac-ba-va-on-tap-chuong-iii.json": [
        ("Ví dụ 1.", "text",
         r"\hspace*{1.4em}Do đó $x$ là số chính phương, $\sqrt{x} + 1$ là số nguyên và để $P \in \mathbb{Z}$ thì",
         r"\hspace*{1.4em}Xét $x$ là số chính phương: $\sqrt{x} + 1$ là số nguyên, để $P \in \mathbb{Z}$ thì", 1),
        ("Bài 27.", "solution",
         r"thì $\dfrac{3}{\sqrt{x} - 1} = k$ với $k \in \mathbb{Z}$, $k \ne 0$, suy ra $\sqrt{x} = 1 + \dfrac{3}{k}$ là số hữu tỉ." + BR
         + r"Mà $x \in \mathbb{Z}$ nên $\sqrt{x}$ là số nguyên, do đó $\sqrt{x} - 1$ là ước của $3$.",
         r"thì $\dfrac{3}{\sqrt{x} - 1} = k$ ($k \in \mathbb{Z}$, $k \ne 0$) nên $\sqrt{x} = 1 + \dfrac{3}{k}$ là số hữu tỉ." + BR
         + r"Mà $x \in \mathbb{Z}$ nên $\sqrt{x}$ là số nguyên và $\sqrt{x} - 1$ là ước của $3$.", 1)],
}
s1.main()
