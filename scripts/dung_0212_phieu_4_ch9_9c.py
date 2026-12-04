#!/usr/bin/env python3
"""Phiếu 4 ch.IX 9C dựng MỚI theo khung Thầy chốt 02/12/2026 (storage/preview/ch9-khung-0212/KHUNG.md):
vuông góc (C9-03, IX-15) + đoạn bằng nhau / trung điểm / tam giác cân (C9-05, IX-16) + song song (C9-11, IX-14).
Chữ: Gemini việc dung-0212-p4-ch9-9c (scripts/gemini/viec_0212_p4_ch9_9c.py). Hình: tính toạ độ ở đây, kèm phép kiểm.
  python3 scripts/dung_0212_phieu_4_ch9_9c.py          # in tóm tắt
  python3 scripts/dung_0212_phieu_4_ch9_9c.py --ghi    # ghi seed
Seed là nguồn sự thật sau khi ghi; sửa tay seed thì KHÔNG chạy lại script này.
"""
import json, math, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DIR = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
OUT = DIR / "phieu-4-vuong-goc-doan-bang-nhau.json"
GEM2 = REPO / "storage/gemini/xong/sua-0212b-p4-ch9-9c.json"
GEM3 = REPO / "storage/gemini/xong/sua-0212c-p4-ch9-9c.json"   # 02/12: +1 NB, ghi chú GV theo số mới
GEM = REPO / "storage/gemini/xong/dung-0212-p4-ch9-9c.json"
HEAD = "\\begin{tikzpicture}[line width=0.8pt, font=\\small]\n"
END = "\\end{tikzpicture}"


# ---------------- hình học ----------------
def f(p): return f"({p[0]:.4f},{p[1]:.4f})"
def tren(R, d, O=(0, 0)): t = math.radians(d); return (O[0] + R * math.cos(t), O[1] + R * math.sin(t))
def mid(A, B): return ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
def vec(A, B): return (B[0] - A[0], B[1] - A[1])
def dot(u, v): return u[0] * v[0] + u[1] * v[1]
def cross(u, v): return u[0] * v[1] - u[1] * v[0]


def chan(P, A, B):
    ax, ay = vec(A, B); t = ((P[0] - A[0]) * ax + (P[1] - A[1]) * ay) / (ax * ax + ay * ay)
    return (A[0] + t * ax, A[1] + t * ay)


def giao_dt(A, B, C, D):
    a1, b1 = B[1] - A[1], A[0] - B[0]; c1 = a1 * A[0] + b1 * A[1]
    a2, b2 = D[1] - C[1], C[0] - D[0]; c2 = a2 * C[0] + b2 * C[1]; det = a1 * b2 - a2 * b1
    return ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)


def giao_tron(P, Q, O, R):
    dx, dy = vec(P, Q); px, py = P[0] - O[0], P[1] - O[1]; t = -2 * (px * dx + py * dy) / (dx * dx + dy * dy)
    return (P[0] + t * dx, P[1] + t * dy)


def giua(P, A, B):
    return abs(cross(vec(A, P), vec(A, B))) < 1e-9 and 0 < dot(vec(A, P), vec(A, B)) < dot(vec(A, B), vec(A, B))


def gv(V, U, W, d=0.16):
    def don(P):
        l = math.dist(P, V); return ((P[0] - V[0]) / l * d, (P[1] - V[1]) / l * d)
    u, w = don(U), don(W)
    a = (V[0] + u[0], V[1] + u[1]); b = (a[0] + w[0], a[1] + w[1]); c = (V[0] + w[0], V[1] + w[1])
    return f"  \\draw[ink, line width=0.6pt] {f(a)} -- {f(b)} -- {f(c)};\n"


def nhan(P, ten, huong, k=0.28):
    l = math.hypot(*huong) or 1
    return f"  \\node[inner sep=0pt] at {f((P[0] + huong[0] / l * k, P[1] + huong[1] / l * k))} {{${ten}$}};\n"


