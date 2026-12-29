#!/usr/bin/env python3
"""29/12/2026 — ch.IX 9C: cân giờ trên lớp P2, P3, P4 (validate-thuyetminh chặn 98′/91′/91′ > 80′ +12%).

Việc CƠ HỌC (không viết nội dung mới):
  • P2: bỏ Ví dụ 2 (GK2 Trưng Vương 2024–2025, △AMI∽△KMB, MI·MK = 3R²/4); Ví dụ 3 → Ví dụ 2;
        chuyển NB Bài 5 (góc chắn nửa đường tròn + kề bù ⇒ ∠BCE = 90°) xuống BTVN.
  • P3: chuyển NB Bài 5 (soi lỗi trình bày "cùng chắn cung") xuống BTVN.
  • P4: chuyển NB Bài 4 (đổi tên góc trùng tia) xuống BTVN.
  Câu NB chuyển đặt cuối nhóm NB của BTVN, trước bài TH. Đánh số lại Bài, Hình, dang_id; sửa ghi chú GV.
  Thuyết minh: dời dòng NB xuống nhóm BTVN, bỏ ví dụ Trưng Vương khỏi dòng TH2 P2, ghi lại số phút.

Đọc từ bản sao lưu storage/thung-rac/2026-12-29-ch9-tich/*.truoc-can-gio.json (tạo nếu chưa có) ⇒ chạy lại được.
"""
import json
import re
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
BK = REPO / "storage/thung-rac/2026-12-29-ch9-tich"
F = {
    "2": "phieu-2-goc-noi-tiep-dong-dang-he-thuc-tich.json",
    "3": "phieu-3-duong-kinh-phu-goc-noi-tiep-he-thuc-tich.json",
    "4": "phieu-4-tu-giac-noi-tiep-bac-cau-goc-he-thuc-tich.json",
    "tm": "thuyet-minh.json",
}
# phiếu → nhãn bài NB chuyển xuống BTVN
DOI_NB = {"2": "Bài 5.", "3": "Bài 5.", "4": "Bài 4."}

# Số phút sau cân giờ (theo validate-thuyetminh, điền sau lượt chạy đầu)
VD1_P4_CM = 3.4
PHUT = {"vidu": 20, "luyen": 68, "tong": 88, "btvn": 40, "nb_pct": 26}


def doc(ten):
    bk = BK / ten.replace(".json", ".truoc-can-gio.json")
    if not bk.exists():
        shutil.copy2(D / ten, bk)
    return json.loads(bk.read_text(encoding="utf-8"))


def ghi(ten, data):
    (D / ten).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


NGUON = re.compile(r"\[\[nguon:.*?\]\]", re.S)


