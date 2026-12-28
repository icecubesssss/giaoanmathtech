#!/usr/bin/env python3
"""Dựng Phiếu 3 chương V Hình 9C (tiếp tuyến: vuông góc, song song, chứng minh tiếp tuyến) — 16/12/2026.

Câu, thứ tự, mức theo PHIEU[2] của scripts/khung_ch5_9c_luat_30_11.py. Đề nguyên văn đã đối chiếu ảnh PDF.
Claude chốt đề + hình (toạ độ tính bằng lượng giác); chữ do Gemini viết: storage/gemini/xong/p3ch5-1612-*.json.

  .venv/bin/python scripts/gemini/viec_1612_p3_ch5_9c.py
  python3 scripts/gemini/tho.py --tien-to p3ch5-1612- --song-song 2
  .venv/bin/python scripts/dung_phieu_3_ch5_9c.py
"""
from __future__ import annotations

import json
from math import cos, hypot, radians, sin, tan
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
XONG = ROOT / "storage/gemini/xong"
SLUG = "phieu-3-tiep-tuyen-vuong-goc-song-song-chung-minh-tiep-tuyen"
OUT = ROOT / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2" / f"{SLUG}.json"
R = 1.4


# ── Hình ─────────────────────────────────────────────────────────────────────
def cuc(g, r=R):
    return (r * cos(radians(g)), r * sin(radians(g)))


def giua(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def vuong(dinh, p, q, d=0.17):
    """Ô góc vuông tại `dinh`, hai cạnh đi về p và q. Chặn luôn nếu góc không vuông."""
    u = [((t[0] - dinh[0]) / hypot(t[0] - dinh[0], t[1] - dinh[1]),
          (t[1] - dinh[1]) / hypot(t[0] - dinh[0], t[1] - dinh[1])) for t in (p, q)]
    assert abs(u[0][0] * u[1][0] + u[0][1] * u[1][1]) < 1e-9, ("góc không vuông", dinh)
    a = (dinh[0] + d * u[0][0], dinh[1] + d * u[0][1])
    c = (dinh[0] + d * u[1][0], dinh[1] + d * u[1][1])
    b = (a[0] + d * u[1][0], a[1] + d * u[1][1])
    return rf"\draw[ink, line width=0.55pt] ({a[0]:.3f},{a[1]:.3f}) -- ({b[0]:.3f},{b[1]:.3f}) -- ({c[0]:.3f},{c[1]:.3f});"


def vach(p, q, n=1):
    """n vạch bằng nhau ở giữa đoạn pq."""
    m, L = giua(p, q), hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / L, (q[1] - p[1]) / L)
    s = ""
    for k in range(n):
        t = (k - (n - 1) / 2) * 0.07
        x, y = m[0] + t * u[0], m[1] + t * u[1]
        s += (rf"\draw[ink, line width=0.6pt] ({x - 0.08 * -u[1]:.3f},{y - 0.08 * u[0]:.3f}) -- "
              rf"({x + 0.08 * -u[1]:.3f},{y + 0.08 * u[0]:.3f});")
    return s


def hinh(diem, net, nhan, them="", scale=1.0, truoc=""):
    s = r"\begin{tikzpicture}[line width=0.8pt, font=\small" + (f", scale={scale}" if scale != 1 else "") + "]"
    s += truoc
    for k, (x, y) in diem.items():
        s += rf"\coordinate ({k}) at ({x:.3f},{y:.3f});"
    s += net + them
    s += r"\foreach \p in {" + ",".join(diem) + r"}{\fill[ink] (\p) circle (1.2pt);}"
    for k, vt in nhan.items():
        s += rf"\node[{vt}] at ({k}) {{${k}$}};"
    return s + r"\end{tikzpicture}"


TRON = rf"\draw[ink] (0,0) circle ({R});"
NUA = rf"\draw[ink] ({R},0) arc[start angle=0, end angle=180, radius={R}];"
O = (0.0, 0.0)


def h_bai1():
    A, B, M, O1 = (-1.6, 0), (1.6, 0), (0, 1.6), (0, 0)
    return hinh(dict(A=A, B=B, M=M, O=O1), r"\draw[ink] (A)--(B)--(M)--cycle;\draw[brand] (M)--(O);",
                dict(A="left=1pt", B="right=1pt", M="above=1pt", O="below=2pt"),
                vach(M, A) + vach(M, B) + vach(A, O1, 2) + vach(O1, B, 2))


