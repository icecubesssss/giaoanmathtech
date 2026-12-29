#!/usr/bin/env python3
"""29/12/2026 — P2 ch.IX 9C: hình 2 thẻ "Kiến thức cần nhớ" (mục 2 hệ thức tích) đang vẽ đúng cấu hình
Bài 9 (Quốc Oai lần 2) và ghi sẵn △AHM∽△ADB ⇒ AD·AM = AH·AB (lộ đáp án). Đổi sang hai dây AB, CD cắt nhau
tại I: △IAC∽△IDB ⇒ IA·IB = IC·ID (không trùng bài nào, khác cặp tam giác của NB7)."""
import json
from pathlib import Path

F = Path(__file__).resolve().parents[1] / ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
                                          "phieu-2-goc-noi-tiep-dong-dang-he-thuc-tich.json")
d = json.loads(F.read_text(encoding="utf-8"))
b = d["stages"][1]["blocks"][1]
assert b["title"].startswith("2. Chứng minh hệ thức tích")
cu_dau = b["text"].index(r"\begin{tikzpicture}")
cu_cuoi = b["text"].index(r"\end{tikzpicture}") + len(r"\end{tikzpicture}")
assert "AD\\cdot AM = AH\\cdot AB" in b["text"][cu_dau:cu_cuoi]
moi = (r"\begin{tikzpicture}[line width=0.8pt, font=\small]\draw[ink] (0,0) circle (1.3);"
       r"\coordinate (A) at (-1.222,0.445);\coordinate (B) at (1.280,0.226);\coordinate (C) at (0.549,1.178);"
       r"\coordinate (D) at (-0.445,-1.222);\coordinate (I) at (0.194,0.321);"
       r"\draw[ink] (A)--(B) (C)--(D) (A)--(C) (D)--(B);"
       r"\draw[brand, line width=1.6pt] (1.280,0.226) arc (10:65:1.3);"
       r"\foreach \p in {A,B,C,D,I}{\fill[ink] (\p) circle (1.2pt);}"
       r"\node[left=1pt] at (A) {$A$};\node[right=1pt] at (B) {$B$};\node[above right=1pt] at (C) {$C$};"
       r"\node[below=1pt] at (D) {$D$};\node[below right=1pt] at (I) {$I$};"
       r"\node[below=10pt, font=\scriptsize] at (0,-1.25) {$\triangle IAC \backsim \triangle IDB \Rightarrow IA\cdot IB = IC\cdot ID$};"
       r"\end{tikzpicture}")
# Thay đúng chuỗi JSON thô để giữ nguyên định dạng file (không dump lại cả seed).
raw = F.read_text(encoding="utf-8")
cu_json = json.dumps(b["text"][cu_dau:cu_cuoi], ensure_ascii=False)[1:-1]
assert raw.count(cu_json) == 1
raw = raw.replace(cu_json, json.dumps(moi, ensure_ascii=False)[1:-1])
json.loads(raw)
F.write_text(raw, encoding="utf-8")
print("Đã đổi hình 2 thẻ hệ thức tích P2")
