#!/usr/bin/env python3
"""Việc Gemini chấm T1–T7 + lí do + đề xuất + nghi ngờ cho bảng Chọn câu chương IX lớp 9C (23/11/2026).

Chia thành 2 lô (~40–45 dòng/lô) để chạy song song nhanh, dùng chung schema `cham-chon-cau.json` với Ch.X.

    .venv/bin/python scripts/chon_cau_ch9_9c.py --ghi
    .venv/bin/python scripts/gemini/viec_chon_cau_ch9_9c.py
    .venv/bin/python scripts/gemini/tho.py --tien-to cc-ch9-9c- --song-song 2
    .venv/bin/python scripts/chon_cau_ch9_9c.py --ghi
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CHON = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-09/chon-cau.json"
KHUNG = REPO / "config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json"
SCHEMA_CC = REPO / "scripts/gemini/schema/cham-chon-cau.json"
MODEL = "gemini-4-hydrogen-medium"

APPROVED = {"C9-01", "C9-02", "C9-04", "C9-05", "C9-07", "C9-08", "C9-09", "C9-10", "C9-11", "C9-12"}

PROMPT_CC = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm dạy lớp C ở Hà Nội, giúp tổ trưởng CHẤM danh sách câu đã bốc cho 6 phiếu chương IX lớp 9C (Đường tròn ngoại tiếp và đường tròn nội tiếp, SGK KNTT Bài 27–29, hướng đích Câu IV.2 đề thi vào 10 Hà Nội). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Bối cảnh lớp 9C (đã chốt, KHÔNG bàn lại)
- Lớp C = học lực trung bình – trung bình khá, Hà Nội, ôn thi vào 10. Chương IX dạy 6 buổi 90 phút:
  • P1: Bài 27 Góc nội tiếp + Cốt lõi Bài 28 (Tam giác vuông nội tiếp ĐT đường kính cạnh huyền) — dạng C9-01, C9-02.
  • P2: Luyện tập trước HK1 — Khuôn Câu IV.2a: 4 điểm cùng thuộc đường tròn từ góc vuông (hai đường cao, hai tiếp tuyến, đường kính + hình chiếu) — dạng C9-05.
  • P3: Sau HK1 — Kết nối 4 điểm với Tam giác đồng dạng (g-g) & Đổi trung tỉ (c-g-c) — dạng C9-08, C9-10.
  • P4: Bài 29 — Tứ giác nội tiếp (C9-04), Bắc cầu góc / tia phân giác (C9-07) & Chứng minh song song (C9-11).
  • P5: Khuôn Câu IV.2b — Hệ thức tích bằng đồng dạng g-g (C9-09) & Chứng minh vuông góc / trực tâm / tiếp tuyến (C9-12).
  • P6: 45′ tổng duyệt đề Sở HN (minh họa 2025 + chính thức 2025 + BTVN chính thức 2026) + 45′ kiểm tra chương IX.
- Tổ trưởng chốt 10 dạng: C9-01, C9-02, C9-04, C9-05, C9-07, C9-08, C9-09, C9-10, C9-11, C9-12. KHÔNG dạy C9-03 (tam giác đều R,r), C9-06 (5 điểm/góc không vuông), C9-13, C9-14 (ý c VDC), C9-15 (Bài 30).
- Luật hình thức câu (16/11): NB = MỘT bước ngắn (đọc góc 90°, chỉ cạnh huyền chung, đổi tích sang tỉ số, tính góc một bước) dưới dạng trắc nghiệm / Đúng-Sai / trả lời ngắn; TH = bài gọn có câu hỏi gợi ý bước; VD = chỉ đề, HS tự giải; Điền khuyết CHỈ ở vai "Ví dụ".
- Dòng có ghi "CHỈ bước…" / "CHỈ chỉ…" nghĩa là phiếu chỉ tách hỏi riêng bước đó của bài gốc (không yêu cầu HS làm cả bài dài).

## Việc của bạn — với TỪNG dòng
1. Chấm 7 tiêu chí, mỗi tiêu chí 0 / 1 / 2 (đúng thứ tự):
   T1 Trọng tâm SGK (đúng kiến thức Bài 27–29) · T2 Ý toán (rèn rõ một kỹ năng hình học) · T3 Bối cảnh / mô hình hình học chuẩn đẹp · T4 Phân hoá ý con · T5 Bắt được lỗi sai kinh điển (quên góc chắn nửa ĐT = 90°, chọn nhầm đường kính, ghép sai thứ tự đỉnh đồng dạng, nhìn nhầm cung) · T6 Vừa sức lớp C, trình bày gọn · T7 Đúng khuôn đề thi Vào 10 / CK2 / GK2 / CK1.
   Câu NB kiến thức cũ chấm T1 theo bài nền nó phục vụ, không chấm 0. Ngưỡng tổ trưởng: NB ≥ 5/10, TH ≥ 6/10, VD ≥ 7/10 (W = 3,1,2,1,2,2,2). Chấm trung thực.
2. "ly_do": TỐI ĐA 30 chữ, nói vì sao câu này đáng dạy ở vai/dạng đó, nêu ngắn mô hình & hướng chứng minh cốt lõi (vd "2 đường cao chung cạnh huyền BC ⇒ 4 điểm thuộc ĐT đk BC; ghép ΔADB ∽ ΔACK (g-g)."). Không chép lại đề.
3. "de_xuat": Hay | Cân nhắc | Không hay.
   - Hay: đúng dạng, đúng vai, đúng mức, vừa sức lớp C, ý bốc khớp đề gốc.
   - Cân nhắc: có điểm cụ thể tổ trưởng nên soi (ý bốc dài quá mức NB/TH, trùng mô hình quá sát dòng khác, đề gốc thiếu hình/thiếu số đo cần bổ sung khi dựng phiếu).
   - Không hay: sai dạng, thuộc dạng không dạy (VDC/C9-14), đề sai toán học, hoặc ý bốc không có trong đề gốc.
4. "nghi_ngo": tự giải kiểm tra từng câu; nếu ý bốc không khớp nhãn trong đề gốc, cần vẽ hình từ SGK (H.9.x), hoặc có nguy cơ quá sức lớp C ⇒ ghi ngắn. Không có ⇒ "".

## Dạng (10 dạng đã chốt)
{DANG}

## Đầu ra
JSON đúng schema: {"dong": [{"ma", "T", "ly_do", "de_xuat", "nghi_ngo"}], "ghi_chu": ""}. "T" là mảng 7 số nguyên 0–2. Đủ MỌI dòng, đúng "ma", đúng thứ tự.

## Dữ liệu ({SO} dòng, JSON)
'''


def bang_dang():
    dm = json.loads(KHUNG.read_text())["danh_muc_dang"]
    ky = {d["ma"]: d for d in dm["dang"]}
    out = []
    for g in dm["dang_gop"]:
        if g["ma"] not in APPROVED:
            continue
        con = "; ".join(f"{k} ({ky[k]['muc_goc']}) {ky[k]['ten']}" for k in g["ky_thuat"])
        out.append(f"- {g['ma']} {g['ten']}: {con}")
    return "\n".join(out)


def main():
    rows = json.loads(CHON.read_text())
    hd = REPO / "storage/gemini/hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    # Split into 2 balanced batches: P1-P3 and P4-P6
    batches = [
        ("01", [r for r in rows if r["phieu"] in ("P1", "P2", "P3")]),
        ("02", [r for r in rows if r["phieu"] in ("P4", "P5", "P6")]),
    ]
    dang_txt = bang_dang()
    for suf, sub in batches:
        data = [{
            "ma": r["ma"], "phieu": r["phieu"], "vai": r["vai"], "dang": r["dang"], "muc": r["muc"],
            "so_y_TH_VD": r["so_y"], "so_cau_NB": r["so_nb"], "y_boc": r["y"], "loai": r["loai"],
            "hinh_thuc": r["hinh_thuc"], "de": r["de"], "nguon": r["nguon"],
        } for r in sub]
        vid = f"cc-ch9-9c-{suf}"
        viec = {
            "id": vid, "model": MODEL,
            "prompt": PROMPT_CC.replace("{DANG}", dang_txt).replace("{SO}", str(len(data)))
                      + json.dumps(data, ensure_ascii=False, indent=1) + "\n",
            "files": [], "schema": str(SCHEMA_CC.relative_to(REPO)), "timeout": "1200s",
            "meta": {"loai": "cham-chon-cau", "chuong": "lop-9-hinh-hoc-09"},
        }
        (hd / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print(vid, len(data), "dòng", len(viec["prompt"]), "kí tự")


if __name__ == "__main__":
    main()
