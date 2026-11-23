#!/usr/bin/env python3
"""Ráp 3 việc Gemini gopy-p1-ch6-9c-{lt,lop,btvn} vào seed Phiếu 1 ch.VI 9C HIỆN CÓ + soát đầu ra (23/11/2026).

    .venv/bin/python scripts/gemini/lap_gopy_p1_ch6_9c.py          # soát, không ghi
    .venv/bin/python scripts/gemini/lap_gopy_p1_ch6_9c.py --ghi    # ghi seed

Seed hiện tại là nguồn sự thật (KHÔNG chạy lại lap_p1_ch6_9c.py). Script xếp lại khối theo
so_do_gopy_p1_ch6_9c.THU_TU, đề lấy từ DE_MOI (Claude chốt), lời giải/ví dụ/lý thuyết lấy từ Gemini.
Chạy một lần trên seed gốc: chạy lại sau khi đã --ghi sẽ dừng (nhãn đã đổi).
"""
import copy
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from so_do_gopy_p1_ch6_9c import DE_MOI, SEED, THU_TU, dem_the, so_tm  # noqa: E402
from viec_gopy_p1_ch6_9c import VID_BTVN, VID_LOP, VID_LT  # noqa: E402

CAM = [r"[Kk]huôn", r"Câu III", r"thang điểm", r"tầng C", r"\bem\b", r"[Cc]ác em", r"[Hh]ôm nay", r"buổi này",
       r"\bKiểm\b(?! tra)", r"\bSoi\b", r"\bnhé\b", r"mẹo", r"chìa khóa", r"\bbẫy\b", r"Leftrightarrow", r"⇔",
       r"\\Delta'", r"\\Delta\^\{?\\prime", r"Δ′", r"b'", r"thu gọn", r"dạng đề", r"TODO", r"Do đó", r"[Ss]uy ra",
       r"\\pm"]

DAP = {
    "Bài 3.": ["Chọn C", "=1"], "Bài 8.": ["Chọn B"], "Bài 9.": ["Chọn D"], "Bài 10.": ["a) Đúng", "b) Sai", "c) Sai", "d) Đúng"],
    "Bài 11.": ["Chọn A"], "Bài 12.": ["Chọn D"], "Bài 13.": ["Chọn C", "-5<0"], "Bài 14.": ["Chọn B"],
    "Bài 17.": ["92", r"3+\sqrt{23}", r"3-\sqrt{23}"], "Bài 19.": ["40", r"\dfrac{2+\sqrt{10}}{6}", r"\sqrt{3}-1"],
    "Bài 20.": ["x^2-8x+16=0", "=4"], "Bài 23.": ["(m+1)^2", "m=-1"], "Bài 24.": ["m=-2", "-2026"],
    "Bài 26.": ["x^2+4x-5=0", "=-5", "4(m-2)^2"],
    "Bài 31.": ["17", "-3", "12", "6"], "Bài 32.": [r"\Delta=0", r"\Delta<0", r"\Delta\ge0"], "Bài 33.": ["-3<0"],
    "Bài 34.": [r"-\dfrac{1}{3}", "-2"], "Bài 35.": [r"\dfrac{1+\sqrt{61}}{6}"], "Bài 36.": ["x^2+3x+2=0", "-1", "-2"],
    "Bài 37.": ["x^2-3x+2=0"], "Bài 38.": ["3x^2+22x-16=0", r"\dfrac{2}{3}", "-8"], "Bài 39.": ["x^2+8x-48=0", "-12"],
    "Bài 40.": ["m=3", "m=-2"], "Bài 41.": ["24m+24", "m>-1"], "Bài 42.": ["-3<0"], "Bài 43.": ["(m-2)^2"],
}