def h_bai2():
    A, B, C, D, I = (-1.6, 0), (1.6, 0), (0, 1.9), (0, 0.8), (0, 0)
    s = hinh(dict(A=A, B=B, C=C, D=D),
             r"\draw[ink] (A)--(B)--(C)--cycle;\draw[ink] (A)--(D)--(B);\draw[brand] (0,2.15)--(0,-0.4);",
             dict(A="left=1pt", B="right=1pt", C="right=3pt", D="above right=0pt"),
             vuong(I, B, C) + vach(A, I, 2) + vach(I, B, 2))
    return s


def h_bai3():
    r = 1.3
    A, H = (0, 0), (0, -r)
    B, C = (-0.55, -r), (1.75, -r)
    return hinh(dict(A=A, H=H, B=B, C=C), r"\draw[ink] (A)--(B)--(C)--cycle;\draw[ink] (A)--(H);",
                dict(A="above=1pt", B="below left=0pt", H="below=2pt", C="below right=0pt"), vuong(H, C, A),
                truoc=rf"\draw[ink] (0,0) circle ({r});")


def h_ngoai(S, A, B, D, H, trai=False, noi_d=True):
    """Hai tiếp tuyến từ S; A trên, B dưới (đổi được), đường kính BD. Ngoc Lâm, Phúc Đồng."""
    g = 60
    sg = -1 if trai else 1
    dy = -1 if trai else 1
    pS = (sg * R / cos(radians(g)), 0)
    pA = (sg * R * cos(radians(g)), dy * R * sin(radians(g)))
    pB = (pA[0], -pA[1])
    pD = (-pB[0], -pB[1])
    pH = (pA[0], 0)
    d = {"O": O, S: pS, A: pA, B: pB, D: pD, H: pH}
    tr, duoi = ("above", "below") if dy > 0 else ("below", "above")
    ph, tri = ("left", "right") if trai else ("right", "left")
    return hinh(d, TRON + rf"\draw[ink] ({S})--({A}) ({S})--({B}) ({A})--({B}) ({B})--({D}) (O)--({A});"
                rf"\draw[brand] ({S})--(O) ({A})--({D});",
                {"O": f"{duoi}=2pt" if not trai else "above=3pt", S: f"{ph}=1pt", A: f"{tr} {ph}=0pt", B: f"{duoi} {ph}=0pt",
                 D: f"{tr} {tri}=0pt", H: f"above {ph}=1pt"},
                vuong(pA, pS, O) + vuong(pB, pS, O))


def h_bai4():
    g = 105
    M, N, I = (-R, 0), (R, 0), cuc(g)
    K = (-R, R * tan(radians((180 - g) / 2)))
    H = giua(M, I)
    return hinh(dict(O=O, M=M, N=N, I=I, K=K, H=H),
                TRON + r"\draw[ink] (M)--(N) (M)--(K)--(I) (M)--(I) (O)--(I);\draw[brand] (K)--(O) (N)--(I);",
                dict(O="below=2pt", M="left=1pt", N="right=1pt", I="above=1pt", K="above left=0pt", H="below=5pt"),
                vuong(M, K, N) + vuong(I, K, O) + vuong(H, I, O, 0.13))


def h_vd2():
    g = 55  # D nằm bên phải; A trên, B dưới đối xứng qua OD
    A, B = cuc(g), cuc(-g)
    I, D = (A[0], 0), (R / cos(radians(g)), 0)
    return hinh(dict(O=O, A=A, B=B, I=I, D=D),
                TRON + r"\draw[ink] (A)--(B) (O)--(A) (O)--(B) (O)--(D) (D)--(A);\draw[brand] (D)--(B);",
                dict(O="left=1pt", A="above=2pt", B="below=2pt", I="above right=0pt", D="right=1pt"),
                vuong(A, D, O) + vach(A, I, 2) + vach(I, B, 2))


def nua(g):
    A, B, M = (-R, 0), (R, 0), cuc(g)
    return A, B, M, (-R, R * tan(radians((180 - g) / 2))), (R, R * tan(radians(g / 2)))


def h_vd3():
    A, B, M, C, D = nua(108)
    assert abs((D[0] - 0) * (M[1] - A[1]) - D[1] * (M[0] - A[0])) < 1e-9  # OD ∥ AM
    return hinh(dict(O=O, A=A, B=B, M=M, C=C, D=D),
                NUA + r"\draw[ink] (A)--(B) (A)--(C)--(D) (O)--(M);\draw[ink] (A)--(M);\draw[ink] (O)--(D);\draw[brand] (D)--(B);",
                dict(O="below=2pt", A="below left=0pt", B="below right=0pt", M="above=2pt", C="above left=0pt", D="above right=0pt"),
                vuong(A, C, O) + vuong(M, C, O))


