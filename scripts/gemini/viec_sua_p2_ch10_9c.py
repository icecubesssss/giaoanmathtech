#!/usr/bin/env python3
"""Việc sửa Phiếu 2 ch.X 9C lượt 2 (21/11/2026) — Thầy: "Có mấy câu là TH hay VD r mà trắc nghiệm vẫn là NB".

Bài 2 (ly trụ + nửa cầu), Bài 3 (lật ngược chai): phương án biểu thức số bắt 2–4 bước ⇒ sơ đồ đổi sang phương án
bằng lời (một bước nhận biết cách tách/ghép khối). Gemini viết lại lời giải hai bài.

    .venv/bin/python scripts/gemini/viec_sua_p2_ch10_9c.py
    python3 scripts/gemini/tho.py --mot sua-p2-ch10-9c
    .venv/bin/python scripts/gemini/lap_p2_ch10_9c.py [--ghi]      (đè lời giải theo nhãn)
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from so_do_p2_ch10_9c import cho_tho, danh_so_hinh, khoi_bai  # noqa: E402
from viec_dung_p1_ch10_9c import LUAT_LOI_GIAI  # noqa: E402
from viec_dung_p2_ch10_9c import CHUNG2, MODEL, SEED  # noqa: E402

VID = "sua-p2-ch10-9c-b"   # lượt 3 (21/11): mỗi bài 2 câu trắc nghiệm NB; lượt 2 = "sua-p2-ch10-9c"
NHAN = ("Bài 2.", "Bài 3.")
SO = danh_so_hinh()


def main():
    dong = []
    for k in khoi_bai():
        if k["nhan"] in NHAN:
            dong.append(f"- {k['nhan']} tier={k['tier']} dang_id={k['dang']} level={k['level']} hình thức={k['ht']}\n"
                        f"    ĐỀ: {cho_tho(k, SO)}\n    GHI CHÚ: {k['ghi']}")
    prompt = CHUNG2 + LUAT_LOI_GIAI + r'''
## Việc: viết lời giải 2 bài TRẮC NGHIỆM, mỗi bài 2 ý a), b), mỗi ý là MỘT bước nhận biết (Bài 2, Bài 3)
Thầy chốt: mỗi bài tách thành 2 câu trắc nghiệm để mỗi câu chỉ một bước — a) đọc/đổi số đo (bán kính, chiều cao), b) chọn biểu thức thể tích (đã có bán kính ở ý a).
- Mỗi ý 1 dòng: lí do ngắn rồi kết "Chọn …." Ý b) mở bằng "Theo câu a), …" khi dùng bán kính vừa tìm. KHÔNG dòng "Vậy". Có thể ghi thêm giá trị ($=45\pi$ (cm$^3$), $=450\pi$ (cm$^3$)) như ghi chú cho phép, không bắt buộc.
- Dạng solution: "a) …Chọn B.[[br]]b) …Chọn C."
Đầu ra {"sua":[{"label":"Bài 2.","statement":"","solution":"…","hints":[]},{"label":"Bài 3.",…}],"ghi_chu":"…"}.

## Sơ đồ
''' + "\n".join(dong) + "\n"
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": SEED}}
    out = REPO / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
