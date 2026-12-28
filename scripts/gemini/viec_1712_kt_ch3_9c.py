#!/usr/bin/env python3
"""Sinh việc Gemini: ĐÁP ÁN + BAREM đề kiểm tra chương III Đại số 9C (90′) — 17/12/2026.

    .venv/bin/python scripts/gemini/viec_1712_kt_ch3_9c.py
    python3 scripts/gemini/tho.py --mot kt-9c-ch3-dap-an
    .venv/bin/python scripts/dung_kt_ch3_9c.py --dap-an
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_kt_ch3_9c import DAN, DE  # noqa: E402
from gemini.viec_1112_kt_ch2_9c import LUAT  # noqa: E402

VID = "kt-9c-ch3-dap-an"
MAU = REPO / "storage/gemini/xong/kt-9c-ch2-dap-an.json"
DE_TXT = "\n".join(f"- {c}. {st}" for c, st in [("Dẫn chung", DAN["5"]), ("Dẫn chung", DAN["6"]), *DE.items()])

DAP_SO = r'''
## Đáp số ĐÚNG và chia điểm (đã kiểm bằng máy; dùng đúng số, đúng điểm; [x] là điểm của bước)
- Câu 1 (0,75): căn bậc hai của $256$ là $16$ và $-16$ [0,25]; của $0{,}04$ là $0{,}2$ và $-0{,}2$ [0,25]; của $\dfrac{121}{36}$ là $\dfrac{11}{6}$ và $-\dfrac{11}{6}$ [0,25]. Mỗi số nêu căn cứ ngắn kiểu "Vì $16^2=256$ và $(-16)^2=256$". Cuối câu một câu "Vậy".
- Câu 2 (0,75): $A$ xác định khi $3x+6\ge 0$ [0,25]; $3x\ge -6$, $x\ge -2$ [0,25]; khi $x=5$ (thoả mãn): $A=\sqrt{3\cdot 5+6}=\sqrt{21}\approx 4{,}58$ + Vậy [0,25].
- Câu 3 (0,75): $n=1$: $P=\sqrt[3]{64}=4$ [0,25]; $n=-1$: $P=\sqrt[3]{-64}=-4$ [0,25]; $n=\dfrac{1}{125}$: $P=\sqrt[3]{\dfrac{64}{125}}=\dfrac{4}{5}$ [0,25]. Vậy.
- Câu 4 (0,75): a) $\sqrt{0{,}16}\cdot\sqrt{64}=0{,}4\cdot 8=3{,}2$ [0,25]; b) $\sqrt{28\cdot 7}=\sqrt{196}$ [0,25]; $=14$ [0,25]. Vậy.
- Câu 5 (3,0):
  a) (1,0) $x=9$ thoả mãn điều kiện [0,25]; thay vào $A=\dfrac{\sqrt{9}}{\sqrt{9}+2}$ [0,25]; $A=\dfrac{3}{3+2}=\dfrac{3}{5}$ [0,25]; Vậy $A=\dfrac{3}{5}$ khi $x=9$ [0,25].
  b) (1,0) $B=\dfrac{5(\sqrt{x}+2)-(16+2\sqrt{x})}{(\sqrt{x}-2)(\sqrt{x}+2)}$ [0,25]; $B=\dfrac{5\sqrt{x}+10-16-2\sqrt{x}}{(\sqrt{x}-2)(\sqrt{x}+2)}=\dfrac{3\sqrt{x}-6}{(\sqrt{x}-2)(\sqrt{x}+2)}$ [0,25]; $B=\dfrac{3(\sqrt{x}-2)}{(\sqrt{x}-2)(\sqrt{x}+2)}$ [0,25]; $B=\dfrac{3}{\sqrt{x}+2}$ + Vậy [0,25].
  c) (1,0) $5A+B=\dfrac{5\sqrt{x}+3}{\sqrt{x}+2}$ [0,25]; $5A+B\le 3$ thì $\dfrac{5\sqrt{x}+3}{\sqrt{x}+2}\le 3$; vì $\sqrt{x}+2>0$, nhân hai vế: $5\sqrt{x}+3\le 3\sqrt{x}+6$ [0,25]; $2\sqrt{x}\le 3$, $\sqrt{x}\le\dfrac{3}{2}$, $x\le\dfrac{9}{4}$ [0,25]; kết hợp điều kiện được $0\le x\le\dfrac{9}{4}$, $x$ nguyên lớn nhất là $2$. Vậy $x=2$ [0,25].
- Câu 6 (1,5):
  a) (0,75) $\dfrac{\sqrt{39}}{\sqrt{13}}=\sqrt{3}$, $\dfrac{3}{4}\sqrt{48}=3\sqrt{3}$ [0,25]; $\sqrt{(2-2\sqrt{3})^2}=|2-2\sqrt{3}|=2\sqrt{3}-2$ vì $2<2\sqrt{3}$ [0,25]; $P=\sqrt{3}-3\sqrt{3}+2\sqrt{3}-2=-2$ + Vậy [0,25].
  b) (0,75) $\dfrac{\sqrt{6}+\sqrt{2}}{1+\sqrt{3}}=\dfrac{\sqrt{2}(\sqrt{3}+1)}{1+\sqrt{3}}=\sqrt{2}$ [0,25]; $\dfrac{3}{\sqrt{5}-\sqrt{2}}=\dfrac{3(\sqrt{5}+\sqrt{2})}{5-2}=\sqrt{5}+\sqrt{2}$ [0,25]; $B=(\sqrt{5}+2\sqrt{2})(\sqrt{5}-2\sqrt{2})=5-8=-3$ + Vậy [0,25].
- Câu 7 (0,75): điều kiện xác định $x\ge -2$; $\sqrt{4(x+2)}+\sqrt{x+2}=9$; $2\sqrt{x+2}+\sqrt{x+2}=9$; $3\sqrt{x+2}=9$ [0,25]; $\sqrt{x+2}=3$; $x+2=9$ [0,25]; $x=7$ thoả mãn điều kiện + Vậy [0,25].
- Câu 8 (0,75): gọi độ dài cạnh là $a$ (cm), $a>0$; $a^3=220\,348$ [0,25]; $a=\sqrt[3]{220\,348}$ [0,25]; $a\approx 60{,}4$ + Vậy [0,25].
- Câu 9 (1,0): $B=\dfrac{\sqrt{x}(\sqrt{x}-6)+(\sqrt{x}+6)+17\sqrt{x}+30}{(\sqrt{x}+6)(\sqrt{x}-6)}=\dfrac{x+12\sqrt{x}+36}{(\sqrt{x}+6)(\sqrt{x}-6)}=\dfrac{(\sqrt{x}+6)^2}{(\sqrt{x}+6)(\sqrt{x}-6)}=\dfrac{\sqrt{x}+6}{\sqrt{x}-6}$ [0,25]; $M=A\cdot B=\dfrac{4}{\sqrt{x}-6}$ [0,25]; $M$ lớn nhất nên xét $M>0$, khi đó $\sqrt{x}-6>0$. $M$ nguyên dương nên $\sqrt{x}=6+\dfrac{4}{M}$ là số hữu tỉ; mà $x$ là số nguyên nên $\sqrt{x}$ là số nguyên, $\sqrt{x}-6$ là ước nguyên dương của $4$ [0,25]; $M$ lớn nhất khi $\sqrt{x}-6$ nhỏ nhất, tức $\sqrt{x}-6=1$, $\sqrt{x}=7$, $x=49$ (thoả mãn), khi đó $M=4$ + Vậy [0,25].
'''

VIEC = r'''
## Việc của bạn — trả về JSON đúng schema
- "cau": 9 phần tử theo thứ tự, "ma" là "Câu 1" … "Câu 9" (Câu 5 gộp cả a, b, c trong một text; Câu 6 gộp a, b). "text" bắt đầu "\\textbf{Câu 1 (0,75 điểm).}[[br]]…"; ý bắt đầu dòng mới bằng "a) ", "b) ". Điểm mỗi bước ghi cuối dòng " \\hfill \\textit{(0,25đ)}". Ở Câu 5 và Câu 6 mỗi ý có một câu "Vậy".
- "bieu_diem": "\\textbf{Phần I (3,0đ):} Câu 1 $0{,}75$đ $-$ Câu 2 $0{,}75$đ …[[br]]\\textbf{Phần II (7,0đ):} Câu 5 $3{,}0$đ (a $1{,}0$đ, b $1{,}0$đ, c $1{,}0$đ) $-$ Câu 6 $1{,}5$đ (a $0{,}75$đ, b $0{,}75$đ) …".
- "tru_diem": "\\textbf{Tổng: 10,0 điểm.} Học sinh giải cách khác đúng vẫn cho điểm tối đa từng phần." + lỗi trừ điểm: Câu 1 chỉ nêu căn bậc hai dương thì không cho điểm ý đó; Câu 5c không đối chiếu điều kiện trừ $0{,}25$đ; Câu 6a viết $\\sqrt{(2-2\\sqrt{3})^2}=2-2\\sqrt{3}$ thì không cho điểm từ bước đó; Câu 7 thiếu điều kiện xác định hoặc không đối chiếu trừ $0{,}25$đ; Câu 8 thiếu đơn vị trừ $0{,}25$đ.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu khuôn chữ (đáp án chương II đã duyệt — CHỈ xem cách trình bày, KHÔNG chép nội dung)
'''

PROMPT = (r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra Toán 9 chương III "Căn bậc hai và căn bậc ba" cho học sinh lớp 9 TẦNG C (học lực trung bình). Đề 90 phút, thang 10 điểm. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## ĐỀ. Phần I: Câu 1–4 (3,0 điểm); Phần II: Câu 5–9 (7,0 điểm).
''' + DE_TXT + "\n" + DAP_SO + LUAT + "\n(Các số câu nhắc trong luật trên là của chương II; ở đây chỉ áp dụng phần cách viết. "
          "Mỗi phép biến đổi một dòng.)\n" + VIEC)


def main() -> None:
    raw = json.loads(MAU.read_text())
    kq = raw.get("ket_qua") or raw
    mau = "\n\n".join(c["text"] for c in kq["cau"] if c["ma"] in ("Câu 8", "Câu 10"))
    viec = {"id": VID, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT + mau, "files": [],
            "schema": "scripts/gemini/schema/dap-an-kt-ch2-9c.json", "timeout": "1200s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-03 9C kiem-tra-chuong/"}}
    out = REPO / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(viec['prompt']) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