def h_bai6():
    g = 58
    A, B, C, D = (-R, 0), (R, 0), cuc(g), cuc(-g)
    H, F, M = (C[0], 0), (R / cos(radians(g)), 0), (-R, R * tan(radians((180 - g) / 2)))
    return hinh(dict(O=O, A=A, B=B, C=C, D=D, H=H, F=F, M=M),
                TRON + r"\draw[ink] (A)--(F) (A)--(C)--(B) (C)--(D) (A)--(M)--(F) (O)--(C) (O)--(D);\draw[brand] (D)--(F);",
                dict(O="below left=0pt", A="below left=0pt", B="below right=0pt", C="above right=0pt", D="below right=0pt",
                     H="below left=0pt", F="right=1pt", M="above=1pt"),
                vuong(C, F, O) + vuong(H, C, F, 0.14) + vuong(A, M, O))


def h_bai8():
    A, B, C, M, _ = nua(105)
    return hinh(dict(O=O, A=A, B=B, M=M, C=C),
                NUA + r"\draw[ink] (A)--(B) (A)--(-1.4,1.75) (O)--(M) (O)--(C);\draw[ink] (M)--(0.45,1.569);\node[left] at (-1.4,1.7) {$x$};",
                dict(O="below=2pt", A="below left=0pt", B="below right=0pt", M="left=1pt", C="above=2pt"),
                vuong(A, M, O) + vuong(C, M, O))


def h_bai9():
    A, B, M, C, D = nua(112)
    Q = giua(M, B)
    return hinh(dict(O=O, A=A, B=B, M=M, C=C, D=D),
                TRON + r"\draw[ink] (A)--(B) (A)--(C)--(D)--(B) (A)--(M) (O)--(M);\draw[brand] (M)--(B) (O)--(C) (O)--(D);",
                dict(O="below=2pt", A="below left=0pt", B="below right=0pt", M="above=2pt", C="above left=0pt", D="above right=0pt"),
                vuong(A, C, O) + vuong(B, O, D) + vuong(M, C, O) + vuong(Q, B, D, 0.14))


def h_bai10():
    A, B, C, M, K = nua(112)
    H = giua(B, C)
    return hinh(dict(O=O, A=A, B=B, C=C, M=M, K=K, H=H),
                TRON + r"\draw[ink] (A)--(B) (A)--(-1.4,1.55) (M)--(K) (O)--(C)--(B) (O)--(K);\draw[brand] (K)--(B);\node[left] at (-1.4,1.5) {$x$};",
                dict(O="below=2pt", A="below left=0pt", B="below right=0pt", C="above=2pt", M="left=1pt", K="above right=0pt", H="above=3pt"),
                vuong(A, M, O) + vuong(C, K, O) + vuong(H, B, K, 0.14))


def h_hai_tt(trung_truc=False):
    """Thẻ lý thuyết, mở đầu: hai tiếp tuyến từ A, tiếp điểm B, C."""
    g = 60
    B, C, A = cuc(g), cuc(-g), (R / cos(radians(g)), 0)
    H = (B[0], 0)
    d = dict(O=O, A=A, B=B, C=C)
    nh = dict(O="left=1pt", A="right=1pt", B="above=2pt", C="below=2pt")
    net = TRON + r"\draw[ink] (A)--(B)--(O)--(C)--cycle;"
    if trung_truc:
        d["H"] = H
        nh["H"] = "above right=1pt"
        net += r"\draw[brand] (O)--(A);\draw[ink] (B)--(C);"
        return hinh(d, net, nh, vuong(H, A, C, 0.14) + vach(A, B) + vach(A, C) + vach(O, B, 2) + vach(O, C, 2))
    return hinh(d, net + r"\draw[ink, dashed] (O)--(A);", nh, vuong(B, A, O) + vuong(C, A, O) + vach(A, B) + vach(A, C))


def h_song_song():
    """Hai cách chứng minh song song trên một tam giác BCD: O trung điểm BD, H trung điểm BC."""
    B, C, D = (0, 0), (0, 2.0), (-2.2, 2.0)
    Om, H = giua(B, D), giua(B, C)
    return hinh(dict(B=B, C=C, D=D, O=Om, H=H), r"\draw[ink] (B)--(C) (D)--(B);\draw[ink, dashed] (C)--(O);\draw[brand] (C)--(D) (O)--(H);",
                dict(B="below=1pt", C="above right=0pt", D="above left=0pt", O="below left=0pt", H="right=1pt"),
                vuong(C, B, D) + vuong(H, B, Om) + vach(B, H, 2) + vach(H, C, 2) + vach(D, Om) + vach(Om, B))


