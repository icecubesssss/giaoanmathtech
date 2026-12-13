#!/usr/bin/env python3
"""Dựng ĐỀ KIỂM TRA CHƯƠNG II Đại số 9C (90′) — PT quy về bậc nhất, BĐT, BPT bậc nhất một ẩn.

Danh sách câu: `DE_KT` trong scripts/khung_ch2_9c_luat_30_11.py (Thầy duyệt khung 11/12/2026; Câu 13 Thầy giữ).
Đề NGUYÊN VĂN ngân hàng `inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json` (đã soi ảnh trang nguồn),
chỉ đổi sang LaTeX (chỗ đổi chữ ghi ở SUA_CHU). Đáp số kiểm bằng SymPy (hàm `kiem_dap_so`). Chữ đáp án + barem
do Gemini viết (scripts/gemini/viec_1112_kt_ch2_9c.py → storage/gemini/xong/kt-9c-ch2-dap-an.json).

    .venv/bin/python scripts/dung_kt_ch2_9c.py            # kiểm số, ghi de-kiem-tra.json + tờ đề HS
    .venv/bin/python scripts/dung_kt_ch2_9c.py --dap-an   # + soát kết quả Gemini, ghi ma trận–đáp án

Ghi: <ch.II>/de-kiem-tra.json · <ch.II>/kiem-tra-chuong/{de-kiem-tra-chuong-ii, ma-tran-va-dap-an-kiem-tra-chuong-ii}.json
"""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from khung_ch2_9c_luat_30_11 import BANK, DE_KT  # noqa: E402

D = ROOT / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
KT = D / "kiem-tra-chuong"
XONG = ROOT / "storage/gemini/xong/kt-9c-ch2-dap-an.json"
XONG_SUA = ROOT / "storage/gemini/xong/kt-9c-ch2-sua.json"  # lượt sửa (nếu có): {"cau": [{ma, text}], "ghi_chu"}
PHUT = 90


def de(diem: str, st: str) -> str:
    return rf"\textbf{{({diem} điểm)}} " + st


