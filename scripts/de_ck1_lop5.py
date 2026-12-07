#!/usr/bin/env python3
"""Sinh 3 ĐỀ ÔN TẬP + 3 ĐỀ CHÍNH THỨC cuối HK1 Toán 5 (KNTT) chuẩn CV 6950/SGDĐT-GDTrH-GDTH (04/12/2026).

Khung + kế hoạch câu: scripts/ck1_lop5_ke_hoach.py (8 câu Phần I đủ 3 dạng + 4 bài Tự luận = 10,0đ, 40 phút, 50-30-20).
Nội dung từng ô do Gemini Hydrogen soạn (scripts/gemini/viec_de_ck1_lop5_6950.py), kiểm định và gom vào scripts/ck1_lop5_de.json.

    .venv/bin/python scripts/de_ck1_lop5.py --gom     # gom storage/gemini/xong/de5-6950-*.json → scripts/ck1_lop5_de.json
    .venv/bin/python scripts/de_ck1_lop5.py           # dựng 12 seed vào inputs/seeds/lop-5/de-cuoi-ki-1/
"""
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from ck1_lop5_ke_hoach import DE as KH, DIEM, MUC, MUC_DIEM, PHUT  # noqa: E402

DIR = ROOT / "inputs/seeds/lop-5/de-cuoi-ki-1"
BG = ROOT / "inputs/refs/ngan-hang-sheet/tieu-hoc/lop-5/ban-ghi"
DATA = ROOT / "scripts/ck1_lop5_de.json"
KHUNG = json.loads((ROOT / "config/khung-phan-dang/tieu-hoc-lop-5-kntt.json").read_text(encoding="utf-8"))
BASE = json.loads((ROOT / "inputs/seeds/lop-3/de-cuoi-ki-1/de-on-tap-cuoi-ki-1-so-1.json").read_text(encoding="utf-8"))
SKEL_MT = json.loads((ROOT / "inputs/seeds/lop-3/de-cuoi-ki-1/ma-tran-va-dap-an-on-tap-cuoi-ki-1-so-1.json").read_text(encoding="utf-8"))
NAM = "NĂM HỌC 2026 – 2027"

BANK = {f.stem[3:]: json.loads(f.read_text(encoding="utf-8")) for f in sorted(BG.glob("l5-*.json"))}
CK1 = [k for k in BANK if k.startswith("ck1-")]
TEN_DANG = {d["ma"]: d["ten"] for d in KHUNG["dang"]}
TEN_CD = {c["so"]: c["ten"] for c in KHUNG["chu_de"]}
TEN = {"on1": "Đề ôn số 1", "on2": "Đề ôn số 2", "on3": "Đề ôn số 3", "ct1": "Đề 1", "ct2": "Đề 2", "ct3": "Đề 3"}


def cau(ref):
    de, c = ref.split("#")
    return next(x for x in BANK[de]["cau"] if x["cau"] == c)


def nguon(ref):
    de, c = ref.split("#")
    if de == "tt-2526-kntt":
        return f"Đề ôn tập/KT HK1 Toán 5 KNTT 2025-2026, mã {c}"
    g = BANK[de].get("ghi_chu_de", "")
    m = re.search(r"(Trường\s+)?(Tiểu học|TH&THCS|PTDTBT TH&THCS|TH)\s+([^,.;(]+)", g)
    truong = ("TH " + m.group(3).strip()) if m else de.split("-")[-1]
    if "myanhung" in de:
        truong = "TH xã Mỹ An Hưng, Đồng Tháp"
    ky = "CK1" if de.startswith("ck1") else "GK1"
    nam = "20" + de.split("-")[1][:2] + "-20" + de.split("-")[1][2:]
    return f"Đề {ky} {truong} {nam}, câu {c}".replace("&", "\\&")


# ------------------------------------------------------------------ dựng câu
def ops(opts):
    n = 4 if max(len(re.sub(r"\\[a-z]+|[{}$]", "", o)) for o in opts) <= 16 else (2 if max(len(o) for o in opts) <= 60 else 1)
    w = {4: "3.9cm", 2: "7.9cm", 1: "15.8cm"}[n]
    cells = [f"{{\\raggedright \\textbf{{{'ABCD'[i]}.}} {o}}}" for i, o in enumerate(opts)]
    rows = [" & ".join(cells[i:i + n]) for i in range(0, len(cells), n)]
    return "\\par\\noindent{\\setlength{\\tabcolsep}{3pt}\\begin{tabular}{@{}" + f"p{{{w}}}" * n + "@{}}" + " \\tabularnewline[2pt] ".join(rows) + "\\end{tabular}}"


def fig(text, tikz, w=0.62):
    return (f"\\par\\noindent\\begin{{minipage}}[c]{{{w}\\linewidth}}\\raggedright {text}\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[c]{{{0.97 - w:.2f}\\linewidth}}\\centering {tikz}\\end{{minipage}}")


def cot(ys, n, chu=True):
    w = {2: "7.9cm", 4: "3.9cm", 1: "15.8cm"}[n]
    cells = [(f"\\textbf{{{'abcd'[i]})}} " if chu else "") + y for i, y in enumerate(ys)]
    rows = [" & ".join(cells[i:i + n]) for i in range(0, len(cells), n)]
    return "\\par\\noindent\\begin{tabular}{@{}" + f"p{{{w}}}" * n + "@{}}" + " \\\\[6pt] ".join(rows) + "\\end{tabular}"


def so(x):
    return f"{x:g}".replace(".", ",")