def h_cm_tt():
    g = 60
    A, B, D = cuc(g), cuc(-g), (R / cos(radians(g)), 0)
    return hinh(dict(O=O, A=A, B=B, D=D), TRON + r"\draw[ink] (O)--(A)--(D) (O)--(B) (O)--(D);\draw[brand] (D)--(B);",
                dict(O="left=1pt", A="above=2pt", B="below=2pt", D="right=1pt"), vuong(A, D, O))


# ── Đề ───────────────────────────────────────────────────────────────────────
VIDU = [
    dict(nhan="Ví dụ 1", muc="TH", hinh=h_ngoai("S", "A", "B", "D", "H"),
         de=r"Cho đường tròn tâm $O$ và điểm $S$ nằm ngoài đường tròn, vẽ hai tiếp tuyến $SA$, $SB$ ($A$, $B$ là hai tiếp điểm). $AB$ cắt $SO$ tại $H$, vẽ đường kính $BD$. Chứng minh $SO$ vuông góc với $AB$ tại $H$ và $AD \parallel SO$.",
         nguon="Đề học kì I THCS Ngọc Lâm 2025--2026, Bài IV.2, ý b",
         mach=r"SA = SB (tính chất hai tiếp tuyến cắt nhau), OA = OB (bán kính) nên S và O cùng thuộc đường trung trực của AB, tức SO là đường trung trực của AB, nên SO ⊥ AB tại H và H là trung điểm của AB. △ABD có H là trung điểm của AB (chứng minh trên), O là trung điểm của BD (BD là đường kính) nên HO là đường trung bình, nên HO ∥ AD. Vậy SO ⊥ AB tại H và AD ∥ SO."),
    dict(nhan="Ví dụ 2", muc="VD", hinh=h_vd2(),
         de=r"Cho đường tròn $(O; R)$. Dây $AB$ bất kì ($AB < 2R$). Gọi $I$ là trung điểm của $AB$. Tia $OI$ cắt tiếp tuyến tại $A$ của đường tròn $(O)$ ở $D$. Chứng minh $DB$ là tiếp tuyến của đường tròn $(O)$.",
         nguon="Đề học kì I THCS Chu Văn An (Tây Hồ) 2024--2025, Bài IV.2, ý b",
         mach=r"OA = OB (bán kính) nên △OAB cân tại O; OI là đường trung tuyến (I là trung điểm AB) nên OI đồng thời là đường trung trực của AB. D thuộc OI nên DA = DB. Xét △OAD và △OBD: OA = OB, DA = DB, OD chung nên bằng nhau (c.c.c), nên góc OBD = góc OAD. DA là tiếp tuyến của (O) tại A nên góc OAD = 90°, nên góc OBD = 90°, tức DB ⊥ OB tại B. Mà B thuộc (O). Vậy DB là tiếp tuyến của (O)."),
    dict(nhan="Ví dụ 3", muc="VD", hinh=h_vd3(),
         de=r"Cho nửa đường tròn tâm $O$, bán kính $R$, đường kính $AB$. Trên nửa đường tròn lấy điểm $M$ ($M$ khác $A$ và $B$). Các tiếp tuyến của đường tròn $(O)$ tại điểm $A$ và tại điểm $M$ cắt nhau tại điểm $C$. Qua điểm $O$ kẻ đường thẳng song song với $AM$. Đường thẳng này cắt đường thẳng $CM$ tại $D$. Chứng minh $BD$ là tiếp tuyến của $(O)$.",
         nguon="Đề cuối kì I THCS Tân Triều 2025--2026, Câu 4.2, ý b",
         mach=r"OA = OM (bán kính) nên △OAM cân tại O nên góc OAM = góc OMA. OD ∥ AM nên góc BOD = góc OAM (hai góc đồng vị) và góc MOD = góc OMA (hai góc so le trong). Nên góc BOD = góc MOD. Xét △OMD và △OBD: OM = OB, góc MOD = góc BOD, OD chung nên bằng nhau (c.g.c), nên góc OBD = góc OMD. CM là tiếp tuyến của (O) tại M, D thuộc CM nên góc OMD = 90°, nên góc OBD = 90°, tức BD ⊥ OB tại B. Mà B thuộc (O). Vậy BD là tiếp tuyến của (O)."),
]
BAI = [
    dict(so=1, muc="NB", tier="onclass", dang="NB1", hinh=h_bai1(), cap="Hình 1", ben=0.34,
         de=r"[NB] Cho đoạn thẳng $AB$ có trung điểm $O$. Giả sử $M$ là một điểm khác $O$ sao cho $MA = MB$ (Hình~1). Đường thẳng $MO$ có là đường trung trực của đoạn thẳng $AB$ hay không? Vì sao?",
         nguon="SGK Cánh Diều 7 tập 2, tr. 101, Hoạt động 3b",
         mach="MA = MB (giả thiết) nên M thuộc đường trung trực của AB. O là trung điểm AB nên OA = OB, O cũng thuộc đường trung trực của AB. M khác O. Vậy đường thẳng MO là đường trung trực của đoạn thẳng AB."),
    dict(so=2, muc="NB", tier="onclass", dang="NB2", hinh=h_bai2(), cap="Hình 2", ben=0.34,
         de=r"[NB] Trong Hình 2, đường thẳng $CD$ là đường trung trực của đoạn thẳng $AB$. Chứng minh $\widehat{CAD} = \widehat{CBD}$.",
         nguon="SGK Cánh Diều 7 tập 2, tr. 103, Bài 1",
         mach="C và D thuộc đường trung trực của AB nên CA = CB, DA = DB. Xét △CAD và △CBD: CA = CB, DA = DB, CD chung nên bằng nhau (c.c.c). Vậy góc CAD = góc CBD (hai góc tương ứng)."),
    dict(so=3, muc="NB", tier="onclass", dang="NB3", hinh=h_bai3(), cap="Hình 3", ben=0.34,
         de=r"[NB] Cho tam giác $ABC$ có đường cao $AH$ (Hình~3). Tìm tiếp tuyến của đường tròn $(A; AH)$ tại $H$.",
         nguon="SGK Chân trời sáng tạo 9 tập 1, Bài 2, Thực hành 2",
         mach="AH là đường cao của △ABC nên BC ⊥ AH tại H. Mà H thuộc đường tròn (A; AH). Vậy BC là tiếp tuyến của đường tròn (A; AH) tại H."),
    dict(so=4, muc="TH", tier="onclass", dang="TH1", hinh=h_bai4(),
         de=r"[TH] Cho đường tròn $(O)$, đường kính $MN$. Trên đường tròn $(O)$ lấy điểm $I$. Hai tiếp tuyến của đường tròn $(O)$ tại $M$ và $I$ cắt nhau ở $K$. Chứng minh $KO$ là đường trung trực của đoạn thẳng $MI$. Từ đó suy ra $KO \parallel NI$.",
         nguon=r"Đề cuối kì I THCS\&THPT M.V. Lômônôxốp 2024--2025 (Đề 2), Bài IV.2, ý b",
         mach="KM = KI (tính chất hai tiếp tuyến cắt nhau), OM = OI (bán kính) nên KO là đường trung trực của MI. Gọi H là giao điểm của KO và MI, khi đó H là trung điểm của MI. △MNI có H là trung điểm của MI, O là trung điểm của MN (MN là đường kính) nên OH là đường trung bình, nên OH ∥ NI. Vậy KO là đường trung trực của MI và KO ∥ NI."),
    dict(so=5, muc="TH", tier="onclass", dang="TH2", hinh=h_ngoai("A", "C", "B", "D", "H", trai=True),
         de=r"[TH] Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn $(O)$. Từ $A$ vẽ hai tiếp tuyến $AB$ và $AC$ của đường tròn $(O)$ ($B$, $C$ là hai tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$. Từ $B$ vẽ đường kính $BD$ của $(O)$. Chứng minh rằng $OA \perp BC$ tại $H$ và $OA \parallel CD$.",
         nguon="Đề cuối kì I THCS Phúc Đồng 2025--2026, Bài IV.2, ý b",
         mach="BẮT BUỘC dùng cách cùng vuông góc (không dùng đường trung bình): AB = AC (tính chất hai tiếp tuyến cắt nhau), OB = OC (bán kính) nên OA là đường trung trực của BC, nên OA ⊥ BC tại H. △BCD có CO là đường trung tuyến (O là trung điểm của BD) và CO = BD/2 (bán kính bằng nửa đường kính) nên △BCD vuông tại C, nên CD ⊥ BC. OA ⊥ BC và CD ⊥ BC nên OA ∥ CD. Vậy OA ⊥ BC tại H và OA ∥ CD."),
    dict(so=6, muc="VD", tier="onclass", dang="VD1", hinh=h_bai6(),
         de=r"[VD] Cho đường tròn $(O; R)$, đường kính $AB$. Lấy điểm $C$ thuộc $(O; R)$ sao cho $AC > BC$. Kẻ đường cao $CH$ của $\triangle ABC$ ($H \in AB$), kéo dài $CH$ cắt $(O; R)$ tại điểm $D$ ($D \ne C$). Tiếp tuyến tại điểm $A$ và tiếp tuyến tại điểm $C$ của đường tròn $(O; R)$ cắt nhau tại điểm $M$. Hai đường thẳng $MC$ và $AB$ cắt nhau tại $F$. Chứng minh $DF$ là tiếp tuyến của $(O; R)$.",
         nguon="Đề cuối kì I THCS Ái Mộ 2025--2026, Bài 4.2, ý b",
         mach="OC = OD (bán kính) nên △OCD cân tại O. CH ⊥ AB tại H, C, H, D thẳng hàng nên OH ⊥ CD: OH là đường cao đồng thời là đường trung tuyến nên AB (đường thẳng OH) là đường trung trực của CD. F thuộc AB nên FC = FD. Xét △OCF và △ODF: OC = OD, FC = FD, OF chung nên bằng nhau (c.c.c), nên góc ODF = góc OCF. MC là tiếp tuyến của (O) tại C, F thuộc MC nên góc OCF = 90°, nên góc ODF = 90°, tức DF ⊥ OD tại D. Mà D thuộc (O; R). Vậy DF là tiếp tuyến của (O; R)."),
    dict(so=7, muc="NB", tier="btvn", dang="NB4",
         de=r"[NB] Phát biểu phần còn thiếu của kết luận trong định lí sau: Nếu hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì …",
         options=["chúng vuông góc với nhau", "chúng cắt nhau", "chúng song song với nhau", "chúng trùng nhau"], dap="C",
         nguon="SGK Chân trời sáng tạo 7 tập 1, tr. 84, Bài 2b",
         mach="Một dòng nêu định lí: hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì chúng song song với nhau. Vậy chọn C."),
    dict(so=8, muc="NB", tier="btvn", dang="NB5", hinh=h_bai8(), cap="Hình 7", ben=0.38,
         de=r"[NB] Cho nửa đường tròn $(O)$ đường kính $AB$. Về cùng phía với nửa đường tròn, vẽ tia $Ax$ vuông góc với $AB$. Gọi $M$ là một điểm bất kì thuộc tia $Ax$. Qua $M$ kẻ tiếp tuyến $MC$ ($C$ là tiếp điểm) với nửa đường tròn $(O)$ (Hình~7). Khẳng định sau đúng hay sai?",
         dung_sai=[r"$\widehat{AOM} = \widehat{COM}$"], dap="Đúng",
         nguon="Trương Ngọc Vỹ, Hình học 9 -- Chương 5: Đường tròn, Bài 16, Câu 31, ý a (tr. 239 PDF)",
         mach="MA ⊥ OA tại A, A thuộc (O) nên MA là tiếp tuyến của (O) tại A. MA, MC là hai tiếp tuyến của (O) cắt nhau tại M nên OM là tia phân giác của góc AOC, nên góc AOM = góc COM. Vậy khẳng định \\textbf{Đúng}."),
    dict(so=9, muc="TH", tier="btvn", dang="TH3", hinh=h_bai9(),
         de=r"[TH] Cho đường tròn tâm $O$ đường kính $AB = 2R$ và một điểm $M$ tuỳ ý trên đường tròn ($M$ khác $A$, $B$). Các tiếp tuyến của $(O)$ tại $A$ và $M$ cắt nhau tại $C$. Tiếp tuyến của đường tròn $(O)$ tại $B$ cắt tia $CM$ tại $D$. Chứng minh rằng $MB \perp OD$ và $MB \parallel OC$.",
         nguon="Đề học kì I THCS Ngô Sĩ Liên 2024--2025, Bài 7, ý b",
         mach="DM = DB (tính chất hai tiếp tuyến cắt nhau), OM = OB (bán kính) nên OD là đường trung trực của MB, nên MB ⊥ OD. CA = CM (tính chất hai tiếp tuyến cắt nhau), OA = OM (bán kính) nên OC là đường trung trực của AM, nên OC ⊥ AM. △AMB có MO là đường trung tuyến (O là trung điểm của AB) và MO = AB/2 (bán kính bằng nửa đường kính) nên △AMB vuông tại M, nên MB ⊥ AM. OC ⊥ AM và MB ⊥ AM nên MB ∥ OC. Vậy MB ⊥ OD và MB ∥ OC."),
    dict(so=10, muc="VD", tier="btvn", dang="VD2", hinh=h_bai10(),
         de=r"[VD] Cho đường tròn $(O)$, đường kính $AB$. Kẻ tiếp tuyến $Ax$ với đường tròn $(O)$. Lấy điểm $C$ thuộc đường tròn $(O)$ ($AC < CB$). Kẻ tiếp tuyến tại $C$ của đường tròn $(O)$ cắt $Ax$ tại điểm $M$. Qua điểm $O$ kẻ đường thẳng vuông góc với $BC$ tại $H$, cắt đường thẳng $MC$ tại $K$. Chứng minh $KB$ là tiếp tuyến của đường tròn $(O)$.",
         nguon="Đề cuối kì I THCS Lý Sơn 2025--2026 (mã 901), Bài IV.2, ý b",
         mach="OB = OC (bán kính) nên △OBC cân tại O. OH ⊥ BC tại H: OH là đường cao đồng thời là đường trung tuyến nên OH là đường trung trực của BC. K thuộc OH nên KB = KC. Xét △OBK và △OCK: OB = OC, KB = KC, OK chung nên bằng nhau (c.c.c), nên góc OBK = góc OCK. MC là tiếp tuyến của (O) tại C, K thuộc MC nên góc OCK = 90°, nên góc OBK = 90°, tức KB ⊥ OB tại B. Mà B thuộc (O). Vậy KB là tiếp tuyến của (O)."),
]
MUC = {"NB": 1, "TH": 2, "VD": 3}
CAO_VD = {"Ví dụ 1": 3.1, "Ví dụ 2": 3.0, "Ví dụ 3": 3.3}


