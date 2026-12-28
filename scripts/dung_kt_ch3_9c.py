#!/usr/bin/env python3
"""Dựng ĐỀ KIỂM TRA CHƯƠNG III Đại số 9C (90′) — Căn bậc hai và căn bậc ba (17/12/2026).

Danh sách câu: `DE_KT` (qua `SUA_KT`) trong scripts/khung_ch3_9c_luat_30_11.py. Đề NGUYÊN VĂN ngân hàng chuong-03.json
(đã soi ảnh trang nguồn); chỗ đổi chữ ghi ở SUA_CHU. Đáp số kiểm bằng SymPy. Chữ đáp án + barem do Gemini viết
(scripts/gemini/viec_1712_kt_ch3_9c.py → storage/gemini/xong/kt-9c-ch3-dap-an.json).

    .venv/bin/python scripts/dung_kt_ch3_9c.py            # kiểm số, ghi de-kiem-tra.json + tờ đề HS
    .venv/bin/python scripts/dung_kt_ch3_9c.py --dap-an   # + soát kết quả Gemini, ghi ma trận–đáp án
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from dung_kt_ch2_9c import CAM, ghi, nap_kq, so  # noqa: E402
from khung_ch3_9c_luat_30_11 import BANK, DE_KT  # noqa: E402

D = ROOT / "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
KT = D / "kiem-tra-chuong"
XONG = ROOT / "storage/gemini/xong/kt-9c-ch3-dap-an.json"
PHUT = 90
TEN = "Căn bậc hai và căn bậc ba"
LV = {"NB": 1, "TH": 2, "VD": 3}

DAN = {  # phần dẫn chung của câu có nhiều ý
    "5": (r"\textbf{Câu 5 (3,0 điểm).} Cho hai biểu thức $A=\dfrac{\sqrt{x}}{\sqrt{x}+2}$ và "
          r"$B=\dfrac{5}{\sqrt{x}-2}-\dfrac{16+2\sqrt{x}}{x-4}$ với $x\ge 0$, $x\ne 4$."),
    "6": r"\textbf{Câu 6 (1,5 điểm).} Rút gọn mỗi biểu thức sau:",
}
DE = {
    "Câu 1": r"Tìm căn bậc hai của: $256$;\quad $0{,}04$;\quad $\dfrac{121}{36}$.",
    "Câu 2": (r"Với giá trị nào của $x$ thì biểu thức $A=\sqrt{3x+6}$ xác định? Tính giá trị của $A$ khi $x=5$ "
              r"(kết quả làm tròn đến chữ số thập phân thứ hai)."),
    "Câu 3": r"Tính giá trị của biểu thức $P=\sqrt[3]{64n}$ khi $n=1$, $n=-1$, $n=\dfrac{1}{125}$.",
    "Câu 4": r"Tính:[[br]]a) $\sqrt{0{,}16\cdot 64}$;\qquad b) $\sqrt{28}\cdot\sqrt{7}$.",
    "Câu 5a": "Tính giá trị của biểu thức $A$ khi $x=9$.",
    "Câu 5b": r"Chứng minh $B=\dfrac{3}{\sqrt{x}+2}$.",
    "Câu 5c": r"Tìm giá trị nguyên lớn nhất của $x$ để $5A+B\le 3$.",
    "Câu 6a": r"$P=\dfrac{\sqrt{39}}{\sqrt{13}}-\dfrac{3}{4}\sqrt{48}+\sqrt{\left(2-2\sqrt{3}\right)^2}$.",
    "Câu 6b": (r"$B=\left(\dfrac{\sqrt{6}+\sqrt{2}}{1+\sqrt{3}}+\dfrac{3}{\sqrt{5}-\sqrt{2}}\right)\cdot"
               r"\left(\sqrt{5}-\sqrt{8}\right)$."),
    "Câu 7": r"Giải phương trình sau: $\sqrt{4x+8}+\sqrt{x+2}=9$.",
    "Câu 8": (r"Thể tích của một khối bê tông có dạng hình lập phương là khoảng $220\,348$ cm$^3$. Hỏi độ dài cạnh của "
              "khối bê tông đó là bao nhiêu centimét (làm tròn kết quả đến hàng phần mười)?"),
    "Câu 9": (r"Cho hai biểu thức $A=\dfrac{4}{\sqrt{x}+6}$ và $B=\dfrac{\sqrt{x}}{\sqrt{x}+6}+\dfrac{1}{\sqrt{x}-6}+"
              r"\dfrac{17\sqrt{x}+30}{x-36}$ với $x\ge 0$, $x\ne 36$. Cho biểu thức $M=A\cdot B$. Tìm số nguyên $x$ để "
              r"biểu thức $M$ có giá trị nguyên lớn nhất."),
}
SUA_CHU = [
    "Câu 4 (CTST Thực hành 3): chỉ lấy ý a, d của 5 ý.",
    "Câu 6: ghép câu rút gọn của Ngôi Sao Hà Nội và Phường Hà Đông dưới một lệnh chung.",
    "Câu 9 (Đống Đa, đề 17): chỉ hỏi ý 3, bỏ ý 1 và ý 2.",
]
MA_TRAN = {
    "Câu 1": ("Tìm căn bậc hai của một số dương", "trả lời ngắn", r"$\pm 16$; $\pm 0{,}2$; $\pm\dfrac{11}{6}$"),
    "Câu 2": ("Điều kiện xác định và giá trị của căn thức bậc hai", "trả lời ngắn", r"$x\ge -2$; $A\approx 4{,}58$"),
    "Câu 3": ("Giá trị của căn thức bậc ba", "trả lời ngắn", r"$4$; $-4$; $\dfrac{4}{5}$"),
    "Câu 4": ("Khai căn bậc hai với phép nhân", "trả lời ngắn", r"a) $3{,}2$; b) $14$"),
    "Câu 5a": ("Tính giá trị của biểu thức chứa căn", "tự luận", r"$\dfrac{3}{5}$"),
    "Câu 5b": ("Quy đồng, rút gọn biểu thức chứa căn", "tự luận", r"$B=\dfrac{3}{\sqrt{x}+2}$"),
    "Câu 5c": ("Giải bất phương trình chứa căn, tìm giá trị nguyên lớn nhất", "tự luận", "$x=2$"),
    "Câu 6a": ("Rút gọn biểu thức số, căn bậc hai của một bình phương", "tự luận", "$P=-2$"),
    "Câu 6b": ("Rút gọn biểu thức số, trục căn thức ở mẫu", "tự luận", "$B=-3$"),
    "Câu 7": ("Giải phương trình chứa căn bậc hai", "tự luận", "$x=7$"),
    "Câu 8": ("Bài toán thực tế dùng căn bậc ba", "tự luận", r"$\approx 60{,}4$ cm"),
    "Câu 9": ("Tìm số nguyên $x$ để biểu thức có giá trị nguyên lớn nhất", "tự luận", "$x=49$"),
}
THEN_CHOT = {
    "Câu 1": ["16", "-16", "0,2", "-0,2", r"\dfrac{11}{6}", r"-\dfrac{11}{6}"],
    "Câu 2": [r"3x+6\ge0", r"x\ge-2", "4,58"],
    "Câu 3": ["=4", "=-4", r"\dfrac{4}{5}"],
    "Câu 4": ["3,2", "14"],
    "Câu 5": [r"\dfrac{3}{5}", r"3(\sqrt{x}-2)", r"\dfrac{3}{\sqrt{x}+2}", r"5\sqrt{x}+3", r"\dfrac{9}{4}", "x=2"],
    "Câu 6": [r"2\sqrt{3}-2", "=-2", r"\sqrt{5}+2\sqrt{2}", "=-3"],
    "Câu 7": [r"x\ge-2", r"3\sqrt{x+2}=9", "x=7"],
    "Câu 8": [r"\sqrt[3]{220348}", "60,4"],
    "Câu 9": [r"(\sqrt{x}+6)^2", r"\dfrac{4}{\sqrt{x}-6}", "x=49", "4"],
}
PHAM_VI = ("Trọn chương III (Phiếu 1--4): căn bậc hai, căn thức bậc hai, khai căn một tích, một thương; biến đổi và rút gọn "
           "biểu thức chứa căn, phương trình chứa căn; căn bậc ba; câu phụ của bài rút gọn.")


def kiem_dap_so() -> list[str]:
    """Giải lại mọi câu bằng SymPy."""
    from sympy import Rational as R, cbrt, expand, radsimp, simplify, solve, sqrt, symbols
    x = symbols("x", positive=True)
    s = sqrt(x)
    loi = []

    def can(ten, thuc, mong):
        if thuc != mong:
            loi.append(f"{ten}: {thuc} ≠ {mong}")
    can("1", [sqrt(256), sqrt(R(4, 100)), sqrt(R(121, 36))], [16, R(1, 5), R(11, 6)])
    can("2", round(float(sqrt(21)), 2), 4.58)
    can("3", [cbrt(64), -cbrt(64), cbrt(R(64, 125))], [4, -4, R(4, 5)])
    can("4", [sqrt(R(16, 100) * 64), sqrt(28) * sqrt(7)], [R(16, 5), 14])
    a, b = s / (s + 2), 5 / (s - 2) - (16 + 2 * s) / (x - 4)
    can("5a", a.subs(x, 9), R(3, 5))
    can("5b", simplify(b - 3 / (s + 2)), 0)
    hop = [n for n in range(0, 500) if n != 4 and float((5 * a + 3 / (s + 2)).subs(x, n)) <= 3]
    can("5c", max(hop), 2)
    can("6a", simplify(sqrt(39) / sqrt(13) - R(3, 4) * sqrt(48) + sqrt((2 - 2 * sqrt(3)) ** 2)), -2)
    can("6b", radsimp(expand(((sqrt(6) + sqrt(2)) / (1 + sqrt(3)) + 3 / (sqrt(5) - sqrt(2))) * (sqrt(5) - sqrt(8)))), -3)
    can("7", solve(sqrt(4 * x + 8) + sqrt(x + 2) - 9, x), [7])
    can("8", round(220348 ** (1 / 3), 1), 60.4)
    b9 = s / (s + 6) + 1 / (s - 6) + (17 * s + 30) / (x - 36)
    can("9 rút gọn", simplify(b9 * 4 / (s + 6) - 4 / (s - 6)), 0)
    gt = {n: 4 / (sqrt(n) - 6) for n in range(0, 3000) if n != 36}
    ng = {n: v for n, v in gt.items() if v.is_integer}
    can("9", max(ng, key=ng.get), 49)
    return loi


def goc(ma: str) -> str:
    return ma.split("/")[0]


def nguon_ngan(r: dict) -> str:
    return re.sub(r"\s*\((?:tr\.PDF|tr\.in)[^)]*\)", "", r["nguon"]).replace("&", "\\&").replace("'", "")


def de_spec(rows: dict) -> dict:
    cau = [{"ma": c, "dang": f"{MA_TRAN[c][0]} — {nguon_ngan(rows[goc(ma)])}", "band": muc, "diem": d, "phut": ph,
            "hinh_thuc": MA_TRAN[c][1], "dap_an": MA_TRAN[c][2]} for c, ma, muc, d, ph, _ in DE_KT]
    return {
        "slug": "thuyet-minh-de-lop-9c-chuong-03-can-bac-hai-can-bac-ba",
        "title": f"Chương III. {TEN} • kiểm tra chương (90 phút)",
        "grade": "lop-9", "subject": "dai-so", "tier": "C",
        "chuong": "Chương III (Bài 7 – Bài 10 SGK), bản luật 30/11 (4 phiếu)",
        "ghi_chu": [
            "Kiểm tra chương III 9C làm trong $90$ phút ở buổi Phiếu 4 (ôn tập chương), như chương I, II.",
            "Mọi câu lấy nguyên văn từ ngân hàng phân dạng chương III (đề thi Hà Nội, SGK Cánh Diều, Chân trời sáng tạo), "
            "không trùng câu nào của Phiếu 1--4.",
            "Tầng C: NB $4$ điểm, TH $4$ điểm, VD $2$ điểm, không VDC. Câu 5 theo khuôn Câu II đề vào 10 Hà Nội.",
            "Tờ đề học sinh không in đáp số, không in nguồn; ma trận và đáp án chi tiết ở thư mục \\texttt{kiem-tra-chuong/}.",
        ],
        "de": [{"ma": "KT-III-9C", "ten": f"Đề kiểm tra Chương III — {TEN} (90 phút)", "tuan": 20, "phut": PHUT,
                "diem_toi_da": 10.0, "pham_vi": PHAM_VI, "cau": cau}],
    }


def para(t: str) -> dict:
    return {"type": "para", "text": t}


def to_de() -> dict:
    tt = {c: (muc, d) for c, _m, muc, d, *_ in DE_KT}
    dem = {"NB": 0, "TH": 0, "VD": 0}
    bl = {}
    for c in DE:
        muc, d = tt[c]
        dem[muc] += 1
        y = re.fullmatch(r"Câu \d+([a-c])", c)
        diem = f"{d:.2f}".rstrip("0").replace(".", ",")
        diem = diem + "0" if diem.endswith(",") else diem
        bl[c] = {"type": "problem", "label": f"{y.group(1)})" if y else f"{c}.", "level": LV[muc], "tier": "onclass",
                 "dang_id": f"{muc}{dem[muc]}", "statement": rf"\textbf{{({diem} điểm)}} " + DE[c]}
    stages = [
        ("review", [para("\\textbf{PHẦN I (3,0 điểm).}")] + [bl[f"Câu {i}"] for i in range(1, 5)]),
        ("concept", [para("\\textbf{PHẦN II (7,0 điểm).}"), para(DAN["5"]), bl["Câu 5a"], bl["Câu 5b"], bl["Câu 5c"]]),
        ("practice1", [para(DAN["6"]), bl["Câu 6a"], bl["Câu 6b"], bl["Câu 7"]]),
        ("practice2", [bl["Câu 8"], bl["Câu 9"]]),
        ("reflection", [para("\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}")]),
    ]
    return {"slug": "de-kiem-tra-chuong-iii-lop-9c", "title": f"Đề kiểm tra Chương III — {TEN} (90 phút)",
            "eyebrow": "LỚP 9C • KIỂM TRA CHƯƠNG III", "grade_label": "Lớp 9 • Đại số", "class_tier": "C",
            "theme": "de_thi",
            "stages": [{"kind": k, "number": i, "title": "", "blocks": b} for i, (k, b) in enumerate(stages, 1)]}


def diem_cau() -> dict:
    t: dict = {}
    for c, _m, _muc, d, *_ in DE_KT:
        k = c.rstrip("abc")
        t[k] = t.get(k, 0) + d
    return t


def soat_gemini(kq: dict) -> list[str]:
    loi = []
    cau = {c["ma"]: c["text"] for c in kq["cau"]}
    for c, d in diem_cau().items():
        t = cau.get(c)
        if t is None:
            loi.append(f"thiếu đáp án {c}")
            continue
        tong = sum(float(v.replace(",", ".")) for v in re.findall(r"\((\d+(?:,\d+)?)đ\)", t))
        if abs(tong - d) > 1e-9:
            loi.append(f"barem {c}: cộng {tong} ≠ {d}")
        gon = re.sub(r"\s|\\,|\\left|\\right|\;|\\!", "", t).replace("\\geq", "\\ge").replace("\\leq", "\\le") \
            .replace("{,}", ",")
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
    for c, _m, muc, d, ph, _ in DE_KT:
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
    nguon = "[[br]]".join(f"\\textbf{{{c}:}} {nguon_ngan(rows[goc(ma)])}." for c, ma, *_ in DE_KT)

    def nhom(*n):
        return [para(cau[f"Câu {i}"]) for i in n]
    stages = [
        ("review", "Ma trận đề", [
            para(f"\\textbf{{Thời gian:}} ${PHUT}$ phút, thang điểm $10$, làm ở buổi Phiếu 4 (ôn tập chương). "
                 f"\\textbf{{Phạm vi:}} {PHAM_VI} Học sinh làm ước ${so(sum(r[4] for r in DE_KT))}$ phút."),
            para(bang), para(bt)]),
        ("concept", "Đáp án Phần I (Câu 1 -- Câu 4)", nhom(1, 2, 3, 4)),
        ("practice1", "Đáp án Câu 5 và Câu 6", nhom(5, 6)),
        ("practice2", "Đáp án Câu 7 -- Câu 9", nhom(7, 8, 9)),
        ("reflection", "Biểu điểm tổng hợp", [
            para(kq["bieu_diem"]), para(kq["tru_diem"]), para("{\\small\\textbf{Nguồn đề}[[br]]" + nguon + "}")]),
    ]
    return {"slug": "ma-tran-va-dap-an-kiem-tra-chuong-iii-lop-9c", "title": "Ma trận và đáp án — Kiểm tra Chương III",
            "eyebrow": "TÀI LIỆU GIÁO VIÊN • LỚP 9C • KIỂM TRA CHƯƠNG III", "grade_label": "Lớp 9 • Đại số",
            "class_tier": "C", "theme": "de_thi",
            "stages": [{"kind": k, "number": i, "title": t, "blocks": b} for i, (k, t, b) in enumerate(stages, 1)]}


def main() -> int:
    rows = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}
    loi = kiem_dap_so()
    nhan = [c for c, *_ in DE_KT]
    if nhan != list(MA_TRAN) or nhan != list(DE):
        loi.append(f"DE_KT lệch MA_TRAN/DE: {nhan}")
    loi += [f"{c}: mã {ma} không có trong ngân hàng" for c, ma, *_ in DE_KT if goc(ma) not in rows]
    if abs(sum(r[3] for r in DE_KT) - 10) > 1e-9 or sum(r[4] for r in DE_KT) > PHUT:
        loi.append("tổng điểm ≠ 10 hoặc phút > 90")
    if not loi:
        print("số liệu SẠCH (SymPy), 10 điểm,", sum(r[4] for r in DE_KT), "phút")
        ghi(D / "de-kiem-tra.json", de_spec(rows))
        ghi(KT / "de-kiem-tra-chuong-iii.json", to_de())
        if "--dap-an" in sys.argv:
            kq = nap_kq(XONG)
            print("ghi_chu Gemini:", kq.get("ghi_chu") or "(trống)")
            cu = r"{(\sqrt{x}+6)(\sqrt{x}-6)}=\dfrac{(\sqrt{x}+6)^2}"  # Câu 9: tách dòng cho điểm không rớt hàng
            c9 = next(c for c in kq["cau"] if c["ma"] == "Câu 9")
            loi = [] if c9["text"].count(cu) == 1 else ["Câu 9: không thấy chỗ tách dòng"]
            c9["text"] = c9["text"].replace(cu, cu.replace("}=", "}$[[br]]$B=", 1))
            loi += soat_gemini(kq)
            if not loi:
                print("đáp án Gemini: soát SẠCH")
                ghi(KT / "ma-tran-va-dap-an-kiem-tra-chuong-iii.json", ma_tran_dap_an(rows, kq))
    for x in loi:
        print("✗", x)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
