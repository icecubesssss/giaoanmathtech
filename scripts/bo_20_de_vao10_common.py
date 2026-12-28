#!/usr/bin/env python3
"""Khung dùng chung cho Bộ 20 Đề thi thử vào lớp 10 môn Toán (Chuẩn Sở GD&ĐT Hà Nội).

Mỗi đề số NN (01..20) chỉ cần 1 script `scripts/de_vao10_so_NN.py` khai báo `DATA`
và gọi `xuat_de(so_de=NN, D=DATA)` từ module này.

Đảm bảo tự động:
  - Tổng điểm đúng 10,00đ (Bài I: 1,5 · Bài II: 1,5 · Bài III: 2,5 · Bài IV: 4,0 · Bài V: 0,5).
  - Loại bỏ dấu ⇔ khỏi lời giải (`bo_tuong_duong`).
  - Bảng ma trận dùng bề rộng an toàn (<= 15.5cm) tránh Overfull \hbox.
  - Chuẩn eyebrow, footer "--- HẾT ---" và "Cán bộ coi thi không giải thích gì thêm."
  - Xuất 2 file JSON vào `inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10/de-NN/`.
"""
from __future__ import annotations

import json
import math
import re as _re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "inputs/seeds/lop-9/bo-20-de-thi-thu-vao-10"
SPEC_PATH = OUT_ROOT / "spec-20-de.json"
BR = " [[br]] "
KIND = ["review", "concept", "practice1", "practice2", "reflection"]
BAREM_BAI = [1.5, 1.5, 2.5, 4.0, 0.5]


def d(x: float) -> str:
    """Định dạng điểm kiểu Việt Nam: 0.25 -> '0,25', 1.0 -> '1,0'."""
    s = f"{x:g}".replace(".", ",")
    return s if "," in s else s + ",0"


def st(text: str, diem: float | None = None) -> str:
    return text + (f" \\hfill \\textit{{({d(diem)}đ)}}" if diem else "")


def bo_tuong_duong(t: str) -> str:
    """Cắt mọi dấu \\Leftrightarrow ngoài môi trường \\begin...\\end thành xuống dòng [[br]]."""
    out = []
    for seg in _re.split(r"(\$[^$]*\$)", t):
        if not (seg.startswith("$") and seg.endswith("$") and len(seg) > 1):
            out.append(seg)
            continue
        m = seg[1:-1]
        parts, depth, env, last, i = [], 0, 0, 0, 0
        while i < len(m):
            if m.startswith("\\begin", i):
                env += 1
            elif m.startswith("\\end", i):
                env -= 1
            c = m[i]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            elif depth == 0 and env == 0 and m.startswith("\\Leftrightarrow", i):
                parts.append(m[last:i])
                i += len("\\Leftrightarrow")
                last = i
                continue
            i += 1
        parts.append(m[last:])
        parts = [p.strip() for p in parts if p.strip()]
        out.append(BR.join("$" + p + "$" for p in parts))
    s = "".join(out).strip()
    return _re.sub(r"^(?:\s*\[\[br\]\]\s*)+", "", s)


def y(nhan: str, diem: float | None, steps: list) -> str:
    than = BR.join(bo_tuong_duong(st(*s) if isinstance(s, tuple) else s) for s in steps)
    if nhan and diem is not None:
        return f"\\textbf{{{nhan} ({d(diem)}đ)}}" + BR + than
    if nhan:
        return f"\\textbf{{{nhan}}}" + BR + than
    return than


def vg(P: tuple[float, float], Q: tuple[float, float], R: tuple[float, float], s: float = 0.18) -> str:
    """Kí hiệu góc vuông tại Q giữa QP và QR."""
    (px, py), (qx, qy), (rx, ry) = P, Q, R
    u = (px - qx, py - qy)
    lu = math.hypot(*u)
    u = (u[0] / lu * s, u[1] / lu * s)
    v = (rx - qx, ry - qy)
    lv = math.hypot(*v)
    v = (v[0] / lv * s, v[1] / lv * s)
    return (
        f"\\draw[line width=0.55pt] ({qx+u[0]:.3f},{qy+u[1]:.3f})"
        f"--({qx+u[0]+v[0]:.3f},{qy+u[1]+v[1]:.3f})"
        f"--({qx+v[0]:.3f},{qy+v[1]:.3f});"
    )


