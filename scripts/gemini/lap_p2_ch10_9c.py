#!/usr/bin/env python3
"""Ráp 3 việc Gemini dung-p2-ch10-9c-{lt,lop,btvn} vào seed Phiếu 2 ch.X 9C (20/11/2026) + soát đầu ra.

    .venv/bin/python scripts/gemini/lap_p2_ch10_9c.py          # soát, không ghi
    .venv/bin/python scripts/gemini/lap_p2_ch10_9c.py --ghi    # ghi seed (tạo mới nếu chưa có)

ĐỀ + hình + hints lấy từ so_do_p2_ch10_9c.KHOI (nguồn sự thật); thẻ lý thuyết chép nguyên Phiếu 1;
Gemini góp lời giải, lời giải ví dụ, mở đầu, nhắc lại, ghi chú GV. Hàm lắp dùng chung với lap_p1_ch10_9c.
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import so_do_p2_ch10_9c as SD  # noqa: E402
import lap_p1_ch10_9c as L1  # noqa: E402
from viec_dung_p2_ch10_9c import SEED, VID_BTVN, VID_LOP, VID_LT  # noqa: E402

SEED_P1 = ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-10-hinh-khoi-trong-thuc-tien/"
           "phieu-1-hinh-tru-hinh-non-hinh-cau.json")

DAP = {  # đáp số then chốt — đã máy kiểm ở so_do.kiem()
    "Bài 1.": ["1920"], "Ví dụ 1.": ["2\\pi", "4\\pi"], "Bài 2.": ["ChọnB", "ChọnC", "45\\pi"],
    "Bài 3.": ["ChọnC", "ChọnA", "450\\pi"],   # 21/11 mỗi bài 2 câu NB "Ví dụ 2.": ["28260", "1695600", "60"],
    "Bài 4.": ["1884", "11304", "9043{,}2", "150000", "17"],
    "Bài 5.": ["1230{,}88", "1205{,}76"], "Bài 6.": ["490\\pi", "250\\pi", "240\\pi"],
    "Bài 7.": ["12{,}96\\pi", "3{,}78\\pi", "16{,}74\\pi", "52{,}6"],
    "Bài 8.": ["108\\pi", "81\\pi", "189\\pi", "594"],
}
NGAN = {"Bài 2.", "Bài 3."}

MINDMAP = {
    "type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi luyện tập",
    "root": r"Bài toán thực tế về hình khối",
    "branches": [
        {"label": "Khối ghép", "children": [{"label": r"$V=V_1\;[[blank:0.8cm]]\;V_2$"}]},
        {"label": "Khối bị khoét", "children": [{"label": r"$V=V_1\;[[blank:0.8cm]]\;V_2$"}]},
        {"label": "Lật ngược chai", "children": [
            {"label": r"$V_{\text{chai}}=V_{\text{nước}}+V_{\text{phần}\ldots}$ [[blank:2cm]]"}]},
        {"label": "Múc nước", "children": [
            {"label": r"Số lần múc: chia rồi làm tròn [[blank:1.2cm]]"}]},
    ],
}
GIAI_BTVN = r"Đáp án sơ đồ tư duy: $+$ · $-$ · không chứa nước (khi lật ngược) · lên."

SUA = {       # nhãn → [(cũ, mới)] trong solution
    "Bài 3.": [(r"b) Theo câu a), lượng nước không đổi", r"b) Lượng nước không đổi")],   # câu a) không nói về nước
    # cổng sgk_style: bước cuối nêu căn cứ
    "Bài 6.": [(r"[[br]]Thể tích của vòng bi là", r"[[br]]Vòng bi là phần còn lại khi lấy hình trụ ngoài bỏ đi "
                r"hình trụ trong nên thể tích của vòng bi là")],
    "Bài 7.": [(r"[[br]]Thể tích của quả dọi là", r"[[br]]Quả dọi gồm phần thân và phần đầu nhọn nên thể tích của "
                r"quả dọi là")],
}
SUA_VD = {    # nhãn → [(cũ, mới)] trong lời giải ví dụ — 20/11 dòng dài có ô bị dãn chữ ⇒ công thức xuống dòng
    "Ví dụ 2.": [(r"là $V_{\text{thùng}}=", r"là[[br]]\hspace*{1.4em}$V_{\text{thùng}}="),
                 (r"là $V_{\text{bồn}}=", r"là[[br]]\hspace*{1.4em}$V_{\text{bồn}}="),
                 (r"bồn chứa là $[[fill:", r"bồn chứa là[[br]]\hspace*{1.4em}$[[fill:")],
}
L1.CAO_DUOI = "3cm"   # hình dưới đề một đoạn (Ví dụ 1): 3,8cm làm hộp ví dụ gãy trang
TN_SUA = [   # [(khoá teacher_notes, cũ, mới)] — 21/11 phương án Bài 2, 3 nay bằng lời
    ("practice1", "Khoảng 13 phút", "Khoảng 18 phút"),   # 21/11 Bài 2, 3 mỗi bài 2 câu NB
]
VID_SUA = ("sua-p2-ch10-9c", "sua-p2-ch10-9c-b")   # việc sửa đợt sau (đè lời giải theo nhãn)
LT_SUA = []   # [(cũ, mới)] trong opener/review


def dung(sua):
    so = SD.danh_so_hinh()
    out = {"practice1": [], "practice2": [], "reflection": []}
    loi = []
    for k in SD.KHOI:
        chang = k["chang"]
        if "tieu_de" in k:
            out[chang].append({"type": "para", "variant": "heading", "text": k["tieu_de"]})
            continue
        nhan = k["nhan"]
        g = sua.get(nhan)
        if not g:
            loi.append(f"{nhan}: Gemini không trả")
            continue
        de_tex, fig = SD.de_in(k, so), SD.hinh_in(k, so)
        if k["ht"] == "vi_du":
            giai = L1.thay(nhan, g["statement"].strip(), SUA_VD)
            if not giai.startswith("{\\sffamily"):
                loi.append(f"{nhan}: lời giải ví dụ không mở bằng tiêu đề Lời giải: {giai[:80]}")
            de_v = L1.nhung(de_tex, fig)
            noi = "" if de_v.rstrip().endswith((r"\smallskip", L1.GIU_OFF.strip())) else "[[br]]"
            out[chang].append({"type": "noted", "variant": "example",
                               "text": L1.sach(r"\textbf{" + nhan + "} " + de_v + noi + giai)})
        else:
            out[chang].append({"type": "problem", "label": nhan, "level": k["level"], "tier": k["tier"],
                               "dang_id": k["dang"], "statement": L1.sach(L1.nhung(de_tex, fig)),
                               "solution": L1.sach(L1.thut_dong(L1.thay(nhan, g["solution"], SUA))),
                               "hints": list(k.get("hints", []))})
    return out, loi


def soat(stages, lt, tho):
    L1.DAP, L1.NGAN = DAP, NGAN
    return L1.soat(stages, lt, tho)


def main():
    lt, lop, btvn = L1.lay(VID_LT), L1.lay(VID_LOP), L1.lay(VID_BTVN)
    for ten, g in (("lt", lt), ("lop", lop), ("btvn", btvn)):
        if g.get("ghi_chu"):
            print(f"ghi_chu [{ten}]:", g["ghi_chu"][:1500])
    sua = {x["label"]: x for x in lop["sua"] + btvn["sua"]}
    for vid in VID_SUA:
        if (REPO / "storage/gemini/xong" / f"{vid}.json").exists():
            for x in L1.lay(vid)["sua"]:
                cu = sua.get(x["label"], {})
                sua[x["label"]] = {"label": x["label"], "statement": x["statement"] or cu.get("statement", ""),
                                   "solution": x["solution"] or cu.get("solution", "")}
    for x in sua.values():
        for k in ("statement", "solution"):
            x[k] = re.sub(r"\b10\.(\d\d?)\b", r"10{.}\1", x[k].replace("–", "--"))
    khoi, loi = dung(sua)

    p = REPO / SEED
    p1 = json.loads((REPO / SEED_P1).read_text())
    f = json.loads(p.read_text()) if p.exists() else {
        k: v for k, v in p1.items() if k != "stages"} | {
        "stages": [{"kind": s["kind"], "number": s["number"], "title": s["title"], "blocks": []} for s in p1["stages"]]}
    f["slug"] = Path(SEED).stem
    f["title"] = "Luyện tập chung chương X"
    f["eyebrow"] = "HÌNH HỌC — CHƯƠNG X · PHIẾU 2"
    f["grade_label"] = "Lớp 9 • Hình học"
    f["chuong"] = "chuong-10-hinh-khoi-trong-thuc-tien"
    f["btvn_phieu_rieng"] = True
    f["luat_16_11"] = True
    f["kiem_tra_phut"] = 40   # 21/11 Thầy: "kiểm tra 40 phút thôi, chương này cũng dễ"
    f.pop("khuon", None)
    tn = lt["teacher_notes"]
    for k, cu, moi in TN_SUA:
        assert tn[k].count(cu) == 1, (k, cu)
        tn[k] = tn[k].replace(cu, moi)
    for cu, moi in LT_SUA:
        for k in ("opener_text", "review_note"):
            lt[k] = lt[k].replace(cu, moi)
    st = {s["kind"]: s for s in f["stages"]}
    rv = st["review"]
    rv.update(title="Khám phá", solution="", teacher_note=tn["review"])
    rv["blocks"] = [{"type": "opener", "text": lt["opener_text"]},
                    {"type": "noted", "variant": "note",
                     "text": r"\textbf{Nhắc lại kiến thức đã học.}[[br]]" + lt["review_note"]}]
    cp = st["concept"]
    cp1 = next(s for s in p1["stages"] if s["kind"] == "concept")
    cp.update(title="Kiến thức cần nhớ", teacher_note=tn["concept"], blocks=json.loads(json.dumps(cp1["blocks"])))
    cp.pop("solution", None)
    dich = {"type": "para", "text": r"\textbf{Đích của buổi học:} Bài 4 — Câu IV.1 đề tuyển sinh lớp 10 Hà Nội "
            r"2026--2027: tính diện tích xung quanh, thể tích của xô hình trụ, rồi tìm số xô ít nhất để đổ đầy bể."
            r"[[br]]Mạch 1--3 luyện nhận biết thể tích hình hộp, khối ghép, khối bị khoét và bài lật ngược chai, "
            r"Mạch 4 luyện bài múc nước dẫn tới Bài 4."}
    for k, ten in (("practice1", "Luyện tập 1 — Nhận biết"), ("practice2", "Luyện tập 2 — Vận dụng")):
        st[k].update(title=ten, teacher_note=tn[k], blocks=([dich] if k == "practice1" else []) + khoi[k])
        st[k].pop("solution", None)
    rf = st["reflection"]
    rf["title"] = "Tổng kết"
    rf["blocks"] = [MINDMAP, {"type": "para", "text": r"\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."}] \
        + khoi["reflection"]
    rf["solution"] = GIAI_BTVN
    rf["teacher_note"] = tn.get("reflection", "")

    loi += soat([st[k] for k in ("practice1", "practice2", "reflection")], lt, sua)
    for l in loi:
        print("✗", l)
    print("soát:", "SẠCH" if not loi else f"{len(loi)} chỗ cần xem")
    if "--ghi" in sys.argv:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(f, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("đã ghi", SEED)


if __name__ == "__main__":
    main()