# ── Đề HS (nguyên văn ngân hàng → LaTeX). Khoá = nhãn câu in trên đề. ─────────────────────
# câu: (mã, level, dang_id, statement, options|None, đáp án TN|None)
DE = {
    "Câu 1": ("ck1-dong-da-2025-I1", 1, "NB1", de("0,5", "Giải phương trình $(x+1)(2x-3)=0$."), None, None),
    "Câu 2": ("cd9-tr009-3/a", 1, "NB2",
              de("0,5", r"Cho phương trình $\dfrac{2x+1}{2x}=1-\dfrac{2}{x-3}$. "
                        "Tìm điều kiện xác định của phương trình."), None, None),
    "Câu 3": ("tl-pbt-tr035-14", 1, "NB3",
              de("1,0", r"Hãy chỉ ra các bất đẳng thức diễn tả mỗi khẳng định sau:[[br]]"
                        r"1) $n$ nhỏ hơn $36$;\qquad 2) $x$ nhỏ hơn hoặc bằng $3$;[[br]]"
                        r"3) $y$ lớn hơn hoặc bằng $0$;\qquad 4) $a$ không lớn hơn $13$."), None, None),
    "Câu 4": ("ctst9-tr036-1", 1, "NB4",
              de("1,0", r"Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?[[br]]"
                        r"a) $2x-5>0$;\qquad b) $3y+1\ge 0$;\qquad c) $0x-3<0$;\qquad d) $x^2>0$."), None, None),
    "Câu 5": ("cd9-tr038-2", 1, "NB5",
              de("0,5", r"Kiểm tra xem $x=-7$ có phải là nghiệm của bất phương trình bậc nhất $2x+15\ge 0$ hay không?"),
              None, None),
    "Câu 6": ("tl-hk1bt-tr003-2", 1, "NB6",
              de("0,5", "Cho hai số thực $a$, $b$ sao cho $a<b$. Phát biểu nào sau đây là sai:"),
              ["$a+2<b+2$", "$a-2<b-2$", "$2a<2b$", "$-2a<-2b$"], "D"),
    "Câu 7": ("ck1-phuc-tho-2024-II2/a", 2, "TH1", de("0,75", "Giải phương trình $(x-2)^2-5x(2-x)=0$."), None, None),
    "Câu 8": ("ck1-nhat-tan-2025-I/a", 2, "TH2",
              de("1,0", r"Giải phương trình $\dfrac{1}{x-1}-\dfrac{4x}{x^2-1}=\dfrac{x-1}{x+1}$."), None, None),
    "Câu 9": ("ctst9-tr030-5", 2, "TH3",
              de("0,5", r"Cho hai số $m$, $n$ thoả mãn $0<m^2<n^2$. Chứng tỏ $\dfrac{3}{2}m^2<2n^2$."), None, None),
    "Câu 10": ("ck1-dong-anh-2024-I1b", 2, "TH4",
               de("0,75", r"Giải bất phương trình $\dfrac{4x-2}{3}+x\le\dfrac{1+5x}{4}$."), None, None),
    "Câu 11": ("ck1-tan-trieu-2025-3_2", 2, "TH5",
               de("1,0", r"Một công ty đang thực hiện một chiến dịch quảng cáo trên mạng xã hội. Mục tiêu của công ty "
                         r"là thu hút được ít nhất $50\,000$ lượt tương tác (like, share, comment) trong tổng thời gian "
                         r"chiến dịch. Biết rằng, trong tuần đầu tiên công ty đã đạt được $12\,500$ lượt tương tác. Kể từ "
                         r"tuần thứ hai trở đi, trung bình mỗi tuần công ty dự kiến sẽ thu hút được $4500$ lượt tương tác. "
                         r"Hỏi công ty cần phải duy trì ít nhất bao nhiêu tuần nữa (kể từ tuần thứ hai) để đạt mục tiêu "
                         r"đề ra?"), None, None),
    # 12/12: thay ck1-duc-giang-2025-III2 (ca nô, trùng P3 chương I) — điều phối sửa SUA_KT của khung
    "Câu 12": ("ck1-phuc-dong-2025-d901-III1", 3, "VD1",
               de("2,0", r"Một người đi xe đạp từ $A$ đến $B$ với tốc độ trung bình $15$ km/h. Lúc về người đó chỉ đi "
                         r"với tốc độ $12$ km/h, nên thời gian về nhiều hơn thời gian đi là $45$ phút. Tính quãng đường "
                         r"$AB$?"), None, None),
    # "Câu 13" tl-bdt-tr008-3: 12/12 Thầy chốt BỎ (không có trong đề thi), Câu 12 nâng 2 điểm
}

# Chỗ đổi chữ so với nguyên văn ngân hàng (báo Thầy).
SUA_CHU = [
    "Câu 1 (ck1-dong-da-2025-I1): lệnh gốc \"Giải phương trình, bất phương trình, hệ phương trình sau. 1)\" đổi thành "
    "\"Giải phương trình\" (chỉ lấy ý 1).",
    "Câu 2 (cd9-tr009-3/a, SGK CD Hoạt động 3): chỉ lấy ý a; bỏ nhãn \"(2)\" và lệnh \"Hãy giải phương trình (2) theo "
    "các bước sau\".",
    "Câu 12 (ck1-phuc-dong-2025-d901-III1): lệnh gốc \"Giải các bài toán sau bằng cách lập phương trình hoặc hệ "
    "phương trình 1.\" bỏ (chỉ lấy ý 1); \"15km/h\", \"12km/h\" viết tách số và đơn vị.",
    "Câu 7 (ck1-phuc-tho-2024-II2/a), Câu 8 (ck1-nhat-tan-2025-I/a), Câu 10 (ck1-dong-anh-2024-I1b): lệnh gốc "
    "\"Giải các phương trình (và bất phương trình) sau\" đổi thành lệnh cho một ý.",
]