def hinh_draw(
    pts: dict[str, tuple[float, float, str]],
    segs: list[tuple[str, str]],
    extra: str = "",
    scale: float = 1.0,
    dashed: list[tuple[str, str]] = (),
) -> str:
    s = f"\\begin{{tikzpicture}}[scale={scale},line width=0.85pt]\n"
    for k, (x, yy, _pos) in pts.items():
        s += f"  \\coordinate ({k}) at ({x:.3f},{yy:.3f});\n"
    for a, b in segs:
        s += f"  \\draw ({a})--({b});\n"
    for a, b in dashed:
        s += f"  \\draw[dashed] ({a})--({b});\n"
    if extra:
        s += extra + "\n"
    for k, (_x, _yy, pos) in pts.items():
        s += f"  \\fill ({k}) circle (1.5pt);\\node[{pos}] at ({k}) {{${k}$}};\n"
    return s + "\\end{tikzpicture}"


def bang_mt(rows: list[tuple]) -> tuple[str, float]:
    """Bảng ma trận an toàn bề rộng (tổng <= 14.8cm, gồm đệm <= 16.5cm)."""
    s = (
        "\\par\\begin{center}\\footnotesize\\linespread{1}\\selectfont"
        "\\renewcommand{\\arraystretch}{1.25}\n"
        "\\begin{tabular}{|p{1.2cm}|p{5.0cm}|p{1.3cm}|p{1.1cm}|p{4.6cm}|}\n\\hline\n"
        "\\textbf{Câu} & \\textbf{Nội dung / Dạng toán} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Nguồn đề (Hà Nội)} \\\\ \\hline\n"
    )
    tong = 0.0
    for cau, nd, muc, diem, nguon in rows:
        tong += diem
        s += f"{cau} & {nd} & {muc} & {d(diem)} & {nguon} \\\\ \\hline\n"
    s += f"\\multicolumn{{3}}{{|r|}}{{\\textbf{{Tổng cộng (120 phút)}}}} & \\textbf{{{d(tong)}}} & \\textbf{{Chuẩn Sở GD\\&ĐT Hà Nội}} \\\\ \\hline\n"
    s += "\\end{tabular}\\end{center}"
    return s, round(tong, 2)


def bang_muc(rows: list[tuple]) -> str:
    cnt = {"NB": 0.0, "TH": 0.0, "VD": 0.0, "VDC": 0.0}
    for _cau, _nd, muc, diem, _nguon in rows:
        m = muc.strip().upper()
        if m in cnt:
            cnt[m] += diem
    s = (
        "\\par\\begin{center}\\footnotesize\\linespread{1}\\selectfont"
        "\\renewcommand{\\arraystretch}{1.25}\n"
        "\\begin{tabular}{|p{2.4cm}|p{2.4cm}|p{2.4cm}|p{2.4cm}|p{2.4cm}|}\n\\hline\n"
        "\\textbf{Nhận biết} & \\textbf{Thông hiểu} & \\textbf{Vận dụng} & \\textbf{Vận dụng cao} & \\textbf{Tổng} \\\\ \\hline\n"
        f"{d(cnt['NB'])}đ ({cnt['NB']*10:.0f}\\%) & {d(cnt['TH'])}đ ({cnt['TH']*10:.0f}\\%) & "
        f"{d(cnt['VD'])}đ ({cnt['VD']*10:.0f}\\%) & {d(cnt['VDC'])}đ ({cnt['VDC']*10:.0f}\\%) & \\textbf{{10,0đ (100\\%)}} \\\\ \\hline\n"
        "\\end{tabular}\\end{center}"
    )
    return s


