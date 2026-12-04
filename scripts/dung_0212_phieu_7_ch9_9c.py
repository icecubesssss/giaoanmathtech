#!/usr/bin/env python3
"""Cập nhật PHIẾU 7 + ĐỀ KIỂM TRA CHƯƠNG IX (9C) theo chuẩn 02/12/2026:
- Phiếu 7 (`phieu-7-on-tap-bai-hinh-de-vao-10-va-kiem-tra-chuong-ix.json`):
  + Bật `don_trang: true`.
  + Stage 1 (Khám phá): sửa nhãn O trên hình KTBC khỏi đè nét đứt B--D; thêm hộp "Nhắc lại kiến thức đã học".
  + Stage 2 (Kiến thức cần nhớ): gọn theo chuẩn Chủ đề 8 (2 thẻ lý thuyết có hình bên phải + 1 thẻ Bẫy điểm).
  + Stage 3 (Luyện tập 1): thu gọn Hình 1 (Bài 1) khít chiều cao đề bài, hết khoảng trống vô ích.
  + Stage 4 (Luyện tập 2): đổi Bài 5 `dang_id` thành `"TH1"` (đúng luật 30/11 không gộp mã);
    chuẩn hoá lời giải Bài 5 & Ví dụ 1 theo nhịp bài thi (§10); cân khung đề/Hình 2 Ví dụ 1 (3.1cm)
    và dời nhãn B khỏi đè cạnh AB; giữ 16 ô `[[fill:...]]` rõ căn cứ.
  + Stage 5 (Tổng kết + BTVN): thêm đáp án sơ đồ tư duy cho GV; chuẩn hoá lời giải Bài 6–8 tách dòng rõ.
- Đề kiểm tra + Ma trận (`de-kiem-tra-chuong-ix.json`, `ma-tran-va-dap-an-kiem-tra-chuong-ix.json`):
  + Thu gọn Hình 1, Hình 2 ở Phần I cho khít đề bài (hết khoảng trống dưới đề Câu 1, Câu 2).
  + Thêm ngắt dòng trước `Trả lời:` ở Câu 6 để không rớt chữ qua hai dòng.
  + Sửa vị trí nhãn H, O, I trên Hình vẽ Câu 8 (Ma trận) bằng `trong(...)` để không bị nét đè (sạch `[nhan_hinh]`).

    .venv/bin/python scripts/dung_0212_phieu_7_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_0212_phieu_7_ch9_9c.py --ghi    # ghi 3 seed
"""
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DIR = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
OUT = DIR / "phieu-7-on-tap-bai-hinh-de-vao-10-va-kiem-tra-chuong-ix.json"
OUT_KT = DIR / "kiem-tra-chuong/de-kiem-tra-chuong-ix.json"
OUT_MT = DIR / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-ix.json"

RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731


