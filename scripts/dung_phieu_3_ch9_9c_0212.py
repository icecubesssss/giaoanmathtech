#!/usr/bin/env python3
"""Dựng lại phiếu 3 chương IX 9C theo khung Thầy chốt 02/12/2026 (storage/preview/ch9-khung-0212/KHUNG.md):
Dạng 1 — chứng minh bốn điểm cùng thuộc một đường tròn (IX-07, IX-08, IX-09) + Dạng 2 — suy ra hai góc bằng nhau,
tia phân giác (IX-10). Luật 30/11 (docs/luat-dung-phieu.md): hết NB → hết TH → VD, TH/VD chỉ đề, HS tự vẽ.

- Trên lớp: NB Bài 1–8 (tự soạn); TH Bài 9 (Thái Thịnh, IX-08) với Ví dụ 1 (Chương Mỹ l2, IX-08),
  Bài 10 (Ngô Gia Tự đề 2, IX-10) với Ví dụ 2 (Cầu Diễn HK2, IX-10); VD Bài 11 (Long Biên HK1, IX-07+IX-10)
  với Ví dụ 3 (đề minh hoạ Hà Nội, IX-07+IX-10).
- BTVN: NB Bài 12–14 (tự soạn), TH Bài 15 (Đức Giang 5 điểm, IX-09), VD Bài 16 (Hà Đông HK2, IX-07+IX-10).
Chữ: Gemini việc dung-0212-p3-ch9-9c (scripts/gemini/viec_0212_p3_ch9_9c.py), Claude soát + sửa tại chỗ (dưới).
Hình: scripts/hinh_phieu_3_ch9_9c_0212.py (toạ độ tính, có assert).

    .venv/bin/python scripts/dung_phieu_3_ch9_9c_0212.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_3_ch9_9c_0212.py --ghi    # ghi seed
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hinh_phieu_3_ch9_9c_0212 as H  # noqa: E402

GEM_P = Path("storage/gemini/xong/dung-0212-p3-ch9-9c.json")
OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
           "phieu-3-bon-diem-cung-thuoc-duong-tron-hai-goc-bang-nhau.json")
GEM = {x["label"]: x for x in json.loads(GEM_P.read_text(encoding="utf-8"))["ket_qua"]["sua"]}
NGUON = lambda s: f"[[nguon:{s}]]"  # noqa: E731


def thay(label, field, cu, moi):
    t = GEM[label][field]
    assert cu in t, (label, cu)
    GEM[label][field] = t.replace(cu, moi)


# ---------- Claude soát đầu ra Gemini ----------
# Sửa lần 1 (Thầy 02/12): KHÔNG dùng chiều đảo (tổng hai góc đối, hai đỉnh kề nhìn cạnh dưới góc bằng nhau) — SGK không có.
# Chỉ dạy hai tam giác vuông chung cạnh huyền. Gemini sua-0212b-p3-ch9-9c viết lại LT1, Bài 2, 3, 12, Ví dụ 1, Bài 9.
_G2 = {x["label"]: x for x in json.loads(Path("storage/gemini/xong/sua-0212b-p3-ch9-9c.json").read_text(encoding="utf-8"))["ket_qua"]["sua"]}
for _k in ("LT1", "Bài 2.", "Bài 3.", "Bài 12.", "Bài 9."):
    GEM[_k] = {**GEM[_k], **{f: v for f, v in _G2[_k].items() if f != "statement" or _k != "Bài 9."}}
GEM["Ví dụ 1"]["solution"] = _G2["Ví dụ 1"]["solution"]
for _k in ("Bài 2.", "Bài 3.", "Bài 12."):
    GEM[_k]["options"] = [o.rstrip(".") for o in GEM[_k]["options"]]

# Ba câu Đúng/Sai cùng câu dẫn ⇒ figure_gate coi là chép lại 3 lần: đổi câu dẫn.
thay("Bài 7.", "statement", "Xét tính Đúng/Sai của khẳng định sau:", "Khẳng định sau về hai góc cùng phụ đúng hay sai?")
thay("Bài 14.", "statement", "Xét tính Đúng/Sai của khẳng định sau:", "Khẳng định sau về năm điểm đúng hay sai?")
# sgk_style: lời giải TH/VD phải mở bằng căn cứ ("Vì … nên").
thay("Bài 11.", "solution", "$MH \\perp AB$ tại $H$ (giả thiết) $\\Rightarrow$ $\\widehat{AHM} = 90^\\circ$.",
     "Vì $MH \\perp AB$ tại $H$ (giả thiết) nên $\\widehat{AHM} = 90^\\circ$.")
thay("Bài 15.", "solution", "$d \\perp AB$ tại $H$ (giả thiết), $O \\in AB$ $\\Rightarrow$ $\\widehat{EHO} = 90^\\circ$.",
     "Vì $d \\perp AB$ tại $H$ (giả thiết) và $O \\in AB$ nên $\\widehat{EHO} = 90^\\circ$.")
# Mẹo GV KTBC: "chiều ngược lại" dễ hiểu nhầm là định lí đảo (Thầy cấm 02/12) ⇒ nói rõ cách duy nhất.
thay("KTBC", "solution", "Hôm nay ta đi chiều ngược lại (chứng minh tứ giác nội tiếp)",
     "Hôm nay ta chứng minh bốn điểm cùng thuộc một đường tròn bằng hai tam giác vuông chung cạnh huyền")
# Ví dụ 2: Gemini để dấu $ vắt qua [[br]] (":$[[br]][[fill:…]] = …$") ⇒ lỗi Missing $, PDF cụt.
thay("Ví dụ 2", "solution", "$[[fill:BOCH]]$:$[[br]][[fill:\\widehat{BHO}]] = [[fill:\\widehat{BCO}]]$",
     "$[[fill:BOCH]]$:[[br]]$[[fill:\\widehat{BHO}]] = [[fill:\\widehat{BCO}]]$")

VD_MO = "\\interlinepenalty=10000\\clubpenalty=10000\\widowpenalty=10000 \\noindent\\begin{minipage}[t]{0.58\\linewidth}\\vspace{0pt}"
VD_HINH = ("\\end{minipage}\\hfill\\begin{minipage}[t]{0.39\\linewidth}\\vspace{0pt}\\centering"
           "\\adjustbox{width=0.95\\linewidth,max totalheight=%s}{%s}\\par\\vspace{2pt}"
           "{\\sffamily\\scriptsize\\itshape\\color{muted}Hình %d}\\end{minipage}\\par\\smallskip "
           "\\interlinepenalty=0\\clubpenalty=150\\widowpenalty=150 ")
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}[[br]]"


def vidu(so, nguon, hinh, hso, cao="4.6cm", k=0):
    """Sửa lần 2 (Thầy 02/12: phiếu trống nhiều): k dòng đầu lời giải đặt CÙNG CỘT với đề, bên trái hình,
    để cột chữ cao ngang hình, không hở trắng cạnh hình."""
    de = GEM[f"Ví dụ {so}"]["statement"] + " " + NGUON(nguon)
    lg = GEM[f"Ví dụ {so}"]["solution"].split("[[br]]")
    if k:
        trai = de + "\\par\\smallskip{\\sffamily\\bfseries\\color{brand}Lời giải}\\par " + "\\par ".join(lg[:k])
        return {"type": "noted", "variant": "example",
                "text": VD_MO + f"\\textbf{{Ví dụ {so}.}} " + trai + VD_HINH % (cao, hinh, hso) + "[[br]]".join(lg[k:])}
    return {"type": "noted", "variant": "example",
            "text": VD_MO + f"\\textbf{{Ví dụ {so}.}} " + de + VD_HINH % (cao, hinh, hso) + MLG + "[[br]]".join(lg)}


SO = lambda n: n + 1 if isinstance(n, int) and n >= 9 else n  # noqa: E731 — sửa lần 2: thêm NB thành Bài 9, dời 9–16 thành 10–17


def bai(n, level, tier, dang, statement, solution, **kw):
    b = {"type": "problem", "label": f"Bài {SO(n)}.", "level": level, "tier": tier, "dang_id": dang,
         "statement": statement, "solution": solution}
    b.update(kw)
    return b


def nb(n, tier, dang, **kw):
    g = GEM[f"Bài {n}."]
    if g["answer"] in ("Đúng", "Sai"):
        return bai(n, 1, tier, dang, g["statement"], g["solution"], dung_sai=g["options"], answer=g["answer"], **kw)
    return bai(n, 1, tier, dang, g["statement"], g["solution"], options=g["options"], answer=g["answer"], **kw)


def tu_lam(n, level, tier, dang, nguon):
    g = GEM[f"Bài {n}."]
    # soi ảnh 02/12: đề Bài 9 vắt hai trang ⇒ cấm ngắt giữa các dòng của đề.
    return bai(n, level, tier, dang, "\\interlinepenalty=10000 " + g["statement"] + " " + NGUON(nguon), g["solution"], draw=True)


def HD(text):
    return {"type": "para", "variant": "heading", "text": text}


review = {"kind": "review", "number": 1, "title": "Khám phá", "solution": "",
          "teacher_note": GEM["KTBC"]["solution"],
          "blocks": [{"type": "opener", "title": "KIỂM TRA BÀI CŨ (3--5 phút)", "text": GEM["KTBC"]["statement"],
                      "tikz": H.HINH_KTBC},
                     {"type": "noted", "variant": "note", "text":
                      "\\textbf{Nhắc lại: góc $90^\\circ$ thường có từ đâu?}[[br]]"
                      "$\\bullet$\\; \\textbf{Giả thiết vuông góc, đường cao:} $BE \\perp AC$ tại $E \\Rightarrow \\widehat{BEC} = 90^\\circ$.[[br]]"
                      "$\\bullet$\\; \\textbf{Tiếp tuyến:} $MA$ là tiếp tuyến của $(O)$ tại $A \\Rightarrow MA \\perp OA$.[[br]]"
                      "$\\bullet$\\; \\textbf{Góc nội tiếp chắn nửa đường tròn:} $AB$ là đường kính, $D \\in (O) \\Rightarrow \\widehat{ADB} = 90^\\circ$."}]}

concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ",
           "teacher_note": "Khoảng 8 phút: Dạng 1 chốt cách duy nhất: hai tam giác vuông chung cạnh huyền (đỉnh góc vuông thuộc "
                           "đường tròn đường kính là cạnh huyền, tâm là trung điểm cạnh huyền); KHÔNG dùng chiều đảo tổng hai góc "
                           "đối vì SGK không có; Dạng 2 chốt hai góc nội tiếp cùng chắn "
                           "một cung, cách bắc cầu và hai điều kiện của tia phân giác.",
           "blocks": [
               {"type": "noted", "variant": "theory", "title": "Dạng 1. Chứng minh bốn điểm cùng thuộc một đường tròn",
                "figure": {"type": "tikz", "tikz": H.HINH_LT1, "caption": "", "pos": "below"},
                "text": "\\nhanly{Phương pháp giải.} " + GEM["LT1"]["statement"]},
               {"type": "noted", "variant": "theory", "title": "Dạng 2. Chứng minh hai góc bằng nhau, tia phân giác",
                "figure": {"type": "tikz", "tikz": H.HINH_LT2, "caption": "", "pos": "below"},
                "text": "\\nhanly{Phương pháp giải.}[[br]]" + GEM["LT2"]["statement"]}]}

p1 = [{"type": "para", "text": "\\textbf{Đích của buổi học:} làm được Bài 12 (đường tròn qua bốn điểm $\\Rightarrow$ hai góc bằng nhau)."
                               ""},
      HD("Nhận biết")]
for n in range(1, 9):
    kw = {"figure": {"tikz": H.HINH_NB5, "caption": "Hình 1", "width": "0.24", "pos": "ben"}} if n == 5 else {}
    p1.append(nb(n, "onclass", f"NB{n}", **kw))
# Sửa lần 2 (Thầy 02/12 đồng ý thêm 1 câu NB): nhắc tổng quát hai góc nội tiếp cùng chắn một cung — Ví dụ 2, 3 và Bài 10, 11 cần.
_G3 = json.loads(Path("storage/gemini/xong/sua-0212c-p3-ch9-9c.json").read_text(encoding="utf-8"))["ket_qua"]["sua"][0]
GEM["Bài 8b."] = _G3
p1.append(bai("8b", 1, "onclass", "NB12", _G3["statement"], _G3["solution"], options=_G3["options"], answer=_G3["answer"]))
p1[-1]["label"] = "Bài 9."

p2 = [HD("Thông hiểu"),
      vidu(1, "Thi thử vào 10 lần 2 Phòng GD\\&ĐT Chương Mỹ, 2025--2026, Bài IV.2a", H.HINH_VD1, 2, "3.2cm"),
      tu_lam(9, 2, "onclass", "TH1", "Thi thử vào 10 THCS Thái Thịnh, 2026--2027, Câu IV.2a"),
      vidu(2, "HK2 THCS Cầu Diễn (Nam Từ Liêm), 2025--2026, Bài IV.2b", H.HINH_VD2, 3, "3.8cm"),
      tu_lam(10, 2, "onclass", "TH2", "HK2 THCS Ngô Gia Tự (Việt Hưng), 2025--2026, đề 02, Bài 4.2b"),
      HD("Vận dụng"),
      vidu(3, "Đề minh hoạ tuyển sinh lớp 10 Hà Nội (GDPT 2018), Bài IV.2b", H.HINH_VD3, 4, "3.8cm"),
      tu_lam(11, 3, "onclass", "VD1", "HK1 Phòng GD\\&ĐT Long Biên, 2024--2025, Câu IV.2b")]

mm = {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học",
      "root": "Tứ giác nội tiếp",
      "branches": [
          {"label": "Chứng minh nội tiếp", "children": [
              {"label": "Hai tam giác vuông chung [[blank:1.5cm]]"},
              {"label": "Tâm: trung điểm [[blank:1.5cm]]"},
              {"label": "Nhiều điểm nhìn một đoạn dưới góc vuông"}]},
          {"label": "Dùng nội tiếp", "children": [
              {"label": "Cùng chắn [[blank:1.5cm]] thì bằng nhau"},
              {"label": "Bắc cầu qua góc thứ ba"},
              {"label": "Phân giác: tia [[blank:1.5cm]]"}]}]}
btvn = [nb(12, "btvn", "NB9"), nb(13, "btvn", "NB10"), nb(14, "btvn", "NB11"),
        tu_lam(15, 2, "btvn", "TH3", "HK1 THCS Đức Giang, 2025--2026, Bài IV.2a"),
        tu_lam(16, 3, "btvn", "VD2", "HK2 Phòng GD\\&ĐT Hà Đông, 2024--2025, Câu IV.2b")]
refl = {"kind": "reflection", "number": 5, "title": "Tổng kết",
        "solution": "Đáp án sơ đồ tư duy: cạnh huyền · cạnh huyền · một cung · nằm giữa hai tia.",
        "teacher_note": "Sơ đồ tư duy 2 phút cuối buổi. Bài tập về nhà (Bài 13--17) in thành phiếu riêng, khoảng 40 phút; "
                        "Bài 16, 17 HS tự vẽ hình vào vở.",
        "blocks": [mm, {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}] + btvn}

st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1,
       "teacher_note": "Khoảng 20 phút: HS làm nhanh Bài 1--9 (chọn đáp án, Đúng/Sai), GV chữa miệng. Bài 1--3 ôn đỉnh góc vuông thuộc "
                       "đường tròn đường kính là cạnh huyền, Bài 5--9 là công cụ cho Dạng 2."}
st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu, vận dụng", "blocks": p2,
       "teacher_note": "Ví dụ 1 mẫu cho Bài 10 (Dạng 1), Ví dụ 2 mẫu cho Bài 11 (Dạng 2, một đường tròn), Ví dụ 3 mẫu cho Bài 12 "
                       "(tìm đường tròn rồi bắc cầu). Bài 10--12 HS tự vẽ hình vào vở, tự làm, không gợi ý."}

seed = {"slug": OUT.stem,
        "title": "Chứng minh bốn điểm cùng thuộc một đường tròn. Hai góc bằng nhau",
        "eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 3",
        "grade_label": "Lớp 9 • Hình học", "class_tier": "C", "chuong": "chuong-09-duong-tron-ngoai-tiep-va-noi-tiep",
        "btvn_phieu_rieng": True, "luat_16_11": True, "luat_30_11": True, "ve_vao_vo": True, "hinh_to": True,
        "stages": [review, concept, st1, st2, refl]}

CAM = ["Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "Ta thấy", "khuôn", "\\Leftrightarrow", "Hình 5"]
if __name__ == "__main__":
    s_all = json.dumps(seed, ensure_ascii=False)
    for w in CAM:
        assert w not in s_all, w
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:4} fig={'figure' in b} draw={b.get('draw', False)}")
            elif b.get("variant") == "example":
                print("   ", re.search(r"Ví dụ \d+", b["text"]).group(0), "ô:", b["text"].count("[[fill:"))
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