def trong(P, ten, ke, k=0.28):
    """Đặt nhãn vào khe góc lớn nhất giữa các tia từ P tới các điểm kề (nét vẽ đi qua P)."""
    a = sorted(math.atan2(Q[1] - P[1], Q[0] - P[0]) for Q in ke)
    gaps = [((a[(i + 1) % len(a)] - a[i]) % (2 * math.pi), a[i]) for i in range(len(a))]
    g, a0 = max(gaps); m = a0 + g / 2
    return nhan(P, ten, (math.cos(m), math.sin(m)), k)


def cham(*ps): return "".join(f"  \\fill[ink] {f(p)} circle (1.3pt);\n" for p in ps)
def seg(*pairs): return "".join(f"  \\draw[ink] {f(a)} -- {f(b)};\n" for a, b in pairs)
def tg(A, B, C): return f"  \\draw[ink] {f(A)} -- {f(B)} -- {f(C)} -- cycle;\n"
def ra(P, G): return vec(G, P)   # hướng nhãn: từ trọng tâm ra ngoài


def gocdo(V, P, Q):
    a = math.atan2(P[1] - V[1], P[0] - V[0]); b = math.atan2(Q[1] - V[1], Q[0] - V[0])
    d = abs(math.degrees(a - b)) % 360; return min(d, 360 - d)


def cung(V, P, Q, r=0.32, mau="brand"):
    a = math.degrees(math.atan2(P[1] - V[1], P[0] - V[0])); b = math.degrees(math.atan2(Q[1] - V[1], Q[0] - V[0]))
    if (b - a) % 360 > 180: a, b = b, a
    if b < a: b += 360
    s = (V[0] + r * math.cos(math.radians(a)), V[1] + r * math.sin(math.radians(a)))
    return f"  \\draw[{mau}] {f(s)} arc ({a:.4f}:{b:.4f}:{r});\n"


HINH = {}

# KTBC: tam giác ABC nhọn, đường cao BE, CF, đường tròn đường kính BC
B, C, A = (0, 0), (3.6, 0), (1.1, 2.8)
O = mid(B, C); E = chan(B, A, C); F = chan(C, A, B); H = giao_dt(B, E, C, F)
assert giua(E, A, C) and giua(F, A, B) and abs(math.dist(O, E) - 1.8) < 1e-9
G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
t = HEAD + f"  \\draw[brand, dashed] {f(O)} circle (1.8);\n" + tg(A, B, C) + seg((B, E), (C, F))
t += gv(E, B, C) + gv(F, C, B) + cham(A, B, C, E, F, H)
t += nhan(A, "A", (0, 1)) + nhan(B, "B", (-1, -0.3)) + nhan(C, "C", (1, -0.3)) + nhan(E, "E", (1, 0.4)) + nhan(F, "F", (-1, 0.3)) + nhan(H, "H", (0, -1), 0.26)
HINH["ktbc"] = t + END

# LT1: trực tâm
B, C, A = (0, 0), (2.6, 0), (1.0, 2.0)
D = chan(B, A, C); E = chan(C, A, B); K = chan(A, B, C); H = giao_dt(B, D, C, E)
assert abs(cross(vec(A, H), vec(A, K))) < 1e-9
t = HEAD + tg(A, B, C) + seg((B, D), (C, E)) + f"  \\draw[brand, line width=0.95pt] {f(A)} -- {f(K)};\n"
t += gv(D, B, C) + gv(E, C, B) + gv(K, A, C) + cham(A, B, C, D, E, K, H)
t += nhan(A, "A", (0, 1)) + nhan(B, "B", (-1, -0.3)) + nhan(C, "C", (1, -0.3)) + nhan(D, "D", (1, 0.4)) + nhan(E, "E", (-1, 0.3)) + nhan(K, "K", (0, -1)) + trong(H, "H", [A, K, B, D, C, E], 0.32)
HINH["lt1"] = t + END

# LT2: tam giác cân
B, C, A = (0, 0), (2.3, 0), (1.15, 1.9)
t = HEAD + tg(A, B, C) + cung(B, C, A, 0.38) + cung(C, A, B, 0.38)
for P, Q in [(A, B), (A, C)]:
    M = mid(P, Q); u = vec(P, Q); l = math.hypot(*u); n = (-u[1] / l * 0.1, u[0] / l * 0.1)
    t += f"  \\draw[brand] {f((M[0] - n[0], M[1] - n[1]))} -- {f((M[0] + n[0], M[1] + n[1]))};\n"
