#!/usr/bin/env python3
"""Ráp 2 kết quả Gemini (kt-9c-ch10-de + kt-9c-ch10-dap-an) → đề kiểm tra chương X 9C (40′).

    python3 scripts/gemini/lap_kt_ch10_9c.py          # chỉ soát, in lỗi
    python3 scripts/gemini/lap_kt_ch10_9c.py --ghi    # soát + ghi 3 file

Ghi: <ch.X>/kiem-tra-chuong/{de-kiem-tra-chuong-x, ma-tran-va-dap-an-kiem-tra-chuong-x}.json + <ch.X>/de-kiem-tra.json
Ma trận + DeSpec sinh từ SO_DO + NGUON của viec_kt_ch10_9c.py (một nguồn số liệu). Hình đồng hồ cát Câu 6 do
máy vẽ (TikZ) chèn vào đề bằng [[wrap]] và vào đáp án bằng center. Bản đề cũ 12/11:
storage/thung-rac/2026-11-21-chuong-10-9c/de-kt-cu-12-11/.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_kt_ch10_9c import D, DIEM_Y, DUNG, NGUON, SO_DO  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
KT = REPO / D / "kiem-tra-chuong"
PHUT = 40
CAM = [r"\bem\b", r"các em", r"[Tt]heo em", r"[Hh]ôm nay", r"\bKiểm\b(?! tra)", r"\bSoi\b", r"\\times",
       r"\\smallskip", r"⇔", r"\\Leftrightarrow"]

# Đồng hồ cát (Quốc Oai L1 2024–25 Câu 2.2): hai nón bằng nhau chung đỉnh; nửa dưới cao 12, đáy 12 — y hình gốc.
TIKZ_DONG_HO = (
    r"\begin{tikzpicture}[scale=0.5,line width=0.9pt,font=\small,>=stealth]"
    r"\fill[brand!12] (-1.1,0)--(1.1,0)--(0,2.2)--cycle;"
    r"\draw[ink] (-1.1,4.4)--(1.1,4.4)--(-1.1,0)--(1.1,0)--cycle;"
    r"\draw[ink,densely dashed,line width=0.5pt] (1.1,2.2)--(1.75,2.2) (1.1,0)--(1.75,0);"
    r"\draw[<->,line width=0.6pt] (1.6,0)--(1.6,2.2);\node[right] at (1.7,1.1) {$12$ cm};"
    r"\draw[ink,line width=0.5pt] (-1.1,0)--(-1.1,-0.5) (1.1,0)--(1.1,-0.5);"
    r"\draw[<->,line width=0.6pt] (-1.1,-0.4)--(1.1,-0.4);\node[below] at (0,-0.5) {$12$ cm};"
    r"\end{tikzpicture}")
WRAP_DONG_HO = (
    r"[[wrap]]\makebox[0pt][l]{\hspace{0.66\linewidth}\smash{\raisebox{-1.9cm}{\vtop{\hbox{\adjustbox{max width=0.3\linewidth, "
    r"max totalheight=3cm}{" + TIKZ_DONG_HO + r"}}\hbox to 0.3\linewidth{\hfil{\sffamily\scriptsize\itshape\color{muted}Hình 1}"
    r"\hfil}}}}}[[/wrap]]")
HINH_DA = (r"\begin{center}\adjustbox{max totalheight=3.2cm}{" + TIKZ_DONG_HO + r"}\par{\small\textit{Hình 1}}\end{center}")


def lay(vid):
    kq = json.loads((REPO / "storage/gemini/xong" / f"{vid}.json").read_text())
    data = kq.get("ket_qua") or kq
    if data.get("ghi_chu"):
        print(f"[{vid}] ghi_chu Gemini: {data['ghi_chu']}")
    return data["stages"]


def so(x):
    return f"{x:g}".replace(".", "{,}")


def bang_ma_tran():
    bang = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.15}\n"
            "\\begin{tabular}{|c|p{8.6cm}|c|c|c|}\n\\hline\n"
            "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} \\\\ \\hline\n"
            + "".join(f"{c.replace('Câu ', '')} & {nd} & {m} & ${so(d)}$ & ${so(ph)}$ \\\\ \\hline\n"
                      for c, nd, m, d, ph, _h, _a in SO_DO)
            + "\\end{tabular}\\end{center}")
    tong = {"NB": [0, 0], "TH": [0, 0], "VD": [0, 0]}
    for _c, _n, m, d, ph, _h, _a in SO_DO:
        tong[m][0] += d
        tong[m][1] += ph
    bt = ("\\begin{center}\\footnotesize\n\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n"
          "\\textbf{Mức} & \\textbf{NB} & \\textbf{TH} & \\textbf{VD} & \\textbf{Tổng} \\\\ \\hline\n"
          f"Điểm & ${so(tong['NB'][0])}$ & ${so(tong['TH'][0])}$ & ${so(tong['VD'][0])}$ & \\textbf{{10}} \\\\ \\hline\n"
          f"Phút & ${so(tong['NB'][1])}$ & ${so(tong['TH'][1])}$ & ${so(tong['VD'][1])}$ & "
          f"\\textbf{{{so(sum(v[1] for v in tong.values()))}}} \\\\ \\hline\n\\end{{tabular}}\\end{{center}}")
    return bang, bt, tong


def soat(de_st, da_st):
    loi = []
    assert abs(sum(r[3] for r in SO_DO) - 10) < 1e-9 and sum(r[4] for r in SO_DO) <= PHUT
    if [s["kind"] for s in de_st] != ["review", "concept", "practice1", "practice2", "reflection"]:
        loi.append(f"tờ đề sai thứ tự chặng: {[s['kind'] for s in de_st]}")
    if [s["kind"] for s in da_st] != ["concept", "practice1", "practice2", "reflection"]:
        loi.append(f"đáp án sai thứ tự chặng: {[s['kind'] for s in da_st]}")
    nhan = []
    for s in de_st:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                nhan.append(b.get("label"))
                if b["label"] in DUNG:
                    if len(b.get("options", [])) != 4:
                        loi.append(f"{b['label']} không đủ 4 phương án")
                    if b.get("answer") != DUNG[b["label"]]:
                        loi.append(f"{b['label']} answer={b.get('answer')} ≠ {DUNG[b['label']]}")
                if "solution" in b:
                    loi.append(f"{b['label']} tờ đề có solution")
                if "tikzpicture" in b.get("statement", ""):
                    loi.append(f"{b['label']} Gemini tự vẽ hình")
    if nhan != [f"Câu {i}." for i in range(1, 9)]:
        loi.append(f"nhãn câu lệch: {nhan}")
    t1 = da_st[0]["blocks"][0]["text"]
    for k, v in DUNG.items():
        if not re.search(rf"{k[4]}\s*[–-]\s*{v}\b", t1):
            loi.append(f"đáp án Phần I thiếu '{k[4]} – {v}'")
    toan = " [[br]] ".join(b.get("text", "") for s in da_st[:3] for b in s["blocks"])
    for cau in ("5", "6", "7", "8"):
        m = re.search(rf"\\textbf{{Câu {cau}\b.*?(?=\\textbf{{Câu {int(cau) + 1}\b|$)", toan, re.S)
        if not m:
            loi.append(f"không thấy đáp án Câu {cau}")
            continue
        phan = re.split(r"\[\[br\]\]\s*(?=[ab]\))", m.group(0))[1:]
        y_can = sorted(k for k in DIEM_Y if k[0] == cau)
        if len(phan) != len(y_can):
            loi.append(f"Câu {cau}: tách được {len(phan)} ý, cần {len(y_can)}")
            continue
        for y, p in zip(y_can, phan):
            tong = sum(float(x.replace(",", ".")) for x in re.findall(r"\((\d+(?:,\d+)?)đ\)", p))
            if abs(tong - DIEM_Y[y]) > 1e-9:
                loi.append(f"barem ý {y}: cộng {tong} ≠ {DIEM_Y[y]}")
    # đáp số then chốt phải có mặt trong đáp án (so chuỗi đã bỏ dấu cách)
    phang = re.sub(r"\s|\\,", "", toan)
    for can in ["150\\pi", "471", "942000", "94{,}2", "1582560", "144\\pi", "452{,}16", "30{,}144", "24\\pi",
                "=6$cm", "135\\pi", "423{,}9", "18\\pi", "13{,}5", "2{,}38"]:
        if can not in phang:
            loi.append(f"đáp án thiếu số then chốt {can}")
    for s in de_st + da_st:
        for b in s["blocks"]:
            for k in ("statement", "text"):
                v = b.get(k) or ""
                for pat in CAM:
                    if re.search(pat, v):
                        loi.append(f"từ cấm /{pat}/ ở {b.get('label') or v[:30]}")
                for a_, b_ in re.findall(r"\$([^$]*)\$\s*;\s*\$([^$]*)\$", v):
                    if not (re.fullmatch(r"[\d{},\\ldots.]+", a_.strip()) and re.fullmatch(r"[\d{},\\ldots.]+", b_.strip())):
                        loi.append(f"chấm phẩy nối công thức ở {b.get('label') or v[:30]}: ${a_}$; ${b_}$")
    return loi


def de_spec(tong):
    nhom = {}
    for c, nd, m, d, ph, h, a in SO_DO:
        nhom.setdefault(c, (nd, m, d, ph, h, a))
    cau = [{"ma": c, "dang": nd, "band": m, "diem": d, "phut": ph, "hinh_thuc": h, "dap_an": a}
           for c, (nd, m, d, ph, h, a) in nhom.items()]
    return {
        "slug": "thuyet-minh-de-lop-9c-chuong-10-hinh-khoi-trong-thuc-tien",
        "title": "Chương X. Một số hình khối trong thực tiễn • kiểm tra chương (buổi 2)",
        "grade": "lop-9", "subject": "hinh-hoc", "tier": "C",
        "chuong": "Chương X (Bài 31 – Bài 32 SGK)",
        "ghi_chu": [
            "Luật cứng (Thầy chốt 26/09/2026): cuối mỗi chương có bài kiểm tra 45 phút. Ngoại lệ Thầy chốt 21/11/2026 "
            "cho chương X: kiểm tra 40 phút (chương dễ, Phiếu 2 cần 50 phút) — buổi 2 (tuần 33) $=$ 50 phút luyện tập $+$ 40 phút kiểm tra.",
            "Làm lại 21/11/2026 (đề 12/11 bám bộ phiếu A/C cũ). Phạm vi trọn chương: hình trụ, hình nón, hình cầu và bài thực tế "
            "Câu IV.1 đề vào 10. Câu NB một bước; câu VD (8b, vật chìm) bám đích Phiếu 1. Không dùng dạng có 0\\% đề Sở "
            "(nón cần Pythagore, lật ngược chai).",
            "Mọi câu lấy từ đề kiểm tra thật (đã soi ảnh đề gốc), không trùng câu nào của Phiếu 1, Phiếu 2 chương X.",
            "Tờ đề HS không in đáp số; ma trận $+$ đáp án ở tài liệu riêng (kiem-tra-chuong/).",
        ],
        "de": [{
            "ma": "KT-X", "ten": "Đề kiểm tra Chương X — Một số hình khối trong thực tiễn (40 phút)",
            "tuan": 33, "phut": PHUT, "diem_toi_da": 10.0,
            "pham_vi": "Bài 31 – Bài 32 SGK Toán 9 KNTT: hình trụ, hình nón, hình cầu và bài thực tế Câu IV.1.",
            "cau": cau}],
    }


def main():
    de_st, da_st = lay("kt-9c-ch10-de"), lay("kt-9c-ch10-dap-an")
    loi = soat(de_st, da_st)
    for x in loi:
        print("✗", x)
    print("soát:", "SẠCH" if not loi else f"{len(loi)} lỗi")
    if "--ghi" not in sys.argv:
        return
    # Câu 6 đứng đầu chặng practice1 thì chặng mới đòi chỗ trống lớn ⇒ cả câu nhảy trang, trang 1 trắng 1/3
    # ⇒ dời Câu 6 về chặng concept, ngay sau Câu 5 (soi PDF 21/11/2026).
    p1 = de_st[2]["blocks"]
    c6 = [b for b in p1 if b.get("label") == "Câu 6."]
    if c6:
        p1.remove(c6[0])
        de_st[1]["blocks"].append(c6[0])
    for s in de_st:
        s["title"] = ""
        s.pop("teacher_note", None)
        for b in s["blocks"]:
            if b.get("label") == "Câu 6." and "[[wrap]]" not in b["statement"]:
                b["statement"] = WRAP_DONG_HO + b["statement"] + r"\par\vspace{0.5cm}"
    for s in da_st:
        s.pop("teacher_note", None)
        for b in s["blocks"]:
            t = b.get("text", "")
            if t.startswith(r"\textbf{Câu 6") and "tikzpicture" not in t:
                b["text"] = t.replace("[[br]]a)", "[[br]]" + HINH_DA + "a)", 1)
    bang, bt, tong = bang_ma_tran()
    nguon = "[[br]]".join(f"\\textbf{{{c}:}} {n}." for c, n in NGUON.items())
    head = {"kind": "review", "number": 1, "title": "Ma trận đề", "blocks": [
        {"type": "para", "text": "\\textbf{ĐỀ KIỂM TRA CHƯƠNG X — MỘT SỐ HÌNH KHỐI TRONG THỰC TIỄN (LỚP 9C)} "
         f"(${PHUT}$ phút, thang điểm $10$, cuối buổi 2 chương X sau Phiếu 2 luyện tập chung). "
         "\\textbf{Phạm vi:} hình trụ, hình nón, hình cầu (diện tích xung quanh, diện tích mặt cầu, thể tích) và bài toán thực tế "
         "khuôn Câu IV.1 đề vào 10 Hà Nội. Câu NB một bước; Câu 8b (vật chìm, tìm bán kính) là câu vận dụng. "
         "Không dùng dạng nón cần Pythagore và lật ngược chai (0\\% đề Sở). "
         "Mọi câu lấy từ đề kiểm tra thật, không trùng câu nào của Phiếu 1, Phiếu 2 chương X lớp 9C."},
        {"type": "para", "text": bang}, {"type": "para", "text": bt}]}
    da_st[-1]["blocks"].append({"type": "para", "text": "\\textbf{Nguồn đề} (ngân hàng \\texttt{inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc}).[[br]]" + nguon})
    base = {"grade_label": "Lớp 9 • Hình học", "class_tier": "C", "theme": "de_thi"}
    de = {"slug": "de-kiem-tra-chuong-x-lop-9c",
          "title": f"Đề kiểm tra Chương X — Một số hình khối trong thực tiễn ({PHUT} phút)",
          "eyebrow": "LỚP 9C • KIỂM TRA CHƯƠNG X", **base, "stages": de_st}
    mt = {"slug": "ma-tran-va-dap-an-kiem-tra-chuong-x-lop-9c",
          "title": "Ma trận và đáp án — Kiểm tra Chương X",
          "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CHƯƠNG X", **base, "stages": [head] + da_st}
    KT.mkdir(exist_ok=True)
    (KT / "de-kiem-tra-chuong-x.json").write_text(json.dumps(de, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (KT / "ma-tran-va-dap-an-kiem-tra-chuong-x.json").write_text(json.dumps(mt, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (REPO / D / "de-kiem-tra.json").write_text(json.dumps(de_spec(tong), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("ghi 3 file", tong)


if __name__ == "__main__":
    main()
