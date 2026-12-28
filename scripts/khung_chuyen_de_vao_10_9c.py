#!/usr/bin/env python3
"""Khung chuyên đề ôn vào 10 lớp 9C (CĐ 2 - CĐ 17), số liệu tính từ ngân hàng vào 10 Hà Nội.

Chỉ lập khung cho Thầy duyệt, không dựng phiếu. Mỗi chuyên đề một buổi Hình 90 phút (tuần 34 - 47).
Chạy:  .venv/bin/python scripts/khung_chuyen_de_vao_10_9c.py [--ghi]
"""
from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json"
OUT = ROOT / "outputs/lop-9/on-thi-vao-10/lop-c/KHUNG-CHUYEN-DE-VAO-10-LOP-9C.md"
CAN_CO = ("I.1", "I.2", "II.2", "II.3", "IV.1", "IV.2", "V")


def phan_y(cau: dict, y: dict) -> str:
    """Cắt đúng phần đề của một ý."""
    de, nhan = cau["de"], y["nhan"].strip()
    if not nhan:
        return de
    i = de.rfind("\n" + nhan)
    i = i if i >= 0 else de.rfind(nhan)
    if i < 0:
        return de
    doan = de[i:]
    for sau in cau["y"][cau["y"].index(y) + 1:]:
        j = doan.find("\n" + sau["nhan"], 2)
        if j > 0:
            return doan[:j]
    return doan


def loai_ii3(t: str) -> str:
    t = re.sub(r"\s+", " ", t).strip()
    if re.search(r"giá trị nguyên (lớn|nhỏ) nhất\.?$|giá trị nguyên (lớn|nhỏ) nhất của P|nguyên (lớn|nhỏ) nhất\.?$"
                 r"|không (có|nhận) giá trị|không phải là số nguyên|là số nguyên tố\.?$|giá trị nguyên tố|P²/4", t):
        return "nguyen"
    if re.search(r"nhỏ nhất (của|P)|lớn nhất (của|P)|đạt giá trị (lớn|nhỏ)|GTLN|GTNN", t) and not re.search(r"[<>≤≥]|\|P|âm", t):
        return "cuc_tri"
    if re.search(r"[<>≤≥]|So sánh|\|P\||âm|P²|Chứng minh|\|A\|", t):
        return "so_sanh"
    return "nguyen" if re.search(r"nguyên|tự nhiên", t) else "phuong_trinh"


def thong_ke() -> tuple[int, dict, dict]:
    cau = json.loads(BANK.read_text())["ban_ghi"]
    de: dict = defaultdict(lambda: defaultdict(list))
    for c in cau:
        for y in c["y"]:
            de[c["ma_de"]][y["cau_so"]].append((y["ma_dang"], re.sub(r"\s+", " ", phan_y(c, y))))
    chuan = {k: v for k, v in de.items() if all(s in v for s in CAN_CO) and ("III.1" in v or "III.2" in v)}

    def co(ma, *vi_tri):
        return sum(any(m in ma for s in vi_tri for m, _ in v.get(s, [])) for v in chuan.values())

    tk = {
        "ghep_nhom": co({"D32"}, "I.1"), "bieu_do": co({"D31"}, "I.1"), "bang": co({"D30"}, "I.1"), "xs": co({"D34", "D35"}, "I.2"),
        "rut_gon": co({"D13"}, "II.2"), "lap_pt": co({"D29"}, "III.1", "III.2"), "lap_he": co({"D04"}, "III.1", "III.2"),
        "bpt": co({"D10"}, "III.1", "III.2"), "he_o_iii1": co({"D04"}, "III.1"), "pt_o_iii2": co({"D29"}, "III.2"),
        "viete": co({"D28"}, "III.3"),
    }
    for k in ("so_sanh", "nguyen", "cuc_tri", "phuong_trinh"):
        tk[k] = sum(loai_ii3(v["II.3"][0][1]) == k for v in chuan.values())
    ba_y = [v["IV.2"] for v in chuan.values() if len(v["IV.2"]) >= 3]
    b = [x[1][1] for x in ba_y]
    tk["hinh"] = len(ba_y)
    tk["y_a"] = sum(bool(re.search(r"nội tiếp|cùng (thuộc|nằm)|thuộc một đường tròn", x[0][1])) for x in ba_y)
    tk["b_ht"] = sum(bool(re.search(r"[A-Z]{2}\s?[·.]\s?[A-Z]{2}|[A-Z]{2}²|[A-Z]/[A-Z]|/[A-Z]{2}|đồng dạng|∽|~", t)) for t in b)
    tk["b_goc"] = sum(bool(re.search(r"∠|góc [A-Z]|phân giác|△[A-Z]+ cân", t)) for t in b)
    tk["b_vs"] = sum(bool(re.search(r"⊥|vuông góc|∥|//|song song", t)) for t in b)
    tk["b_tt"] = sum(bool(re.search(r"tiếp tuyến (của|với)", t)) for t in b)
    return len(chuan), tk, {c["id"]: c for c in cau}