def de_json(so_de: int, D: dict) -> dict:
    so = f"{so_de:02d}"
    stages = []
    assert len(D["bai"]) == 5, f"Đề {so} phải có đúng 5 bài (Bài I..V)"
    for i, b in enumerate(D["bai"]):
        diem_bai = round(sum(r[3] for r in b["mt"]), 2)
        assert abs(diem_bai - BAREM_BAI[i]) < 1e-6, (
            f"Đề {so} {b['label']} có tổng điểm {diem_bai} != chuẩn {BAREM_BAI[i]}"
        )
        if b.get("figure") and b.get("hinh_da"):
            hinh_circle = "\\begin{center}\\adjustbox{max width=0.60\\linewidth}{" + b["hinh_da"] + "}\\end{center}"
            if len(b["dap_an"]) > 1:
                sol = b["dap_an"][0] + BR + hinh_circle + "\n" + BR.join(b["dap_an"][1:])
            else:
                sol = hinh_circle + "\n" + BR.join(b["dap_an"])
        else:
            sol = BR.join(b["dap_an"])
            if b.get("hinh_da"):
                sol = "\\begin{center}\\adjustbox{max width=0.60\\linewidth}{" + b["hinh_da"] + "}\\end{center}\n" + sol

        blk = dict(
            type="problem",
            label=b["label"],
            level=b.get("level", 2),
            statement=b["statement"],
            tier="onclass",
            solution=sol,
        )
        if b.get("figure"):
            blk["figure"] = b["figure"]
        blocks = [blk]
        if b.get("ngat_truoc"):
            blocks.insert(0, dict(type="para", text="\\newpage"))
        elif b["label"] == "Bài IV.":
            blocks.insert(0, dict(type="para", text="\\stageneedspace{5.5cm}"))
        if i == len(D["bai"]) - 1:
            blocks.append(
                dict(
                    type="para",
                    text=(
                        "\\begin{center}\\textbf{--- HẾT ---}\\\\[2pt]"
                        "\\textit{\\footnotesize Cán bộ coi thi không giải thích gì thêm.}\\end{center}"
                    ),
                )
            )
        stages.append(dict(kind=KIND[i], number=i + 1, title="", blocks=blocks))

    return dict(
        slug=f"de-thi-thu-vao-10-so-{so}",
        title=f"Đề thi thử vào lớp 10 — Số {so} (120 phút)",
        eyebrow=f"LỚP 9 • ĐỀ THI THỬ VÀO 10 SỐ {so}",
        grade_label="Lớp 9",
        class_tier="",
        theme="de_thi",
        trinh_bay=D.get("trinh_bay", ""),
        stages=stages,
    )


