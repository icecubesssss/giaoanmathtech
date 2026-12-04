#!/usr/bin/env python3
"""Cập nhật PHIẾU 5 ch.IX 9C theo chuẩn 02/12/2026 (khong-cho-trong-vo-ich + gọn lý thuyết + thêm 1 NB):
- Bật don_trang: true, rút gọn Stage 2 (Kiến thức cần nhớ) theo Chủ đề 8 để Luyện tập 1 bắt đầu ngay trang 2.
- Thêm 1 câu NB (Bài 9: hai góc cùng phụ) → 9 NB + 2 TH + 1 VD trên lớp (74′, NB 30%), dời số bài sau lên 10–16.
- Vẽ lại Hình 3 (Ví dụ 2 Mai Dịch) cho thoáng góc C–E–P, cân chiều cao hình cạnh đề ví dụ.

    .venv/bin/python scripts/dung_0212_phieu_5_ch9_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_0212_phieu_5_ch9_9c.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SRC_CU = REPO / "scripts/dung_phieu_5_ch9_9c.py"
OUT = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-5-chung-minh-he-thuc-tich-bang-tam-giac-dong-dang.json"
GEM_P = REPO / "storage/gemini/xong/dung-0112-p5-ch9-9c.json"
CU_TRASH = REPO / "storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/phieu-h-chung-minh-he-thuc-tich-bang-tam-giac-dong-dang-dua-vao-goc-noi-tiep.json"

RULE = "\\rule[-1.2ex]{0pt}{3.7ex}"
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731


def f(p):
    return f"({p[0]:.4f},{p[1]:.4f})"


def pt(a, r=1.5):
    t = math.radians(a)
    return (r * math.cos(t), r * math.sin(t))


def vec(A, B):
    return (B[0] - A[0], B[1] - A[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def foot(P, A, B):
    ax, ay = vec(A, B)
    t = ((P[0] - A[0]) * ax + (P[1] - A[1]) * ay) / (ax * ax + ay * ay)
    return (A[0] + t * ax, A[1] + t * ay), t


def gv(V, U, W, d=0.15):
    def don(P):
        l = math.dist(P, V)
        return ((P[0] - V[0]) / l * d, (P[1] - V[1]) / l * d)
    u, w = don(U), don(W)
    a = (V[0] + u[0], V[1] + u[1])
    b = (a[0] + w[0], a[1] + w[1])
    c = (V[0] + w[0], V[1] + w[1])
    return f"\\draw[brand, line width=0.6pt] {f(a)} -- {f(b)} -- {f(c)};"


def nhan(P, ten, huong, k=0.27):
    l = math.hypot(*huong) or 1
    return f"\\node[inner sep=0pt] at {f((P[0] + huong[0] / l * k, P[1] + huong[1] / l * k))} {{${ten}$}};"


def trong(P, ten, ke, k=0.27):
    """Đặt nhãn vào khe góc lớn nhất giữa các tia từ P tới các điểm kề."""
    a = sorted(math.atan2(Q[1] - P[1], Q[0] - P[0]) for Q in ke)
    gaps = [((a[(i + 1) % len(a)] - a[i]) % (2 * math.pi), a[i]) for i in range(len(a))]
    g, a0 = max(gaps)
    m = a0 + g / 2
    return nhan(P, ten, (math.cos(m), math.sin(m)), k)


def hinh_vd2():
    """Ví dụ 2 (Mai Dịch): A=100°, B=240°, C=320°, P=10° (R=1.5) ⇒ D trên đoạn AC, E trên tia đối CB thoáng rõ."""
    R = 1.5
    O = (0.0, 0.0)
    A, B, C, P = pt(100, R), pt(240, R), pt(320, R), pt(10, R)
    D, tD = foot(P, A, C)
    E, tE = foot(P, B, C)
    assert 0.25 < tD < 0.80 and tE > 1.20 and math.dist(C, E) > 0.50
    assert abs(math.dist(P, D) * math.dist(A, B) - math.dist(P, A) * math.dist(D, E)) < 1e-9
    pts = "".join(f"\\fill[ink] {f(q)} circle (1.2pt);" for q in (O, A, B, C, P, D, E))
    segs = (f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--cycle;"
            f"\\draw[ink, dashed] {f(C)}--{f(E)} {f(P)}--{f(C)};"
            f"\\draw[ink] {f(P)}--{f(D)} {f(P)}--{f(E)} {f(D)}--{f(E)} {f(P)}--{f(A)} {f(P)}--{f(B)};")
    labs = (nhan(O, "O", (-0.8, 0.6), 0.23)
            + nhan(A, "A", (-0.3, 1.0), 0.26)
            + nhan(B, "B", (-0.8, -0.7), 0.26)
            + nhan(C, "C", (0.0, -1.0), 0.26)
            + nhan(P, "P", (1.0, 0.2), 0.26)
            + nhan(D, "D", (math.cos(math.radians(165)), math.sin(math.radians(165))), 0.28)
            + nhan(E, "E", (0.8, -0.7), 0.25))
    return ("\\begin{tikzpicture}[line width=0.8pt, font=\\small]"
            f"\\draw[ink] (0,0) circle ({R});"
            + segs + gv(D, P, A, 0.14) + gv(E, P, C, 0.14) + pts + labs + "\\end{tikzpicture}")


def build_seed():
    # Đọc từ module dựng bản 01/12 để script luôn chạy lại được (idempotent).
    sys.path.insert(0, str(REPO / "scripts"))
    import dung_phieu_5_ch9_9c as base  # noqa: E402
    old = json.loads(json.dumps(base.seed))
    st_map = {s["kind"]: s for s in old["stages"]}

    # 1. Khám phá: giữ nguyên
    review = json.loads(json.dumps(st_map["review"]))

    # 2. Kiến thức cần nhớ: gọn theo chuẩn Chủ đề 8 + P4 (bỏ A./B. và tường thuật dài Bài 27)
    old_fig_goc = st_map["concept"]["blocks"][2]["figure"]
    concept = {
        "kind": "concept",
        "number": 2,
        "title": "Kiến thức cần nhớ",
        "teacher_note": (
            "- Thời lượng: khoảng 7 phút, chốt hai thẻ kiến thức.[[br]]"
            "- Nhắc nhanh hai trường hợp đồng dạng góc -- góc và hai tam giác vuông có một góc nhọn bằng nhau; "
            "cách tìm góc bằng nhau qua góc nội tiếp và tứ giác nội tiếp.[[br]]"
            "- Khắc sâu quy trình 3 bước (Bước 1 đổi tích thành tỉ số ở nháp)."
        ),
        "blocks": [
            {
                "type": "noted",
                "variant": "theory",
                "title": "1. Hai tam giác đồng dạng và góc trong đường tròn",
                "text": (
                    "$\\bullet$\\; \\textbf{Góc -- góc (g.g):} Có hai cặp góc bằng nhau.[[br]]"
                    "$\\bullet$\\; \\textbf{Tam giác vuông:} Có một cặp góc nhọn bằng nhau.[[br]]"
                    "$\\bullet$\\; \\textbf{Góc trong đường tròn:} Cùng chắn một cung thì bằng nhau; "
                    "chắn nửa đường tròn bằng $90^\\circ$; tứ giác nội tiếp có tổng hai góc đối $180^\\circ$."
                ),
                "figure": old_fig_goc,
            },
            {
                "type": "noted",
                "variant": "theory",
                "title": "DẠNG. Chứng minh hệ thức tích bằng hai tam giác đồng dạng",
                "text": (
                    "$\\bullet$\\; \\textbf{Bước 1 (nháp):} Đổi $a \\cdot d = b \\cdot c$ thành "
                    "$\\tfrac{a}{b} = \\tfrac{c}{d}$ để chọn hai tam giác.[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 2:} Tìm hai cặp góc bằng nhau (kèm căn cứ) "
                    "$\\Rightarrow$ đồng dạng (g.g).[[br]]"
                    "$\\bullet$\\; \\textbf{Bước 3:} Viết đúng thứ tự đỉnh $\\Rightarrow$ tỉ số cạnh $\\Rightarrow$ nhân chéo."
                ),
            },
            {
                "type": "noted",
                "variant": "trap",
                "text": (
                    "- Viết sai thứ tự đỉnh hai tam giác đồng dạng nên lập sai tỉ số.[[br]]"
                    "- Thấy đường kính mà quên góc nội tiếp chắn nửa đường tròn bằng $90^\\circ$.[[br]]"
                    "- Viết \"cùng chắn cung\" mà không nêu thuộc đường tròn nào."
                ),
            },
        ],
    }

    # 3. Luyện tập 1 — Nhận biết (9 câu: giữ Bài 1–8, thêm Bài 9 hai góc cùng phụ)
    old_p1 = st_map["practice1"]["blocks"]
    nb_old = [json.loads(json.dumps(b)) for b in old_p1 if b["type"] == "problem"]
    for b in nb_old:
        if b["label"] == "Bài 1.":
            b["figure"]["width"] = "0.24"
        elif b["label"] == "Bài 3.":
            b["statement"] = "[NB] Muốn chứng minh $AB \\cdot AC = AD \\cdot AE$, chọn cặp tam giác nào đồng dạng?"
        elif b["label"] == "Bài 4.":
            b["options"] = [
                "chỉ có một cặp góc bằng nhau",
                "hai cạnh tương ứng bằng nhau",
                "một cặp góc và cạnh bằng nhau",
                "hai cặp góc tương ứng bằng nhau",
            ]
            b["solution"] = (
                "Hai tam giác đồng dạng theo trường hợp góc – góc khi có hai cặp góc tương ứng bằng nhau."
                "[[br]]Vậy chọn D."
            )
        elif b["label"] == "Bài 5.":
            b["options"] = [
                "một cạnh góc vuông bằng nhau",
                "một cặp góc nhọn bằng nhau",
                "chu vi bằng nhau",
                "cạnh huyền bằng nhau",
            ]
        elif b["label"] == "Bài 7.":
            b["dung_sai"] = [
                "Đường kính $MN$ của $(O)$, $P \\in (O)$ ($P$ khác $M, N$) $\\Rightarrow \\widehat{MPN} = 90^\\circ$."
            ]
    nb9 = {
        "type": "problem",
        "label": "Bài 9.",
        "level": 1,
        "tier": "onclass",
        "dang_id": "NB11",
        "statement": (
            "[NB] Hai góc nhọn $\\widehat{x}$, $\\widehat{y}$ cùng phụ với góc $\\widehat{z}$. Khẳng định nào đúng?"
        ),
        "solution": (
            "Vì $\\widehat{x} + \\widehat{z} = 90^\\circ$ và $\\widehat{y} + \\widehat{z} = 90^\\circ$ "
            "nên $\\widehat{x} = \\widehat{y}$ (hai góc cùng phụ với góc $\\widehat{z}$).[[br]]Vậy chọn B."
        ),
        "options": [
            "$\\widehat{x} + \\widehat{y} = 90^\\circ$",
            "$\\widehat{x} = \\widehat{y}$",
            "$\\widehat{x} + \\widehat{y} = 180^\\circ$",
            "$\\widehat{x} = 2\\widehat{y}$",
        ],
        "answer": "B",
    }
    st1 = {
        "kind": "practice1",
        "number": 3,
        "title": "Luyện tập 1 — Nhận biết",
        "teacher_note": (
            "- Thời lượng: khoảng 22 phút, HS làm nhanh Bài 1--9 và GV chữa miệng.[[br]]"
            "- Bài 2, 3, 6 luyện ba chiều biến đổi giữa hai tam giác đồng dạng và hệ thức tích (dùng cho Bài 11, 12).[[br]]"
            "- Bài 4, 5, 7, 8, 9 ôn các căn cứ chứng minh hai cặp góc bằng nhau (dùng trực tiếp ở Bài 10--12)."
        ),
        "blocks": [
            {
                "type": "para",
                "text": "\\textbf{Đích của buổi học:} Bài 12 --- chứng minh $AB \\cdot AC = AK \\cdot AD$ với $AK$ là đường kính, "
                        "$AD$ là đường cao, bằng hai tam giác đồng dạng.",
            },
            {"type": "para", "variant": "heading", "text": "Nhận biết"},
            *nb_old,
            nb9,
        ],
    }

    # 4. Luyện tập 2 — Thông hiểu, vận dụng (cân chiều cao hình ví dụ, sửa Hình 3 VD2, dời số Bài 10–12)
    old_p2 = st_map["practice2"]["blocks"]
    vd1 = json.loads(json.dumps(old_p2[1]))
    # Cân khung đề/hình Ví dụ 1 cho khít chiều cao đề (5 dòng, khớp Hình 2)
    vd1["text"] = (
        vd1["text"]
        .replace(
            "Cho đường tròn $(O)$ có dây cung $AB$ cố định ($AB$ không phải là đường kính). Kẻ đường kính $IK$ vuông góc với $AB$ tại $N$ sao cho điểm $I$ thuộc cung lớn $AB$. Lấy điểm $M$ bất kì trên cung lớn $AB$, kẻ $MK$ cắt $AB$ tại $D$. Hai đường thẳng $IM$ và $AB$ cắt nhau tại $C$",
            "Cho đường tròn $(O)$ có dây $AB$ cố định ($AB$ không là đường kính). Kẻ đường kính $IK \\perp AB$ tại $N$ ($I$ thuộc cung lớn $AB$). Lấy $M$ bất kì trên cung lớn $AB$, $MK$ cắt $AB$ tại $D$; $IM$ và $AB$ cắt nhau tại $C$",
        )
        .replace("\\begin{minipage}[t]{0.58\\linewidth}", "\\begin{minipage}[t]{0.67\\linewidth}")
        .replace("\\begin{minipage}[t]{0.39\\linewidth}", "\\begin{minipage}[t]{0.30\\linewidth}")
        .replace("max totalheight=4.6cm", "max totalheight=2.2cm")
    )

    b10 = json.loads(json.dumps(old_p2[2]))
    b10["label"] = "Bài 10."

    b11 = json.loads(json.dumps(old_p2[3]))
    b11["label"] = "Bài 11."

    vd2 = json.loads(json.dumps(old_p2[5]))
    old_tikz_vd2 = re.search(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", vd2["text"], re.S).group(0)
    vd2["text"] = (
        vd2["text"]
        .replace(old_tikz_vd2, hinh_vd2())
        .replace("\\begin{minipage}[t]{0.58\\linewidth}", "\\begin{minipage}[t]{0.63\\linewidth}")
        .replace("\\begin{minipage}[t]{0.39\\linewidth}", "\\begin{minipage}[t]{0.34\\linewidth}")
        .replace("max totalheight=4.6cm", "max totalheight=2.6cm")
        .replace("Đường tròn $(O)$: $\\widehat{PCA} = \\widehat{PBA}$",
                 "Đường tròn $(O)$: $\\widehat{PCA} = [[fill:\\widehat{PBA}]]$")
        .replace("Đường tròn ngoại tiếp tứ giác $PDEC$: $\\widehat{PDE} = \\widehat{PCE}$ (cùng chắn cung $[[fill:PE]]$) nên $\\widehat{PDE} = [[fill:\\widehat{PAB}]]$ (2).",
                 "Đường tròn $(PDEC)$: $\\widehat{PDE} = \\widehat{PCE}$ (cùng chắn cung $[[fill:PE]]$) nên $\\widehat{PDE} = [[fill:\\widehat{PAB}]]$ (2).")
    )

    b12 = json.loads(json.dumps(old_p2[6]))
    b12["label"] = "Bài 12."
    b12["solution"] = b12["solution"].replace(
        "$\\widehat{ABD} = \\widehat{AKC}$ (hai góc nội tiếp cùng chắn cung $AC$ của $(O)$).",
        "$\\widehat{ABC} = \\widehat{AKC}$ (hai góc nội tiếp cùng chắn cung $AC$ của $(O)$), "
        "hay $\\widehat{ABD} = \\widehat{AKC}$ ($D$ thuộc cạnh $BC$).",
    )

    st2 = {
        "kind": "practice2",
        "number": 4,
        "title": "Luyện tập 2 — Thông hiểu, vận dụng",
        "teacher_note": (
            "- Ví dụ 1 làm mẫu cho Bài 10--11 (dùng góc nội tiếp chắn nửa đường tròn và góc chung/cùng phụ).[[br]]"
            "- Ví dụ 2 làm mẫu cho Bài 12 (bắc cầu góc qua tứ giác nội tiếp và góc nội tiếp).[[br]]"
            "- Bài 10--12 học sinh tự vẽ hình vào vở và trình bày lời giải đầy đủ như đi thi."
        ),
        "blocks": [
            {"type": "para", "variant": "heading", "text": "Thông hiểu"},
            vd1,
            b10,
            b11,
            {"type": "para", "variant": "heading", "text": "Vận dụng"},
            vd2,
            b12,
        ],
    }

    # 5. Tổng kết + BTVN (dời Bài 13–16)
    refl = json.loads(json.dumps(st_map["reflection"]))
    refl["teacher_note"] = (
        "Dành 2 phút hoàn thành sơ đồ tư duy cuối buổi để hệ thống các bước chứng minh. "
        "Giao phiếu BTVN gồm Bài 13--16 (khoảng 40 phút); nhắc học sinh tự vẽ hình Bài 15, 16 vào vở."
    )
    for b in refl["blocks"]:
        if b["type"] == "problem":
            num = int(b["label"].split()[1].rstrip("."))
            b["label"] = f"Bài {num + 1}."

    seed = {
        "slug": old["slug"],
        "title": old["title"],
        "eyebrow": old["eyebrow"],
        "grade_label": old["grade_label"],
        "class_tier": old["class_tier"],
        "chuong": old["chuong"],
        "btvn_phieu_rieng": True,
        "luat_16_11": True,
        "luat_30_11": True,
        "ve_vao_vo": True,
        "hinh_to": True,
        "don_trang": True,
        "stages": [review, concept, st1, st2, refl],
    }
    return seed


if __name__ == "__main__":
    seed = build_seed()
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} fig={'figure' in b} draw={b.get('draw', False)}")
            elif b.get("variant") == "example":
                t = b["text"]
                print("   ", re.search(r"Ví dụ \d+", t).group(0), "ô:", t.split("Lời giải", 1)[1].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
