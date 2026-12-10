#!/usr/bin/env python3
"""Dựng lại ĐỀ KIỂM TRA CHƯƠNG I Đại số 9C (90′) từ ngân hàng — thay đề 45′ cũ tự soạn.

Danh sách câu: `DE_KT` trong scripts/khung_ch1_9c_luat_30_11.py (Thầy duyệt khung 10/12/2026).
Đề NGUYÊN VĂN ngân hàng `inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json`, chỉ đổi sang LaTeX
(chỗ đổi chữ ghi ở SUA_CHU). Đáp số kiểm bằng SymPy (hàm `kiem_dap_so`). Chữ đáp án + barem do Gemini
viết (scripts/gemini/viec_1012_kt_ch1_9c.py → storage/gemini/xong/kt-9c-ch1-dap-an.json).

    .venv/bin/python scripts/dung_kt_ch1_9c.py            # kiểm số, ghi de-kiem-tra.json + tờ đề HS
    .venv/bin/python scripts/dung_kt_ch1_9c.py --dap-an   # + soát kết quả Gemini, ghi ma trận–đáp án

Ghi: <ch.I>/de-kiem-tra.json · <ch.I>/kiem-tra-chuong/{de-kiem-tra-chuong-i, ma-tran-va-dap-an-kiem-tra-chuong-i}.json
Bản cũ: storage/thung-rac/2026-12-10-chuong-01-9c/seed-truoc-dung-lai-luat-30-11/de-kiem-tra.json
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from khung_ch1_9c_luat_30_11 import BANK, DE_KT as _DE_KT_KHUNG  # noqa: E402

# Thầy duyệt 10/12/2026 (sau bản đầu): THAY Câu 9 gk1-ngo-sy-lien-2024-9A5-1d (nghiệm 19/7; −2/3) bằng câu cùng dạng
# nghiệm đẹp gk1-dich-vong-hau-2025-I4 (nghiệm (0;4)). Điều phối sửa DE_KT trong khung; khi khung đã đổi, map này vô hại.
THAY_MA = {"Câu 9": "gk1-dich-vong-hau-2025-I4"}
# Thầy chốt 10/12/2026 (lượt 3): Câu 6b giải hệ là TH (không phải NB) ⇒ NB 3,5 · TH 4,5 · VD 2.
THAY_MUC = {"Câu 6b": "TH"}
DE_KT = [(c, THAY_MA.get(c, ma), THAY_MUC.get(c, muc), *rest) for c, ma, muc, *rest in _DE_KT_KHUNG]

D = ROOT / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
KT = D / "kiem-tra-chuong"
XONG = ROOT / "storage/gemini/xong/kt-9c-ch1-dap-an.json"
XONG_C9 = ROOT / "storage/gemini/xong/kt-9c-ch1-cau9.json"  # đáp án Câu 9 mới (thay Câu 9 của XONG)
PHUT = 90


def he(a: str, b: str, gian: str = "") -> str:
    return rf"$\begin{{cases}}{a}\\{gian}{b}\end{{cases}}$"


# ── Đề HS (nguyên văn ngân hàng → LaTeX). Khoá = nhãn câu in trên đề. ─────────────────────
TN = {  # câu: (mã, statement, options A–D, đáp án đúng)
    "Câu 1": ("gk1-lomonoxop-2024-C1",
              "Phương trình nào sau đây \\textbf{không} là phương trình bậc nhất hai ẩn?",
              [r"$4x+\dfrac{1}{3}y=0$", r"$\sqrt{2}x-3y=6$", r"$0x+0y=2$", r"$0x-\sqrt{3}y=5$"], "C"),
    "Câu 2": ("tl-pthpt2-18-tr4",
              "Tập nghiệm của phương trình $0x-4y=3$ được biểu diễn bởi",
              ["đồ thị hàm số $x=3+4y$", "đồ thị hàm số $y=3$", r"đồ thị hàm số $y=\dfrac{3}{4}$",
               r"đồ thị hàm số $y=-\dfrac{3}{4}$"], "D"),
    "Câu 3": ("ctst-cc-tn5",
              "Đường thẳng biểu diễn tất cả các nghiệm của phương trình $3x-y=2$",
              ["vuông góc với trục tung.", "vuông góc với trục hoành.", "đi qua gốc toạ độ.",
               "đi qua điểm $A(1;1)$."], "D"),
    "Câu 4": ("cd-bt-c1-2",
              "Nghiệm của hệ phương trình " + he("x+y=9", "x-y=-1") + " là:",
              ["$(x;y)=(4;5)$.", "$(x;y)=(5;4)$.", "$(x;y)=(-5;-4)$.", "$(x;y)=(-4;-5)$."], "A"),
}

TL = {  # câu: (level, dang_id, statement)
    "Câu 5": (1, "NB5",
              r"\textbf{(1,0 điểm)} Trong các phương trình sau, phương trình nào là phương trình bậc nhất hai ẩn? "
              r"Xác định các hệ số $a$, $b$, $c$ của phương trình bậc nhất hai ẩn đó.[[br]]"
              r"a) $3x+5y=-3$;\qquad b) $0x-2y=7$;\qquad c) $-4x+0y=5$;\qquad d) $0x+0y=8$."),
    "Câu 6": (1, "NB6",
              r"\textbf{(1,0 điểm)}[[br]]a) \textbf{(0,5 điểm)} Cho hệ phương trình " + he("2x+3y=7", "x-3y=-1")
              + r". Trong hai cặp số $(2;1)$ và $(-1;3)$, cặp số nào là nghiệm của hệ phương trình đã cho?"),
    # Câu 6b tách khối riêng (nhãn "b)") vì khác mức: 6a NB, 6b TH — mỗi khối một mức (Thầy chốt 10/12)
    "Câu 6b": (2, "TH1", r"\textbf{(0,5 điểm)} Giải hệ phương trình " + he("x+y=2", "x+3y=6") + "."),
    "Câu 7": (2, "TH2",
              r"\textbf{(2,0 điểm)} Giải các hệ phương trình:[[br]]"
              r"a) \textbf{(1,0 điểm)} " + he("(x-2)(y+3)=xy", "(x+2)(y-1)=xy") + r"[[br]]"
              r"b) \textbf{(1,0 điểm)} " + he(r"\dfrac{x+1}{2}+\dfrac{y+3}{3}=3",
                                               r"\dfrac{2x+1}{3}-\dfrac{3y-2}{14}=\dfrac{1}{2}", "[4pt]")),
    "Câu 8": (2, "TH3",
              r"\textbf{(2,0 điểm)} Giải bài toán bằng cách lập phương trình hoặc hệ phương trình:[[br]]"
              r"Bạn Bình mua $1$ quyển từ điển và $1$ chiếc máy tính cầm tay với tổng giá niêm yết là $950$ nghìn đồng. "
              r"Vì Bình mua đúng dịp cửa hàng có chương trình khuyến mãi nên khi thanh toán giá $1$ quyển từ điển được "
              r"giảm $10\%$ và giá của $1$ chiếc máy tính cầm tay được giảm $20\%$. Do đó Bình chỉ phải trả $790$ nghìn "
              r"đồng. Hỏi giá niêm yết mỗi thứ trên là bao nhiêu tiền?"),
    "Câu 9": (3, "VD1",
              r"\textbf{(1,0 điểm)} Giải hệ phương trình "
              + he(r"\dfrac{3}{x+1}-\dfrac{2y}{y-2}=-1", r"\dfrac{2}{x+1}+\dfrac{y}{y-2}=4", "[4pt]") + "."),
    "Câu 10": (3, "VD2",
               r"\textbf{(1,0 điểm)} Hai đội công nhân cùng làm chung một công việc thì sau $12$ ngày sẽ hoàn thành. "
               r"Sau khi làm chung với nhau $4$ ngày thì đội I được điều đi làm việc khác, đội II tiếp tục làm một mình "
               r"nốt phần việc còn lại trong $20$ ngày nữa thì xong. Hỏi nếu làm riêng một mình, mỗi đội cần bao nhiêu "
               r"ngày mới hoàn thành công việc đó?"),
}

# Chỗ đổi chữ so với nguyên văn ngân hàng (báo Thầy).
SUA_CHU = [
    "Câu 6b (gk1-ngo-gia-tu-2024-1d): lệnh gốc \"Giải các phương trình, hệ phương trình sau: d)\" đổi thành "
    "\"Giải hệ phương trình\" (chỉ lấy ý d).",
    "Câu 8 (gk1-tung-thien-2026-3.2): đề gốc in \"Bạn bình\" (lỗi in) sửa thành \"Bạn Bình\"; bỏ dấu cách trước \"?\". "
    "Ngân hàng ghi \"20\\%\" in hơi nhoè (đáp án tham khảo của trường dùng 20\\%).",
]

# Ma trận: câu/ý → (nội dung, hình thức, đáp số ngắn). Mức/điểm/phút/mã lấy từ DE_KT.
MA_TRAN = {
    "Câu 1": ("Nhận biết phương trình bậc nhất hai ẩn (C1-01)", "trắc nghiệm", "C. $0x+0y=2$"),
    "Câu 2": ("Đường thẳng biểu diễn tập nghiệm của $0x-4y=3$ (C1-01)", "trắc nghiệm", r"D. $y=-\dfrac{3}{4}$"),
    "Câu 3": ("Đường thẳng biểu diễn tập nghiệm của $3x-y=2$ (C1-01)", "trắc nghiệm", "D. đi qua $A(1;1)$"),
    "Câu 4": ("Nghiệm của hệ bậc nhất hai ẩn cơ bản (C1-02)", "trắc nghiệm", "A. $(4;5)$"),
    "Câu 5": ("Nhận biết phương trình bậc nhất hai ẩn, xác định hệ số $a$, $b$, $c$ (C1-01)", "tự luận",
              "a), b), c) là; d) không"),
    "Câu 6a": ("Kiểm tra cặp số là nghiệm của hệ (C1-01)", "tự luận", "$(2;1)$"),
    "Câu 6b": ("Giải hệ bằng phương pháp cộng đại số hoặc thế (C1-02)", "tự luận", "$(x;y)=(0;2)$"),
    "Câu 7a": ("Hệ quy về bậc nhất: phá ngoặc, khử $xy$ (C1-03)", "tự luận", "$(x;y)=(4;3)$"),
    "Câu 7b": ("Hệ quy về bậc nhất: khử mẫu hằng (C1-03)", "tự luận", "$(x;y)=(1;3)$"),
    "Câu 8": ("Giải bài toán bằng cách lập hệ: giá niêm yết, giảm giá phần trăm (C1-06)", "tự luận",
              "từ điển $300$, máy tính $650$ nghìn đồng"),
    "Câu 9": ("Hệ đặt ẩn phụ, ẩn ở mẫu (C1-04)", "tự luận", "$(x;y)=(0;4)$"),
    "Câu 10": ("Giải bài toán bằng cách lập hệ: làm chung, làm riêng (C1-07)", "tự luận",
               "đội I $20$ ngày, đội II $30$ ngày"),
}

# Điểm từng ý tự luận (barem Gemini phải cộng đúng).
DIEM_Y = {"5": 1.0, "6a": 0.5, "6b": 0.5, "7a": 1.0, "7b": 1.0, "8": 2.0, "9": 1.0, "10": 1.0}


def kiem_dap_so() -> list[str]:
    """Giải lại mọi câu bằng SymPy; trả danh sách lỗi."""
    from sympy import Rational as R, expand, solve, symbols
    x, y, u, v = symbols("x y u v")
    loi = []

    def can(ten, thuc, mong):
        if thuc != mong:
            loi.append(f"{ten}: tính ra {thuc} ≠ {mong}")
    # Câu 1: 0x+0y=2 có a=b=0; các PT khác có (a,b)≠(0,0)
    can("Câu 1", [(a, b) == (0, 0) for a, b in [(4, R(1, 3)), (2 ** 0.5, -3), (0, 0), (0, -3 ** 0.5)]].index(True), 2)
    can("Câu 2", solve(0 * x - 4 * y - 3, y), [R(-3, 4)])
    can("Câu 3", (3 * 1 - 1 == 2, 3 * 0 - 0 == 2), (True, False))
    can("Câu 4", solve([x + y - 9, x - y + 1], [x, y]), {x: 4, y: 5})
    can("Câu 6a", [(2 * a + 3 * b == 7 and a - 3 * b == -1) for a, b in [(2, 1), (-1, 3)]], [True, False])
    can("Câu 6b", solve([x + y - 2, x + 3 * y - 6], [x, y]), {x: 0, y: 2})
    can("Câu 7a", solve([expand((x - 2) * (y + 3) - x * y), expand((x + 2) * (y - 1) - x * y)], [x, y]), {x: 4, y: 3})
    can("Câu 7b", solve([(x + 1) / 2 + (y + 3) / 3 - 3, (2 * x + 1) / 3 - (3 * y - 2) / 14 - R(1, 2)], [x, y]),
        {x: 1, y: 3})
    can("Câu 8", solve([x + y - 950, R(9, 10) * x + R(8, 10) * y - 790], [x, y]), {x: 300, y: 650})
    can("Câu 9 ẩn phụ", solve([3 * u - 2 * v + 1, 2 * u + v - 4], [u, v]), {u: 1, v: 2})
    can("Câu 9", solve([3 / (x + 1) - 2 * y / (y - 2) + 1, 2 / (x + 1) + y / (y - 2) - 4], [x, y]), [(0, 4)])
    can("Câu 10", solve([1 / x + 1 / y - R(1, 12), R(4, 12) + 20 / y - 1], [x, y]), [(20, 30)])
    return loi


def so(x: float) -> str:
    return f"{x:g}".replace(".", "{,}")


def nguon_ngan(r: dict) -> str:
    n = re.sub(r"\s*\(tr\.PDF[^)]*\)", "", r["nguon"])
    n = re.sub(r"\s*\(tr\.in[^)]*\)", "", n)
    return n.replace("&", "\\&").replace("'", "")


def bang_ma_tran(rows: dict):
    dong = []
    tong = {"NB": [0.0, 0.0], "TH": [0.0, 0.0], "VD": [0.0, 0.0]}
    for cau, ma, muc, d, ph, _ghi in DE_KT:
        nd = MA_TRAN[cau][0]
        dong.append(f"{cau.replace('Câu ', '')} & {nd} & {muc} & ${so(d)}$ & ${so(ph)}$ \\\\ \\hline\n")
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


def de_spec(rows: dict) -> dict:
    cau = []
    for c, ma, muc, d, ph, _ghi in DE_KT:
        nd, ht, da = MA_TRAN[c]
        cau.append({"ma": c, "dang": f"{nd} — {nguon_ngan(rows[ma])}", "band": muc, "diem": d, "phut": ph,
                    "hinh_thuc": ht, "dap_an": da})
    return {
        "slug": "thuyet-minh-de-lop-9c-chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an",
        "title": "Chương I. Phương trình và hệ hai phương trình bậc nhất hai ẩn • kiểm tra chương (90 phút)",
        "grade": "lop-9", "subject": "dai-so", "tier": "C",
        "chuong": "Chương I (Bài 1 – Bài 3 SGK), bản luật 30/11 (4 phiếu)",
        "ghi_chu": [
            "Thầy chốt 10/12/2026: kiểm tra chương I 9C làm trong $90$ phút ở buổi Phiếu 4 (ôn tập chương), "
            "thay đề $45$ phút cũ (câu tự soạn, không nguồn).",
            "100\\% câu lấy NGUYÊN VĂN từ ngân hàng phân dạng chương I (đề thi Hà Nội, SGK Cánh Diều, Chân trời "
            "sáng tạo, tài liệu MathTech), không trùng câu nào của Phiếu 1--4 (khung KHUNG-CHUONG-I-LUAT-30-11).",
            "Tầng C: NB $3{,}5$ điểm, TH $4{,}5$ điểm, VD $2$ điểm (Thầy chốt 10/12/2026: Câu 6b giải hệ là TH), không VDC; xếp câu từ dễ đến khó.",
            "KHÔNG dùng dấu $\\Leftrightarrow$ trong lời giải; bài lập hệ đủ ba bước, có điều kiện và đối chiếu điều kiện.",
            "Tờ đề học sinh không in đáp số, không in nguồn; ma trận và đáp án chi tiết ở thư mục \\texttt{kiem-tra-chuong/}.",
        ],
        "de": [{
            "ma": "KT-I-9C", "ten": "Đề kiểm tra Chương I — Phương trình và hệ hai phương trình bậc nhất hai ẩn (90 phút)",
            "tuan": 7, "phut": PHUT, "diem_toi_da": 10.0,
            "pham_vi": "Trọn chương I (Phiếu 1--4): phương trình và hệ bậc nhất hai ẩn, giải hệ bằng thế và cộng "
                       "đại số, hệ quy về bậc nhất (phá ngoặc, khử mẫu, đặt ẩn phụ), giải bài toán bằng cách lập hệ "
                       "(quan hệ trực tiếp, làm chung -- làm riêng).",
            "cau": cau}],
    }


def to_de() -> dict:
    review = [{"type": "para", "text": "\\textbf{PHẦN I. TRẮC NGHIỆM (2,0 điểm).} \\textit{Mỗi câu 0,5 điểm. Chọn phương án đúng.}"}]
    for i, (c, (_ma, st, op, da)) in enumerate(TN.items(), 1):
        review.append({"type": "problem", "label": f"{c}.", "level": 1, "tier": "onclass", "dang_id": f"NB{i}",
                       "statement": st, "options": op, "answer": da})

    def p(c):
        lv, did, st = TL[c]
        return {"type": "problem", "label": "b)" if c == "Câu 6b" else f"{c}.", "level": lv, "tier": "onclass", "dang_id": did, "statement": st}
    stages = [
        {"kind": "review", "number": 1, "title": "", "blocks": review},
        {"kind": "concept", "number": 2, "title": "",
         "blocks": [{"type": "para", "text": "\\textbf{PHẦN II. TỰ LUẬN (8,0 điểm).}"}, p("Câu 5"), p("Câu 6"), p("Câu 6b")]},
        {"kind": "practice1", "number": 3, "title": "",
         # chống mồ côi nhãn "Câu 7." cuối trang 1 (soi PDF 10/12): đòi đủ chỗ cho cả câu
         "blocks": [{"type": "para", "text": "\\stageneedspace{4.5cm}"}, p("Câu 7"), p("Câu 8")]},
        {"kind": "practice2", "number": 4, "title": "", "blocks": [p("Câu 9"), p("Câu 10")]},
        {"kind": "reflection", "number": 5, "title": "",
         "blocks": [{"type": "para", "text": "\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}"}]},
    ]
    return {"slug": "de-kiem-tra-chuong-i-lop-9c",
            "title": "Đề kiểm tra Chương I — Phương trình và hệ hai phương trình bậc nhất hai ẩn (90 phút)",
            "eyebrow": "LỚP 9C • KIỂM TRA CHƯƠNG I", "grade_label": "Lớp 9 • Đại số", "class_tier": "C",
            "theme": "de_thi", "stages": stages}


CAM = [r"\bem\b", r"các em", r"[Tt]heo em", r"[Hh]ôm nay", r"\bKiểm\b(?! tra)", r"\bSoi\b", r"\\times",
       r"\\smallskip", r"⇔", r"\\Leftrightarrow", r"\\iff"]


# Sửa tay sau Gemini (mỗi chuỗi phải khớp đúng 1 lần): chấm phẩy nối công thức → xuống dòng.
SUA_GEMINI = [
    ("Câu 10", "suy ra $y=30$; thay vào phương trình thứ nhất được",
     "suy ra $y=30$.[[br]]Thay $y=30$ vào phương trình thứ nhất, ta được"),
]


def sua_gemini(kq: dict) -> list[str]:
    loi = []
    for c in kq["cau"]:
        for ma, cu, moi in SUA_GEMINI:
            if c["ma"] == ma:
                if c["text"].count(cu) != 1:
                    loi.append(f"sửa tay {ma}: không khớp đúng 1 lần '{cu[:40]}'")
                c["text"] = c["text"].replace(cu, moi)
    return loi


def soat_gemini(kq: dict) -> list[str]:
    loi = []
    p1 = kq["phan_1"]
    for c, (_ma, _st, _op, da) in TN.items():
        if not re.search(rf"\\textbf{{{c[4:]}\s*[–-]\s*{da}}}", p1):
            loi.append(f"Phần I thiếu '{c[4:]} – {da}'")
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    for k, d in DIEM_Y.items():
        so_cau, y = re.match(r"(\d+)([ab]?)", k).groups()
        t = cau.get(f"Câu {so_cau}")
        if t is None:
            loi.append(f"thiếu đáp án Câu {so_cau}")
            continue
        if y:
            phan = re.split(r"\[\[br\]\]\s*(?=[ab]\))", t)
            phan = [x for x in phan if x.startswith(f"{y})")]
            if len(phan) != 1:
                loi.append(f"Câu {k}: không tách được ý {y}")
                continue
            t = phan[0]
        tong = sum(float(x.replace(",", ".")) for x in re.findall(r"\((\d+(?:,\d+)?)đ\)", t))
        if abs(tong - d) > 1e-9:
            loi.append(f"barem {k}: cộng {tong} ≠ {d}")
    toan = re.sub(r"\s|\\,|\\left|\\right", "", " ".join(cau.values()))
    for can in ["a=3", "b=5", "c=-3", "a=-4", "y=2", "x=0", "3x-2y=6", "x=4", "y=3", "3x+2y=9", "28x-9y=1", "x=1",
                "0{,}9x+0{,}8y=790", "x+y=950", "300", "650", "u=1", "v=2", "y=4",
                r"\dfrac{1}{12}", "y=30", "x=20", r"x\ne-1", r"y\ne2"]:
        if can not in toan:
            loi.append(f"đáp án thiếu số then chốt {can}")
    for v in [p1, kq["bieu_diem"], kq["tru_diem"], *cau.values()]:
        for pat in CAM:
            if re.search(pat, v):
                loi.append(f"từ cấm /{pat}/: …{v[max(0, re.search(pat, v).start() - 30):][:70]}")
    return loi


def ma_tran_dap_an(rows: dict, kq: dict) -> dict:
    bang, bt, _tong = bang_ma_tran(rows)
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    nguon = "[[br]]".join(f"\\textbf{{{c}:}} {nguon_ngan(rows[ma])} (mã {ma})." for c, ma, *_ in DE_KT)

    def para(t):
        return {"type": "para", "text": t}
    head = {"kind": "review", "number": 1, "title": "Ma trận đề", "blocks": [
        para("\\textbf{ĐỀ KIỂM TRA CHƯƠNG I — PHƯƠNG TRÌNH VÀ HỆ HAI PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN (LỚP 9C)} "
             f"(${PHUT}$ phút, thang điểm $10$, buổi Phiếu 4 ôn tập chương). \\textbf{{Phạm vi:}} trọn chương I "
             "(Phiếu 1--4) — phương trình và hệ bậc nhất hai ẩn, giải hệ bằng thế và cộng đại số, hệ quy về bậc nhất "
             "(phá ngoặc, khử mẫu, đặt ẩn phụ), giải bài toán bằng cách lập hệ. Mọi câu lấy nguyên văn từ ngân hàng "
             "phân dạng chương I, không trùng câu nào của Phiếu 1--4. Học sinh làm ước $80$ phút."),
        para(bang), para(bt)]}
    stages = [head,
              {"kind": "concept", "number": 2, "title": "Đáp án Phần I, Câu 5 và Câu 6",
               "blocks": [para(kq["phan_1"]), para(cau["Câu 5"]), para(cau["Câu 6"])]},
              {"kind": "practice1", "number": 3, "title": "Đáp án Câu 7 và Câu 8",
               "blocks": [para(cau["Câu 7"]), para(cau["Câu 8"])]},
              {"kind": "practice2", "number": 4, "title": "Đáp án Câu 9 và Câu 10",
               "blocks": [para(cau["Câu 9"]), para(cau["Câu 10"])]},
              {"kind": "reflection", "number": 5, "title": "Biểu điểm tổng hợp",
               "blocks": [para(kq["bieu_diem"]), para(kq["tru_diem"]),
                          para("\\textbf{Nguồn đề} (ngân hàng \\texttt{inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json}).[[br]]" + nguon)]}]
    return {"slug": "ma-tran-va-dap-an-kiem-tra-chuong-i-lop-9c",
            "title": "Ma trận và đáp án — Kiểm tra Chương I",
            "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CHƯƠNG I", "grade_label": "Lớp 9 • Đại số",
            "class_tier": "C", "theme": "de_thi", "stages": stages}


def ghi(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("ghi", path.relative_to(ROOT))


def main() -> int:
    rows = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}
    loi = kiem_dap_so()
    nhan = [c for c, *_ in DE_KT]
    if nhan != list(MA_TRAN):
        loi.append(f"DE_KT lệch MA_TRAN: {nhan}")
    for c, ma, *_ in DE_KT:
        if ma not in rows:
            loi.append(f"{c}: mã {ma} không có trong ngân hàng")
    for c, (ma, *_r) in TN.items():
        if dict((k, m) for k, m, *_ in DE_KT)[c] != ma:
            loi.append(f"{c}: mã tờ đề {ma} lệch DE_KT")
    if abs(sum(r[3] for r in DE_KT) - 10) > 1e-9 or sum(r[4] for r in DE_KT) > PHUT:
        loi.append("tổng điểm ≠ 10 hoặc phút > 90")
    for x in loi:
        print("✗", x)
    if loi:
        return 1
    print("số liệu SẠCH (SymPy), tổng 10 điểm,", sum(r[4] for r in DE_KT), "phút")
    ghi(D / "de-kiem-tra.json", de_spec(rows))
    ghi(KT / "de-kiem-tra-chuong-i.json", to_de())
    if "--dap-an" in sys.argv:
        raw = json.loads(XONG.read_text())
        kq = raw.get("ket_qua") or raw
        if kq.get("ghi_chu"):
            print("ghi_chu Gemini:", kq["ghi_chu"])
        if isinstance(kq, str):
            import ast
            kq = ast.literal_eval(kq)
        c9 = json.loads(XONG_C9.read_text())
        c9 = c9.get("ket_qua") or c9
        if isinstance(c9, str):
            import ast
            c9 = ast.literal_eval(c9)
        if c9.get("ghi_chu"):
            print("ghi_chu Gemini Câu 9:", c9["ghi_chu"])
        for c in kq["cau"]:
            if c["ma"] == "Câu 9":
                c["text"] = c9["text"]
        cu9 = r"Câu 9 thiếu điều kiện $x\ne 2$, $y\ne 1$"
        l2 = [] if kq["tru_diem"].count(cu9) == 1 else ["tru_diem: không thấy dòng điều kiện Câu 9 cũ"]
        kq["tru_diem"] = kq["tru_diem"].replace(cu9, r"Câu 9 thiếu điều kiện $x\ne -1$, $y\ne 2$")
        l2 += sua_gemini(kq) + soat_gemini(kq)
        for x in l2:
            print("✗", x)
        if l2:
            return 1
        print("đáp án Gemini: soát SẠCH")
        ghi(KT / "ma-tran-va-dap-an-kiem-tra-chuong-i.json", ma_tran_dap_an(rows, kq))
    return 0


if __name__ == "__main__":
    sys.exit(main())
