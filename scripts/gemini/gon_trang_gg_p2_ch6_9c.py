#!/usr/bin/env python3
"""Gọn trang Phiếu 2 ch.VI 9C sau đợt 6 (23/11/2026): HS 11 trang (trang 5 trắng 8,8cm vì Luyện tập 2 không vừa).
Chỉ dàn dòng, KHÔNG đổi chữ: các ý ngắn a) b) c) đứng chung một dòng (như SGK), nguồn "câu nhỏ tách từ…" viết gọn.
Chạy SAU lap_gian_giao_p2_ch6_9c.py --ghi.   .venv/bin/python scripts/gemini/gon_trang_gg_p2_ch6_9c.py [--ghi]
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_gian_giao_p2_ch6_9c import SEED  # noqa: E402

Q = r"\qquad "
# nhãn → các ý (chữ cái) được kéo lên cùng dòng với ý đứng trước nó
CHUNG_DONG = {"Bài 4.": "bc", "Bài 9.": "b", "Bài 15.": "bd", "Bài 16.": "bc", "Bài 17.": "b", "Bài 18.": "b",
              "Bài 20.": "b", "Bài 21.": "b", "Bài 25.": "bc", "Bài 30.": "bc", "Bài 34.": "bc", "Bài 35.": "b",
              "Bài 36.": "bc", "Bài 37.": "b", "Bài 39.": "b"}
NGUON = {
    "Bài 9.": (r" \textit{(cùng dạng đề minh hoạ vào 10, Sở GD\&ĐT Hà Nội)}", ""),
    "Bài 12.": (r"\textit{(câu nhỏ tách từ đề HK2 Phòng GD\&ĐT Ba Đình, 2024--2025)}", r"\textit{(tách từ đề HK2 Ba Đình)}"),
    "Bài 13.": (r"\textit{(câu nhỏ tách từ đề HK2 Phòng GD\&ĐT Hoài Đức, 2024--2025)}", r"\textit{(tách từ đề HK2 Hoài Đức)}"),
    # Bài 26 nguồn gọn một dòng ⇒ Bài 27 (đích) không bị tách hai trang (soi PDF 23/11)
    "Bài 26.": (r"\textit{(HK2 Phòng GD\&ĐT Hoài Đức, 2024--2025)}", r"\textit{(HK2 Hoài Đức, 2024--2025)}"),
    "Bài 29.": (r"\textit{(câu nhỏ tách từ đề GK2 THCS Mai Dịch, 2024--2025)}", r"\textit{(tách từ đề GK2 Mai Dịch)}"),
}


def main():
    p = REPO / SEED
    f = json.loads(p.read_text())
    for s in f["stages"]:
        for b in s["blocks"]:
            nh = b.get("label")
            if nh in NGUON:
                cu, moi = NGUON[nh]
                assert cu in b["statement"], nh
                b["statement"] = b["statement"].replace(cu, moi)
            for ch in CHUNG_DONG.get(nh, ""):
                cu = f"[[br]]{ch}) ["
                assert b["statement"].count(cu) == 1, (nh, ch)
                b["statement"] = b["statement"].replace(cu, Q + f"{ch}) [")
                print(nh, "→", re.sub(r"^.*?(a\) )", r"\1", b["statement"].split("[[br]]", 1)[-1])[:140])
    if "--ghi" in sys.argv:
        p.write_text(json.dumps(f, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", p.relative_to(REPO))


if __name__ == "__main__":
    main()