# Ma trận: câu → (nội dung, hình thức, đáp số ngắn). Mức/điểm/phút/mã lấy từ DE_KT.
MA_TRAN = {
    "Câu 1": ("Giải phương trình tích dạng $(ax+b)(cx+d)=0$ (C2-01)", "tự luận", r"$x=-1$ hoặc $x=\dfrac{3}{2}$"),
    "Câu 2": ("Tìm điều kiện xác định của phương trình chứa ẩn ở mẫu (C2-02)", "điền khuyết", r"$x\ne 0$ và $x\ne 3$"),
    "Câu 3": ("Dùng bất đẳng thức diễn tả khẳng định (C2-04)", "điền khuyết",
              r"$n<36$; $x\le 3$; $y\ge 0$; $a\le 13$"),
    "Câu 4": ("Nhận biết bất phương trình bậc nhất một ẩn (C2-08)", "trắc nghiệm", "a), b) là; c), d) không"),
    "Câu 5": ("Kiểm tra một số có là nghiệm của bất phương trình (C2-08)", "tự luận", r"có ($2\cdot(-7)+15=1\ge 0$)"),
    "Câu 6": ("Tính chất liên hệ giữa thứ tự và phép cộng, phép nhân (C2-04)", "trắc nghiệm", "D"),
    "Câu 7": ("Phương trình đưa về phương trình tích: đổi dấu, đặt nhân tử chung (C2-01)", "tự luận",
              r"$x=2$ hoặc $x=\dfrac{1}{3}$"),
    "Câu 8": ("Giải phương trình chứa ẩn ở mẫu, loại giá trị không thoả mãn điều kiện (C2-02)", "tự luận",
              r"$x=0$ (loại $x=-1$)"),
    "Câu 9": ("Chứng minh bất đẳng thức bằng tính chất nhân và bắc cầu (C2-05)", "tự luận",
              r"$\dfrac{3}{2}m^2<\dfrac{3}{2}n^2<2n^2$"),
    "Câu 10": ("Giải bất phương trình có mẫu số, đưa về bậc nhất (C2-09)", "tự luận", r"$x\le\dfrac{11}{13}$"),
    "Câu 11": ("Giải bài toán thực tế bằng cách lập bất phương trình (C2-10)", "tự luận", "ít nhất $9$ tuần"),
    "Câu 12": ("Giải bài toán bằng cách lập phương trình: chuyển động đi và về, thời gian chênh lệch (C2-03)", "tự luận",
               "$45$ km"),
}


