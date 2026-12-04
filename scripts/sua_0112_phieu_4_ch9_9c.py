"""Phiếu 4 (tên cũ phiếu D) ch.IX 9C — sửa trình bày theo Thầy 01/12/2026.

"HS vẽ hình vào vở nhé, những cái nào có hình hay nhắc lại kiến thức thì cần có hình,
hình cần to hơn nhé, căn chỉnh cân đối."
- bật cờ ve_vao_vo (không khung vẽ) + hinh_to (hình to);
- thêm hình: Kiểm tra bài cũ, Nhắc lại song song/phân giác, Bài 2 (đánh số lại Hình 3–5);
- phóng hình ví dụ gõ trong chữ.
Toạ độ tính bằng Python, kèm phép kiểm. ĐÃ CHẠY 01/12 — seed hiện tại là kết quả. Chạy lại từ bản gốc (gốc repo):
  cp storage/thung-rac/2026-11-30-chuong-09-9c/seed-truoc-refactor/phieu-d-tu-giac-noi-tiep.json \
     inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-4-tu-giac-noi-tiep.json
  python3 scripts/sua_0112_phieu_4_ch9_9c.py --ghi
"""
import json, math, sys

J = "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-4-tu-giac-noi-tiep.json"
HEAD = "\\begin{tikzpicture}[line width=0.8pt, font=\\small]\n"
END = "\\end{tikzpicture}"


def f(p):
    return f"({p[0]:.4f},{p[1]:.4f})"


def tren(R, deg):
    t = math.radians(deg)
    return (R * math.cos(t), R * math.sin(t))


def chan(P, A, B):
    """Chân đường vuông góc từ P xuống đường AB."""
    ax, ay = B[0] - A[0], B[1] - A[1]
    t = ((P[0] - A[0]) * ax + (P[1] - A[1]) * ay) / (ax * ax + ay * ay)
    return (A[0] + t * ax, A[1] + t * ay)


def giao_tron(P, Q, R):
    """Giao thứ hai (khác P) của đường PQ với đường tròn tâm O bán kính R; P nằm trên đường tròn."""
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    t = -2 * (P[0] * dx + P[1] * dy) / (dx * dx + dy * dy)
    return (P[0] + t * dx, P[1] + t * dy)


def giao_dt(A, B, C, D):
    a1, b1 = B[1] - A[1], A[0] - B[0]; c1 = a1 * A[0] + b1 * A[1]
    a2, b2 = D[1] - C[1], C[0] - D[0]; c2 = a2 * C[0] + b2 * C[1]
    det = a1 * b2 - a2 * b1
    return ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)


def goc_vuong(V, U, W, d=0.16):
    """Kí hiệu góc vuông tại V giữa hai tia VU, VW."""
    def don(P):
        l = math.hypot(P[0] - V[0], P[1] - V[1]); return ((P[0] - V[0]) / l * d, (P[1] - V[1]) / l * d)
    u, w = don(U), don(W)
    a = (V[0] + u[0], V[1] + u[1]); b = (a[0] + w[0], a[1] + w[1]); c = (V[0] + w[0], V[1] + w[1])
    return f"  \\draw[ink, line width=0.6pt] {f(a)} -- {f(b)} -- {f(c)};\n"


def nhan(P, ten, huong, k=0.3):
    l = math.hypot(*huong) or 1
    return f"  \\node[inner sep=0pt] at {f((P[0] + huong[0] / l * k, P[1] + huong[1] / l * k))} {{${ten}$}};\n"


def cham(*ps):
    return "".join(f"  \\fill[ink] {f(p)} circle (1.3pt);\n" for p in ps)


def ang(V, P):
    return math.degrees(math.atan2(P[1] - V[1], P[0] - V[0]))


def cung(V, a1, a2, r=0.32, mau="brand"):
    s = (V[0] + r * math.cos(math.radians(a1)), V[1] + r * math.sin(math.radians(a1)))
    return f"  \\draw[{mau}] {f(s)} arc ({a1:.4f}:{a2:.4f}:{r});\n"


