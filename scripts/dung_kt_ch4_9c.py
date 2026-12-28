#!/usr/bin/env python3
"""Dựng ĐỀ KIỂM TRA CHƯƠNG IV Hình học 9C (45′) — Hệ thức lượng trong tam giác vuông (17/12/2026).

Đề NGUYÊN VĂN ngân hàng hinh-hoc/chuong-04.json (đã soi ảnh trang nguồn); chỗ lấy bớt ý ghi ở SUA_CHU. Đáp số kiểm
bằng máy. Chữ đáp án + barem do Gemini viết (scripts/gemini/viec_1712_kt_ch4_9c.py).

    .venv/bin/python scripts/dung_kt_ch4_9c.py            # kiểm số, ghi de-kiem-tra.json + tờ đề HS
    .venv/bin/python scripts/dung_kt_ch4_9c.py --dap-an   # + soát kết quả Gemini, ghi ma trận–đáp án
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dung_kt_ch2_9c import CAM, ghi, nap_kq, so  # noqa: E402

BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-04.json"
D = ROOT / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong"
KT = D / "kiem-tra-chuong"
XONG = ROOT / "storage/gemini/xong/kt-9c-ch4-dap-an.json"
PHUT = 45
TEN = "Hệ thức lượng trong tam giác vuông"
LV = {"NB": 1, "TH": 2, "VD": 3}

# (nhãn, mã ngân hàng, mức, điểm, phút)
DE_KT = [
    ("Câu 1", "ctst9-tr075-2", "NB", 1.0, 3),
    ("Câu 2", "ctst9-tr065-3", "NB", 1.0, 2),
    ("Câu 3", "sgk-b11-lt4", "NB", 1.0, 2),
    ("Câu 4", "ctst9-tr070-2", "NB", 1.0, 3),
    ("Câu 5", "tl-scan-sach--tr011-11", "TH", 1.0, 4),
    ("Câu 6", "ck1-phuong-ha-dong-2025-41", "TH", 1.0, 5),
    ("Câu 7a", "gk1-thuc-nghiem-khgd-2026-IV", "TH", 1.0, 5),
    ("Câu 7b", "gk1-thuc-nghiem-khgd-2026-IV", "TH", 1.0, 5),
    ("Câu 7c", "gk1-thuc-nghiem-khgd-2026-IV", "VD", 1.0, 6),
    ("Câu 8", "gk1-van-phuc-2024-41", "VD", 1.0, 7),
]
DAN7 = (r"\textbf{Câu 7 (3,0 điểm).} Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Từ $H$ kẻ $HD$, $HE$ lần lượt "
        r"vuông góc với $AB$, $AC$ tại $D$ và $E$.")
DE = {
    "Câu 1": (r"Cho tam giác $ABC$ vuông tại $A$ có $AB=18$ cm, $AC=24$ cm. Tính các tỉ số lượng giác của góc $B$, từ đó "
              r"suy ra các tỉ số lượng giác của góc $C$."),
    "Câu 2": (r"[[br]]a) So sánh: $\sin 72^\circ$ và $\cos 18^\circ$;\quad $\cos 72^\circ$ và $\sin 18^\circ$;\quad "
              r"$\tan 72^\circ$ và $\cot 18^\circ$.[[br]]b) Cho biết $\sin 18^\circ\approx 0{,}31$; "
              r"$\tan 18^\circ\approx 0{,}32$. Tính $\cos 72^\circ$ và $\cot 72^\circ$."),
    "Câu 3": (r"Sử dụng máy tính cầm tay tính các tỉ số lượng giác và làm tròn kết quả đến chữ số thập phân thứ ba:[[br]]"
              r"a) $\sin 40^\circ 54'$;\qquad b) $\cos 52^\circ 15'$;\qquad c) $\tan 69^\circ 36'$;\qquad d) $\cot 25^\circ 18'$."),
    "Câu 4": (r"Cho tam giác $ABC$ vuông tại $A$ có độ dài cạnh huyền bằng $20$ cm và $\widehat{B}=36^\circ$. Tính độ dài "
              r"các cạnh góc vuông (kết quả làm tròn đến hàng phần trăm)."),
    "Câu 5": (r"Tính giá trị của các biểu thức sau:[[br]]a) $A=\sin 35^\circ+\cos 67^\circ-\cos 55^\circ-\sin 23^\circ$;[[br]]"
              r"b) $B=\sin^2 63^\circ+\cos^2 63^\circ$;\qquad c) $C=\tan 72^\circ\cdot\cot 72^\circ$."),
    "Câu 6": (r"Một cây cau bị giông bão thổi mạnh làm gãy gập xuống làm ngọn cây chạm đất và tạo với mặt đất một góc "
              r"$20^\circ$. Người ta đo được khoảng cách từ ngọn đến gốc cây cau là $7{,}5$ m. Giả sử cây cau mọc vuông góc "
              r"với mặt đất, hãy tính chiều cao của cây cau đó (làm tròn đến chữ số thập phân thứ hai)."),
    "Câu 7a": r"Giải $\triangle ABC$ khi $\widehat{ABC}=60^\circ$ và $AB=8$ cm.",
    "Câu 7b": r"Chứng minh $\triangle AHB\backsim\triangle ADH$ và $AD\cdot AB=AH^2$.",
    "Câu 7c": r"Chứng minh $\tan^2\widehat{DBH}=\dfrac{DA}{DB}$.",
    "Câu 8": (r"Một kĩ sư xây dựng đứng ở vị trí $A$ (nóc của tòa nhà) dùng thiết bị để quan sát trạm phát sóng. Kĩ sư quan "
              r"sát đỉnh $C$ và chân $D$ của trạm phát sóng dưới hai góc nhìn (so với phương ngang) lần lượt là $46^\circ$ và "
              r"$35^\circ$. Biết chiều cao của tòa nhà là $60$ m, hãy tính chiều cao $CD$ của trạm phát sóng (kết quả làm "
              r"tròn đến mét)."),
}
SUA_CHU = [
    "Câu 4 (CTST Thực hành 1): chỉ lấy trường hợp a), ghép số đo góc B vào câu dẫn.",
    "Câu 7 (Thực nghiệm KHGD): lấy ý 1, 2, 3, bỏ ý 4 (VDC).",
]
MA_TRAN = {
    "Câu 1": ("Tính tỉ số lượng giác của góc nhọn khi biết các cạnh", "trả lời ngắn",
              r"$\sin B=\cos C=\dfrac{4}{5}$; $\cos B=\sin C=\dfrac{3}{5}$; $\tan B=\cot C=\dfrac{4}{3}$; $\cot B=\tan C=\dfrac{3}{4}$"),
    "Câu 2": ("Tỉ số lượng giác của hai góc phụ nhau", "trả lời ngắn",
              r"a) ba cặp bằng nhau; b) $\cos 72^\circ\approx 0{,}31$; $\cot 72^\circ\approx 0{,}32$"),
    "Câu 3": ("Tính tỉ số lượng giác bằng máy tính cầm tay", "trả lời ngắn",
              r"$0{,}655$; $0{,}612$; $2{,}689$; $2{,}116$"),
    "Câu 4": ("Tính cạnh góc vuông theo cạnh huyền và góc nhọn", "trả lời ngắn", r"$AC\approx 11{,}76$ cm; $AB\approx 16{,}18$ cm"),
    "Câu 5": ("Tính giá trị biểu thức lượng giác", "tự luận", "$A=0$; $B=1$; $C=1$"),
    "Câu 6": ("Bài toán thực tế dùng một tam giác vuông", "tự luận", r"$\approx 10{,}71$ m"),
    "Câu 7a": ("Giải tam giác vuông", "tự luận", r"$\widehat{C}=30^\circ$; $BC=16$ cm; $AC=8\sqrt{3}$ cm"),
    "Câu 7b": ("Chứng minh hai tam giác đồng dạng và hệ thức về đường cao", "tự luận", "chứng minh"),
    "Câu 7c": ("Chứng minh đẳng thức lượng giác", "tự luận", "chứng minh"),
    "Câu 8": ("Bài toán thực tế ghép hai tam giác vuông", "tự luận", r"$CD\approx 149$ m"),
}
THEN_CHOT = {
    "Câu 1": ["30", r"\dfrac{4}{5}", r"\dfrac{3}{5}", r"\dfrac{4}{3}", r"\dfrac{3}{4}"],
    "Câu 2": ["0,31", "0,32"],
    "Câu 3": ["0,655", "0,612", "2,689", "2,116"],
    "Câu 4": [r"20\cdot\sin36^\circ", "11,76", r"20\cdot\cos36^\circ", "16,18"],
    "Câu 5": ["A=0", "B=1", "C=1"],
    "Câu 6": [r"\tan20^\circ", r"\cos20^\circ", "10,71"],
    "Câu 7": [r"30^\circ", "16", r"8\sqrt{3}", "AH^2", "DH^2", r"\dfrac{DA}{DB}"],
    "Câu 8": ["60", r"\tan35^\circ", r"\tan46^\circ", "149"],
}
PHAM_VI = ("Trọn chương IV (Phiếu 1--4): tỉ số lượng giác của góc nhọn, hai góc phụ nhau, hệ thức giữa cạnh và góc, giải tam "
           "giác vuông, hệ thức về cạnh và đường cao, bài toán thực tế.")

HINH8 = {"pos": "ben", "tikz": (
    r"\begin{tikzpicture}[scale=0.62]\coordinate (B) at (0,0);\coordinate (A) at (0,2.1);\coordinate (D) at (3,0);"
    r"\coordinate (H) at (3,2.1);\coordinate (C) at (3,5.21);"
    r"\draw[thick, ink] (A) -- (B) -- (D) -- (C);\draw[thick, brand!85!black] (A) -- (C);\draw[thick, brand!85!black] (A) -- (D);"
    r"\draw[dashed, thick, gray!80!black] (A) -- (H);\draw[thin] (2.76,2.1) -- (2.76,2.34) -- (3,2.34);"
    r"\draw[thin] (0.24,0) -- (0.24,0.24) -- (0,0.24);\draw[thin] (2.76,0) -- (2.76,0.24) -- (3,0.24);"
    r"\draw[thick, red!75!black] (0.6,2.1) arc (0:46:0.6);\draw[thick, blue!75!black] (0.75,2.1) arc (0:-35:0.75);"
    r"\node[font=\scriptsize, red!75!black] at (1.02,2.47) {$46^\circ$};\node[font=\scriptsize, blue!75!black] at (1.2,1.74) {$35^\circ$};"
    r"\node[font=\footnotesize, left] at (A) {$A$};\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (D) {$D$};\node[font=\footnotesize, right] at (H) {$H$};"
    r"\node[font=\footnotesize, above] at (C) {$C$};\node[font=\scriptsize, left] at (0,1.0) {$60$ m};\end{tikzpicture}")}
# B=(0,0), C=(5.2,0), góc B = 60°: A = (1.3; 2.2517); H = (1.3;0); D = chân vuông góc H xuống AB; E = chân xuống AC
HINH7 = (
    r"\begin{tikzpicture}[scale=0.9]\coordinate (B) at (0,0);\coordinate (C) at (5.2,0);\coordinate (A) at (1.3,2.2517);"
    r"\coordinate (H) at (1.3,0);\coordinate (D) at (0.325,0.5629);\coordinate (E) at (2.275,1.6887);"
    r"\draw[thick, ink] (A) -- (B) -- (C) -- cycle;\draw[thick, brand!85!black] (A) -- (H);"
    r"\draw[thick, orange!85!black] (D) -- (H) -- (E);"
    r"\draw[thin] (1.3,0.2) -- (1.5,0.2) -- (1.5,0);\draw[thin] (1.2,2.0785) -- (1.3732,1.9785) -- (1.4732,2.1517);"
    r"\draw[thin] (0.425,0.7361) -- (0.5982,0.6361) -- (0.4982,0.4629);\draw[thin] (2.1018,1.7887) -- (2.0018,1.6155) -- (2.175,1.5155);"
    r"\node[font=\footnotesize, above] at (A) {$A$};\node[font=\footnotesize, below left] at (B) {$B$};"
    r"\node[font=\footnotesize, below right] at (C) {$C$};\node[font=\footnotesize, below] at (H) {$H$};"
    r"\node[font=\footnotesize, left] at (D) {$D$};\node[font=\footnotesize, above right] at (E) {$E$};\end{tikzpicture}")


TACH_DONG = [  # tách dòng dài để cột điểm không rớt hàng (mỗi chuỗi khớp đúng 1 lần)
    ("Câu 1", r"$\cot B=\dfrac{3}{4}$ và $\sin C", r"$\cot B=\dfrac{3}{4}$,[[br]]$\sin C"),
    ("Câu 7", r" và $\widehat{DBH}=\widehat{DHA}$ nên $\triangle DBH", r" và $\widehat{DBH}=\widehat{DHA}$[[br]]nên $\triangle DBH"),
]


def kiem_dap_so() -> list[str]:
    r = math.radians
    loi = []

    def can(ten, thuc, mong, eps=1e-9):
        if abs(thuc - mong) > eps:
            loi.append(f"{ten}: {thuc} ≠ {mong}")
    can("1", math.hypot(18, 24), 30)
    can("1 sin", 24 / 30, 4 / 5), can("1 cos", 18 / 30, 3 / 5)
    can("2a", math.sin(r(72)), math.cos(r(18))), can("2a tan", math.tan(r(72)), 1 / math.tan(r(18)))
    can("2b", round(math.cos(r(72)), 2), .31), can("2b cot", round(1 / math.tan(r(72)), 2), .32)
    for t, v, m in [("3a", math.sin(r(40.9)), .655), ("3b", math.cos(r(52.25)), .612), ("3c", math.tan(r(69.6)), 2.689),
                    ("3d", 1 / math.tan(r(25.3)), 2.116)]:
        can(t, round(v, 3), m)
    can("4 AC", round(20 * math.sin(r(36)), 2), 11.76), can("4 AB", round(20 * math.cos(r(36)), 2), 16.18)
    can("5a", math.sin(r(35)) + math.cos(r(67)) - math.cos(r(55)) - math.sin(r(23)), 0)
    can("6", round(7.5 * math.tan(r(20)) + 7.5 / math.cos(r(20)), 2), 10.71)
    can("7a BC", 8 / math.cos(r(60)), 16), can("7a AC", 8 * math.tan(r(60)), 8 * math.sqrt(3))
    # 7b, 7c: kiểm bằng toạ độ với vài tam giác
    for b in (0.5, 0.9, 1.2):
        ab = 8.0
        ah, bh = ab * math.sin(b), ab * math.cos(b)
        bd = bh * math.cos(b)
        can("7b", (ab - bd) * ab, ah ** 2, 1e-7), can("7c", math.tan(b) ** 2, (ab - bd) / bd, 1e-7)
    ah8 = 60 / math.tan(r(35))
    can("8", round(60 + ah8 * math.tan(r(46))), 149)
    return loi


def nguon_ngan(r: dict) -> str:
    return re.sub(r"\s*\((?:tr\.PDF|tr\.in)[^)]*\)", "", r["nguon"]).replace("&", "\\&").replace("'", "")


def de_spec(rows: dict) -> dict:
    cau = [{"ma": c, "dang": f"{MA_TRAN[c][0]} — {nguon_ngan(rows[ma])}", "band": muc, "diem": d, "phut": ph,
            "hinh_thuc": MA_TRAN[c][1], "dap_an": MA_TRAN[c][2]} for c, ma, muc, d, ph in DE_KT]
    return {
        "slug": "thuyet-minh-de-lop-9c-chuong-04-he-thuc-luong-tam-giac-vuong",
        "title": f"Chương IV. {TEN} • kiểm tra chương (45 phút)",
        "grade": "lop-9", "subject": "hinh-hoc", "tier": "C", "chuong": "Chương IV (Bài 11, Bài 12 SGK, hệ thức đường cao; 4 phiếu)",
        "ghi_chu": [
            "Kiểm tra chương IV 9C làm trong $45$ phút cuối buổi Phiếu 4 (ôn tập chương).",
            "Mọi câu lấy nguyên văn từ ngân hàng phân dạng chương IV (đề thi Hà Nội, SGK, sách hướng dẫn thi vào 10), "
            "không trùng câu nào của Phiếu 1--4.",
            "Tầng C: NB $4$ điểm, TH $4$ điểm, VD $2$ điểm, không VDC.",
            "Tờ đề học sinh không in đáp số, không in nguồn; ma trận và đáp án chi tiết ở thư mục \\texttt{kiem-tra-chuong/}.",
        ],
        "de": [{"ma": "KT-IV-9C", "ten": f"Đề kiểm tra Chương IV — {TEN} (45 phút)", "tuan": 8, "phut": PHUT,
                "diem_toi_da": 10.0, "pham_vi": PHAM_VI, "cau": cau}],
    }


def para(t: str) -> dict:
    return {"type": "para", "text": t}


def to_de() -> dict:
    dem = {"NB": 0, "TH": 0, "VD": 0}
    bl = {}
    for c, _ma, muc, d, _ph in DE_KT:
        dem[muc] += 1
        y = re.fullmatch(r"Câu \d+([a-c])", c)
        diem = f"{d:.1f}".replace(".", ",")
        bl[c] = {"type": "problem", "label": f"{y.group(1)})" if y else f"{c}.", "level": LV[muc], "tier": "onclass",
                 "dang_id": f"{muc}{dem[muc]}", "statement": rf"\textbf{{({diem} điểm)}} " + DE[c]}
    bl["Câu 8"]["figure"] = HINH8
    stages = [
        ("review", [para("\\textbf{PHẦN I (4,0 điểm).}")] + [bl[f"Câu {i}"] for i in range(1, 5)]),
        ("concept", [para("\\textbf{PHẦN II (6,0 điểm).}"), bl["Câu 5"], bl["Câu 6"]]),
        ("practice1", [para(DAN7), bl["Câu 7a"], bl["Câu 7b"], bl["Câu 7c"]]),
        ("practice2", [bl["Câu 8"]]),
        ("reflection", [para("\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}")]),
    ]
    return {"slug": "de-kiem-tra-chuong-iv-lop-9c", "title": f"Đề kiểm tra Chương IV — {TEN} (45 phút)",
            "eyebrow": "LỚP 9C • KIỂM TRA CHƯƠNG IV", "grade_label": "Lớp 9 • Hình học", "class_tier": "C",
            "theme": "de_thi",
            "stages": [{"kind": k, "number": i, "title": "", "blocks": b} for i, (k, b) in enumerate(stages, 1)]}


def soat_gemini(kq: dict) -> list[str]:
    loi, diem = [], {}
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    for c, _m, _muc, d, _ph in DE_KT:
        diem[c.rstrip("abc")] = diem.get(c.rstrip("abc"), 0) + d
    for c, d in diem.items():
        t = cau.get(c)
        if t is None:
            loi.append(f"thiếu đáp án {c}")
            continue
        tong = sum(float(v.replace(",", ".")) for v in re.findall(r"\((\d+(?:,\d+)?)đ\)", t))
        if abs(tong - d) > 1e-9:
            loi.append(f"barem {c}: cộng {tong} ≠ {d}")
        gon = re.sub(r"\s|\\,|\\left|\\right|\\!", "", t).replace("{,}", ",")
        loi += [f"{c} thiếu {k}" for k in THEN_CHOT[c] if k not in gon]
        if "Vậy" not in t:
            loi.append(f"{c} thiếu câu Vậy")
    for v in [kq["bieu_diem"], kq["tru_diem"], *cau.values()]:
        for pat in CAM:
            m = re.search(pat, v)
            if m:
                loi.append(f"từ cấm /{pat}/: …{v[max(0, m.start() - 30):][:70]}")
    return loi


def bang_ma_tran() -> tuple[str, str]:
    tong = {m: [0.0, 0.0] for m in LV}
    dong = ""
    for c, _m, muc, d, ph in DE_KT:
        dong += f"{c.replace('Câu ', '')} & {MA_TRAN[c][0]} & {muc} & ${so(d)}$ & ${so(ph)}$ \\\\ \\hline\n"
        tong[muc][0] += d
        tong[muc][1] += ph
    bang = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.15}\n\\begin{tabular}{|c|p{9.0cm}|c|c|c|}\n\\hline\n"
            "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} \\\\ \\hline\n"
            + dong + "\\end{tabular}\\end{center}")

    def hang(ten, i):
        o = " & ".join(f"${so(v[i])}$" for v in tong.values())
        return f"{ten} & {o} & \\textbf{{{so(sum(v[i] for v in tong.values()))}}} \\\\ \\hline\n"
    bt = ("\\begin{center}\\footnotesize\n\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n"
          "\\textbf{Mức} & \\textbf{NB} & \\textbf{TH} & \\textbf{VD} & \\textbf{Tổng} \\\\ \\hline\n"
          + hang("Điểm", 0) + hang("Phút", 1) + "\\end{tabular}\\end{center}")
    return bang, bt


def ma_tran_dap_an(rows: dict, kq: dict) -> dict:
    bang, bt = bang_ma_tran()
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    nguon = "[[br]]".join(f"\\textbf{{{c}:}} {nguon_ngan(rows[ma])}." for c, ma, *_ in DE_KT)

    def nhom(*n):
        return [para(cau[f"Câu {i}"]) for i in n]
    stages = [
        ("review", "Ma trận đề", [
            para(f"\\textbf{{Thời gian:}} ${PHUT}$ phút, thang điểm $10$, làm ở cuối buổi Phiếu 4 (ôn tập chương). "
                 f"\\textbf{{Phạm vi:}} {PHAM_VI} Học sinh làm ước ${so(sum(r[4] for r in DE_KT))}$ phút."),
            para(bang), para(bt)]),
        ("concept", "Đáp án Phần I (Câu 1 -- Câu 4)", nhom(1, 2, 3, 4)),
        ("practice1", "Đáp án Câu 5 và Câu 6", nhom(5, 6)),
        ("practice2", "Đáp án Câu 7 và Câu 8", [para("\\begin{center}" + HINH7 + "\\end{center}")] + nhom(7, 8)),
        ("reflection", "Biểu điểm tổng hợp", [
            para(kq["bieu_diem"]), para(kq["tru_diem"]), para("{\\small\\textbf{Nguồn đề}[[br]]" + nguon + "}")]),
    ]
    return {"slug": "ma-tran-va-dap-an-kiem-tra-chuong-iv-lop-9c", "title": "Ma trận và đáp án — Kiểm tra Chương IV",
            "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CHƯƠNG IV", "grade_label": "Lớp 9 • Hình học",
            "class_tier": "C", "theme": "de_thi",
            "stages": [{"kind": k, "number": i, "title": t, "blocks": b} for i, (k, t, b) in enumerate(stages, 1)]}


def main() -> int:
    rows = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}
    loi = kiem_dap_so()
    nhan = [c for c, *_ in DE_KT]
    if nhan != list(MA_TRAN) or nhan != list(DE):
        loi.append("DE_KT lệch MA_TRAN/DE")
    loi += [f"{c}: mã {ma} không có trong ngân hàng" for c, ma, *_ in DE_KT if ma not in rows]
    if abs(sum(r[3] for r in DE_KT) - 10) > 1e-9 or sum(r[4] for r in DE_KT) > PHUT:
        loi.append("tổng điểm ≠ 10 hoặc phút > 45")
    if not loi:
        print("số liệu SẠCH, 10 điểm,", sum(r[4] for r in DE_KT), "phút")
        ghi(D / "de-kiem-tra.json", de_spec(rows))
        ghi(KT / "de-kiem-tra-chuong-iv.json", to_de())
        if "--dap-an" in sys.argv:
            kq = nap_kq(XONG)
            print("ghi_chu Gemini:", kq.get("ghi_chu") or "(trống)")
            for ma, cu, moi in TACH_DONG:
                c = next(x for x in kq["cau"] if x["ma"] == ma)
                if c["text"].count(cu) != 1:
                    loi.append(f"{ma}: không thấy chỗ tách dòng")
                c["text"] = c["text"].replace(cu, moi)
            loi += soat_gemini(kq)
            if not loi:
                print("đáp án Gemini: soát SẠCH")
                ghi(KT / "ma-tran-va-dap-an-kiem-tra-chuong-iv.json", ma_tran_dap_an(rows, kq))
    for x in loi:
        print("✗", x)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