def kiem_dap_so() -> list[str]:
    """Giải lại mọi câu bằng SymPy; trả danh sách lỗi."""
    from sympy import (Interval, Poly, Rational as R, S, cancel, ceiling, expand, factor, oo, solve,
                       solve_univariate_inequality, symbols, together)
    x, a, b, c, m, n = symbols("x a b c m n", real=True)
    y = symbols("y")
    loi = []

    def can(ten, thuc, mong):
        if thuc != mong:
            loi.append(f"{ten}: tính ra {thuc} ≠ {mong}")
    can("Câu 1", sorted(solve((x + 1) * (2 * x - 3), x)), [-1, R(3, 2)])
    can("Câu 2", sorted(solve(2 * x * (x - 3), x)), [0, 3])
    can("Câu 4", [Poly(2 * x - 5, x).degree(), Poly(3 * y + 1, y).degree(), Poly(0 * x - 3, x).degree(),
                  Poly(x ** 2, x).degree()], [1, 1, 0, 2])
    can("Câu 5", 2 * (-7) + 15 >= 0, True)
    a0, b0 = 1, 2  # a < b
    can("Câu 6 (A,B,C đúng; D sai)", [a0 + 2 < b0 + 2, a0 - 2 < b0 - 2, 2 * a0 < 2 * b0, -2 * a0 < -2 * b0],
        [True, True, True, False])
    can("Câu 7 nhân tử", expand((x - 2) ** 2 - 5 * x * (2 - x) - (x - 2) * (6 * x - 2)), 0)
    can("Câu 7", sorted(solve((x - 2) ** 2 - 5 * x * (2 - x), x)), [R(1, 3), 2])
    vt = 1 / (x - 1) - 4 * x / (x ** 2 - 1) - (x - 1) / (x + 1)
    can("Câu 8 khử mẫu", expand((x + 1) - 4 * x - (x - 1) ** 2), -x ** 2 - x)
    can("Câu 8 PT sau khử mẫu", sorted(solve(-x ** 2 - x, x)), [-1, 0])
    can("Câu 8", solve(vt, x), [0])
    # Câu 9: 2n² − (3/2)m² = (3/2)(n² − m²) + (1/2)n² > 0 khi 0 < m² < n²
    can("Câu 9", expand(2 * n ** 2 - R(3, 2) * m ** 2 - (R(3, 2) * (n ** 2 - m ** 2) + R(1, 2) * n ** 2)), 0)
    can("Câu 10 khử mẫu", expand(12 * ((4 * x - 2) / 3 + x) - 12 * (1 + 5 * x) / 4), 13 * x - 11)
    can("Câu 10", solve_univariate_inequality((4 * x - 2) / 3 + x <= (1 + 5 * x) / 4, x, relational=False),
        Interval(-oo, R(11, 13)))
    can("Câu 11 BPT", solve_univariate_inequality(12500 + 4500 * x >= 50000, x, relational=False),
        Interval(R(25, 3), oo))
    can("Câu 11", ceiling(R(25, 3)), 9)
    can("Câu 12 khử mẫu", expand(60 * (x / 12 - x / 15)), x)
    can("Câu 12", solve(x / 12 - x / 15 - R(3, 4), x), [45])
    hieu = (a ** 2 + b ** 2 + c ** 2) / 3 - ((a + b + c) / 3) ** 2
    can("Câu 13", expand(9 * hieu - ((a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2)), 0)
    can("Câu 13 tử", expand(3 * (a ** 2 + b ** 2 + c ** 2) - (a + b + c) ** 2),
        expand(2 * a ** 2 + 2 * b ** 2 + 2 * c ** 2 - 2 * a * b - 2 * b * c - 2 * c * a))
    _ = (S, cancel, together)
    return loi


def so(v: float) -> str:
    return f"{v:g}".replace(".", "{,}")


def nap_rows() -> dict:
    return {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}


def goc(ma: str) -> str:
    return ma.split("/")[0]


def nguon_ngan(r: dict) -> str:
    t = re.sub(r"\s*\(tr\.PDF[^)]*\)", "", r["nguon"])
    t = re.sub(r"\s*\(tr\.in[^)]*\)", "", t)
    # "Mở rộng" trong nguồn Câu 13 làm renderer tưởng tiêu đề mục BÀI TẬP MỞ RỘNG ⇒ chèn ~
    return t.replace("&", "\\&").replace("'", "").replace("Mở rộng", "Mở~rộng")


def bang_ma_tran():
    dong = []
    tong = {"NB": [0.0, 0.0], "TH": [0.0, 0.0], "VD": [0.0, 0.0]}
    for cau, _ma, muc, d, ph, _ghi in DE_KT:
        dong.append(f"{cau.replace('Câu ', '')} & {MA_TRAN[cau][0]} & {muc} & ${so(d)}$ & ${so(ph)}$ \\\\ \\hline\n")
        tong[muc][0] += d
        tong[muc][1] += ph
    bang = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.15}\n"
            "\\begin{tabular}{|c|p{9.0cm}|c|c|c|}\n\\hline\n"
            "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} \\\\ \\hline\n"
            + "".join(dong) + "\\end{tabular}\\end{center}")
    tp = sum(v[1] for v in tong.values())
    bt = ("\\begin{center}\\footnotesize\n\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n"
          "\\textbf{Mức} & \\textbf{NB} & \\textbf{TH} & \\textbf{VD} & \\textbf{Tổng} \\\\ \\hline\n"
          f"Điểm & ${so(tong['NB'][0])}$ & ${so(tong['TH'][0])}$ & ${so(tong['VD'][0])}$ & \\textbf{{10}} \\\\ \\hline\n"
          f"Phút & ${so(tong['NB'][1])}$ & ${so(tong['TH'][1])}$ & ${so(tong['VD'][1])}$ & \\textbf{{{so(tp)}}} \\\\ \\hline\n"
          "\\end{tabular}\\end{center}")
    return bang, bt, tong


