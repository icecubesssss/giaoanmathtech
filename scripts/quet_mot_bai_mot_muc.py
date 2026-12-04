"""Quét phiếu (giả lập bật `luat_30_11`) xem vướng luật NB→TH→VD, một bài một mức, TH/VD chỉ đề.

Dùng khi dựng lại phiếu cũ theo docs/luat-dung-phieu.md (Thầy 01/12/2026). Chỉ đọc, không sửa file.
    .venv/bin/python scripts/quet_mot_bai_mot_muc.py inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-…
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.schema.lesson_package import LessonPackage  # noqa: E402
from src.validators.dan_dat_gate import (  # noqa: E402
    check_dien_khuyet_chi_vi_du, check_nb_th_vd_30_11, check_vd_chi_de)


def main() -> int:
    goc = Path(sys.argv[1] if len(sys.argv) > 1 else "inputs/seeds")
    files = [goc] if goc.is_file() else sorted(goc.rglob("*.json"))
    tong = 0
    for f in files:
        try:
            j = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(j, dict) or "stages" not in j or j.get("theme") == "de_thi":
            continue
        try:
            les = LessonPackage.model_validate({**j, "luat_30_11": True})
        except Exception:  # noqa: BLE001
            continue
        loi = check_nb_th_vd_30_11(les) + check_vd_chi_de(les) + check_dien_khuyet_chi_vi_du(les)
        if loi:
            tong += 1
            print(f"✗ {f} — {len(loi)} lỗi")
            for m in loi:
                print("   ", m)
    print(f"\n{tong} phiếu vướng.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