t += cham(A, B, C) + nhan(A, "A", (0, 1)) + nhan(B, "B", (-1, -0.3)) + nhan(C, "C", (1, -0.3))
HINH["lt2"] = t + END

# LT3: a ⊥ c, b ⊥ c
t = HEAD + "  \\draw[ink] (0,1.4) -- (3.2,1.4) node[right] {$a$};\n  \\draw[ink] (0,0) -- (3.2,0) node[right] {$b$};\n"
t += "  \\draw[brand, line width=0.95pt] (1.4,-0.5) -- (1.4,1.9) node[above] {$c$};\n"
t += gv((1.4, 1.4), (3, 1.4), (1.4, 0)) + gv((1.4, 0), (3, 0), (1.4, 1.4))
HINH["lt3"] = t + END

# NB Bài 4 (Hình 1): tứ giác nội tiếp, E trên tia đối tia BA
R = 1.4
A, B, C, D = tren(R, 160), tren(R, 235), tren(R, 320), tren(R, 60)
E = (B[0] + (B[0] - A[0]) * 0.55, B[1] + (B[1] - A[1]) * 0.55)
assert abs(gocdo(B, C, E) - gocdo(D, A, C)) < 1e-9
t = HEAD + f"  \\draw[ink] (0,0) circle ({R});\n" + f"  \\draw[ink] {f(A)} -- {f(B)} -- {f(C)} -- {f(D)} -- cycle;\n" + seg((B, E))
t += cung(B, C, E, 0.3) + cung(D, A, C, 0.3) + cham((0, 0), A, B, C, D, E)
t += nhan((0, 0), "O", (0.3, 1), 0.24) + "".join(nhan(P, n, P) for P, n in [(A, "A"), (C, "C"), (D, "D")]) + trong(B, "B", [A, C, E, (0, 0)], 0.26) + nhan(E, "E", (1, -0.3))
HINH["b4"] = t + END

# NB Bài 8 (Hình 2): hai tiếp tuyến
R = 1.0; Ap = (-2.6, 0); d = 2.6; ang_ = math.degrees(math.acos(R / d))
Bt, Ct = tren(R, 180 - ang_), tren(R, 180 + ang_); Hh = giao_dt(Ap, (0, 0), Bt, Ct)
assert abs(dot(vec(Bt, Ap), Bt)) < 1e-9
t = HEAD + f"  \\draw[ink] (0,0) circle ({R});\n" + seg((Ap, Bt), (Ap, Ct), (Bt, Ct), (Ap, (0, 0)), ((0, 0), Bt), ((0, 0), Ct))
t += gv(Bt, Ap, (0, 0), 0.13) + gv(Ct, Ap, (0, 0), 0.13) + cham(Ap, Bt, Ct, (0, 0))
t += nhan(Ap, "A", (-1, 0)) + nhan(Bt, "B", (0, 1)) + nhan(Ct, "C", (0, -1)) + nhan((0, 0), "O", (1, 0), 0.24)
HINH["b8"] = t + END

# BTVN Bài 13 (Hình 7): hai góc nội tiếp cùng chắn cung PQ
R = 1.4
M, N, P, Q = tren(R, 150), tren(R, 35), tren(R, 240), tren(R, 320)
t = HEAD + f"  \\draw[ink] (0,0) circle ({R});\n" + seg((M, P), (M, Q), (N, P), (N, Q))
t += cung(M, P, Q, 0.35) + cung(N, P, Q, 0.35) + cham((0, 0), M, N, P, Q) + nhan((0, 0), "O", (0, 1), 0.22)
t += "".join(nhan(X, n, X) for X, n in [(M, "M"), (N, "N"), (P, "P"), (Q, "Q")])
HINH["b13"] = t + END