# sửa tay nhỏ có assert (chữ cũ phải có đúng một lần)
SUA_TAY = {
    ("review", "opener"): [
        (r"cần tính biệt thức $\Delta$ theo tham số $m$", r"cần tính $\Delta$ theo tham số $m$"),
        (r"chính là Bài 19 ở cuối", r"chính là Bài 26 ở cuối")],
    ("practice1", "dich"): [
        (r"Bài 19 — đề giữa kì II THCS Nguyễn Trường Tộ: giải phương trình khi cho giá trị của $m$ và chứng minh "
         r"phương trình luôn có nghiệm.",
         r"Bài 26 — đề giữa kì II THCS Nguyễn Trường Tộ: giải phương trình với $m=5$ và chứng minh "
         r"phương trình luôn có hai nghiệm với mọi $m$.")],
}
# Claude soát đầu ra Gemini 23/11: sửa tay nhỏ (chữ cũ phải có đúng một lần).
SUA_GEMINI = {
    # Bài 13 là câu NB một bước theo mục 4 (dấu ac), không tính Δ.
    ("Bài 13.", "solution"): [(
        r"Phương trình $x^2+mx-5=0$ có $a=1$, $b=m$, $c=-5$ nên $\Delta=m^2-4\cdot 1\cdot(-5)=m^2+20>0$ với mọi $m$.",
        r"Phương trình $x^2+mx-5=0$ có $a=1$, $c=-5$ nên $a\cdot c=-5<0$, tức là $a$ và $c$ trái dấu.")],
    # Ví dụ 4b: giữ ô x^2-5x-6 như bản cũ; dòng nghiệm in số 6, -1 lộ đáp án ô "Vậy" ⇒ viết công thức như Ví dụ 3a.
    ("Ví dụ 4.", "statement"): [
        (r"\hspace*{1.4em}$x^2-5x-6=0$[[br]]", r"\hspace*{1.4em}$[[fill:x^2-5x-6]]=0$[[br]]"),
        (r"$x_1=\dfrac{5+7}{2}=6$ và $x_2=\dfrac{5-7}{2}=-1$.",
         r"$x_1=\dfrac{-b+\sqrt{\Delta}}{2a}$ và $x_2=\dfrac{-b-\sqrt{\Delta}}{2a}$.")],
    # Bài 33b: kết luận đứng sau lí do, dòng "Vậy" riêng.
    ("Bài 33.", "solution"): [(
        r"b) Phương trình đó có nghiệm với mọi $m$.[[br]]\hspace*{1.4em}Vì $\Delta=(m+3)^2\ge 0$ với mọi $m$.",
        r"b) Vì $\Delta=(m+3)^2\ge 0$ với mọi $m$.[[br]]\hspace*{1.4em}Vậy phương trình đó có nghiệm với mọi $m$.")],
}
GHI_CHU_GV = {
    "practice1": [("Khoảng 25 phút", "Khoảng 35 phút")],
    "practice2": [("Khoảng 105 phút", "Khoảng 95 phút"), ("Bài 19 (đề đích)", "Bài 26 (đề đích)")],
    "reflection": [("Bài 20--33", "Bài 27--43"), ("chữa Bài 30, Bài 31 trước", "chữa Bài 40, Bài 41 trước")],
}


def thay_mot(s, cu, moi, noi):
    assert s.count(cu) == 1, f"{noi}: không thấy đúng một lần «{cu}»"
    return s.replace(cu, moi)


def ket_qua(vid):
    k = json.loads((REPO / "storage/gemini/xong" / f"{vid}.json").read_text())
    return k.get("ket_qua") or k.get("json") or k