PHAM_VI = ("Trọn chương II (Phiếu 1--4): phương trình tích, phương trình chứa ẩn ở mẫu, giải bài toán bằng cách lập "
           "phương trình; bất đẳng thức và tính chất, chứng minh bất đẳng thức (tính chất, xét hiệu); bất phương trình "
           "bậc nhất một ẩn (nhận biết, nghiệm, giải, lập bất phương trình).")


def de_spec(rows: dict) -> dict:
    cau = []
    for c, ma, muc, d, ph, _ghi in DE_KT:
        nd, ht, da = MA_TRAN[c]
        cau.append({"ma": c, "dang": f"{nd} — {nguon_ngan(rows[goc(ma)])}", "band": muc, "diem": d, "phut": ph,
                    "hinh_thuc": ht, "dap_an": da})
    return {
        "slug": "thuyet-minh-de-lop-9c-chuong-02-bat-dang-thuc-bat-phuong-trinh",
        "title": "Chương II. Phương trình và bất phương trình bậc nhất một ẩn • kiểm tra chương (90 phút)",
        "grade": "lop-9", "subject": "dai-so", "tier": "C",
        "chuong": "Chương II (Bài 4 – Bài 6 SGK), bản luật 30/11 (4 phiếu)",
        "ghi_chu": [
            "Kiểm tra chương II 9C làm trong $90$ phút ở buổi Phiếu 4 (ôn tập chương), như chương I.",
            "100\\% câu lấy NGUYÊN VĂN từ ngân hàng phân dạng chương II (đề thi Hà Nội, SGK Cánh Diều, Chân trời "
            "sáng tạo, tài liệu tham khảo), không trùng câu nào của Phiếu 1--4 (khung KHUNG-CHUONG-II-LUAT-30-11).",
            "Tầng C: NB $4$ điểm, TH $4$ điểm, VD $2$ điểm (một bài lập phương trình $2$ điểm), không VDC; xếp câu từ dễ đến khó. "
            "Thầy chốt 12/12/2026: bỏ câu chứng minh bất đẳng thức xét hiệu (không có trong đề thi), không thay.",
            "KHÔNG dùng dấu $\\Leftrightarrow$ trong lời giải; bất phương trình biến đổi từng dòng, nhân hoặc chia "
            "với số âm thì nêu rõ đổi chiều; phương trình chứa ẩn ở mẫu có điều kiện xác định và đối chiếu điều kiện.",
            "Tờ đề học sinh không in đáp số, không in nguồn; ma trận và đáp án chi tiết ở thư mục \\texttt{kiem-tra-chuong/}.",
        ],
        "de": [{
            "ma": "KT-II-9C",
            "ten": "Đề kiểm tra Chương II — Phương trình và bất phương trình bậc nhất một ẩn (90 phút)",
            "tuan": 12, "phut": PHUT, "diem_toi_da": 10.0, "pham_vi": PHAM_VI, "cau": cau}],
    }