def than(o, q):
    """Thân câu (statement) theo hình thức. Câu có hình: chỉ lời dẫn đặt cạnh hình, ý/phương án xuống dưới."""
    dau = q["de_bai"].strip()
    if q.get("tikz"):
        dau = fig(dau, q["tikz"], 0.58 if o.startswith("B") else 0.62)
    ys = q.get("y") or []
    if o == "B1":
        return dau + cot([f"${y.strip('$')}$" for y in ys], 4)
    if o in ("B2", "B3", "B4") and ys:
        return dau + cot(ys, 1)
    if q["hinh_thuc"] == "TN":
        return dau + ops(q["phuong_an"])
    if q["hinh_thuc"] == "Đ-S":
        return dau + "".join(f"\\par\\noindent {'abcd'[i]}) {y} \\hfill $\\square$" for i, y in enumerate(ys))
    if q["hinh_thuc"] == "Điền" and ys:
        return dau + cot(ys, 2 if all(len(y) < 42 for y in ys) else 1)
    return dau + (cot(ys, 1) if ys else "")


def nguon_nhom(refs):
    nhom = {}
    khac = []
    for r in refs:
        s = nguon(r)
        if ", câu " in s:
            pre, cau_so = s.split(", câu ", 1)
            nhom.setdefault(pre, []).append(cau_so)
        else:
            khac.append(s)
    parts = [f"{pre}, câu {', '.join(cs)}" for pre, cs in nhom.items()] + khac
    return "; ".join(parts)


def lam_cau(k, o, q, so_cau):
    refs = next(r for oo, r, _ in KH[k] if oo == o)
    nhan = f"Câu {so_cau}." if o.startswith("C") else f"Bài {o[1]}."
    src = nguon_nhom(refs)
    g = (q.get("doi_so_voi_goc") or "").lower()
    ht = q["hinh_thuc"]
    nhan_doi = []
    if ht == "TN" and any(w in g for w in ("chuyển", "đổi", "bổ sung", "thêm")):
        if "phương án" in g and "trắc nghiệm" not in g:
            nhan_doi.append("thêm phương án nhiễu")
        else:
            nhan_doi.append("chuyển sang trắc nghiệm")
    elif ht == "Điền" and any(w in g for w in ("chuyển", "đổi", "ghép", "từ")):
        nhan_doi.append("chuyển sang điền khuyết")
    elif ht == "Đ-S" and any(w in g for w in ("chuyển", "đổi", "từ", "thành", "bổ sung")):
        nhan_doi.append("chuyển sang Đúng–Sai")
    elif ht == "TL" and "tách" in g:
        nhan_doi.append("tách ý")
    if "thang điểm" in g or "đổi điểm" in g:
        nhan_doi.append("đổi điểm")
    if nhan_doi:
        src += " (" + ", ".join(dict.fromkeys(nhan_doi)) + ")"
    return {"blk": {"type": "problem", "label": nhan, "level": MUC[o],
                    "statement": f"\\textbf{{({so(DIEM[o])} điểm)}} " + than(o, q),
                    "answer": q["dap_an"], "solution": q["loi_giai"] + f" [[br]] \\textit{{(Nguồn: {src}.)}}",
                    "tier": "onclass"}, "o": o, "refs": refs, "diem": DIEM[o], "nguon": src}


# ------------------------------------------------------------------ trang
def slug_de(k):
    return f"de-on-tap-cuoi-ki-1-so-{k[2:]}" if k.startswith("on") else f"de-kiem-tra-cuoi-ki-1-de-{k[2:]}"


def slug_mt(k):
    return f"ma-tran-va-dap-an-on-tap-so-{k[2:]}" if k.startswith("on") else f"ma-tran-va-dap-an-cuoi-ki-1-de-{k[2:]}"


P1 = {"on1": 5, "on2": 5, "on3": 6, "ct1": 5, "ct2": 6, "ct3": 6}  # số câu TN trang 1 (soát PDF rồi chỉnh)
OLY = {"B1": 7, "B2": 5, "B3": 6, "B4": 6}