# Ví dụ 1 (Hình 3): đường tròn đường kính BC cắt AB, AC tại E, D; H trực tâm
B, C, A = (0, 0), (4, 0), (1.5, 3.2); O = mid(B, C)
E = chan(C, A, B); D = chan(B, A, C); H = giao_dt(B, D, C, E); K = chan(A, B, C)
assert giua(E, A, B) and giua(D, A, C) and abs(math.dist(O, E) - 2) < 1e-9 and abs(math.dist(O, D) - 2) < 1e-9
assert abs(cross(vec(A, H), vec(A, K))) < 1e-9
t = HEAD + f"  \\draw[ink] {f(O)} circle (2);\n" + tg(A, B, C) + seg((B, D), (C, E))
t += f"  \\draw[brand, line width=0.95pt] {f(A)} -- {f(K)};\n" + gv(E, C, B) + gv(D, B, C) + gv(K, A, C)
t += cham(A, B, C, D, E, H, O, K) + nhan(A, "A", (0, 1)) + nhan(B, "B", (-1, -0.3)) + nhan(C, "C", (1, -0.3))
t += nhan(E, "E", (-1, 0.2)) + nhan(D, "D", (1, 0.3)) + nhan(H, "H", (0.55, -0.85), 0.38) + nhan(O, "O", (0.4, -1)) + nhan(K, "K", (-0.4, -1))
HINH["vd1"] = t + END

# Ví dụ 2 (Hình 4): tam giác cân, đường tròn đường kính AB cắt BC tại D, AC tại E
B, C, A = (0, 0), (3.2, 0), (1.6, 3.6); O = mid(A, B); R2 = math.dist(A, B) / 2
D = mid(B, C); E = chan(B, A, C)
assert giua(E, A, C) and abs(math.dist(O, D) - R2) < 1e-9 and abs(math.dist(O, E) - R2) < 1e-9
assert abs(gocdo(B, D, E) - gocdo(E, D, B)) < 1e-9 and abs(math.dist(D, B) - math.dist(D, E)) < 1e-9
t = HEAD + f"  \\draw[ink] {f(O)} circle ({R2:.4f});\n" + tg(A, B, C) + seg((A, D), (B, E), (D, E))
t += gv(D, A, C) + cham(A, B, C, D, E, O)
t += nhan(A, "A", (0, 1)) + nhan(B, "B", (-1, -0.3)) + nhan(C, "C", (1, -0.3)) + nhan(D, "D", (0.3, -1)) + nhan(E, "E", (1, 0.3)) + nhan(O, "O", (-1, 0.2))
HINH["vd2"] = t + END

# Ví dụ 3 (Hình 5): AD đường kính, AH ⊥ BC, G = AH ∩ (O); GD // BC
R = 2; A, B, C = tren(R, 105), tren(R, 215), tren(R, 330); D = (-A[0], -A[1]); H = chan(A, B, C); G = giao_tron(A, H, (0, 0), R)
assert math.dist(A, B) < math.dist(A, C) and giua(H, B, C) and abs(cross(vec(G, D), vec(B, C))) < 1e-9
t = HEAD + f"  \\draw[ink] (0,0) circle ({R});\n" + tg(A, B, C) + seg((A, D), (A, G))
t += f"  \\draw[brand, line width=0.95pt] {f(G)} -- {f(D)};\n" + gv(H, A, C) + gv(G, A, D)
t += cham((0, 0), A, B, C, D, H, G) + "".join(nhan(X, n, X) for X, n in [(A, "A"), (B, "B"), (C, "C"), (D, "D"), (G, "G")])
t += nhan(H, "H", (-1, -1), 0.3) + trong((0, 0), "O", [A, D], 0.24)
HINH["vd3"] = t + END

# Ví dụ 4 (Hình 6): AD đường cao, AK đường kính, F hình chiếu của B trên AK; DF ⊥ AC tại P
R = 2; A, B, C = tren(R, 120), tren(R, 195), tren(R, 345); K = (-A[0], -A[1]); D = chan(A, B, C); F = chan(B, A, K)
P = giao_dt(D, F, A, C)
assert math.dist(A, B) < math.dist(A, C) and giua(D, B, C) and giua(F, A, K) and giua(P, A, C) and giua(F, D, P)
assert abs(dot(vec(D, F), vec(A, C))) < 1e-9
t = HEAD + f"  \\draw[ink] (0,0) circle ({R});\n" + tg(A, B, C) + seg((A, K), (A, D), (B, F), (B, K))
t += f"  \\draw[brand, line width=0.95pt] {f(D)} -- {f(P)};\n" + gv(D, A, C) + gv(F, B, K)
t += cham((0, 0), A, B, C, K, D, F, P) + "".join(nhan(X, n, X) for X, n in [(A, "A"), (B, "B"), (C, "C"), (K, "K")])
t += nhan(D, "D", (0.2, -1), 0.21) + trong(F, "F", [A, K, B, D, P], 0.28) + nhan(P, "P", (1, 0.4), 0.28) + trong((0, 0), "O", [A, K, B, C], 0.28)
HINH["vd4"] = t + END