def bai(c: str) -> dict:
    _ma, lv, did, st, op, da = DE[c]
    p = {"type": "problem", "label": f"{c}.", "level": lv, "tier": "onclass", "dang_id": did, "statement": st}
    if op:
        p["options"] = op
        p["answer"] = da
    return p


def to_de() -> dict:
    def para(t):
        return {"type": "para", "text": t}
    stages = [
        {"kind": "review", "number": 1, "title": "",
         "blocks": [para("\\textbf{PHẦN I (4,0 điểm).}")] + [bai(f"Câu {i}") for i in range(1, 7)]},
        {"kind": "concept", "number": 2, "title": "",
         "blocks": [para("\\textbf{PHẦN II (6,0 điểm).}")] + [bai(f"Câu {i}") for i in (7, 8, 9)]},
        {"kind": "practice1", "number": 3, "title": "", "blocks": [bai("Câu 10"), bai("Câu 11")]},
        {"kind": "practice2", "number": 4, "title": "", "blocks": [bai("Câu 12")]},
        {"kind": "reflection", "number": 5, "title": "",
         "blocks": [para("\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}")]},
    ]
    return {"slug": "de-kiem-tra-chuong-ii-lop-9c",
            "title": "Đề kiểm tra Chương II — Phương trình và bất phương trình bậc nhất một ẩn (90 phút)",
            "eyebrow": "LỚP 9C • KIỂM TRA CHƯƠNG II", "grade_label": "Lớp 9 • Đại số", "class_tier": "C",
            "theme": "de_thi", "stages": stages}


CAM = [r"\bem\b", r"các em", r"[Tt]heo em", r"[Hh]ôm nay", r"\bKiểm\b(?! tra)", r"\bSoi\b", r"\\times",
       r"\\smallskip", r"⇔", r"\\Leftrightarrow", r"\\iff", r"[Tt]ương đương", r"Do đó", r"[Ss]uy ra", r"Mặt khác",
       r"Như vậy", r"\bPT\b", r"\bBPT\b", r"\bĐK", r"\bTM\b", r"\bBĐT\b", r"viết lại", r"[Nn]háp"]

# Số then chốt mỗi câu phải có (so sau khi bỏ khoảng trắng, \left \right \,).
THEN_CHOT = {
    "Câu 1": ["x=-1", r"x=\dfrac{3}{2}"],
    "Câu 2": [r"x\ne0", r"x\ne3"],
    "Câu 3": ["n<36", r"x\le3", r"y\ge0", r"a\le13"],
    "Câu 4": ["a)", "b)", "c)", "d)"],
    "Câu 5": ["=1", "-7"],
    "Câu 6": ["D", "-2a>-2b"],
    "Câu 7": ["(x-2)", "6x-2", "x=2", r"x=\dfrac{1}{3}"],
    "Câu 8": [r"x\ne1", r"x\ne-1", "x=0", "x=-1"],
    "Câu 9": [r"\dfrac{3}{2}m^2<\dfrac{3}{2}n^2", r"\dfrac{3}{2}n^2<2n^2"],
    "Câu 10": [r"13x\le11", r"x\le\dfrac{11}{13}"],
    "Câu 11": ["12500+4500x", "50000", r"\dfrac{25}{3}", "9"],
    "Câu 12": [r"\dfrac{x}{15}", r"\dfrac{x}{12}", r"\dfrac{3}{4}", "x=45", "45"],
}


def nap_kq(p: Path) -> dict:
    raw = json.loads(p.read_text())
    kq = raw.get("ket_qua") or raw
    if isinstance(kq, str):
        kq = ast.literal_eval(kq)
    return kq


# Sửa tay sau Gemini (mỗi chuỗi phải khớp đúng 1 lần).
SUA_GEMINI = [
    ("Câu 1", "Phương trình $(x+1)(2x-3)=0$ xảy ra khi $x+1=0$ hoặc $2x-3=0$.",
     "Vì $(x+1)(2x-3)=0$ nên $x+1=0$ hoặc $2x-3=0$."),
]