# ---------- Hình mở đầu: tam giác nội tiếp, hai đường cao BE, CF, P, Q ----------
R = 1.8
A, B, C = tren(R, 105), tren(R, 215), tren(R, 330)
E = chan(B, A, C); F = chan(C, A, B); H = giao_dt(B, E, C, F)
P = giao_tron(B, E, R); Q = giao_tron(C, F, R)
assert math.dist(A, B) < math.dist(A, C)
assert 0 < (E[0] - A[0]) / (C[0] - A[0]) < 1 and 0 < (F[0] - A[0]) / (B[0] - A[0]) < 1   # chân nằm trên cạnh
# EF // PQ (đúng Ví dụ 3 của chính phiếu)
cr = (F[0] - E[0]) * (Q[1] - P[1]) - (F[1] - E[1]) * (Q[0] - P[0]); assert abs(cr) < 1e-9, cr
O = (0, 0)
hm = HEAD + f"  \\draw[ink] (0,0) circle ({R});\n"
hm += f"  \\draw[ink] {f(A)} -- {f(B)} -- {f(C)} -- cycle;\n"
hm += f"  \\draw[ink] {f(B)} -- {f(P)};\n  \\draw[ink] {f(C)} -- {f(Q)};\n"
hm += f"  \\draw[brand, line width=0.95pt] {f(E)} -- {f(F)};\n  \\draw[brand, line width=0.95pt] {f(P)} -- {f(Q)};\n"
hm += goc_vuong(E, A, B) + goc_vuong(F, B, C)
hm += cham(O, A, B, C, E, F, H, P, Q)
for X, t in [(A, "A"), (B, "B"), (C, "C"), (P, "P"), (Q, "Q")]:
    hm += nhan(X, t, X)
hm += nhan(E, "E", (E[0] - H[0] + 0.3, E[1] - H[1]), 0.28)
hm += nhan(F, "F", (-0.5, 0.87), 0.27)   # khoảng trống giữa tia FA và FQ
hm += nhan(H, "H", (0, -1), 0.28)
hm += nhan(O, "O", (1, -0.6), 0.26)
hm += END

# ---------- Hình nhắc lại: so le trong + tia phân giác ----------
nl = HEAD
I1, I2 = (1.6, 0.0), (2.5, 1.3)          # giao của cát tuyến c với b (dưới) và a (trên)
th = ang(I1, I2)
d = (math.cos(math.radians(th)), math.sin(math.radians(th)))
nl += "  \\draw[ink] (0,1.3) -- (4,1.3) node[right] {$a$};\n  \\draw[ink] (0,0) -- (4,0) node[right] {$b$};\n"
nl += f"  \\draw[ink] {f((I1[0] - 0.8 * d[0], I1[1] - 0.8 * d[1]))} -- {f((I2[0] + 0.8 * d[0], I2[1] + 0.8 * d[1]))} node[right] {{$c$}};\n"
nl += cung(I1, 0, th, 0.38) + cung(I2, 180, 180 + th, 0.38)
nl += cham(I1, I2)
# tia phân giác, lệch phải 5,8
Ev = (6.0, 0.0); a1, a2 = 0.0, 64.0
Dp = (Ev[0] + 2.7 * math.cos(math.radians(a2)), 2.7 * math.sin(math.radians(a2)))
Fp = (Ev[0] + 2.9, 0.0)
Hp = (Ev[0] + 2.8 * math.cos(math.radians(a2 / 2)), 2.8 * math.sin(math.radians(a2 / 2)))
nl += f"  \\draw[ink] {f(Ev)} -- {f(Dp)};\n  \\draw[ink] {f(Ev)} -- {f(Fp)};\n  \\draw[brand, line width=0.95pt] {f(Ev)} -- {f(Hp)};\n"
nl += cung(Ev, a1, a2 / 2, 0.55) + cung(Ev, a2 / 2, a2, 0.68)
nl += cham(Ev, Dp, Fp, Hp)
nl += nhan(Ev, "E", (-1, -0.3), 0.26) + nhan(Dp, "D", (-0.4, 1), 0.25) + nhan(Fp, "F", (1, -0.6), 0.26) + nhan(Hp, "H", (1, 0.4), 0.26)
nl += END

# ---------- Hình Bài 2: tứ giác nội tiếp, A = 60°, B = 80° ----------
Rb = 1.6
pA, pB, pC, pD = tren(Rb, 150), tren(Rb, 290), tren(Rb, 350), tren(Rb, 50)


def goc(V, U, W):
    a = math.atan2(U[1] - V[1], U[0] - V[0]) - math.atan2(W[1] - V[1], W[0] - V[0])
    a = abs(math.degrees(a)) % 360
    return min(a, 360 - a)


assert abs(goc(pA, pB, pD) - 60) < 1e-6 and abs(goc(pB, pA, pC) - 80) < 1e-6
b2 = HEAD + f"  \\draw[ink] (0,0) circle ({Rb});\n  \\draw[ink] {f(pA)} -- {f(pB)} -- {f(pC)} -- {f(pD)} -- cycle;\n"
for V, U, W, t in [(pA, pB, pD, "60^\\circ"), (pB, pC, pA, "80^\\circ")]:
    u, w = ang(V, U), ang(V, W)
    lo, hi = sorted([u, w])
    if hi - lo > 180:
        lo, hi = hi, lo + 360
    b2 += cung(V, lo, hi, 0.34)
    mid = math.radians((lo + hi) / 2)
    b2 += f"  \\node[font=\\scriptsize] at {f((V[0] + 0.66 * math.cos(mid), V[1] + 0.66 * math.sin(mid)))} {{${t}$}};\n"