# ---------------- lắp seed ----------------
NGUON = {
    "vd1": "Tài liệu Chủ đề 8 --- Đường tròn ngoại tiếp và nội tiếp, Dạng 3, Ví dụ 4",
    "b9": "Tài liệu Mathtech «Góc ở tâm. Góc nội tiếp», Dạng 3, Bài 1b",
    "vd2": "Tài liệu Chủ đề 8 --- Đường tròn ngoại tiếp và nội tiếp, Dạng 5, Ví dụ 6",
    "b10": "Tài liệu Mathtech «Góc ở tâm. Góc nội tiếp», Dạng 2, Bài 9a",
    "vd3": "Kiểm tra cuối kì II THCS Phúc Lợi (Long Biên), 2024--2025, mã 901, Bài 4.2b",
    "b11": "Thi thử vào 10 lần 2 THCS Thọ Lộc (Phúc Thọ), 2025--2026, Bài IV.2b",
    "vd4": "Kiểm tra cuối kì II THCS Thăng Long (Giảng Võ), 2025--2026, Câu IV.2b",
    "b12": "Thi thử vào 10 lần 4 THCS Thọ Lộc (Phúc Thọ), 2026--2027, Bài IV.2b",
    "b16": "Giữa kì I Ban Mai School, 2024--2025, mã 001, Bài 4.2b",
    "b17": "Kiểm tra học kì I Phòng GD\\&ĐT Ba Đình, 2024--2025, Bài IV.2b",
    "b18": "Thi thử vào 10 lần 2 Phòng GD\\&ĐT Chương Mỹ, 2025--2026, Bài IV.2b",
}
MUC = {**{f"b{i}": 1 for i in [1, 2, 3, 4, 5, 6, 7, 8, 13, 14, 15]}, "b6m": 1, "b9": 2, "b10": 2, "b11": 2, "b16": 2, "b17": 2,
       "b12": 3, "b18": 3}
THE = {1: "[NB]", 2: "[TH]", 3: "[VD]"}
HINH_BAI = {"b4": ("Hình 1", "0.24"), "b13": ("Hình 5", "0.30")}
# (chú thích, trần cao hình, bề rộng cột đề) — Thầy 02/12: hình khít chiều cao đề, không hở
VD_HINH = {"vd1": ("Hình 2", "2.1cm", "0.62"), "vd2": ("Hình 3", "2.6cm", "0.58"), "vd4": ("Hình 4", "2.8cm", "0.60")}
NHAC = ("\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
        "$\\bullet$\\; Tổng ba góc của một tam giác bằng $180^\\circ$. Trong tam giác vuông, hai góc nhọn phụ nhau (lớp 7).[[br]]"
        "$\\bullet$\\; Tam giác có hai góc bằng nhau là tam giác cân. Tam giác cân có đường cao ứng với cạnh đáy đồng thời là trung tuyến, phân giác (lớp 7).[[br]]"
        "$\\bullet$\\; Ba đường cao của một tam giác cùng đi qua một điểm (lớp 7). Đường trung bình của tam giác song song với cạnh thứ ba và bằng nửa cạnh ấy (lớp 8).[[br]]"
        "$\\bullet$\\; Góc nội tiếp chắn nửa đường tròn là góc vuông. Tứ giác nội tiếp có tổng hai góc đối bằng $180^\\circ$ (Bài 27, Bài 29).")
LG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"


