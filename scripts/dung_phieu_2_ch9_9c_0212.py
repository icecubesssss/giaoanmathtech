#!/usr/bin/env python3
"""Dựng PHIẾU 2 ch.IX 9C theo khung Thầy chốt 02/12/2026: Tứ giác nội tiếp — tính góc (tổng hai góc đối,
góc ngoài) + nhận biết bằng tổng hai góc đối bù nhau. Song song đã chuyển P4.

Khung + chữ: scripts/gemini/viec_0212_p2_ch9_9c.py → storage/gemini/xong/dung-0212-p2-ch9-9c.json.
Hình TikZ: Claude dựng ở đây (toạ độ tính theo cung, đúng số đo ghi trên hình).
Bản cũ (01/12, còn song song): storage/thung-rac/2026-12-02-ch9-p2/.

    .venv/bin/python scripts/dung_phieu_2_ch9_9c_0212.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_2_ch9_9c_0212.py --ghi    # ghi seed
"""
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CU = REPO / "storage/thung-rac/2026-12-02-ch9-p2/phieu-2-tu-giac-noi-tiep.json"
GEM = REPO / "storage/gemini/xong/dung-0212-p2-ch9-9c.json"
OUT = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-2-tu-giac-noi-tiep.json"
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"

sys.path.insert(0, str(REPO / "scripts/gemini"))
from viec_0212_p2_ch9_9c import DE, KHUNG  # noqa: E402

# ------------------------------------------------------------------ hình
R = 1.4


def tron(deg, r=R):
    a = math.radians(deg)
    return (r * math.cos(a), r * math.sin(a))


def f(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def cong(P, Q1, Q2, r=0.3, style="brand"):
    """Cung đánh dấu góc Q1-P-Q2 (phía trong góc)."""
    a1 = math.degrees(math.atan2(Q1[1] - P[1], Q1[0] - P[0]))
    a2 = math.degrees(math.atan2(Q2[1] - P[1], Q2[0] - P[0]))
    d = (a2 - a1) % 360
    if d > 180:
        a1, d = a2, 360 - d
    s = (P[0] + r * math.cos(math.radians(a1)), P[1] + r * math.sin(math.radians(a1)))
    return f"\\draw[{style}] {f(s)} arc ({a1:.2f}:{a1 + d:.2f}:{r});"


def nhan_goc(P, Q1, Q2, text, r=0.55):
    a1 = math.atan2(Q1[1] - P[1], Q1[0] - P[0])
    a2 = math.atan2(Q2[1] - P[1], Q2[0] - P[0])
    m = math.atan2(math.sin(a1) + math.sin(a2), math.cos(a1) + math.cos(a2))
    q = (P[0] + r * math.cos(m), P[1] + r * math.sin(m))
    return f"\\node[brand, font=\\scriptsize, inner sep=0pt] at {f(q)} {{{text}}};"


def vuong(P, Q1, Q2, s=0.16):
    def u(Q):
        d = math.hypot(Q[0] - P[0], Q[1] - P[1])
        return ((Q[0] - P[0]) / d * s, (Q[1] - P[1]) / d * s)
    a, b = u(Q1), u(Q2)
    p1 = (P[0] + a[0], P[1] + a[1])
    p2 = (P[0] + a[0] + b[0], P[1] + a[1] + b[1])
    p3 = (P[0] + b[0], P[1] + b[1])
    return f"\\draw[ink] {f(p1)} -- {f(p2)} -- {f(p3)};"


def nhan(P, ten, huong):
    return f"\\node[{huong}=1pt] at {f(P)} {{${ten}$}};"


def cham(*ps):
    return " ".join(f"\\fill[ink] {f(p)} circle (1.2pt);" for p in ps)


def keo(P, Q, t):
    """Điểm trên tia PQ cách P một đoạn t·|PQ| (t>1 là kéo dài quá Q)."""
    return (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))


def giao(P1, P2, Q1, Q2):
    x1, y1 = P1; x2, y2 = P2; x3, y3 = Q1; x4, y4 = Q2
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def tikz(*dong):
    return "\\begin{tikzpicture}[line width=0.8pt, font=\\small]\n  " + "\n  ".join(dong) + "\n\\end{tikzpicture}"


O = (0.0, 0.0)