def kiem_dap_so() -> None:
    """Kiểm đáp số các câu đích đại số."""
    import sympy as sp
    x, t, a = sp.symbols("x t a", real=True)
    # CĐ 5: 90/x - 90/(x+15) = 1/2
    assert [s for s in sp.solve(90 / x - 90 / (x + 15) - sp.Rational(1, 2)) if s > 0] == [45]
    # CĐ 6: hệ giá niêm yết; BPT ném rổ
    y = sp.symbols("y")
    assert sp.solve([x + y - 12, sp.Rational(3, 4) * x + sp.Rational(13, 20) * y - sp.Rational(83, 10)], [x, y]) == {x: 5, y: 7}
    assert sp.solveset(4 * t - (20 - t) - 50 >= 0, t, sp.S.Reals) == sp.Interval(14, sp.oo)
    # CĐ 10 (t = căn x): B rút gọn, rồi căn P < 2/3
    B = t / (t - 2) + 1 / (t + 2) - (5 * t - 2) / (t**2 - 4)
    assert sp.simplify(B - t / (t + 2)) == 0
    P = (t - 3) / (t + 2)
    assert sp.solveset(P - sp.Rational(4, 9) < 0, t, sp.Interval(3, sp.oo)) == sp.Interval.Ropen(3, 7)
    # CĐ 9
    B = (t**2 - 2 * t - 1) / (t**2 - 1) + 1 / (t - 1)
    assert sp.simplify(B - t / (t + 1)) == 0
    M = sp.simplify((2 * t + 5) / t * B)
    assert sp.simplify(M - 2 - 3 / (t + 1)) == 0 and sp.solve(M - 3, t) == [2] and sp.solve(M - 4, t) == [sp.Rational(1, 2)]
    # CĐ 14
    B = (2 * t - 21) / (t**2 - t - 6) + t / (t - 3) - 4 / (t + 2)
    assert sp.simplify((t + 2) / (1 + t) * B - 1 - 2 / (t + 1)) == 0
    # Viète: x1 < 0 < x2, 12 - 3x1 = 3x2
    r1, r2 = sorted(sp.solve(x**2 - 4 * x - 6, x), key=float)
    assert sp.simplify(2 * abs(r1 * r2) + 3 * abs(r1) - 3 * r2) == 0
    # CĐ 15: lợi nhuận (200+10x)(120-5x)
    L = (200 + 10 * a) * (120 - 5 * a)
    assert sp.solve(sp.diff(L, a), a) == [2] and L.subs(a, 2) == 24200


def ds(n: int, tong: int) -> str:
    return f"{n}/{tong} đề ({round(100 * n / tong)}%)"


