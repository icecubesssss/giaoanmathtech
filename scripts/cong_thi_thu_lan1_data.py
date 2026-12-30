#!/usr/bin/env python3
"""Dữ liệu "Đề thi thử vào 10 – Lần 1" (Mathtech) cho trang Chấm thi thử vào 10.

Nguồn: Drive 1QWJZf7MSw5cGi6jtyqUDGLwTzvYHGQxs, bản lưu
inputs/refs/de-thi/lop-9/thi-thu-mathtech/de-thi-thu-vao-10-lan-1-co-dap-an.pdf
Ma trận, mức, điểm: trang 3 của PDF (sửa nhãn Viète "III.2" → III.3).
Barem: điểm thành phần in đậm trong đáp án (trang 4–11), giữ nguyên độ chia của đáp án gốc.
Mã kỹ thuật T-xx (để gợi ý bài luyện lại): Claude gán theo phan-dang-y.json, cần Thầy soát.

Ghi: storage/artifacts/cong-thi-thu-vao-10/data/de-lan-1.json
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "storage/artifacts/cong-thi-thu-vao-10/data/de-lan-1.json"
APP = ROOT / "storage/apps/cham-thi-thu"

DE = {
    "ma": "lan-1",
    "ten": "Đề thi thử vào 10 – Lần 1",
    "pdf": "https://drive.google.com/file/d/1QWJZf7MSw5cGi6jtyqUDGLwTzvYHGQxs/view",
    "bai": [
        {"label": "Bài I. (1,5 điểm)", "de": r"""1) Biểu đồ tần số ghép nhóm ghi lại tốc độ (km/h) của $44$ ô tô đi qua một trạm đo tốc độ: nhóm $[40;45)$: $4$ xe; $[45;50)$: $14$ xe; $[50;55)$: $8$ xe; $[55;60)$: $10$ xe; $[60;65)$: $6$ xe; $[65;70)$: $2$ xe. Hãy cho biết số lượng ô tô ở nhóm nào nhiều nhất? Tính tần số tương đối ghép nhóm của nhóm đó (làm tròn kết quả đến chữ số thập phân thứ nhất). [[br]] 2) Trong một trò chơi, có một bánh xe được gắn vào một trục quay vuông góc với mặt đất có mũi tên ở tâm. Bánh xe được chia làm tám hình quạt như nhau và được đánh số từ $1$ đến $8$. Người chơi quay bánh xe một lần. Người chơi trúng giải thưởng nếu mũi tên dừng lại ở hình quạt mang số chia hết cho $4$. Tính xác suất của biến cố $A$: "Người chơi trúng giải thưởng"."""},
        {"label": "Bài II. (1,5 điểm)", "de": r"""Cho hai biểu thức $A = \dfrac{\sqrt{x}+2}{\sqrt{x}-3}$ và $B = \dfrac{\sqrt{x}+5}{\sqrt{x}+1} + \dfrac{\sqrt{x}-7}{1-x}$ với $x \ge 0,\ x \ne 1,\ x \ne 9$. [[br]] 1) Tính giá trị của biểu thức $A$ khi $x = 16$. [[br]] 2) Rút gọn biểu thức $B$. [[br]] 3) Tìm giá trị nguyên lớn nhất của $x$ để $\dfrac{A}{B} < \dfrac{1}{2}$."""},
        {"label": "Bài III. (2,5 điểm)", "de": r"""1) Rạp chiếu phim Quốc gia quy định giá vé xem phim của người lớn và trẻ em khác nhau. Gia đình Mai có $3$ người lớn và $2$ trẻ em mua vé hết tổng $590$ nghìn đồng. Gia đình Lan có $2$ người lớn và $1$ trẻ em cũng đi xem phim và mua vé hết tổng $370$ nghìn đồng. Hỏi giá vé quy định của người lớn và trẻ em là bao nhiêu? [[br]] 2) Một nhóm gồm $15$ học sinh (cả nam và nữ) tham gia buổi lao động trồng cây. Các bạn nam trồng được $54$ cây, các bạn nữ trồng được $30$ cây. Mỗi bạn nam trồng được số cây như nhau và mỗi bạn nữ trồng được số cây như nhau. Tính số học sinh nam và số học sinh nữ của nhóm, biết rằng mỗi bạn nam trồng được nhiều hơn mỗi bạn nữ $1$ cây. [[br]] 3) Cho phương trình $x^2-(m+5)x+3m+6=0$ $(*)$ với tham số $m$. Tìm $m$ để phương trình $(*)$ có hai nghiệm phân biệt $x_1, x_2$ là độ dài hai cạnh góc vuông của một tam giác vuông có độ dài cạnh huyền bằng $5$."""},
        {"label": "Bài IV. (4,0 điểm)", "de": r"""1) Một cốc nước có dạng hình trụ có đường kính đáy bằng $6$ cm, chiều cao $12$ cm và chứa một lượng nước cao $10$ cm. [[br]] a) Tính thể tích nước chứa trong cốc. [[br]] b) Người ta thả từ từ từng viên bi hình cầu làm bằng thép đặc (không thấm nước) có đường kính $20$ mm vào trong cốc. Hỏi có thể thả tối đa bao nhiêu viên bi để nước không bị tràn ra ngoài? [[br]] 2) Cho đường tròn $(O;R)$ và một điểm $A$ nằm ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ của đường tròn $(O)$ (với $B, C$ là các tiếp điểm). [[br]] a) Chứng minh bốn điểm $A, B, O, C$ cùng thuộc một đường tròn. [[br]] b) Kẻ đường kính $BD$ của đường tròn $(O)$. Gọi $H$ là giao điểm của hai đường thẳng $AO$ và $BC$. Kẻ đường thẳng $CK$ vuông góc với $BD$ tại $K$. Chứng minh đường thẳng $HO$ song song với đường thẳng $CD$ và $CK.OC = AC.KD$. [[br]] c) Gọi $I$ là giao điểm của $AD$ và $CK$. Chứng minh $HI$ vuông góc với $AB$."""},
        {"label": "Bài V. (0,5 điểm)", "de": r"""Một phân xưởng sản xuất những chiếc thùng giấy có dạng hình hộp chữ nhật không có nắp với các kích thước $x, y, z$ (dm). Biết tỉ số hai cạnh đáy là $x:y = 1:3$, thể tích của thùng bằng $18$ lít. Để tốn ít vật liệu nhất thì các kích thước của mỗi chiếc thùng giấy là bao nhiêu?"""},
    ],
    "y": [
        {"c": "I.1", "cd": "Thống kê và Xác suất", "nd": "Tìm tần số ghép nhóm và tần số tương đối ghép nhóm", "muc": "NB", "diem": 1.0, "kt": ["T-02"],
         "buoc": [{"d": 0.5, "t": r"Số lượng ô tô ở nhóm $[45;50)$ nhiều nhất ($14$ xe)."},
                  {"d": 0.5, "t": r"Tần số tương đối ghép nhóm của nhóm $[45;50)$: $\dfrac{14}{44}\cdot 100\% \approx 31{,}8\%$."}]},
        {"c": "I.2", "cd": "Thống kê và Xác suất", "nd": "Tính xác suất của biến cố", "muc": "NB", "diem": 0.5, "kt": ["T-06"],
         "buoc": [{"d": 0.5, "t": r"Liệt kê $8$ phần tử của không gian mẫu, khẳng định các kết quả đồng khả năng; có $2$ kết quả thuận lợi (hình quạt số $4$ và số $8$); $P(A)=\dfrac{2}{8}=\dfrac{1}{4}$."}]},
        {"c": "II.1", "cd": "Căn thức", "nd": "Tính giá trị của biểu thức tại 1 giá trị của x", "muc": "NB", "diem": 0.25, "kt": ["T-09"],
         "buoc": [{"d": 0.25, "t": r"Thay $x=16$ (TMĐK) vào $A$: $A=\dfrac{\sqrt{16}+2}{\sqrt{16}-3}=6$."}]},
        {"c": "II.2", "cd": "Căn thức", "nd": "Biến đổi đơn giản, rút gọn biểu thức chứa căn thức bậc hai", "muc": "TH", "diem": 0.75, "kt": ["T-12"],
         "buoc": [{"d": 0.75, "t": r"Quy đồng với mẫu $(\sqrt{x}+1)(1-\sqrt{x})$: $B=\dfrac{-x-3\sqrt{x}-2}{(1+\sqrt{x})(1-\sqrt{x})}=\dfrac{-(\sqrt{x}+1)(\sqrt{x}+2)}{(1+\sqrt{x})(1-\sqrt{x})}=\dfrac{\sqrt{x}+2}{\sqrt{x}-1}$."}]},
        {"c": "II.3", "cd": "Căn thức", "nd": "Tìm x thỏa mãn yêu cầu bài toán", "muc": "VD", "diem": 0.5, "kt": ["T-14"],
         "buoc": [{"d": 0.5, "t": r"$\dfrac{A}{B}=\dfrac{\sqrt{x}-1}{\sqrt{x}-3}$; $\dfrac{A}{B}<\dfrac12 \Leftrightarrow \dfrac{\sqrt{x}+1}{2\sqrt{x}-6}<0$; vì $\sqrt{x}+1>0$ nên $2\sqrt{x}-6<0$ hay $x<9$; kết hợp điều kiện, giá trị nguyên lớn nhất là $x=8$."}]},
        {"c": "III.1", "cd": "Hệ PT – PT bậc hai", "nd": "Giải bài toán bằng cách lập hệ phương trình", "muc": "TH", "diem": 1.0, "kt": ["T-23"],
         "buoc": [{"d": 1.0, "t": r"Gọi giá vé người lớn là $x$, trẻ em là $y$ (nghìn đồng, $x,y>0$); lập hệ $\begin{cases}3x+2y=590\\2x+y=370\end{cases}$; giải được $x=150$, $y=70$ (TMĐK); kết luận."}]},
        {"c": "III.2", "cd": "Hệ PT – PT bậc hai", "nd": "Giải bài toán bằng cách lập phương trình", "muc": "TH", "diem": 1.0, "kt": ["T-28"],
         "buoc": [{"d": 1.0, "t": r"Gọi số học sinh nam là $x$ ($x<15$, $x\in\mathbb{N}^*$), số nữ là $15-x$; lập phương trình $\dfrac{54}{x}-\dfrac{30}{15-x}=1$; giải được $x=9$ (TMĐK), $x=90$ (loại); kết luận $9$ nam, $6$ nữ."}]},
        {"c": "III.3", "cd": "Hệ PT – PT bậc hai", "nd": "Hệ thức Viète: tìm m để phương trình có nghiệm thỏa mãn điều kiện", "muc": "TH", "diem": 0.5, "kt": ["T-37"],
         "buoc": [{"d": 0.5, "t": r"$\Delta=(m-1)^2$, hai nghiệm phân biệt khi $m\ne1$; Viète $x_1+x_2=m+5$, $x_1x_2=3m+6$; hai nghiệm dương nên $m>-2$; Pythagore $(x_1+x_2)^2-2x_1x_2=25$ cho $m=-6$ (loại), $m=2$ (TMĐK); kết luận."}]},
        {"c": "IV.1a", "cd": "Hình học trực quan", "nd": "Tính thể tích hình trụ trong bài toán thực tế", "muc": "NB", "diem": 0.5, "kt": ["T-41"],
         "buoc": [{"d": 0.5, "t": r"Bán kính đáy $3$ cm; thể tích nước $V=\pi\cdot3^2\cdot10=90\pi$ (cm$^3$)."}]},
        {"c": "IV.1b", "cd": "Hình học trực quan", "nd": "Vận dụng vào bài toán thực tế để tính các yếu tố khác", "muc": "TH", "diem": 0.5, "kt": ["T-44"],
         "buoc": [{"d": 0.25, "t": r"Bán kính bi $1$ cm, $V_{bi}=\dfrac43\pi$ (cm$^3$); phần cốc không chứa nước cao $2$ cm, $V=\pi\cdot3^2\cdot2=18\pi$ (cm$^3$)."},
                  {"d": 0.25, "t": r"$18\pi:\dfrac43\pi=13{,}5$, nên thả tối đa $13$ viên bi."}]},
        {"c": "IV.2a", "cd": "Đường tròn, tứ giác nội tiếp", "nd": "Chứng minh 4 điểm thuộc đường tròn", "muc": "TH", "diem": 1.0, "kt": ["T-49"],
         "buoc": [{"d": 0.25, "t": r"Vẽ hình đúng đến câu a)."},
                  {"d": 0.75, "t": r"$\widehat{OBA}=\widehat{OCA}=90^\circ$ (tính chất tiếp tuyến) nên $B, C$ cùng thuộc đường tròn đường kính $OA$; kết luận $A, B, O, C$ cùng thuộc đường tròn đường kính $OA$."}]},
        {"c": "IV.2b", "cd": "Đường tròn, tứ giác nội tiếp", "nd": "Tính chất hai tiếp tuyến cắt nhau, góc nội tiếp: chứng minh song song và đẳng thức", "muc": "VD", "diem": 1.5, "kt": ["T-57", "T-52"],
         "buoc": [{"d": 0.5, "t": r"$AB=AC$, $OB=OC$ nên $OA$ là đường trung trực của $BC$, suy ra $OH\perp BC$."},
                  {"d": 0.25, "t": r"$\widehat{BCD}=90^\circ$ (góc nội tiếp chắn nửa đường tròn) nên $CD\perp BC$; suy ra $OH\parallel CD$."},
                  {"d": 0.75, "t": r"$\widehat{ODC}=\widehat{BOA}=\widehat{COA}$; $\triangle KDC\backsim\triangle COA$ (g.g) nên $\dfrac{CK}{AC}=\dfrac{KD}{OC}$, hay $CK\cdot OC=AC\cdot KD$."}]},
        {"c": "IV.2c", "cd": "Đường tròn, tứ giác nội tiếp", "nd": "Vận dụng góc nội tiếp và kiến thức tổng hợp chứng minh vuông góc", "muc": "VDC", "diem": 0.5, "kt": ["T-56"],
         "buoc": [{"d": 0.5, "t": r"$\triangle DKI\backsim\triangle DBA$ (g.g) cho $\dfrac{2IK}{AC}=\dfrac{KD}{OC}$; kết hợp câu b) được $2IK=CK$, $I$ là trung điểm $CK$; $H$ là trung điểm $BC$ nên $HI\parallel BK$; mà $BK\perp AB$ nên $HI\perp AB$."}]},
        {"c": "V", "cd": "Hệ PT – PT bậc hai", "nd": "Bài toán cực trị: tìm giá trị nhỏ nhất", "muc": "VDC", "diem": 0.5, "kt": ["T-64"],
         "buoc": [{"d": 0.5, "t": r"$y=3x$, $3x^2z=18$ nên $z=\dfrac{6}{x^2}$; diện tích giấy $S=\dfrac{48}{x}+3x^2$ (dm$^2$); đánh giá bằng Cô-si được $S\ge36$, dấu bằng khi $x=2$; kích thước $2$ dm, $6$ dm, $\dfrac32$ dm. (Đáp án gốc dừng ở $S\ge\dfrac{48}{x}+12x-12$, vế phải còn chứa $x$; cần thêm $\dfrac{48}{x}+12x\ge48$.)"}]},
    ],
}


# ---------------------------------------------------------------------------
# HƯỚNG DẪN CHẤM MỀM (29/12): cách giải khác được chấp nhận, điểm thành phần,
# lỗi hay gặp, khi nào gắn cờ cho thầy cô xem lại.
#   cach: các cách giải khác đáp án (đã kiểm chứng bằng máy: sympy + toạ độ).
#   tp:   (chỉ số bước, điểm, mốc) — chia nhỏ bước nhiều điểm thành mốc 0,25;
#         học sinh đi đường khác thì quy về mốc tương đương.
#   sai:  lỗi hay gặp → hệ quả.
#   co:   tình huống Gemini phải gắn cờ "nghi" để thầy cô xem lại.
# Các chỗ ghi [HỎI THẦY] là mặc định tạm, chờ Thầy chốt.
# ---------------------------------------------------------------------------
CHAM = {
    "I.1": {
        "cach": [r"Chỉ ra nhóm có tần số lớn nhất bằng lời hoặc bằng bảng tần số; ghi nhóm dạng $[45;50)$ hay “từ 45 đến dưới 50 km/h” đều được.",
                 r"Tần số tương đối viết dạng phần trăm $31{,}8\%$ hoặc số thập phân $\approx 0{,}318$; viết $\dfrac{14}{44}=\dfrac{7}{22}\approx 31{,}8\%$ đều đúng."],
        "tp": [[1, 0.25, r"Lập đúng tỉ số $\dfrac{14}{44}$ (hoặc $\dfrac{7}{22}$) cho nhóm $[45;50)$."],
               [1, 0.25, r"Làm tròn đúng $\approx 31{,}8\%$ (hoặc $\approx 0{,}318$)."]],
        "sai": [r"Chọn sai nhóm (vd $[55;60)$) → bước 0 được 0, bước 1 tính cho nhóm sai được 0.",
                r"Chỉ ghi $\dfrac{14}{44}$ hoặc $\dfrac{7}{22}$ mà không làm tròn → bước 1 được 0,25.",
                r"Làm tròn sai ($31{,}9\%$, $32\%$, $31\%$) → bước 1 được 0,25."],
        "co": [r"Học sinh ghi kết quả $0{,}3$ (làm tròn số thập phân đến hàng phần mười) — [HỎI THẦY] mặc định vẫn cho đủ 0,5 nhưng gắn cờ."],
    },
    "I.2": {
        "cach": [r"Không liệt kê không gian mẫu mà nêu “có 8 kết quả có thể, đồng khả năng” vẫn được.",
                 r"Kết quả $P(A)=\dfrac{2}{8}$, $\dfrac14$, $0{,}25$ hay $25\%$ đều đúng."],
        "tp": [[0, 0.25, r"Nêu đúng số kết quả có thể ($8$) và số kết quả thuận lợi ($2$: số $4$, số $8$)."],
               [0, 0.25, r"Tính đúng $P(A)=\dfrac14$."]],
        "sai": [r"Chỉ ghi $P(A)=\dfrac14$ không có lời giải nào → 0,25.",
                r"Coi số chia hết cho 4 là $\{4\}$ hoặc $\{4;8;12\}$ → 0."],
        "co": [],
    },
    "II.1": {
        "cach": [r"Thay $\sqrt{16}=4$ rồi tính $\dfrac{4+2}{4-3}=6$ là đủ."],
        "tp": [],
        "sai": [r"Thay $x=16$ thẳng vào chỗ $\sqrt{x}$ (tính $\dfrac{16+2}{16-3}$) → 0."],
        "co": [r"Không ghi “$x=16$ thỏa mãn điều kiện” — [HỎI THẦY] mặc định KHÔNG trừ ở ý 0,25đ này, gắn cờ."],
    },
    "II.2": {
        "cach": [r"Đổi dấu trước: $\dfrac{\sqrt{x}-7}{1-x}=\dfrac{7-\sqrt{x}}{(\sqrt{x}-1)(\sqrt{x}+1)}$; quy đồng mẫu $(\sqrt{x}-1)(\sqrt{x}+1)$: tử $(\sqrt{x}+5)(\sqrt{x}-1)+7-\sqrt{x}=x+3\sqrt{x}+2=(\sqrt{x}+1)(\sqrt{x}+2)$; $B=\dfrac{\sqrt{x}+2}{\sqrt{x}-1}$.",
                 r"Phân tích tử $x+3\sqrt{x}+2$ bằng cách tách $x+\sqrt{x}+2\sqrt{x}+2$ hoặc giải phương trình bậc hai theo $\sqrt{x}$ đều được."],
        "tp": [[0, 0.25, r"Quy đồng đúng mẫu chung (kể cả đổi dấu đúng $1-x$)."],
               [0, 0.25, r"Thu gọn tử đúng: $x+3\sqrt{x}+2$ (hoặc $-x-3\sqrt{x}-2$ với mẫu $1-x$)."],
               [0, 0.25, r"Phân tích tử thành nhân tử, rút gọn ra $\dfrac{\sqrt{x}+2}{\sqrt{x}-1}$."]],
        "sai": [r"Sai dấu khi đổi $1-x$ thành $x-1$ → chỉ được mốc quy đồng (0,25) nếu mẫu đúng.",
                r"Dừng ở $\dfrac{x+3\sqrt{x}+2}{x-1}$ chưa rút gọn → 0,5.",
                r"Để kết quả $\dfrac{-(\sqrt{x}+2)}{1-\sqrt{x}}$ (chưa đổi dấu về $\dfrac{\sqrt{x}+2}{\sqrt{x}-1}$) → 0,25 (GV chấm bài thật cho 0,25)."],
        "co": [],
    },
    "II.3": {
        "cach": [r"Viết $\dfrac{A}{B}=1+\dfrac{2}{\sqrt{x}-3}$, từ $\dfrac{A}{B}<\dfrac12$ suy ra $\dfrac{2}{\sqrt{x}-3}<-\dfrac12<0$ nên $\sqrt{x}-3<0$; xét tiếp được mọi $0\le x<9$ thỏa mãn.",
                 r"Xét hai trường hợp dấu của $\sqrt{x}-3$ rồi mới nhân chéo: $\sqrt{x}>3$ dẫn tới $\sqrt{x}<-1$ (vô lí); $\sqrt{x}<3$ dẫn tới $\sqrt{x}>-1$ (luôn đúng) nên $0\le x<9$.",
                 r"Chuyển vế quy đồng $\dfrac{\sqrt{x}+1}{2(\sqrt{x}-3)}<0$ như đáp án, lí luận tử dương nên mẫu âm."],
        "tp": [[0, 0.25, r"Tính đúng $\dfrac{A}{B}=\dfrac{\sqrt{x}-1}{\sqrt{x}-3}$ và biến đổi đúng về $\sqrt{x}<3$ (hay $x<9$) có lí luận về dấu."],
               [0, 0.25, r"Kết hợp điều kiện ($x\ge0$, $x\ne1$, $x\ne9$), kết luận $x=8$."]],
        "sai": [r"Nhân chéo bỏ mẫu khi chưa biết dấu ($2(\sqrt{x}-1)<\sqrt{x}-3$) → 0 cho cả ý (lập luận sai).",
                r"Thử vài giá trị rồi kết luận $x=8$, không chứng minh là lớn nhất → 0.",
                r"Ra $x<9$ nhưng kết luận sai (vd $x=9$ hay $x=10$) → 0,25."],
        "co": [],
    },
    "III.1": {
        "cach": [r"Đặt ẩn ngược lại (ẩn $x$ là giá vé trẻ em) hoặc dùng tên ẩn khác đều được.",
                 r"Dùng một ẩn: từ gia đình Lan, giá vé trẻ em $=370-2x$; thay vào $3x+2(370-2x)=590$ được $x=150$.",
                 r"Lập luận số học không lập hệ: gấp đôi gia đình Lan là $4$ người lớn, $2$ trẻ em hết $740$ nghìn; so với gia đình Mai, $1$ người lớn giá $740-590=150$ nghìn; trẻ em $370-300=70$ nghìn. Đề không bắt lập hệ nên lập luận rõ ràng vẫn đủ điểm."],
        "tp": [[0, 0.25, r"Chọn ẩn, đơn vị, điều kiện ($x, y>0$)."],
               [0, 0.25, r"Lập đúng cả hai phương trình (hoặc lập luận số học tương đương)."],
               [0, 0.25, r"Giải đúng $x=150$, $y=70$."],
               [0, 0.25, r"Đối chiếu điều kiện và kết luận có đơn vị (nghìn đồng)."]],
        "sai": [r"Lập sai một phương trình → chỉ được mốc chọn ẩn (0,25).",
                r"Giải hệ sai một số → được 0,5 (chọn ẩn + lập hệ)."],
        "co": [],
    },
    "III.2": {
        "cach": [r"Gọi số học sinh nữ là $y$: $\dfrac{54}{15-y}-\dfrac{30}{y}=1$, đưa về $y^2+69y-450=0$, $y=6$ (nhận), $y=-75$ (loại).",
                 r"Lập hệ hai ẩn: $x+y=15$ và $\dfrac{54}{x}-\dfrac{30}{y}=1$.",
                 r"Gọi số cây mỗi bạn nữ trồng là $t$ (cây, $t\in\mathbb{N}^*$), mỗi bạn nam trồng $t+1$: $\dfrac{54}{t+1}+\dfrac{30}{t}=15$, đưa về $5t^2-23t-10=0$, $t=5$; suy ra $6$ nữ, $9$ nam.",
                 r"Lập luận số nguyên: số nam là ước của $54$, số nữ là ước của $30$, tổng bằng $15$ và hiệu số cây bằng $1$; xét hết các trường hợp chỉ có $9$ nam, $6$ nữ. Xét đủ, chặt chẽ thì cho đủ điểm."],
        "tp": [[0, 0.25, r"Chọn ẩn, đơn vị, điều kiện ($x\in\mathbb{N}^*$, $x<15$ hoặc tương đương)."],
               [0, 0.25, r"Biểu diễn số cây mỗi bạn và lập đúng phương trình (hệ)."],
               [0, 0.25, r"Giải đúng phương trình."],
               [0, 0.25, r"Loại nghiệm không thỏa mãn, kết luận $9$ nam, $6$ nữ."]],
        "sai": [r"Lập phương trình ngược ($\dfrac{30}{15-x}-\dfrac{54}{x}=1$) → chỉ được 0,25.",
                r"Không loại nghiệm $x=90$ (hoặc $y=-75$, $t=-\dfrac25$) → trừ 0,25.",
                r"Đoán $9$ nam $6$ nữ rồi thử lại, không lập luận vì sao duy nhất → 0,25."],
        "co": [r"Học sinh dùng cách thử chọn/xét ước — kiểm tra đã xét đủ trường hợp chưa, gắn cờ."],
    },
    "III.3": {
        "cach": [r"Tìm thẳng hai nghiệm: $\Delta=(m-1)^2$ nên $x=3$ hoặc $x=m+2$ (hoặc nhẩm: $9-3(m+5)+3m+6=0$ nên $x=3$ là nghiệm). Điều kiện: $m+2>0$, $m+2\ne3$; Pythagore $9+(m+2)^2=25$ nên $m+2=4$, $m=2$.",
                 r"Dùng Viète, ra $m=2$ hoặc $m=-6$, rồi thay lại thấy $m=-6$ cho nghiệm âm nên loại: thay cho điều kiện hai nghiệm dương, vẫn đủ điểm."],
        "tp": [[0, 0.25, r"Điều kiện hai nghiệm phân biệt ($m\ne1$) và hai nghiệm dương ($m>-2$), hoặc tìm đúng hai nghiệm $3$, $m+2$."],
               [0, 0.25, r"Dùng Pythagore $x_1^2+x_2^2=25$ giải ra $m$, loại giá trị không thỏa mãn, kết luận $m=2$."]],
        "sai": [r"Viết $x_1^2+x_2^2=5$ (quên bình phương cạnh huyền) → 0,25 nếu phần điều kiện đúng, nếu không thì 0.",
                r"Ra $m=2$, $m=-6$ mà không loại $m=-6$ → 0,25.",
                r"Thiếu điều kiện $\Delta>0$ nhưng phần còn lại đúng → 0,25."],
        "co": [],
    },
    "IV.1a": {
        "cach": [r"Kết quả $90\pi$ cm$^3$ hoặc giá trị gần đúng ($\approx 282{,}6$ cm$^3$ với $\pi\approx3{,}14$; $\approx 282{,}7$ cm$^3$) đều đúng."],
        "tp": [[0, 0.25, r"Tìm đúng bán kính đáy $3$ cm, viết đúng công thức $V=\pi r^2h$ với $h=10$."],
               [0, 0.25, r"Tính đúng $90\pi$ cm$^3$."]],
        "sai": [r"Dùng chiều cao cốc $12$ cm → 0,25 (chỉ mốc bán kính, công thức).",
                r"Dùng đường kính làm bán kính ($360\pi$) → 0."],
        "co": [r"Thiếu đơn vị — [HỎI THẦY] mặc định trừ 0,25 theo quy định chung, gắn cờ."],
    },
    "IV.1b": {
        "cach": [r"Mỗi viên bi làm nước dâng thêm $\dfrac{\frac43\pi}{9\pi}=\dfrac{4}{27}$ cm; mực nước còn được dâng tối đa $2$ cm nên số bi $n\le 2:\dfrac{4}{27}=13{,}5$, tối đa $13$ viên.",
                 r"Lập bất phương trình theo tổng thể tích: $90\pi+n\cdot\dfrac43\pi\le\pi\cdot3^2\cdot12=108\pi$ nên $n\le13{,}5$.",
                 r"Đổi hết sang mm ($V_{bi}=\dfrac43\pi\cdot10^3$ mm$^3$) rồi tính đều đúng nếu đổi đơn vị đúng."],
        "tp": [],
        "sai": [r"Lấy bán kính bi $2$ cm (nhầm $20$ mm là bán kính) hoặc đổi đơn vị sai → bước 0 được 0, bước 1 được 0.",
                r"Làm tròn $13{,}5$ thành $14$ viên, hoặc kết luận $13{,}5$ viên → bước 1 được 0."],
        "co": [],
    },
    "IV.2a": {
        "cach": [r"Gọi $M$ là trung điểm $OA$; trong tam giác vuông $OBA$, $OCA$ có $MB=MC=\dfrac{OA}{2}$ (trung tuyến ứng với cạnh huyền) nên $MA=MB=MO=MC$.",
                 r"Tứ giác $ABOC$ có $\widehat{ABO}+\widehat{ACO}=180^\circ$ nên nội tiếp."],
        "tp": [[1, 0.25, r"Nêu $\widehat{OBA}=90^\circ$ có lí do (tính chất tiếp tuyến)."],
               [1, 0.25, r"Nêu $\widehat{OCA}=90^\circ$ có lí do."],
               [1, 0.25, r"Kết luận $A, B, O, C$ cùng thuộc đường tròn (đường kính $OA$)."]],
        "sai": [r"Không nêu lí do góc vuông (tính chất tiếp tuyến) → trừ 0,25.",
                r"Hình vẽ thiếu tiếp tuyến hoặc $A$ nằm trong đường tròn → bước vẽ hình 0."],
        "co": [r"Dùng dấu hiệu “tổng hai góc đối bằng $180^\circ$” (SGK KNTT không có dấu hiệu này) — [HỎI THẦY] mặc định vẫn cho đủ điểm, gắn cờ.",
               r"Ảnh hình vẽ mờ, không chắc học sinh có vẽ hình — gắn cờ."],
    },
    "IV.2b": {
        "cach": [r"Bước 0: tam giác $ABC$ cân tại $A$ ($AB=AC$), $AO$ là tia phân giác góc $BAC$ (tính chất hai tiếp tuyến cắt nhau) nên đồng thời là đường cao: $AO\perp BC$ tại $H$; $H$ là trung điểm $BC$.",
                 r"Bước 1: $O$ là trung điểm $BD$, $H$ là trung điểm $BC$ nên $OH$ là đường trung bình của tam giác $BCD$, suy ra $OH\parallel CD$ (thay cho lập luận góc $\widehat{BCD}=90^\circ$).",
                 r"Bước 2, lấy góc bằng nhau cách khác: $\widehat{BDC}=\dfrac12\widehat{BOC}=\widehat{BOA}=\widehat{COA}$ (góc nội tiếp bằng nửa góc ở tâm cùng chắn cung $BC$), không cần dùng $OH\parallel CD$.",
                 r"Bước 2 bằng lượng giác: $\tan\widehat{KDC}=\dfrac{CK}{KD}$, $\tan\widehat{COA}=\dfrac{AC}{OC}$, hai góc bằng nhau nên $\dfrac{CK}{KD}=\dfrac{AC}{OC}$.",
                 r"Bước 2 qua góc phụ: $\widehat{KCD}=\widehat{OAC}$ (cùng phụ hai góc bằng nhau) rồi suy ra hai tam giác vuông đồng dạng."],
        "tp": [[0, 0.25, r"Nêu đúng $AB=AC$ (tính chất hai tiếp tuyến cắt nhau) và $OB=OC$, hoặc $AO$ là phân giác góc $BAC$, có lí do."],
               [0, 0.25, r"Kết luận $OA$ là trung trực của $BC$ (hoặc đường cao tam giác cân) nên $OH\perp BC$."],
               [2, 0.25, r"Chỉ ra một cặp góc nhọn bằng nhau có lí do ($\widehat{KDC}=\widehat{COA}$ hoặc tương đương)."],
               [2, 0.25, r"Kết luận $\triangle KDC\backsim\triangle COA$ (hoặc lập luận lượng giác tương đương)."],
               [2, 0.25, r"Suy ra đúng tỉ số và đẳng thức $CK\cdot OC=AC\cdot KD$."]],
        "sai": [r"Chỉ khẳng định $OA\perp BC$ không có lí do → bước 0 được 0.",
                r"Viết sai thứ tự đỉnh tương ứng nhưng tỉ số lập ra vẫn đúng → không trừ; tỉ số sai → mốc cuối 0."],
        "co": [],
    },
    "IV.2c": {
        "cach": [r"Gọi $E$ là giao điểm của $DC$ và $AB$. Tam giác $BCE$ vuông tại $C$, $AB=AC$ nên $A$ là trung điểm $BE$. Vì $CK\parallel BE$ (cùng vuông góc $BD$), theo định lí Thales trong tam giác $DBE$, đường $DA$ (trung tuyến) đi qua trung điểm của $CK$, tức $I$ là trung điểm $CK$.",
                 r"Mọi cách khác chứng minh được $I$ là trung điểm $CK$ (tỉ số Thales $\dfrac{IK}{AB}=\dfrac{DK}{DB}$ kết hợp câu b)), rồi dùng đường trung bình tam giác $BCK$ đều được."],
        "tp": [[0, 0.25, r"Chứng minh $I$ là trung điểm $CK$ (được dùng kết quả câu b) dù câu b) chưa làm được)."],
               [0, 0.25, r"Suy ra $HI\parallel BK$ (đường trung bình) và $HI\perp AB$ vì $BD\perp AB$."]],
        "sai": [r"Chỉ khẳng định $I$ là trung điểm $CK$ nhìn từ hình vẽ, không chứng minh → 0."],
        "co": [],
    },
    "V": {
        "cach": [r"Cô-si ba số: $S=3x^2+\dfrac{24}{x}+\dfrac{24}{x}\ge3\sqrt[3]{3x^2\cdot\dfrac{24}{x}\cdot\dfrac{24}{x}}=36$, dấu bằng khi $3x^2=\dfrac{24}{x}$, $x=2$.",
                 r"Cách của đáp án đủ bước: $3x^2+12\ge12x$ nên $S\ge\dfrac{48}{x}+12x-12\ge2\sqrt{576}-12=36$, dấu bằng khi $x=2$.",
                 r"Xét hiệu: $S-36=\dfrac{3(x-2)^2(x+4)}{x}\ge0$ với $x>0$.",
                 r"Học sinh dùng đạo hàm $S'=6x-\dfrac{48}{x^2}=0$ tại $x=2$ kèm lập luận cực tiểu: đúng toán học."],
        "tp": [[0, 0.25, r"Đổi $18$ lít $=18$ dm$^3$, biểu diễn $y=3x$, $z=\dfrac{6}{x^2}$, lập đúng $S=3x^2+\dfrac{48}{x}$ (không nắp)."],
               [0, 0.25, r"Chứng minh được $S\ge36$, chỉ ra dấu bằng, kết luận $2$ dm, $6$ dm, $1{,}5$ dm."]],
        "sai": [r"Tính cả nắp ($S$ có $2xy$) → 0 cho cả ý.",
                r"Chỉ thử vài giá trị $x$ rồi kết luận → tối đa 0,25 (nếu lập đúng $S$).",
                r"Đánh giá $S\ge\dfrac{48}{x}+12x-12$ rồi kết luận ngay (vế phải còn $x$, như đáp án gốc) → 0,25."],
        "co": [r"Dùng đạo hàm (ngoài chương trình lớp 9) — [HỎI THẦY] mặc định vẫn cho đủ điểm, gắn cờ."],
    },
}

# Nguyên tắc chung, đưa vào lời dặn Gemini.
NGUYEN_TAC = [
    # 30/12 Thầy chốt: chấm CHẶT như giáo viên (đối chiếu 4 bài baithi/ đã chấm bút đỏ).
    r"Chấm CHẶT như giáo viên chấm thi vào 10: chỉ cho điểm một mốc khi học sinh làm ĐỦ và ĐÚNG mốc đó; không cho điểm khuyến khích, không “châm chước” vì ý tưởng đúng mà làm chưa tới.",
    r"Cách giải khác đáp án nhưng đúng và đủ lập luận thì vẫn cho đủ điểm (danh sách “cách khác” chỉ là ví dụ); quy về các mốc điểm thành phần tương đương.",
    r"Kết quả cuối phải được rút gọn xong về dạng gọn như đáp án: còn dấu trừ ở mẫu (vd $-\frac{\sqrt{x}+2}{1-\sqrt{x}}$ thay vì $\frac{\sqrt{x}+2}{\sqrt{x}-1}$), chưa rút gọn nhân tử chung, phân số kết quả chưa tối giản: KHÔNG cho điểm mốc rút gọn/kết quả cuối.",
    r"Mỗi bước phải có căn cứ (định lí, tính chất, giả thiết). Bài hình: khẳng định không nêu lí do, hoặc dùng điều nhìn thấy trên hình mà không chứng minh, thì mốc đó không được điểm.",
    r"Trình bày thừa: phần đúng vẫn được tính, nhưng nếu trong phần thừa có chỗ viết sai (sai tên góc/đỉnh, sai quan hệ, lập luận ngược) thì mốc chứa chỗ sai đó KHÔNG đạt.",
    r"Viết nhầm kí hiệu (tên điểm, tên góc, thứ tự đỉnh tam giác đồng dạng) làm sai nội dung lập luận: mốc đó KHÔNG đạt.",
    r"Sai ở một chỗ thì những phần suy ra từ chỗ sai đó không được điểm; những phần đúng làm trước đó vẫn được điểm. Được dùng kết quả câu trước để làm câu sau.",
    r"Chỉ có đáp số đúng mà không có lập luận hoặc chỉ đoán, thử: không cho điểm phần lập luận.",
    r"Thiếu điều kiện của ẩn, thiếu đối chiếu điều kiện, thiếu kết luận hoặc đơn vị ở bài lời văn: mốc tương ứng (mốc kết luận/kết quả) KHÔNG đạt (trừ khi mục “cần gắn cờ” của ý nói khác).",
    r"Bài hình: không vẽ hình thì không chấm IV.2; vẽ hình sai thì bước “Vẽ hình” được 0.",
    r"Không trừ điểm vì: tên ẩn khác, thứ tự trình bày khác, viết tắt quen dùng (TMĐK, đpcm, cmt).",
    r"Chỉ chấm những gì đọc được trên ảnh; chữ không đọc được thì coi như không có, không tự đoán. Phân vân giữa hai mức điểm thì chọn mức THẤP hơn và gắn cờ.",
    r"Gắn cờ “nghi”: true (kèm lí do ngắn) khi: học sinh dùng cách lạ chưa chắc đúng, chữ khó đọc ảnh hưởng tới điểm, rơi vào tình huống trong mục “cần gắn cờ”, hoặc phân vân giữa hai mức điểm.",
]

for _y in DE["y"]:
    _y.update(CHAM[_y["c"]])
    for _b, _d, _t in _y["tp"]:
        assert 0 <= _b < len(_y["buoc"]), (_y["c"], _b)
    for _i, _bb in enumerate(_y["buoc"]):
        _s = sum(_d for _b, _d, _t in _y["tp"] if _b == _i)
        assert _s == 0 or abs(_s - _bb["d"]) < 1e-9, (_y["c"], _i, _s, _bb["d"])
DE["nguyen_tac"] = NGUYEN_TAC


def main() -> None:
    tong = sum(y["diem"] for y in DE["y"])
    for y in DE["y"]:
        s = sum(b["d"] for b in y["buoc"])
        assert abs(s - y["diem"]) < 1e-9, (y["c"], s, y["diem"])
    assert abs(tong - 10) < 1e-9, tong
    muc = {}
    for y in DE["y"]:
        muc[y["muc"]] = muc.get(y["muc"], 0) + y["diem"]
    js = json.dumps(DE, ensure_ascii=False)
    OUT.write_text(js)
    APP.joinpath("public/data/de-lan-1.json").write_text(js)
    APP.joinpath("lib/de-lan-1.js").write_text("// Sinh từ scripts/cong_thi_thu_lan1_data.py — đừng sửa tay\nexport default " + js + ";\n")
    print(f"{len(DE['y'])} ý, tổng {tong}; theo mức {muc} → {OUT} + {APP}")


if __name__ == "__main__":
    main()