b2 += cham((0, 0), pA, pB, pC, pD)
for X, t in [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]:
    b2 += nhan(X, t, X)
b2 += nhan((0, 0), "O", (-1, -0.2), 0.24) + END

# ---------- áp vào seed ----------
d = json.load(open(J))
d["ve_vao_vo"] = True
d["hinh_to"] = True
d["slug"] = "phieu-4-tu-giac-noi-tiep"   # luật tên phiếu theo số (17/11)
st = d["stages"]
st[0]["blocks"][0]["tikz"] = hm
st[0]["blocks"][0]["text"] = st[0]["blocks"][0]["text"].replace(
    "Trả lời nhanh 3 câu ôn bài trước:", "Trả lời nhanh 3 câu ôn bài trước (xem hình bên):")
st[0]["blocks"][1]["figure"] = {"type": "figure", "tikz": nl, "caption": "", "width": "0.5"}

vd1 = st[2]["blocks"][2]
assert vd1["text"].count("max totalheight=2.8cm,max width=0.85\\linewidth") == 1
vd1["text"] = vd1["text"].replace("max totalheight=2.8cm,max width=0.85\\linewidth", "max totalheight=3.8cm,max width=0.9\\linewidth")
# 01/12 lượt 2: gạch đầu dòng a), b) tràn đúng chữ "tiếp." xuống dòng -> bỏ "có", "bên"
for x in ("trong", "ngoài"):
    cu = "có một đỉnh nằm bên [[fill:%s]] đường tròn" % x
    assert vd1["text"].count(cu) == 1, cu
    vd1["text"] = vd1["text"].replace(cu, "một đỉnh nằm [[fill:%s]] đường tròn" % x)


def phong(t):
    for a, b in [("\\begin{minipage}[t]{0.62\\linewidth}", "\\begin{minipage}[t]{0.55\\linewidth}"),
                 ("\\begin{minipage}[t]{0.35\\linewidth}", "\\begin{minipage}[t]{0.42\\linewidth}"),
                 ("max width=\\linewidth,max totalheight=3.4cm", "max width=\\linewidth,max totalheight=4.6cm")]:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    return t


st[2]["blocks"][4]["text"] = phong(st[2]["blocks"][4]["text"])         # Ví dụ 2 (Hình 2)
bai2 = st[2]["blocks"][5]
assert bai2.get("label") == "Bài 2." and "figure" not in bai2
bai2["statement"] = bai2["statement"].replace("Tính số đo hai góc còn lại của tứ giác, biết",
                                              "Tính số đo hai góc còn lại của tứ giác (Hình 3), biết")
assert "(Hình 3)" in bai2["statement"]
bai2["figure"] = {"type": "figure", "tikz": b2, "caption": "Hình 3", "width": "0.42"}

bai3 = st[3]["blocks"][1]
assert bai3["statement"].count("(Hình 3)") == 1
bai3["statement"] = bai3["statement"].replace("(Hình 3)", "(Hình 4)")
bai3["figure"]["caption"] = "Hình 4"; bai3["figure"]["pos"] = "ben"; bai3["figure"].pop("width", None)   # đề 3 dòng: hình bên phải
for k in ("statement_slide",):
    if k in bai3: bai3[k] = bai3[k].replace("Hình 3", "Hình 4")
vd3 = st[3]["blocks"][2]
assert vd3["text"].count("Hình 4") == 2
vd3["text"] = phong(vd3["text"].replace("Hình 4", "Hình 5"))
bai2["figure"]["pos"] = "ben"; bai2["figure"]["width"] = "0.40"   # 01/12 căn 5 trang: Bài 2 hình bên phải, cột 0,40
bai3["figure"]["width"] = "0.34"                                   # Bài 3 hình bên, cột 0,34 (Thầy: thu hình cho khung dịch lên)

# 01/12 căn trang (đo bằng do_trang_d.py / thu_bo_cuc_d.py "M N g52 H"): Ví dụ 3 hình phóng theo bề ngang cột
# (trần 5,2cm), lời giải giữ nguyên từng dòng (nhịp đi thi), bỏ \smallskip thừa dưới hình. Nội dung toán không đổi.
for a, b in [("max width=\\linewidth,max totalheight=4.6cm", "width=\\linewidth,max totalheight=3.6cm"),
             ("\\end{minipage}\\par\\smallskip", "\\end{minipage}\\par")]:
    assert vd3["text"].count(a) == 1, a
    vd3["text"] = vd3["text"].replace(a, b)

s = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
print("Hình 0..5 trong seed:", sorted(set(__import__("re").findall(r"Hình [0-9]", s))))
if "--ghi" in sys.argv:
    open(J, "w").write(s); print("đã ghi", J)
else:
    print("chạy thử, chưa ghi")
