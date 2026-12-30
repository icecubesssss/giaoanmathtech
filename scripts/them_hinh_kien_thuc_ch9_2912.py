#!/usr/bin/env python3
"""Thầy 29/12/2026: mỗi mục "Kiến thức cần nhớ" phải có MỘT hình minh hoạ riêng, ĐƠN GIẢN như SGK,
KHÔNG lấy cấu hình bài thi, chữ cái khác đề NB/ví dụ cùng phiếu (HS không được nhìn lý thuyết mà khoanh).

Ch.IX 9C: tách các khối lý thuyết nhiều mục / một hình thành từng hàng
(chữ trái 0.60 · hình phải 0.37). Hình cũ giữ nguyên, đặt cạnh mục nó minh hoạ;
mục chưa có hình thì vẽ thêm (toạ độ tính bằng số, điểm nằm đúng trên đường tròn).

Đọc từ bản sao lưu storage/thung-rac/2026-12-29-ch9-tich/*.truoc-them-hinh.json nên chạy lại được.
"""
import json
import math
import re
import shutil
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
SEED = GOC / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
LUU = GOC / "storage/thung-rac/2026-12-29-ch9-tich"


def P(r, deg):
    a = math.radians(deg)
    return (r * math.cos(a), r * math.sin(a))


def f(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def vuong(V, A, B, s=0.15):
    """Dấu góc vuông tại V giữa tia VA và VB."""
    def u(X):
        dx, dy = X[0] - V[0], X[1] - V[1]
        n = math.hypot(dx, dy)
        return (dx / n * s, dy / n * s)
    a, b = u(A), u(B)
    p1 = (V[0] + a[0], V[1] + a[1])
    p2 = (V[0] + a[0] + b[0], V[1] + a[1] + b[1])
    p3 = (V[0] + b[0], V[1] + b[1])
    return f"\\draw[ink, line width=0.55pt] {f(p1)} -- {f(p2)} -- {f(p3)};"


def diem(pts, nhan):
    s = "".join(f"\\fill[ink] {f(p)} circle (1.2pt);" for p in pts.values())
    s += "".join(f"\\node[{pos}=1pt] at {f(pts[k])} {{${k}$}};" for k, pos in nhan.items())
    return s


def tikz(body):
    return "\\begin{tikzpicture}[line width=0.8pt, font=\\small]" + body + "\\end{tikzpicture}"


def hang(chu, hinh, h=2.6, rong=0.60):
    return ("\\noindent\\begin{minipage}[t]{%.2f\\linewidth}\\vspace{0pt}%s\\end{minipage}\\hfill"
            "\\begin{minipage}[t]{%.2f\\linewidth}\\vspace{0pt}\\centering"
            "\\adjustbox{width=0.9\\linewidth,max totalheight=%.1fcm}{%s}\\end{minipage}"
            % (rong, chu, 0.97 - rong, h, hinh))


GIUA = "\\par\\vspace{6pt}"
R = 1.2

# ---------- hình mới: kiểu SGK, chữ cái KHÁC đề NB/ví dụ cùng phiếu (Thầy 29/12) ----------
def cung(r, a1, a2):
    return f"\\draw[brand, line width=1.6pt] {f(P(r, a1))} arc ({a1}:{a2}:{r});"


def goc(V, X, Y, r=0.28, kep=False):
    """Cung đánh dấu góc XVY (đơn hoặc kép)."""
    a1 = math.degrees(math.atan2(X[1] - V[1], X[0] - V[0]))
    a2 = math.degrees(math.atan2(Y[1] - V[1], Y[0] - V[0]))
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    if a2 < a1:
        a2 += 360
    s = ""
    for rr in ((r, r + 0.07) if kep else (r,)):
        s += f"\\draw[brand, line width=0.7pt] ($({V[0]:.3f},{V[1]:.3f})+({a1:.1f}:{rr})$) arc ({a1:.1f}:{a2:.1f}:{rr});"
    return s


def h_tam_giac_vuong():
    B, C, A = P(R, 180), P(R, 0), P(R, 115)
    pts = {"A": A, "B": B, "C": C, "O": (0, 0)}
    return tikz(f"\\draw[ink, dashed] (0,0) circle ({R});\\draw[ink] {f(A)}--{f(B)}--{f(C)}--cycle;"
                f"\\draw[brand, line width=1.0pt] {f(B)}--{f(C)};" + vuong(A, B, C)
                + diem(pts, {"A": "above", "B": "left", "C": "right", "O": "below"}))


def h_cung_chan_mot_cung():
    E, F, G, H = P(R, 210), P(R, 330), P(R, 120), P(R, 60)
    pts = {"E": E, "F": F, "G": G, "H": H, "O": (0, 0)}
    return tikz(f"\\draw[ink] (0,0) circle ({R});" + cung(R, 210, 330)
                + f"\\draw[ink] {f(G)}--{f(E)} {f(G)}--{f(F)} {f(H)}--{f(E)} {f(H)}--{f(F)};"
                + goc(G, E, F) + goc(H, E, F)
                + diem(pts, {"E": "below left", "F": "below right", "G": "above left", "H": "above right", "O": "below"}))


def h_nua_duong_tron(a="E", b="F", c="G", chan=None):
    A, B, K = P(R, 180), P(R, 0), P(R, 115)
    pts = {a: A, b: B, c: K, "O": (0, 0)}
    nhan = {a: "left", b: "right", c: "above left", "O": "below"}
    body = (f"\\draw[ink] (0,0) circle ({R});\\draw[brand, line width=1.0pt] {f(A)}--{f(B)};"
            f"\\draw[ink] {f(A)}--{f(K)}--{f(B)};" + vuong(K, A, B))
    if chan:
        H = (K[0], 0.0)
        pts[chan] = H
        nhan[chan] = "below"
        body += f"\\draw[ink, dashed] {f(K)}--{f(H)};" + vuong(H, K, B, 0.12)
    return tikz(body + diem(pts, nhan))


def h_duong_kinh_phu():
    X, Y, Z = P(R, 180), P(R, 0), P(R, 60)
    pts = {"X": X, "Y": Y, "Z": Z, "O": (0, 0)}
    return tikz(f"\\draw[ink] (0,0) circle ({R});\\draw[brand, line width=1.0pt] {f(X)}--{f(Y)};"
                f"\\draw[ink] {f(X)}--{f(Z)}--{f(Y)};" + vuong(Z, X, Y)
                + f"\\node[below=1pt] at (0,-1.25) {{\\scriptsize $XY = 2R$}};"
                + diem(pts, {"X": "left", "Y": "right", "Z": "above right", "O": "below"}))


def h_dong_dang_goc():
    U, V, W = (0.0, 0.0), (1.1, 0.0), (0.35, 0.8)
    k = 1.45
    X, Y, Z = (2.7, 0.0), (2.7 + 1.1 * k, 0.0), (2.7 + 0.35 * k, 0.8 * k)
    pts = {"U": U, "V": V, "W": W, "X": X, "Y": Y, "Z": Z}
    return tikz(f"\\draw[ink] {f(U)}--{f(V)}--{f(W)}--cycle {f(X)}--{f(Y)}--{f(Z)}--cycle;"
                + goc(U, V, W, 0.22) + goc(X, Y, Z, 0.26) + goc(V, W, U, 0.2, True) + goc(Y, Z, X, 0.24, True)
                + diem(pts, {"U": "below left", "V": "below right", "W": "above", "X": "below left", "Y": "below right", "Z": "above"}))


def h_cong_goc():
    """∠xOy = ∠zOt ⇒ ∠xOz = ∠yOt (cùng cộng ∠yOz) — kiểu SGK lớp 6–7."""
    O = (0.0, 0.0)
    L = 1.6
    tia = {"x": 10, "y": 45, "z": 80, "t": 115}
    body = "".join(f"\\draw[ink] (0,0) -- {f(P(L, a))} node[{'right' if a < 60 else 'above'}=1pt] {{${k}$}};" for k, a in tia.items())
    body += goc(O, P(L, 10), P(L, 45), 0.62) + goc(O, P(L, 80), P(L, 115), 0.62)
    body += f"\\draw[ink, line width=0.5pt, dashed] ($(0,0)+(45:1.0)$) arc (45:80:1.0);"
    body += "\\fill[ink] (0,0) circle (1.2pt);\\node[below=1pt] at (0,0) {$O$};"
    return tikz(body)


def h_R_2R():
    M, N = P(R, 180), P(R, 0)
    return tikz(f"\\draw[ink] (0,0) circle ({R});\\draw[brand, line width=1.0pt] {f(M)}--{f(N)};"
                f"\\node[above=0pt] at ({N[0]/2:.3f},0) {{\\scriptsize $R$}};"
                f"\\draw[ink, line width=0.5pt, <->] ({M[0]:.3f},-1.45) -- ({N[0]:.3f},-1.45) node[midway, below=-1pt] {{\\scriptsize đường kính $= 2R$}};"
                f"\\fill[ink] (0,0) circle (1.2pt);\\node[above=1pt] at (0,0) {{$O$}};")


def h_abcd_cung_chan():
    A, B, C, D = P(R, 150), P(R, 210), P(R, 330), P(R, 40)
    pts = {"A": A, "B": B, "C": C, "D": D}
    return tikz(f"\\draw[ink, dashed] (0,0) circle ({R});" + cung(R, 150, 210)
                + f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle {f(D)}--{f(B)} {f(C)}--{f(A)};"
                + goc(D, A, B) + goc(C, A, B)
                + diem(pts, {"A": "above left", "B": "below left", "C": "below right", "D": "above right"}))


def h_abcd_goc_ngoai():
    A, B, C, D = P(R, 125), P(R, 205), P(R, 320), P(R, 45)
    dx, dy = B[0] - A[0], B[1] - A[1]
    n = math.hypot(dx, dy)
    x = (B[0] + dx / n * 0.75, B[1] + dy / n * 0.75)
    pts = {"A": A, "B": B, "C": C, "D": D}
    return tikz(f"\\draw[ink, dashed] (0,0) circle ({R});"
                + f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle {f(B)}--{f(x)};"
                + goc(B, C, x, 0.24) + goc(D, A, C, 0.24)
                + f"\\node[below=1pt] at {f(x)} {{$x$}};"
                + diem(pts, {"A": "above left", "B": "left", "C": "below right", "D": "above right"}))


# ---------- lấy hình cũ ----------
def hinh_cu(text):
    m = re.search(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", text, re.S)
    return m.group(0)


def khoi(d, chi_so):
    st = [s for s in d["stages"] if "Kiến thức" in s.get("title", "")][0]
    return st["blocks"][chi_so]


def duoi(text):
    """Phần sau minipage cuối ([[br]]Lưu ý …) giữ nguyên."""
    i = text.rfind("\\end{minipage}")
    return text[i + len("\\end{minipage}"):] if i >= 0 else ""


def nl(tieu_de, noi_dung):
    return "\\nhanly{" + tieu_de + "}\\par\\vspace{2pt}" + noi_dung


def quy_trinh(b, buoc, duoi_moi=""):
    """Rút gọn khối quy trình: giữ hình cũ, chữ còn các bước ngắn (Thầy 29/12: tổng quát, ngắn gọn)."""
    cu = hinh_cu(b["text"])
    chu = nl("Quy trình.", "\\par\\vspace{1pt}".join(f"\\textbf{{B{k}:}} {x}" for k, x in enumerate(buoc, 1)))
    b["text"] = hang(chu, cu, 2.8) + duoi_moi


def so_do_pp(moi=False, o=None):
    """Sơ đồ phương pháp chung P2–P4 (Thầy 29/12): từ tích ngược về cặp tam giác đồng dạng."""
    o = o or ["Hệ thức\\\\tích", "Tỉ lệ\\\\thức", "Ghép hai\\\\tam giác", "Góc 1: vuông\\\\hoặc chung",
         ("Góc 2: cùng chắn cung\\\\\\textbf{hoặc kẻ đường kính phụ}" if moi else "Góc 2: cùng chắn\\\\cung / cùng phụ"),
         "Đồng dạng\\\\$\\Rightarrow$ tích"]
    s = ("\\begin{tikzpicture}[font=\\scriptsize, b/.style={draw=brand, rounded corners=2pt, fill=brand!8, "
         "inner sep=3pt, align=center, minimum height=0.85cm}]")
    for k, t in enumerate(o):
        dat = "" if k == 0 else f", right=0.32cm of n{k - 1}"
        to = ", fill=brand!25" if (moi and k == 4) else ""
        s += f"\\node[b{to}{dat}] (n{k}) {{{t}}};"
    s += "".join(f"\\draw[-{{Stealth}}, brand] (n{k}) -- (n{k + 1});" for k in range(len(o) - 1))
    return s + "\\end{tikzpicture}"


def phuong_phap(moi=False):
    buoc = [
        "Đổi tích thành tỉ lệ thức: $a \\cdot b = c \\cdot d \\Rightarrow \\dfrac{a}{c} = \\dfrac{d}{b}$ "
        "(bình phương: $a^2 = b \\cdot c \\Rightarrow \\dfrac{a}{b} = \\dfrac{c}{a}$).",
        "Hai đoạn ở tử ghép thành một tam giác, hai đoạn ở mẫu ghép thành tam giác kia.",
        "Tìm cặp góc thứ nhất: ưu tiên góc vuông (đường cao, góc chắn nửa đường tròn) hoặc góc chung, đối đỉnh.",
        ("Tìm cặp góc thứ hai: hai góc nội tiếp cùng chắn một cung (hoặc cùng phụ với một góc). \\textbf{Thiếu góc vuông thì kẻ đường kính phụ}; "
         "cần thì cộng (trừ) góc chung." if moi else
         "Tìm cặp góc thứ hai: hai góc nội tiếp cùng chắn một cung, hoặc hai góc cùng phụ với một góc."),
        "Đồng dạng (g.g) $\\Rightarrow$ tỉ lệ thức $\\Rightarrow$ tích; có đường kính thì thay $2R$; "
        "hai tích cùng bằng một tích thứ ba thì bắc cầu.",
    ]
    return ("{\\centering\\adjustbox{max width=\\linewidth}{" + so_do_pp(moi) + "}\\par}\\vspace{4pt}"
            + "\\par\\vspace{1pt}".join(f"\\textbf{{B{k}:}} {x}" for k, x in enumerate(buoc, 1)))


def sua_p1(d):
    b = khoi(d, 0)
    b["text"] = hang(nl("Tam giác vuông.", "$\\triangle ABC$ vuông tại $A \\Rightarrow A, B, C$ thuộc đường tròn đường kính $BC$."),
                     h_tam_giac_vuong(), 2.3)


def sua_p2(d):
    """Thầy 29/12: bỏ mục 'Chắn hai cung bằng nhau' (đề HKII/vào 10 chỉ 3/138 ý dùng)."""
    b = khoi(d, 0)
    m1 = nl("Cùng chắn một cung.", "Hai góc nội tiếp cùng chắn một cung thì bằng nhau: $\\widehat{EGF} = \\widehat{EHF}$.")
    m3 = nl("Chắn nửa đường tròn.", "Góc nội tiếp chắn nửa đường tròn là góc vuông: $\\widehat{EGF} = 90^\\circ$.")
    b["text"] = hang(m1, h_cung_chan_mot_cung(), 2.3) + GIUA + hang(m3, h_nua_duong_tron(), 2.1)
    b1 = khoi(d, 1)
    b1["title"] = "2. Phương pháp chứng minh hệ thức tích"
    b1["text"] = phuong_phap()


def sua_p3(d):
    """Thầy 29/12: khối 1 = phương pháp chung P2–P3 (nhánh mới: kẻ đường kính phụ);
    khối 2 = hai công cụ mới của buổi (đường kính phụ, cộng/trừ góc chung — Ví dụ 2 cần)."""
    b0 = khoi(d, 0)
    b0["title"] = "1. Phương pháp chứng minh hệ thức tích"
    b0["text"] = phuong_phap(moi=True)
    b = khoi(d, 1)
    b["title"] = "2. Hai công cụ mới"
    m1 = nl("Kẻ đường kính phụ.", "Kẻ đường kính $XY$ qua một đỉnh: $\\widehat{XZY} = 90^\\circ$ (chắn nửa đường tròn) và $XY = 2R$.")
    m2 = nl("Cộng (trừ) góc chung.", "$\\widehat{xOy} = \\widehat{zOt} \\Rightarrow \\widehat{xOz} = \\widehat{yOt}$ (cùng cộng $\\widehat{yOz}$).")
    b["text"] = hang(m1, h_duong_kinh_phu(), 2.2) + GIUA + hang(m2, h_cong_goc(), 2.0)
    # bố cục: hình Ví dụ 2 3.9cm → 3.0cm để khối Vận dụng không nhảy trang (print_gate trắng trang 4)
    for st in d["stages"]:
        for bl in st["blocks"]:
            if bl.get("type") == "noted" and "Ví dụ 2.}" in bl.get("text", ""):
                bl["text"] = bl["text"].replace("max totalheight=3.9cm", "max totalheight=3.0cm", 1)


def chuoi_goc():
    """Chuỗi chuyển góc P4 (Thầy 29/12): góc ở tam giác 1 -> góc trung gian -> góc ở tam giác 2."""
    return ("\\begin{tikzpicture}[font=\\scriptsize, b/.style={draw=brand, rounded corners=2pt, fill=white, "
            "inner sep=3pt, align=center, minimum height=0.8cm}]"
            "\\node[b] (x) {Góc ở\\\\tam giác thứ nhất};"
            "\\node[b, fill=brand!8, right=2.9cm of x] (y) {Góc trung gian\\\\(góc khác của tứ giác)};"
            "\\node[b, right=2.9cm of y] (z) {Góc ở\\\\tam giác thứ hai};"
            "\\draw[-{Stealth}, brand] (x) -- node[above, align=center, text=ink] {tứ giác nội tiếp:\\\\cùng chắn / góc ngoài} (y);"
            "\\draw[-{Stealth}, brand] (y) -- node[above, align=center, text=ink] {$(O)$ hoặc tứ giác\\\\nội tiếp thứ hai} (z);"
            "\\end{tikzpicture}")


def phuong_phap_p4():
    o = ["Hệ thức\\\\tích", "Tỉ lệ\\\\thức", "Ghép hai\\\\tam giác", "Góc 1: chung,\\\\đối đỉnh, vuông",
         "Góc 2: \\textbf{chuyển qua}\\\\\\textbf{tứ giác nội tiếp}", "Đồng dạng\\\\$\\Rightarrow$ tích"]
    so_do = so_do_pp(True, o)
    buoc = [
        "Đổi tích thành tỉ lệ thức; hai đoạn ở tử ghép một tam giác, hai đoạn ở mẫu ghép tam giác kia.",
        "Cặp góc thứ nhất: góc chung, đối đỉnh hoặc góc vuông.",
        "Chọn cặp góc còn lại cần chứng minh bằng nhau: một góc ở mỗi tam giác.",
        "Chuyển góc: tìm tứ giác nội tiếp chứa góc ở tam giác thứ nhất, đổi sang góc khác của tứ giác đó "
        "(hai góc cùng chắn một cung, hoặc góc ngoài bằng góc trong ở đỉnh đối diện). "
        "Chưa phải góc ở tam giác thứ hai thì đổi tiếp qua $(O)$ hoặc tứ giác nội tiếp thứ hai.",
        "Đồng dạng (g.g) $\\Rightarrow$ tỉ lệ thức $\\Rightarrow$ tích; cần thì bắc cầu: $a \\cdot b = c \\cdot d = m \\cdot n$.",
    ]
    return ("{\\centering\\adjustbox{max width=\\linewidth}{" + so_do + "}\\par}\\vspace{4pt}"
            + "\\par\\vspace{1pt}".join(f"\\textbf{{B{k}:}} {x}" for k, x in enumerate(buoc, 1))
            + "\\par\\vspace{5pt}\\nhanly{Chuyển góc (bước B4).}\\par\\vspace{2pt}"
            + "{\\centering\\adjustbox{max width=\\linewidth}{" + chuoi_goc() + "}\\par}")


def sua_p4(d):
    b = khoi(d, 0)
    m1 = nl("Cùng chắn một cung.", "Tứ giác $ABCD$ nội tiếp $\\Rightarrow \\widehat{ADB} = \\widehat{ACB}$ (cùng chắn cung $AB$).")
    m2 = nl("Góc ngoài.", "Góc ngoài của tứ giác nội tiếp bằng góc trong ở đỉnh đối diện: $\\widehat{CBx} = \\widehat{ADC}$.")
    b["text"] = hang(m1, h_abcd_cung_chan(), 2.3) + GIUA + hang(m2, h_abcd_goc_ngoai(), 2.3)
    b1 = khoi(d, 1)
    b1["title"] = "2. Phương pháp chứng minh hệ thức tích"
    b1["text"] = phuong_phap_p4()


def sua_p5(d):
    b = khoi(d, 0)
    cu = hinh_cu(b["text"])
    m1 = nl("Cùng vuông góc.", "$a \\perp c$ và $b \\perp c \\Rightarrow a \\parallel b$.")
    m2 = nl("Nguồn góc vuông.", "Góc chắn nửa đường tròn ($\\widehat{XZY} = 90^\\circ$); đường cao ($ZT \\perp XY$); "
            "đoạn nối tâm với giao điểm hai tiếp tuyến vuông góc với dây nối hai tiếp điểm.")
    b["text"] = hang(m1, cu, 1.9) + GIUA + hang(m2, h_nua_duong_tron("X", "Y", "Z", chan="T"), 2.2)
    quy_trinh(khoi(d, 1), ["Tìm hai góc nội tiếp bằng nhau (cùng chắn một cung).",
                           "Bắc cầu sang góc thứ ba.",
                           "Hai góc ở vị trí đồng vị hoặc so le trong (nêu cát tuyến) $\\Rightarrow$ song song."])


VIEC = {
    "phieu-1-tam-giac-vuong-bon-diem-tu-giac-noi-tiep.json": sua_p1,
    "phieu-2-goc-noi-tiep-dong-dang-he-thuc-tich.json": sua_p2,
    "phieu-3-duong-kinh-phu-goc-noi-tiep-he-thuc-tich.json": sua_p3,
    "phieu-4-tu-giac-noi-tiep-bac-cau-goc-he-thuc-tich.json": sua_p4,
    "phieu-5-on-tap-vuong-goc-song-song.json": sua_p5,
}

if __name__ == "__main__":
    import sys
    if "--p4" in sys.argv:  # chỉ sửa P4 trên seed HIỆN TẠI (không đè P2/P3/P5 đã sửa tay sau đó)
        ten = "phieu-4-tu-giac-noi-tiep-bac-cau-goc-he-thuc-tich.json"
        d = json.loads((SEED / ten).read_text()); sua_p4(d)
        (SEED / ten).write_text(json.dumps(d, ensure_ascii=False, indent=2)); print("đã sửa", ten); sys.exit()
    for ten, ham in VIEC.items():
        luu = LUU / ten.replace(".json", ".truoc-them-hinh.json")
        if not luu.exists():
            shutil.copy(SEED / ten, luu)
        d = json.loads(luu.read_text())
        ham(d)
        (SEED / ten).write_text(json.dumps(d, ensure_ascii=False, indent=2))
        print("đã sửa", ten)