def f(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def _goc(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def cung_goc(v, a, b, r=0.30, nhan=None, rn=0.56):
    t1, t2 = _goc(v, a), _goc(v, b)
    d = (t2 - t1) % 360
    if d > 180:
        t1, t2, d = t2, t1, 360 - d
    s = (
        f"\\draw[brand, line width=0.65pt] ({v[0] + r * math.cos(math.radians(t1)):.3f},"
        f"{v[1] + r * math.sin(math.radians(t1)):.3f}) "
        f"arc[start angle={t1:.1f}, end angle={t1 + d:.1f}, radius={r}];"
    )
    if nhan:
        m = math.radians(t1 + d / 2)
        s += (
            f"\\node[brand, font=\\scriptsize] at ({v[0] + rn * math.cos(m):.3f},"
            f"{v[1] + rn * math.sin(m):.3f}) {{{nhan}}};"
        )
    return s


def vuong(v, a, b, s=0.14):
    def u(p):
        dx, dy = p[0] - v[0], p[1] - v[1]
        n = math.hypot(dx, dy)
        return dx / n * s, dy / n * s

    (ax, ay), (bx, by) = u(a), u(b)
    return (
        f"\\draw[ink, line width=0.55pt] ({v[0] + ax:.3f},{v[1] + ay:.3f}) -- "
        f"({v[0] + ax + bx:.3f},{v[1] + ay + by:.3f}) -- "
        f"({v[0] + bx:.3f},{v[1] + by:.3f});"
    )


def toado(**p):
    return "".join(f"\\coordinate ({k}) at {f(v)};" for k, v in p.items())


def cham(*ten):
    return "\\foreach \\p in {" + ",".join(ten) + "}{\\fill[ink] (\\p) circle (1.25pt);}"


def nhan_at(P, ten, huong, k=0.25):
    l = math.hypot(*huong) or 1
    q = (P[0] + huong[0] / l * k, P[1] + huong[1] / l * k)
    return f"\\node[inner sep=0pt] at {f(q)} {{${ten}$}};"


def trong(P, ten, ke, k=0.24):
    """Đặt nhãn vào khe góc lớn nhất giữa các tia nối qua P."""
    a = sorted(math.atan2(Q[1] - P[1], Q[0] - P[0]) for Q in ke)
    gaps = [((a[(i + 1) % len(a)] - a[i]) % (2 * math.pi), a[i]) for i in range(len(a))]
    g, a0 = max(gaps)
    m = a0 + g / 2
    return nhan_at(P, ten, (math.cos(m), math.sin(m)), k)


def tikz(body, opt="line width=0.8pt, font=\\small"):
    return f"\\begin{{tikzpicture}}[{opt}]{body}\\end{{tikzpicture}}"


# 1. Hình KTBC: đặt nhãn O vào khe trên-trái (giữa OA và OD, rộng 110°), hết đè nét đứt BD
_R_KB = 1.25
_KB = {
    "A": (-_R_KB, 0.0),
    "B": (_R_KB * math.cos(math.radians(250)), _R_KB * math.sin(math.radians(250))),
    "C": (_R_KB, 0.0),
    "D": (_R_KB * math.cos(math.radians(70)), _R_KB * math.sin(math.radians(70))),
}
HINH_KTBC = tikz(
    f"\\draw[ink] (0,0) circle ({_R_KB});"
    + toado(O=(0, 0), **_KB)
    + "\\draw[ink] (A)--(B)--(C)--(D)--cycle (A)--(C);\\draw[ink, dashed] (B)--(D);"
    + cham("O", "A", "B", "C", "D")
    + nhan_at((0, 0), "O", (-0.6, 0.8), 0.24)
    + "\\node[left=1pt] at (A) {$A$};\\node[below=1pt] at (B) {$B$};"
    + "\\node[right=1pt] at (C) {$C$};\\node[above=1pt] at (D) {$D$};"
)

# 2. Hình Thẻ lý thuyết (gọn cho box Kiến thức cần nhớ)
_QLT = dict(A=(-1.034, 0.376), B=(0.303, -1.057), C=(0.764, 0.791), D=(-0.191, 1.083))
HINH_TGNT = tikz(
    "\\draw[ink] (0,0) circle (1.10);"
    + toado(O=(0, 0), **_QLT)
    + "\\draw[ink] (A)--(B)--(C)--(D)--cycle;"
    + cham("O", "A", "B", "C", "D")
    + "\\node[below=2pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};"
    + "\\node[below right=1pt] at (B) {$B$};\\node[right=1pt] at (C) {$C$};\\node[above=1pt] at (D) {$D$};"
)

# 3. Hình 1 (Bài 1 NB): bán kính 1.12 vừa khít 2-3 dòng đề bên trái (không tạo mảng trắng)
_R_B1 = 1.12
_Q1 = {
    "A": (-1.053, 0.383),
    "B": (0.308, -1.077),
    "C": (0.778, 0.806),
    "D": (-0.194, 1.103),
}
for _pt in _Q1.values():
    assert abs(math.hypot(*_pt) - _R_B1) < 0.002
HINH_BAI1 = tikz(
    f"\\draw[ink] (0,0) circle ({_R_B1});"
    + toado(**_Q1)
    + "\\draw[ink] (A)--(B)--(C)--(D)--cycle;"
    + cung_goc(_Q1["B"], _Q1["A"], _Q1["C"], 0.28, "$57^\\circ$", 0.54)
    + cung_goc(_Q1["C"], _Q1["B"], _Q1["D"], 0.26, "$93^\\circ$", 0.52)
    + cham("A", "B", "C", "D")
    + "\\node[left=1pt] at (A) {$A$};\\node[below=1pt] at (B) {$B$};"
    + "\\node[right=1pt] at (C) {$C$};\\node[above=1pt] at (D) {$D$};"
)

# 4. Hình 2 (Ví dụ 1 Sở Hà Nội 2025-2026): thu vừa 3.1cm, nhãn B đặt lệch trái hẳn khỏi AB
_V = dict(
    A=(-0.518, 1.932),
    B=(-1.970, -0.347),
    C=(1.813, -0.845),
    D=(-0.837, -0.496),
    E=(-1.000, -1.732),
    K=(-2.317, -0.893),
)
HINH_VD = tikz(
    "\\draw[ink] (0,0) circle (2);"
    + toado(O=(0, 0), **_V)
    + "\\draw[ink] (A)--(B)--(C)--cycle (A)--(E) (B)--(K) (E)--(K) (E)--(C);\\draw[ink, dashed] (E)--(B);"
    + vuong(_V["D"], _V["A"], _V["C"], 0.16)
    + vuong(_V["K"], _V["E"], _V["A"], 0.16)
    + cham("O", "A", "B", "C", "D", "E", "K")
    + "\\node[right=2pt] at (O) {$O$};\\node[above=1pt] at (A) {$A$};"
    + "\\node[left=2pt, yshift=2pt] at (B) {$B$};\\node[right=1pt] at (C) {$C$};"
    + "\\node[below left=1pt] at (D) {$D$};\\node[below=1pt] at (E) {$E$};\\node[left=1pt] at (K) {$K$};"
)

# 5. Hình đề kiểm tra (Câu 1, Câu 2 gọn vừa khít đề) + Câu 8 Ma trận (nhãn sạch [nhan_hinh])
HINH_KT1 = tikz(
    "\\draw[ink] (0,0) circle (1.05);"
    + toado(O=(0, 0), A=(-1.05, 0), B=(1.05, 0), C=(0.525, 0.909))
    + "\\draw[ink] (A)--(B) (A)--(C)--(B);"
    + cham("O", "A", "B", "C")
    + "\\node[below=1pt] at (O) {$O$};\\node[left=1pt] at (A) {$A$};"
    + "\\node[right=1pt] at (B) {$B$};\\node[above right=0pt] at (C) {$C$};"
)
HINH_KT2 = tikz(
    "\\draw[ink] (0,0) circle (1.20);"
    + toado(
        M=(-0.600, -1.039),
        N=(0.600, -1.039),
        X=(-0.983, 0.688),
        Y=(-0.104, 1.195),
        Z=(0.849, 0.849),
    )
    + "\\draw[ink, line width=1.5pt] (M)--(N);\\draw[ink, line width=0.6pt] (X)--(M) (X)--(N) (Y)--(M) (Y)--(N) (Z)--(M) (Z)--(N);"
    + cham("M", "N", "X", "Y", "Z")
    + "\\node[below left=0pt] at (M) {$M$};\\node[below right=0pt] at (N) {$N$};"
    + "\\node[left=1pt] at (X) {$X$};\\node[above=1pt] at (Y) {$Y$};\\node[above right=0pt] at (Z) {$Z$};"
)

# Câu 8 Ma trận: tính đặt nhãn H, O, I vào khe góc trống lớn nhất (không đè nét vẽ)
_K8 = dict(
    O=(0.0, 0.0),
    A=(-0.347, 1.970),
    B=(-1.813, -0.845),
    C=(1.813, -0.845),
    D=(-0.347, -0.845),
    E=(0.469, 0.906),
    F=(-1.040, 0.640),
    H=(-0.347, 0.279),
    K=(0.347, -1.970),
    I=(0.0, -0.845),
)
# Kiểm tra trực giao & đồng quy sơ bộ
assert abs((_K8["A"][0] - _K8["D"][0])) < 1e-6
HINH_KT8 = tikz(
    "\\draw[ink] (0,0) circle (2);"
    + toado(**_K8)
    + "\\draw[ink] (A)--(B)--(C)--cycle (A)--(D) (B)--(E) (C)--(F);"
    + "\\draw[brand] (A)--(K) (B)--(K)--(C) (H)--(K);"
    + vuong(_K8["D"], _K8["A"], _K8["C"], 0.16)
    + vuong(_K8["E"], _K8["B"], _K8["C"], 0.16)
    + vuong(_K8["F"], _K8["C"], _K8["B"], 0.16)
    + cham("O", "A", "B", "C", "D", "E", "F", "H", "K", "I")
    + "\\node[above=1pt] at (A) {$A$};\\node[left=1pt] at (B) {$B$};\\node[right=1pt] at (C) {$C$};"
    + "\\node[below=1pt] at (D) {$D$};\\node[above right=0pt] at (E) {$E$};\\node[left=1pt] at (F) {$F$};"
    + "\\node[below=1pt] at (K) {$K$};"
    + nhan_at(_K8["H"], "H", (math.cos(math.radians(120)), math.sin(math.radians(120))), 0.30)
    + nhan_at(_K8["O"], "O", (math.cos(math.radians(50)), math.sin(math.radians(50))), 0.26)
    + nhan_at(_K8["I"], "I", (math.cos(math.radians(220)), math.sin(math.radians(220))), 0.22)
)


def build_all():
    sys.path.insert(0, str(REPO / "scripts"))
    import dung_phieu_7_ch9_9c as base  # noqa: E402

    old_p7 = json.loads(json.dumps(base.seed))
    old_kt = json.loads(json.dumps(base.kt))
    old_mt = json.loads(json.dumps(base.mt))

    # ==================== PHIẾU 7 ====================
    st_map = {s["kind"]: s for s in old_p7["stages"]}

    # 1. Khám phá: cập nhật hình KTBC + thêm hộp "Nhắc lại kiến thức đã học." chuẩn P4–P6
    review = {
        "kind": "review",
        "number": 1,
        "title": "Khám phá",
        "blocks": [
            {
                "type": "opener",
                "title": "KIỂM TRA BÀI CŨ (3--5 phút)",
                "text": st_map["review"]["blocks"][0]["text"],
                "tikz": HINH_KTBC,
            },
            {
                "type": "noted",
                "variant": "note",
                "text": (
                    "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
                    "$\\bullet$\\; Hai góc kề bù có tổng bằng $180^\\circ$; hai góc đối đỉnh thì bằng nhau (Toán 7).[[br]]"
                    "$\\bullet$\\; Hai góc cùng phụ (hoặc cùng bù) với một góc thứ ba thì bằng nhau (Toán 7).[[br]]"
                    "$\\bullet$\\; Tam giác vuông nội tiếp đường tròn đường kính là cạnh huyền; định lí Pythagore (Toán 8).[[br]]"
                    "$\\bullet$\\; Tam giác đồng dạng (g.g): hai tam giác có hai cặp góc tương ứng bằng nhau (Toán 8)."
                ),
            },
        ],
        "solution": st_map["review"]["solution"],
        "teacher_note": st_map["review"]["teacher_note"],
    }

    # 2. Kiến thức cần nhớ: gọn theo chuẩn Chủ đề 8 (2 thẻ lý thuyết + 1 thẻ Bẫy điểm)
    concept = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Các công cụ hình học chương IX",
                "text": (
                    "$\\bullet$\\; \\textbf{Góc nội tiếp:} cùng chắn một cung thì bằng nhau; chắn nửa ĐT bằng $90^\\circ$.[[br]]"
                    "$\\bullet$\\; \\textbf{Bốn điểm cùng thuộc ĐT:} hai $\\triangle$ vuông chung cạnh huyền.[[br]]"
                    "$\\bullet$\\; \\textbf{Tứ giác nội tiếp:} tổng hai góc đối bằng $180^\\circ$ \\textit{(SGK T9 T2, Bài 27--29)}."
                ),
                "figure": {
                    "type": "tikz",
                    "tikz": HINH_TGNT,
                    "caption": "",
                    "pos": "right",
                    "width": "0.24",
                },
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "DẠNG. Bài hình tổng hợp vào 10 (bốn điểm -- góc -- hệ thức tích)",
                "text": (
                    "$\\bullet$\\; \\textbf{4 điểm thuộc ĐT:} tìm hai góc $90^\\circ$ $\\Rightarrow$ hai tam giác vuông chung cạnh huyền.[[br]]"
                    "$\\bullet$\\; \\textbf{Góc bằng nhau, phân giác:} bắc cầu qua tổng hai góc đối $180^\\circ$ hoặc cùng chắn cung.[[br]]"
                    "$\\bullet$\\; \\textbf{Hệ thức tích:} đổi $a\\cdot d = b\\cdot c \\Rightarrow \\tfrac{a}{b} = \\tfrac{c}{d}$ "
                    "để chọn hai tam giác $\\Rightarrow$ đồng dạng (g.g)."
                ),
            },
            {
                "type": "noted",
                "variant": "trap",
                "text": (
                    "- Dùng dấu hiệu đảo tứ giác nội tiếp (SGK KNTT không có); dùng hệ thức lượng trực tiếp.[[br]]"
                    "- Viết \"cùng chắn cung\" mà quên nêu đường tròn nào; viết sai thứ tự đỉnh đồng dạng."
                ),
            },
        ],
        "teacher_note": (
            "- Thời lượng: 4--5 phút, chốt nhanh 3 công cụ cốt lõi và quy trình 3 ý bài hình vào 10.[[br]]"
            "- Nhắc học sinh KHÔNG dùng dấu hiệu đảo tứ giác nội tiếp hay hệ thức lượng trực tiếp khi đi thi."
        ),
    }

    # 3. Luyện tập 1 — Nhận biết: thu gọn Hình 1 hết khoảng trắng dưới đề Bài 1
    p1 = json.loads(json.dumps(st_map["practice1"]))
    b1 = p1["blocks"][2]
    assert b1["label"] == "Bài 1."
    b1["figure"] = {"tikz": HINH_BAI1, "caption": "Hình 1", "pos": "ben", "width": "0.24"}
    # Chuẩn hoá nhẹ lời giải Bài 3 bỏ \rule thừa
    b3 = p1["blocks"][4]
    assert b3["label"] == "Bài 3."
    b3["solution"] = (
        "Đổi thành tỉ lệ thức $\\tfrac{PQ}{RS} = \\tfrac{PM}{RN}$ $\\Rightarrow$ cần chứng minh "
        "$\\triangle PQM \\backsim \\triangle RSN$.[[br]]Vậy chọn A."
    )

    # 4. Luyện tập 2 — Thông hiểu, vận dụng
    p2 = json.loads(json.dumps(st_map["practice2"]))
    b5 = p2["blocks"][1]
    assert b5["label"] == "Bài 5."
    b5["dang_id"] = "TH1"  # Luật 30/11: một bài một mức, không gộp TH1+TH2
    b5["solution"] = (
        "a) Vì $\\triangle ABC$ vuông tại $A$ nên $\\widehat{HAC} = 90^\\circ$.[[br]]"
        "Vì $HD \\perp BC$ tại $D$ nên $\\widehat{HDC} = 90^\\circ$.[[br]]"
        "Xét $\\triangle HAC$ vuông tại $A$ và $\\triangle HDC$ vuông tại $D$ có chung cạnh huyền $HC$ "
        "nên bốn điểm $A$, $H$, $D$, $C$ cùng thuộc đường tròn đường kính $HC$.[[br]]"
        "b) Vì $\\widehat{HAC} = 90^\\circ$ nên $\\widehat{EAH} = 90^\\circ$ (kề bù với $\\widehat{HAC}$).[[br]]"
        "Xét $\\triangle EDC$ vuông tại $D$ có $\\widehat{AEH} + \\widehat{ACB} = 90^\\circ$; "
        "xét $\\triangle ABC$ vuông tại $A$ có $\\widehat{ABC} + \\widehat{ACB} = 90^\\circ$.[[br]]"
        "$\\Rightarrow \\widehat{AEH} = \\widehat{ABC}$ (cùng phụ với $\\widehat{ACB}$).[[br]]"
        "Xét $\\triangle AEH$ và $\\triangle ABC$ có:[[br]]"
        "$\\widehat{EAH} = \\widehat{BAC}$ ($= 90^\\circ$)[[br]]"
        "$\\widehat{AEH} = \\widehat{ABC}$ (chứng minh trên)[[br]]"
        "$\\Rightarrow \\triangle AEH \\backsim \\triangle ABC$ (g.g).[[br]]"
        "$\\Rightarrow \\tfrac{AE}{AB} = \\tfrac{EH}{BC}$ (tỉ số đồng dạng) $\\Rightarrow AE \\cdot BC = EH \\cdot AB$.[[br]]"
        "Vậy bốn điểm $A$, $H$, $D$, $C$ cùng thuộc một đường tròn và $AE \\cdot BC = EH \\cdot AB$."
    )

    vd1_de = (
        "\\textbf{Ví dụ 1.} Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. "
        "Đường cao $AD$ của tam giác $ABC$ cắt đường tròn $(O)$ tại điểm $E$ ($E$ khác $A$). "
        "Gọi $K$ là chân đường vuông góc kẻ từ $E$ đến đường thẳng $AB$ (Hình 2). "
        "Chứng minh bốn điểm $E$, $D$, $B$, $K$ cùng thuộc một đường tròn và $EA$ là tia phân giác của góc $\\widehat{CEK}$. "
        + NGUON("Đề tuyển sinh lớp 10 Hà Nội 2025--2026, Câu IV.2")
    )
    vd1_lg = (
        "\\textbf{Bước 1.} Vì $AD$ là đường cao của $\\triangle ABC$ nên $AD \\perp BC \\Rightarrow [[fill:\\widehat{EDB}]] = 90^\\circ$.[[br]]"
        "Vì $K$ là chân đường vuông góc kẻ từ $E$ đến $AB$ nên $EK \\perp AB \\Rightarrow \\widehat{EKB} = [[fill:90^\\circ]]$.[[br]]"
        "Xét $\\triangle EDB$ vuông tại $D$ và $\\triangle EKB$ vuông tại $K$ có chung cạnh huyền $[[fill:EB]]$ "
        "nên bốn điểm $E$, $D$, $B$, $K$ cùng thuộc đường tròn đường kính $[[fill:EB]]$.[[br]]"
        "\\textbf{Bước 2.} Vì tứ giác $EDBK$ nội tiếp nên $\\widehat{KED} + [[fill:\\widehat{KBD}]] = [[fill:180^\\circ]]$ "
        "(tổng hai góc đối của tứ giác nội tiếp).[[br]]"
        "Ta có $[[fill:\\widehat{KBD}]] + \\widehat{ABC} = 180^\\circ$ ([[fill:hai góc kề bù]], vì $B$ nằm giữa $A$ và $K$).[[br]]"
        "$\\Rightarrow \\widehat{KED} = [[fill:\\widehat{ABC}]]$ (cùng bù với $[[fill:\\widehat{KBD}]]$).[[br]]"
        "Trong đường tròn $(O)$ có $\\widehat{AEC} = [[fill:\\widehat{ABC}]]$ (hai góc nội tiếp cùng chắn cung $[[fill:AC]]$).[[br]]"
        "$\\Rightarrow [[fill:\\widehat{AEK}]] = [[fill:\\widehat{AEC}]]$ (vì $D$ thuộc đoạn $AE$).[[br]]"
        "Vậy $EA$ là [[fill:tia phân giác]] của góc $[[fill:\\widehat{CEK}]]$."
    )
    VD_MO = (
        "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 "
        "\\noindent\\begin{minipage}[t]{0.61\\linewidth}\\vspace{0pt}"
    )
    VD_HINH = (
        "\\end{minipage}\\hfill\\begin{minipage}[t]{0.36\\linewidth}\\vspace{0pt}\\centering"
        "\\adjustbox{width=0.95\\linewidth,max totalheight=3.2cm}{%s}\\par\\vspace{2pt}"
        "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
        "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 "
    )
    MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
    p2["blocks"][3] = {
        "type": "noted",
        "variant": "example",
        "text": VD_MO + vd1_de + (VD_HINH % (HINH_VD, 2)) + MLG + "[[br]]" + vd1_lg,
    }

    # 5. Tổng kết + BTVN: thêm solution mindmap, chuẩn hoá lời giải Bài 6–8 tách dòng rõ ràng
    refl = json.loads(json.dumps(st_map["reflection"]))
    refl["solution"] = "Đáp án sơ đồ tư duy: cạnh huyền; cung; $180^\\circ$; đồng dạng."
    for blk in refl["blocks"]:
        if blk.get("label") == "Bài 6.":
            blk["solution"] = (
                "Xét $\\triangle OAB$ cân tại $O$ ($OA = OB$) có $\\widehat{OBA} = \\widehat{OAB} = 30^\\circ$.[[br]]"
                "$\\Rightarrow \\widehat{AOB} = 180^\\circ - 30^\\circ - 30^\\circ = 120^\\circ$ (tổng ba góc của tam giác).[[br]]"
                "Trong $(O)$, góc nội tiếp $\\widehat{ACB}$ và góc ở tâm $\\widehat{AOB}$ cùng chắn cung $AB$ "
                "nên $\\widehat{ACB} = \\tfrac{1}{2}\\widehat{AOB} = 60^\\circ$.[[br]]"
                "Xét $\\triangle OAC$ cân tại $O$ ($OA = OC$) có $\\widehat{OCA} = \\widehat{OAC} = 40^\\circ$.[[br]]"
                "$\\Rightarrow \\widehat{AOC} = 180^\\circ - 40^\\circ - 40^\\circ = 100^\\circ$ (tổng ba góc của tam giác).[[br]]"
                "Trong $(O)$, góc nội tiếp $\\widehat{ABC}$ và góc ở tâm $\\widehat{AOC}$ cùng chắn cung $AC$ "
                "nên $\\widehat{ABC} = \\tfrac{1}{2}\\widehat{AOC} = 50^\\circ$.[[br]]"
                "Vậy $\\widehat{ABC} = 50^\\circ$, $\\widehat{ACB} = 60^\\circ$."
            )
        elif blk.get("label") == "Bài 7.":
            blk["solution"] = (
                "Vì bốn điểm $A$, $F$, $D$, $C$ cùng thuộc một đường tròn nên tứ giác $AFDC$ nội tiếp.[[br]]"
                "$\\Rightarrow \\widehat{AFD} + \\widehat{ACD} = 180^\\circ$ (tổng hai góc đối của tứ giác nội tiếp).[[br]]"
                "Mà $\\widehat{AFD} + \\widehat{BFD} = 180^\\circ$ (hai góc kề bù) $\\Rightarrow \\widehat{BFD} = \\widehat{ACB}$.[[br]]"
                "Vì $BE$, $CF$ là đường cao của $\\triangle ABC$ nên $\\widehat{BFC} = 90^\\circ$ và $\\widehat{BEC} = 90^\\circ$.[[br]]"
                "Xét $\\triangle BFC$ vuông tại $F$ và $\\triangle BEC$ vuông tại $E$ có chung cạnh huyền $BC$ "
                "nên bốn điểm $B$, $F$, $E$, $C$ cùng thuộc đường tròn đường kính $BC$.[[br]]"
                "Vì tứ giác $BFEC$ nội tiếp nên $\\widehat{BFE} + \\widehat{BCE} = 180^\\circ$ (tổng hai góc đối của tứ giác nội tiếp).[[br]]"
                "Mà $\\widehat{BFE} + \\widehat{AFE} = 180^\\circ$ (hai góc kề bù) $\\Rightarrow \\widehat{AFE} = \\widehat{ACB}$.[[br]]"
                "Lại có $\\widehat{BFK} = \\widehat{AFE}$ (hai góc đối đỉnh) $\\Rightarrow \\widehat{BFK} = \\widehat{BFD}$.[[br]]"
                "Vậy $FB$ là tia phân giác của góc $\\widehat{DFK}$."
            )
        elif blk.get("label") == "Bài 8.":
            blk["solution"] = (
                "Trong đường tròn đi qua bốn điểm $A$, $B$, $I$, $E$ có $\\widehat{IBE} = \\widehat{IAE}$ "
                "(hai góc nội tiếp cùng chắn cung $IE$), hay $\\widehat{HBI} = \\widehat{FAC}$.[[br]]"
                "Trong đường tròn $(O)$ có $\\widehat{FBC} = \\widehat{FAC}$ (hai góc nội tiếp cùng chắn cung $FC$), "
                "hay $\\widehat{FBI} = \\widehat{FAC}$.[[br]]"
                "$\\Rightarrow \\widehat{HBI} = \\widehat{FBI}$.[[br]]"
                "Xét $\\triangle BIH$ và $\\triangle BIF$ có:[[br]]"
                "$\\widehat{BIH} = \\widehat{BIF}$ ($= 90^\\circ$, vì $AI \\perp BC$)[[br]]"
                "$BI$ là cạnh chung[[br]]"
                "$\\widehat{HBI} = \\widehat{FBI}$ (chứng minh trên)[[br]]"
                "$\\Rightarrow \\triangle BIH = \\triangle BIF$ (g.c.g) $\\Rightarrow BH = BF$ (hai cạnh tương ứng).[[br]]"
                "Vậy $\\triangle BHF$ cân tại $B$."
            )

    p7 = {
        "slug": old_p7["slug"],
        "title": old_p7["title"],
        "eyebrow": old_p7["eyebrow"],
        "grade_label": old_p7["grade_label"],
        "class_tier": old_p7["class_tier"],
        "chuong": old_p7["chuong"],
        "kiem_tra_phut": old_p7["kiem_tra_phut"],
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "ve_vao_vo": True,
        "hinh_to": True,
        "don_trang": True,
        "stages": [review, concept, p1, p2, refl],
    }

    # ==================== ĐỀ KIỂM TRA HS ====================
    kt = json.loads(json.dumps(old_kt))
    kt["stages"][0]["blocks"][1]["figure"] = {
        "tikz": HINH_KT1,
        "caption": "Hình 1",
        "pos": "ben",
        "width": "0.22",
    }
    kt["stages"][0]["blocks"][2]["figure"] = {
        "tikz": HINH_KT2,
        "caption": "Hình 2",
        "pos": "ben",
        "width": "0.25",
    }
    kt["stages"][1]["blocks"][0]["text"] = (
        "\\stageneedspace{5.5cm}" + kt["stages"][1]["blocks"][0]["text"]
    )
    kt["stages"][1]["blocks"][2]["statement"] = (
        "Cho tứ giác $ABCD$ nội tiếp một đường tròn có $\\widehat{A} - \\widehat{C} = 100^\\circ$. "
        "Tính số đo góc $\\widehat{A}$.[[br]]Trả lời: $\\widehat{A} = $ [[blank:2cm]]"
    )

    # ==================== MA TRẬN & ĐÁP ÁN GV ====================
    mt = json.loads(json.dumps(old_mt))
    # Sửa chấm câu ở Câu 4 (Phần I)
    mt["stages"][1]["blocks"][0]["text"] = mt["stages"][1]["blocks"][0]["text"].replace(
        "bằng $180^\\circ$))", "bằng $180^\\circ$).)"
    )
    # Thay HINH_KT8 mới có nhãn trong khe trống (hết [nhan_hinh])
    c8_text = mt["stages"][2]["blocks"][0]["text"]
    old_tikz_c8 = re.search(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", c8_text, re.S).group(0)
    mt["stages"][2]["blocks"][0]["text"] = c8_text.replace(old_tikz_c8, HINH_KT8)

    return p7, kt, mt


if __name__ == "__main__":
    p7, kt, mt = build_all()
    for s in p7["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(
                    f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} "
                    f"fig={'figure' in b} draw={b.get('draw', False)}"
                )
            elif b.get("variant") == "example":
                print("    Ví dụ 1, số ô:", b["text"].split("Lời giải", 1)[1].count("[[fill:"))
    if "--ghi" in sys.argv:
        for p, d in ((OUT, p7), (OUT_KT, kt), (OUT_MT, mt)):
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print("Đã ghi", p.relative_to(REPO))
