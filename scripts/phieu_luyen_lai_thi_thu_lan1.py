"""Phiếu luyện lại cố định cho "Đề thi thử vào 10 – Lần 1" (Thầy chốt 30/12/2026).

Mỗi nhóm ý của đề có đúng 2 bài tương tự, cùng dạng, chép NGUYÊN VĂN từ kho:
  - 12 chuyên đề ôn vào 10 (inputs/seeds/lop-9/on-thi-vao-10/lop-c/phieu-*.json)
  - bộ 20 đề thi thử (inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-XX/*.json) — chỉ cho
    III.3 (Viète, hệ thức đối xứng), IV.2 (bài hình trọn vẹn) và Bài V (Cô-si) vì 12 CĐ không có bài đúng mã.

Ra 3 file:
  storage/apps/cham-thi-thu/public/data/luyen-lan-1.pdf   mỗi trang = 1 nhóm, cắt khít (gói preview)
                                                          → web ghép vào PDF nhận xét gửi phụ huynh
  storage/apps/cham-thi-thu/public/data/luyen-lan-1.json  nhóm ↔ ý ↔ số trang
  outputs/lop-9/thi-thu-vao-10/lan-1/Toan9-Thi-thu-lan-1-Phieu-luyen-lai-{HS,Dap-an}.pdf  bản trọn bộ

Chạy: .venv/bin/python scripts/phieu_luyen_lai_thi_thu_lan1.py
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from src.compiler.jinja_renderer import _env, _texify, load_tokens  # noqa: E402

CD = ROOT / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
BO = ROOT / "inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10"
APP = ROOT / "storage/apps/cham-thi-thu/public/data"
OUT = ROOT / "outputs/lop-9/thi-thu-vao-10/lan-1"

# (mã nhóm, các ý của đề Lần 1, tên dạng, [nguồn bài]) — nguồn: ("cd", số CĐ, số bài) | ("de", số đề, vị trí)
NHOM = [
    ("A", ["I.1", "I.2"], "Đọc biểu đồ, tần số tương đối và xác suất", [("cd", 1, 6), ("cd", 1, 7)]),
    ("B", ["II.1", "II.2"], "Tính giá trị và rút gọn biểu thức chứa căn", [("cd", 2, 11), ("cd", 2, 12)]),
    ("C", ["II.3"], "Bất phương trình chứa căn, tìm $x$ nguyên", [("cd", 3, 5), ("cd", 3, 4)]),
    ("D", ["III.1"], "Giải bài toán bằng cách lập hệ phương trình", [("cd", 6, 7), ("cd", 6, 6)]),
    ("E", ["III.2"], "Giải bài toán bằng cách lập phương trình", [("cd", 7, 9), ("cd", 7, 10)]),
    ("F", ["III.3"], "Hệ thức Viète: tìm $m$ theo hệ thức đối xứng", [("de", 10, "III.3"), ("de", 18, "III.3")]),
    ("G", ["IV.1a", "IV.1b"], "Hình trụ, hình cầu trong bài toán thực tế", [("cd", 9, 9), ("cd", 9, 8)]),
    ("H", ["IV.2a", "IV.2b", "IV.2c"], "Bài hình: hai tiếp tuyến cắt nhau, song song, hệ thức", [("de", 8, "IV.2"), ("de", 12, "IV.2")]),
    ("I", ["V"], "Bài toán thực tế tìm giá trị nhỏ nhất (Cô-si)", [("de", 4, "V"), ("de", 9, "V")]),
]
VDC = {"IV.2c", "V"}  # chỉ giao khi tổng điểm ≥ 6,5 (Thầy 30/12)


def _bai_cd(so_cd: int, so_bai: int) -> dict:
    f = next(CD.glob(f"phieu-{so_cd}-*.json"))
    for st in json.loads(f.read_text())["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "problem" and re.match(rf"Bài {so_bai}\.", b.get("label", "")):
                de = re.sub(r"^\s*\[(NB|TH|VD|VDC)\]\s*", "", b["statement"])
                nguon = ""
                m = re.search(r"\[\[nguon:(.*?)\]\]", de)
                if m:
                    nguon, de = m.group(1), de.replace(m.group(0), "").rstrip()
                return {"de": de, "loi_giai": b.get("solution", ""), "hinh": b.get("figure"),
                        "nguon": nguon, "goc": f"CĐ {so_cd} · Bài {so_bai}"}
    raise KeyError(f"CĐ{so_cd} bài {so_bai}")


def _spec(so_de: int, vi_tri: str) -> dict:
    sp = json.loads((BO / "spec-20-de.json").read_text())
    for d in sp["de"]:
        if d["so_de"] == so_de:
            for c in d["cau"]:
                if c["vi_tri"] == vi_tri:
                    return c
    return {}


def _bai_de(so_de: int, vi_tri: str) -> dict:
    f = BO / f"de-{so_de:02d}/de-thi-thu-vao-10-so-{so_de:02d}.json"
    nhan = {"III.3": "Bài III.", "IV.2": "Bài IV.", "V": "Bài V."}[vi_tri]
    b = next(b for st in json.loads(f.read_text())["stages"] for b in st["blocks"] if b.get("label") == nhan)
    de, lg = b["statement"], b.get("solution", "")
    de = re.sub(r"^\s*\\textit\{\(\d+,\d+ điểm\)\}\s*", "", de)
    if vi_tri == "III.3":
        de = re.split(r"\[\[br\]\]\s*3\)\s*", de, maxsplit=1)[1]
        lg = lg[lg.index(r"\textbf{3)"):]
    elif vi_tri == "IV.2":
        de = re.split(r"(?:\[\[br\]\]|\\par)\s*(?:\\vspace\{[^}]*\})?\s*2\)\s*", de, maxsplit=1)[1]
        lg = lg[lg.index(r"\textbf{2a)"):]
    lg = re.sub(r"\\textbf\{(\d?[a-c]?\)) \([\d,]+đ\)\}", r"\\textbf{\1}", lg)   # bỏ barem điểm trong lời giải
    lg = re.sub(r"\s*\\hfill\s*\\textit\{\([\d,]+đ\)\}", "", lg)
    c = _spec(so_de, vi_tri)
    nguon = re.sub(r",?\s*Bài [IVX.\d]+$", "", c.get("nguon", "")).strip()
    # tên trường trong spec viết không dấu ("Phuc Tho Ha Noi") ⇒ chỉ giữ loại đề + năm học
    nguon = re.sub(r"\s*—.*?(\(\d{4}–\d{4}\))", r" \1", nguon).replace("&", r"\&")
    return {"de": de.strip(), "loi_giai": lg.strip(), "hinh": None if vi_tri != "V" else b.get("figure"),
            "nguon": nguon, "goc": f"Đề thi thử số {so_de:02d} · {vi_tri}"}


def _hinh(h: dict | None) -> str:
    if not h or not (h.get("tikz") or h.get("image")):
        return ""
    w = min(float(h.get("width") or 0.45), 0.5)
    noi = h["tikz"] if h.get("tikz") else rf"\includegraphics[width=\linewidth]{{{h['image']}}}"
    cap = rf"\par\vspace{{2pt}}{{\sffamily\scriptsize\itshape\color{{muted}}{_texify(h['caption'])}}}" if h.get("caption") else ""
    return (rf"\par\smallskip{{\centering\begin{{minipage}}{{{w:.2f}\linewidth}}\centering"
            rf"\adjustbox{{max width=\linewidth,max totalheight=5cm}}{{{noi}}}{cap}\end{{minipage}}\par}}")


def _the_bai(k: int, b: dict, dap_an: bool) -> str:
    nguon = rf"\hfill{{\sffamily\scriptsize\color{{muted}}{_texify(b['nguon'])}}}" if b["nguon"] else ""
    s = (rf"\par\medskip\noindent{{\sffamily\bfseries\color{{brand}}Bài {k}.}}{nguon}\par\nopagebreak\smallskip"
         rf"\noindent {_texify(b['de'])}{_hinh(b['hinh'])}")
    if dap_an:
        s += (rf"\par\smallskip\begin{{loigiaibox}}{_texify(b['loi_giai'])}\end{{loigiaibox}}")
    return s


def _dau_nhom(ma: str, ys: list[str], ten: str) -> str:
    return (rf"\noindent\colorbox{{brand}}{{\makebox[\dimexpr\linewidth-2\fboxsep][l]{{\sffamily\bfseries\color{{white}}"
            rf"\strut Luyện lại ý {', '.join(ys)}\hfill\mdseries {_texify(ten)}}}}}\par")


PREAMBLE = r"""
((* include "preamble/_fonts.tex.j2" *))
((* include "preamble/_colors.tex.j2" *))
((* include "preamble/_macros.tex.j2" *))
\setlength{\parindent}{0pt}\setlength{\parskip}{3pt}
\usepackage{setspace}\setstretch{1.12}
\usepackage{tcolorbox}\usepackage{needspace}
\newtcolorbox{loigiaibox}{colback=brand!4,colframe=brand!35,boxrule=0.5pt,arc=2pt,left=6pt,right=6pt,top=4pt,bottom=4pt,
  breakable,title={\sffamily\bfseries\small Lời giải},fonttitle=\color{white},coltitle=white,colbacktitle=brand!80}