def main() -> int:
    ghi = "--ghi" in sys.argv
    seed_p = REPO / SEED
    seed = json.loads(seed_p.read_text())
    st = {s["kind"]: s for s in seed["stages"]}
    assert any(b.get("label") == "Bài 33." and "Thanh Oai" in b["statement"] for b in st["reflection"]["blocks"]), \
        "seed không còn ở bản gốc (đã ráp rồi?) — dừng"

    cu_bai, cu_vd = {}, {}
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                cu_bai[b["label"]] = b
            elif b.get("type") == "noted" and b.get("text", "").startswith(r"\textbf{Ví dụ"):
                cu_vd[b["text"][8:b["text"].index("}")]] = b

    lt, lop, btvn = ket_qua(VID_LT), ket_qua(VID_LOP), ket_qua(VID_BTVN)
    gm = {x["label"]: x for x in lop["sua"] + btvn["sua"]}
    can = set(DE_MOI) | {"Ví dụ 3.", "Ví dụ 4.", "Ví dụ 6."}
    assert set(gm) == can, f"Gemini thiếu {sorted(can - set(gm))} thừa {sorted(set(gm) - can)}"
    for (n, k), ds in SUA_GEMINI.items():
        for a, z in ds:
            gm[n][k] = thay_mot(gm[n][k], a, z, f"{n} {k}")
    loi = []

    # ── xếp khối ──
    for kind, plan in THU_TU.items():
        cu = st[kind]["blocks"]
        moi = []
        for buoc in plan:
            if buoc[0] == "giu":
                moi.append(copy.deepcopy(cu[buoc[1]]))
            elif buoc[0] == "tieu_de":
                moi.append({"type": "para", "variant": "heading", "text": buoc[1]})
            elif buoc[0] == "vd":
                b = copy.deepcopy(cu_vd[buoc[1]])
                if buoc[1] in gm:
                    b["text"] = gm[buoc[1]]["statement"]
                moi.append(b)
            elif buoc[0] == "cu":
                b = copy.deepcopy(cu_bai[buoc[1]])
                b["label"] = buoc[2]
                moi.append(b)
            else:
                n = buoc[1]
                d = DE_MOI[n]
                if gm[n]["statement"].strip() != d["statement"]:
                    print(f"  (lưu ý) {n}: Gemini chép đề lệch — dùng đề Claude chốt")
                b = {"type": "problem", "label": n, "level": d["level"], "tier": d["tier"], "dang_id": d["dang_id"],
                     "statement": d["statement"], "solution": gm[n]["solution"], "hints": []}
                for k in ("options", "dung_sai"):
                    if d.get(k):
                        b[k] = d[k]
                moi.append(b)
        st[kind]["blocks"] = moi

    # ── lý thuyết ──
    cb = lt["concept_blocks"]
    assert len(cb) == 14 and [b.get("variant") for b in cb[::2]] == ["heading"] * 7, "concept_blocks sai khung"
    assert cb[0] == st["concept"]["blocks"][0] and cb[1] == st["concept"]["blocks"][1], "mục 1 bị đổi"
    cb = copy.deepcopy(cb)
    t6 = cb[11]["text"]
    for dau in (r"$\Delta>0$ thì", r"$\Delta=0$ thì", r"$\Delta<0$ thì"):
        t6 = thay_mot(t6, r"$\bullet$\; " + dau, r"$\bullet$\; Nếu " + dau, "mục 6")
    cb[11]["text"] = t6
    for b in cb:
        b.setdefault("type", "para")
    st["concept"]["blocks"] = cb

    # ── sửa tay nhỏ ──
    op = st["review"]["blocks"][0]
    for a, z in SUA_TAY[("review", "opener")]:
        op["text"] = thay_mot(op["text"], a, z, "opener")
    dich = st["practice1"]["blocks"][0]
    for a, z in SUA_TAY[("practice1", "dich")]:
        dich["text"] = thay_mot(dich["text"], a, z, "đích")
    for kind, ds in GHI_CHU_GV.items():
        for a, z in ds:
            st[kind]["teacher_note"] = thay_mot(st[kind]["teacher_note"], a, z, f"ghi chú GV {kind}")

    # ── soát ──
    probs = [b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"]
    nhan = [b["label"] for b in probs]
    assert nhan == [f"Bài {i}." for i in range(1, len(probs) + 1)], f"nhãn không liên tục: {nhan}"
    lech = so_tm(dem_the(probs))
    if lech:
        loi.append("Thẻ lệch TM: " + " · ".join(lech))
    toan = json.dumps(seed, ensure_ascii=False)
    for p in CAM:
        for b in probs + [x for s in seed["stages"] for x in s["blocks"] if x.get("type") != "problem"]:
            for k in ("statement", "solution", "text"):
                if b.get(k) and re.search(p, b[k]):
                    if "uy ra" in p and (b.get("label") in ("Bài 2.", "Bài 6.") or "(suy ra từ công thức nghiệm)" in b[k]):
                        continue  # bài cũ không thuộc đợt sửa · mục 6 ghi nguồn đúng chữ
                    loi.append(f"Từ cấm /{p}/ ở {b.get('label') or b.get('text', '')[:30]} [{k}]")
    for b in probs:
        for k in ("statement", "solution"):
            if re.search(r"(?<!\\);", b[k]):
                loi.append(f"Dấu ; ở {b['label']} [{k}]")
        if "[[fill:" in b["statement"] + b["solution"]:
            loi.append(f"Ô điền trong bài tập {b['label']}")
        for x in DAP.get(b["label"], []):
            if x.replace(" ", "") not in b["solution"].replace(" ", ""):
                loi.append(f"{b['label']}: lời giải thiếu «{x}»")
    n_bt = toan.count("biệt thức")
    if n_bt != 1:
        loi.append(f"Chữ 'biệt thức' xuất hiện {n_bt} lần (chỉ được 1 ở mục 3)")
    for k in ("Ví dụ 3.", "Ví dụ 4.", "Ví dụ 6."):
        t = gm[k]["statement"]
        so = t.count("[[fill:")
        print(f"  {k}: {so} ô (cũ {cu_vd[k]['text'].count('[[fill:')}), 'Ta có $a=' ×{t.count('Ta có $a=')}")
        if so < 6:
            loi.append(f"{k} còn {so} ô điền")

    print("Ghi chú Gemini lt:", lt.get("ghi_chu", ""))
    print("Ghi chú Gemini lop:", lop.get("ghi_chu", ""))
    print("Ghi chú Gemini btvn:", btvn.get("ghi_chu", ""))
    if loi:
        print("\n".join("!! " + x for x in loi))
    else:
        print("Soát: sạch. Thẻ khớp TM từng dang_id.")
    if ghi:
        if loi and "--ep" not in sys.argv:
            print("Còn lỗi — không ghi (thêm --ep để ghi vẫn).")
            return 1
        seed_p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", seed_p.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