def vi_du(so, v):
    cap, cao, k = VD_HINH[v["id"]]
    dong = v["loi_giai"].strip().removeprefix("[[br]]").split("[[br]]")
    de = v["de"].strip().replace("(Hình 3)", "(Hình 2)").replace("(Hình 4)", "(Hình 3)").replace("(Hình 6)", "(Hình 4)")
    return ("\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent"
            f"\\begin{{minipage}}[t]{{{k}\\linewidth}}\\vspace{{0pt}}"
            f"\\textbf{{Ví dụ {so}.}} {de} [[nguon:{NGUON[v['id']]}]]\\end{{minipage}}\\hfill"
            f"\\begin{{minipage}}[t]{{{0.97 - float(k):.2f}\\linewidth}}\\vspace{{0pt}}\\centering"
            f"\\adjustbox{{width=0.95\\linewidth,max totalheight={cao}}}{{{HINH[v['id']].replace(chr(10), '')}}}"
            f"\\par\\vspace{{2pt}}{{\\sffamily\\scriptsize\\itshape\\color{{muted}}{cap}}}\\end{{minipage}}\\par\\smallskip "
            "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 "
            f"{LG}[[br]]{'[[br]]'.join(dong)}")


def main():
    raw = GEM.read_text(encoding="utf-8")
    g = json.loads(raw)["ket_qua"]
    # vá chữ sau khi soát (02/12): câu bắc cầu Ví dụ 2 lủng củng; ", suy ra" ⇒ " nên"
    for v in g["vi_du"]:
        v["loi_giai"] = v["loi_giai"].replace("(cùng bằng $\\widehat{BAD}$ và $[[fill:\\widehat{DAE}]]$)",
                                              "(vì $\\widehat{DAE} = [[fill:\\widehat{DAB}]]$)")
        v["loi_giai"] = v["loi_giai"].replace(
            "Vậy $[[fill:\\triangle DBE]]$ cân tại $[[fill:D]]$, suy ra $[[fill:DB = DE]]$.",
            "$\\Rightarrow [[fill:\\triangle DBE]]$ cân tại $[[fill:D]]$ ([[fill:tam giác có hai góc bằng nhau]]).[[br]]Vậy $[[fill:DB = DE]]$.")
        v["loi_giai"] = v["loi_giai"].replace("(tổng ba góc của tam giác), vậy $[[fill:DF \\perp AC]]$.",
                                              "(tổng ba góc của tam giác).[[br]]Vậy $[[fill:DF \\perp AC]]$.")
        v["loi_giai"] = v["loi_giai"].replace(
            "Gọi $P$ là giao điểm của $DF$ và $AC$, xét $\\triangle PDC$ có $\\widehat{DPC} = [[fill:90^\\circ]]$ (tổng ba góc của tam giác).",
            "Gọi $P = DF \\cap AC$, xét $\\triangle PDC$ có $\\widehat{DPC} = [[fill:90^\\circ]]$ (tổng ba góc tam giác).")
        v["loi_giai"] = v["loi_giai"].replace(
            "Ta có $\\widehat{BDF} + \\widehat{FDC} = [[fill:180^\\circ]]$ ([[fill:hai góc kề bù]]).[[br]]$\\Rightarrow \\widehat{FDC} = [[fill:\\widehat{BAF}]] = [[fill:\\widehat{BAK}]]$.",
            "Ta có $\\widehat{BDF} + \\widehat{FDC} = [[fill:180^\\circ]]$ (kề bù) $\\Rightarrow \\widehat{FDC} = [[fill:\\widehat{BAF}]] = [[fill:\\widehat{BAK}]]$.")
    for b in g["bai"]:
        b["solution"] = b["solution"].replace(", suy ra ", " nên ")
    # Thầy 02/12 tối: cắt cụm song song (sang phiếu 2), Bài 9 mới, 2 NB thay câu song song
    g2 = json.loads(GEM2.read_text(encoding="utf-8"))["ket_qua"]
    moi = {b["id"]: b for b in g2["bai"]}
    for cu, m in [("b7", "nb7"), ("b8", "nb8"), ("b9", "b9")]:
        x = dict(moi[m]); x["id"] = cu; x["dung_sai"] = []
        x["solution"] = x["solution"].replace(" (hai đường thẳng cắt nhau tạo thành góc $90^\\circ$)", "")
        if cu == "b9":
            x["solution"] = x["solution"].replace("$O$ là trung điểm của $AB$", "Xét $\\triangle ABE$ có $O$ là trung điểm của $AB$", 1)
            x["solution"] = x["solution"].replace(
                "$\\widehat{AKB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$)",
                "Xét $(O)$ đường kính $AB$ có $\\widehat{AKB} = 90^\\circ$ (góc nội tiếp chắn nửa đường tròn)",
            )
        g["bai"] = [x if b["id"] == cu else b for b in g["bai"]]
    g3 = json.loads(GEM3.read_text(encoding="utf-8"))["ket_qua"]
    x = dict(g3["bai"][0]); x["id"] = "b6m"; x["dung_sai"] = []; g["bai"].append(x)
    g["notes"] = g3["notes"]; g["concept_note"] = g3["concept_note"]
    for b in g["bai"]:
        if b["id"] in ("b3", "b5", "b6m"):
            b["statement"] = b["statement"].replace("Khẳng định nào sau đây đúng?", "Khẳng định nào đúng?")
        if b["id"] == "b8":
            b["statement"] = "Cho $a \\parallel b$ và $c \\perp a$. Khẳng định nào đúng?"
        if b["id"] == "b13": b["statement"] = b["statement"].replace("Hình 7", "Hình 5")
        if b["id"] == "b6":
            b["dung_sai"] = ["Trong tam giác cân, đường cao ứng với đáy là đường trung tuyến."]
        if b["id"] == "b7":
            b["statement"] = "Cho $\\triangle ABC$, $M$, $N$ lần lượt là trung điểm của $AB$, $AC$. Khẳng định nào đúng?"
            b["options"] = [o.replace("\\dfrac{1}{2}", "\\tfrac{1}{2}") for o in b["options"]]
            b["solution"] = b["solution"].replace("\\dfrac{1}{2}", "\\tfrac{1}{2}")
    bai = {b["id"]: b for b in g["bai"]}; vd = {v["id"]: v for v in g["vi_du"]}; lt = {x["id"]: x for x in g["ly_thuyet"]}
    # Gọn lý thuyết & bẫy điểm để Stage 3 không mồ côi ở đáy trang 2 và toàn phiếu gọn 5 trang
    lt["lt1"]["text"] = (
        "$\\bullet$\\; Góc nội tiếp chắn nửa đường tròn bằng $90^\\circ$.[[br]]"
        "$\\bullet$\\; Trực tâm: hai đường cao cắt nhau tại $H \\Rightarrow$ đường qua $H$ và đỉnh thứ ba vuông góc cạnh đối.[[br]]"
        "$\\bullet$\\; Bắc cầu góc (góc nội tiếp, tứ giác nội tiếp) $\\Rightarrow$ tam giác có tổng hai góc $90^\\circ$."
    )
    lt["lt2"]["text"] = (
        "$\\bullet$\\; Bắc cầu góc (cùng chắn cung) $\\Rightarrow$ hai góc bằng nhau $\\Rightarrow$ tam giác cân $\\Rightarrow$ hai cạnh bằng nhau.[[br]]"
        "$\\bullet$\\; Tam giác vuông có một góc $45^\\circ$ là tam giác vuông cân.[[br]]"
        "$\\bullet$\\; Đường cao ứng với đáy tam giác cân cũng là trung tuyến $\\Rightarrow$ trung điểm."
    )
    g["bay"] = (
        "- Viết góc $90^\\circ$ mà không nêu rõ góc nội tiếp chắn nửa đường tròn nào.[[br]]"
        "- Kết luận trực tâm khi mới có một đường cao; kết luận tam giác cân mà thiếu đỉnh cân.[[br]]"
        "- Từ tổng hai góc $90^\\circ$ kết luận vuông góc mà chưa nêu xét tam giác nào."
    )
    dem = {1: 0, 2: 0, 3: 0}

    def prob(i, so, tier):
        b = bai[i]; m = MUC[i]; dem[m] += 1
        st = f"{THE[m]} {b['statement'].strip()}"
        if i in NGUON: st += f" [[nguon:{NGUON[i]}]]"
        blk = {"type": "problem", "label": f"Bài {so}.", "level": m, "tier": tier,
               "dang_id": f"{['', 'NB', 'TH', 'VD'][m]}{dem[m]}", "statement": st, "solution": b["solution"].strip()}
        if b.get("options"): blk["options"] = b["options"]; blk["answer"] = b["answer"]
        if b.get("dung_sai"): blk["dung_sai"] = b["dung_sai"]; blk["answer"] = b["answer"]
        if m >= 2: blk["draw"] = True
        if i in HINH_BAI:
            cap, w = HINH_BAI[i]
            blk["figure"] = {"tikz": HINH[i], "caption": cap, "width": w, "pos": "ben"}
        return blk

    def the(i):
        return {"type": "noted", "variant": "theory", "title": lt[i]["title"], "text": lt[i]["text"],
                "figure": {"type": "tikz", "tikz": HINH[i], "caption": "", "pos": "right"}}

    head = lambda s: {"type": "para", "variant": "heading", "text": s}
    ex = lambda so, i: {"type": "noted", "variant": "example", "text": vi_du(so, vd[i])}
    stages = [
        {"kind": "review", "number": 1, "title": "Khám phá", "solution": "", "teacher_note": g["ktbc"]["teacher_note"],
         "blocks": [{"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": g["ktbc"]["text"], "tikz": HINH["ktbc"]},
                    {"type": "noted", "variant": "note", "text": NHAC}]},
        {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": g["concept_note"],
         "blocks": [the("lt1"), the("lt2"), {"type": "noted", "variant": "trap", "text": g["bay"]}]},
        {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "teacher_note": g["notes"]["nb"],
         "blocks": [{"type": "para", "text": "\\textbf{Đích của buổi học:} Bài 12 --- chứng minh $AS \\perp EF$ bằng cách bắc cầu góc qua tứ giác nội tiếp và góc nội tiếp."},
                    head("Nhận biết")] + [prob(i, so, "onclass") for so, i in enumerate(["b1", "b2", "b3", "b4", "b5", "b6m", "b6", "b7", "b8"], 1)]},
        {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "teacher_note": g["notes"]["luyen2"],
         "blocks": [head("Thông hiểu"), ex(1, "vd1"), prob("b9", 10, "onclass"), ex(2, "vd2"), prob("b10", 11, "onclass"),
                    head("Vận dụng"), ex(3, "vd4"), prob("b12", 12, "onclass")]},
        {"kind": "reflection", "number": 5, "title": "Tổng kết", "teacher_note": g["notes"]["tongket"],
         "solution": "Đáp án sơ đồ tư duy: bằng $90^\\circ$, bằng nhau, đường trung tuyến",
         "blocks": [{"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học",
                     "root": "Vuông góc, đoạn thẳng bằng nhau",
                     "branches": [{"label": "VUÔNG GÓC", "children": [{"label": "Góc chắn nửa đường tròn"}, {"label": "Trực tâm, tổng hai góc [[blank:1.4cm]]"}]},
                                  {"label": "ĐOẠN BẰNG NHAU", "children": [{"label": "Tam giác có hai góc [[blank:1.4cm]]"}, {"label": "Đường cao tam giác cân là [[blank:1.6cm]]"}]}]},
                    {"type": "para", "text": "\\textbf{Bài tập về nhà} --- làm vào vở, buổi sau nộp."}]
                   + [prob(i, so, "btvn") for i, so in [("b13", 13), ("b14", 14), ("b15", 15), ("b16", 16), ("b18", 17)]]},
    ]
    seed = {"slug": OUT.stem, "title": "Chứng minh vuông góc, đoạn thẳng bằng nhau",
            "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 4", "grade_label": "Lớp 9 • Hình học", "class_tier": "C",
            "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep", "btvn_phieu_rieng": True, "luat_16_11": True,
            "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True, "don_trang": True, "stages": stages}
    s = json.dumps(seed, ensure_ascii=False, indent=1)
    print(len(s), "ký tự;", sum(1 for st in stages for b in st["blocks"] if b["type"] == "problem"), "bài")
    if "--ghi" in sys.argv:
        OUT.write_text(s + "\n", encoding="utf-8"); print("Đã ghi", OUT.relative_to(REPO))


main()