def mt_json(so_de: int, D: dict) -> dict:
    so = f"{so_de:02d}"
    stages = []
    rows = [r for b in D["bai"] for r in b["mt"]]
    s_mt, tong_d = bang_mt(rows)
    assert abs(tong_d - 10.0) < 1e-6, f"Đề {so} tổng điểm ma trận = {tong_d} != 10,0"
    s_muc = bang_muc(rows)

    b1 = [
        dict(
            type="para",
            text=f"\\textbf{{MA TRẬN ĐỀ THI THỬ VÀO LỚP 10 SỐ {so} (120 PHÚT — CHUẨN SỞ GD\\&ĐT HÀ NỘI)}}"
            + BR
            + s_mt,
        ),
        dict(type="para", text=s_muc),
        dict(
            type="para",
            text=D.get(
                "gioi_thieu",
                f"Đề thi thử số {so} bám sát cấu trúc, barem và độ khó của đề thi chính thức Sở GD\\&ĐT Hà Nội (GDPT 2018).",
            )
            + BR
            + "\\textbf{Quy tắc chấm thi chuẩn Sở:} Mỗi bước biến đổi được tính điểm thành phần bên phải dòng; không dùng dấu tương đương; bài hình phải chứng minh tam giác đồng dạng trước khi suy ra hệ thức tích; vẽ sai hình hoặc không vẽ hình không chấm điểm.",
        ),
    ]
    stages.append(dict(kind="review", number=1, title=f"Ma trận Đề thi thử số {so}", blocks=b1))

    grp = [
        ("Đáp án Bài I và Bài II", [0, 1]),
        ("Đáp án Bài III", [2]),
        ("Đáp án Bài IV", [3]),
        ("Đáp án Bài V và biểu điểm", [4]),
    ]
    for j, (ti, idxs) in enumerate(grp, 2):
        blocks = []
        for i in idxs:
            b = D["bai"][i]
            diem = sum(r[3] for r in b["mt"])
            tieu_de = f"\\textbf{{{b['label'].upper().replace('.', '')} ({d(diem)} điểm).}}"
            blocks.append(dict(type="para", text=tieu_de))
            if b.get("figure") and b.get("hinh_da"):
                cap1 = b["figure"].get("caption", "Minh hoạ Bài IV.1")
                blocks.append(dict(type="figure", tikz=b["figure"]["tikz"], width="0.48\\linewidth", caption=cap1))
                for a in b["dap_an"][:1]:
                    blocks.append(dict(type="para", text=a))
                blocks.append(dict(type="figure", tikz=b["hinh_da"], width="0.62\\linewidth"))
                for a in b["dap_an"][1:]:
                    blocks.append(dict(type="para", text=a))
            else:
                if b.get("hinh_da"):
                    blocks.append(dict(type="figure", tikz=b["hinh_da"], width="0.62\\linewidth"))
                if b.get("figure"):
                    blocks.append(dict(type="figure", tikz=b["figure"]["tikz"], width="0.48\\linewidth"))
                for a in b["dap_an"]:
                    blocks.append(dict(type="para", text=a))
            if b.get("note"):
                blocks.append(dict(type="para", text="\\textit{\\footnotesize Lưu ý chấm: " + b["note"] + "}"))
        if j == 5:
            bd = BR.join(
                f"\\textbf{{{b['label']} ({d(sum(r[3] for r in b['mt']))}đ):}} "
                + " $-$ ".join(f"{r[0]} ({d(r[3])}đ)" for r in b["mt"])
                for b in D["bai"]
            )
            blocks.append(dict(type="para", text="\\textbf{BIỂU ĐIỂM TỔNG HỢP}" + BR + bd))
            blocks.append(
                dict(
                    type="para",
                    text="\\textbf{Tổng: 10,0 điểm.} Điểm toàn bài làm tròn đến $0{,}25$ điểm. Học sinh giải theo cách khác đúng vẫn cho điểm tối đa từng phần.",
                )
            )
        stages.append(dict(kind=KIND[j - 1], number=j, title=ti, blocks=blocks))

    return dict(
        slug=f"ma-tran-dap-an-de-thi-thu-vao-10-so-{so}",
        title=f"Ma trận đề và đáp án chi tiết — Đề thi thử vào 10 số {so}",
        eyebrow=f"TÀI LIỆU GIÁO VIÊN • LỚP 9 • ĐỀ THI THỬ SỐ {so}",
        grade_label="Lớp 9",
        class_tier="",
        theme="de_thi",
        trinh_bay=D.get("trinh_bay", ""),
        stages=stages,
    )


def xuat_de(so_de: int, D: dict) -> tuple[Path, Path]:
    so = f"{so_de:02d}"
    out_dir = OUT_ROOT / f"de-{so}"
    out_dir.mkdir(parents=True, exist_ok=True)
    p_de = out_dir / f"de-thi-thu-vao-10-so-{so}.json"
    p_mt = out_dir / f"ma-tran-dap-an-de-thi-thu-vao-10-so-{so}.json"
    p_de.write_text(json.dumps(de_json(so_de, D), ensure_ascii=False, indent=1), encoding="utf-8")
    p_mt.write_text(json.dumps(mt_json(so_de, D), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ Đã sinh Đề {so}: {p_de.relative_to(ROOT)} & {p_mt.relative_to(ROOT)}")
    return p_de, p_mt