def hinh_the1():  # tứ giác nội tiếp + tia Cx (góc ngoài)
    A, B, C, D = tron(115), tron(205), tron(295), tron(15)
    x = keo(B, C, 1.55)
    return tikz(f"\\draw[ink] {f(O)} circle ({R});", f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle;",
                f"\\draw[ink] {f(C)}--{f(x)};", cong(A, B, D), cong(C, D, x), f"\\draw[brand] {f(keo(A, B, 0))};",
                cham(O, A, B, C, D), nhan(O, "O", "below"), nhan(A, "A", "above left"), nhan(B, "B", "left"),
                nhan(C, "C", "below"), nhan(D, "D", "right"), nhan(x, "x", "right"))


def hinh_the2():  # hai góc đối vuông, đường tròn đường kính BD
    B, D = tron(180), tron(0)
    A, C = tron(110), tron(-60)
    return tikz(f"\\draw[ink, dashed] {f(O)} circle ({R});", f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle;",
                f"\\draw[ink, dashed] {f(B)}--{f(D)};", vuong(A, B, D), vuong(C, B, D), cham(O, A, B, C, D),
                nhan(O, "O", "below"), nhan(A, "A", "above"), nhan(B, "B", "left"), nhan(C, "C", "below"), nhan(D, "D", "right"))


def hinh_bai2():  # Câu 11 Chủ đề 8: ABC = 105°
    A, B, C, D = tron(130), tron(60), tron(-30), tron(220)  # cung ADC không chứa B = 210° ⇒ ∠B = 105°
    return tikz(f"\\draw[ink] {f(O)} circle ({R});", f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle;",
                cham(O, A, B, C, D), nhan(O, "O", "below"), nhan(A, "A", "above left"), nhan(B, "B", "above right"),
                nhan(C, "C", "right"), nhan(D, "D", "below left"), cong(B, A, C), nhan_goc(B, A, C, "$105^\\circ$", 0.6))


def hinh_bai4():  # góc ngoài: BAD = 80°
    A, B, C, D = tron(100), tron(190), tron(275), tron(350)  # cung BCD = 160° ⇒ ∠BAD = 80°
    x = keo(B, C, 1.6)
    return tikz(f"\\draw[ink] {f(O)} circle ({R});", f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle;",
                f"\\draw[ink] {f(C)}--{f(x)};", cham(O, A, B, C, D), nhan(O, "O", "above"), nhan(A, "A", "above"),
                nhan(B, "B", "left"), nhan(C, "C", "below left"), nhan(D, "D", "right"), nhan(x, "x", "right"),
                cong(A, B, D), nhan_goc(A, B, D, "$80^\\circ$", 0.62), cong(C, D, x, 0.25), nhan_goc(C, D, x, "?", 0.62))


def hinh_bai5():  # tam giác ABC, B = 60°, C = 80°, đường cao BE, CF
    B, C = (0.0, 0.0), (3.0, 0.0)
    # A: góc B = 60, góc C = 80
    A = giao(B, (math.cos(math.radians(60)), math.sin(math.radians(60))),
             C, (3 + math.cos(math.radians(100)), math.sin(math.radians(100))))

    def chan(P, Q1, Q2):
        dx, dy = Q2[0] - Q1[0], Q2[1] - Q1[1]
        t = ((P[0] - Q1[0]) * dx + (P[1] - Q1[1]) * dy) / (dx * dx + dy * dy)
        return (Q1[0] + t * dx, Q1[1] + t * dy)
    E, F = chan(B, A, C), chan(C, A, B)
    return tikz(f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--cycle;", f"\\draw[ink] {f(B)}--{f(E)} {f(C)}--{f(F)} {f(E)}--{f(F)};",
                vuong(E, B, C), vuong(F, C, B), cham(A, B, C, E, F),
                nhan(A, "A", "above"), nhan(B, "B", "below left"), nhan(C, "C", "below right"),
                nhan(E, "E", "right"), nhan(F, "F", "left"),
                cong(B, A, C, 0.28), cong(C, A, B, 0.22), cong(C, A, B, 0.27))


