#!/usr/bin/env python3
"""Sửa Câu 10 đề kiểm tra ch.VI 9C ngày 30/11/2026: hạ bậc -> thay ngược tổng, tích.

    .venv/bin/python scripts/gemini/sua_3011_kt_cau10_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua3011-kt-cau10-ch6-9c
    .venv/bin/python scripts/gemini/sua_3011_kt_cau10_ch6_9c.py lap [--ghi]
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sua_3011_p3_ch6_9c import TM as TM_CHUONG, don  # noqa: E402
from viec_dung_p3_ch6_9c import CHUNG, MODEL  # noqa: E402

VID = "sua3011-kt-cau10-ch6-9c"
THU_MUC = Path(TM_CHUONG).parent
DAP_AN = THU_MUC / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-vi.json"
DE_TM = THU_MUC / "de-kiem-tra.json"
DAU = r"\textbf{Câu 10 (1,0 điểm).}\\*[3pt] "


def kiem():
    x = sp.symbols("x")
    u, v = sp.solve(x**2 - 2*x - 1, x)
    for a, b in ((u, v), (v, u)):
        for m in (-1, 0, 4, 7):
            assert sp.simplify(a**2 + (m-2)*a + m*b - (2*m + 1)) == 0


def cau10(da):
    (b,) = [b for s in da["stages"] for b in s["blocks"] if b.get("text", "").startswith(DAU)]
    return b


def viec():
    cu = cau10(json.loads((REPO / DAP_AN).read_text()))["text"]
    prompt = CHUNG + r'''
## Việc: viết lại lời giải + barem Câu 10 đề kiểm tra, BỎ cách "hạ bậc", dùng THAY NGƯỢC tổng hai nghiệm
Thứ tự: (1) $ac<0$ nên có hai nghiệm phân biệt; (2) định lí Viète, ghi CẢ $x_1+x_2=2$ và $x_1x_2=-1$; (3) nói rõ vì $x_1+x_2=2$ nên thay $2=x_1+x_2$ vào hệ thức, biến đổi vế trái $x_1^2+(m-2)x_1+mx_2=x_1^2+mx_1-(x_1+x_2)x_1+mx_2=m(x_1+x_2)-x_1x_2$; (4) thay tổng, tích: $2m+1=9$, $m=4$. Kết bằng "Vậy $m=4$."
TUYỆT ĐỐI KHÔNG viết "$x_1^2=2x_1+1$", không dùng chữ "hạ bậc".
- "statement" = toàn bộ khối, bắt đầu ĐÚNG bằng phần đầu "\textbf{Câu 10 (1,0 điểm).}\\*[3pt] " như bản cũ. Đúng 4 phần điểm, mỗi phần kết bằng " \hfill \textit{(0,25đ)}", các dòng cách nhau [[br]], KHÔNG thêm \hspace, KHÔNG có [[fill]].
- Mỗi mắt xích một dòng. KHÔNG dùng "suy ra", "do đó", "chứng tỏ", không dấu chấm phẩy, không dấu ba chấm. "solution" để chuỗi rỗng.
- Tự tính lại đáp số, ghi vào ghi_chu.
Đầu ra {"sua":[{"label":"Câu 10.","statement","solution"}],"ghi_chu":"…"}

## Bản cũ
''' + cu + "\n"
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": str(DAP_AN), "labels": ["Câu 10."]}}
    (REPO / f"storage/gemini/hang-doi/{VID}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print(VID, len(prompt) // 1000, "k ký tự")


def thay(o, khoa, cu, moi):
    assert o[khoa].count(cu) == 1, (cu, o[khoa])
    o[khoa] = o[khoa].replace(cu, moi)


def lap(ghi):
    da = json.loads((REPO / DAP_AN).read_text())
    de = json.loads((REPO / DE_TM).read_text())
    kq = json.loads((REPO / f"storage/gemini/xong/{VID}.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    (r,) = data["sua"]
    print("## ghi chú thợ:", data["ghi_chu"])
    moi = don(SUA or r["statement"])
    assert moi.startswith(DAU) and moi.count("(0,25đ)") == 4 and "[[fill" not in moi
    assert not any(c in moi for c in ("hạ bậc", "x_1^2=2x_1", "suy ra", "do đó", ";", "...", "ldots"))
    cau10(da)["text"] = moi
    print(moi.replace("[[br]]", "\n   "))

    ma_tran = da["stages"][0]["blocks"][1]
    thay(ma_tran, "text", "Viète không đối xứng, hạ bậc:", "Viète không đối xứng, thay ngược:")
    (c,) = [c for c in de["de"][0]["cau"] if c["ma"] == "Câu 10"]
    thay(c, "dang", "Viète không đối xứng, hạ bậc:", "Viète không đối xứng, thay ngược:")
    c["dap_an"] = r"Thay $2=x_1+x_2$, vế trái bằng $m(x_1+x_2)-x_1x_2=2m+1$, được $m=4$"
    (i,) = [i for i, t in enumerate(de["ghi_chu"]) if "không đối xứng hạ bậc" in t]
    thay(de["ghi_chu"], i, "không đối xứng hạ bậc", "không đối xứng")
    de["ghi_chu"].insert(i + 1, "Chốt 30/11/2026: Câu 10 giải bằng cách thay ngược tổng, tích hai nghiệm (thay $2=x_1+x_2$).")
    if ghi:
        for duong, obj in ((DAP_AN, da), (DE_TM, de)):
            (REPO / duong).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", DAP_AN, DE_TM)


SUA = None  # Claude sửa tay sau khi soát (nếu cần)

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
