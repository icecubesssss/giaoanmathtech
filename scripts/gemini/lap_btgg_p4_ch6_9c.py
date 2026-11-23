#!/usr/bin/env python3
"""Lắp kết quả việc Gemini "bớt giàn giáo dần" vào seed Phiếu 4 ch.VI 9C (23/11/2026).

    .venv/bin/python scripts/gemini/lap_btgg_p4_ch6_9c.py [--ghi]

Seed hiện tại là nguồn sự thật: script đọc seed, chèn câu NB mới, thay đề (lắp máy, so khớp ĐỀ MỚI) + lời giải bài cũ,
đổi nhãn, thay ghi chú giáo viên LT1/LT2/Tổng kết, sửa số bài ở mở đầu + đoạn Đích. Chạy lại trên seed đã ghi ⇒ dừng.
Soát: chữ cấm, số thẻ theo đoạn, SymPy kiểm phương trình bậc hai cuối + hai nghiệm + nghiệm cũ/mới trùng nhau.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_btgg_p4_ch6_9c import DOI_NHAN, MOI, SEED, bai_cu, de_moi  # noqa: E402

CAM = re.compile(r"Do đó|do đó|Suy ra|suy ra|Mặt khác|Như vậy|TMĐK|\(TM\)|\(L\)|\\Leftrightarrow|\\Rightarrow|"
                 r"Delta'|\bem\b|các em|nhé|tầng C|khuôn|ĐKXĐ|xác định|chưa cần giải|;")


def kq(v):
    return json.loads((REPO / f"storage/gemini/xong/btgg-p4-ch6-9c-{v}.json").read_text())["ket_qua"]


def tex2sp(s: str, bien: str):
    s = s.replace("\\,", "").replace("{,}", ".").replace(" ", "")
    s = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = s.replace("\\cdot", "*").replace("^", "**")
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
    return parse_expr(s, local_dict={bien: sp.Symbol(bien)},
                      transformations=standard_transformations + (implicit_multiplication_application,)) if s else None


def nghiem(sol: str):
    m = re.findall(r"\$([xt])_1=(?:\\dfrac\{[^$]*?\}\{\d+\}=)?([^$]+)\$, \$[xt]_2=(?:\\dfrac\{[^$]*?\}\{\d+\}=)?([^$]+)\$", sol)
    return m[-1] if m else None


def kiem_pt(nhan: str, sol: str) -> list[str]:
    """PT bậc hai cuối cùng ($…x^2…=0$) có đúng hai nghiệm như dòng 'hai nghiệm'."""
    loi = []
    n = nghiem(sol)
    pts = re.findall(r"\$([^$]*[xt]\^2[^$=]*)=0\$", sol)
    if not n or not pts:
        return [] if nhan in ("Bài 29.",) else [f"{nhan}: không bóc được PT/nghiệm"]
    bien, a, b = n
    pt = tex2sp(pts[-1], bien)
    goc = set(sp.solve(pt, sp.Symbol(bien)))
    dung = {tex2sp(a, bien), tex2sp(b, bien)}
    if goc != dung:
        loi.append(f"{nhan}: PT {pts[-1]} có nghiệm {goc}, lời giải ghi {dung}")
    return loi


def main() -> int:
    ghi = "--ghi" in sys.argv
    seed_p = REPO / SEED
    seed = json.loads(seed_p.read_text())
    cu = bai_cu(seed)
    if "Bài 38." in cu or any(b["label"] == "Bài 2." and b.get("options") for b in cu.values()):
        print("Seed đã lắp rồi — dừng."); return 1
    k_lop, k_btvn = kq("lop"), kq("btvn")
    ra = {b["label"].rstrip(".") + ".": b for b in k_lop["bai"] + k_btvn["bai"]}
    loi: list[str] = []

    # 1. Bài cũ: đề máy lắp (Gemini phải chép nguyên), lời giải mới; soát nghiệm cũ = mới
    moi_cu: dict[str, dict] = {}
    for nhan_cu, nhan_moi in DOI_NHAN.items():
        b = dict(cu[nhan_cu])
        if nhan_cu != "Bài 1.":
            r = ra[nhan_moi]
            de = de_moi(cu, nhan_cu)
            if r["statement"].strip() != de:
                loi.append(f"{nhan_moi}: Gemini đổi đề")
            sol = r["solution"].replace("[[br]]Vậy", "[[br]]\\hspace*{1.4em}Vậy")
            n_cu, n_moi = nghiem(b["solution"]), nghiem(sol)
            if n_cu and n_moi and {tex2sp(n_cu[1], n_cu[0]), tex2sp(n_cu[2], n_cu[0])} != {tex2sp(n_moi[1], n_moi[0]), tex2sp(n_moi[2], n_moi[0])}:
                loi.append(f"{nhan_moi}: nghiệm lệch bản cũ {n_cu} → {n_moi}")
            loi += kiem_pt(nhan_moi, sol)
            vay_cu = re.findall(r"\d+", b["solution"].split("Vậy")[-1])
            vay_moi = re.findall(r"\d+", sol.split("Vậy")[-1])
            if not set(vay_cu) <= set(vay_moi):
                loi.append(f"{nhan_moi}: dòng Vậy mất số {set(vay_cu) - set(vay_moi)}")
            b["statement"], b["solution"] = de, sol
        b["label"] = nhan_moi
        moi_cu[nhan_cu] = b

    # 2. Câu NB mới
    khoi_moi: dict[str, dict] = {}
    for nhan, tier, ht, y in MOI:
        r = ra[nhan]
        b = {"type": "problem", "label": nhan, "level": 1, "tier": tier, "dang_id": "NB2",
             "statement": r["statement"].strip(), "solution": r["solution"].strip(), "hints": []}
        if ht == "tn":
            assert len(r.get("options") or []) == 4, nhan
            b["options"] = r["options"]
            b["answer"] = r["answer"].strip()
            if b["answer"] != y[0][1] or f"Chọn {y[0][1]}." not in b["solution"]:
                loi.append(f"{nhan}: đáp án trắc nghiệm {b['answer']} ≠ {y[0][1]}")
            if b["statement"].count("[NB]") != 1:
                loi.append(f"{nhan}: thẻ trắc nghiệm")
        elif ht == "ds":
            assert len(r.get("dung_sai") or []) == 1, nhan
            b["answer"] = r["answer"].strip()
            if b["statement"] != "[NB] Khẳng định sau đúng hay sai? Vì sao?" or b["answer"] != "Sai" or not b["solution"].startswith("Sai."):
                loi.append(f"{nhan}: Đúng/Sai lệch khuôn")
            # figure_gate so vân tay theo statement: 4 câu Đ/S cùng một câu hỏi ⇒ "bài nhân bản". Dữ kiện lên statement,
            # khẳng định ("Gọi … thì …" + nguồn) ở dung_sai.
            ds = r["dung_sai"][0]
            i = ds.index("Gọi ")
            b["statement"] = f"[NB] {ds[:i].strip()} Khẳng định sau đúng hay sai? Vì sao?"
            b["dung_sai"] = [ds[i:].strip()]
        else:
            if nhan == "Bài 28.":   # thợ viết "Tính thời gian đi." trong câu "Viết … theo $x$" ⇒ đồng nhất động từ
                b["statement"] = re.sub(r"Tính ((?:thời gian|vận tốc)[^.]*)\.", r"Viết \1 theo $x$.", b["statement"])
            if b["statement"].count("[NB]") != len(y):
                loi.append(f"{nhan}: {b['statement'].count('[NB]')} thẻ, sơ đồ {len(y)} ý")
            for i, (_, dap, _) in enumerate(y):
                chu = "abcdefghi"[i]
                dong = next((d for d in b["solution"].split("[[br]]") if d.startswith(f"{chu})")), "")
                chuan = lambda z: re.sub(r"\\dfrac(\d)(\d)", r"\\dfrac{\1}{\2}", z).replace(" ", "")
                cot = [c for c in re.findall(r"\$[^$]+\$", dap) if c != "$^2$"]
                if not all(chuan(c.strip("$")) in chuan(dong) for c in cot):
                    loi.append(f"{nhan} {chu}): lời giải '{dong[:70]}' thiếu {cot}")
        khoi_moi[nhan] = b

    # 3. Chữ cấm (chỉ phần Gemini viết)
    for b in list(khoi_moi.values()) + [moi_cu[n] for n in DOI_NHAN if n != "Bài 1."]:
        for k in ("statement", "solution", "dung_sai"):
            v = b.get(k)
            v = " ".join(v) if isinstance(v, list) else (v or "")
            if k == "statement" and b is not None and b["label"] in [DOI_NHAN[n] for n in DOI_NHAN]:
                continue   # đề gốc giữ nguyên văn
            for m in CAM.finditer(v):
                loi.append(f"{b['label']} {k}: chữ cấm '{m.group(0)}'")
    gv = {k: re.sub(r";\s*(\w)", lambda m: ". " + m.group(1).upper(), v) for k, v in k_lop["ghi_chu_gv"].items()}
    for k, v in gv.items():
        for m in CAM.finditer(v):
            loi.append(f"ghi chú GV {k}: chữ cấm '{m.group(0)}'")

    # 4. Dựng lại các chặng
    for st in seed["stages"]:
        bl = st["blocks"]
        out = []
        for b in bl:
            if b.get("type") == "problem":
                out.append(moi_cu[b["label"]])
                if b["label"] == "Bài 1.":
                    out += [khoi_moi[n] for n in ("Bài 2.", "Bài 3.", "Bài 4.", "Bài 5.")]
            else:
                out.append(b)
                if b.get("type") == "para" and b.get("text", "").startswith("\\textbf{Bài tập về nhà}"):
                    out += [khoi_moi[f"Bài {n}."] for n in range(22, 29)]
        if st["kind"] == "practice2":
            out = [khoi_moi[f"Bài {n}."] for n in range(9, 15)] + out
        st["blocks"] = out
        if st["kind"] in gv and gv[st["kind"]].strip():
            st["teacher_note"] = gv[st["kind"]].strip()
        for b in out:
            if b.get("type") == "opener":
                assert b["text"].count("chính là Bài 11 trong phiếu") == 1
                b["text"] = b["text"].replace("chính là Bài 11 trong phiếu", "chính là Bài 21 trong phiếu")
            if b.get("type") == "para" and b.get("text", "").startswith("\\textbf{Đích của buổi học:} Bài 11"):
                b["text"] = b["text"].replace("Đích của buổi học:} Bài 11", "Đích của buổi học:} Bài 21", 1)

    # 5. Đếm thẻ theo đoạn
    dem = {"onclass": {}, "btvn": {}}
    nhans = []
    for st in seed["stages"]:
        for b in st["blocks"]:
            if b.get("type") == "problem":
                nhans.append(b["label"])
                for t in re.findall(r"\[(NB|TH|VD)\]", b["statement"]):
                    dem[b["tier"]][t] = dem[b["tier"]].get(t, 0) + 1
    if nhans != [f"Bài {i}." for i in range(1, 39)]:
        loi.append(f"thứ tự nhãn lệch: {nhans}")
    print("Số thẻ:", dem, "(TM: trên lớp NB 1+31, TH 8, VD 2 · BTVN NB 26, TH 8, VD 2)")
    print("Ghi chú Gemini:", k_lop.get("ghi_chu"), "|", k_btvn.get("ghi_chu"))
    if loi:
        print("LỖI:"); [print("  -", x) for x in loi]
        return 1
    print("Soát sạch.")
    if ghi:
        seed_p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", seed_p.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
