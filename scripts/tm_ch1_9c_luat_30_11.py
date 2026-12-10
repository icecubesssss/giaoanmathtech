#!/usr/bin/env python3
"""Thuyết minh chương I 9C (Đại số) — dựng lại theo luật 30/11 (Thầy duyệt khung 10/12/2026).

Khung: outputs/lop-9/dai-so/lop-c/chuong-01-.../ke-hoach-refactor-chuong-i/KHUNG-CHUONG-I-LUAT-30-11.md,
sinh từ scripts/khung_ch1_9c_luat_30_11.py (PHIEU, DE_KT) — script này đọc thẳng PHIEU, không gõ lại.

- Mỗi bài một dòng, đúng thứ tự khung (hết NB → hết TH → VD). Ví dụ đi chung dòng với bài đứng sau nó.
- Bài mở rộng P2 (cân bằng PT hoá học) là dòng 0 thẻ, ghi "không tính giờ".
- Đề: lấy từ ngân hàng chuong-01.json (rút gọn), câu ngoài ngân hàng ghi sách, trang, số bài.
- Thuyết minh cũ (số liệu dẫn từ ngân hàng bịa) sao lưu ở storage/thung-rac/2026-12-10-chuong-01-9c/.

  .venv/bin/python scripts/tm_ch1_9c_luat_30_11.py [-v] [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from khung_ch1_9c_luat_30_11 import PHIEU, BANK  # noqa: E402

OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an/thuyet-minh.json")
ROWS = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}

LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}
# dòng có mục lý thuyết đi kèm (phiếu, số bài trong phiếu)
LT = {(1, 1): 1, (1, 6): 1, (1, 13): 1, (2, 1): 1, (3, 1): 1}


def tex(s: str) -> str:
    """Chữ ngân hàng (Unicode thô) → an toàn cho LaTeX."""
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("{", r"\{"), ("}", r"\}"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("_", r"\_"),
                 ("^", r"\^{}"), ("$", r"\$"), ("~", r"\~{}")):
        s = s.replace(a, b)
    for a, b in (("√", r"$\surd$"), ("→", r"$\to$"), ("≠", r"$\ne$"), ("≤", r"$\le$"), ("≥", r"$\ge$"),
                 ("·", r"$\cdot$"), ("₂", r"$_2$"), ("₃", r"$_3$"), ("₄", r"$_4$"), ("₅", r"$_5$"), ("₀", r"$_0$"),
                 ("²", r"$^2$"), ("³", r"$^3$"), ("°", r"$^\circ$")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def pct(s: str) -> str:
    """Ghi chú khung đã là LaTeX, chỉ còn sót % chưa escape."""
    return re.sub(r"(?<!\\)%", r"\%", s)


def rut(s: str, n: int = 330) -> str:
    s = re.sub(r"^(Giải (bài toán|các bài toán)[^:.]*[:.]\s*)", "", s.strip())
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0]
    return cut + " …"


def nguon_ngan(ma: str) -> str:
    n = ROWS[ma.split("/")[0]]["nguon"]
    n = re.sub(r"\s*\((tr\.PDF|tr\.in)[^)]*\)", "", n)
    n = re.sub(r"^Đề (KT|kiểm tra|thi) ", "", n)
    return n[:110]


def mo_ta(ma, muc, ghi):
    ghi = pct(ghi)
    if ma.startswith("ngoai:"):
        return f"{ghi} \\textit{{(nguyên văn {ma[6:]})}}"
    de = tex(rut(ROWS[ma.split("/")[0]]["de"]))
    return f"{ghi}. Đề: {de} \\textit{{({tex(nguon_ngan(ma))})}}"


def refs(ma):
    return [] if ma.startswith("ngoai:") else [ma.split("/")[0]]


def dung_phieu(p):
    rows, cho = [], []          # cho = ví dụ chờ gắn vào bài kế tiếp
    stt = 0
    for doan in ("lop", "btvn"):
        for loai, ma, muc, the, ghi in p[doan]:
            if loai == "vd":
                cho.append((ma, ghi))
                continue
            if loai == "mr":
                ghi = re.sub(r"^MỞ RỘNG( \(ví dụ\))?: ", lambda m: "Ví dụ: " if m.group(1) else "", ghi)
                rows.append({"dang": f"\\textbf{{Mở rộng (không tính giờ, GV thích thì dạy).}} {mo_ta(ma, muc, ghi)}",
                             "band": muc, "loai": LOAI[muc], "decompose": "none", "vidu": 0, "onclass": 0,
                             "btvn": 0, "lythuyet": 0, "source_refs": refs(ma), "gian_giao": ""})
                continue
            stt += 1
            nhan = f"Bài {stt}" + (" (BTVN)" if doan == "btvn" else "")
            r = {"dang": f"\\textbf{{{nhan}.}} {mo_ta(ma, muc, ghi)}", "band": muc, "loai": LOAI[muc],
                 "decompose": "none", "vidu": 0, "onclass": the if doan == "lop" else 0,
                 "btvn": the if doan == "btvn" else 0, "lythuyet": LT.get((p["so"], stt), 0),
                 "source_refs": refs(ma), "gian_giao": ""}
            if cho:
                vds = "; ".join(f"{pct(g)} \\textit{{({tex(nguon_ngan(m))})}}" for m, g in cho)
                r["dang"] = r["dang"].replace(".}", ".} \\textit{(có ví dụ mẫu: }" + vds + "\\textit{)}", 1)
                r["vidu"] = len(cho)
                r["gian_giao"] = "dien-khuyet"
                r["source_refs"] = [m.split("/")[0] for m, _ in cho] + r["source_refs"]
                cho = []
            rows.append(r)
    assert not cho, f"P{p['so']}: ví dụ cuối không có bài đi sau"
    for i, r in enumerate(rows, 1):
        r["stt"] = i
    return rows


TEN = {
    1: "Phiếu 1 — Giải hệ phương trình: khái niệm, thế, cộng đại số, quy về bậc nhất, đặt ẩn phụ (Bài 1, Bài 2)",
    2: "Phiếu 2 — Giải bài toán bằng cách lập hệ phương trình: quan hệ bậc nhất trực tiếp (Bài 3)",
    3: "Phiếu 3 — Giải bài toán bằng cách lập hệ phương trình: làm chung, làm riêng (Bài 3)",
    4: "Phiếu 4 — Ôn tập chương I \\& kiểm tra chương (90 phút)",
}

THOILUONG = [
    "SGK KNTT chương I: 12 tiết (SGV tr.~29) --- Bài 1 (2 tiết), Bài 2 (4), Luyện tập chung (2), Bài 3 (2), "
    "Bài tập cuối chương (2).",
    "Trung tâm: 4 ca $\\times$ 180 phút. Trên lớp luyện tập 120 phút (phiếu 4: 57 phút vì có kiểm tra chương "
    "90 phút); ví dụ GV làm mẫu không quá 45 phút; BTVN khoảng 90 phút mỗi phiếu.",
    "Thầy chốt 10/12/2026: số phiếu theo số dạng VD Thầy tick --- 3 dạng VD (đặt ẩn phụ, lập hệ trực tiếp, "
    "làm chung -- làm riêng) $\\Rightarrow$ 3 phiếu, cộng phiếu 4 ôn tập $+$ kiểm tra chương.",
    "Phiếu 1: Bài 1 $+$ Bài 2 --- nhận biết, thế, cộng đại số, hệ quy về bậc nhất; đích VD: hệ đặt ẩn phụ.",
    "Phiếu 2: Bài 3 --- lập hệ trực tiếp (số, đơn giá, phần trăm, hình học, chuyển động); cuối phiếu có bài mở rộng "
    "cân bằng phương trình hoá học, không tính giờ.",
    "Phiếu 3: Bài 3 (tiếp) --- làm chung, làm riêng (ẩn là thời gian, đặt ẩn phụ $\\frac1x$); TH ôn năng suất, chuyển động.",
    "Phiếu 4: ôn tập chương $+$ kiểm tra chương 90 phút (đề mới, 100\\% câu ngân hàng, thay đề 45 phút cũ tự soạn).",
    "Bỏ khỏi 9C (Thầy tick 10/12): tìm tham số bằng hệ (C1-05); hệ chứa $m$, tối ưu, nghiệm nguyên, hệ bậc cao (C1-08).",
    "\\textbf{Luật soạn (30/11, 01/12/2026):} hết NB rồi hết TH rồi VD; mỗi bài một mức; bài TH, VD chỉ có đề; "
    "điền khuyết chỉ ở ví dụ; mỗi đề gốc một lần trong cả chương (máy kiểm).",
    "\\textbf{Câu NB (05/12/2026):} không lấy SGK KNTT, không tự soạn; nguồn là SGK Cánh Diều, Chân trời sáng tạo "
    "(lớp 6--9), tài liệu MathTech, đề thi. Câu ngoài ngân hàng ghi sách, trang, số bài (đã soi ảnh trang).",
    "\\textbf{Tỉ lệ NB lệch mốc 40 (có chủ đích):} lớp P1 27\\%, P2 24\\%, P3 12\\%. Phần NB của bài lời văn chỉ là "
    "công thức (phần trăm, $s=vt$, năng suất, đổi đơn vị); SGK chỉ có từng ấy câu đứng riêng, thêm nữa thì lặp ý "
    "hoặc phải tự soạn.",
]

KIEN_THUC_NEN = [
    "Giải phương trình bậc nhất một ẩn, quy tắc chuyển vế (Toán 8).",
    "Nhân đa thức với đa thức (Toán 7, Toán 8) --- dùng khi phá ngoặc khử $xy$.",
    "Điều kiện xác định của phân thức (Toán 8) --- dùng khi đặt ẩn phụ ở mẫu.",
    "Tỉ số phần trăm, giá sau khi giảm $a\\%$, tiền lãi (Toán 6, Toán 7).",
    "Quãng đường $s=v\\cdot t$; đổi phút ra giờ bằng phân số (Toán 6); xuôi dòng $v+v_n$, ngược dòng $v-v_n$ (Toán 8).",
    "Năng suất: làm xong trong $x$ giờ thì mỗi giờ làm được $\\frac1x$ công việc; cộng phân số (Toán 6, Toán 8).",
]

LYTHUYET = [
    "\\textbf{Phương trình bậc nhất hai ẩn} $ax+by=c$ với $a\\ne0$ hoặc $b\\ne0$; nghiệm là cặp số $(x_0;y_0)$; "
    "phương trình có vô số nghiệm (SGK Bài 1).",
    "\\textbf{Hệ hai phương trình bậc nhất hai ẩn}; nghiệm của hệ là nghiệm chung của hai phương trình; "
    "kiểm tra bằng cách thay vào \\emph{cả hai} phương trình.",
    "\\textbf{Phương pháp thế, phương pháp cộng đại số} (SGK Bài 2); dùng MTCT để thử lại nghiệm.",
    "\\textbf{Hệ quy về bậc nhất:} phá ngoặc rồi thu gọn (khử hạng tử $xy$ ở hai vế), bỏ mẫu là hằng số.",
    "\\textbf{Hệ đặt ẩn phụ:} nêu điều kiện xác định $\\rightarrow$ đặt $u$, $v$ $\\rightarrow$ giải hệ theo $u$, $v$ "
    "$\\rightarrow$ thay ngược tìm $x$, $y$ $\\rightarrow$ đối chiếu điều kiện. SGK KNTT Bài 3 Ví dụ 2 cũng đặt "
    "$u=\\frac1x$, $v=\\frac1y$ cho bài làm chung -- làm riêng.",
    "\\textbf{Giải bài toán bằng cách lập hệ} (SGK Bài 3): chọn hai ẩn kèm điều kiện $\\rightarrow$ biểu diễn đại lượng, "
    "lập hai phương trình $\\rightarrow$ giải hệ, đối chiếu điều kiện, trả lời.",
    "Không dùng kí hiệu $\\Leftrightarrow$ trong lời giải hệ (SGV tr.~30): hệ tương đương không có trong chương trình 2018.",
]

VIDU = [
    "Phiếu 1: phương pháp thế, phương pháp cộng (tài liệu chủ đề 1, Dạng 4, Dạng 5); phá ngoặc khử $xy$ (Bài 7a); "
    "đặt ẩn phụ $u=\\frac1x$, $v=\\frac1y$ (Dạng 6, Ví dụ 6a) --- ví dụ cho dạng VD.",
    "Phiếu 2: bài số lượng (CTST Bài 3 Ví dụ 5); lãi suất hai khoản đầu tư (tài liệu chủ đề 1, Dạng 7); "
    "giảm giá hai mặt hàng (CD §3 Bài 6) --- ví dụ cho dạng VD.",
    "Phiếu 3: ca nô xuôi dòng, ngược dòng (CD §3 Bài 4); hai đội làm chung 8 giờ (tài liệu lập hệ) --- ví dụ cho dạng VD.",
    "Mọi ví dụ là bài giải mẫu trình bày như đi thi, có ô điền khuyết; bài tập không có ô điền.",
]

DANG_VD = [
    "\\textbf{Lập hệ trực tiếp (C1-06)} --- có mặt trong 97\\% đề GK1, 95\\% đề CK1, khoảng 82\\% đề thi thử "
    "vào 10 và cả 3 đề Sở Hà Nội; kỹ thuật hay gặp nhất là phần trăm (giảm giá, lãi suất, vượt mức), rồi đơn giá.",
    "\\textbf{Đặt ẩn phụ (C1-04)} --- tính cả bài làm chung (ẩn phụ $\\frac1x$): 33\\% đề GK1, 17\\% đề thi thử, "
    "10\\% đề CK1.",
    "\\textbf{Làm chung -- làm riêng (C1-07)} --- 14\\% đề GK1, 10\\% đề CK1.",
    "Số liệu: tab ``Dạng Ch.I lớp 9C'' (mẫu số là số đề đã mở: GK1 77, CK1 48, GK2 35, CK2 32, vào 10 48; "
    "bộ nhiều đề tách riêng, mã đề song song gộp).",
]

LOISAI = [
    "Nhầm nghiệm của \\emph{phương trình} bậc nhất hai ẩn (vô số nghiệm) với nghiệm của \\emph{hệ}.",
    "Tưởng $0x+y=-1$ không phải phương trình bậc nhất hai ẩn (SGV tr.~32).",
    "Sai dấu khi thế hoặc khi cộng, trừ từng vế; nhắc thử lại nghiệm vào cả hai phương trình hoặc bằng MTCT.",
    "Viết nghiệm sai thứ tự: giá trị của $x$ đứng trước.",
    "Phá ngoặc sai dấu, quên khử $xy$ ở hai vế.",
    "Hệ đặt ẩn phụ: quên điều kiện xác định, quên thay ngược tìm $x$, $y$.",
    "Lập hệ: quên điều kiện của ẩn, quên đối chiếu; đổi sai thời gian (15 phút $=\\frac14$ giờ, không phải $0{,}15$ giờ).",
    "Làm chung: lấy thời gian cộng thời gian thay vì cộng năng suất $\\frac1x+\\frac1y$.",
]

KIENTHUC_NB = [
    "Nhận dạng phương trình, hệ bậc nhất hai ẩn; hệ số $a$, $b$, $c$; kiểm tra cặp số là nghiệm.",
    "Nhân hai vế một phương trình để cộng đại số; MTCT tìm nghiệm của hệ.",
    "Điều kiện xác định của phân thức; nhân đa thức với đa thức.",
    "Phần trăm, lãi suất, nồng độ; $s=vt$; đổi phút ra giờ; chu vi hình chữ nhật; đơn giá.",
    "Năng suất $\\frac1x$; cộng phân số; vận tốc xuôi dòng, ngược dòng.",
]


def dung():
    cu = json.loads(OUT.read_text(encoding="utf-8"))
    phieu = []
    for p in PHIEU:
        ph = {"code": str(p["so"]), "title": TEN[p["so"]], "so_ca": 1, "rows": dung_phieu(p)}
        if p.get("kt"):
            ph["kiem_tra_phut"] = 90
        phieu.append(ph)
    return {"slug": cu["slug"],
            "title": "Chương I. Phương trình và hệ hai phương trình bậc nhất hai ẩn (Bài 1 – Bài 3 SGK) — bản luật 30/11",
            "grade": "lop-9", "subject": "dai-so", "tier": "C", "tuan": cu.get("tuan", "04-07"), "chuong": "chuong-01",
            "luat_16_11": True, "luat_30_11": True, "thoiluong": THOILUONG, "kien_thuc_nen": KIEN_THUC_NEN,
            "lythuyet": LYTHUYET, "vidu": VIDU, "dang_vd": DANG_VD, "loisai": LOISAI, "kienthuc_nb": KIENTHUC_NB,
            "phieu": phieu}


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        oc = sum(r["onclass"] for r in p["rows"])
        bt = sum(r["btvn"] for r in p["rows"])
        vd = sum(r["vidu"] for r in p["rows"])
        print(p["code"], f"| dòng {len(p['rows'])} · ví dụ {vd} · lớp {oc} thẻ · BTVN {bt} thẻ")
        if "-v" in sys.argv:
            for r in p["rows"]:
                print(f"  {r['stt']:2} {r['band']} vd={r['vidu']} oc={r['onclass']} bt={r['btvn']} {r['dang'][:120]}")
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