def sua_gemini(kq: dict) -> list[str]:
    loi = []
    for ma, cu, moi in SUA_GEMINI:
        for c in kq["cau"]:
            if c["ma"] == ma:
                if c["text"].count(cu) != 1:
                    loi.append(f"sửa tay {ma}: không khớp đúng 1 lần '{cu[:40]}'")
                c["text"] = c["text"].replace(cu, moi)
    return loi


def soat_gemini(kq: dict) -> list[str]:
    loi = []
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    for c, _ma, _muc, d, *_ in DE_KT:
        t = cau.get(c)
        if t is None:
            loi.append(f"thiếu đáp án {c}")
            continue
        tong = sum(float(v.replace(",", ".")) for v in re.findall(r"\((\d+(?:,\d+)?)đ\)", t))
        if abs(tong - d) > 1e-9:
            loi.append(f"barem {c}: cộng {tong} ≠ {d}")
        gon = re.sub(r"\s|\\,|\\left|\\right|\\;|\\!", "", t).replace("\\geq", "\\ge").replace("\\leq", "\\le") \
            .replace("\\neq", "\\ne").replace("\\frac", "\\dfrac").replace("\\ddfrac", "\\dfrac").replace("{,}", "")
        for k in THEN_CHOT[c]:
            if k.replace(" ", "") not in gon:
                loi.append(f"{c} thiếu số then chốt {k}")
        if "Vậy" not in t and c != "Câu 6":
            loi.append(f"{c} thiếu câu Vậy")
    for v in [kq["bieu_diem"], kq["tru_diem"], *cau.values()]:
        for pat in CAM:
            mm = re.search(pat, v)
            if mm:
                loi.append(f"từ cấm /{pat}/: …{v[max(0, mm.start() - 30):][:70]}")
    return loi


def ma_tran_dap_an(rows: dict, kq: dict) -> dict:
    bang, bt, _ = bang_ma_tran()
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    nguon = "[[br]]".join(f"\\textbf{{{c}:}} {nguon_ngan(rows[goc(ma)])} (mã {ma.replace('_', chr(92) + '_')})." for c, ma, *_ in DE_KT)

    def para(t):
        return {"type": "para", "text": t}

    def nhom(*so_cau):
        return [para(cau[f"Câu {i}"]) for i in so_cau]
    head = {"kind": "review", "number": 1, "title": "Ma trận đề", "blocks": [
        para("\\textbf{ĐỀ KIỂM TRA CHƯƠNG II — PHƯƠNG TRÌNH VÀ BẤT PHƯƠNG TRÌNH BẬC NHẤT MỘT ẨN (LỚP 9C)} "
             f"(${PHUT}$ phút, thang điểm $10$, buổi Phiếu 4 ôn tập chương). \\textbf{{Phạm vi:}} " + PHAM_VI +
             " Mọi câu lấy nguyên văn từ ngân hàng phân dạng chương II, không trùng câu nào của Phiếu 1--4. "
             f"Học sinh làm ước ${so(sum(r[4] for r in DE_KT))}$ phút."),
        para(bang), para(bt)]}
    stages = [head,
              {"kind": "concept", "number": 2, "title": "Đáp án Phần I (Câu 1 -- Câu 6)", "blocks": nhom(1, 2, 3, 4, 5, 6)},
              {"kind": "practice1", "number": 3, "title": "Đáp án Câu 7 -- Câu 10", "blocks": nhom(7, 8, 9, 10)},
              {"kind": "practice2", "number": 4, "title": "Đáp án Câu 11 và Câu 12", "blocks": nhom(11, 12)},
              {"kind": "reflection", "number": 5, "title": "Biểu điểm tổng hợp",
               "blocks": [para(kq["bieu_diem"]), para(kq["tru_diem"]),
                          para("{\\small\\textbf{Nguồn đề} (ngân hàng \\texttt{inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json}).[[br]]" + nguon + "}")]}]
    return {"slug": "ma-tran-va-dap-an-kiem-tra-chuong-ii-lop-9c",
            "title": "Ma trận và đáp án — Kiểm tra Chương II",
            "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CHƯƠNG II", "grade_label": "Lớp 9 • Đại số",
            "class_tier": "C", "theme": "de_thi", "stages": stages}


