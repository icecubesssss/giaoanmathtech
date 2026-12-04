#!/usr/bin/env python3
"""Sửa Phiếu 6.5 ngày 30/11/2026: bỏ hạ bậc (chốt thay ngược); Ví dụ 2 khai triển là triệt tiêu.

    .venv/bin/python scripts/gemini/sua_3011_p5_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua3011-p5-ch6-9c
    .venv/bin/python scripts/gemini/sua_3011_p5_ch6_9c.py lap [--ghi]
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sua_3011_p3_ch6_9c import TM, don, soat, vi_du  # noqa: E402
from viec_dung_p3_ch6_9c import CHUNG, MODEL  # noqa: E402

VID = "sua3011-p5-ch6-9c"
SEED = str(Path(TM).parent / "phieu-5-luyen-tap-chung-bai-tap-cuoi-chuong-vi.json")
MOC = "Lời giải}[[br]]"


def kiem():
    x = sp.symbols("x")
    u, v = sp.solve(x**2 - 4*x + 2, x)
    for a, b in ((u, v), (v, u)):
        # hiệu hai vế (trái - phải) phải bằng -3m - 9, tức là m < -3
        for m in (-5, -3, 0, 2):
            assert sp.simplify(m*a*(a-3) + 5 - 14 + m*(b**2 + 3*a - 15) - (-3*m - 9)) == 0


def viec():
    seed = json.loads((REPO / SEED).read_text())
    vd = vi_du(seed, "Ví dụ 2.")["text"]
    prompt = CHUNG + r'''
## Việc: viết lại lời giải Ví dụ 2, BỎ cách "hạ bậc"
Cách đúng: sau định lí Viète ($x_1+x_2=4$, $x_1x_2=2$), khai triển hai vế của bất phương trình rồi chuyển các hạng tử chứa $m$ sang vế trái. Hai hạng tử $-3mx_1$ và $3mx_1$ triệt tiêu, được $m(x_1^2+x_2^2-15)>9$. Tính $x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=12$. Được $-3m>9$, $m<-3$.
TUYỆT ĐỐI KHÔNG viết "$x_1^2=4x_1-2$", không dùng chữ "hạ bậc", không cần thay ngược.
- "statement" = CHỈ lời giải mới (phần sau tiêu đề "Lời giải"), KHÔNG chép đề. Giữ các dòng đầu (hệ số, $\Delta$, định lí Viète) như cũ. Mỗi mắt xích một dòng, các dòng cách nhau [[br]], KHÔNG thêm \hspace. Kết bằng dòng "Vậy …".
- Có 6-8 ô [[fill:đáp án]] ở chỗ then chốt. Ô nằm trong $…$ thì đáp án KHÔNG bọc $. Giá trị đã khoét không được in sẵn ở dòng phía dưới. Không để ba dấu "]" liền nhau.
- KHÔNG dùng "suy ra", "do đó", "chứng tỏ". Không dấu ba chấm, không dấu chấm phẩy. "solution" để chuỗi rỗng.
- Tự tính lại đáp số, ghi vào ghi_chu.
Đầu ra {"sua":[{"label":"Ví dụ 2.","statement","solution"}],"ghi_chu":"…"}

## Ví dụ 2 hiện tại
''' + vd + "\n"
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": SEED, "labels": ["Ví dụ 2."]}}
    (REPO / f"storage/gemini/hang-doi/{VID}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print(VID, len(prompt) // 1000, "k ký tự")


def thay(o, khoa, cu, moi):
    assert o[khoa].count(cu) == 1, (cu, o[khoa])
    o[khoa] = o[khoa].replace(cu, moi)


def lap(ghi):
    seed = json.loads((REPO / SEED).read_text())
    tm = json.loads((REPO / TM).read_text())
    kq = json.loads((REPO / f"storage/gemini/xong/{VID}.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    (r,) = data["sua"]
    print("## ghi chú thợ:", data["ghi_chu"])
    moi = don(SUA or r["statement"])
    soat(moi, "Ví dụ 2.")
    assert "hạ bậc" not in moi and "x_1^2=4x_1" not in moi and moi.count("[[fill:") >= 6
    b = vi_du(seed, "Ví dụ 2.")
    giu, _ = b["text"].split(MOC)
    b["text"] = giu + MOC + moi
    print(b["text"].replace("[[br]]", "\n   "))

    on, kn, lt1 = seed["stages"][:3]
    thay(on, "teacher_note", "định lí Viète, hạ bậc)", "định lí Viète, giải bài toán bằng cách lập phương trình)")
    thay(on["blocks"][0], "text", r"3) Nếu $x_1$ là nghiệm của phương trình $x^2-9x+10=0$, viết $x_1^2$ theo $x_1$.",
         r"3) Phương trình $x^2-9x+10=0$ có hai nghiệm $x_1$, $x_2$. Số $9$ bằng tổng hay tích của hai nghiệm?")
    assert kn["blocks"][5]["title"] == "6. Nghiệm của phương trình bậc hai"
    del kn["blocks"][5]
    thay(kn["blocks"][5], "title", "7.", "6.")
    thay(kn, "teacher_note", "7 khung", "6 khung")
    thay(lt1, "teacher_note", "(hạ bậc không đối xứng)", "(biểu thức chưa đối xứng)")
    (h,) = [b for b in lt1["blocks"] if "Mạch 2." in b.get("text", "") and b.get("variant") == "heading"]
    thay(h, "text", "(hạ bậc và hệ thức bậc nhất)", "(khai triển rút gọn và hệ thức bậc nhất)")

    (row,) = [x for x in tm["phieu"][4]["rows"] if x["stt"] == 23]
    assert "hạ bậc" in row["dang"]
    row["dang"] = (r"Ví dụ chữa mẫu Bài III.3 biểu thức chưa đối xứng (cấu trúc đề Hà Nội 2025, 2026): khai triển, "
                   r"hai hạng tử không đối xứng triệt tiêu, còn $x_1^2+x_2^2$ đưa về tổng, tích \textit{(C6-13)}")
    thay(tm["vidu"], 4, r"Bài III.3 hạ bậc không đối xứng (thay $x_1^2$, $x_2^2$ rồi đưa về tổng hai nghiệm)",
         r"Bài III.3 biểu thức chưa đối xứng (khai triển, rút gọn rồi đưa $x_1^2+x_2^2$ về tổng, tích)")
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        (REPO / TM).write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED, TM)


SUA = None  # Claude sửa tay sau khi soát (nếu cần)

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
