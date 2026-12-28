#!/usr/bin/env python3
"""Sinh việc Gemini: ĐÁP ÁN + BAREM đề kiểm tra cuối học kì II 9C (90′) — 17/12/2026.

    .venv/bin/python scripts/gemini/viec_1712_kt_ck2_9c.py
    python3 scripts/gemini/tho.py --mot kt-9c-ck2-dap-an
    .venv/bin/python scripts/dung_kt_ck2_9c.py --dap-an
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_kt_ck2_9c import DE  # noqa: E402
from gemini.viec_1112_kt_ch2_9c import LUAT  # noqa: E402

VID = "kt-9c-ck2-dap-an"
DE_TXT = "\n".join(f"- Bài {b}. " + re.sub(r"\\adjustbox\{.*?\\end\{tikzpicture\}\}", "(hình trụ)", s) for b, s in DE.items())
DAP_SO = r'''
## Đáp số ĐÚNG và chia điểm (đã kiểm bằng máy; dùng đúng số, đúng điểm; [x] là điểm của bước, đặt ở cuối dòng cuối của bước đó)
- Bài I (1,0): a) số học sinh được khảo sát $5+15+12+8=40$ (học sinh) [0,25]; Vậy có $40$ học sinh [0,25]. b) tần số tương đối của bốn nhóm: $\dfrac{5}{40}\cdot 100\%=12{,}5\%$; $\dfrac{15}{40}\cdot 100\%=37{,}5\%$; $\dfrac{12}{40}\cdot 100\%=30\%$; $\dfrac{8}{40}\cdot 100\%=20\%$, mỗi nhóm một dòng [0,25 ở dòng cuối]; rồi câu "Ta có bảng tần số tương đối ghép nhóm:" [0,25 ở cuối câu này], sau đó là bảng viết ĐÚNG NGUYÊN chuỗi: \par\smallskip{\centering\renewcommand{\arraystretch}{1.25}\begin{tabular}{|l|c|c|c|c|}\hline \textbf{Nhóm chiều cao (cm)} & $[140; 150)$ & $[150; 160)$ & $[160; 170)$ & $[170; 180)$ \\ \hline \textbf{Tần số tương đối} & $12{,}5\%$ & $37{,}5\%$ & $30\%$ & $20\%$ \\ \hline\end{tabular}\par}
- Bài II (1,5):
  1) (1,0) Có $20$ kết quả có thể, các kết quả này đồng khả năng [0,25]; các kết quả thuận lợi là $1$; $5$; $9$; $13$; $17$ [0,25], có $5$ kết quả [0,25]; xác suất là $\dfrac{5}{20}=\dfrac{1}{4}$ + Vậy [0,25].
  2) (0,5) Kí hiệu ba viên bi màu xanh là $X_1$, $X_2$, $X_3$, viên bi màu đỏ là $Đ$ (viết trong chữ thường \text{Đ}). $\Omega=\{X_1X_2;\ X_1X_3;\ X_2X_3;\ X_1\text{Đ};\ X_2\text{Đ};\ X_3\text{Đ}\}$, có $6$ kết quả đồng khả năng [0,25]; có $3$ kết quả thuận lợi là $X_1\text{Đ}$, $X_2\text{Đ}$, $X_3\text{Đ}$; $P(A)=\dfrac{3}{6}=\dfrac{1}{2}$ + Vậy [0,25].
- Bài III (3,5):
  1) (2,0) Gọi số công nhân lúc đầu là $x$ (người), $x\in\mathbb{N}^*$ [0,25]; theo dự định mỗi người làm $\dfrac{300}{x}$ (cái giỏ) [0,25]; sau khi bổ sung có $x+5$ (người), mỗi người làm $\dfrac{300}{x+5}$ (cái giỏ) [0,25]; phương trình $\dfrac{300}{x}-\dfrac{300}{x+5}=3$ [0,25]; $300(x+5)-300x=3x(x+5)$; $1500=3x^2+15x$; $x^2+5x-500=0$ [0,25]; $\Delta=5^2-4\cdot 1\cdot(-500)=2025>0$, $\sqrt{\Delta}=45$ [0,25]; $x_1=\dfrac{-5+45}{2}=20$ (thoả mãn), $x_2=\dfrac{-5-45}{2}=-25$ (loại) [0,25]; Vậy lúc đầu xưởng có $20$ công nhân [0,25].
  2a) (0,75) $a=1$, $b=m+1$, $c=-3$; $\Delta=(m+1)^2-4\cdot 1\cdot(-3)=(m+1)^2+12$ [0,25]; vì $(m+1)^2\ge 0$ với mọi $m$ nên $\Delta=(m+1)^2+12>0$ với mọi $m$ [0,25]; Vậy phương trình luôn có $2$ nghiệm phân biệt với mọi $m$ [0,25].
  2b) (0,75) theo định lí Viète: $x_1+x_2=-(m+1)$, $x_1x_2=-3$ [0,25] (vì $x_1x_2=-3\ne 0$ nên $x_1\ne 0$, $x_2\ne 0$); $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{x_1x_2}=\dfrac{-(m+1)}{-3}=\dfrac{m+1}{3}$ [0,25]; $\dfrac{m+1}{3}=2$; $m+1=6$; $m=5$ + Vậy [0,25].
- Bài IV (3,5):
  1a) (0,5) $V=\pi r^2h\approx 3{,}14\cdot 0{,}5^2\cdot 1{,}8$ [0,25]; $V\approx 1{,}413$ (m$^3$) + Vậy [0,25].
  1b) (0,5) thời gian vòi chảy đầy bể: $1{,}413:2=0{,}7065$ (giờ) [0,25]; làm tròn $0{,}7065\approx 0{,}7$; Vậy sau khoảng $0{,}7$ giờ [0,25].
  2a) (1,0) $AB\perp CD$ tại $I$ nên $\widehat{KIB}=90^\circ$, tam giác $KIB$ vuông tại $I$ nên $K$, $I$, $B$ cùng thuộc đường tròn đường kính $KB$ [0,25]; $\widehat{AEB}=90^\circ$ (góc nội tiếp chắn nửa đường tròn) [0,25]; $K$ thuộc $AE$ nên $\widehat{KEB}=90^\circ$, tam giác $KEB$ vuông tại $E$ nên $K$, $E$, $B$ cùng thuộc đường tròn đường kính $KB$ [0,25]; Vậy bốn điểm $K$, $E$, $B$, $I$ cùng thuộc đường tròn đường kính $KB$, tứ giác $KEBI$ nội tiếp [0,25].
  2b) (1,0) Xét $\triangle AIK$ và $\triangle AEB$: $\widehat{AIK}=\widehat{AEB}=90^\circ$ [0,25]; $\widehat{EAB}$ chung [0,25]; $\triangle AIK\backsim\triangle AEB$ (g.g) [0,25]; $\dfrac{AI}{AE}=\dfrac{AK}{AB}$ (các cạnh tương ứng tỉ lệ), vậy $AK\cdot AE=AI\cdot AB$ [0,25].
  2c) (0,5) Tam giác $APB$ có $PI\perp AB$, $AE\perp PB$, hai đường cao $PI$ và $AE$ cắt nhau tại $K$ nên $K$ là trực tâm, $BQ\perp AP$, $\widehat{AQB}=90^\circ$. Các tam giác $AQB$ và $AEB$ vuông có chung cạnh huyền $AB$ nên $A$, $Q$, $E$, $B$ cùng thuộc đường tròn đường kính $AB$, $\widehat{QAE}=\widehat{QBE}$ (hai góc nội tiếp cùng chắn cung $QE$) [0,25]. Các tam giác $AQK$ và $AIK$ vuông có chung cạnh huyền $AK$ nên $A$, $Q$, $K$, $I$ cùng thuộc đường tròn đường kính $AK$, $\widehat{KIQ}=\widehat{KAQ}$ (cùng chắn cung $KQ$). Trong đường tròn đường kính $KB$: $\widehat{KIE}=\widehat{KBE}$ (cùng chắn cung $KE$). Vì $\widehat{KAQ}=\widehat{QAE}$ và $\widehat{KBE}=\widehat{QBE}$ nên $\widehat{KIQ}=\widehat{KIE}$, mà tia $IK$ nằm giữa hai tia $IE$ và $IQ$. Vậy $IK$ là phân giác của $\widehat{EIQ}$ [0,25].
- Bài V (0,5): gọi hai kích thước của hình chữ nhật là $x$, $y$ (cm), $x>0$, $y>0$; nửa chu vi là $15$ cm nên $x+y=15$, diện tích $xy=56$; $x$, $y$ là hai nghiệm của phương trình $t^2-15t+56=0$; $\Delta=(-15)^2-4\cdot 1\cdot 56=1>0$; $t_1=8$, $t_2=7$, hai kích thước là $7$ cm và $8$ cm [0,25]; quay quanh cạnh dài $8$ cm: $r=7$, $h=8$, $V_1=\pi\cdot 7^2\cdot 8=392\pi$ (cm$^3$); quay quanh cạnh dài $7$ cm: $r=8$, $h=7$, $V_2=\pi\cdot 8^2\cdot 7=448\pi$ (cm$^3$); $448\pi>392\pi$; Vậy thể tích lớn nhất là $448\pi$ cm$^3$ [0,25].
'''
VIEC = r'''
## Việc của bạn — trả về JSON đúng schema
- "cau": 5 phần tử theo thứ tự, "ma" là "Bài I", "Bài II", "Bài III", "Bài IV", "Bài V" (mỗi bài gộp mọi ý trong một text). "text" bắt đầu "\\textbf{Bài I (1,0 điểm).}[[br]]…". Ý lớn bắt đầu dòng mới bằng "1) " hoặc "2) ", ý nhỏ bằng "a) ", "b) ", "c) " (Bài III: "2) a) …" thì ghi dòng "2) a) …"; Bài IV: ý 2 bắt đầu dòng bằng "2) a) …"). Điểm mỗi bước ghi cuối dòng " \\hfill \\textit{(0,25đ)}". Mỗi ý có một câu "Vậy". Phần chứng minh hình: mỗi khẳng định một dòng kèm căn cứ trong ngoặc, không vẽ hình.
- "bieu_diem": "\\textbf{Bài I (1,0đ):} a $0{,}5$đ, b $0{,}5$đ[[br]]\\textbf{Bài II (1,5đ):} …" đủ 5 bài (II: 1) 1,0 · 2) 0,5; III: 1) 2,0 · 2a 0,75 · 2b 0,75; IV: 1a 0,5 · 1b 0,5 · 2a 1,0 · 2b 1,0 · 2c 0,5).
- "tru_diem": "\\textbf{Tổng: 10,0 điểm.} Học sinh giải cách khác đúng vẫn cho điểm tối đa từng phần." + lỗi trừ điểm: Bài III.1 thiếu điều kiện của ẩn hoặc không đối chiếu điều kiện trừ $0{,}25$đ; Bài IV.1 thiếu đơn vị trừ $0{,}25$đ; Bài IV.2 hình vẽ sai thì không chấm ý liên quan; Bài V chỉ xét một cách quay thì không cho $0{,}25$đ cuối.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.
'''
PROMPT = (r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra cuối học kì II Toán 9 cho học sinh lớp 9 học lực trung bình. Đề 90 phút, thang 10 điểm. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## ĐỀ
''' + DE_TXT + "\n" + DAP_SO + LUAT + "\n(Các số câu nhắc trong luật trên là của chương II; ở đây chỉ áp dụng phần cách viết. Mỗi phép biến "
          "đổi một dòng.)\n" + VIEC)


def main() -> None:
    viec = {"id": VID, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT, "files": [],
            "schema": "scripts/gemini/schema/dap-an-kt-ch2-9c.json", "timeout": "1200s",
            "meta": {"loai": "de-kiem-tra", "seed_dich": "lop-9/de-kiem-tra-cuoi-ki-2/"}}
    out = REPO / "storage/gemini/hang-doi" / f"{VID}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(PROMPT) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
