#!/usr/bin/env python3
"""Thuyết minh chương IV Hình học 9C (Hệ thức lượng trong tam giác vuông) — dựng lại theo luật 30/11.

Bám tab 'Dạng Ch.IV lớp 9C' (7 dạng dạy: C4-01, C4-02, C4-03, C4-05, C4-06, C4-07, C4-08;
bỏ C4-04 và C4-09) và ngân hàng chuong-04.json (577 câu quét lại 14/12/2026).

4 buổi 90 phút (quỹ Hình 9C: 25′ ví dụ + 55′ trên lớp + 10′ nghỉ; BTVN 40′; Buổi 4 có 45′ kiểm tra chương):
  - Phiếu 1 — Bài 11: Tỉ số lượng giác của góc nhọn (C4-01, C4-02)
  - Phiếu 2 — Bài 12: Hệ thức giữa cạnh và góc, giải tam giác vuông & Ứng dụng thực tế 1 tam giác vuông (C4-03, C4-05)
  - Phiếu 3 — Hệ thức về cạnh và đường cao trong tam giác vuông (chứng minh qua đồng dạng & đẳng thức đoạn thẳng) (C4-07, C4-08)
  - Phiếu 4 — Ôn tập cuối chương IV (ghép 2 tam giác vuông & hệ thức lượng giác) + Kiểm tra chương 45 phút

Chạy:
  .venv/bin/python scripts/tm_ch4_9c_luat_30_11.py [-v] [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-04.json"
OUT = ROOT / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong/thuyet-minh.json"
ROWS = {r["ma"]: r for r in json.loads(BANK.read_text(encoding="utf-8"))["rows"]}
SLUG = "thuyet-minh-lop-9c-chuong-04-he-thuc-luong-tam-giac-vuong"

LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}

TEN = {
    1: "Phiếu 1 — Bài 11: Tỉ số lượng giác của góc nhọn",
    2: "Phiếu 2 — Bài 12: Một số hệ thức giữa cạnh, góc trong tam giác vuông \\& ứng dụng",
    3: "Phiếu 3 — Hệ thức về cạnh và đường cao trong tam giác vuông",
    4: "Phiếu 4 — Luyện tập chung, ôn tập chương IV \\& kiểm tra chương (45 phút)",
}

# (loai: "vd"|"bai", ma, muc, so_the, ghi_chu)
PHIEU = [
    {
        "so": 1,
        "lop": [
            ("bai", "gk1-m-v-lomonoxop-2024-TN4", "NB", 1, "Nhận diện công thức sin, cos, tan, cot trong tam giác vuông"),
            ("bai", "sgk-4.21", "NB", 1, "Đọc trực tiếp tỉ số cos α từ hình tam giác vuông vẽ sẵn"),
            ("bai", "sgk-4.24", "NB", 1, "Nhận biết liên hệ tỉ số lượng giác hai góc phụ nhau"),
            ("bai", "sgk-4.25", "NB", 1, "Nhận biết giá trị lượng giác góc đặc biệt 30°"),
            ("bai", "sgk-b11-lt3", "NB", 1, "Giải thích sin 35° = cos 55°, tan 35° = cot 55°"),
            ("bai", "gk1-phuc-loi-2024-4-2/a", "NB", 1, "Dùng máy tính cầm tay tính tỉ số lượng giác (đề GK1)"),
            ("bai", "sgk-b11-lt5", "NB", 2, "Dùng máy tính cầm tay tìm số đo góc nhọn α"),
            ("vd", "gk1-ngoc-lam-2024-42/d", "TH", 1, "Tính giá trị biểu thức lượng giác từ đề GK1"),
            ("bai", "gk1-phuc-loi-2024-4-1/a", "TH", 1, "Tính 4 tỉ số lượng giác của góc nhọn biết hai cạnh góc vuông"),
            ("vd", "gk1-hoang-hoa-tham-2025-III1", "TH", 1, "Tính giá trị biểu thức lượng giác dùng cặp góc phụ nhau"),
            ("bai", "gk1-phan-chu-trinh-2025-III1", "TH", 1, "Tính giá trị biểu thức kết hợp góc phụ nhau và góc đặc biệt"),
            ("vd", "gk1-le-quy-don-2024-IV1", "VD", 1, "Tính tổng bình phương cos các góc phụ nhau bằng sin²α + cos²α = 1"),
            ("bai", "gk1-phu-chau-2025-III1", "VD", 1, "Tính giá trị biểu thức lượng giác phối hợp cặp góc phụ nhau (đề GK1)"),
        ],
        "btvn": [
            ("bai", "tl-scan-sach--tr011-1", "NB", 1, "Nhận biết hệ thức cơ bản sin²α + cos²α = 1"),
            ("bai", "cd9-tr082-4/a", "NB", 1, "Đổi tỉ số lượng giác sang góc phụ nhau"),
            ("bai", "sgk-4.5/a", "NB", 1, "Đổi tỉ số lượng giác về góc nhỏ hơn 45°"),
            ("bai", "sgk-4.6/a", "NB", 1, "Bấm máy tính cầm tay tính tỉ số lượng giác"),
            ("bai", "cd9-tr081-1/b", "NB", 1, "Bấm máy tính cầm tay tìm góc nhọn biết tan α"),
            ("bai", "sgk-4.1/a", "TH", 1, "Tính 4 tỉ số lượng giác của hai góc nhọn biết cạnh góc vuông và cạnh huyền"),
            ("bai", "ctst9-tr064-3/a", "TH", 1, "Tính giá trị biểu thức chứa góc đặc biệt 30°, 45°, 60°"),
            ("bai", "gk1-thanh-cong-2024-III1", "VD", 1, "Tính giá trị biểu thức kết hợp góc đặc biệt và góc phụ nhau (đề GK1)"),
        ],
    },
    {
        "so": 2,
        "lop": [
            ("bai", "sgk-4.2", "NB", 1, "Tính cạnh đối từ cạnh kề và góc nhọn 60°"),
            ("bai", "cd9-tr084-1", "NB", 2, "Tính cạnh x, y trong tam giác vuông có hình vẽ sẵn"),
            ("bai", "gk1-m-v-lomonoxop-2024-IV2/a", "NB", 2, "Tính số đo góc nhọn và cạnh còn lại biết 2 cạnh (đề GK1)"),
            ("bai", "gk1-giang-vo-2025-III/2", "NB", 2, "Tính độ sâu/quãng đường robot lặn trên 1 tam giác vuông (đề GK1)"),
            ("bai", "sgk-4.16", "NB", 1, "Tính chiều rộng dòng sông trên hình vẽ sẵn"),
            ("vd", "sgk-b12-vd4", "TH", 1, "Giải tam giác vuông biết cạnh góc vuông và một góc nhọn"),
            ("bai", "gk1-ban-mai-school-2024-4-1", "TH", 1, "Giải tam giác vuông biết AB = 10 cm và góc C = 42° (đề GK1)"),
            ("vd", "sgk-b12-lt1-1", "TH", 1, "Bài toán thực tế thang dài 3 m tựa tường (1 tam giác vuông)"),
            ("bai", "ck1-ba-dinh-2024-IV1", "TH", 1, "Bài toán thực tế xe đạp lên dốc nghiêng 6° (Câu IV.1 đề CK1)"),
            ("vd", "gk1-nghia-tan-2026-d2-III1/b", "VD", 1, "Bài toán thực tế thang cứu hộ đa bước (kết hợp góc an toàn)"),
            ("bai", "ck1-hoang-liet-2025-41/b", "VD", 1, "Bài toán thực tế tàu ngầm lặn kết hợp vận tốc và độ sâu"),
        ],
        "btvn": [
            ("bai", "cd9-tr084-2", "NB", 1, "Tính độ cao AC trên hình vẽ sẵn"),
            ("bai", "gk1-ngoc-lam-2024-42/a", "NB", 2, "Tính cạnh góc vuông AC và số đo góc C (đề GK1)"),
            ("bai", "gk1-ly-nam-de-2024-IV1/b", "NB", 1, "Kiểm tra điều kiện góc dốc lối xe lăn"),
            ("bai", "tl-1-ti-so-lu-tr006-4", "NB", 1, "Tính góc tạo bởi tia nắng mặt trời với mặt đất"),
            ("bai", "gk1-bat-trang-2025-3-2/a", "TH", 1, "Giải tam giác vuông ABC biết cạnh góc vuông và góc B"),
            ("bai", "ck1-chu-van-an-2024-IV1", "TH", 1, "Bài toán thực tế máy bay cất cánh tạo góc 30° (Câu IV.1 CK1)"),
            ("bai", "gk1-van-yen-2025-3/b", "VD", 1, "Bài toán thực tế máy bay cất cánh đạt độ cao hành trình 10 600 m (IV-09 đa bước, đề GK1)"),
        ],
    },
    {
        "so": 3,
        "lop": [
            ("bai", "de-thi-thu-ha-noi-nguyen-tat-thanh-2025-I2/a", "NB", 1, "Tính cạnh huyền bằng Pythagore trong tam giác vuông có đường cao"),
            ("bai", "sgk-4.22", "NB", 1, "Nhận diện tỉ số sin góc nhọn trong tam giác vuông MNP"),
            ("bai", "sgk-4.23", "NB", 1, "Nhận diện tỉ số tan B trong tam giác vuông ABC"),
            ("bai", "sgk-4.17", "NB", 1, "Tính số liệu còn thiếu trên hình tam giác vuông vẽ sẵn"),
            ("bai", "gk1-thach-ban-2024-IV1/a", "NB", 2, "Tính cạnh huyền và tỉ số lượng giác trong tam giác vuông có đường cao"),
            ("bai", "gk1-nghia-tan-2026-d3-III2/a", "NB", 2, "Tính cạnh AC và góc B trong tam giác vuông có đường cao"),
            ("vd", "gk1-nghia-tan-2024-IV/1", "TH", 1, "Chứng minh ΔABH ∽ ΔCAH để suy ra AH² = BH·HC (không dùng thẳng công thức)"),
            ("bai", "gk1-ngoc-thuy-2025-IV2/b", "TH", 1, "Chứng minh ΔABH ∽ ΔCBA và suy ra AB² = BH·BC"),
            ("vd", "gk1-chu-van-an-2024-42/a", "TH", 1, "Tính BC, HB, AH từ hai cạnh góc vuông sau khi chứng minh hệ thức"),
            ("bai", "gk1-ngo-sy-lien-2024-d2-3-2/a", "TH", 1, "Tính độ dài AB, AC, AH biết BC = 8 cm và BH = 2 cm"),
            ("vd", "gk1-phan-dinh-giot-2024-4/b", "VD", 1, "Kẻ hình chiếu M, N của H lên AB, AC; chứng minh AM·AB = AN·AC"),
            ("bai", "gk1-co-nhue-2-2025-III2/b", "VD", 1, "Chứng minh ME·MN = MF·MP và góc MEF bằng góc MPN"),
        ],
        "btvn": [
            ("bai", "gk1-giang-vo-2024-IV/a", "NB", 2, "Tính số đo góc B và cạnh AC trong tam giác vuông"),
            ("bai", "cd9-tr093-2", "NB", 1, "Nhận diện tỉ số HA/HC theo góc nhọn B trên hình có đường cao AH"),
            ("bai", "gk1-ai-mo-2025-d1-IV1/a", "NB", 2, "Tính góc B và cạnh AC từ cạnh huyền và đường cao"),
            ("bai", "gk1-ngo-sy-lien-2024-d1-III1/a", "TH", 1, "Tính BC, AH và số đo góc B khi AB = 6 cm, AC = 8 cm"),
            ("bai", "gk1-bat-trang-2025-3-2/b", "TH", 1, "Chứng minh hệ thức BC = AB·cos B + AC·cos C"),
            ("bai", "gk1-nguyen-cong-tru-2024-32/b", "VD", 1, "Chứng minh ΔAMB ∽ ΔIMA và suy ra sin² ∠ABM = IM/BM (IV-13, đề GK1)"),
        ],
    },
    {
        "so": 4,
        "kt": 45,
        "lop": [
            ("vd", "sgk-b11-vd3", "NB", 1, "Ôn nhanh cách đổi tỉ số lượng giác về góc nhỏ hơn 45°"),
            ("bai", "cd9-tr078-3/b", "NB", 1, "Ôn nhanh tỉ số lượng giác hai góc phụ nhau"),
            ("bai", "ck1-cau-giay-2024-IV1", "TH", 1, "Ôn Câu IV.1 đề CK1: bài toán thực tế lối xe lăn (1 tam giác vuông)"),
            ("vd", "gk1-van-yen-2025-4/b", "VD", 1, "Chứng minh đẳng thức lượng giác HN·AC = HA·HC và HN = AB·sin² B (IV-13, đề GK1)"),
            ("bai", "gk1-chu-van-an-2024-42/c", "VD", 1, "Chứng minh đẳng thức lượng giác BE = BC·cos³ B trong tam giác vuông có đường cao (IV-13, đề GK1)"),
        ],
        "btvn": [
            ("bai", "sgk-4.3", "NB", 1, "Ôn tính cạnh huyền từ góc 30° và cạnh đối 5 cm"),
            ("bai", "sgk-4.4", "NB", 1, "Ôn tính góc giữa đường chéo và cạnh hình chữ nhật"),
            ("bai", "sgk-4.7", "NB", 1, "Ôn bấm máy tính cầm tay tìm góc nhọn x"),
            ("bai", "sgk-4.29", "NB", 1, "Ôn viết tỉ số lượng giác góc nhọn α trên hình sẵn"),
            ("bai", "cd9-tr093-3", "NB", 1, "Ôn nhận diện tỉ số HA/AC theo góc nhọn B"),
            ("bai", "gk1-ngo-sy-lien-2024-d1-III1/b", "TH", 1, "Ôn chứng minh hệ thức lượng giác AB·cos B + AC·cos C = BC"),
            ("bai", "tl-3-ung-dung-tr002-8", "TH", 1, "Ôn bài toán thực tế hải đăng quan sát thuyền hai lần (góc hạ 30°, 45°)"),
            ("bai", "gk1-bat-trang-2025-4", "VD", 1, "Ôn bài toán thực tế ghép 2 tam giác vuông: đo chiều cao ngọn núi (IV-10, đề GK1)"),
        ],
    },
]

LT = {
    1: {"gk1-m-v-lomonoxop-2024-TN4", "sgk-4.24"},
    2: {"sgk-4.2", "sgk-4.16"},
    3: {"de-thi-thu-ha-noi-nguyen-tat-thanh-2025-I2/a"},
}

_KY = (
    ("√", r"$\surd$"), ("→", r"$\to$"), ("⇒", r"$\Rightarrow$"), ("≠", r"$\ne$"), ("≤", r"$\le$"),
    ("≥", r"$\ge$"), ("·", r"$\cdot$"), ("±", r"$\pm$"), ("∈", r"$\in$"), ("∀", r"$\forall$"),
    ("π", r"$\pi$"), ("△", r"$\triangle$"), ("Δ", r"$\triangle$"), ("∠", r"$\angle$"),
    ("⊥", r"$\perp$"), ("∥", r"$\parallel$"), ("∽", r"$\backsim$"),
    ("α", r"$\alpha$"), ("β", r"$\beta$"), ("×", r"$\times$"),
    ("²", r"$^2$"), ("³", r"$^3$"), ("°", r"$^\circ$"),
)


def tex(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("{", r"\{"), ("}", r"\}"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("_", r"\_"),
                 ("^", r"\^{}"), ("$", r"\$"), ("~", r"\~{}")):
        s = s.replace(a, b)
    for a, b in _KY:
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def rut(s: str, n: int = 300) -> str:
    s = s.strip()
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0] + " …"


def nguon_ngan(ma: str) -> str:
    n = ROWS[ma.split("/")[0]]["nguon"]
    n = re.sub(r"\s*\((tr\.PDF|tr\.in)[^)]*\)", "", n)
    n = re.sub(r"^Đề (KT|kiểm tra|thi) ", "", n)
    return n[:105]


def mo_ta(ma: str, ghi: str) -> str:
    base = ma.split("/")[0]
    assert base in ROWS, f"Mã không có trong ngân hàng: {base}"
    de = tex(rut(ROWS[base]["de"]))
    y = f" (ý {ma.split('/')[1]})" if "/" in ma else ""
    return f"{tex(ghi)}. Đề{y}: {de} \\textit{{({tex(nguon_ngan(ma))})}}"


def dung_phieu(p: dict) -> list[dict]:
    rows, cho = [], []
    stt = 0
    for doan in ("lop", "btvn"):
        for loai, ma, muc, the, ghi in p[doan]:
            if loai == "vd":
                cho.append((ma, ghi))
                continue
            stt += 1
            nhan = f"Bài {stt}" + (" (BTVN)" if doan == "btvn" else "")
            r = {
                "dang": f"\\textbf{{{nhan}.}} {mo_ta(ma, ghi)}",
                "band": muc,
                "loai": LOAI[muc],
                "decompose": "none",
                "vidu": 0,
                "onclass": the if doan == "lop" else 0,
                "btvn": the if doan == "btvn" else 0,
                "lythuyet": 1 if (doan == "lop" and ma in LT.get(p["so"], set())) else 0,
                "source_refs": [ma.split("/")[0]],
                "gian_giao": "",
            }
            if cho:
                vds = "; ".join(f"{tex(g)} \\textit{{({tex(nguon_ngan(m))})}}" for m, g in cho)
                r["dang"] = r["dang"].replace(".}", ".} \\textit{(có ví dụ mẫu: }" + vds + "\\textit{)}", 1)
                r["vidu"] = len(cho)
                r["gian_giao"] = "dien-khuyet"
                r["source_refs"] = [m.split("/")[0] for m, _ in cho] + r["source_refs"]
                cho = []
            rows.append(r)
    assert not cho, f"P{p['so']}: ví dụ cuối không có bài đi sau"
    for i, r in enumerate(rows, 1):
        r["stt"] = i
    return rows


def dung() -> dict:
    phieu = []
    for p in PHIEU:
        ph = {"code": str(p["so"]), "title": TEN[p["so"]], "so_ca": 1, "rows": dung_phieu(p)}
        if p.get("kt"):
            ph["kiem_tra_phut"] = p["kt"]
        phieu.append(ph)
    return {
        "slug": SLUG,
        "title": "Chương IV. Hệ thức lượng trong tam giác vuông (Bài 11 – Bài 12 SGK \\& hệ thức đường cao) — bản luật 30/11",
        "grade": "lop-9",
        "subject": "hinh-hoc",
        "tier": "C",
        "tuan": "04-07",
        "chuong": "chuong-04",
        "luat_16_11": True,
        "luat_30_11": True,
        "thoiluong": [
            "Buổi 1: 90 phút — Bài 11 Tỉ số lượng giác của góc nhọn (1 ca; SGK 4 tiết)",
            "Buổi 2: 90 phút — Bài 12 Một số hệ thức giữa cạnh, góc trong tam giác vuông \\& ứng dụng thực tế 1 tam giác vuông (1 ca; SGK 3 tiết)",
            "Buổi 3: 90 phút — Hệ thức về cạnh và đường cao trong tam giác vuông: chứng minh qua đồng dạng, tính độ dài, chứng minh đẳng thức (1 ca; bổ trợ đề GK1/CK1)",
            "Buổi 4: 90 phút — Ôn tập cuối chương IV (45 phút: ứng dụng thực tế ghép 2 tam giác vuông \\& hệ thức lượng giác) $+$ Kiểm tra chương IV (45 phút) (1 ca; SGK 4 tiết)",
            "\\textbf{Tổng 4 ca = 360 phút $\\approx$ 8 tiết} (SGK KNTT chương IV: 11 tiết + bổ trợ hệ thức đường cao). Dạy 7/9 dạng đã chốt trên tab Dạng Ch.IV lớp 9C (bỏ C4-04 giải tam giác thường và C4-09 cực trị VDC).",
        ],
        "kien_thuc_nen": [
            "Định lí Pythagore thuận và đảo trong tam giác vuông (Toán 8).",
            "Các trường hợp đồng dạng của tam giác vuông: góc – góc, hai cạnh góc vuông tỉ lệ (Toán 8) — nền tảng để tự chứng minh hệ thức đường cao.",
            "Nhận diện cạnh huyền, cạnh góc vuông và tính chất hai góc nhọn phụ nhau trong tam giác vuông (Toán 7–8).",
        ],
        "lythuyet": [
            "Xác định chính xác cạnh huyền, cạnh đối, cạnh kề ứng với từng góc nhọn (kể cả khi hình xoay hướng) và viết đúng 4 tỉ số $\\sin, \\cos, \\tan, \\cot$.",
            "Ghi nhớ tỉ số lượng giác hai góc phụ nhau, bảng giá trị các góc đặc biệt $30^\\circ, 45^\\circ, 60^\\circ$, và sử dụng thành thạo máy tính cầm tay cả hai chiều (tính tỉ số và tìm góc).",
            "Vận dụng hệ thức giữa cạnh và góc để giải tam giác vuông và mô hình hoá bài toán thực tế đo chiều cao, khoảng cách, góc nâng, góc hạ (mục tiêu làm trọn Câu IV.1 đề CK1/GK1 — xuất hiện 87\\% đề GK1, 65\\% đề CK1).",
            "Tự chứng minh các hệ thức cạnh – đường cao ($AH^2 = BH \\cdot CH$, $AB^2 = BH \\cdot BC$, $AB \\cdot AC = AH \\cdot BC$) thông qua tam giác đồng dạng trước khi áp dụng tính độ dài hoặc chứng minh đẳng thức đoạn thẳng (không học thuộc dùng thẳng).",
            "Trình bày bài hình đúng chuẩn bài thi: luôn mở đầu bằng ``Xét $\\triangle ABC$ vuông tại $A$'', nêu rõ định lí/hệ thức, giữ giá trị chính xác ở bước trung gian, làm tròn đúng một lần ở bước cuối kèm đơn vị và câu kết luận ``Vậy \\dots''.",
        ],
        "vidu": [
            "Phiếu 1: Chứng minh tam giác vuông bằng Pythagore đảo rồi tính 4 TSLG; tính biểu thức lượng giác dùng góc phụ nhau và $\\sin^2\\alpha + \\cos^2\\alpha = 1$.",
            "Phiếu 2: Giải tam giác vuông biết cạnh góc vuông và một góc nhọn; mô hình hoá thang tựa tường (1 tam giác vuông) và thang cứu hộ đa bước.",
            "Phiếu 3: Chứng minh $\\triangle ABH \\backsim \\triangle CAH \\Rightarrow AH^2 = BH \\cdot HC$; tính $BC, HB, AH$ từ hai cạnh góc vuông; chứng minh $AM \\cdot AB = AN \\cdot AC$ qua hình chiếu.",
            "Phiếu 4: Đổi góc phụ nhau và chứng minh đẳng thức lượng giác ($HN = AB \\cdot \\sin^2 B$, $BE = BC \\cdot \\cos^3 B$) bám nhóm hay thi nhất (IV-13) trước giờ kiểm tra chương 45 phút.",
        ],
        "dang_vd": [
            "Tính giá trị biểu thức lượng giác phối hợp góc đặc biệt, cặp góc phụ nhau và $\\sin^2\\alpha + \\cos^2\\alpha = 1$ từ đề GK1 (C4-02).",
            "Bài toán thực tế đa bước dùng tỉ số lượng giác trên 1 tam giác vuông (98 đề thi — IV-09) và 1 bài mở rộng ghép 2 tam giác vuông (IV-10).",
            "Chứng minh đẳng thức đoạn thẳng, hình chiếu (86 đề — IV-12: $ME \\cdot MN = MF \\cdot MP$) và đẳng thức lượng giác (51 đề — IV-13: $\\sin^2\\widehat{ABM} = IM/BM$, $HN = AB \\cdot \\sin^2 B$, $BE = BC \\cdot \\cos^3 B$) trong tam giác vuông có đường cao.",
        ],
        "loisai": [
            "Nhầm cạnh đối và cạnh kề khi đổi góc nhọn xét trong cùng một tam giác vuông hoặc khi tam giác vuông vẽ xoay ngược.",
            "Dùng thẳng hệ thức lượng đường cao ($AH^2 = BH \\cdot CH$, $AB^2 = BH \\cdot BC$) mà không chứng minh qua tam giác đồng dạng — mất điểm trình bày theo chương trình GDPT 2018.",
            "Làm tròn ở bước trung gian gây lệch kết quả cuối, hoặc nhầm giữa làm tròn đến độ và đến phút; quên bấm phím SHIFT khi tìm góc trên MTCT.",
            "Quên xét tam giác vuông tại đỉnh nào, thiếu đơn vị đo (cm, m) hoặc thiếu câu kết luận ``Vậy \\dots'' trong bài toán thực tế.",
        ],
        "kienthuc_nb": [
            "Định nghĩa 4 tỉ số lượng giác: $\\sin = \\text{đối}/\\text{huyền}$, $\\cos = \\text{kề}/\\text{huyền}$, $\\tan = \\text{đối}/\\text{kề}$, $\\cot = \\text{kề}/\\text{đối}$.",
            "Hai góc phụ nhau ($\\alpha + \\beta = 90^\\circ$): $\\sin\\alpha = \\cos\\beta$, $\\tan\\alpha = \\cot\\beta$; hệ thức $\\sin^2\\alpha + \\cos^2\\alpha = 1$.",
            "Hệ thức cạnh – góc: cạnh góc vuông $=$ cạnh huyền $\\cdot \\sin$ góc đối $=$ cạnh huyền $\\cdot \\cos$ góc kề $=$ cạnh góc vuông kia $\\cdot \\tan$ góc đối.",
            "Hai cặp tam giác vuông đồng dạng cơ bản khi kẻ đường cao $AH$: $\\triangle ABH \\backsim \\triangle CBA$ và $\\triangle ABH \\backsim \\triangle CAH$.",
        ],
        "phieu": phieu,
    }


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        oc = sum(r["onclass"] for r in p["rows"])
        bt = sum(r["btvn"] for r in p["rows"])
        vd = sum(r["vidu"] for r in p["rows"])
        print(f"P{p['code']} | dòng {len(p['rows']):2d} · ví dụ {vd} · lớp {oc} thẻ · BTVN {bt} thẻ")
        if "-v" in sys.argv:
            for r in p["rows"]:
                print(f"  {r['stt']:2} {r['band']} vd={r['vidu']} oc={r['onclass']} bt={r['btvn']} lt={r['lythuyet']} {r['dang'][:100]}")
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(ROOT))