def ghi(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("ghi", path.relative_to(ROOT))


def main() -> int:
    rows = nap_rows()
    loi = kiem_dap_so()
    nhan = [c for c, *_ in DE_KT]
    if nhan != list(MA_TRAN) or nhan != list(DE):
        loi.append(f"DE_KT lệch MA_TRAN/DE: {nhan}")
    muc_lv = {"NB": 1, "TH": 2, "VD": 3}
    for c, ma, muc, d, *_ in DE_KT:
        if goc(ma) not in rows:
            loi.append(f"{c}: mã {ma} không có trong ngân hàng")
        if DE[c][0] != ma:
            loi.append(f"{c}: mã tờ đề {DE[c][0]} lệch DE_KT {ma}")
        if DE[c][1] != muc_lv[muc]:
            loi.append(f"{c}: level {DE[c][1]} lệch mức {muc}")
        in_de = {0.5: "0,5", 0.75: "0,75", 1.0: "1,0", 2.0: "2,0"}[float(d)]
        if not DE[c][3].startswith(rf"\textbf{{({in_de} điểm)}}"):
            loi.append(f"{c}: điểm in trên đề lệch {d}")
    if abs(sum(r[3] for r in DE_KT) - 10) > 1e-9 or sum(r[4] for r in DE_KT) > PHUT:
        loi.append("tổng điểm ≠ 10 hoặc phút > 90")
    for x in loi:
        print("✗", x)
    if loi:
        return 1
    print("số liệu SẠCH (SymPy), tổng 10 điểm,", sum(r[4] for r in DE_KT), "phút")
    if "--kiem" in sys.argv:
        return 0
    ghi(D / "de-kiem-tra.json", de_spec(rows))
    ghi(KT / "de-kiem-tra-chuong-ii.json", to_de())
    if "--dap-an" in sys.argv:
        kq = nap_kq(XONG)
        if kq.get("ghi_chu"):
            print("ghi_chu Gemini:", kq["ghi_chu"])
        if XONG_SUA.exists():
            s = nap_kq(XONG_SUA)
            if s.get("ghi_chu"):
                print("ghi_chu Gemini (sửa):", s["ghi_chu"])
            moi = {c["ma"]: c["text"] for c in s["cau"]}
            for c in kq["cau"]:
                c["text"] = moi.get(c["ma"], c["text"])
            for k in ("bieu_diem", "tru_diem"):
                if s.get(k):
                    kq[k] = s[k]
        # 12/12 bỏ Câu 13, Câu 12 lên 2 điểm: sửa dòng biểu điểm tổng hợp (khớp đúng 1 lần)
        kq["cau"] = [c for c in kq["cau"] if c["ma"] != "Câu 13"]
        cu_bd = r"Câu 12 $1{,}0$đ $-$ Câu 13 $1{,}0$đ."
        l2 = [] if kq["bieu_diem"].count(cu_bd) == 1 else ["biểu điểm: không thấy dòng Câu 12, 13 cũ"]
        kq["bieu_diem"] = kq["bieu_diem"].replace(cu_bd, r"Câu 12 $2{,}0$đ (mỗi bước $0{,}25$đ).")
        l2 += sua_gemini(kq) + soat_gemini(kq)
        for x in l2:
            print("✗", x)
        if l2:
            return 1
        print("đáp án Gemini: soát SẠCH")
        ghi(KT / "ma-tran-va-dap-an-kiem-tra-chuong-ii.json", ma_tran_dap_an(rows, kq))
    return 0


if __name__ == "__main__":
    sys.exit(main())
