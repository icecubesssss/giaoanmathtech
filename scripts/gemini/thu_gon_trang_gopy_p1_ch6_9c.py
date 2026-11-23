#!/usr/bin/env python3
"""Thu gọn trang Phiếu 1 ch.VI 9C sau đợt góp ý 23/11 (sửa tay nhỏ có assert, không đổi nội dung toán).

Build lần đầu: Kiến thức cần nhớ tràn 3 dòng sang trang 3, Tổng kết rơi một mình sang trang 11.
Bỏ ba dòng mở đầu lặp (mục 2, 5, 6 — dạng phương trình đã ghi ở mục 1 và mục 3, từng ý đã ghi rõ dạng)
và rút phương án Bài 14 cho gọn dòng.

    .venv/bin/python scripts/gemini/thu_gon_trang_gopy_p1_ch6_9c.py [--ghi]
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from so_do_gopy_p1_ch6_9c import SEED  # noqa: E402

BO = [
    r"Với phương trình bậc hai $ax^2+bx+c=0$ ($a\ne 0$) dạng khuyết:[[br]]",
    r"Xét phương trình $ax^2+bx+c=0$ ($a\ne 0$).[[br]]",
    r"Phương trình $ax^2+bx+c=0$ ($a\ne 0$):[[br]]",
]
PA14 = ([r"luôn có hai nghiệm phân biệt với mọi $m$", r"luôn có nghiệm với mọi $m$",
         r"vô nghiệm khi $m=\dfrac12$", r"luôn có nghiệm kép"],
        [r"có hai nghiệm phân biệt với mọi $m$", r"có nghiệm với mọi $m$",
         r"vô nghiệm khi $m=\dfrac12$", r"có nghiệm kép với mọi $m$"])


def main():
    p = REPO / SEED
    d = json.loads(p.read_text())
    st = {s["kind"]: s for s in d["stages"]}
    for cu in BO:
        hit = [b for b in st["concept"]["blocks"] if b["text"].startswith(cu)]
        assert len(hit) == 1, cu
        hit[0]["text"] = hit[0]["text"][len(cu):]
    b14 = next(b for b in st["practice1"]["blocks"] if b.get("label") == "Bài 14.")
    assert b14["options"] == PA14[0]
    b14["options"] = PA14[1]
    if "--ghi" in sys.argv:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
        print("Đã ghi", p.relative_to(REPO))
    else:
        print("Soát xong (chưa ghi).")


if __name__ == "__main__":
    main()
