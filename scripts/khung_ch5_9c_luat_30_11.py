#!/usr/bin/env python3
"""Khung chương V Hình 9C (Đường tròn) theo luật 30/11 — mỗi bài một dòng, chờ Thầy duyệt.

Thầy tick 16/12/2026: dạy C5-01..04, C5-06..11; bỏ C5-05, C5-12, C5-13. Thầy chia 5 phiếu:
P1 cung, quạt, vành khuyên (NB, TH) · P2 bốn điểm + tiếp tuyến cơ bản (NB, TH) · P3 tiếp tuyến ở ý b ·
P4 đẳng thức tích · P5 ôn tập + kiểm tra 45′.
Mỗi phiếu một buổi 90′: ví dụ 25′ + luyện 55′; BTVN 40′. Định mức lớp C: config/tier_spec.json.

Chạy:  python3 scripts/khung_ch5_9c_luat_30_11.py [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOC = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc"
OUT = ROOT / "outputs/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/ke-hoach-refactor-chuong-v/KHUNG-CHUONG-V-LUAT-30-11.md"
RATE = {"lop": {"NB": 2.5, "TH": 10, "VD": 16}, "btvn": {"NB": 2.2, "TH": 8.7, "VD": 14},
        "vidu": {"NB": 1.5, "TH": 7, "VD": 10}}
VE = 5  # HS tự vẽ hình

# (loại, mã ngân hàng[/ý] hoặc "ngoai:<nguồn>", mức, HS tự vẽ hình?, nội dung hỏi)
PHIEU = [
 {"so": 1, "ten": "Đường tròn. Độ dài cung, diện tích hình quạt, hình vành khuyên",
  "dang": "C5-03 tới TH; góc ở tâm, số đo cung (C5-02) chỉ một câu để dùng công thức; C5-01 chỉ ở lý thuyết. Không có VD (bỏ hình ghép, bỏ bài con bò)", "moc": (40, 60, 0), "quy": (25, 55, 40),
  "lop": [
   ("bai", "stk-b14-I-C19-tr59", "NB", 0, "Trắc nghiệm: cung AmB = 65° thì góc ở tâm AOB bằng bao nhiêu"),
   ("bai", "gk2-mai-dich-2025-4-1/a", "NB", 0, "Bánh xe đạp đường kính 700 mm: tính chu vi"),
   ("bai", "ck1-hai-ba-trung-2024-IV1", "NB", 0, "Con lắc dài 1,2 m, góc 60°: tính độ dài cung AB"),
   ("bai", "ck1-trung-vuong-III/1", "NB", 0, "Con lắc đồng hồ dài 60 cm, góc ở tâm 30°: tính độ dài cung AB"),
   ("vd", "gk2-phan-dinh-giot-2024-4.1/a", "NB", 0, "Diện tích hình quạt bán kính 2 dm, góc 150°"),
   ("bai", "ck1-ban-mai-2024-6a", "NB", 0, "Diện tích hình quạt R = 4 cm, cung 72°"),
   ("bai", "ck1-nguyen-du-2025-4.1/a", "NB", 0, "Quạt giấy bán kính 25 cm, góc 150°: diện tích chiếc quạt"),
   ("bai", "stk-b15-I-C16-tr158", "NB", 0, "Trắc nghiệm: chọn công thức diện tích hình vành khuyên"),
   ("bai", "ck1-phuc-dong-IV1", "NB", 0, "Đĩa CD: diện tích vành khuyên, bán kính 1,5 cm và 6 cm"),
   ("vd", "gk2-nam-tu-liem-2025-IV1", "TH", 0, "Bồn cây R = 15 m, quạt 120° trồng hoa: a) hàng rào = cung + hai bán kính; b) diện tích phần còn lại"),
   ("bai", "v10-tho-loc-3-2025-IV1", "TH", 0, "Công viên hình quạt OA = 50 m, góc 72°: a) chiều dài hàng rào; b) 30% diện tích để trồng cỏ"),
   ("vd", "v10-thai-thinh-2026-IV1", "TH", 0, "Long đen: diện tích vành khuyên khi đề cho hai ĐƯỜNG KÍNH 4 cm và 6 cm"),
   ("bai", "gk2-mai-dich-2024-4.1", "TH", 0, "Quạt giấy nửa hình tròn bán kính 2,2 dm, phần giấy dài 1,6 dm: tính diện tích giấy"),
   ("vd", "ck1-ngoc-lam-IV1/b", "TH", 0, "Khăn phủ bàn tròn đường kính 150 cm, rủ xuống 20 cm: tự tìm bán kính ngoài rồi tính phần khăn rủ"),
   ("bai", "ck1-tan-trieu-41", "TH", 0, "Hồ tròn bán kính 50 m, lối đi rộng 5 m: diện tích hồ và lối đi"),
  ],
  "btvn": [
   ("bai", "gk2-nhat-tan-2025-IV1/a", "NB", 0, "Bàn tròn đường kính 1,2 m: diện tích mặt bàn"),
   ("bai", "ctst9-tr101-2", "NB", 0, "Độ dài cung 72°, bán kính 25 cm"),
   ("bai", "tl-6-19", "NB", 0, "Diện tích hình quạt bán kính 4 cm, cung 36°"),
   ("bai", "ck1-phan-dinh-giot-2024-IV1", "NB", 0, "Bồn hoa hình vành khăn, bán kính 12 m và 10 m"),
   ("bai", "ck1-cau-dien-41/b", "NB", 0, "Khăn tròn đường kính 160 cm phủ bàn tròn đường kính 108 cm: diện tích phần khăn rủ"),
   ("bai", "ck2-phucloi-2024-4.1", "TH", 0, "Ròng rọc chu vi 460 mm, góc AOB = 144°: độ dài dây curoa bao cung AB"),
   ("bai", "gk2-ngoc-lam-2025-T901-IV1", "TH", 0, "Miếng pizza đường kính 30 cm, góc 45°: a) độ dài cung; b) diện tích"),
   ("bai", "v10-chuong-my-l4-2025-IV1/b", "TH", 0, "Long đen đường kính 1,8 cm và 2,4 cm: diện tích một bề mặt"),
  ]},
 {"so": 2, "ten": "Bốn điểm cùng thuộc một đường tròn. Tiếp tuyến: góc vuông",
  "dang": "C5-06 · tính chất tiếp tuyến · C5-08 góc vuông từ đường kính (chứng minh bằng trung tuyến, không dùng góc nội tiếp). Không có VD", "moc": (40, 60, 0), "quy": (25, 55, 40),
  "lop": [
   ("bai", "tl-1-17", "NB", 0, "Tam giác ABC vuông tại A ⇒ A thuộc đường tròn đường kính BC (chìa khoá của dạng bốn điểm)"),
   ("bai", "tl-1-19", "NB", 0, "Trắc nghiệm: hai đường cao BD, CE thì bốn điểm nào cùng thuộc một đường tròn"),
   ("bai", "tl-4-1/a", "NB", 0, "MN tiếp xúc (O) tại N ⇒ tam giác OMN vuông tại N"),
   ("bai", "ctst9-tr090-1", "NB", 0, "Hai tiếp tuyến cắt nhau thì bằng nhau: tìm x trên hình (4x − 9 = 15)"),
   ("bai", "stk-b16-I-C7-tr232", "NB", 0, "Trắc nghiệm: chọn khẳng định sai về hai tiếp tuyến cắt nhau"),
   ("bai", "stk-b16-III-C59-tr252", "NB", 0, "Tiếp tuyến tại C, D cắt nhau tại N, góc COD = 100°: tính góc CON"),
   ("vd", "gk1-nghia-tan-2025-IV/1", "TH", 1, "Hai đường cao BD, CE: bốn điểm B, E, D, C cùng thuộc một đường tròn"),
   ("bai", "gk1-giang-vo-2-2026-III2/a", "TH", 1, "Hai đường cao BE, CF: bốn điểm B, C, E, F cùng thuộc một đường tròn"),
   ("vd", "ck1-marie-curie-2025-4/a", "TH", 1, "Hai tiếp tuyến AB, AC: bốn điểm A, B, O, C cùng thuộc một đường tròn"),
   ("bai", "ck1-marie-curie-2024-4/a", "TH", 1, "Nửa đường tròn, tiếp tuyến Ax và tiếp tuyến tại M: bốn điểm A, C, M, O cùng thuộc một đường tròn"),
   ("vd", "tl-4-66", "TH", 1, "Ý a, b: đường kính AB, I là trung điểm dây AC: a) góc ACB = 90° (trung tuyến CO bằng nửa AB); b) OM là tia phân giác góc COA"),
   ("bai", "tl-3a-30/a", "TH", 1, "A thuộc nửa đường tròn đường kính BC, BA = R: chứng minh tam giác ABC vuông tại A (bằng trung tuyến), tính góc B, góc C"),
  ],
  "btvn": [
   ("bai", "gk1-ngoc-lam-2024-4.2/b", "NB", 0, "Tam giác ABC vuông tại A: ba điểm A, B, C cùng thuộc một đường tròn"),
   ("bai", "ck1-ngo-si-lien-2025-5/a", "TH", 1, "Hai tiếp tuyến MA, MB: bốn điểm M, B, O, A cùng thuộc một đường tròn"),
   ("bai", "gk1-luong-the-vinh-2025-4.2/a", "TH", 1, "DE ⊥ AB, DF ⊥ AC: bốn điểm A, E, D, F cùng thuộc một đường tròn, chỉ rõ tâm và bán kính"),
   ("bai", "ck2-hai-ba-trung-2024-IV2/a", "TH", 1, "C thuộc nửa đường tròn đường kính AB, HK ⊥ AB: bốn điểm A, K, H, C cùng thuộc một đường tròn"),
  ]},
 {"so": 3, "ten": "Tiếp tuyến trong ý b: vuông góc, song song, chứng minh tiếp tuyến",
  "dang": "C5-08 (TH) → đích VD C5-07 chứng minh tiếp tuyến", "moc": (15, 55, 30), "quy": (25, 55, 40),
  "lop": [
   ("bai", "ngoai:SGK Cánh Diều 7 tập 2, tr. 101, Hoạt động 3b", "NB", 0, "MA = MB, O là trung điểm AB: MO có là đường trung trực của AB không?"),
   ("bai", "ngoai:SGK Cánh Diều 7 tập 2, tr. 103, Bài 1", "NB", 0, "CD là đường trung trực của AB: chứng minh góc CAD = góc CBD (bước hay dùng khi chứng minh tiếp tuyến)"),
   ("bai", "ctst9-tr088-2", "NB", 0, "Đường cao AH của tam giác ABC: chỉ ra tiếp tuyến của (A; AH) tại H (dấu hiệu nhận biết)"),
   ("vd", "ck1-ngoc-lam-IV2/b", "TH", 1, "SO ⊥ AB tại H và AD ∥ SO"),
   ("bai", "ck1-lomonoxop-2024-IV2/b", "TH", 1, "KO là đường trung trực của MI, suy ra KO ∥ NI"),
   ("bai", "ck1-phuc-dong-IV2/b", "TH", 1, "OA ⊥ BC tại H và OA ∥ CD (BD là đường kính)"),
   ("vd", "ck1-chu-van-an-2024-IV2/b", "VD", 1, "I là trung điểm dây AB, tia OI cắt tiếp tuyến tại A ở D: DB là tiếp tuyến"),
   ("vd", "ck1-tan-trieu-42/b", "VD", 1, "Kẻ qua O đường song song với AM, cắt CM tại D: BD là tiếp tuyến (bỏ vế OH)"),
   ("bai", "ck1-ai-mo-2/b", "VD", 1, "Dây CD ⊥ AB, tiếp tuyến tại C cắt AB ở F: DF là tiếp tuyến"),
  ],
  "btvn": [
   ("bai", "ngoai:SGK Chân trời sáng tạo 7 tập 1, tr. 84, Bài 2b", "NB", 0, "Điền kết luận: hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì …"),
   ("bai", "stk-b16-II-C31-tr239/a", "NB", 0, "Đúng hay sai: MA, MC là hai tiếp tuyến thì góc AOM = góc COM"),
   ("bai", "ck1-ngo-si-lien-2024-7/b", "TH", 1, "Ba tiếp tuyến tại A, M, B: MB ⊥ OD và MB ∥ OC"),
   ("bai", "ck1-ly-son-2025-IV2/b", "VD", 1, "OK ⊥ BC tại H, K thuộc tiếp tuyến tại C: KB là tiếp tuyến (bỏ vế góc)"),
  ]},
 {"so": 4, "ten": "Chứng minh đẳng thức tích bằng tam giác đồng dạng",
  "dang": "C5-09: một cặp tam giác (TH) → đích VD hai cặp · C5-11 (V-25): suy ra hai góc bằng nhau", "moc": (15, 55, 30), "quy": (25, 55, 40),
  "lop": [
   ("bai", "ngoai:SGK Chân trời sáng tạo 8 tập 2, tr. 65, Bài 3a", "NB", 0, "Cho hai tam giác đồng dạng: viết tỉ số các cạnh tương ứng, chỉ ra các góc tương ứng"),
   ("bai", "ngoai:SGK Chân trời sáng tạo 7 tập 1, tr. 84, Bài 5", "NB", 0, "Hai góc cùng phụ một góc thứ ba thì bằng nhau: viết giả thiết, kết luận và chứng minh"),
   ("bai", "ngoai:SGK Cánh Diều 8 tập 2, tr. 84, Ví dụ 4", "NB", 0, "Hai tam giác vuông IMN, IPQ chung góc I có đồng dạng không? (đọc hình)"),
   ("bai", "ngoai:SGK Chân trời sáng tạo 8 tập 2, tr. 69, Thực hành 2", "NB", 0, "Hai cạnh tỉ lệ, góc A xen giữa bằng nhau: chứng minh △ADE ∽ △ACF (c.g.c, đọc hình)"),
   ("vd", "ck1-gia-lam-2024-4.2/b", "TH", 1, "AB ⊥ OM tại H và OA² = OH·OM"),
   ("bai", "ck1-cau-giay-2024-IV2/b", "TH", 1, "△OHC ∽ △ABC và CH·CA = 2R²"),
   ("bai", "gk1-thanh-quan-2024-IV/2", "TH", 1, "Hai đường cao BD, CE: AB·AE = AC·AD"),
   ("vd", "ck1-ta-quang-buu-2025-IV2/b", "VD", 1, "AB ⊥ OM và MH·MO = MC·MD (hai tích cùng bằng MA²)"),
   ("vd", "ck1-hoai-duc-2024-4.2/b", "VD", 1, "AE·AB = AD·AC, suy ra góc ADE = góc ABC"),
   ("bai", "ck2-ngocthuy-2024-IV2/b", "VD", 1, "AH² = AM·AB và góc ANM = góc ABC (bỏ chữ “nội tiếp đường tròn tâm O bán kính R”, ý này không dùng)"),
  ],
  "btvn": [
   ("bai", "ngoai:SGK Chân trời sáng tạo 8 tập 2, tr. 63, Thực hành 1a", "NB", 0, "△AMN ∽ △ABC: viết tỉ số các cạnh tương ứng và tính tỉ số đồng dạng"),
   ("bai", "ngoai:SGK Cánh Diều 8 tập 2, tr. 81, Bài 1b, 1c", "NB", 0, "Hai tam giác đồng dạng trên hình: góc nào bằng góc B, góc nào bằng góc P (giả thiết cho sẵn △ABC ∽ △MNP)"),
   ("bai", "ngoai:SGK Chân trời sáng tạo 7 tập 2, tr. 6, Khám phá 2b", "NB", 0, "Từ a/b = c/d suy ra ad = bc"),
   ("bai", "ck1-nhat-tan-2025-IV2/b", "TH", 1, "OA ⊥ BC và BC² = 4HO·HA"),
   ("bai", "ck1-hoang-liet-2025-4.2/b", "VD", 1, "OK·OA = OH·OM = R² (bỏ vế chứng minh MC là tiếp tuyến)"),
  ]},
 {"so": 5, "ten": "Ôn tập chương V (45′) và kiểm tra chương (45′)",
  "dang": "ôn C5-03, 06, 07, 08, 09; một câu C5-11 (tích suy ra hai góc bằng nhau) ở BTVN", "moc": None, "quy": (12.5, 27.5, 40),
  "lop": [
   ("bai", "stk-b16-A-B9-tr229/b", "NB", 0, "PA, PB là hai tiếp tuyến: chứng minh góc PBA = góc PAB (cho sẵn hình)"),
   ("bai", "gk2-chuong-duong-2025-IV1", "TH", 0, "Cổng tròn qua bốn đỉnh hình chữ nhật 2 m × 1,2 m: diện tích hình tròn"),
   ("vd", "v10-dong-da-de04-IV2/b", "VD", 1, "K là trung điểm dây BC, tiếp tuyến tại B cắt OK ở D: DC là tiếp tuyến"),
   ("bai", "ck1-giang-vo-2025-IV2/b", "VD", 1, "Tam giác CMD vuông và AM·AD = AE·AO"),
  ],
  "btvn": [
   ("bai", "gk2-cau-dien-2025-4-1", "NB", 0, "Thành giếng hình vành khuyên, bán kính 1 m và 0,6 m"),
   ("bai", "ck1-ngoi-sao-2024-4.1", "TH", 0, "Đèn vành khuyên đường kính 90 cm và 60 cm: diện tích bề mặt"),
   ("bai", "ck1-dong-da-2025-IV2/b", "TH", 1, "OP ⊥ AM và OP ∥ MB"),
   ("bai", "ck2-lomonoxop-2024-IV2/b", "VD", 1, "Hai đường cao BE, CF: AE·AC = AF·AB, suy ra góc AEF = góc ABC (bỏ chữ “nội tiếp đường tròn (O)”, ý này không dùng)"),
  ]},
]
DE_KT = [  # (câu, mã, mức, điểm, phút, nội dung)
 ("1", "cd9-tr125-2", "NB", 1.0, 3, "Trắc nghiệm 2 ý: độ dài cung 30°, diện tích quạt 45° theo R"),
 ("2", "stk-b15-I-C17-tr158", "NB", 0.5, 2, "Trắc nghiệm: diện tích hình vành khuyên bán kính 2 cm và 3 cm"),
 ("3", "stk-b16-I-C8-tr232", "NB", 0.5, 2, "Trắc nghiệm: hai tia phân giác trong tính chất hai tiếp tuyến cắt nhau"),
 ("4", "gk2-ngoc-lam-2025-T902-IV1", "NB", 2.0, 7, "Quạt giấy R = 20 cm, góc 120°: a) độ dài cung; b) diện tích quạt"),
 ("5", "gk2-nghia-tan-2024-IV1", "TH", 1.5, 6, "Mặt bàn gồm hình chữ nhật 1,2 × 2 m và hai nửa hình tròn: tính diện tích"),
 ("6a", "ck1-xuan-la-2024-4.2/a", "TH", 1.5, 8, "Bốn điểm A, M, O, N cùng thuộc một đường tròn (gồm vẽ hình)"),
 ("6b1", "ck1-xuan-la-2024-4.2/b", "TH", 1.0, 5, "Chứng minh OA ⊥ MN"),
 ("6b2", "ck1-xuan-la-2024-4.2/b", "VD", 2.0, 10, "Chứng minh AH·AO = AB·AC"),
]


def main() -> int:
    R = {r["ma"]: r for r in json.loads((GOC / "chuong-05.json").read_text())["rows"]}
    yb = {}
    for y in json.loads((GOC / "chuong-05/phan-dang-y.json").read_text())["y"]:
        yb.setdefault(y["id"], {})[y["y"]] = y["muc"]
    norm = lambda s: re.sub(r"\W+", "", s.lower())[:160]
    goc = lambda m: m if m.startswith("ngoai:") else m.split("/")[0]
    cu = " ".join(f.read_text() for c in ("chuong-04*", "chuong-09*", "chuong-10*")
                  for f in (ROOT / "inputs/seeds/lop-9/hinh-hoc/lop-c").glob(c + "/*.json"))
    loi, cb, dung, vb = [], [], {}, {}

    def soi(ma, muc, cho, loai="bai"):
        g = goc(ma)
        if g in dung and not (cho == "KT" and dung[g] == "KT"):
            loi.append(f"{cho}: {ma} trùng {dung[g]}")
        dung[g] = cho
        if ma.startswith("ngoai:"):
            return ma[6:] + " (nguyên văn, ngoài ngân hàng)"
        if g not in R:
            loi.append(f"{cho}: {ma} không có trong ngân hàng")
            return "?"
        r = R[g]
        n = norm(r["de"])
        if vb.get(n, g) != g:
            loi.append(f"{cho}: {ma} cùng nguyên văn {vb[n]}")
        vb[n] = g
        if "/" in ma and ma.split("/")[1] not in yb.get(g, {}):
            loi.append(f"{cho}: {ma} không có ý này")
        nh = yb.get(g, {}).get(ma.split("/")[1]) if "/" in ma else None
        muc_nh = {nh} if nh else set(yb.get(g, {}).values()) or {r["band"]}
        if muc not in muc_nh:
            cb.append(f"{cho} `{ma}`: khung ghi {muc}, ngân hàng ghi {'/'.join(sorted(muc_nh))}")
        if muc == "NB" and loai == "bai" and ("KNTT" in r["nguon"] or "Kết nối" in r["nguon"]):
            loi.append(f"{cho}: NB {ma} lấy SGK KNTT")
        if g in cu:
            cb.append(f"{cho} `{ma}`: đề gốc đã có ở chương IV, IX hoặc X")
        ng = re.sub(r"\s*\(tr\.PDF[^)]*\)|\s*\(seeds[^)]*\)", "", r["nguon"])
        ng = ng.replace("– Tự luận và trắc nghiệm 4 phần mới", "")
        ng = ng[:88] + ("…" if len(ng) > 88 else "")
        return ng + (f" — `{ma}`")

    than, tong = [], []
    for p in PHIEU:
        stt = vds = 0
        kq = {}
        bang = []
        pv = 0
        for doan, nhan in (("lop", "Trên lớp"), ("btvn", "BTVN")):
            ph = dict(NB=0.0, TH=0.0, VD=0.0)
            so = dict(NB=0, TH=0, VD=0)
            truoc = 0
            bang += [f"\n**{nhan}**\n", "| Vị trí | Mức | HS vẽ hình | Hỏi gì | Đề gốc |", "|---|---|---|---|---|"]
            for loai, ma, muc, ve, hoi in p[doan]:
                t = "NB TH VD".split().index(muc)
                if loai == "vd":
                    vds += 1
                    vt, m = f"*Ví dụ {vds}*", f"mẫu {muc}"
                    pv += RATE["vidu"][muc]
                else:
                    stt += 1
                    vt, m = f"Bài {stt}", muc
                    if t < truoc:
                        loi.append(f"P{p['so']} {vt}: {muc} đứng sau mức cao hơn")
                    truoc = t
                    ph[muc] += RATE[doan][muc] + VE * ve
                    so[muc] += 1
                cho = f"P{p['so']} {vt.strip('*')}"
                bang.append(f"| {vt} | {m} | {'có' if ve else ''} | {hoi} | {soi(ma, muc, cho, loai)} |")
            kq[doan] = (sum(ph.values()), {k: round(100 * v / sum(ph.values())) for k, v in ph.items()}, so)
        (tl, ti, sl), (tb, _, sb) = kq["lop"], kq["btvn"]
        qv, ql, qb = p["quy"]
        for ten, v, q in (("ví dụ", pv, qv), ("lớp", tl, ql), ("BTVN", tb, qb)):
            if abs(v - q) > 0.12 * q:
                cb.append(f"P{p['so']} {ten}: {v:.1f}′ lệch quỹ {q}′ quá 12%")
        if p["moc"] and any(abs(a - b) > 10 for a, b in zip(ti.values(), p["moc"])):
            cb.append(f"P{p['so']}: tỉ lệ phút {'-'.join(map(str, ti.values()))} lệch mốc {'-'.join(map(str, p['moc']))} quá 10 điểm")
        s3 = lambda d: "/".join(str(x) for x in d.values())
        tong.append(f"| P{p['so']} | {p['ten']} | {pv:.0f}′ / {qv}′ | {tl:.1f}′ / {ql}′ | {s3(sl)} | {'-'.join(map(str, ti.values()))} | {tb:.1f}′ / {qb}′ | {s3(sb)} |")
        than += [f"\n## Phiếu {p['so']} — {p['ten']}\n", f"Dạng: {p['dang']}."] + bang
    kt = ["\n## Đề kiểm tra chương V (45′)\n", "| Câu | Mức | Điểm | Phút | Hỏi gì | Đề gốc |", "|---|---|---|---|---|---|"]
    d = dict(NB=0, TH=0, VD=0)
    pk = 0
    for cau, ma, muc, di, ph, hoi in DE_KT:
        d[muc] += di
        pk += ph
        kt.append(f"| {cau} | {muc} | {di} | {ph} | {hoi} | {soi(ma, muc, 'KT')} |")
    kt.append(f"\nNB {d['NB']} · TH {d['TH']} · VD {d['VD']} điểm; HS làm khoảng {pk}′ / 45′.")
    if sum(d.values()) != 10:
        loi.append("KT không đủ 10 điểm")
    dau = ["# Khung chương V Hình 9C (Đường tròn) — chờ Thầy duyệt\n",
           "Thầy chia 16/12: dạy 10 dạng, 5 phiếu, mỗi phiếu một buổi 90′. Hết NB → TH → VD, mỗi bài một mức, TH và VD chỉ có đề. "
           "Mỗi đề gốc chỉ dùng một lần trong cả chương, kể cả đề kiểm tra. Bài HS tự vẽ hình được cộng 5′.\n",
           "| Phiếu | Nội dung | Ví dụ | Luyện trên lớp | Số bài NB/TH/VD | Tỉ lệ phút | BTVN | Số bài NB/TH/VD |", "|---|---|---|---|---|---|---|---|", *tong,
           "\nMốc tỉ lệ: P1, P2 không có VD nên dồn phần VD sang TH, thành 40-60-0; P3, P4 15-55-30 (phiếu chứng minh). P5 có kiểm tra nên không xét tỉ lệ.\n",
           f"**Máy soát:** {len(loi)} lỗi, {len(cb)} điểm cần để ý."] + [f"- {c}" for c in cb]
    print("\n".join(["LỖI " + x for x in loi] + ["CB " + x for x in cb] + tong), f"\nKT {d} {pk}′")
    if "--ghi" in sys.argv and not loi:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text("\n".join(dau + than + kt) + "\n")
        print("Đã ghi", OUT.relative_to(ROOT))
    return bool(loi)


if __name__ == "__main__":
    sys.exit(main())