def hinh_vd1():  # SGK Ví dụ 2 Bài 29 — dùng lại hình phiếu cũ (đã soát số đo)
    cu = json.loads(CU.read_text(encoding="utf-8"))
    for s in cu["stages"]:
        for b in s["blocks"]:
            if b.get("variant") == "example" and "Ví dụ 2." in b["text"]:
                return re.search(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", b["text"], re.S).group(0)
    raise SystemExit("không thấy hình Ví dụ 2 cũ")


def hinh_vd2():  # hình thang cân
    A, B, C, D = (-0.8, 1.3), (0.8, 1.3), (1.6, 0.0), (-1.6, 0.0)

    def tick(P, Q):
        m = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
        dx, dy = Q[0] - P[0], Q[1] - P[1]
        L = math.hypot(dx, dy)
        n = (-dy / L * 0.09, dx / L * 0.09)
        return f"\\draw[ink] {f((m[0] - n[0], m[1] - n[1]))}--{f((m[0] + n[0], m[1] + n[1]))};"
    return tikz(f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle;", tick(A, D), tick(B, C), cham(A, B, C, D),
                nhan(A, "A", "above left"), nhan(B, "B", "above right"), nhan(C, "C", "below right"), nhan(D, "D", "below left"))


def hinh_vd3():  # Chủ đề 8 Ví dụ 3: cung AB 40, BC 130, CD 120, DA 70
    A, B, C, D = tron(10), tron(-30), tron(200), tron(80)
    E = giao(C, D, B, A)
    F = giao(C, B, D, A)
    return tikz(f"\\draw[ink] {f(O)} circle ({R});", f"\\draw[ink] {f(A)}--{f(B)}--{f(C)}--{f(D)}--cycle;",
                f"\\draw[ink] {f(D)}--{f(E)}--{f(A)} {f(B)}--{f(F)}--{f(A)};", cham(O, A, B, C, D, E, F),
                nhan(O, "O", "below"), nhan(A, "A", "left"), nhan(B, "B", "below"), nhan(C, "C", "left"),
                nhan(D, "D", "above"), nhan(E, "E", "right"), nhan(F, "F", "right"),
                cong(E, D, A, 0.45), nhan_goc(E, D, A, "$30^\\circ$", 1.35), cong(F, B, A, 0.45), nhan_goc(F, B, A, "$40^\\circ$", 0.85))


# ------------------------------------------------------------------ ráp
def gem():
    g = json.loads(GEM.read_text(encoding="utf-8"))
    g = g.get("ket_qua") or g
    # Claude soát 02/12: Bài 12 phải nêu vì sao góc của tam giác được gọi theo tên góc tứ giác
    for b in g["bai"]:
        if b["label"] == "Bài 12.":
            for a, c in (("Xét $\\triangle ADE$ có", "Xét $\\triangle ADE$ ($B$ thuộc đoạn $AE$, $C$ thuộc đoạn $DE$) có"),
                         ("Xét $\\triangle ABF$ có", "Xét $\\triangle ABF$ ($D$ thuộc đoạn $AF$, $C$ thuộc đoạn $BF$) có")):
                assert a in b["solution"], a
                b["solution"] = b["solution"].replace(a, c)
        b["solution"] = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", b["solution"])
    for v in g["vi_du"]:
        v["solution"] = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", v["solution"]).strip()
    for t in g["the"]:
        t["text"] = re.sub(r"\s*\[\[br\]\]\s*", "[[br]]", t["text"]).strip()
    return g


NGUON = {
    "sgk-9.18": "SGK Toán 9 tập hai, Bài 29, Bài tập 9.18",
    "tl-cd8-22-tr70": "Tài liệu Chủ đề 8, Bài tập tự luyện, Câu 11, tr.70",
    "sgk-9.38": "SGK Toán 9 tập hai, Bài tập cuối chương IX, Câu 9.38",
    "sgk-b29-lt1": "SGK Toán 9 tập hai, Bài 29, Luyện tập 1b",
    "tl-tgnt-28-tr7": "Tài liệu Mathtech — Tứ giác nội tiếp, Dạng 3, Ví dụ 1",
    "sgk-b29-vd2": "SGK Toán 9 tập hai, Bài 29, Ví dụ 2",
    "tl-tgnt-8-tr3": "Tài liệu Mathtech — Tứ giác nội tiếp, Dạng 1, Bài 6",
    "tl-tgnt-47-tr10": "Tài liệu Mathtech — Tứ giác nội tiếp, Dạng 3, Bài 15a",
    "tl-cd8-35-tr72": "Tài liệu Chủ đề 8, Bài tập tự luận, Bài 9a, tr.72",
    "tl-cd8-3-tr65": "Tài liệu Chủ đề 8, Dạng 2, Ví dụ 3, tr.65",
    "sgk-9.32": "SGK Toán 9 tập hai, Luyện tập chung, Bài tập 9.32",
    "tl-cd8-25-tr70": "Tài liệu Chủ đề 8, Bài tập tự luyện, Câu 14, tr.70",
    "tl-tgnt-7-tr3": "Tài liệu Mathtech — Tứ giác nội tiếp, Dạng 1, Bài 5a",
    "tl-tgnt-9-tr3": "Tài liệu Mathtech — Tứ giác nội tiếp, Dạng 1, Bài 7a",
    "gk1-chu-van-an-2026-4.2": "Kiểm tra tháng 10 THCS Chu Văn An (Yên Sở), 2026--2027, Đề 2, Bài 4.2a",
}
HINH_BAI = {"Bài 2.": (hinh_bai2, "Hình 1"), "Bài 4.": (hinh_bai4, "Hình 2"), "Bài 5.": (hinh_bai5, "Hình 3")}
HINH_VD = {"Ví dụ 1": (hinh_vd1, "Hình 4", "3.6cm"), "Ví dụ 2": (hinh_vd2, "Hình 5", "2.6cm"), "Ví dụ 3": (hinh_vd3, "Hình 6", "3.8cm")}
MUC = {"NB": 1, "TH": 2, "VD": 3}


def build_seed():
    g = gem()
    GB = {b["label"]: b for b in g["bai"]}
    GV = {v["label"]: v for v in g["vi_du"]}
    cu = json.loads(CU.read_text(encoding="utf-8"))
    st = {s["kind"]: s for s in cu["stages"]}
    dem = {"NB": 0, "TH": 0, "VD": 0}

    def bai(lab, muc, kieu, ma, tier):
        x = GB[lab]
        dem[muc] += 1
        s = x["statement"].strip()
        if ma:
            s += f" [[nguon:{NGUON[ma]}]]"
        b = {"type": "problem", "label": lab, "level": MUC[muc], "tier": tier, "dang_id": f"{muc}{dem[muc]}",
             "statement": s, "solution": x["solution"]}
        if kieu == "tn":
            b["options"], b["answer"] = x["options"], x["answer"]
        elif kieu == "ds":
            b["dung_sai"], b["answer"] = x["dung_sai"], x["answer"]
        elif kieu == "tl" and lab != "Bài 16.":
            b["draw"] = True
        if lab in HINH_BAI:
            fn, cap = HINH_BAI[lab]
            b["figure"] = {"tikz": fn(), "caption": cap, "pos": "ben", "width": "0.34"}
            b["figure_given"] = True
        return b

    def vidu(lab, ma):
        x = GV[lab]
        fn, cap, cao = HINH_VD[lab]
        so = lab.split()[-1]
        de = (f"\\textbf{{Ví dụ {so}.}} {x['de'].strip()} [[nguon:{NGUON[ma]}]]")
        text = ("\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.60\\linewidth}"
                f"\\vspace{{0pt}}{de}\\end{{minipage}}\\hfill\\begin{{minipage}}[t]{{0.37\\linewidth}}\\vspace{{0pt}}\\centering"
                f"\\adjustbox{{max width=0.95\\linewidth,max totalheight={cao}}}{{{fn()}}}\\par\\vspace{{2pt}}"
                f"{{\\sffamily\\scriptsize\\itshape\\color{{muted}}{cap}}}\\end{{minipage}}\\par\\smallskip "
                "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 " + MLG + "[[br]]" + x["solution"].strip())
        return {"type": "noted", "variant": "example", "text": text}

    K = {k[0]: k for k in KHUNG}

    def B(lab, tier="onclass"):
        _, muc, kieu, ma, _ = K[lab]
        return bai(lab, muc, kieu, ma, tier)

    H = lambda t: {"type": "para", "variant": "heading", "text": t}  # noqa: E731

    # Khám phá: giữ KTBC dẫn vào định lí, bỏ hộp nhắc song song (song song sang P4)
    review = json.loads(json.dumps(st["review"]))
    review["blocks"] = [b for b in review["blocks"] if b["type"] == "opener"]
    review["teacher_note"] = review["teacher_note"].split(" Hộp nhắc lại song song")[0]

    the = g["the"]
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": g["gv"]["concept"], "blocks": [
        {"type": "noted", "variant": "theory", "title": the[0]["title"], "text": the[0]["text"],
         "figure": {"tikz": hinh_the1(), "caption": "", "pos": "right"}},
        {"type": "noted", "variant": "theory", "title": the[1]["title"], "text": the[1]["text"],
         "figure": {"tikz": hinh_the2(), "caption": "", "pos": "right"}},
        {"type": "noted", "variant": "theory", "title": the[2]["title"], "text": the[2]["text"]},
        {"type": "noted", "variant": "theory", "title": the[3]["title"], "text": the[3]["text"]},
    ]}
    p1 = [{"type": "para", "text": g["dich"]}, H("Nhận biết")] + [B(f"Bài {i}.") for i in range(1, 10)]
    p2 = [H("Thông hiểu"), vidu("Ví dụ 1", "sgk-b29-vd2"), B("Bài 10."), vidu("Ví dụ 2", "tl-tgnt-47-tr10"), B("Bài 11."),
          H("Vận dụng"), vidu("Ví dụ 3", "tl-cd8-3-tr65"), B("Bài 12.")]
    st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "teacher_note": g["gv"]["practice1"], "blocks": p1}
    st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "teacher_note": g["gv"]["practice2"], "blocks": p2}
    refl = {"kind": "reflection", "number": 5, "title": "Tổng kết", "teacher_note": g["gv"]["reflection"],
            "solution": "Đáp án sơ đồ tư duy: $180^\\circ$ · góc trong ở đỉnh đối diện · $180^\\circ$ · $90^\\circ$.",
            "blocks": [
                {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": "Tứ giác nội tiếp", "branches": [
                    {"label": "Tính góc", "children": [{"label": "Tổng hai góc đối bằng [[blank:1.3cm]]"},
                                                       {"label": "Góc ngoài bằng [[blank:2.6cm]]"}]},
                    {"label": "Nhận biết", "children": [{"label": "Hai góc đối có tổng [[blank:1.3cm]]"},
                                                        {"label": "Hai góc đối cùng bằng [[blank:1.3cm]]"}]}]},
                {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}]
            + [B(f"Bài {i}.", "btvn") for i in range(13, 19)]}
    return {
        "slug": OUT.stem, "title": "Bài 29. Tứ giác nội tiếp", "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 2",
        "grade_label": cu["grade_label"], "class_tier": "C", "chuong": cu["chuong"],
        "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True,
        "stages": [review, concept, st1, st2, refl],
    }