def thay_ngoai_nguon(s, fn):
    """Áp fn lên phần chữ KHÔNG nằm trong [[nguon:…]] (nguồn có 'Bài 4b', 'Bài IV.2b')."""
    out, last = [], 0
    for m in NGUON.finditer(s):
        out.append(fn(s[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(fn(s[last:]))
    return "".join(out)


def walk_str(o, fn):
    if isinstance(o, dict):
        return {k: walk_str(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        return [walk_str(v, fn) for v in o]
    if isinstance(o, str):
        return fn(o)
    return o


def sua_phieu(code, bo_vidu_tv=False):
    ten = F[code]
    d = doc(ten)
    st = d["stages"]
    p1 = next(s for s in st if s["kind"] == "practice1")
    p2 = next(s for s in st if s["kind"] == "practice2")
    rf = next(s for s in st if s["kind"] == "reflection")

    # 1) bỏ Ví dụ 2 (Trưng Vương) ở P2
    if bo_vidu_tv:
        n0 = len(p2["blocks"])
        p2["blocks"] = [b for b in p2["blocks"]
                        if not (b["type"] == "noted" and b.get("variant") == "example"
                                and "GK2 THCS Trưng Vương, 2024--2025" in b.get("text", ""))]
        assert len(p2["blocks"]) == n0 - 1, "không thấy Ví dụ 2 Trưng Vương"
        for b in p2["blocks"]:
            if b["type"] == "noted" and "\\textbf{Ví dụ 3.}" in b.get("text", ""):
                b["text"] = b["text"].replace("\\textbf{Ví dụ 3.}", "\\textbf{Ví dụ 2.}")

    # 2) chuyển NB xuống BTVN (cuối nhóm NB BTVN, trước TH)
    i = next(k for k, b in enumerate(p1["blocks"])
             if b["type"] == "problem" and b["label"] == DOI_NB[code])
    nb = p1["blocks"].pop(i)
    assert nb["level"] == 1
    nb["tier"] = "btvn"
    j = next(k for k, b in enumerate(rf["blocks"])
             if b["type"] == "problem" and b["tier"] == "btvn" and b["level"] > 1)
    rf["blocks"].insert(j, nb)

    # 3) đánh số lại Bài, dang_id NB theo thứ tự phiếu
    probs = [b for s in st for b in s.get("blocks", []) if b["type"] == "problem"]
    map_bai = {}
    nb_k = 0
    for k, b in enumerate(probs, 1):
        cu = int(re.match(r"Bài (\d+)\.", b["label"]).group(1))
        map_bai[cu] = k
        b["label"] = f"Bài {k}."
        if b["level"] == 1:
            nb_k += 1
            b["dang_id"] = f"NB{nb_k}"

    # 4) đánh số lại Hình theo thứ tự xuất hiện
    hinh = []
    for s in st:
        for b in s.get("blocks", []):
            txt = json.dumps(b, ensure_ascii=False)
            for m in re.finditer(r"Hình (\d+)", NGUON.sub("", txt)):
                n = int(m.group(1))
                if n not in hinh:
                    hinh.append(n)
    map_hinh = {cu: k for k, cu in enumerate(hinh, 1)}

    def fn(s):
        def g(t):
            t = re.sub(r"Hình (\d+)", lambda m: f"Hình {map_hinh.get(int(m.group(1)), int(m.group(1)))}", t)
            # Bài N (không đụng 'Bài 4b', 'Bài IV.2b', 'Bài 4.2b' — đều nằm trong nguon, đã che)
            def bai(m):
                a = f"Bài {map_bai.get(int(m.group(1)), int(m.group(1)))}"
                return a + (f"--{map_bai[int(m.group(2))]}" if m.group(2) else "")
            # một lượt duy nhất (tránh ánh xạ chồng); 'Bài 4b' / 'Bài 4.2b' không khớp
            return re.sub(r"Bài (\d+)(?:--(\d+))?(?![\d.]\d|[a-z])", bai, t)
        return thay_ngoai_nguon(s, g)

    for s in st:
        for key in ("teacher_note", "solution"):
            if key in s:
                s[key] = fn(s[key])
        s["blocks"] = [walk_str({kk: vv for kk, vv in b.items() if kk != "label"}, fn) | {"label": b["label"]}
                       if b["type"] == "problem" else walk_str(b, fn) for b in s["blocks"]]
    return d, map_bai, map_hinh


def main():
    ket = {}
    # ── P2 ──
    d2, mb2, mh2 = sua_phieu("2", bo_vidu_tv=True)
    st = d2["stages"]
    st[2]["teacher_note"] = (
        "Khoảng 18 phút: HS làm 7 câu Nhận biết (Bài 1--7): ba cơ chế chuyển góc nội tiếp trong $(O)$ "
        "(cùng chắn cung, hai cung bằng nhau, góc chắn nửa đường tròn), hai chiều đồng dạng $\\leftrightarrow$ "
        "hệ thức tích và hệ thức bình phương; GV chữa miệng.")
    st[3]["teacher_note"] = (
        "Ví dụ 1 mẫu cho Bài 8 và Bài 9 (góc chắn nửa đường tròn $90^\\circ$ + góc chung suy đồng dạng, ra hệ "
        "thức tích); Ví dụ 2 mẫu cho Bài 10 (dây vuông góc đường kính tạo hai cung bằng nhau suy hệ thức bình "
        "phương). Bài 8--10 HS tự vẽ hình vào vở và tự trình bày.")
    ghi(F["2"], d2)
    ket["2"] = (mb2, mh2)

    # ── P3 ──
    d3, mb3, mh3 = sua_phieu("3")
    st = d3["stages"]
    st[2]["teacher_note"] = (
        "Khoảng 17 phút: HS làm nhanh Bài 1--7; GV chữa miệng. Bài 1, 2 đọc góc chắn nửa đường tròn và góc "
        "nội tiếp cùng chắn cung khi kẻ đường kính phụ; Bài 3, 5 thay $AK = 2R$, $MO \\cdot MN = 2R^2$; Bài 4 "
        "suy góc tương ứng (dùng ở Ví dụ 2); Bài 6 chọn cặp tam giác từ hệ thức tích cần chứng minh; Bài 7 "
        "bắc cầu qua tích trung gian (dùng ở Bài 10).")
    # "Bài 9, 10" cũ: số thứ hai không có chữ "Bài" nên regex không đổi ⇒ sửa tay
    assert "Bài 8, 10 HS tự làm" in st[3]["teacher_note"]
    st[3]["teacher_note"] = st[3]["teacher_note"].replace("Bài 8, 10 HS tự làm", "Bài 8, 9 HS tự làm")
    ghi(F["3"], d3)
    ket["3"] = (mb3, mh3)

    # ── P4 ──
    d4, mb4, mh4 = sua_phieu("4")
    st = d4["stages"]
    st[2]["teacher_note"] = (
        "Khoảng 18 phút: HS làm nhanh Bài 1--7 để ôn đủ mảnh ghép cho phần sau: góc cùng chắn cung trong tứ "
        "giác nội tiếp (Bài 1), góc ngoài tứ giác nội tiếp (Bài 2), bốn điểm trên $(O)$ tạo tứ giác nội tiếp "
        "(Bài 3), hai chiều tam giác đồng dạng $\\leftrightarrow$ hệ thức tích (Bài 4, Bài 5), góc chung "
        "(Bài 6), bắc cầu góc và bắc cầu hai tích (Bài 7). Đổi tên góc trùng tia ôn ở BTVN (Bài 13).")
    # print_gate: bỏ NB Bài 4 làm trang 4 bản HS hụt đáy 6,3cm (khối Vận dụng không lọt) ⇒ co hình Ví dụ 1
    vd1 = next(b for b in st[3]["blocks"] if b["type"] == "noted" and "\\textbf{Ví dụ 1.}" in b["text"])
    assert "max totalheight=4.3cm" in vd1["text"]
    vd1["text"] = vd1["text"].replace("max totalheight=4.3cm", f"max totalheight={VD1_P4_CM}cm")
    ghi(F["4"], d4)
    ket["4"] = (mb4, mh4)

    # ── Thuyết minh ──
    tm = doc(F["tm"])
    nb_doi = {"2": 4, "3": 4, "4": 3}   # chỉ số dòng NB chuyển (0-based) = NB5, NB5, NB4
    for code, idx in nb_doi.items():
        p = next(x for x in tm["phieu"] if x["code"] == code)
        rows = p["rows"]
        r = rows.pop(idx)
        assert r["band"] == "NB" and r["onclass"] == 1, (code, r)
        r["onclass"], r["btvn"] = 0, 1
        r["dang"] = "BTVN " + r["dang"]
        k = max(n for n, x in enumerate(rows) if x["band"] == "NB") + 1
        rows.insert(k, r)
        for n, x in enumerate(rows, 1):
            x["stt"] = n
        p["mien_sgk"] = p["mien_sgk"].replace(
            "trên lớp bố trí 8 NB + 2 TH + 1 VD = 71′ (tỉ lệ NB $28\\%$ vì phiếu hình vận dụng cần 2 TH + 1 VD tự "
            "vẽ hình), còn BTVN gồm 2 NB + 1 TH + 1 VD ($\\approx$ 37′) do quỹ 40′.",
            f"trên lớp bố trí 7 NB + 2 TH + 1 VD = {PHUT['luyen']}′ luyện tập $+$ {PHUT['vidu']}′ ví dụ "
            f"$=$ {PHUT['tong']}′ (trong buổi 80′ $+12\\%$; tỉ lệ NB $\\approx {PHUT['nb_pct']}\\%$ vì phiếu hình "
            f"vận dụng cần 2 TH + 1 VD tự vẽ hình), còn BTVN gồm 3 NB + 1 TH + 1 VD ($\\approx$ {PHUT['btvn']}′).")
        assert f"{PHUT['luyen']}′ luyện tập" in p["mien_sgk"], code
    p2 = next(x for x in tm["phieu"] if x["code"] == "2")
    r = next(x for x in p2["rows"] if "gk2-trung-vuong-2024-IV2" in x.get("source_refs", []))
    r["dang"] = ("Bài (TH — hai đường kính vuông góc): Hai đường kính $AB \\perp CD$, chuyển góc để chứng minh "
                 "$SF \\cdot SO = SK \\cdot SD$ (Thi thử vào 10 lần 5 Chương Mỹ 2025--2026, Bài IV.2b).")
    r["vidu"], r["gian_giao"] = 0, ""
    r["source_refs"] = [s for s in r["source_refs"] if s != "gk2-trung-vuong-2024-IV2"]

    tm["vidu"] = [
        s.replace("P2 và P5 mỗi phiếu 2 ví dụ TH $+$ 1 ví dụ VD; P3, P4 mỗi phiếu 1 ví dụ TH $+$ 1 ví dụ VD;",
                  "P2, P3, P4 mỗi phiếu 1 ví dụ TH $+$ 1 ví dụ VD; P5 có 2 ví dụ TH $+$ 1 ví dụ VD;")
        for s in tm["vidu"]]
    assert any("P2, P3, P4 mỗi phiếu" in s for s in tm["vidu"])

    tl = tm["thoiluong"]
    thay = {
        "Cụm P2--P4: mỗi buổi 8 NB $+$ 2 TH $+$ 1 VD trên lớp $=$ 71′ (Thầy chốt ``$\\le$ 71′ thì nâng quỹ'').":
            f"Cụm P2--P4: mỗi buổi 7 NB $+$ 2 TH $+$ 1 VD trên lớp $=$ {PHUT['luyen']}′ luyện tập (Thầy chốt "
            f"``$\\le$ 71′ thì nâng quỹ'').",
        "Tỉ lệ NB 28\\% (thấp hơn mốc 40\\%) vì phiếu hình VD cần giữ đủ 2 TH $+$ 1 VD HS tự vẽ hình trong 71′; "
        "thêm NB thì phải bớt bài tự luận ra hệ thức tích.":
            f"Tỉ lệ NB $\\approx {PHUT['nb_pct']}\\%$ (thấp hơn mốc 40\\%) vì phiếu hình VD cần giữ đủ 2 TH $+$ 1 VD "
            f"HS tự vẽ hình trong {PHUT['luyen']}′; thêm NB thì phải bớt bài tự luận ra hệ thức tích.",
        "BTVN mỗi buổi 2 NB $+$ 1 TH $+$ 1 VD ($\\approx$ 37′) vì quỹ 40′; cả 3 phiếu có 9 bài tự luận thi thật "
        "trên lớp $+$ 6 bài tự luận BTVN.":
            f"BTVN mỗi buổi 3 NB $+$ 1 TH $+$ 1 VD ($\\approx$ {PHUT['btvn']}′, quỹ 40′; 1 câu NB mỗi phiếu dời từ "
            f"lớp xuống để cân giờ); cả 3 phiếu có 9 bài tự luận thi thật trên lớp $+$ 6 bài tự luận BTVN.",
        "Giờ trên lớp theo định mức: ví dụ GV giảng 27′ (P2), 20′ (P3, P4) $+$ luyện tập 71′ — vượt buổi 80′, cần "
        "Thầy chốt nâng quỹ (PDF thuyết minh build bằng \\texttt{--force}).":
            f"Giờ trên lớp theo định mức: ví dụ GV giảng {PHUT['vidu']}′ (P2, P3, P4 mỗi phiếu 1 ví dụ TH $+$ 1 ví dụ "
            f"VD) $+$ luyện tập {PHUT['luyen']}′ $=$ {PHUT['tong']}′, trong buổi 80′ $+12\\%$ (P2 bỏ ví dụ GK2 Trưng "
            f"Vương 2024--2025, mỗi phiếu dời 1 NB xuống BTVN).",
    }
    for cu, moi in thay.items():
        assert cu in tl, cu[:60]
        tl[tl.index(cu)] = moi

    ly = tm["lythuyet"]
    cu = ("Mỗi buổi trên lớp gồm 8 NB + 2 TH + 1 VD (71′, tỉ lệ NB $28\\%$ vì phiếu hình vận dụng cần 2 TH + 1 VD "
          "tự vẽ hình trong 71′)")
    moi = (f"Mỗi buổi trên lớp gồm 7 NB + 2 TH + 1 VD ({PHUT['luyen']}′ luyện tập $+$ {PHUT['vidu']}′ ví dụ, tỉ lệ "
           f"NB $\\approx {PHUT['nb_pct']}\\%$ vì phiếu hình vận dụng cần 2 TH + 1 VD tự vẽ hình)")
    k = next(i for i, s in enumerate(ly) if cu in s)
    ly[k] = ly[k].replace(cu, moi)
    ghi(F["tm"], tm)

    for code, (mb, mh) in ket.items():
        print(f"P{code} bài:", {a: b for a, b in mb.items() if a != b}, "· hình:",
              {a: b for a, b in mh.items() if a != b})


if __name__ == "__main__":
    main()
