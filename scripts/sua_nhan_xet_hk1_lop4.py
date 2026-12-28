#!/usr/bin/env python3
"""Sửa 6 đề CK1 Toán 4 theo nhận xét tab "Đề thi HK1" (18/12/2026). Sửa THẲNG seed (seed là nguồn sự thật).

- Bài 1 đặt tính: 4 dòng ô ly.  - Bài 3 lời văn: thêm dòng "Bài giải" + đáp số (10 dòng; bài có a, b: 12 dòng).
- Bài 4 tư duy: bỏ ô ly (đã có dòng "Trả lời").  - Câu Đúng/Sai: tối đa 2 ý, mỗi ý 0,25đ, ghi rõ ở câu dẫn Phần I.
- Bài 2 thuận tiện: hai ý khác kiểu, ngắn (Đề 1, Đề 2, Ôn 1). Lời giải do Gemini viết (storage/gemini/xong/l4-hk1-sua-bai2-ds.json).
Chạy lại an toàn (idempotent).   .venv/bin/python scripts/sua_nhan_xet_hk1_lop4.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "inputs/seeds/lop-4/de-cuoi-ki-1"
G = json.loads((ROOT / "storage/gemini/xong/l4-hk1-sua-bai2-ds.json").read_text(encoding="utf-8"))["ket_qua"]


def hai_cot(a, b):
    return ("[[br]]\n\\noindent\\begin{minipage}[t]{0.48\\linewidth}\n\\textbf{a)} " + a +
            "\n\\end{minipage}\\hfill\n\\begin{minipage}[t]{0.48\\linewidth}\n\\textbf{b)} " + b + "\n\\end{minipage}")


BAI2 = {
    "de-kiem-tra-cuoi-ki-1-de-1": ("$237 + 357 + 763$", "$2\\,345 + 4\\,257 - 345$", G["bai2"]["de1"]["loi_giai"],
                                   "Đề CK1 TH Từ Thiện, Phước Dinh 2025-2026 (câu 11a, 11b)"),
    "de-kiem-tra-cuoi-ki-1-de-2": ("$2\\,023 + 1\\,736 - 23 + 1\\,264$", "$18\\,000 - 2\\,750 - 5\\,250$", G["bai2"]["de2"]["loi_giai"],
                                   "a) TH Thị trấn Lộc Hà, Hà Tĩnh 2024-2025; b) PHỎNG THEO dạng trừ một tổng của đề CK1 TH Liên Bảo 2025-2026 (đổi số liệu)"),
    "de-on-tap-cuoi-ki-1-so-1": ("$67 + 125 + 33 + 75$", "$3\\,456 + 2\\,718 - 456$", G["bai2"]["on1"]["loi_giai"],
                                 "a) Đề CK1 TH Minh Khôi 2025-2026 (đề A); b) PHỎNG THEO câu 11b đề CK1 TH Từ Thiện, Phước Dinh 2025-2026 (đổi số liệu)"),
}
DS_ON2 = ("Đúng ghi Đ, sai ghi S vào ô trống: [[br]] a) Góc vuông nhỏ hơn góc nhọn. \\hfill $\\square$ [[br]] "
          "b) Góc bẹt bằng hai lần góc vuông. \\hfill $\\square$")
DAN_CU = "(mỗi câu đúng được 0,5 điểm).}"


def blocks(d):
    for s in d["stages"]:
        for i, b in enumerate(s["blocks"]):
            yield s, i, b


def sua(slug):
    f = DIR / f"{slug}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    nhan = None
    for s, i, b in blocks(d):
        if b["type"] == "problem":
            nhan = b["label"]
            if slug == "de-on-tap-cuoi-ki-1-so-2" and nhan == "Câu 6." and "Góc tù lớn hơn góc vuông" in b["statement"]:
                b["statement"], b["answer"] = DS_ON2, "S-Đ"
                b["solution"] = (G["cau_ds"]["loi_giai"] +
                                 " \\textit{(Nguồn: Đề CK1 TH Hùng Lợi 1, Yên Sơn, Tuyên Quang 2024-2025, giữ 2 trong 4 ý.)}")
            if nhan == "Bài 2." and slug in BAI2:
                a, bb, sol, src = BAI2[slug]
                b["statement"] = "\\textbf{(2,0 điểm)} Tính bằng cách thuận tiện: " + hai_cot(a, bb)
                b["solution"] = sol + f" [[br]] \\textit{{(Nguồn: {src}.)}}"
        elif b["type"] == "writelines":
            if nhan == "Bài 1.":
                b["count"] = 4
            elif nhan == "Bài 3.":
                b["count"] = 11 if slug == "de-on-tap-cuoi-ki-1-so-2" else 10
    # Bài 4: bỏ ô ly
    for s in d["stages"]:
        bl, out, nhan = s["blocks"], [], None
        for b in bl:
            if b["type"] == "problem":
                nhan = b["label"]
            if b["type"] == "writelines" and nhan == "Bài 4.":
                continue
            if b["type"] == "para" and "trình bày câu lời giải" in b.get("text", ""):
                b["text"] = "\\centerline{\\textit{\\footnotesize (Học sinh ghi \\textbf{Bài giải}, câu lời giải, phép tính và đáp số vào khung ô ly trên)}}"
            out.append(b)
        s["blocks"] = out
    # Câu dẫn Phần I: nói rõ điểm từng ý của câu Đúng/Sai
    ds = [b["label"].rstrip(".") for _, _, b in blocks(d) if b["type"] == "problem" and b["label"].startswith("Câu")
          and "Đúng ghi Đ" in b["statement"]]
    p = d["stages"][0]["blocks"][1]
    if ds and DAN_CU in p["text"]:
        p["text"] = p["text"].replace(DAN_CU, f"(mỗi câu đúng được 0,5 điểm; riêng {ds[0]} mỗi ý đúng được 0,25 điểm).}}")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("✓", slug, "· Đúng/Sai:", ds or "không")


for n in ("de-kiem-tra-cuoi-ki-1-de-1", "de-kiem-tra-cuoi-ki-1-de-2", "de-kiem-tra-cuoi-ki-1-de-3",
          "de-on-tap-cuoi-ki-1-so-1", "de-on-tap-cuoi-ki-1-so-2", "de-on-tap-cuoi-ki-1-so-3"):
    sua(n)


# Dồn trang: ô ly Bài 1, Bài 4 đã bớt ⇒ bỏ ngắt trang sau Bài 1 và sau Bài 3, bỏ dòng "PHẦN II (tiếp theo)".
def don_trang(slug):
    f = DIR / f"{slug}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    st = d["stages"]
    for k in (1, 2):
        bl = st[k]["blocks"]
        if bl and bl[-1].get("type") == "para" and bl[-1].get("text") == "\\newpage":
            bl.pop()
    st[3]["blocks"] = [b for b in st[3]["blocks"] if "TỰ LUẬN (tiếp theo)" not in b.get("text", "")]
    st[1]["teacher_note"] = "Trang 2: Câu còn lại của Phần I, Bài 1 Đặt tính (4 dòng ô ly), Bài 2 Tính thuận tiện (5 dòng ô ly)."
    st[2]["teacher_note"] = "Trang 3: Bài 3 lời văn (dòng Bài giải + lời giải + đáp số)."
    st[3]["teacher_note"] = "Bài 4 tư duy: chỉ ghi đáp số vào dòng Trả lời, không ô ly."
    st[4]["teacher_note"] = "Phiếu tự kiểm tra bài làm và lời chúc kết bài."
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


for n in ("de-kiem-tra-cuoi-ki-1-de-1", "de-kiem-tra-cuoi-ki-1-de-2", "de-kiem-tra-cuoi-ki-1-de-3",
          "de-on-tap-cuoi-ki-1-so-1", "de-on-tap-cuoi-ki-1-so-2", "de-on-tap-cuoi-ki-1-so-3"):
    don_trang(n)

# Ôn 2: Bài 3 có a), b) bị tách đôi qua trang ⇒ ngắt trang trước Bài 3.
f = DIR / "de-on-tap-cuoi-ki-1-so-2.json"
d = json.loads(f.read_text(encoding="utf-8"))
bl = d["stages"][2]["blocks"]
i = next(i for i, b in enumerate(bl) if b.get("label") == "Bài 3.")
if not (i and bl[i - 1].get("text") == "\\newpage"):
    bl.insert(i, {"type": "para", "text": "\\newpage"})
f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
# Ôn 2: trang 3 khít ⇒ bớt khoảng trắng trước phiếu tự kiểm tra và dòng HẾT.
for b in d["stages"][4]["blocks"]:
    b["text"] = b["text"].replace("\\par\\vspace{8pt}", "\\par\\vspace{2pt}")
f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