def viet() -> str:
    n, k, cau = thong_ke()
    h = k["hinh"]
    # (tuần, lịch, tên, câu đề, tần suất, nội dung, đích, câu đích, đáp số, học liệu nối lại, đổi)
    CD = [
        ("34", "15-21/02", "CĐ 2-3. Bảng tần số, biểu đồ, xác suất", "I.1 + I.2 (1,5đ)",
         f"Ghép nhóm {ds(k['ghep_nhom'], n)}, biểu đồ {ds(k['bieu_do'], n)}; xác suất {ds(k['xs'], n)}",
         "NB, TH. Lập bảng tần số, tần số tương đối ghép nhóm; đọc biểu đồ; xác suất một và hai hành động", "Trọn Câu I", None,
         "", "Phiếu 7.1, 8.1, 8.2", ""),
        ("35", "22-28/02", "CĐ 4. Tính giá trị và rút gọn biểu thức chứa căn", "II.1 + II.2 (1,0đ)",
         f"Rút gọn {ds(k['rut_gon'], n)}", "NB, TH. Thay số; quy đồng hai mẫu, ba mẫu; mẫu đối dấu (4 - x)", "Câu II.1, II.2 có mẫu đối dấu",
         "v10-090-II", "A = 6/5; B đã cho sẵn kết quả để chứng minh", "Phiếu chương III: 1, 3", ""),
        ("36", "01-07/03", "CĐ 5. Lập phương trình bậc hai", "III.1 hoặc III.2 (1,0đ)",
         f"{ds(k['lap_pt'], n)}", "TH. Chuyển động (hai xe, xuôi ngược dòng) và năng suất; luyện chọn ẩn, đặt điều kiện, loại nghiệm",
         "Chuyển động, đến sớm hơn", "v10-141-III1", "Xe máy 45 km/h, ô tô 60 km/h", "Phiếu 6.4", ""),
        ("37", "08-14/03", "CĐ 6. Lập hệ phương trình. Lập bất phương trình", "III.1 hoặc III.2 (1,0đ)",
         f"Lập hệ {ds(k['lap_he'], n)}; lập BPT {ds(k['bpt'], n)}", "TH. Hệ: giảm giá %, lãi suất, mua bán. Thêm 2 câu lập BPT \"ít nhất, nhiều nhất\"",
         "Giảm giá phần trăm", "v10-133-III1", "Tủ lạnh 5 triệu, tivi 7 triệu đồng", "Chương I: phiếu 2, 3; chương II: phiếu 3", "Thêm lập BPT"),
        ("38", "15-21/03", "CĐ 7-8. Bốn điểm cùng thuộc một đường tròn, vẽ hình", "IV.2a (1,0đ)",
         f"{ds(k['y_a'], h)}", "NB, TH. Vẽ hình theo đề thật; hai góc vuông cùng nhìn một cạnh; hai tiếp tuyến", "Vẽ hình và làm trọn ý a", "v10-110-IV2", "Ý a: hai góc vuông ADB, AEB cùng nhìn AB", "Phiếu 5.2, 9.2, 9.3", ""),
        ("39", "22-28/03", "CĐ 10. So sánh P với một số, bất phương trình chứa căn", "II.3 (0,5đ)",
         f"{ds(k['so_sanh'], n)}", "TH, VD. Xét hiệu P - k; P và P²; P có trị tuyệt đối; căn P < k (nhớ P ≥ 0); kết hợp điều kiện", "Căn P < 2/3", "v10-070-II",
         "9 ≤ x < 49, x nguyên", "Chương III: phiếu 3; chương II: phiếu 3", "Dạy trước CĐ 9"),
        ("40", "29/03-04/04", "CĐ 9. Tìm x để P nhận giá trị nguyên", "II.3 (0,5đ)",
         f"{ds(k['nguyen'], n)}", "TH, VD. x nguyên: xét ước; x là số thực: chặn P giữa hai số rồi thử từng giá trị", "x là số thực, phải chặn khoảng", "v10-105-II",
         "M = 2 + 3/(√x + 1); x = 4 hoặc x = 1/4", "CĐ 10 (bước chặn khoảng)", "Dạy sau CĐ 10"),
        ("41", "05-11/04", "CĐ 12. Đẳng thức tích bằng tam giác đồng dạng", "IV.2b (1,5đ)",
         f"{ds(k['b_ht'], h)} có đẳng thức tích hoặc đồng dạng ở ý b", "TH, VD. Từ tích chọn hai tam giác, tìm hai cặp góc bằng nhau", "Có kẻ đường kính AM", "v10-150-IV2",
         "Ý b: tam giác ADB đồng dạng tam giác ACM", "Phiếu 5.4, 9.5, 9.6", ""),
        ("42", "12-18/04", "CĐ 13. Hai góc bằng nhau, phân giác; vuông góc, song song", "IV.2b (1,5đ)",
         f"Góc, phân giác {ds(k['b_goc'], h)}; vuông góc, song song {ds(k['b_vs'], h)}; tiếp tuyến {ds(k['b_tt'], h)}",
         "TH, VD. Chuyển góc qua tứ giác nội tiếp; phân giác; vuông góc, song song ở mức TH", "Tia phân giác qua hai tứ giác nội tiếp", "v10-037-IV2",
         "Ý b: DA là phân giác góc EDF, EH = EK", "Phiếu 5.3, 9.3, 9.4", "Tiếp tuyến chỉ còn 1 câu"),
        ("43", "19-25/04", "CĐ 11. Định lí Viète", "III.3 (0,5đ)",
         f"{ds(k['viete'], n)}", "TH, VD. Biểu thức của hai nghiệm; cho sẵn một nghiệm; tìm m theo hệ thức", "Hệ thức có trị tuyệt đối, hai nghiệm trái dấu", "v10-031-III3",
         "m = 4", "Phiếu 6.2, 6.3", "Đưa lại, thay chỗ CĐ 14"),
        ("44", "26/04-02/05", "CĐ 15. Câu V, chọn ý nên làm", "V + IV.2c (0,5đ mỗi ý)",
         "Câu cuối đề: bài tối ưu thực tế có ở hầu hết đề", "TH, VD. Chỉ luyện một khuôn: tăng giảm giá, lập biểu thức bậc hai rồi đưa về bình phương. IV.2c chỉ dặn cách viết phần chắc chắn đúng",
         "Giá bán để lợi nhuận lớn nhất", "v10-019-V", "620 000 đồng một đôi", "Chương II: phiếu 2", "Không giải trọn IV.2c"),
        ("45", "03-09/05", "CĐ 16. Lỗi trình bày phần Đại số", "Câu I, II, III", "Lấy từ bài thi thử của lớp", "Sửa bài làm có lỗi: điều kiện, đơn vị, kết luận",
         "Dựng sau khi có bài thi thử", None, "", "Bài làm TT03-TT13", ""),
        ("46", "10-16/05", "CĐ 17. Lỗi trình bày Hình, cách làm bài 120 phút", "Câu IV, cả đề", "Lấy từ bài thi thử của lớp", "Sửa lời giải thiếu căn cứ; chia giờ theo điểm từng ý",
         "Dựng sau khi có bài thi thử", None, "", "Bài làm TT03-TT14", ""),
        ("47", "17-23/05", "Dự phòng: CĐ 14. Giá trị lớn nhất, nhỏ nhất của P", "II.3 (0,5đ)",
         f"{ds(k['cuc_tri'], n)}", "TH, VD. Chỉ dạy nếu lớp đã chắc CĐ 9, 10", "P = a + b/(√x + c)", "v10-134-II",
         "M lớn nhất bằng 3 khi x = 0", "CĐ 10", "Chuyển xuống dự phòng"),
    ]
    d = ["# Khung chuyên đề ôn vào 10, lớp 9C", "",
         f"Số liệu: {n} đề có đủ cấu trúc của Sở trong ngân hàng vào 10 Hà Nội ({h} đề có bài hình đủ ba ý). "
         "Riêng phân loại Câu II.3 và Câu IV.2b do máy tách theo câu chữ nên có thể lệch vài đề.", "",
         "## 1. Những chỗ khác lịch đang ghi", "",
         f"1. **Đưa Viète trở lại (tuần 43), chuyển CĐ 14 xuống dự phòng.** Viète có ở {ds(k['viete'], n)}, nhưng từ sau Tết không có buổi ôn riêng. "
         f"Giá trị lớn nhất, nhỏ nhất của P chỉ có ở {ds(k['cuc_tri'], n)}.",
         f"2. **Dạy CĐ 10 trước CĐ 9.** So sánh, bất phương trình có ở {ds(k['so_sanh'], n)}, P nguyên {ds(k['nguyen'], n)}. Bài P nguyên với x là số thực cũng cần bước chặn khoảng của CĐ 10.",
         f"3. **Thêm lập bất phương trình vào CĐ 6.** Dạng này có ở {ds(k['bpt'], n)} mà lịch chưa có buổi nào.",
         f"4. **Không gắn III.1 với phương trình, III.2 với hệ.** {k['he_o_iii1']} đề hỏi lập hệ ở III.1 và {k['pt_o_iii2']} đề hỏi lập phương trình ở III.2. HS phải tự chọn cách lập.",
         "5. **Sửa nhãn trên lịch:** CĐ 4 là Câu II.1, II.2 (đang ghi I.1, I.2); CĐ 2-3 là 1,5 điểm (đang ghi 2,0); CĐ 5 là 1,0 điểm (đang ghi 2,0).", "",
         "## 2. Lịch và nội dung", "",
         "| Tuần | Chuyên đề | Câu đề, điểm | Có trong đề | Dạy gì | Khác lịch cũ |", "|---|---|---|---|---|---|"]
    for t in CD:
        d.append(f"| {t[0]} ({t[1]}) | **{t[2]}** | {t[3]} | {t[4]} | {t[5]} | {t[10] or '-'} |")
    d += ["", "## 3. Bài đích của từng buổi", "",
          "Cuối buổi HS tự làm được bài này. Đề chép từ ngân hàng; khi dựng phiếu sẽ đối chiếu lại với ảnh đề gốc.", ""]
    for t in CD:
        if not t[7]:
            continue
        c = cau[t[7]]
        de = re.sub(r"\s*\n\s*", "  \n> ", c["de"].strip())
        d += [f"### {t[2]}", "", f"{t[6]}. Nguồn: {c['nguon']} ([đề gốc](../../../../{c['file']})). Đã học ở: {t[9]}.", "", f"> {de}", "", f"Đáp số: {t[8]}.", ""]
    d += ["## 4. Số câu mỗi buổi", "",
          "Mỗi buổi 90 phút: ví dụ 25 phút, HS luyện 55 phút, nghỉ 10 phút. Xếp hết NB, đến TH, rồi VD.", "",
          "| Loại buổi | Trên lớp | Phút luyện |", "|---|---|---|",
          "| Không có VD (CĐ 2-3, 4, 5, 6) | 4 NB + 4 TH | 50 |",
          "| Có VD, đại số (CĐ 9, 10, 11, 14, 15) | 4 NB + 3 TH + 1 VD | 56 |",
          "| Hình, ý a (CĐ 7-8) | 4 NB + 3 TH tự vẽ hình | 55 |",
          "| Hình, ý b (CĐ 12, 13) | 2 NB + 2 TH + 1 VD tự vẽ hình | 56 |", "",
          "BTVN 4-6 bài, chỉ luyện lại cách làm đã dạy trên lớp. Câu đã dùng ở phiếu chương, chuyên đề khác và đề thi thử thì không dùng lại. "
          "Đề chính thức 2025, 2026 để dành cho thi thử.", ""]
    return "\n".join(d)


if __name__ == "__main__":
    kiem_dap_so()
    noi_dung = viet()
    if "--ghi" in sys.argv:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(noi_dung)
        print("Đã ghi", OUT.relative_to(ROOT))
    else:
        print(noi_dung)