def tai(ten):
    return json.loads((XONG / f"p3ch5-1612-{ten}.json").read_text())["ket_qua"]


def main() -> None:
    a, b = tai("a"), tai("b")
    sol = {x["label"].rstrip("."): x["solution"].strip() for x in b["bai"]}
    vd = {x["label"]: x for x in a["vi_du"]}
    # Việc sửa (nếu có) đè bản đầu: p3ch5-1612-suaN.json, cùng khuôn {"bai":[…],"vi_du":[…]}
    for f in sorted(XONG.glob("p3ch5-1612-sua*.json")):
        kq = json.loads(f.read_text())["ket_qua"]
        sol.update({x["label"].rstrip("."): x["solution"].strip() for x in kq.get("bai", [])})
        for x in kq.get("vi_du", []):
            vd[x["label"]] = x
        a.update({k: v for k, v in kq.items() if k in ("the", "mo_man", "nhac_lai", "gv", "bay")})

    # Chỉnh chữ nhỏ sau khi soát: khoét câu kết luận, bỏ gạch đầu dòng mở bằng "Nên"
    def thay(kho, khoa, cu, moi):
        assert kho[khoa].count(cu) == 1, cu
        kho[khoa] = kho[khoa].replace(cu, moi)
    thay(vd["Ví dụ 1"], "solution", r"và $AD \parallel SO$.", r"và $[[fill:AD \parallel SO]]$.")
    thay(vd["Ví dụ 2"], "solution", "Vậy $DB$ là tiếp tuyến của", "Vậy $DB$ là [[fill:tiếp tuyến]] của")
    thay(vd["Ví dụ 3"], "solution", "Vậy $BD$ là tiếp tuyến của", "Vậy $BD$ là [[fill:tiếp tuyến]] của")
    thay(vd["Ví dụ 1"], "solution", r"HO [[fill:\parallel]] AD", r"HO \parallel [[fill:AD]]")
    thay(vd["Ví dụ 2"], "solution", r"DB [[fill:\perp]] OB", r"DB \perp [[fill:OB]]")
    thay(vd["Ví dụ 3"], "solution", r"BD [[fill:\perp]] OB", r"BD \perp [[fill:OB]]")
    thay(a["the"][1], "text", r"Nên $OA$ là đường", r"Khi đó $OA$ là đường")
    thay(a["the"][1], "text", r"Nên $OA \perp BC$", r"Vì vậy $OA \perp BC$")
    thay(a["the"][2], "text", r"$CD \perp BC$ nên $OH", r"$CD \perp BC$, khi đó $OH")

    def bai(k):
        p = {"type": "problem", "label": f"Bài {k['so']}.", "level": MUC[k["muc"]], "tier": k["tier"], "dang_id": k["dang"],
             "statement": f"{k['de']} [[nguon:{k['nguon']}]]", "solution": sol[f"Bài {k['so']}"]}
        for t in ("options", "dung_sai"):
            if t in k:
                p[t] = k[t]
        if "dap" in k:
            p["answer"] = k["dap"]
        if k["muc"] == "NB":
            if "hinh" in k:
                p["figure"] = {"tikz": k["hinh"], "caption": k["cap"], "pos": "ben", "width": str(k["ben"])}
        else:  # HS tự vẽ vào vở: hình nằm trong lời giải để Phiếu HS và Slide không in hình giải sẵn
            p["draw"] = True
            p["solution"] = (r"\par{}{\centering\color{ink}\adjustbox{max width=0.5\linewidth,max totalheight=4.2cm}{"
                             + k["hinh"] + r"}\par}\vspace{3pt}\noindent{}" + p["solution"])
        return p

    def vidu(k, so_hinh):
        x = vd[k["nhan"]]
        dau = r"{\sffamily\bfseries\color{brand}%s}[[br]]"
        return {"type": "noted", "variant": "example", "text":
                r"\noindent\begin{minipage}[t]{0.60\linewidth}\vspace{0pt}\textbf{" + k["nhan"] + ".} " + k["de"]
                + f" (Hình~{so_hinh}) [[nguon:{k['nguon']}]]" + r"\end{minipage}\hfill\begin{minipage}[t]{0.37\linewidth}\vspace{0pt}\centering"
                + r"\adjustbox{width=0.96\linewidth,max totalheight=%.1fcm}{" % CAO_VD[k["nhan"]] + k["hinh"]
                + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}Hình " + str(so_hinh) + r"}\end{minipage}\par\smallskip "
                + dau % "Phân tích" + x["phan_tich"].strip() + "[[br]]" + dau % "Lời giải" + x["solution"].strip()}

    the_hinh = [(h_hai_tt(), "Hai tiếp tuyến cắt nhau tại $A$"), (h_hai_tt(True), "$OA$ là đường trung trực của $BC$"),
                (h_song_song(), "$OH \\parallel CD$"), (h_cm_tt(), "Chứng minh $DB$ là tiếp tuyến")]
    assert len(a["the"]) == 4
    the = [{"type": "noted", "variant": "theory", "title": t["title"], "text": t["text"],
            "figure": {"tikz": h, "caption": c}} for t, (h, c) in zip(a["the"], the_hinh)]
    the.append({"type": "noted", "variant": "trap", "title": "Lỗi hay mất điểm", "text": a["bay"]})
    td = lambda t: {"type": "para", "variant": "heading", "text": t}
    P, gv = {k["so"]: bai(k) for k in BAI}, a["gv"]
    L = {
        "slug": SLUG, "title": "Tiếp tuyến: vuông góc, song song, chứng minh tiếp tuyến",
        "eyebrow": "HÌNH HỌC — CHƯƠNG V · PHIẾU 3", "grade_label": "Lớp 9 • Hình học", "class_tier": "C",
        "chuong": "chuong-05-duong-tron-ban-2", "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True,
        "ve_vao_vo": True, "hinh_to": True, "don_trang": True,
        "khuon": "chung_minh",
        "stages": [
            {"kind": "review", "number": 1, "title": "Khám phá", "teacher_note": gv["review"], "blocks": [
                {"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": a["mo_man"], "tikz": h_hai_tt()},
                {"type": "noted", "variant": "note", "text": a["nhac_lai"]}]},
            {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": gv["concept"], "blocks": the},
            {"kind": "practice1", "number": 3, "title": "Luyện tập 1", "teacher_note": gv["practice1"], "blocks": [
                {"type": "para", "text": r"\textbf{Đích của buổi học:} làm được Bài 6 (chứng minh tiếp tuyến của đường tròn)."},
                td("Nhận biết"), P[1], P[2], P[3]]},
            {"kind": "practice2", "number": 4, "title": "Luyện tập 2", "teacher_note": gv["practice2"], "blocks": [
                td("Thông hiểu"), vidu(VIDU[0], 4), P[4], P[5], td("Vận dụng"), vidu(VIDU[1], 5), vidu(VIDU[2], 6), P[6]]},
            {"kind": "reflection", "number": 5, "title": "Tổng kết", "teacher_note": gv["reflection"], "solution": a["so_do"]["dap_an"], "blocks": [
                {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": a["so_do"]["root"],
                 "branches": [{"label": n["label"], "children": [{"label": c} for c in n["children"]]} for n in a["so_do"]["branches"]]},
                {"type": "para", "text": r"\textbf{Bài tập về nhà} --- làm vào vở, buổi sau nộp."},
                P[7], P[8], P[9], P[10]]},
        ]}
    OUT.write_text(json.dumps(L, ensure_ascii=False, indent=2) + "\n")
    print("Đã ghi", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