# ================================================================== BẢN b (Thầy sửa 02/12 sau báo cáo bản 1)
# Bỏ dấu hiệu đảo (SGK không có), bỏ bài PT ẩn x (sgk-9.32, Chủ đề 8 Ví dụ 3), thêm phần SONG SONG chuyển từ P4
# (bản chụp storage/preview/ch9-khung-0212/p4-ban-0212-truoc-cat-song-song.json) + cặp VD bắc cầu góc từ P2 bản 01/12.
P4 = REPO / "storage/preview/ch9-khung-0212/p4-ban-0212-truoc-cat-song-song.json"
GEM_B = REPO / "storage/gemini/xong/sua-0212b-p2-ch9-9c.json"


def kham_pha(st):
    """Thầy 02/12: dồn thẻ lý thuyết lên trang 1 ⇒ thu hình KTBC, gộp câu hỏi cho hộp thấp lại."""
    st = json.loads(json.dumps(st))
    for b in st["blocks"]:
        if b["type"] == "opener":
            b["tikz"] = b["tikz"].replace("[line width=0.8pt, font=\\small]", "[line width=0.8pt, font=\\small, scale=0.8]")
            b["text"] = ("Trả lời nhanh (hình bên):[[br]]"
                         "1) $\\widehat{BAD}$ và $\\widehat{BCD}$ là góc nội tiếp chắn những cung nào?[[br]]"
                         "2) Hai cung đó ghép lại có tổng số đo bao nhiêu độ?[[br]]"
                         "3) Đoán tổng $\\widehat{BAD} + \\widehat{BCD}$.")
    return st


