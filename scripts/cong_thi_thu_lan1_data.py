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


def main() -> None:
    tong = sum(y["diem"] for y in DE["y"])
    for y in DE["y"]:
        s = sum(b["d"] for b in y["buoc"])
        assert abs(s - y["diem"]) < 1e-9, (y["c"], s, y["diem"])
    assert abs(tong - 10) < 1e-9, tong
    muc = {}
    for y in DE["y"]:
        muc[y["muc"]] = muc.get(y["muc"], 0) + y["diem"]
    OUT.write_text(json.dumps(DE, ensure_ascii=False))
    print(f"{len(DE['y'])} ý, tổng {tong}; theo mức {muc} → {OUT}")


if __name__ == "__main__":
    main()
