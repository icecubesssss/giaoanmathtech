#!/usr/bin/env python3
"""Vá BỐ CỤC 12 seed CK1 Toán 9 (CV 6950) cho hết khoảng trắng giữa trang.

Thầy 08/12/2026: "đẩy chữ lên, khoảng trắng chỉ chấp nhận ở tờ cuối".
Chỉ sửa trình bày, KHÔNG đụng chữ đề / lời giải. Chạy lại bao nhiêu lần cũng được.

Nguồn trắng đã đo:
  1. Bài III: cả cụm (ý 1 + ý 2 + hình) trong một minipage không ngắt trang được
     ⇒ không vừa cuối trang 1 là nhảy hết sang trang 2. Nay hình chỉ đứng cạnh
     phần dẫn + ý 1), ý 2) trở đi chảy xuống bình thường.
  2. Hình Bài IV trong lời giải rộng 62–66% bề ngang ⇒ thu về 42%.
  3. Các \\stageneedspace chừa 3,5–8 cm và \\newpage cứng trước bảng bản đồ dạng.
  4. Bảng bẫy / bản đồ dạng / ma trận là một tabular liền ⇒ tách mỗi dòng một
     tabular xếp chồng để TeX được ngắt trang giữa các dòng.

    .venv/bin/python scripts/ck1_lop9_6950_lay_trang.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEED = ROOT / "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1"
BR = " [[br]] "
LEFT = "\\begin{minipage}[t]{0.64\\linewidth}\\vspace{0pt}"
MID = "\\end{minipage}\\hfill\\begin{minipage}[t]{0.33\\linewidth}"
NEED = re.compile(r"^\\stageneedspace\{[0-9.]+cm\}$")


def bai3(stmt):
    """Hình đứng cạnh phần dẫn + ý 1); từ ý 2) chảy ra ngoài, ngắt trang được."""
    if LEFT not in stmt or MID not in stmt:
        return stmt
    pre, rest = stmt.split(LEFT, 1)
    left, fig = rest.split(MID, 1)
    fig = MID.replace("\\end{minipage}\\hfill", "") + fig  # "\begin{minipage}[t]{0.33..}...\end{minipage}"
    segs = left.split(BR)
    k = next((i for i, s in enumerate(segs) if s.lstrip().startswith("2)")), len(segs))
    if k == len(segs):  # đã vá (ý 2 nằm ngoài) hoặc không có ý 2
        return stmt
    m = re.match(r"^(\\textbf\{\([0-9,]+ điểm\)\})\s*(.*)$", pre.strip(), re.S)
    head, intro = m.group(1), m.group(2)
    intro = re.sub(r"\s*(\\par\\nopagebreak\\noindent|\[\[br\]\]\s*\\noindent)\s*$", "", intro).strip()
    trai = ([intro] if intro else []) + segs[:k]
    return (
        head + " \\par\\nopagebreak\\noindent" + LEFT + BR.join(trai) + "\\end{minipage}\\hfill" + fig
        + "\\par " + BR.join(segs[k:])
    )


def gon_hinh3(stmt):
    """Cột chữ 70%, hình 27% và cao tối đa 3,6 cm ⇒ cụm Bài III lọt cuối trang 1."""
    stmt = stmt.replace(LEFT, LEFT.replace("0.64", "0.70")).replace(MID, MID.replace("0.33", "0.27"))
    return stmt.replace("\\adjustbox{max width=\\linewidth}{", "\\adjustbox{max width=\\linewidth, max height=3.6cm}{")


def dan_ra_ngoai(stmt):
    """Đưa câu dẫn ra khỏi khối cạnh hình (chảy, ngắt trang được); chỉ ý 1) đứng cạnh hình."""
    left70 = LEFT.replace("0.64", "0.70")
    pre, rest = stmt.split(left70, 1)
    segs = rest.split(BR)
    if segs[0].lstrip().startswith("1)"):
        return stmt
    return pre.replace("\\par\\nopagebreak\\noindent", "") + " " + segs[0] + " \\par\\nopagebreak\\noindent" + left70 + BR.join(segs[1:])


# \par trước nhóm: \centering không lan sang đoạn chữ đứng ngay trước bảng
STACK0 = "%TACH\n\\par{\\setlength{\\parskip}{0pt}\\centering\n"
STACK_CU = "%TACH\n{\\setlength{\\parskip}{0pt}\\centering\n"
TAB = re.compile(r"\\begin\{tabular\}\{(.*?)\}\n(.*?)\\end\{tabular\}", re.S)
# bề rộng cố định thay cho cột "c" (co theo nội dung ⇒ tách dòng sẽ lệch cột);
# không dùng >{\centering}: bản Slide beamer không nạp gói array
RONG_C = {
    "Nội dung kiến thức": ["1.0cm", "1.3cm", "0.8cm", "0.9cm", "0.8cm"],
    "CẨM NANG": ["1.6cm"],
    "PHIẾU THEO DÕI": ["1.4cm"] * 4,
    "BẢN ĐỒ DẠNG": [],
}


def tach_bang(text, loai):
    """Một tabular liền → nhiều tabular xếp chồng, ngắt trang được giữa các dòng.

    Dòng đầu (tiêu đề gộp cột) đi chung dòng tên cột để bề rộng cột đúng; dòng
    cuối có \\multicolumn (TỔNG CỘNG) đi chung dòng trên nó. Chạy lại trên bảng
    đã tách thì gom lại rồi tách lại (idempotent).
    """
    if STACK0 not in text and STACK_CU in text:
        text = text.replace(STACK_CU, STACK0)
    if STACK0 in text:
        i = text.index(STACK0)
        j = text.index("\\par}", text.rindex("\\end{tabular}"))
        tabs = TAB.findall(text[i:j])
        spec = tabs[0][0]
        body = "".join(t[1].replace("\\hline\n", "", 1) if k == 0 else t[1] for k, t in enumerate(tabs))
        pre, post = text[:i], text[j + len("\\par}"):]
    else:
        m = TAB.search(text)
        spec, body = m.group(1), m.group(2).replace("\\hline\n", "", 1)
        pre, post = text[: m.start()], text[m.end():]
        pre = pre.replace("\\begin{center}", "{", 1)
        post = post.replace("\\end{center}", "}", 1)
    rong = iter(RONG_C[loai])
    while re.search(r"\|c\|", spec):
        spec = re.sub(r"\|c\|", "|p{" + next(rong) + "}|", spec, count=1)
    rows = [r.strip() for r in body.split("\\\\ \\hline\n") if r.strip()]
    nhom = [rows[:2]] + [[r] for r in rows[2:]]
    if len(nhom) > 2 and "\\multicolumn" in nhom[-1][0]:
        nhom[-2:] = [nhom[-2] + nhom[-1]]
    parts = []
    for i, g in enumerate(nhom):
        top = "\\hline\n" if i == 0 else ""
        rr = "".join(r + " \\\\ \\hline\n" for r in g)
        parts.append(f"\\begin{{tabular}}{{{spec}}}\n{top}{rr}\\end{{tabular}}\\par\\nointerlineskip")
    return pre + STACK0 + "\n".join(parts) + "\\par}" + post


def vá(f):
    D = json.loads(f.read_text(encoding="utf-8"))
    la_mt = f.name.startswith("ma-tran")
    for st in D["stages"]:
        blocks = []
        for b in st["blocks"]:
            if b["type"] == "para" and NEED.match(b["text"].strip()):
                continue
            if b["type"] == "problem" and b.get("label") == "Bài III.":
                b["statement"] = gon_hinh3(bai3(b["statement"]))
                if f.name == "de-on-tap-cuoi-ki-1-so-2.json":
                    # thiếu ~0,5 cm để cụm Bài III lọt cuối trang 1 ⇒ bỏ dòng chú thích dưới hình
                    b["statement"] = dan_ra_ngoai(b["statement"]).replace("\\\\[2pt]{\\scriptsize Minh hoạ Bài III}", "")
            if b["type"] == "problem" and b.get("label") == "Bài IV.":
                b["solution"] = b["solution"].replace("max width=0.62\\linewidth", "max width=0.42\\linewidth")
            if b["type"] == "figure":
                b["width"] = {"0.5\\linewidth": "0.38\\linewidth", "0.66\\linewidth": "0.42\\linewidth"}.get(b["width"], b["width"])
            if la_mt and b["type"] == "para":
                t = b["text"].replace("\\newpage\\begin{center}\\scriptsize", "\\begin{center}\\scriptsize")
                for loai in ("Nội dung kiến thức", "CẨM NANG", "BẢN ĐỒ DẠNG", "PHIẾU THEO DÕI"):
                    if "\\begin{tabular}" in t and loai in t:
                        t = tach_bang(t, loai)
                if t.startswith("\\noindent\\textbf{TỔNG HỢP"):  # tiêu đề không rời bảng
                    t = "\\noindent\\begin{minipage}{\\linewidth}" + t + "\\end{minipage}"
                b["text"] = t
            blocks.append(b)
        st["blocks"] = blocks
    f.write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")


def main():
    for f in sorted(SEED.glob("*.json")):
        vá(f)
        print("✓ vá bố cục", f.name)


if __name__ == "__main__":
    main()
