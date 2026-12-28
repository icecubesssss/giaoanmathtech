#!/usr/bin/env python3
"""Dựng Phiếu 4 chương V Hình 9C (đẳng thức tích, hai góc bằng nhau bằng tam giác đồng dạng) — 16/12/2026.

Claude chốt đề nguyên văn, dàn ý đúng, toạ độ hình (tự kiểm); Gemini viết chữ
(scripts/gemini/viec_1612_p4_ch5_9c.py). Khung: PHIEU[3] của scripts/khung_ch5_9c_luat_30_11.py.

  .venv/bin/python scripts/dung_phieu_4_ch5_9c.py          # chỉ kiểm hình, kiểm đẳng thức
  .venv/bin/python scripts/dung_phieu_4_ch5_9c.py --ghi    # ghép kết quả thợ, ghi seed
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.tikz_geo import Fig, dist, foot, lerp, polar, tangent_points  # noqa: E402

SLUG = "phieu-4-chung-minh-he-thuc-tich-bang-dong-dang"
SEED = ROOT / f"inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/{SLUG}.json"
XONG = ROOT / "storage/gemini/xong"
R = 1.9


# ── công cụ kiểm ──
def goc(v, a, b):
    u, w = (a[0] - v[0], a[1] - v[1]), (b[0] - v[0], b[1] - v[1])
    return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / math.hypot(*u) / math.hypot(*w)))


def dong_dang(P, t1, t2):
    """△t1 ∽ △t2 đúng thứ tự đỉnh: ba tỉ số cạnh bằng nhau."""
    a, b = [P[x] for x in t1], [P[x] for x in t2]
    k = [dist(a[i], a[j]) / dist(b[i], b[j]) for i, j in ((0, 1), (1, 2), (0, 2))]
    assert max(k) - min(k) < 1e-6, (t1, t2, k)


def tich(P, *ves):
    v = [math.prod(dist(P[s[0]], P[s[1]]) for s in ve) for ve in ves]
    assert max(v) - min(v) < 1e-6, (ves, v)


def giao(a, b, c, d):
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d
    m = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    p, q = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((p * (x3 - x4) - (x1 - x2) * q) / m, (p * (y3 - y4) - (y1 - y2) * q) / m)


# ── hình ──
def h_hai_tiep_tuyen(ten="M", a="A", b="B", noi_ab=True):
    """Điểm ngoài, hai tiếp tuyến, H."""
    f, O, M = Fig(), (0, 0), (4.3, 0)
    A, B = tangent_points(O, R, M)
    f.circle(O, R)
    for x, y in (("M", "A"), ("M", "B"), ("O", "A"), ("O", "B"), ("O", "M"), ("A", "B")):
        d = {"O": O, "M": M, "A": A, "B": B}
        f.seg(d[x], d[y])
    f.right(A, O, M); f.right(B, O, M)
    H = foot(A, O, M)
    f.pt("O", O); f.pt(ten, M); f.pt(a, A); f.pt(b, B); f.pt("H", H)
    P = {"O": O, "M": M, "A": A, "B": B, "H": H}
    dong_dang(P, "OHA", "OAM"); tich(P, ("OA", "OA"), ("OH", "OM"))
    return f, P


def h_vd2():
    f, P = h_hai_tiep_tuyen()
    O, M, A = P["O"], P["M"], P["A"]
    D = (-A[0], -A[1])
    C = foot(A, M, D)
    assert abs(dist(C, O) - R) < 1e-9
    f.seg(A, D); f.seg(M, D); f.seg(A, C); f.seg(O, C, "ink, dashed")
    f.right(C, A, M)
    f.pt("D", D); f.pt("C", C, where=-20)
    P.update(D=D, C=C)
    dong_dang(P, "MHA", "MAO"); dong_dang(P, "MCA", "MAD")
    tich(P, ("MH", "MO"), ("MC", "MD"), ("MA", "MA"))
    return f.tikz()


def h_hai_duong_cao(A=(1.75, 3.0), C=(4.4, 0), noi_de=False):
    f, B = Fig(), (0, 0)
    D, E = foot(B, A, C), foot(C, A, B)
    f.poly(A, B, C); f.seg(B, D); f.seg(C, E)
    if noi_de:
        f.seg(D, E)
    f.right(D, B, A if noi_de is None else C); f.right(E, C, B)
    for n, p in dict(A=A, B=B, C=C, D=D, E=E).items():
        f.pt(n, p)
    P = dict(A=A, B=B, C=C, D=D, E=E)
    assert max(goc(A, B, C), goc(B, A, C), goc(C, A, B)) < 89
    dong_dang(P, "ABD", "ACE"); tich(P, ("AB", "AE"), ("AC", "AD")); dong_dang(P, "ADE", "ABC")
    return f.tikz(), P


def h_bai5():
    f, O, B, C, A = Fig(), (0, 0), (0, -R), (0, R), (4.6, -R)
    H = foot(O, A, C)
    D = (2 * H[0] - C[0], 2 * H[1] - C[1])
    assert abs(dist(D, O) - R) < 1e-9
    f.circle(O, R); f.poly(A, B, C); f.seg(O, H)
    f.right(B, A, C); f.right(H, O, A)
    for n, p in dict(O=O, B=B, C=C, A=A, H=H, D=D).items():
        f.pt(n, p)
    P = dict(O=O, B=B, C=C, A=A, H=H)
    dong_dang(P, "OHC", "ABC")
    assert abs(dist(C, H) * dist(C, A) - 2 * R * R) < 1e-9
    return f.tikz()


def h_bai7():
    f, A, B, C = Fig(), (1.75, 3.0), (0, 0), (4.4, 0)
    H = foot(A, B, C); M, N = foot(H, A, B), foot(H, A, C)
    f.poly(A, B, C); f.seg(A, H); f.seg(H, M); f.seg(H, N); f.seg(M, N)
    f.right(H, A, C); f.right(M, H, B); f.right(N, H, C)
    P = dict(A=A, B=B, C=C, H=H, M=M, N=N)
    for n, p in P.items():
        f.pt(n, p)
    assert max(goc(A, B, C), goc(B, A, C), goc(C, A, B)) < 89
    dong_dang(P, "AMH", "AHB"); dong_dang(P, "ANH", "AHC"); dong_dang(P, "ANM", "ABC")
    tich(P, ("AH", "AH"), ("AM", "AB"), ("AN", "AC"))
    return f.tikz()


def h_bai12():
    f, O, A, M = Fig(), (0, 0), (3.9, 0), (3.9, 2.7)
    B, C = tangent_points(O, R, M)
    H, K = foot(B, O, M), giao(B, C, O, A)
    f.circle(O, R)
    f.seg(O, A); f.seg((3.9, -1.1), (3.9, 3.3)); f.seg(O, M); f.seg(M, B); f.seg(O, B); f.seg(O, C); f.seg(B, C)
    f.right(A, O, M); f.right(B, O, M); f.right(H, M, C)
    P = dict(O=O, A=A, M=M, B=B, C=C, H=H, K=K)
    for n, p in P.items():
        f.pt(n, p)
    f.text((3.9, -0.9), "$d$", 0)
    dong_dang(P, "OHK", "OAM"); dong_dang(P, "OHB", "OBM")
    tich(P, ("OK", "OA"), ("OH", "OM"), ("OB", "OB"))
    return f.tikz()


def h_trung_tuyen():
    f, O, A, D, C = Fig(), (0, 0), (-R, 0), (R, 0), polar(62, R)
    f.circle(O, R); f.poly(A, C, D); f.seg(O, C, "brand"); f.right(C, A, D)
    f.tick(O, A); f.tick(O, D); f.tick(O, C)
    for n, p in dict(O=O, A=A, D=D, C=C).items():
        f.pt(n, p)
    return f.tikz()


def h_lt1():
    """Hai tam giác có hai cặp góc bằng nhau."""
    f = Fig()
    A, B, C = (1.05, 1.95), (0, 0), (2.7, 0)
    k, dx = 0.62, 3.7
    A1, B1, C1 = [(dx + k * p[0], k * p[1]) for p in (A, B, C)]
    for a, b, c in ((A, B, C), (A1, B1, C1)):
        f.poly(a, b, c); f.angle(b, c, a, r=0.3); f.angle(c, a, b, r=0.3); f.angle(c, a, b, r=0.38)
    for n, p, s in (("A", A, "$A$"), ("B", B, "$B$"), ("C", C, "$C$"), ("A1", A1, "$M$"), ("B1", B1, "$N$"), ("C1", C1, "$P$")):
        f.pt(n, p, s)
    return f.tikz()


def h_bai1():
    f = Fig()
    A, B, C, k, dx = (0.75, 1.05), (0, 0), (1.35, 0), 1.35, 2.7
    A1, B1, C1 = [(dx + k * p[0], k * p[1]) for p in (A, B, C)]
    f.poly(A, B, C); f.poly(A1, B1, C1)
    for n, p, s in (("A", A, "$A$"), ("B", B, "$B$"), ("C", C, "$C$"), ("A1", A1, "$A'$"), ("B1", B1, "$B'$"), ("C1", C1, "$C'$")):
        f.pt(n, p, s)
    return f.tikz()


def h_bai2():
    f = Fig()
    for i, (dx, g) in enumerate(((0, 35), (2.6, 35), (5.0, 55)), 1):
        O = (dx, 0)
        f.seg(O, (dx + 1.5, 0)); f.seg(O, polar(g, 1.5, O))
        f.angle(O, (dx + 1, 0), polar(g, 1, O), r=0.4)
        f.text(polar(g / 2, 0.8, O), f"${i}$", g / 2)
    return f.tikz()


def h_bai3():
    """Hình 85 SGK Cánh Diều: △IMN vuông tại M, P trên IN, Q trên IM, PQ ⊥ IN."""
    f, M, N, I = Fig(), (0, 0), (-1.9, 0), (0, 2.5)
    Q = (0, 0.6)
    P_ = foot(Q, I, N)
    f.poly(I, M, N); f.seg(P_, Q); f.right(M, N, I); f.right(P_, Q, I)
    P = dict(I=I, M=M, N=N, P=P_, Q=Q)
    for n, p in P.items():
        f.pt(n, p)
    dong_dang(P, "IMN", "IPQ")
    return f.tikz()


def h_bai4():
    """Hình 8 SGK CTST: E, A, C thẳng hàng; D, A, F thẳng hàng; AE=3, AF=4, AD=6, AC=8."""
    f, A, s = Fig(), (0, 0), 0.36
    E, C = polar(150, 3 * s), polar(-30, 8 * s)
    F, D = polar(24, 4 * s), polar(204, 6 * s)
    f.seg(E, C); f.seg(D, F); f.seg(E, D); f.seg(F, C)
    P = dict(A=A, D=D, E=E, C=C, F=F)
    for n, p in P.items():
        f.pt(n, p)
    dong_dang(P, "ADE", "ACF")
    for a, b, t in ((A, E, "3"), (A, F, "4"), (A, D, "6"), (A, C, "8")):
        f.seglabel(a, b, f"${t}$")
    return f.tikz()


def h_bai8():
    """Hình 3 SGK CTST: M ∈ AB, N ∈ AC, MN = 4, BC = 12."""
    f, A, B, C = Fig(), (1.2, 2.6), (0, 0), (3.6, 0)
    M, N = lerp(A, B, 1 / 3), lerp(A, C, 1 / 3)
    f.poly(A, B, C); f.seg(M, N)
    for n, p in dict(A=A, B=B, C=C, M=M, N=N).items():
        f.pt(n, p)
    f.seglabel(M, N, "$4$", 0.5); f.seglabel(B, C, "$12$", 0.5)
    return f.tikz()


def h_bai9():
    """Hình 74 SGK Cánh Diều: AB=4, AC=5, Â=60°; MN=3, MP=3,75, M̂=60°."""
    f, s = Fig(), 0.5
    A, B = (0, 0), (4 * s, 0)
    C = polar(60, 5 * s)
    M = (3.6, 3 * s * math.sin(math.radians(70)))
    N, P_ = polar(-110, 3 * s, M), polar(-50, 3.75 * s, M)
    P = dict(A=A, B=B, C=C, M=M, N=N, P=P_)
    dong_dang(P, "ABC", "MNP")
    f.poly(A, B, C); f.poly(M, N, P_)
    f.angle(A, B, C, r=0.3); f.angle(M, N, P_, r=0.28)
    for n, p in P.items():
        f.pt(n, p)
    f.text(polar(30, 0.62), r"\scriptsize$60^\circ$", 30); f.text(polar(-80, 0.6, M), r"\scriptsize$60^\circ$", -80)
    f.seglabel(A, B, "$4$"); f.seglabel(A, C, "$5$"); f.seglabel(M, N, "$3$"); f.seglabel(M, P_, "$3{,}75$")
    return f.tikz()


def hinh():
    cao7, _ = h_hai_duong_cao(A=(2.6, 3.0), C=(4.2, 0))   # Bài 6: AB > AC
    cao3, _ = h_hai_duong_cao(noi_de=True)                 # Ví dụ 3: AB < AC
    return {"ktbc": h_hai_tiep_tuyen("A", "B", "C")[0].tikz(), "nhac": h_trung_tuyen(), "lt1": h_lt1(),
            "vd1": h_hai_tiep_tuyen()[0].tikz(), "vd2": h_vd2(), "vd3": cao3,
            "b1": h_bai1(), "b2": h_bai2(), "b3": h_bai3(), "b4": h_bai4(), "b5": h_bai5(), "b6": cao7, "b7": h_bai7(),
            "b8": h_bai8(), "b9": h_bai9(), "b11": h_hai_tiep_tuyen("A", "B", "C")[0].tikz(), "b12": h_bai12()}


# ── đề (nguyên văn nguồn; đề thi chỉ dùng ý b nên chỉ in giả thiết ý b cần) ──
TTT = r"\triangle "
VIDU = [
    {"nhan": "Ví dụ 1", "muc": "TH", "hinh": "vd1", "nguon": r"Đề cuối kì I Phòng GD\&ĐT Gia Lâm 2024--2025, Bài 4.2, ý b",
     "de": r"Từ điểm $M$ nằm ngoài đường tròn $(O; R)$, kẻ các tiếp tuyến $MA$, $MB$ của đường tròn $(O)$ ($A$, $B$ là các tiếp điểm). "
           r"Gọi $H$ là giao điểm của $AB$ và $OM$. Chứng minh: $AB \perp OM$ tại $H$ và $OA^2 = OH \cdot OM$.",
     "y": r"MA = MB (tính chất hai tiếp tuyến cắt nhau), OA = OB = R nên OM là đường trung trực của AB, vậy AB ⊥ OM tại H. MA là tiếp tuyến tại A nên MA ⊥ OA, góc OAM = 90°. Xét △OHA và △OAM: góc OHA = góc OAM = 90°; góc AOM chung ⇒ △OHA ∽ △OAM (g.g) ⇒ OH/OA = OA/OM ⇒ OA² = OH·OM."},
    {"nhan": "Ví dụ 2", "muc": "VD", "hinh": "vd2", "nguon": r"Đề học kì I THCS\&THPT Tạ Quang Bửu 2025--2026, Bài IV.2, ý b",
     "de": r"Cho đường tròn $(O; R)$ và điểm $M$ nằm ngoài đường tròn. Qua $M$ kẻ hai tiếp tuyến $MA$, $MB$ với đường tròn ($A$, $B$ là các tiếp điểm). "
           r"Đoạn thẳng $OM$ cắt đoạn thẳng $AB$ tại $H$. Kẻ đường kính $AD$ của đường tròn $(O; R)$. Đoạn thẳng $MD$ cắt đường tròn tại điểm $C$ khác $D$. "
           r"Chứng minh $AB \perp OM$ và $MH \cdot MO = MC \cdot MD$.",
     "y": r"MA = MB, OA = OB = R nên OM là đường trung trực của AB ⇒ AB ⊥ OM tại H. MA là tiếp tuyến tại A nên MA ⊥ OA, góc MAO = góc MAD = 90° (O thuộc AD). Xét △MHA và △MAO: góc MHA = góc MAO = 90°; góc AMO chung ⇒ △MHA ∽ △MAO (g.g) ⇒ MH/MA = MA/MO ⇒ MH·MO = MA² (1). △ACD có CO là đường trung tuyến (O là trung điểm của AD) và CO = AD/2 (bán kính bằng nửa đường kính) nên △ACD vuông tại C ⇒ AC ⊥ MD, góc MCA = 90°. Xét △MCA và △MAD: góc MCA = góc MAD = 90°; góc AMD chung ⇒ △MCA ∽ △MAD (g.g) ⇒ MC/MA = MA/MD ⇒ MC·MD = MA² (2). Từ (1) và (2) ⇒ MH·MO = MC·MD."},
    {"nhan": "Ví dụ 3", "muc": "VD", "hinh": "vd3", "nguon": r"Đề cuối kì I Phòng GD\&ĐT Hoài Đức 2024--2025, Bài 4.2, ý b",
     "de": r"Cho tam giác $ABC$ nhọn ($AB < AC$) có hai đường cao $BD$ và $CE$. Chứng minh: $AE \cdot AB = AD \cdot AC$ và $\widehat{ADE} = \widehat{ABC}$.",
     "y": r"BD, CE là đường cao nên BD ⊥ AC tại D, CE ⊥ AB tại E. Xét △AEC và △ADB: góc AEC = góc ADB = 90°; góc BAC chung ⇒ △AEC ∽ △ADB (g.g) ⇒ AE/AD = AC/AB ⇒ AE·AB = AD·AC. Từ đẳng thức tích ⇒ AD/AB = AE/AC. Xét △ADE và △ABC: AD/AB = AE/AC (chứng minh trên); góc BAC chung (xen giữa) ⇒ △ADE ∽ △ABC (c.g.c) ⇒ góc ADE = góc ABC (hai góc tương ứng)."},
]
BAI = [
    {"so": 1, "muc": "NB", "tier": "onclass", "ma": "NB1", "hinh": "b1", "san": True, "nguon": "SGK Chân trời sáng tạo 8 tập 2, tr. 65, Bài 3a",
     "de": r"Trong Hình 1, cho biết $\triangle ABC \backsim \triangle A'B'C'$. Viết tỉ số của các cạnh tương ứng và chỉ ra các cặp góc tương ứng.",
     "y": "AB/A'B' = AC/A'C' = BC/B'C'; góc A và góc A', góc B và góc B', góc C và góc C' (bằng nhau)."},
    {"so": 2, "muc": "NB", "tier": "onclass", "ma": "NB2", "hinh": "b2", "nguon": "SGK Chân trời sáng tạo 7 tập 1, tr. 84, Bài 5",
     "de": r"Ta gọi hai góc có tổng bằng $90^\circ$ là hai góc phụ nhau. Hãy viết giả thiết, kết luận bằng kí hiệu và chứng minh định lí: “Hai góc cùng phụ một góc thứ ba thì bằng nhau”.",
     "y": r"Kí hiệu ba góc là $\widehat{O_1}$, $\widehat{O_2}$, $\widehat{O_3}$ như hình (ghi 1, 2, 3). Dòng giả thiết: Ô1 + Ô3 = 90°, Ô2 + Ô3 = 90°. Dòng kết luận: Ô1 = Ô2. Chứng minh: Ô1 = 90° − Ô3; Ô2 = 90° − Ô3 nên Ô1 = Ô2. Dòng cuối Vậy."},
    {"so": 3, "muc": "NB", "tier": "onclass", "ma": "NB3", "hinh": "b3", "san": True, "nguon": "SGK Cánh Diều 8 tập 2, tr. 84, Ví dụ 4",
     "de": r"Hai tam giác $IMN$ và $IPQ$ ở Hình 2 có đồng dạng hay không? Vì sao?",
     "y": "góc IMN = góc IPQ = 90°; góc MIN = góc PIQ (góc I chung) ⇒ △IMN ∽ △IPQ (g.g). Trả lời: có."},
    {"so": 4, "muc": "NB", "tier": "onclass", "ma": "NB4", "hinh": "b4", "san": True, "nguon": "SGK Chân trời sáng tạo 8 tập 2, tr. 69, Thực hành 2",
     "de": r"Cho tam giác $ADE$ và tam giác $ACF$ có các kích thước như trong Hình 3. Chứng minh rằng $\triangle ADE \backsim \triangle ACF$.",
     "y": "Nêu tỉ số trước: AD/AC = 6/8 = 3/4; AE/AF = 3/4 nên AD/AC = AE/AF. Rồi góc xen giữa: góc DAE = góc CAF (hai góc đối đỉnh). Kết luận △ADE ∽ △ACF (c.g.c)."},
    {"so": 5, "muc": "TH", "tier": "onclass", "ma": "TH1", "hinh": "b5", "nguon": r"Đề cuối kì I Phòng GD\&ĐT Cầu Giấy 2024--2025, Câu IV.2, ý b",
     "de": r"Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn. Từ $A$ kẻ tiếp tuyến $AB$ với đường tròn $(O)$ ($B$ là tiếp điểm). Kẻ đường kính $BC$ của đường tròn $(O)$, "
           r"đoạn thẳng $AC$ cắt đường tròn $(O)$ tại điểm thứ hai $D$. Kẻ $OH \perp CD$ ($H \in CD$). Chứng minh $\triangle OHC$ đồng dạng với $\triangle ABC$ và $CH \cdot CA = 2R^2$.",
     "y": "AB là tiếp tuyến tại B nên AB ⊥ OB, góc ABC = 90° (O thuộc BC). OH ⊥ CD tại H nên góc OHC = 90°. Xét △OHC và △ABC: góc OHC = góc ABC = 90°; góc OCH = góc ACB (góc chung, vì O thuộc BC, H thuộc AC) ⇒ △OHC ∽ △ABC (g.g) ⇒ CO/CA = CH/CB ⇒ CH·CA = CO·CB = R·2R = 2R²."},
    {"so": 6, "muc": "TH", "tier": "onclass", "ma": "TH2", "hinh": "b6", "nguon": "Đề giữa kì I THCS Thanh Quan 2024--2025 (Đề số 1), Bài IV, ý 2",
     "de": r"Cho $\triangle ABC$ có ba góc nhọn, $AB > AC$, hai đường cao $BD$ và $CE$. Chứng minh: $AB \cdot AE = AC \cdot AD$.",
     "y": "BD ⊥ AC tại D, CE ⊥ AB tại E. Xét △ABD và △ACE: góc ADB = góc AEC = 90°; góc BAC chung ⇒ △ABD ∽ △ACE (g.g) ⇒ AB/AC = AD/AE ⇒ AB·AE = AC·AD."},
    {"so": 7, "muc": "VD", "tier": "onclass", "ma": "VD1", "hinh": "b7", "nguon": "Đề học kì II THCS Ngọc Thụy (Long Biên) 2024--2025, Đề 1, Bài IV.2, ý b",
     "de": r"Cho tam giác $ABC$ có ba góc nhọn và $AH$ là đường cao của tam giác $ABC$. Gọi $M$, $N$ lần lượt là chân đường vuông góc kẻ từ $H$ đến $AB$ và $AC$. "
           r"Chứng minh $AH^2 = AM \cdot AB$ và $\widehat{ANM} = \widehat{ABC}$.",
     "y": "HM ⊥ AB tại M, AH ⊥ BC tại H. Xét △AMH và △AHB: góc AMH = góc AHB = 90°; góc BAH chung ⇒ △AMH ∽ △AHB (g.g) ⇒ AM/AH = AH/AB ⇒ AH² = AM·AB (1). HN ⊥ AC tại N. Xét △ANH và △AHC: góc ANH = góc AHC = 90°; góc CAH chung ⇒ △ANH ∽ △AHC (g.g) ⇒ AN/AH = AH/AC ⇒ AH² = AN·AC (2). Từ (1), (2) ⇒ AN·AC = AM·AB ⇒ AN/AB = AM/AC. Xét △ANM và △ABC: AN/AB = AM/AC (chứng minh trên); góc BAC chung (xen giữa) ⇒ △ANM ∽ △ABC (c.g.c) ⇒ góc ANM = góc ABC (hai góc tương ứng). KHÔNG dùng thẳng hệ thức lượng."},
    {"so": 8, "muc": "NB", "tier": "btvn", "ma": "NB5", "hinh": "b8", "san": True, "nguon": "SGK Chân trời sáng tạo 8 tập 2, tr. 63, Thực hành 1a",
     "de": r"Quan sát Hình 1, cho biết $\triangle AMN \backsim \triangle ABC$. Hãy viết tỉ số của các cạnh tương ứng và tính tỉ số đồng dạng.",
     "y": "AM/AB = AN/AC = MN/BC; k = MN/BC = 4/12 = 1/3."},
    {"so": 9, "muc": "NB", "tier": "btvn", "ma": "NB6", "hinh": "b9", "san": True, "nguon": "SGK Cánh Diều 8 tập 2, tr. 81, Bài 1b, 1c",
     "de": r"Cho Hình 2, biết $\triangle ABC \backsim \triangle MNP$.[[br]]{}a) [NB] Góc nào của tam giác $MNP$ bằng góc $B$?[[br]]"
           r"{}b) [NB] Góc nào của tam giác $ABC$ bằng góc $P$?",
     "y": "a) góc B = góc N; b) góc P = góc C (các cặp góc tương ứng của △ABC ∽ △MNP)."},
    {"so": 10, "muc": "NB", "tier": "btvn", "ma": "NB7", "hinh": None, "nguon": "SGK Chân trời sáng tạo 7 tập 2, tr. 6, Khám phá 2b",
     "de": r"Từ tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$, ta nhân cả hai vế với $bd$ thì có kết quả gì?",
     "y": "a/b · bd = c/d · bd; vế trái bằng ad, vế phải bằng bc; Vậy ad = bc."},
    {"so": 11, "muc": "TH", "tier": "btvn", "ma": "TH3", "hinh": "b11", "nguon": "Đề cuối kì I THCS Nhật Tân 2025--2026, Bài IV.2, ý b",
     "de": r"Từ điểm $A$ nằm ngoài đường tròn $(O)$, kẻ hai tiếp tuyến $AB$ và $AC$ tới đường tròn $(O)$ ($B$, $C$ là các tiếp điểm). "
           r"Gọi $H$ là giao điểm của $AO$ và $BC$. Chứng minh rằng $OA \perp BC$ và $BC^2 = 4HO \cdot HA$.",
     "y": "AB = AC (tính chất hai tiếp tuyến cắt nhau), OB = OC nên OA là đường trung trực của BC ⇒ OA ⊥ BC tại H và H là trung điểm của BC (BC = 2HB). AB là tiếp tuyến tại B ⇒ góc OBA = 90°. Xét △HBA và △HOB: góc BHA = góc OHB = 90°; góc HBA = góc HOB (cùng phụ với góc OBH) ⇒ △HBA ∽ △HOB (g.g) ⇒ HB/HO = HA/HB ⇒ HB² = HO·HA ⇒ BC² = 4HB² = 4HO·HA."},
    {"so": 12, "muc": "VD", "tier": "btvn", "ma": "VD2", "hinh": "b12", "nguon": "Đề cuối kì I THCS Hoàng Liệt 2025--2026, Bài 4.2, ý b",
     "de": r"Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn. Qua $A$ kẻ đường thẳng $(d) \perp OA$. Lấy điểm $M$ bất kì trên $(d)$. Kẻ tiếp tuyến $MB$ với đường tròn $(O)$ "
           r"($B$ là tiếp điểm). Trên đường tròn $(O)$ lấy điểm $C$ sao cho $OM$ là tia phân giác của $\widehat{BOC}$. Dây $BC$ cắt $OA$, $OM$ lần lượt tại $K$, $H$. "
           r"Chứng minh rằng $OK \cdot OA = OH \cdot OM = R^2$.",
     "y": "△OBC có OB = OC = R nên cân tại O; OH là đường phân giác của góc BOC nên đồng thời là đường cao ⇒ OM ⊥ BC tại H. (d) ⊥ OA tại A nên góc OAM = 90°. Xét △OHK và △OAM: góc OHK = góc OAM = 90°; góc AOM chung (góc HOK = góc AOM) ⇒ △OHK ∽ △OAM (g.g) ⇒ OH/OA = OK/OM ⇒ OK·OA = OH·OM (1). MB là tiếp tuyến tại B nên MB ⊥ OB, góc OBM = 90°. Xét △OHB và △OBM: góc OHB = góc OBM = 90°; góc BOM chung ⇒ △OHB ∽ △OBM (g.g) ⇒ OH/OB = OB/OM ⇒ OH·OM = OB² = R² (2). Từ (1), (2) ⇒ OK·OA = OH·OM = R²."},
]
HINH_SO = {1: "Hình 1", 3: "Hình 2", 4: "Hình 3", 8: "Hình 1", 9: "Hình 2"}


def doc(id_):
    d = json.loads((XONG / f"p4ch5-1612-{id_}.json").read_text(encoding="utf-8"))
    for k in ("ket_qua", "json", "data", "result"):
        if isinstance(d.get(k), dict):
            return d[k]
    return d


def sach(s):
    s = s.strip()
    s = re.sub(r"^(\[\[br\]\])+", "", s)
    return s


def ghep_hinh(sol, tikz, so_dong, cot=None):
    """Lời giải GV: hình bên phải, `so_dong` dòng đầu bên trái, phần còn lại chạy hết bề ngang."""
    dg = sol.split("[[br]]")
    trai, sau = "[[br]]".join(dg[:so_dong]), "[[br]]".join(dg[so_dong:])
    if cot:   # phần sau dài: xếp hai cột (tới dòng `cot` | còn lại), câu "Vậy" chạy hết bề ngang
        c = [r"\begin{minipage}[t]{0.485\linewidth}" + "[[br]]".join(x) + r"\end{minipage}" for x in (dg[so_dong:cot], dg[cot:-1])]
        sau = r"\noindent" + c[0] + r"\hfill" + c[1] + "[[br]]" + dg[-1]
    return (r"\par\noindent\begin{minipage}[c]{0.62\linewidth}" + trai + r"\end{minipage}\hfill\begin{minipage}[c]{0.36\linewidth}\centering"
            r"\adjustbox{max width=\linewidth,max totalheight=4cm}{" + tikz + r"}\end{minipage}" + (r"\par\smallskip " + sau if sau else ""))


def hai_cot(chu, tikz, cap, trai=0.60, cao="4.2cm"):
    """Chữ bên trái, hình bên phải; phần viết sau chạy hết bề ngang và ngắt trang được."""
    phai = 0.975 - trai
    return (rf"\noindent\begin{{minipage}}[c]{{{trai}\linewidth}}" + chu + rf"\end{{minipage}}\hfill\begin{{minipage}}[c]{{{phai:.3f}\linewidth}}\centering"
            rf"\adjustbox{{width=0.96\linewidth,max totalheight={cao}}}{{" + tikz + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}" + cap
            + r"}\end{minipage}\par\smallskip ")


def build():
    H = hinh()
    a, b = doc("a"), doc("b")
    LG = {x["label"]: sach(x["solution"]) for x in b["bai"]}
    LGV = {x["label"].rstrip("."): sach(x["solution"]) for x in a["vi_du"]}
    for p in sorted(XONG.glob("p4ch5-1612-sua*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem.split("sua")[1]) or 0)):
        d = doc(p.stem.replace("p4ch5-1612-", ""))
        LG.update({x["label"]: sach(x["solution"]) for x in d.get("bai", [])})
        LGV.update({x["label"].rstrip("."): sach(x["solution"]) for x in d.get("vi_du", [])})
    LG["Bài 11."] = (
        r"Ta có $AB = AC$ (tính chất hai tiếp tuyến cắt nhau) và $OB = OC$ (bán kính của $(O)$) nên $O$ và $A$ cùng thuộc đường trung trực của đoạn thẳng $BC$.[[br]]"
        r"$\Rightarrow OA$ là đường trung trực của đoạn thẳng $BC$, nên $OA \perp BC$ tại $H$ và $H$ là trung điểm của $BC$, hay $BC = 2HB$ và $\widehat{BHA} = \widehat{OHB} = 90^\circ$.[[br]]"
        r"Vì $AB$ là tiếp tuyến của $(O)$ tại $B$ nên $AB \perp OB$ tại $B$, hay $\widehat{OBA} = 90^\circ$, nên $\widehat{HBA} + \widehat{OBH} = 90^\circ$.[[br]]"
        r"Trong $\triangle OHB$ vuông tại $H$, ta có $\widehat{HOB} + \widehat{OBH} = 90^\circ$.[[br]]"
        r"$\Rightarrow \widehat{HBA} = \widehat{HOB}$ (cùng phụ với $\widehat{OBH}$).[[br]]"
        r"Xét $\triangle HBA$ và $\triangle HOB$ có:[[br]]"
        r"$\widehat{BHA} = \widehat{OHB} = 90^\circ$ (chứng minh trên)[[br]]"
        r"$\widehat{HBA} = \widehat{HOB}$ (chứng minh trên)[[br]]"
        r"$\Rightarrow \triangle HBA \backsim \triangle HOB$ (g.g)[[br]]"
        r"$\Rightarrow \dfrac{HB}{HO} = \dfrac{HA}{HB}$ (hai cặp cạnh tương ứng tỉ lệ)[[br]]"
        r"$\Rightarrow HB^2 = HO \cdot HA$.[[br]]"
        r"Vì $BC = 2HB$ nên $BC^2 = (2HB)^2 = 4HB^2 = 4HO \cdot HA$.[[br]]"
        r"Vậy $OA \perp BC$ và $BC^2 = 4HO \cdot HA$."
    )

    def bai(k):
        n = f"Bài {k['so']}."
        de = k["de"] if k["so"] == 9 else f"[{k['muc']}] " + k["de"]
        ng = f" [[nguon:{k['nguon']}]]"
        de = de.replace("[[br]]", ng + "[[br]]", 1) if "[[br]]" in de else de + ng
        o = {"type": "problem", "label": n, "tier": k["tier"], "level": {"NB": 1, "TH": 2, "VD": 3}[k["muc"]],
             "dang_id": k["ma"], "statement": de, "solution": LG[n]}
        if k.get("san"):
            o["figure_given"] = True
            o["figure"] = {"tikz": H[k["hinh"]], "caption": HINH_SO[k["so"]], "pos": "ben", "width": "0.34"}
        elif k["hinh"]:
            o["solution"] = ghep_hinh(LG[n], H[k["hinh"]], {2: 5, 5: 7, 6: 99, 7: 9, 11: 7, 12: 8}[k["so"]], 17 if k["so"] == 7 else None)
        if k["so"] in (1, 3, 4):   # nới cột chữ để template cho hình to hơn (trần cao hình = cao cột chữ)
            o["statement"] += r"\rule[-%scm]{0pt}{0pt}" % {1: 1.9, 3: 3.3, 4: 2.8}[k["so"]]
            o["figure"]["width"] = {1: "0.42", 3: "0.34", 4: "0.46"}[k["so"]]
        if k["muc"] != "NB":
            o["draw"] = True
        return o

    def vd(v, so):
        lg = "[[br]]".join(r"\hspace*{1.4em}" + x.strip() for x in LGV[v["nhan"]].split("[[br]]"))
        return {"type": "noted", "variant": "example", "title": v["nhan"],
                "text": hai_cot(rf"\textbf{{{v['nhan']}.}} {v['de']} (Hình {so}) [[nguon:{v['nguon']}]]", H[v["hinh"]], f"Hình {so}", trai=0.60 if so == 6 else 0.52, cao="3.0cm" if so == 6 else "5.0cm")
                + rf"{{\sffamily\bfseries\color{{brand}}Lời giải}}[[br]]{lg}"}

    B = {k["so"]: bai(k) for k in BAI}
    V = [vd(v, i + 4) for i, v in enumerate(VIDU)]
    h = lambda t: {"type": "para", "variant": "heading", "text": t}  # noqa: E731
    the = [{"type": "noted", "variant": "theory", "title": t["title"], "text": sach(t["text"])} for t in a["the"]]
    the[0]["figure"] = {"tikz": H["lt1"], "caption": r"$\widehat{B} = \widehat{N}$, $\widehat{C} = \widehat{P}$ nên $\triangle ABC \backsim \triangle MNP$ (g.g)"}
    the[1]["figure"] = {"tikz": H["vd1"], "caption": r"$\triangle OHA \backsim \triangle OAM$ (g.g) $\Rightarrow OA^2 = OH \cdot OM$"}
    the[2]["figure"] = {"tikz": H["vd3"], "caption": r"$\triangle ADE \backsim \triangle ABC$ (c.g.c) $\Rightarrow \widehat{ADE} = \widehat{ABC}$"}
    gv = a["gv"]
    stages = [
        {"kind": "review", "number": 1, "title": "Khám phá", "teacher_note": gv["review"], "blocks": [
            {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": sach(a["ktbc"]), "tikz": H["ktbc"]},
            {"type": "noted", "variant": "note", "text": hai_cot(sach(a["nhac_lai"]), H["nhac"], r"$CO$ là trung tuyến, $CO = OA = OD$", 0.66, "3.6cm")}]},
        {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": gv["concept"],
         "blocks": the + [{"type": "noted", "variant": "trap", "text": sach(a["bay"])}]},
        {"kind": "practice1", "number": 3, "title": "Luyện tập 1", "teacher_note": gv["practice1"], "blocks": [
            {"type": "para", "text": sach(a["dich"])}, h("Nhận biết"), B[1], B[2], B[3], B[4]]},
        {"kind": "practice2", "number": 4, "title": "Luyện tập 2", "teacher_note": gv["practice2"], "blocks": [
            h("Thông hiểu"), V[0], B[5], B[6], h("Vận dụng"), V[1], V[2], B[7]]},
        {"kind": "reflection", "number": 5, "title": "Tổng kết",
         "teacher_note": gv["reflection"] + "[[br]]" + a["so_do"]["dap_an"], "blocks": [
             {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": a["so_do"]["root"],
              "branches": [{"label": x["label"], "children": [{"label": c} for c in x["children"]]} for x in a["so_do"]["branches"]]},
             {"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
             B[8], B[9], B[10], B[11], B[12]]},
    ]
    return {"slug": SLUG, "title": "Chứng minh đẳng thức tích và hai góc bằng nhau bằng tam giác đồng dạng",
            "eyebrow": "HÌNH HỌC — CHƯƠNG V · PHIẾU 4", "grade_label": "Lớp 9 • Hình học", "class_tier": "C",
            "khuon": "chung_minh", "chuong": "chuong-05-duong-tron-ban-2", "btvn_phieu_rieng": True, "luat_16_11": True,
            "luat_30_11": True, "don_trang": True, "ve_vao_vo": True, "hinh_to": True, "stages": stages}


if __name__ == "__main__":
    if "--ghi" in sys.argv:
        SEED.write_text(json.dumps(build(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", SEED)
    elif "--nhap" in sys.argv:   # bản nháp soi bố cục, KHÔNG phải bản giao: bỏ Bài 11 (cổng trùng đề chặn với Ví dụ 1)
        d = build()
        for st in d["stages"]:
            st["blocks"] = [x for x in st["blocks"] if x.get("label") != "Bài 11."]
        p = ROOT / f"storage/preview/dung-ch5-9c/p4/nhap/{SLUG}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi nháp", p)
    else:
        print("Hình và đẳng thức đúng:", ", ".join(hinh()))