\tcbuselibrary{breakable}
"""


def _tex(nhom, dap_an: bool, cat: bool) -> str:
    env, tokens = _env(dap_an), load_tokens()
    pre = env.from_string(PREAMBLE).render(**tokens)
    if cat:   # mỗi nhóm một trang cắt khít, bề ngang 180mm
        head = (r"\documentclass[11pt]{article}\usepackage[paperwidth=200mm,paperheight=1200mm,margin=10mm]{geometry}"
                + pre + r"\usepackage[active,tightpage]{preview}\setlength\PreviewBorder{1.5mm}\pagestyle{empty}")
        body = "".join(rf"\begin{{preview}}\begin{{minipage}}{{180mm}}{_dau_nhom(m, ys, t)}"
                       + "".join(_the_bai(k + 1, b, dap_an) for k, b in enumerate(bs)) + r"\end{minipage}\end{preview}"
                       for m, ys, t, bs in nhom)
    else:     # bản trọn bộ A4 để lưu/in
        title = "ĐÁP ÁN PHIẾU LUYỆN LẠI" if dap_an else "PHIẾU LUYỆN LẠI"
        head = (r"\documentclass[11pt]{article}\usepackage[a4paper,margin=15mm,footskip=8mm]{geometry}" + pre
                + r"\pagestyle{plain}")
        body = (rf"{{\centering{{\sffamily\bfseries\LARGE\color{{brand}}{title}}}\par\smallskip"
                r"{\sffamily\large\color{ink}Đề thi thử vào 10 -- Lần 1 \textbullet{} MathTech}\par}\bigskip"
                r"{\small\color{muted}Mỗi ý của đề có 2 bài cùng dạng. Học sinh làm các nhóm ứng với ý bị mất điểm "
                r"(phiếu nhận xét đã ghi rõ). Ý vận dụng cao (IV.2c, Bài V) chỉ giao khi tổng điểm từ 6,5 trở lên.}\par\medskip"
                + "".join(rf"\par\bigskip\needspace{{10\baselineskip}}{_dau_nhom(m, ys, t)}" + "".join(_the_bai(k + 1, b, dap_an) for k, b in enumerate(bs))
                          for m, ys, t, bs in nhom))
    return head + r"\begin{document}" + body + r"\end{document}"


def _build(tex: str, dich: Path) -> None:
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "a.tex"
        p.write_text(tex, encoding="utf-8")
        for _ in range(2):
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "a.tex"], cwd=td,
                               capture_output=True, text=True)
            if r.returncode:
                log = (Path(td) / "a.log").read_text(errors="ignore")
                i = log.find("\n!")
                raise SystemExit(f"xelatex lỗi ({dich.name}):\n{log[i:i + 1500] if i >= 0 else r.stdout[-1500:]}")
        dich.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(Path(td) / "a.pdf", dich)


def main() -> None:
    nhom = []
    for ma, ys, ten, nguon in NHOM:
        bs = [_bai_cd(a, b) if loai == "cd" else _bai_de(a, b) for loai, a, b in nguon]
        nhom.append((ma, ys, ten, bs))
    _build(_tex(nhom, False, True), APP / "luyen-lan-1.pdf")
    _build(_tex(nhom, False, False), OUT / "Toan9-Thi-thu-lan-1-Phieu-luyen-lai-HS.pdf")
    _build(_tex(nhom, True, False), OUT / "Toan9-Thi-thu-lan-1-Phieu-luyen-lai-Dap-an.pdf")
    meta = {"de": "Đề thi thử vào 10 – Lần 1", "pdf": "data/luyen-lan-1.pdf", "vdc": sorted(VDC), "nguong_vdc": 6.5,
            "nhom": [{"ma": m, "trang": i, "y": ys, "ten": t, "bai": [b["goc"] for b in bs]}
                     for i, (m, ys, t, bs) in enumerate(nhom)]}
    (APP / "luyen-lan-1.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "NGUON.txt").write_text(
        "Dựng ngoài engine bằng scripts/phieu_luyen_lai_thi_thu_lan1.py (chạy lại script để build lại).\n"
        "Bài chép nguyên văn từ 12 chuyên đề ôn vào 10 (lop-c) và bộ 20 đề thi thử vào 10.\n", encoding="utf-8")
    for m, ys, t, bs in nhom:
        print(m, ",".join(ys), "←", " | ".join(b["goc"] for b in bs))


if __name__ == "__main__":
    main()