def build_seed_b():
    a = build_seed()  # bản 1 (đề, lời giải, hình đã soát) làm kho
    A = {b.get("label"): b for s in a["stages"] for b in s["blocks"] if b.get("type") == "problem"}
    AV = {re.search(r"Ví dụ \d+", b["text"]).group(0): b for s in a["stages"] for b in s["blocks"] if b.get("variant") == "example"}
    p4 = json.loads(P4.read_text(encoding="utf-8"))
    P4B = {b.get("label"): b for s in p4["stages"] for b in s["blocks"] if b.get("type") == "problem"}
    P4N = [b for s in p4["stages"] for b in s["blocks"] if b["type"] == "noted"]
    cu = json.loads(CU.read_text(encoding="utf-8"))
    CUB = {b.get("label"): b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
    CUV = {re.search(r"Ví dụ \d+", b["text"]).group(0): b for s in cu["stages"] for b in s["blocks"] if b.get("variant") == "example"}
    gb = json.loads(GEM_B.read_text(encoding="utf-8"))
    gb = gb.get("ket_qua") or gb
    GBB = {b["label"]: b for b in gb["bai"]}
    cp = lambda x: json.loads(json.dumps(x))  # noqa: E731

    def dat(b, lab, tier, dang, level=None, the=None):
        b = cp(b)
        b.update(label=lab, tier=tier, dang_id=dang)
        if level:
            b["level"] = level
            b["statement"] = re.sub(r"^\[(NB|TH|VD)\]", the, b["statement"])
        return b

    def sua(t, *cap):
        for x, y in cap:
            assert x in t, x
            t = t.replace(x, y)
        return t

    # ---- NB trên lớp
    nb = [dat(A["Bài 1."], "Bài 1.", "onclass", "NB1"), dat(A["Bài 2."], "Bài 2.", "onclass", "NB2"),
          dat(A["Bài 4."], "Bài 3.", "onclass", "NB3"), dat(A["Bài 5."], "Bài 4.", "onclass", "NB4")]
    # Hình 1, 2, 3 (bản 1: Bài 2, 4, 5) giữ số hình
    b6 = dat(P4B["Bài 7."], "Bài 5.", "onclass", "NB5")
    b7 = dat(P4B["Bài 8."], "Bài 6.", "onclass", "NB6")
    b7["statement"] = sua(b7["statement"], ("(Hình 2)", "(Hình 4)"))
    b7["figure"]["caption"] = "Hình 4"
    b7["figure_given"] = True
    b8 = {"type": "problem", "label": "Bài 7.", "level": 1, "tier": "onclass", "dang_id": "NB7",
          "statement": GBB["Bài 8."]["statement"], "options": GBB["Bài 8."]["options"], "answer": GBB["Bài 8."]["answer"],
          "solution": GBB["Bài 8."]["solution"].replace("\n", "[[br]]")}
    b9 = {"type": "problem", "label": "Bài 8.", "level": 1, "tier": "onclass", "dang_id": "NB8",
          "statement": GBB["Bài 9."]["statement"], "options": GBB["Bài 9."]["options"], "answer": GBB["Bài 9."]["answer"],
          "solution": GBB["Bài 9."]["solution"].replace("\n", "[[br]]")}
    nb += [b6, b7, b8, b9]
    for b in nb:
        if "figure" in b and "pos" not in b["figure"]:
            b["figure"]["pos"] = "ben"

    # ---- Ví dụ
    vd1 = cp(AV["Ví dụ 1"])
    vd1["text"] = sua(vd1["text"], ("Hình 4", "Hình 5"), ("0.60\\linewidth", "0.64\\linewidth"),
                      ("0.37\\linewidth", "0.33\\linewidth"), ("max totalheight=3.6cm", "max totalheight=2.2cm"))
    vd2 = cp(next(b for b in P4N if b.get("variant") == "example" and "Ví dụ 3." in b["text"]))
    vd2["text"] = sua(vd2["text"], ("Ví dụ 3.", "Ví dụ 2."), ("Hình 5", "Hình 6"),
                      ("0.56\\linewidth", "0.63\\linewidth"), ("0.41\\linewidth", "0.34\\linewidth"),
                      ("max totalheight=4.2cm", "max totalheight=2.5cm"))
    vd3 = cp(CUV["Ví dụ 3"])
    vd3["text"] = sua(vd3["text"], ("Hình 4", "Hình 7"), ("0.55\\linewidth", "0.64\\linewidth"),
                      ("0.42\\linewidth", "0.33\\linewidth"), ("max totalheight=4.3cm", "max totalheight=2.2cm"))
    b10 = dat(A["Bài 10."], "Bài 9.", "onclass", "TH1")
    b11 = dat(P4B["Bài 11."], "Bài 10.", "onclass", "TH2")
    b12 = dat(CUB["Bài 10."], "Bài 11.", "onclass", "VD1", level=3, the="[VD]")
    b12["statement"] = b12["statement"].replace("HK2 THCS Nghĩa Tân, 2025--2026, Bài IV.2b1", "HK2 THCS Nghĩa Tân, 2025--2026, Bài IV.2b1")

    # ---- BTVN
    btvn = [dat(A["Bài 13."], "Bài 12.", "btvn", "NB9"), dat(A["Bài 14."], "Bài 13.", "btvn", "NB10"),
            dat(A["Bài 3."], "Bài 14.", "btvn", "NB11"), dat(A["Bài 16."], "Bài 15.", "btvn", "TH3"),
            dat(A["Bài 17."], "Bài 16.", "btvn", "TH4"), dat(P4B["Bài 17."], "Bài 17.", "btvn", "TH5")]

    H = lambda t: {"type": "para", "variant": "heading", "text": t}  # noqa: E731
    c = a["stages"][1]
    the1 = cp(c["blocks"][0])
    p4the = next(b for b in P4N if b.get("variant") == "theory" and "song song" in b.get("title", ""))
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "teacher_note": gb["gv"]["concept"], "blocks": [
        the1,
        {"type": "noted", "variant": "theory", "title": "DẠNG 1. Tính số đo góc", "text": gb["the_tinh_goc"]},
        {"type": "noted", "variant": "theory", "title": "DẠNG 2. Chứng minh hai đường thẳng song song", "text": gb["the_song_song"],
         "figure": cp(p4the["figure"])},
    ]}
    p1 = [{"type": "para", "text": gb["dich"].replace("Bài 12", "Bài 11")}, H("Nhận biết")] + nb
    p2 = [H("Thông hiểu"), vd1, b10, vd2, b11, H("Vận dụng"), vd3, b12]
    refl = cp(a["stages"][4])
    refl["teacher_note"] = gb["gv"]["reflection"].replace("Bài 13–18", "Bài 12–17").replace("Bài 17 và 18", "Bài 16 và 17")
    refl["solution"] = "Đáp án sơ đồ tư duy: $180^\\circ$ · góc trong ở đỉnh đối diện · đường thẳng thứ ba · đồng vị (so le trong)."
    refl["blocks"] = [
        {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học", "root": "Tứ giác nội tiếp", "branches": [
            {"label": "Tính góc", "children": [{"label": "Tổng hai góc đối bằng [[blank:1.3cm]]"},
                                               {"label": "Góc ngoài bằng [[blank:2.6cm]]"}]},
            {"label": "Song song", "children": [{"label": "Cùng vuông góc với [[blank:2.4cm]]"},
                                                {"label": "Cặp góc [[blank:2.2cm]] bằng nhau"}]}]},
        refl["blocks"][1]] + btvn
    st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết",
           "teacher_note": gb["gv"]["practice1"].replace("Bài 1–9", "Bài 1–8").replace("Bài 6–9", "Bài 5–8"), "blocks": p1}
    st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng",
           "teacher_note": gb["gv"]["practice2"].replace("Bài 10 tính góc", "Bài 9 tính góc").replace("Bài 11 song song", "Bài 10 song song")
           .replace("Bài 12 bắc cầu", "Bài 11 bắc cầu").replace("Bài 10–12", "Bài 9–11"), "blocks": p2}
    seed = cp(a)
    seed.update(title="Bài 29. Tứ giác nội tiếp — Tính góc, chứng minh song song",
                don_trang=True,
                stages=[kham_pha(a["stages"][0]), concept, st1, st2, refl])
    return seed


if __name__ == "__main__":
    seed = build_seed_b()
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} fig={'figure' in b} draw={b.get('draw', False)} "
                      f"{b['statement'][:70]}")
            elif b.get("variant") == "example":
                print("   ", re.search(r"Ví dụ \d+", b["text"]).group(0), "ô:", b["text"].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
