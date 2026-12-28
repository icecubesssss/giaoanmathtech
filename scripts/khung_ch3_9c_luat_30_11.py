#!/usr/bin/env python3
"""Khung chương III 9C (Đại số: Căn bậc hai và căn bậc ba) theo luật 30/11 — mỗi bài một dòng, chờ Thầy duyệt.

Thầy tick 14/12/2026: dạy C3-01..08, C3-10, C3-11; bỏ C3-09 (GTLN/GTNN) và bỏ III-16 (x ∈ R để P nguyên, 100% VDC).
4 phiếu = P1 Bài 7+8 · P2 Bài 9 phần 1 (biến đổi đơn giản, trục căn, PT chứa căn) · P3 Bài 9 phần 2 (Câu II rút gọn +
câu phụ BPT) · P4 Bài 10 căn bậc ba + tìm x nguyên để P nguyên (III-15) + ôn tập & kiểm tra chương 90′.
Gemini chọn câu (scripts/gemini/viec_khung_ch3_9c.py), script này kiểm máy rồi sinh .md.

Chạy:  .venv/bin/python scripts/khung_ch3_9c_luat_30_11.py [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03.json"
YFILE = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03/phan-dang-y.json"
OUT = (ROOT / "outputs/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
       / "ke-hoach-refactor-chuong-iii/KHUNG-CHUONG-III-LUAT-30-11.md")

RATE = {"lop": {"NB": 1.5, "TH": 6.0, "VD": 12.0}, "btvn": {"NB": 1.3, "TH": 5.2, "VD": 10.4},
        "vidu": {"NB": 1.0, "TH": 4.0, "VD": 8.0}}
MUC_TIEU = {"NB": 40, "TH": 40, "VD": 20}

KG = ROOT / "storage/preview/khung-ch3-9c/khung-gemini.json"
TEN = {
    1: "Bài 7 + Bài 8: Căn bậc hai, căn thức bậc hai và khai căn bậc hai với phép nhân, phép chia",
    2: "Bài 9 (phần 1): Biến đổi đơn giản biểu thức chứa căn và giải phương trình chứa căn",
    3: "Bài 9 (phần 2 — Câu II): Tính giá trị, quy đồng rút gọn biểu thức chứa căn và câu phụ so sánh / BPT",
    4: "Bài 10 + Luyện tập chung: Căn bậc ba, tìm x nguyên để P nguyên và kiểm tra chương III",
}
DANG = {
    1: "C3-01 căn bậc hai, ĐKXĐ, √(A²)=|A| · C3-02 khai căn tích/thương · C3-11 thực tế căn bậc hai",
    2: "C3-03 đưa thừa số, khử mẫu, trục căn, rút gọn số · C3-06 (III-12) PT chứa căn",
    3: "C3-04 tính giá trị tại x0 · C3-05 quy đồng rút gọn · C3-06 (III-13) P=k · C3-07 (III-14) BPT / so sánh P (đích VD)",
    4: "C3-10 căn bậc ba · C3-08 (III-15) tìm x nguyên để P nguyên · ôn C3-01..08, C3-10, C3-11",
}

SUA: dict = {
    1: {
        "btvn": {
            # Căn lồng 3 tầng là VDC (quá tầm 9C) → thay bằng bài thực tế hình vuông CTST mức VD chuẩn
            "tl-1-can-bac--tr006-2/9": [("bai", "ctst9-tr053-8", "VD", 1, "Thực tế: cắt hai mảnh hình vuông diện tích 24 cm² và 40 cm² từ tấm thép")],
        },
    },
    2: {
        "lop": {
            "ck1-ban-mai-2024-5a/b": [("bai", "ck1-quoc-oai-2024-2-1/a", "NB", 1, "rút gọn biểu thức căn đồng dạng 2√8 − 3√18 + 4√50")],
            "cd9-tr061-1/c": [("bai", "ctst9-tr050-5/a", "NB", 1, "đưa thừa số vào trong dấu căn 4√3")],
            # 3 câu NB cũ là khử mẫu/trục căn/giải PT 2–3 bước (band TH) → thay bằng NB 1 bước đúng chuẩn
            "tl-3-bien-oi--tr006-3/a": [("bai", "cd9-tr060-1/a", "NB", 1, "đưa thừa số vào căn rút gọn 1 bước 3√(1/3)")],
            "ctst9-tr056-2/a": [("bai", "cd9-tr057-1", "NB", 1, "so sánh √(4·25) và √4·√25 (quy tắc khai căn tích)")],
            "ck1-phan-dinh-giot-2024-I/a": [("bai", "cd9-tr058-1", "NB", 1, "so sánh √(16/25) và √16/√25 (quy tắc khai căn thương)")],
            "ck1-ban-mai-2024-5b/b": [("bai", "ck1-ngo-si-lien-2024-1/b", "TH", 1, "rút gọn biểu thức số phối hợp trục căn thức 2/(√3+1) + √((1−√3)²)")],
            "ck1-giang-bien-2025-d1-1-1/b": [("bai", "ck1-ta-quang-buu-2025-I1/a", "TH", 1, "rút gọn biểu thức số (√10 − √20)/(√4 − √8)")],
            # Bỏ ví dụ PT đặt ẩn phụ nghiệm vô tỉ 1 ± √5 (VDC, chưa học Δ); đổi bài VD sang PT tích theo √x nghiệm nguyên đẹp
            "tl-4a-giai-ph-tr001-1": [],
            "tl-4a-giai-ph-tr001-2/24": [("bai", "tl-4a-giai-ph-tr001-2/6", "VD", 1, "giải phương trình x − 5√x + 4 = 0 bằng phân tích thành nhân tử — đáp số: x ∈ {1; 16}")],
        },
        "btvn": {
            "ctst9-tr053-4/a": [("bai", "cd9-tr059-2", "NB", 1, "đưa thừa số ra ngoài rút gọn √20 − √5")],
            "gk1-newton-pascal-2026-I/b": [("bai", "ctst9-tr057-1/a", "NB", 1, "rút gọn biểu thức căn đồng dạng √24 − 4√6")],
            # 4 câu NB cũ là trục căn/giải PT 2–3 bước (band TH) → thay bằng NB 1 bước đúng chuẩn
            "ctst9-tr058-3/a": [("bai", "cd9-tr050-3/a", "NB", 1, "tính căn bậc hai số học √(4/25)")],
            "tl-3-bien-oi--tr006-4/1": [("bai", "cd9-tr051-2/a", "NB", 1, "so sánh √3 và √5")],
            "tl-2-lien-he--tr007-1/1": [("bai", "cd9-tr050-2/a", "NB", 1, "kiểm tra đúng/sai √49 = 7")],
            "tl-4a-giai-ph-tr004-2/1": [("bai", "cd9-tr063-1/a", "NB", 1, "nhận biết căn thức bậc hai √(x+1)")],
        },
    },
    4: {
        "btvn": {
            # Trục căn 2 bước (TH) → NB 1 bước; BPT mở rộng nghiệm vô tỉ (VDC) → BPT đề thi CK1 Tân Triều; Đ/S NTT → tự luận CK2 HBT
            "ctst9-tr055-1/a": [("bai", "cd9-tr053-1/a", "NB", 1, "dùng máy tính cầm tay tính gần đúng √0,35")],
            "tl-2-lien-he--tr007-3/c": [("bai", "ck1-tan-trieu-2025-2/3", "VD", 1, "câu phụ BPT chứa căn (đề CK1 Tân Triều 2025)")],
            "de-thi-thu-ha-noi-nguyen-tat-thanh-2025-1/d": [("bai", "ck2-hai-ba-trung-2024-II/3", "VD", 1, "tìm x nguyên để biểu thức nhận giá trị nguyên (đề CK2 Hai Bà Trưng 2024)")],
        },
    },
    3: {
        "lop": {
            "tl-1-can-bac--tr004-2/b": [("vd", "ck1-ba-dinh-2024-II/1", "NB", 1, "ví dụ NB: tính giá trị biểu thức A = √x/(√x+1) tại x = x0")],
            "tl-1-can-bac--tr004-5/b": [("bai", "ck1-chu-van-an-2024-I/1", "NB", 1, "tính giá trị A = (√x+4)/(√x+1) tại x0 (đề Chu Văn An 2024)")],
            # Bớt 5 bài TH sách giáo khoa trùng kiểu để cân tỉ lệ phút lớp gần mốc 40-40-20 (giữ trọn 8 bài TH đề thi)
            "sgk-3.22": [],
            "ctst9-tr059-10": [],
            "cd9-tr073-7/a": [],
            "ctst9-tr060-8/b": [],
            "cd9-tr072-3": [],
            "tl-4d-rut-gon-tr001-5/2b": [("vd", "ck1-dong-anh-2024-II/3", "VD", 1, "ví dụ VD: câu phụ so sánh / bất phương trình chứa căn (đề Đông Anh 2024)")],
        },
    },
}
CHEN: dict = {
    3: {
        "lop": {
            # Bù 17 thẻ NB Câu II.1 đề thi thật (III-09) để lớp P3 đạt ~38-41-21 (~115,5′ / 120′)
            "ck1-ban-mai-2024-1/a": [
                ("bai", "ck1-chu-van-an-2025-I/1", "NB", 1, "tính giá trị A = (√x+2)/(√x−1) tại x0 (đề Chu Văn An 2025)"),
                ("bai", "ck1-dong-da-2025-II/1", "NB", 1, "tính giá trị A = (√x+1)/(√x−3) tại x0 (đề Đống Đa 2025)"),
                ("bai", "ck1-duc-giang-2025-II/1", "NB", 1, "tính giá trị A = (√x+3)/(√x+1) tại x0 (đề Đức Giang 2025)"),
                ("bai", "ck1-ha-dong-2024-2/1", "NB", 1, "tính giá trị A = (√x+3)/(√x−3) tại x0 (đề Hà Đông 2024)"),
                ("bai", "ck1-hai-ba-trung-2024-III/1", "NB", 1, "tính giá trị A = (√x+1)/√x tại x0 (đề Hai Bà Trưng 2024)"),
                ("bai", "ck1-long-bien-2024-II/1", "NB", 1, "tính giá trị A = (√x+2)/√x tại x0 (đề Long Biên 2024)"),
                ("bai", "ck1-nguyen-du-2025-1/a", "NB", 1, "tính giá trị A = 5/(√x−2) tại x0 (đề Nguyễn Du 2025)"),
                ("bai", "ck1-nguyen-truong-to-2025-II/1", "NB", 1, "tính giá trị A = (2√x−1)/(√x+1) tại x0 (đề Nguyễn Trường Tộ 2025)"),
                ("bai", "ck1-nhat-tan-2024-III/1", "NB", 1, "tính giá trị A = (√x+4)/√x tại x0 (đề Nhật Tân 2024)"),
                ("bai", "ck1-nhat-tan-2025-II/1", "NB", 1, "tính giá trị A = √x/(√x+1) tại x0 (đề Nhật Tân 2025)"),
                ("bai", "ck1-phan-dinh-giot-2024-II/1", "NB", 1, "tính giá trị A = √x/(3√x+1) tại x0 (đề Phan Đình Giót 2024)"),
                ("bai", "ck1-phuong-ha-dong-2025-2/1", "NB", 1, "tính giá trị A = (√x−2)/(√x−3) tại x0 (đề Phường Hà Đông 2025)"),
                ("bai", "ck1-phuc-dong-2025-d902-II/1", "NB", 1, "tính giá trị A = (3+√x)/√x tại x0 (đề Phúc Đồng 902)"),
                ("bai", "ck1-phuc-dong-2025-d903-II/1", "NB", 1, "tính giá trị A = 5/(√x(√x+3)) tại x0 (đề Phúc Đồng 903)"),
                ("bai", "ck1-phuong-ba-dinh-2025-II/1", "NB", 1, "tính giá trị A = (√x+2)/(√x−3) tại x0 (đề Phường Ba Đình 2025)"),
                ("bai", "ck1-quoc-oai-2024-2-2/a", "NB", 1, "tính giá trị A = (√x−5)/3 tại x0 (đề Quốc Oai 2024)"),
                ("bai", "ck1-ta-quang-buu-2025-III/1", "NB", 1, "tính giá trị A = (x+3)/(√x−2) tại x0 (đề Tạ Quang Bửu 2025)"),
            ],
        },
    },
}
# 17/12/2026: 4 câu NB cũ là ví dụ CÓ LỜI GIẢI trong sách (như đề ch.I Thầy đã cho thay) → bài tập/thực hành cùng dạng;
# Câu 2a–c Ngô Sĩ Liên trùng biểu thức B với Phiếu 3 Bài 8 → CK2 Lê Hồng Phong. Đánh số lại Câu 1–9.
_LHP = "ck2-le-hong-phong-2025-II"
SUA_KT: dict = {
    "Câu 1a": ("Câu 1", "cd9-tr051-1", "NB", 0.75, 5, "C3-01: tìm căn bậc hai — đáp số: ±16; ±0,2; ±11/6"),
    "Câu 1b": ("Câu 2", "ctst9-tr042-4", "NB", 0.75, 4, "C3-01: ĐKXĐ và giá trị căn thức bậc hai — đáp số: x ≥ −2; 4,58"),
    "Câu 1c": ("Câu 3", "ctst9-tr047-7", "NB", 0.75, 4, "C3-10: giá trị căn thức bậc ba — đáp số: 4; −4; 4/5"),
    "Câu 1d": ("Câu 4", "ctst9-tr051-1", "NB", 0.75, 4, "C3-02: khai căn một tích (ý a, d) — đáp số: 3,2; 14"),
    "Câu 2a": ("Câu 5a", _LHP + "/1", "NB", 1, 4, "C3-04 (đề thi): tính A khi x = 9 — đáp số: 3/5"),
    "Câu 2b": ("Câu 5b", _LHP + "/2", "TH", 1, 10, "C3-05 (đề thi): chứng minh B = 3/(√x + 2)"),
    "Câu 2c": ("Câu 5c", _LHP + "/3", "VD", 1, 11, "C3-07 (đề thi): x nguyên lớn nhất để 5A + B ≤ 3 — đáp số: x = 2"),
    "Câu 3a": ("Câu 6a", "ck1-ngoi-sao-ha-noi-2024-1-1", "TH", 0.75, 8, "C3-03 (đề thi): rút gọn biểu thức số — đáp số: −2"),
    "Câu 3b": ("Câu 6b", "ck1-phuong-ha-dong-2025-1-1/b", "TH", 0.75, 8, "C3-03 (đề thi): rút gọn biểu thức số — đáp số: −3"),
    "Câu 4": ("Câu 7", "ck1-xuan-la-2024-3-2", "TH", 0.75, 8, "C3-06 (đề thi): phương trình chứa căn — đáp số: x = 7"),
    "Câu 5": ("Câu 8", "cd9-tr055-6", "TH", 0.75, 9, "C3-11: cạnh hình lập phương — đáp số: 60,4 cm"),
    "Câu 6": ("Câu 9", "de-thi-thu-ha-noi-dong-da-2025-d17-II/3", "VD", 1, 12,
              "C3-08 (đề thi): x nguyên để M nguyên lớn nhất — đáp số: x = 49"),
}
SOI: list[str] = []


def _nap():
    kg = json.loads(KG.read_text())
    ph, kt = [], []
    for so in sorted(kg, key=int):
        g = kg[so]
        p = {"so": int(so), "ten": TEN[int(so)], "dang": DANG[int(so)],
             "quy": {"lop": 57 if so == "4" else 120, "btvn": 90}, "kt": so == "4"}
        for doan in ("lop", "btvn"):
            sua = SUA.get(int(so), {}).get(doan, {})
            p[doan] = []
            chen = CHEN.get(int(so), {}).get(doan, {})
            for d in g[doan]:
                if d["ma"] in sua:
                    p[doan].extend(sua[d["ma"]])
                else:
                    p[doan].append((d["loai"], d["ma"], d["muc"], d["n_the"],
                                    d["ghi_chu"] + (f" — đáp số: {d['dap_so']}" if d.get("dap_so") else "")))
                p[doan].extend(chen.get(d["ma"], []))
            thieu = (set(sua) | set(chen)) - {d["ma"] for d in g[doan]}
            assert not thieu, f"SUA/CHEN P{so} {doan}: không thấy {thieu}"
        ph.append(p)
        for c in g.get("de_kt", []):
            if c["cau"] in SUA_KT:
                if SUA_KT[c["cau"]] is not None:
                    kt.append(SUA_KT[c["cau"]])
                continue
            kt.append((c["cau"], c["ma"], c["muc"], c["diem"], c["phut"], c["ghi_chu"] + f" — đáp số: {c['dap_so']}"))
    return ph, kt


PHIEU, DE_KT = _nap()


def norm(s: str) -> str:
    return re.sub(r"[\s.,;:()]+", "", s.lower())


def main() -> int:
    rows = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}
    yrows = json.loads(YFILE.read_text())["y"]
    y_by = {}
    for y in yrows:
        y_by.setdefault(y["id"], []).append(y)
    loi: list[str] = []
    canh_bao: list[str] = []

    def base(ma: str) -> str:
        return ma.split("/")[0]

    def nguon_ngan(ma: str) -> str:
        r = rows[base(ma)]
        n = re.sub(r"\s*\(tr\.PDF[^)]*\)", "", r["nguon"])
        n = re.sub(r"Đề (KT|kiểm tra) ", "", n)
        return n[:90]

    def la_kntt(ma: str) -> bool:
        n = rows[base(ma)]["nguon"]
        return "Kết nối" in n or "KNTT" in n

    de_norm = {}
    for ma, r in rows.items():
        de_norm.setdefault(norm(r["de"])[:160], []).append(ma)

    dung: dict[str, str] = {}
    md: list[str] = []
    tong: list[tuple] = []
    for p in PHIEU:
        md.append(f"## Phiếu {p['so']} — {p['ten']}\n")
        md.append(f"Dạng: {p['dang']}.\n")
        thong_ke = {}
        bang = {}
        stt = 0
        vd_stt = 0
        for doan in ("lop", "btvn"):
            muc_truoc = 0
            the = {"NB": 0, "TH": 0, "VD": 0}
            phut_vidu = 0.0
            cho_nguon = 0
            dong = []
            for loai, ma, muc, n_the, ghi in p[doan]:
                thu = {"NB": 1, "TH": 2, "VD": 3}[muc]
                if loai == "bai":
                    if thu < muc_truoc:
                        loi.append(f"P{p['so']} {doan}: {ma or ghi} mức {muc} đứng sau mức cao hơn")
                    muc_truoc = max(muc_truoc, thu)
                if ma is not None and ma.startswith("ngoai:"):
                    if ma in dung:
                        loi.append(f"P{p['so']}: {ma} đã dùng ở {dung[ma]}")
                    dung[ma] = f"P{p['so']} {doan}"
                elif ma is not None:
                    if base(ma) not in rows:
                        loi.append(f"P{p['so']}: mã {ma} không có trong ngân hàng")
                        continue
                    if ma in dung or base(ma) in dung:
                        loi.append(f"P{p['so']}: {ma} đã dùng ở {dung.get(ma) or dung.get(base(ma))}")
                    dung[ma] = dung[base(ma)] = f"P{p['so']} {doan}"
                    if loai == "bai" and muc == "NB" and la_kntt(ma):
                        loi.append(f"P{p['so']}: NB {ma} lấy SGK KNTT (cấm)")
                    band = rows[base(ma)]["band"]
                    ys = [y for y in y_by.get(base(ma), []) if ("/" not in ma or y["y"] == ma.split("/")[1])]
                    muc_ng = {y["muc"] for y in ys} or {band}
                    if loai != "mr" and muc not in muc_ng and not (muc == "TH" and muc_ng == {"NB"}):
                        canh_bao.append(f"P{p['so']} {ma}: khung {muc}, ngân hàng {'/'.join(sorted(muc_ng))}")
                    trung = [m for m in de_norm.get(norm(rows[base(ma)]["de"])[:160], []) if m != base(ma)]
                    if trung:
                        canh_bao.append(f"P{p['so']} {ma}: cùng nguyên văn với {', '.join(trung)}")
                if loai == "vd":
                    vd_stt += 1
                    vi = f"Ví dụ {vd_stt}"
                    phut_vidu += RATE["vidu"][muc]
                    the_txt = "–"
                    muc_txt = f"mẫu ({muc})"
                else:
                    stt += 1
                    vi = f"Bài {stt}"
                    the[muc] += n_the
                    the_txt = str(n_the)
                    muc_txt = muc
                if ma is None:
                    cho_nguon += n_the
                    nguon = "⚠️ CHỜ NGUỒN"
                elif ma.startswith("ngoai:"):
                    nguon = ma[6:] + " (nguyên văn, ngoài ngân hàng)"
                else:
                    nguon = f"`{ma}` — {nguon_ngan(ma)}"
                dong.append(f"| {vi} | {muc_txt} | {the_txt} | {nguon} | {ghi} |")
            rate = RATE[doan]
            ph = {k: the[k] * rate[k] for k in the}
            tp = sum(ph.values())
            tl = {k: round(100 * ph[k] / tp) if tp else 0 for k in ph}
            thong_ke[doan] = (the, tp, tl, cho_nguon, phut_vidu)
            bang[doan] = dong
            lech = [k for k in tl if abs(tl[k] - MUC_TIEU[k]) > 10]
            if doan == "lop" and lech and not p.get("kt"):
                canh_bao.append(f"P{p['so']} lớp: tỉ lệ phút {tl['NB']}-{tl['TH']}-{tl['VD']} lệch mốc 40-40-20 ở {', '.join(lech)}")
            if abs(tp - p["quy"][doan]) > 0.1 * p["quy"][doan]:
                canh_bao.append(f"P{p['so']} {doan}: {tp:.1f}′ lệch quỹ {p['quy'][doan]}′ quá 10%")
        (tl_, tpl, tll, cnl, pvd), (tb, tpb, tlb, cnb, _) = thong_ke["lop"], thong_ke["btvn"]
        dong_kt = " + kiểm tra chương 90′" if p.get("kt") else ""
        md.append(
            f"**Lớp {tpl:.1f}′ / {p['quy']['lop']}′**{dong_kt} (NB {tl_['NB']} thẻ, TH {tl_['TH']}, VD {tl_['VD']}; "
            f"tỉ lệ phút {tll['NB']}-{tll['TH']}-{tll['VD']}; ví dụ {pvd:.0f}′) · "
            f"**BTVN {tpb:.1f}′ / {p['quy']['btvn']}′** (NB {tb['NB']}, TH {tb['TH']}, VD {tb['VD']}) · "
            f"NB chờ nguồn: lớp {cnl} thẻ, BTVN {cnb} thẻ\n")
        for doan, ten in (("lop", "Trên lớp"), ("btvn", "BTVN")):
            md.append(f"**{ten}**\n")
            md.append("| Vị trí | Mức | Thẻ | Đề gốc (mã ngân hàng — nguồn) | Ghi chú |")
            md.append("|---|---|---|---|---|")
            md.extend(bang[doan])
            md.append("")
        tong.append((p["so"], tpl, p["quy"]["lop"], tll, tpb, cnl + cnb, tl_, tb))

    def loai_nguon(ma):
        if ma.startswith("ngoai:"):
            return "SGK CD/CTST lớp 6–8"
        n = rows[base(ma)]["nguon"]
        u = rows[base(ma)]["uu"]
        if "Cánh" in n:
            return "CD"
        if "Chân trời" in n or "CTST" in n:
            return "CTST"
        if la_kntt(ma):
            return "SGK KNTT"
        return "đề thi" if u.startswith("Ưu tiên 1") else "tài liệu"

    dem = {}
    for p in PHIEU:
        for doan in ("lop", "btvn"):
            for loai, ma, muc, n_the, _ in p[doan]:
                if loai != "bai":
                    continue
                k = (p["so"], muc)
                dem.setdefault(k, {})
                src = loai_nguon(ma) if ma else "chờ nguồn"
                dem[k][src] = dem[k].get(src, 0) + n_the

    head = [
        "# Khung chương III 9C (Đại số: Căn bậc hai và căn bậc ba) theo luật 30/11\n",
        "Sinh bởi `scripts/khung_ch3_9c_luat_30_11.py`. Thầy tick 14/12: dạy 10 dạng (`C3-01..08`, `C3-10`, `C3-11`), "
        "bỏ `C3-09` (GTLN/GTNN) và bỏ `III-16` ($x \\in \\mathbb{R}$ để $P$ nguyên — 100% VDC).\n",
        "Luật áp: hết NB → hết TH → VD; mỗi bài một mức; TH và VD chỉ có đề; điền khuyết chỉ ở ví dụ; NB nhắc kiến thức "
        "chung, không lấy SGK KNTT; mỗi đề gốc một lần trong cả chương (máy kiểm). "
        "Phút/thẻ: lớp NB 1,5 · TH 6 · VD 12; BTVN NB 1,3 · TH 5,2 · VD 10,4. Quỹ: lớp 120′ (P4: 57′ vì kiểm tra 90′), BTVN 90′, ví dụ ≤ 45′.\n",
    ]
    tk = ["## Tổng hợp\n", "| Phiếu | Lớp | Tỉ lệ phút lớp | Thẻ lớp NB/TH/VD | BTVN | Thẻ BTVN NB/TH/VD | NB chờ nguồn |",
          "|---|---|---|---|---|---|---|"]
    for so, tpl, ql, tll, tpb, cn, tl_, tb in tong:
        tk.append(f"| P{so} | {tpl:.1f}′ / {ql}′ | {tll['NB']}-{tll['TH']}-{tll['VD']} | {tl_['NB']}/{tl_['TH']}/{tl_['VD']} | "
                  f"{tpb:.1f}′ | {tb['NB']}/{tb['TH']}/{tb['VD']} | {cn} thẻ |")
    tk.append("")
    tk.append("**Nguồn theo mức (thẻ, lớp + BTVN):**\n")
    tk.append("| Phiếu | NB | TH | VD |")
    tk.append("|---|---|---|---|")
    for p in PHIEU:
        cells = []
        for muc in ("NB", "TH", "VD"):
            d = dem.get((p["so"], muc), {})
            cells.append(", ".join(f"{k} {v}" for k, v in sorted(d.items(), key=lambda x: -x[1])) or "–")
        tk.append(f"| P{p['so']} | " + " | ".join(cells) + " |")
    tk.append("")
    tk.append("**Máy soát:** " + ("không lỗi" if not loi else f"{len(loi)} lỗi") + f", {len(canh_bao)} cảnh báo.\n")
    for c in canh_bao:
        tk.append(f"- {c}")
    tk.append("")
    kt = ["## Đề kiểm tra chương III (90′, `theme: de_thi`)\n",
          "| Câu | Mức | Điểm | Phút | Đề gốc (mã ngân hàng — nguồn) | Ghi chú |", "|---|---|---|---|---|---|"]
    diem = {"NB": 0.0, "TH": 0.0, "VD": 0.0}
    phut_kt = 0
    for cau, ma, muc, d, ph, ghi in DE_KT:
        if ma.startswith("ngoai:"):
            if ma in dung:
                loi.append(f"KT {cau}: {ma} trùng câu đã dùng ở {dung[ma]}")
            dung[ma] = "KT"
            diem[muc] += d
            phut_kt += ph
            kt.append(f"| {cau} | {muc} | {d} | {ph} | {ma[6:]} | {ghi} |")
            continue
        if base(ma) not in rows:
            loi.append(f"KT: mã {ma} không có trong ngân hàng")
            continue
        if ma in dung or (base(ma) in dung and dung[base(ma)] != "KT"):
            loi.append(f"KT {cau}: {ma} trùng câu đã dùng ở {dung.get(ma) or dung.get(base(ma))}")
        dung[ma] = dung[base(ma)] = "KT"
        trung = [m for m in de_norm.get(norm(rows[base(ma)]["de"])[:160], []) if m != base(ma) and m in dung]
        if trung:
            loi.append(f"KT {cau}: {ma} cùng nguyên văn câu đã dùng {trung}")
        diem[muc] += d
        phut_kt += ph
        kt.append(f"| {cau} | {muc} | {d} | {ph} | `{ma}` — {nguon_ngan(ma)} | {ghi} |")
    kt.append(f"\nTổng: NB {diem['NB']} · TH {diem['TH']} · VD {diem['VD']} điểm; HS làm ước {phut_kt}′ / 90′.\n")
    print(f"KT: NB {diem['NB']} TH {diem['TH']} VD {diem['VD']} — {phut_kt}′")
    text = "\n".join(head + tk + md + kt)
    for l in loi:
        print("LỖI:", l)
    for c in canh_bao:
        print("CẢNH BÁO:", c)
    for so, tpl, ql, tll, tpb, cn, tl_, tb in tong:
        print(f"P{so}: lớp {tpl:.1f}/{ql} ({tll['NB']}-{tll['TH']}-{tll['VD']}) BTVN {tpb:.1f} chờ nguồn {cn}")
    if "--ghi" in sys.argv and not loi:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(text)
        print("Đã ghi", OUT.relative_to(ROOT))
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
