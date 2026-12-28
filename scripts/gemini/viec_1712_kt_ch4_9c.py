#!/usr/bin/env python3
"""Sinh việc Gemini: ĐÁP ÁN + BAREM đề kiểm tra chương IV Hình học 9C (45′) — 17/12/2026.

    .venv/bin/python scripts/gemini/viec_1712_kt_ch4_9c.py
    python3 scripts/gemini/tho.py --mot kt-9c-ch4-dap-an
    .venv/bin/python scripts/dung_kt_ch4_9c.py --dap-an
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_kt_ch4_9c import DAN7, DE  # noqa: E402
from gemini.viec_1112_kt_ch2_9c import LUAT  # noqa: E402

VID = "kt-9c-ch4-dap-an"
MAU = REPO / "storage/gemini/xong/kt-9c-ch3-dap-an.json"
DE_TXT = "\n".join(f"- {c}. {st}" for c, st in [("Dẫn chung", DAN7), *DE.items()])

DAP_SO = r'''
## Đáp số ĐÚNG và chia điểm (đã kiểm bằng máy; dùng đúng số, đúng điểm; [x] là điểm của bước). Mỗi câu 1,0 điểm, riêng Câu 7 là 3,0 điểm.
- Câu 1: Xét $\triangle ABC$ vuông tại $A$, theo định lí Pythagore: $BC^2=AB^2+AC^2=18^2+24^2=900$, $BC=30$ cm [0,25]; $\sin B=\dfrac{AC}{BC}=\dfrac{24}{30}=\dfrac{4}{5}$, $\cos B=\dfrac{AB}{BC}=\dfrac{18}{30}=\dfrac{3}{5}$ [0,25]; $\tan B=\dfrac{AC}{AB}=\dfrac{4}{3}$, $\cot B=\dfrac{AB}{AC}=\dfrac{3}{4}$ [0,25]; vì $\widehat{B}+\widehat{C}=90^\circ$ nên $\sin C=\cos B=\dfrac{3}{5}$, $\cos C=\sin B=\dfrac{4}{5}$, $\tan C=\cot B=\dfrac{3}{4}$, $\cot C=\tan B=\dfrac{4}{3}$ + Vậy [0,25].
- Câu 2: a) Vì $72^\circ+18^\circ=90^\circ$ nên $\sin 72^\circ=\cos 18^\circ$, $\cos 72^\circ=\sin 18^\circ$ [0,25]; $\tan 72^\circ=\cot 18^\circ$ [0,25]. b) $\cos 72^\circ=\sin 18^\circ\approx 0{,}31$ [0,25]; $\cot 72^\circ=\tan 18^\circ\approx 0{,}32$ + Vậy [0,25].
- Câu 3: a) $\sin 40^\circ 54'\approx 0{,}655$ [0,25]; b) $\cos 52^\circ 15'\approx 0{,}612$ [0,25]; c) $\tan 69^\circ 36'\approx 2{,}689$ [0,25]; d) $\cot 25^\circ 18'=\dfrac{1}{\tan 25^\circ 18'}\approx 2{,}116$ + Vậy [0,25].
- Câu 4: Xét $\triangle ABC$ vuông tại $A$, $BC=20$ cm: $AC=BC\cdot\sin B=20\cdot\sin 36^\circ$ [0,25]; $AC\approx 11{,}76$ cm [0,25]; $AB=BC\cdot\cos B=20\cdot\cos 36^\circ$ [0,25]; $AB\approx 16{,}18$ cm + Vậy [0,25].
- Câu 5: a) Vì $35^\circ+55^\circ=90^\circ$ và $67^\circ+23^\circ=90^\circ$ nên $\sin 35^\circ=\cos 55^\circ$ và $\cos 67^\circ=\sin 23^\circ$ [0,25]; $A=\cos 55^\circ+\sin 23^\circ-\cos 55^\circ-\sin 23^\circ$, $A=0$ [0,25]; b) $B=1$ (hệ thức $\sin^2\alpha+\cos^2\alpha=1$ với $\alpha=63^\circ$) [0,25]; c) $C=1$ (hệ thức $\tan\alpha\cdot\cot\alpha=1$ với $\alpha=72^\circ$) + Vậy [0,25].
- Câu 6: Gọi $A$ là gốc cây, $B$ là chỗ gãy, $C$ là ngọn cây chạm đất. Ta có $\triangle ABC$ vuông tại $A$, $AC=7{,}5$ m, $\widehat{C}=20^\circ$ [0,25]; $AB=AC\cdot\tan C=7{,}5\cdot\tan 20^\circ$ (m) [0,25]; $\cos C=\dfrac{AC}{BC}$ nên $BC=\dfrac{AC}{\cos C}=\dfrac{7{,}5}{\cos 20^\circ}$ (m) [0,25]; chiều cao của cây là $AB+BC=7{,}5\cdot\tan 20^\circ+\dfrac{7{,}5}{\cos 20^\circ}\approx 10{,}71$ (m) + Vậy [0,25].
- Câu 7 (3,0; hình đã vẽ sẵn ở trên, không mô tả hình):
  a) (1,0) Xét $\triangle ABC$ vuông tại $A$: $\widehat{ACB}=90^\circ-60^\circ=30^\circ$ [0,25]; $AC=AB\cdot\tan\widehat{ABC}=8\cdot\tan 60^\circ=8\sqrt{3}$ (cm) [0,25]; $\cos\widehat{ABC}=\dfrac{AB}{BC}$ nên $BC=\dfrac{AB}{\cos\widehat{ABC}}=\dfrac{8}{\cos 60^\circ}=16$ (cm) [0,25]; Vậy … [0,25].
  b) (1,0) Vì $AH\perp BC$ và $HD\perp AB$ nên $\widehat{AHB}=\widehat{ADH}=90^\circ$ [0,25]; Xét $\triangle AHB$ và $\triangle ADH$ có $\widehat{AHB}=\widehat{ADH}=90^\circ$, $\widehat{BAH}$ chung nên $\triangle AHB\backsim\triangle ADH$ (g.g) [0,25]; $\dfrac{AH}{AD}=\dfrac{AB}{AH}$ [0,25]; $AD\cdot AB=AH^2$ + Vậy [0,25].
  c) (1,0) Vì $\triangle BDH$ vuông tại $D$ nên $\widehat{DBH}+\widehat{DHB}=90^\circ$; vì $\widehat{AHB}=90^\circ$ nên $\widehat{DHA}+\widehat{DHB}=90^\circ$; nên $\widehat{DBH}=\widehat{DHA}$ [0,25]; Xét $\triangle DBH$ và $\triangle DHA$ có $\widehat{BDH}=\widehat{HDA}=90^\circ$, $\widehat{DBH}=\widehat{DHA}$ nên $\triangle DBH\backsim\triangle DHA$ (g.g) [0,25]; $\dfrac{DB}{DH}=\dfrac{DH}{DA}$ nên $DH^2=DA\cdot DB$ [0,25]; Xét $\triangle BDH$ vuông tại $D$: $\tan\widehat{DBH}=\dfrac{DH}{DB}$ nên $\tan^2\widehat{DBH}=\dfrac{DH^2}{DB^2}=\dfrac{DA\cdot DB}{DB^2}=\dfrac{DA}{DB}$ + Vậy [0,25].
- Câu 8 ($AB$ là toà nhà, $H$ là hình chiếu của $A$ trên $CD$, như hình trong đề): Tứ giác $ABDH$ có $\widehat{B}=\widehat{D}=\widehat{H}=90^\circ$ nên là hình chữ nhật, $DH=AB=60$ m [0,25]; Xét $\triangle AHD$ vuông tại $H$: $\tan\widehat{DAH}=\dfrac{DH}{AH}$ nên $AH=\dfrac{DH}{\tan\widehat{DAH}}=\dfrac{60}{\tan 35^\circ}$ (m) [0,25]; Xét $\triangle AHC$ vuông tại $H$: $CH=AH\cdot\tan\widehat{CAH}=\dfrac{60}{\tan 35^\circ}\cdot\tan 46^\circ$ (m) [0,25]; $CD=DH+CH=60+\dfrac{60\cdot\tan 46^\circ}{\tan 35^\circ}\approx 149$ (m) + Vậy [0,25].
'''

VIEC = r'''
## Việc của bạn — trả về JSON đúng schema
- "cau": 8 phần tử theo thứ tự, "ma" là "Câu 1" … "Câu 8" (Câu 7 gộp cả a, b, c trong một text). "text" bắt đầu "\\textbf{Câu 1 (1,0 điểm).}[[br]]…" (Câu 7 là "3,0 điểm"); ý bắt đầu dòng mới bằng "a) ", "b) ". Điểm mỗi bước ghi cuối dòng " \\hfill \\textit{(0,25đ)}". Câu 7 mỗi ý có một câu "Vậy", các câu khác một câu "Vậy" cuối câu. Một dòng không quá dài: dòng nào có từ ba phép tính trở lên thì tách thành hai dòng, điểm ghi ở dòng cuối của bước.
- "bieu_diem": "\\textbf{Phần I (4,0đ):} Câu 1 $1{,}0$đ $-$ Câu 2 $1{,}0$đ …[[br]]\\textbf{Phần II (6,0đ):} Câu 5 $1{,}0$đ … $-$ Câu 7 $3{,}0$đ (a $1{,}0$đ, b $1{,}0$đ, c $1{,}0$đ) …".
- "tru_diem": "\\textbf{Tổng: 10,0 điểm.} Học sinh giải cách khác đúng vẫn cho điểm tối đa từng phần." + lỗi trừ điểm: Câu 4, Câu 6, Câu 8 thiếu đơn vị hoặc làm tròn sai yêu cầu trừ $0{,}25$đ; Câu 6 chỉ tính phần thân còn đứng thì không cho hai bước cuối; Câu 7b, 7c dùng thẳng hệ thức đường cao mà không chứng minh tam giác đồng dạng thì không cho điểm hệ thức đó; Câu 7 viết sai thứ tự đỉnh tương ứng trừ $0{,}25$đ.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu khuôn chữ (đáp án chương III — CHỈ xem cách trình bày, KHÔNG chép nội dung)
'''

PROMPT = (r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra Toán 9 chương IV "Hệ thức lượng trong tam giác vuông" cho học sinh lớp 9 TẦNG C (học lực trung bình). Đề 45 phút, thang 10 điểm. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## ĐỀ. Phần I: Câu 1–4 (4,0 điểm); Phần II: Câu 5–8 (6,0 điểm).
''' + DE_TXT + "\n" + DAP_SO + LUAT + "\n(Các số câu nhắc trong luật trên là của chương II; ở đây chỉ áp dụng phần cách viết. "
          "Mỗi phép biến đổi một dòng. Trong chứng minh hình, nối bằng \"nên\", không dùng mũi tên.)\n" + VIEC)


def main() -> None:
    raw = json.loads(MAU.read_text())
    kq = raw.get("ket_qua") or raw
    mau = "\n\n".join(c["text"] for c in kq["cau"] if c["ma"] in ("Câu 7", "Câu 8"))
    viec = {"id": VID, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT + mau, "files": [],
            "schema": "scripts/gemini/schema/dap-an-kt-ch2-9c.json", "timeout": "1200s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-04 9C kiem-tra-chuong/"}}
    out = REPO / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(viec['prompt']) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