def dung_de(k, qs):
    b = {q["o"]: q["blk"] for q in qs}
    on = k.startswith("on")
    d = copy.deepcopy(BASE)
    d.update({"slug": slug_de(k), "grade_label": "Lớp 5",
              "title": (f"Đề ôn tập cuối học kì I — {TEN[k]} (40 phút)" if on else f"Đề kiểm tra cuối học kì I — {TEN[k]} (40 phút)"),
              "eyebrow": ("ĐỀ ÔN TẬP" if on else "ĐỀ KIỂM TRA ĐỊNH KÌ") + f" CUỐI HỌC KÌ I · TOÁN 5 · {NAM}"})
    s = d["stages"]
    the = s[0]["blocks"][0]
    np_ = {"type": "para", "text": "\\newpage"}
    tn = [q["blk"] for q in qs[:8]]
    p1 = P1[k]
    h1 = {"type": "para", "text": "\\textbf{PHẦN I. TRẮC NGHIỆM (4,0 điểm).} \\textit{Khoanh vào chữ cái đặt trước câu trả lời đúng hoặc làm theo yêu cầu.}\\par\\vspace{3pt}"}
    s[0]["blocks"] = [the, h1] + tn[:p1] + [np_]
    s[0]["teacher_note"] = f"Trang 1: khung Điểm, Câu 1 đến Câu {p1}."
    s[1]["blocks"] = tn[p1:] + [{"type": "para", "text": "\\par\\vspace{4pt}\\noindent\\textbf{PHẦN II. TỰ LUẬN (6,0 điểm)}"}, b["B1"],
                                {"type": "writelines", "variant": "oly", "count": OLY["B1"]},
                                {"type": "para", "text": "\\centerline{\\textit{\\footnotesize (Học sinh đặt tính thẳng cột và làm bài vào khung ô ly trên)}}"}, np_]
    s[1]["teacher_note"] = f"Trang 2: Câu {p1 + 1} đến Câu 8, Bài 1 đặt tính (ô ly)."
    s[2]["blocks"] = [b["B2"], {"type": "writelines", "variant": "oly", "count": OLY["B2"]},
                      b["B3"], {"type": "writelines", "variant": "oly", "count": OLY["B3"]}]
    s[2]["teacher_note"] = "Trang 3: Bài 2 tính/biểu thức, Bài 3 bài toán thực tế (ô ly)."
    s[3]["blocks"] = [np_, b["B4"], {"type": "writelines", "variant": "oly", "count": OLY["B4"]}]
    s[3]["teacher_note"] = "Trang 4: Bài 4 bài toán tư duy, phiếu tự kiểm tra."
    r = s[4]["blocks"]
    kiem = ("$\\square$ Đã ghi đủ Họ tên, Lớp ở Trang 1 & $\\square$ Đã làm đủ 8 câu Phần I \\\\\n"
            "$\\square$ Đã đặt tính thẳng cột, thẳng dấu phẩy (Bài 1) & $\\square$ Đã tính cẩn thận từng bước (Bài 2) \\\\\n"
            "$\\square$ Bài 3 có câu lời giải, phép tính, đơn vị, đáp số & $\\square$ Đã kiểm tra lại Bài 4 trước khi nộp")
    head_box = r[0]["text"].split("\\begin{tabular}")[0].replace("Em tự đánh dấu", "Học sinh tự đánh dấu")
    r[0] = dict(r[0], text=head_box + "\\begin{tabular}{p{7.5cm}p{7.5cm}}\n" + kiem + "\n\\end{tabular}\n\\end{tcolorbox}")
    if len(r) > 1:
        r[1] = dict(r[1], text="\\par\\vspace{8pt}\n\\nopagebreak\\centerline{\\textbf{--- HẾT ---}}\n\\par\\vspace{3pt}\n\\centerline{\\textit{\\footnotesize Học sinh kiểm tra lại bài làm trước khi nộp.}}")
    (DIR / f"{slug_de(k)}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


# ------------------------------------------------------------------ ma trận
def pct(refs):
    dang = cau(refs[0])["dang"]
    co = sum(1 for de in CK1 if any(x["dang"] == dang for x in BANK[de]["cau"]))
    return round(100 * co / len(CK1)), dang


def tab(rows, head, cols):
    out = ["\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{0.95}\\setlength{\\tabcolsep}{3.5pt}", "\\begin{tabular}{" + cols + "}", "\\hline",
           " & ".join(f"\\textbf{{{h}}}" for h in head) + " \\tabularnewline \\hline"]
    out += [" & ".join(map(str, r)) + " \\tabularnewline \\hline" for r in rows]
    return "\n".join(out + ["\\end{tabular}", "\\end{center}"])


def dung_ma_tran(k, qs):
    on = k.startswith("on")
    ten_t = f"Đề ôn tập cuối học kì I — {TEN[k]}" if on else f"Đề kiểm tra cuối học kì I — {TEN[k]}"
    rows, tong, cds = [], {1: [0, 0.0], 2: [0, 0.0], 3: [0, 0.0]}, {}
    for q in qs:
        o, refs = q["o"], q["refs"]
        c0 = cau(refs[0])
        bais = sorted({cau(r).get("bai") for r in refs if cau(r).get("bai")})
        p, dg = pct(refs)
        ten_dg = TEN_DANG[dg]
        if o == "B1":
            ten_dg = "Cộng, trừ, nhân, chia số thập phân (đặt tính rồi tính)"
        elif o == "C5" and on:
            ten_dg = "Đổi đơn vị đo diện tích (km$^2$, ha, m$^2$) và độ dài/khối lượng"
        elif o == "C6" and not on:
            ten_dg = "Diện tích hình tam giác, hình thang"
            bais = sorted(set(bais) | {25, 26})
        md = MUC_DIEM[o]
        if len(md) == 1:
            m_only = next(iter(md))
            muc_str = f"M{m_only} -- {so(q['diem'])}đ"
            tong[m_only][0] += 1
            tong[m_only][1] += q["diem"]
        else:
            muc_str = " + ".join(f"M{m} ({so(v)}đ)" for m, v in sorted(md.items()))
            for m, v in md.items():
                tong[m][0] += 1
                tong[m][1] += v
        rows.append([q["blk"]["label"].rstrip("."), f"{ten_dg} (Bài " + ", ".join(map(str, bais)) + ")",
                     muc_str, f"{so(PHUT[o])}′", f"{p}\\%", "\\tiny " + q["nguon"]])
        cd = c0.get("cd") or 0
        cds.setdefault(cd, [0, 0.0])
        cds[cd][0] += 1
        cds[cd][1] += q["diem"]
    assert abs(tong[1][1] - 5.0) < 1e-9 and abs(tong[2][1] - 3.0) < 1e-9 and abs(tong[3][1] - 2.0) < 1e-9, (k, tong)
    rows_m = [[f"Mức {m}", c, so(dd) + "đ", f"{round(dd * 10)}\\%"] for m, (c, dd) in tong.items()]
    rows_cd = [[f"CĐ{c} {TEN_CD.get(c, '')}", v[0], so(v[1]) + "đ"] for c, v in sorted(cds.items())]
    tg = sum(PHUT.values())
    head = (f"\\textbf{{MA TRẬN {'ĐỀ ÔN TẬP' if on else 'ĐỀ KIỂM TRA'} CUỐI HỌC KÌ I -- TOÁN 5 -- {TEN[k].upper()}}} [[br]] "
            "Khung CV 6950 (04/12/2026): 40 phút; M1 $50\\%$ -- M2 $30\\%$ -- M3 $20\\%$; "
            "Phần I $4{,}0$đ (8 câu: 5 TN + 2 ĐK + 1 Đ-S); Phần II $6{,}0$đ (4 bài TL). "
            f"Tổng thời lượng: {so(tg)} phút.")
    s = copy.deepcopy(SKEL_MT)
    s.update({"slug": slug_mt(k), "title": f"Ma trận đề và đáp án — {ten_t}", "grade_label": "Lớp 5",
              "eyebrow": f"SỔ TAY GIÁO VIÊN • LỚP 5 • {ten_t.upper()}"})
    st = s["stages"]
    st[0]["title"] = f"Ma trận {TEN[k]}"
    st[0]["blocks"] = [
        {"type": "para", "text": head + "\n\\par\\vspace{2pt}\\noindent\\textbf{Bảng phân bố câu hỏi:}\\par\\vspace{-4pt}\n" + tab(rows, ["Câu", "Dạng bài (bài SGK KNTT)", "Mức -- điểm", "Phút", "\\% đề trường", "Nguồn câu"], "|c|p{4.3cm}|c|c|c|p{4.6cm}|")},
        {"type": "para", "text": "\\stageneedspace{4.5cm}"},
        {"type": "para", "text": "\\noindent\\begin{minipage}[t]{0.44\\linewidth}\\textbf{Tổng hợp theo mức (CV 6950 / TT 27):}\n" + tab(rows_m, ["Mức", "Số ý/câu", "Điểm", "Tỉ lệ"], "|c|c|c|c|") + "\\end{minipage}\\hfill\\begin{minipage}[t]{0.53\\linewidth}\\textbf{Tổng hợp theo chủ đề SGK (theo ý đầu):}\n" + tab(rows_cd, ["Chủ đề", "Số câu", "Điểm"], "|p{4.6cm}|c|c|") + "\\end{minipage}"}]
    p1 = qs[:8]
    st[1]["title"] = "Đáp án Phần I"
    st[1]["blocks"] = [
        {"type": "para", "text": "\\textbf{BẢNG ĐÁP ÁN PHẦN I (4,0 ĐIỂM)} [[br]]\n" + tab([[q["blk"]["label"].rstrip("."), q["blk"]["answer"], so(q["diem"]) + "đ"] for q in p1], ["Câu", "Đáp án", "Điểm"], "|c|p{8.6cm}|c|")},
        {"type": "para", "text": "\\textbf{GIẢI THÍCH CHI TIẾT} [[br]] " + " [[br]] ".join(f"\\textbf{{{q['blk']['label']}}} {q['blk']['solution']}" for q in p1)}]
    for i, (ten_st, os_) in ((2, ("Đáp án Bài 1 và Bài 2", ("B1", "B2"))), (3, ("Đáp án Bài 3 và Bài 4", ("B3", "B4")))):
        st[i]["title"] = ten_st
        blks_i = []
        sub_qs = [q for q in qs if q["o"] in os_]
        for idx_q, q in enumerate(sub_qs):
            if idx_q > 0:
                blks_i.append({"type": "para", "text": "\\stageneedspace{4.5cm}"})
            blks_i.append({"type": "para", "text": f"\\noindent\\textbf{{ĐÁP ÁN {q['blk']['label'].rstrip('.').upper()}.}} {q['blk']['statement']}"})
            blks_i.append({"type": "para", "text": "\\par\\vspace{3pt}\\noindent " + q["blk"]["solution"]})
        blks_i.append({"type": "para", "text": "\\stageneedspace{6.5cm}"})
        st[i]["blocks"] = blks_i
    st[4]["title"] = "Hướng dẫn chấm"
    st[4]["blocks"] = [
        {"type": "para", "text": "\\textbf{HƯỚNG DẪN CHẤM CHUNG} \\begin{itemize}\\setlength{\\itemsep}{1pt}\\setlength{\\parskip}{0pt}"
                        "\\item Phần I: mỗi câu đúng $0{,}5$đ; câu điền khuyết 2 chỗ hoặc Đúng/Sai 2 ý: mỗi chỗ/ý đúng $0{,}25$đ."
                        "\\item Bài 1: mỗi phép tính $0{,}5$đ (đặt tính thẳng cột, thẳng dấu phẩy $0{,}25$đ; kết quả đúng $0{,}25$đ)."
                        "\\item Bài 2: mỗi ý $0{,}5$đ, đúng bước đầu cho $0{,}25$đ."
                        "\\item Bài 3: ý a $1{,}0$đ, ý b $1{,}0$đ; câu lời giải sai nhưng phép tính đúng vẫn cho điểm phép tính; thiếu hoặc sai đơn vị ở đáp số trừ $0{,}25$đ."
                        "\\item Bài 4: $1{,}0$đ, chấm theo từng bước suy luận hợp lí."
                        "\\item Điểm toàn bài làm tròn thành số nguyên theo Thông tư 27 và Công văn 6950 ($\\ge 0{,}5$ làm tròn lên, không ghi điểm thập phân)."
                        "\\end{itemize}"},
        {"type": "para", "text": "\\stageneedspace{6.8cm}"}]
    st[4]["teacher_note"] = (
        "\\begin{itemize}\\setlength{\\itemsep}{1pt}\\setlength{\\parskip}{0pt}"
        "\\item \\textbf{Điều phối giờ làm bài:} Dành khoảng $12$--$15$ phút cho Phần I ($8$ câu) và $25$ phút cho Phần II ($4$ bài tự luận: Bài 1 đặt tính, Bài 2 tính biểu thức/phân số, Bài 3 bài toán diện tích, Bài 4 tư duy)."
        "\\item \\textbf{Đổi đơn vị đo diện tích (CT 2018):} Nhắc học sinh mối quan hệ chuẩn $1\\text{ ha} = 10\\,000\\text{ m}^2$ và $1\\text{ km}^2 = 100\\text{ ha} = 1\\,000\\,000\\text{ m}^2$ (mỗi hàng đơn vị diện tích ứng với $2$ chữ số $0$)."
        "\\item \\textbf{Bài 3 \\& Bài 4:} Với bài toán diện tích Bài 3, kiểm tra đổi đơn vị cùng hệ trước khi tính; với Bài 4, khuyến khích nhận xét quy luật trước khi tính tuần tự."
        "\\item \\textbf{Chấm điểm linh hoạt:} Học sinh trình bày cách giải hợp lí khác đáp án (hoặc tính gộp đúng bản chất) vẫn cho đủ điểm thành phần."
        "\\end{itemize}"
    )
    (DIR / f"{slug_mt(k)}.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    return tong, tg


# ------------------------------------------------------------------ gom + vá + chạy
def gom():
    xong = ROOT / "storage/gemini/xong"
    data = {}
    for k in KH:
        f = xong / f"de5-6950-{k}.json"
        if f.exists():
            kq = json.loads(f.read_text(encoding="utf-8"))["ket_qua"]
            data[k] = {"o_cau": {q["o"]: q for q in kq["o_cau"]}, "ghi_chu": kq.get("ghi_chu", "")}
            print(f"gom {k}: {len(kq['o_cau'])} ô — ghi chú: {kq.get('ghi_chu', '')[:250]}")
        else:
            print(f"CHƯA THẤY {f}")
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


VA = [
    ("on2", "C4", "de_bai", "Số thích hợp điền vào chỗ chấm: $15{,}25 \\times 10 =$ \\makebox[2.6cm]{\\dotfill}"),
    ("ct3", "C4", "de_bai", "Dấu thích hợp điền vào chỗ chấm $138{,}13 \\times 100$ \\makebox[1.4cm]{\\dotfill} $138\\,130$ là:"),
    ("on2", "C6", "tikz", "\\begin{tikzpicture}[scale=0.38]\n  \\draw[step=1, gray!40, very thin] (0,0) grid (13,7);\n  \\coordinate (B) at (1,1);\n  \\coordinate (H) at (8,1);\n  \\coordinate (C) at (11.5,1);\n  \\coordinate (A) at (8,6);\n  \\draw[thick] (B) -- (C) -- (A) -- cycle;\n  \\draw[thick] (A) -- (H);\n  \\draw (H) rectangle +(0.5,0.5);\n  \\node[above] at (A) {$A$};\n  \\node[below left] at (B) {$B$};\n  \\node[below] at (H) {$H$};\n  \\node[below right] at (C) {$C$};\n  \\node[below] at (4.5,0.15) {\\small $7\\text{ dm}$};\n  \\node[below] at (9.75,0.15) {\\small $3{,}5\\text{ dm}$};\n  \\node[left=2pt] at (8,3.1) {\\small $5\\text{ dm}$};\n\\end{tikzpicture}"),
    ("on3", "C6", "tikz", "\\begin{tikzpicture}[scale=1]\n  \\draw[thick] (0,0) -- (3.4,0) -- (1.3,1.9) -- cycle;\n  \\draw[dashed] (1.3,1.9) -- (1.3,0);\n  \\node[right=3pt] at (1.3,1.0) {$h$};\n  \\draw (1.3,0.22) -- (1.52,0.22) -- (1.52,0);\n  \\draw (0,-0.12) -- (0,-0.42) (3.4,-0.12) -- (3.4,-0.42);\n  \\draw[<->] (0,-0.35) -- (3.4,-0.35);\n  \\node[below=2pt] at (1.7,-0.35) {$a$};\n\\end{tikzpicture}"),
    ("on3", "B3", "tikz", "\\begin{tikzpicture}[scale=1]\n  \\draw[thick] (0,0) -- (4.4,0) -- (3.9,2.0) -- (0.6,2.0) -- cycle;\n  \\draw[dashed] (0.6,2.0) -- (0.6,0);\n  \\node[right=3pt] at (0.6,1.05) {$35$ m};\n  \\draw (0.6,0.22) -- (0.82,0.22) -- (0.82,0);\n  \\node[below=2pt] at (2.2,0) {$62{,}4$ m};\n\\end{tikzpicture}"),
    ("ct1", "C6", "tikz", "\\begin{tikzpicture}[scale=0.38]\n  \\draw[step=1, gray!45, very thin] (0,0) grid (8,5);\n  \\coordinate (D) at (0,0);\n  \\coordinate (C) at (8,0);\n  \\coordinate (B) at (8,5);\n  \\coordinate (A) at (0,5);\n  \\coordinate (E) at (3,5);\n  \\draw[thick] (D) -- (C) -- (B) -- (A) -- cycle;\n  \\draw[thick] (E) -- (C);\n  \\node[above left] at (A) {\\small $A$};\n  \\node[above] at (E) {\\small $E$};\n  \\node[above right] at (B) {\\small $B$};\n  \\node[below right] at (C) {\\small $C$};\n  \\node[below left] at (D) {\\small $D$};\n  \\node[above] at (1.5,5.25) {\\scriptsize $3$ cm};\n  \\node[above] at (5.5,5.25) {\\scriptsize $5$ cm};\n  \\node[below] at (4,-0.15) {\\scriptsize $8$ cm};\n  \\node[left] at (-0.1,2.5) {\\scriptsize $5$ cm};\n\\end{tikzpicture}"),
    ("ct1", "C6", "de_bai", "Cho hình chữ nhật $ABCD$ trên lưới ô vuông cạnh $1$ cm ($E$ thuộc cạnh $AB$ như hình vẽ). Đúng ghi Đ, sai ghi S:"),
    ("ct1", "C6", "y", ["Diện tích hình thang $AECD$ là $27{,}5$ cm$^2$.", "Diện tích hình tam giác $EBC$ là $25$ cm$^2$."]),
    ("ct1", "C6", "dap_an", "a) Đ – b) S"),
    ("ct1", "C6", "loi_giai", "Quan sát lưới ô vuông cạnh $1$ cm ta có: $AE = 3$ cm, $EB = 5$ cm, $DC = 8$ cm, $AD = BC = 5$ cm. [[br]] a) Đúng vì diện tích hình thang $AECD$ là: $\\dfrac{(3 + 8) \\times 5}{2} = 27{,}5$ (cm$^2$). [[br]] b) Sai vì diện tích hình tam giác $EBC$ là: $\\dfrac{5 \\times 5}{2} = 12{,}5$ (cm$^2$), không phải $25$ cm$^2$."),
    ("ct1", "C6", "doi_so_voi_goc", "chuyển sang Đúng–Sai"),
    ("on1", "B4", "de_bai", "Tính bằng cách thuận tiện nhất:[[br]]$(1{,}9998 : 18 - 1{,}4443 : 13) \\times \\left(\\dfrac{1}{3} - \\dfrac{1}{5} + \\dfrac{1}{7} - \\dfrac{1}{9} + \\dfrac{1}{11}\\right)$"),
    ("on1", "C6", "de_bai", "Một hình tam giác có độ dài đáy $13{,}2$ cm và chiều cao $4{,}5$ cm. Đúng ghi Đ, sai ghi S:"),
    ("on1", "B3", "tikz", "\\begin{tikzpicture}[scale=0.9, baseline=(current bounding box.center)]\n  \\coordinate (D) at (0,0);\n  \\coordinate (C) at (4.6,0);\n  \\coordinate (A) at (0.8,2);\n  \\coordinate (B) at (4.16,2);\n  \\coordinate (H) at (0.8,0);\n  \\draw[thick] (D) -- (C) -- (B) -- (A) -- cycle;\n  \\draw[dashed] (A) -- (H);\n  \\draw (0.8,0.2) -- (1.0,0.2) -- (1.0,0);\n  \\node[above left] at (A) {$A$};\n  \\node[above right] at (B) {$B$};\n  \\node[below left] at (D) {$D$};\n  \\node[below right] at (C) {$C$};\n  \\node[right=2pt] at (0.8,1.0) {\\small $12$ m};\n  \\node[above] at (2.48,2) {\\small $19{,}6$ m};\n  \\node[below] at (2.3,0) {\\small $26{,}8$ m};\n\\end{tikzpicture}"),
    # CV 6950 scope fixes + matrix alignment
    ("on1", "C5", "de_bai", "Điền số thích hợp vào chỗ chấm:"),
    ("on1", "C5", "y", ["$1{,}7$ km$^2 =$ \\makebox[2.6cm]{\\dotfill} ha", "$48$ m $9$ dm $=$ \\makebox[2.6cm]{\\dotfill} m"]),
    ("on1", "C5", "dap_an", "a) $170$ – b) $48{,}9$"),
    ("on1", "C5", "loi_giai", "a) Vì $1$ km$^2 = 100$ ha nên $1{,}7$ km$^2 = 1{,}7 \\times 100 = 170$ ha. [[br]] b) Vì $1$ m $= 10$ dm nên $9$ dm $= \\dfrac{9}{10}$ m $= 0{,}9$ m. Vậy $48$ m $9$ dm $= 48{,}9$ m."),
    ("on1", "C5", "doi_so_voi_goc", "ghép 2 câu đổi đơn vị (thay ý a bằng đơn vị km²/ha)"),
    ("on2", "C5", "y", ["$36$ km$^2$ $7$ ha $=$ \\makebox[2.6cm]{\\dotfill} km$^2$", "$14$ tạ $=$ \\makebox[2.6cm]{\\dotfill} tấn"]),
    ("on2", "C5", "dap_an", "a) $36{,}07$ – b) $1{,}4$"),
    ("on2", "C5", "loi_giai", "a) Vì $1$ km$^2 = 100$ ha nên $7$ ha $= \\dfrac{7}{100}$ km$^2 = 0{,}07$ km$^2$. Vậy $36$ km$^2$ $7$ ha $= 36{,}07$ km$^2$. [[br]] b) Vì $1$ tấn $= 10$ tạ nên $14$ tạ $= \\dfrac{14}{10}$ tấn $= 1{,}4$ tấn."),
    ("on2", "C5", "doi_so_voi_goc", "ghép 2 câu đổi đơn vị (chuyển ý a sang điền khuyết)"),
    ("on3", "C5", "y", ["$14$ km$^2$ $6$ ha $=$ \\makebox[2.6cm]{\\dotfill} km$^2$", "$3$ tạ $52$ kg $=$ \\makebox[2.6cm]{\\dotfill} tạ"]),
    ("on3", "C5", "dap_an", "a) $14{,}06$ – b) $3{,}52$"),
    ("on3", "C5", "loi_giai", "a) Vì $1$ km$^2 = 100$ ha nên $6$ ha $= \\dfrac{6}{100}$ km$^2 = 0{,}06$ km$^2$. Vậy $14$ km$^2$ $6$ ha $= 14{,}06$ km$^2$. [[br]] b) Vì $1$ tạ $= 100$ kg nên $52$ kg $= \\dfrac{52}{100}$ tạ $= 0{,}52$ tạ. Vậy $3$ tạ $52$ kg $= 3{,}52$ tạ."),
    ("on3", "C5", "doi_so_voi_goc", "ghép 2 câu đổi đơn vị (chuyển ý a sang điền khuyết)"),
    ("ct2", "C5", "dap_an", "a) $7\\,000\\,000$ – b) $6$; $50$"),
    ("ct3", "C5", "loi_giai", "a) Ta có $1$ ha $= 10\\,000$ m$^2$ nên $2$ ha $102$ m$^2 = 20\\,000$ m$^2 + 102$ m$^2 = 20\\,102$ m$^2$. [[br]] b) Ta có $1$ km$^2 = 100$ ha nên $4$ km$^2$ $24$ ha $= 400\\text{ ha} + 24\\text{ ha} = 424$ ha."),
    ("ct2", "C7", "de_bai", "Hình tròn có đường kính là $3{,}4$ dm thì có diện tích là:"),
    ("ct2", "C7", "phuong_an", ["$9{,}0746$ dm$^2$", "$90{,}746$ dm$^2$", "$36{,}2984$ dm$^2$", "$10{,}676$ dm$^2$"]),
    ("ct2", "C7", "dap_an", "A"),
    ("ct2", "C7", "loi_giai", "Bán kính của hình tròn là: $3{,}4 : 2 = 1{,}7$ (dm). [[br]] Diện tích của hình tròn là: $1{,}7 \\times 1{,}7 \\times 3{,}14 = 9{,}0746$ (dm$^2$). [[br]] Chọn đáp án A."),
    ("ct2", "C7", "tikz", ""),
    ("ct2", "C7", "doi_so_voi_goc", ""),
    ("ct1", "C5", "y", ["$9\\,000$ ha $=$ \\makebox[2.6cm]{\\dotfill} km$^2$", "$5$ ha $15$ m$^2 =$ \\makebox[2.6cm]{\\dotfill} m$^2$"]),
    ("ct1", "C5", "dap_an", "a) $90$ – b) $50\\,015$"),
    ("ct1", "C5", "loi_giai", "a) Vì $1$ km$^2 = 100$ ha nên $9\\,000$ ha $= 9\\,000 : 100 = 90$ km$^2$. [[br]] b) Vì $1$ ha $= 10\\,000$ m$^2$ nên $5$ ha $= 50\\,000$ m$^2$. Vậy $5$ ha $15$ m$^2 = 50\\,000 + 15 = 50\\,015$ m$^2$."),
    ("ct2", "C8", "de_bai", "Hỗn số $2\\dfrac{5}{100}$ chuyển thành phân số thập phân là:"),
    ("ct2", "C8", "phuong_an", ["$\\dfrac{7}{100}$", "$\\dfrac{207}{100}$", "$\\dfrac{250}{100}$", "$\\dfrac{205}{100}$"]),
    ("ct2", "C8", "dap_an", "D"),
    ("ct2", "C8", "loi_giai", "Ta có: $2\\dfrac{5}{100} = \\dfrac{2 \\times 100 + 5}{100} = \\dfrac{205}{100}$. [[br]] Chọn đáp án D."),
    ("ct2", "C8", "doi_so_voi_goc", ""),
    ("ct3", "C6", "de_bai", "Đúng ghi Đ, sai ghi S vào ô trống:"),
    ("ct3", "C6", "y", ["Mảnh vườn hình thang có đáy lớn $20$ m, đáy bé $15$ m, chiều cao $10$ m có diện tích là $175$ m$^2$.", "Hình tam giác có độ dài đáy $12$ cm và chiều cao $5$ cm có diện tích là $60$ cm$^2$."]),
    ("ct3", "C6", "dap_an", "a) Đ – b) S"),
    ("ct3", "C6", "loi_giai", "a) Đúng vì diện tích mảnh vườn hình thang là: $\\dfrac{(20 + 15) \\times 10}{2} = 175$ (m$^2$). [[br]] b) Sai vì diện tích hình tam giác là: $\\dfrac{12 \\times 5}{2} = 30$ (cm$^2$), không phải $60$ cm$^2$."),
    ("ct3", "C6", "doi_so_voi_goc", "chuyển sang Đúng–Sai"),
    ("ct1", "B4", "de_bai", "An đi từ $A$ đến $B$ theo đường gồm $4$ nửa đường tròn có đường kính nằm trên đoạn $AB$ như hình vẽ. Tính độ dài quãng đường An đi, biết độ dài đoạn thẳng $AB$ là $24$ m."),
    # Fix line breaks before \hfill \textit{(...đ)} so points stay right-aligned
    ("on2", "B1", "loi_giai", "a) Đặt tính thẳng cột dấu phẩy, cộng từ phải sang trái: [[br]] $32{,}7 + 9{,}05 = 41{,}75$. \\hfill \\textit{(0,5đ)} [[br]] b) Coi $93{,}8 = 93{,}80$, đặt tính thẳng cột: [[br]] $93{,}8 - 27{,}45 = 66{,}35$. \\hfill \\textit{(0,5đ)} [[br]] c) Nhân $536 \\times 47 = 25\\,192$, tách $2$ chữ số thập phân: [[br]] $53{,}6 \\times 4{,}7 = 251{,}92$. \\hfill \\textit{(0,5đ)} [[br]] d) Dịch dấu phẩy sang phải $1$ chữ số thành $55{,}8 : 31$: [[br]] $5{,}58 : 3{,}1 = 1{,}8$. \\hfill \\textit{(0,5đ)}"),
    ("on3", "B3", "loi_giai", "a) Đáy bé của thửa ruộng hình thang là: [[br]] $62{,}4 \\times \\dfrac{3}{4} = 46{,}8$ (m). \\hfill \\textit{(0,5đ)} [[br]] Diện tích thửa ruộng hình thang là: [[br]] $(62{,}4 + 46{,}8) \\times 35 : 2 = 1911$ (m$^2$). \\hfill \\textit{(0,5đ)} [[br]] b) Số ki-lô-gam rau thu hoạch được trên thửa ruộng là: [[br]] $1911 \\times 5{,}5 = 10\\,510{,}5$ (kg). \\hfill \\textit{(0,75đ)} [[br]] Đáp số: a) $1911$ m$^2$; b) $10\\,510{,}5$ kg rau. \\hfill \\textit{(0,25đ)}"),
    ("ct1", "B3", "loi_giai", "a) Đáy bé của thửa ruộng là: $50 : 2 = 25$ (m). \\hfill \\textit{(0,25đ)} [[br]] Chiều cao của thửa ruộng là: $50 \\times \\dfrac{3}{5} = 30$ (m). \\hfill \\textit{(0,25đ)} [[br]] Diện tích thửa ruộng hình thang là: $(50 + 25) \\times 30 : 2 = 1125$ (m$^2$). \\hfill \\textit{(0,5đ)} [[br]] b) Số ki-lô-gam rau thu hoạch được là: $1125 : 5 \\times 3 = 675$ (kg). \\hfill \\textit{(0,5đ)} [[br]] Đổi: $675$ kg $= 6{,}75$ tạ. \\hfill \\textit{(0,25đ)} [[br]] Đáp số: a) $1125$ m$^2$; b) $6{,}75$ tạ. \\hfill \\textit{(0,25đ)}"),
    ("on2", "B3", "loi_giai", "a) Diện tích mảnh vườn hình thang là: $(24 + 18) \\times 12 : 2 = 252$ (m$^2$). \\hfill \\textit{(1,0đ)} [[br]] b) Diện tích trồng hoa cúc là: $252 \\times \\dfrac{2}{5} = 100{,}8$ (m$^2$). \\hfill \\textit{(0,5đ)} [[br]] Diện tích trồng hoa hồng là: $252 - 100{,}8 = 151{,}2$ (m$^2$). \\hfill \\textit{(0,25đ)} [[br]] Đáp số: a) $252$ m$^2$; b) $151{,}2$ m$^2$. \\hfill \\textit{(0,25đ)}"),
    ("ct2", "B3", "loi_giai", "a) Diện tích thửa ruộng hình thang đó là: $300 \\times 50 : 2 = 7500$ (m$^2$). \\hfill \\textit{(1,0đ)} [[br]] b) Số ki-lô-gam thóc thu hoạch được là: $7500 : 10 \\times 50 = 37\\,500$ (kg). \\hfill \\textit{(0,5đ)} [[br]] Đổi: $37\\,500$ kg $= 375$ tạ. \\hfill \\textit{(0,25đ)} [[br]] Đáp số: a) $7500$ m$^2$; b) $375$ tạ. \\hfill \\textit{(0,25đ)}"),
    ("ct1", "B4", "loi_giai", "Gọi độ dài đường kính của $4$ nửa đường tròn lần lượt là $a, b, c, d$ (m). [[br]] Ta có: $a + b + c + d = 24$ (m). \\hfill \\textit{(0,25đ)} [[br]] Độ dài quãng đường An đi bằng tổng độ dài $4$ nửa đường tròn: \\hfill \\textit{(0,25đ)} [[br]] $(a \\times 3{,}14 : 2) + \\ldots + (d \\times 3{,}14 : 2) = (a + b + c + d) \\times 3{,}14 : 2$ \\hfill \\textit{(0,25đ)} [[br]] $= 24 \\times 3{,}14 : 2 = 37{,}68$ (m). Đáp số: $37{,}68$ m. \\hfill \\textit{(0,25đ)}"),
]

THU_TU = ["C1", "C2", "C3", "C4", "C5", "C8", "C6", "C7", "B1", "B2", "B3", "B4"]


def main():
    if "--gom" in sys.argv:
        gom()
        return
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for k, o, truong, gt in VA:
        data[k]["o_cau"][o][truong] = gt
    DIR.mkdir(parents=True, exist_ok=True)
    for k in KH:
        if k not in data:
            print(f"thiếu dữ liệu {k}")
            continue
        qs = []
        for i, o in enumerate(THU_TU):
            qs.append(lam_cau(k, o, data[k]["o_cau"][o], i + 1))
        assert len([q for q in qs if q["o"].startswith("B")]) == 4, k
        assert abs(sum(q["diem"] for q in qs) - 10) < 1e-9
        dung_de(k, qs)
        tong, tg = dung_ma_tran(k, qs)
        print(f"✓ {TEN[k]}: M1 {so(tong[1][1])}đ · M2 {so(tong[2][1])}đ · M3 {so(tong[3][1])}đ · {so(tg)} phút")


if __name__ == "__main__":
    main()
