"""MathTech Signature Asymmetric Bento-Sketchnote data for Toán 9 (v3).

Every chapter uses a distinct 12-column Bento layout rhythm and dense, high-value content
(formulas, step flows, worked examples, quick tables, sticky tips, trap comparisons).
"""

from __future__ import annotations

from typing import Any

BOOK_LOP_9: dict[str, Any] = {
    "grade_num": 9,
    "title": "TỔNG HỢP KIẾN THỨC",
    "grade_title": "TOÁN LỚP 9 — TRỌN BỘ CẢ NĂM",
    "badge": "TOÁN 9 | GDPT 2018",
    "kicker": "SỔ TAY SKETCHNOTE MATHTECH — DỄ NHỚ • CHẮC ĐIỂM 9+",
    "description": (
        "Hệ thống hoá toàn bộ công thức, định lí, sơ đồ bước giải, ví dụ mẫu và các bẫy hay mất điểm "
        "của Đại số, Hình học và Thống kê – Xác suất lớp 9 (ôn thi vào lớp 10)."
    ),
    "pages": [
        # =====================================================================
        # TRANG 2 — CHƯƠNG I (Bố cục: 7+5 | 4+4+4 | 7+5 | 12)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG I",
            "subtitle": "Hệ hai phương trình bậc nhất hai ẩn",
            "toc_desc": "PT bậc nhất 2 ẩn, PP thế, PP cộng đại số, ẩn phụ & lập hệ PT",
            "quote": "Giải đúng hệ phương trình — nắm chắc điểm mở đầu đề thi!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 7,
                            "theme": "teal",
                            "head_pill": "NỀN TẢNG",
                            "title": "Phương trình & Hệ hai PT bậc nhất hai ẩn",
                            "svg": "system_lines",
                            "svg_pos": "right",
                            "formula": r"$ax+by=c \quad ; \quad \begin{cases} ax + by = c \\ a'x + b'y = c' \end{cases}$",
                            "bullets": [
                                r"PT bậc nhất 2 ẩn ($a\neq 0$ hoặc $b\neq 0$) luôn có <strong>vô số nghiệm</strong>, tập nghiệm là 1 đường thẳng trên $Oxy$.",
                                r"Nghiệm của hệ là <mark class='hl'>nghiệm chung</mark> $(x_0; y_0)$ = toạ độ giao điểm của $(d_1)$ và $(d_2)$.",
                            ],
                            "example": r"$2x-y=1$ có nghiệm $(1;1), (2;3)$. Nghiệm chung với $x+y=5$ là $(2;3)$.",
                            "tags": ["giao điểm", "nghiệm (x; y)"],
                        },
                        {
                            "num": 2,
                            "cols": 5,
                            "theme": "blue",
                            "head_pill": "SO NHANH",
                            "title": r"Xét số nghiệm ($a',b',c'\neq 0$)",
                            "table": {
                                "headers": ["Tỉ số hệ số", "Số nghiệm", "Hình học"],
                                "rows": [
                                    [r"$\tfrac{a}{a'} \neq \tfrac{b}{b'}$", "<strong>1 nghiệm</strong>", "Cắt nhau"],
                                    [r"$\tfrac{a}{a'} = \tfrac{b}{b'} \neq \tfrac{c}{c'}$", "Vô nghiệm", "Song song"],
                                    [r"$\tfrac{a}{a'} = \tfrac{b}{b'} = \tfrac{c}{c'}$", "Vô số", "Trùng nhau"],
                                ],
                            },
                            "sticky": ("MẸO", r"Nhân chéo $ab' \neq a'b \Rightarrow$ có <strong>nghiệm duy nhất</strong>!"),
                        },
                    ],
                },
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "purple",
                            "title": "Phương pháp thế",
                            "bullets": [
                                r"<strong>B1:</strong> Chọn PT có hệ số $\pm 1$, rút $x$ theo $y$ (hoặc ngược lại).",
                                r"<strong>B2:</strong> Thế vào PT kia $\to$ giải PT 1 ẩn.",
                                r"<strong>B3:</strong> Thay ngược tìm ẩn còn lại.",
                            ],
                            "example": r"$\begin{cases} x-y=1 \\ 2x+y=5 \end{cases} \Rightarrow x=y+1 \Rightarrow 3y+2=5 \Rightarrow (2;1)$.",
                            "tags": ["ưu tiên hệ số 1"],
                        },
                        {
                            "num": 4,
                            "cols": 4,
                            "theme": "brand",
                            "title": "PP cộng đại số",
                            "bullets": [
                                r"<strong>B1:</strong> Nhân 2 vế để hệ số 1 ẩn bằng hoặc đối nhau.",
                                r"<strong>B2:</strong> <strong>Đối</strong> thì cộng; <strong>bằng</strong> thì trừ vế theo vế.",
                                r"<strong>B3:</strong> Tìm ẩn 1 $\to$ thay ngược tìm ẩn 2.",
                            ],
                            "example": r"$\begin{cases} x+y=5 \\ x-y=1 \end{cases} \xrightarrow{+} 2x=6 \Rightarrow (3;2)$.",
                            "tags": ["nhanh & gọn"],
                        },
                        {
                            "num": 5,
                            "cols": 4,
                            "theme": "amber",
                            "title": "Hệ đặt ẩn phụ",
                            "formula": r"$u = \dfrac{1}{x}, \ v = \dfrac{1}{y} \ (x,y \neq 0)$",
                            "bullets": [
                                r"Gặp biểu thức lặp ($\frac{1}{x-1}, \sqrt{x}, |y|$) $\to$ đặt $u, v$.",
                                r"Giải xong nhớ <mark class='hl'>trả ẩn cũ</mark> &amp; đối chiếu ĐKXĐ!",
                            ],
                            "example": r"$\begin{cases} \frac{1}{x}+\frac{1}{y}=3 \\ \frac{2}{x}-\frac{1}{y}=3 \end{cases} \Rightarrow (u;v)=(2;1) \Rightarrow (\frac{1}{2};1)$.",
                        },
                    ],
                },
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 7,
                            "theme": "emerald",
                            "head_pill": "HAY THI VÀO 10",
                            "title": "Giải bài toán bằng cách lập hệ phương trình",
                            "steps": [
                                ("B1. Chọn 2 ẩn", r"Ghi rõ <strong>đơn vị</strong> &amp; ĐK ($>0$, nguyên…)."),
                                ("B2. Lập hệ PT", r"Biểu diễn đại lượng theo ẩn $\to$ 2 PT."),
                                ("B3. Đối chiếu", r"Giải hệ, lọc ĐK, kết luận <em>Vậy…</em>"),
                            ],
                            "bullets": [
                                r"<strong>Chuyển động:</strong> $s = v\cdot t$; dòng nước $v_{\text{xuôi}} = v + v_n$, $v_{\text{ngược}} = v - v_n$.",
                                r"<strong>Làm chung–riêng:</strong> $\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{t}$ (năng suất mỗi giờ/ngày).",
                                r"<strong>Phần trăm:</strong> Tăng $a\%$ nhân $(1 + \frac{a}{100})$; giảm $b\%$ nhân $(1 - \frac{b}{100})$.",
                            ],
                            "tags": ["chuyển động", "năng suất", "phần trăm"],
                        },
                        {
                            "num": 7,
                            "cols": 5,
                            "theme": "trap",
                            "head_pill": "TRÁNH MẤT ĐIỂM",
                            "title": "Bẫy kinh điển & Mẹo kiểm tra",
                            "svg": "warning",
                            "trap_pair": (
                                r"Trừ 2 PT quên đổi dấu vế phải; quên đổi phút $\to$ giờ",
                                r"Đổi dấu <strong>toàn bộ</strong>; bấm Mode 9-1-2 soi lại!",
                            ),
                            "bullets": [
                                r"Luôn viết đúng cặp $(x; y)$, không đảo thành $(y; x)$.",
                                r"Kiểm tra điều kiện nguyên dương (số xe, số học sinh, sản phẩm).",
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 3 — CHƯƠNG II (Bố cục: 6+6 | 12 Spotlight | 7+5 | 12)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG II",
            "subtitle": "Phương trình & Bất phương trình bậc nhất một ẩn",
            "toc_desc": "PT tích, PT chứa ẩn ở mẫu, bất đẳng thức & BPT bậc nhất một ẩn",
            "quote": "Nhân chia số âm — nhớ ĐỔI CHIỀU ngay lập tức!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 6,
                            "theme": "teal",
                            "title": "Phương trình tích",
                            "formula": r"$A(x) \cdot B(x) = 0 \iff A(x) = 0 \ \text{hoặc} \ B(x) = 0$",
                            "bullets": [
                                r"Chuyển toàn bộ về vế trái (vế phải $= 0$), <mark class='hl'>phân tích thành nhân tử</mark> (nhân tử chung, HĐT, nhóm hạng tử).",
                                r"Giải từng phương trình bậc nhất rồi hợp tất cả nghiệm.",
                            ],
                            "example": r"$x^2 - 9 = 0 \iff (x-3)(x+3)=0 \Rightarrow x=3$ hoặc $x=-3$.",
                        },
                        {
                            "num": 2,
                            "cols": 6,
                            "theme": "amber",
                            "head_pill": "BẮT BUỘC ĐKXĐ",
                            "title": "Phương trình chứa ẩn ở mẫu",
                            "steps": [
                                ("B1. ĐKXĐ", r"Mọi mẫu $\neq 0$."),
                                ("B2. Khử mẫu", r"Quy đồng, dùng $\Rightarrow$."),
                                ("B3. Lọc ĐK", r"Loại nghiệm vi phạm."),
                            ],
                            "example": r"$\dfrac{x}{x-1} = \dfrac{1}{x-1}$ (ĐK: $x\neq 1$) $\Rightarrow x=1$ (loại) $\Rightarrow$ vô nghiệm.",
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 12,
                            "theme": "brand",
                            "spotlight": True,
                            "head_pill": "QUY TẮC VÀNG BĐT",
                            "title": "Bất đẳng thức & Liên hệ thứ tự với phép cộng, phép nhân",
                            "split_left": {
                                "formula": [
                                    r"$\textbf{Cộng/Trừ:}\quad a < b \implies a + c < b + c \quad (\forall c \in \mathbb{R})$",
                                    r"$\textbf{Bắc cầu:}\quad a < b \text{ và } b < c \implies a < c$",
                                ],
                                "bullets": [
                                    r"Cộng hoặc trừ cùng một số vào hai vế luôn <strong>giữ nguyên chiều</strong>.",
                                    r"Dùng để so sánh biểu thức phức tạp: vd $a < b \Rightarrow a+5 < b+5 < b+7$.",
                                ],
                            },
                            "split_right": {
                                "formula": [
                                    r"$c > 0:\quad a < b \implies ac < bc \quad (\textbf{GIỮ CHIỀU})$",
                                    r"$c < 0:\quad a < b \implies ac > bc \quad (\textbf{ĐỔI CHIỀU})$",
                                ],
                                "example": r"$a < b \Rightarrow -2a > -2b \Rightarrow -2a + 5 > -2b + 5$.",
                                "sticky": ("THẦN CHÚ", r"Nhân / Chia <strong>SỐ ÂM</strong> $\longrightarrow$ <strong>ĐỔI CHIỀU NGAY!</strong>"),
                            },
                        },
                    ],
                },
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 4,
                            "cols": 7,
                            "theme": "purple",
                            "title": "Bất phương trình bậc nhất 1 ẩn & Trục số",
                            "svg": "ineq_ray",
                            "svg_pos": "right",
                            "formula": [
                                r"$ax + b \ge 0 \iff x \ge -\tfrac{b}{a}\ (a>0)$",
                                r"$ax + b \ge 0 \iff x \le -\tfrac{b}{a}\ (a<0)$",
                            ],
                            "bullets": [
                                r"<strong>Chuyển vế:</strong> đổi dấu hạng tử. <strong>Chia 2 vế cho $a$:</strong> nếu $a<0$ phải <strong>đổi chiều</strong>!",
                                r"Dấu $\ge, \le$ dùng ngoặc <code>[ ]</code>; dấu $>, <$ dùng ngoặc <code>( )</code>; gạch bỏ phần không lấy.",
                            ],
                            "example": r"$-3x + 6 \ge 0 \iff -3x \ge -6 \iff x \le 2$.",
                        },
                        {
                            "num": 5,
                            "cols": 5,
                            "theme": "emerald",
                            "title": "Dịch từ khoá bài toán thực tế BPT",
                            "table": {
                                "headers": ["Cụm từ trong đề", "Dấu"],
                                "left_cols": [0],
                                "rows": [
                                    ["<em>Ít nhất, tối thiểu, không nhỏ hơn</em>", r"$\ge$"],
                                    ["<em>Nhiều nhất, tối đa, không vượt quá</em>", r"$\le$"],
                                    ["<em>Hơn, vượt quá</em> / <em>Dưới, ít hơn</em>", r"$>\ /\ <$"],
                                ],
                            },
                            "example": r"TB ít nhất $8{,}0$: $\frac{7+8+x}{3} \ge 8 \Rightarrow x \ge 9$.",
                        },
                    ],
                },
                {
                    "weight": "w-08",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 12,
                            "theme": "trap",
                            "title": "Bẫy kinh điển cần tránh ở Chương II",
                            "split_left": {
                                "trap_pair": (
                                    r"$-2x \ge 6 \Rightarrow x \ge -3$<br/>PT mẫu dùng dấu $\iff$ khi khử mẫu",
                                    r"$-2x \ge 6 \Rightarrow x \le -3$ (đổi chiều!)<br/>Khử mẫu chỉ dùng dấu $\Rightarrow$",
                                ),
                            },
                            "split_right": {
                                "bullets": [
                                    r"<strong>Tìm số nguyên:</strong> $x < 4{,}2 \Rightarrow x_{\max} = 4$; còn $x > 4{,}2 \Rightarrow x_{\min} = 5$.",
                                    r"<strong>Mẹo tự kiểm:</strong> Chọn 1 số trong miền nghiệm thay vào BPT ban đầu — thấy đúng là chuẩn!",
                                ],
                            },
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 4 — CHƯƠNG III (Bố cục: 4+4+4 | 6+6 | 7+5 | 5+7)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG III",
            "subtitle": "Căn bậc hai và căn bậc ba",
            "toc_desc": "Căn bậc hai số học, √A² = |A|, liên hợp, quy trình 4 bước rút gọn, căn bậc ba",
            "quote": "Phá căn bậc hai luôn đi kèm trị tuyệt đối — nhớ xét dấu!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 4,
                            "theme": "teal",
                            "title": "CBH & CBH số học",
                            "formula": r"$x = \sqrt{a} \iff \begin{cases} x \ge 0 \\ x^2 = a \end{cases}$",
                            "bullets": [
                                r"$a>0$ có <strong>2 CBH</strong> ($\pm\sqrt{a}$).",
                                r"<strong>CBH số học</strong> là số không âm $\sqrt{a}$.",
                            ],
                            "example": r"CBH của $9$ là $\pm 3$; $\sqrt{9} = 3$.",
                        },
                        {
                            "num": 2,
                            "cols": 4,
                            "theme": "amber",
                            "title": "Căn thức & ĐKXĐ",
                            "formula": [
                                r"$\sqrt{A} \text{ có nghĩa} \iff A \ge 0$",
                                r"$\dfrac{1}{\sqrt{A}} \text{ có nghĩa} \iff A > 0$",
                            ],
                            "example": r"$\sqrt{2x-6}$ xác định $\iff x \ge 3$.",
                        },
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "brand",
                            "title": r"HĐT $\sqrt{A^2} = |A|$",
                            "formula": r"$\sqrt{A^2}=|A|=\begin{cases} A & (A\ge 0) \\ -A & (A<0) \end{cases}$",
                            "example": r"$\sqrt{(2-\sqrt{5})^2} = |2-\sqrt{5}| = \sqrt{5}-2$.",
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 4,
                            "cols": 6,
                            "theme": "blue",
                            "title": "Khai căn của tích & thương",
                            "formula": [
                                r"$\sqrt{A \cdot B} = \sqrt{A} \cdot \sqrt{B} \quad (A \ge 0, B \ge 0)$",
                                r"$\sqrt{\dfrac{A}{B}} = \dfrac{\sqrt{A}}{\sqrt{B}} \quad (A \ge 0, B > 0)$",
                            ],
                            "example": r"$\sqrt{12} = 2\sqrt{3}$; $\ \sqrt{\dfrac{9}{16}} = \dfrac{3}{4}$; $\ \sqrt{2}\cdot\sqrt{8} = \sqrt{16} = 4$.",
                        },
                        {
                            "num": 5,
                            "cols": 6,
                            "theme": "purple",
                            "title": "Đưa thừa số ra ngoài / vào trong căn",
                            "formula": [
                                r"$\sqrt{A^2 B} = |A|\sqrt{B} \quad (B \ge 0)$",
                                r"$A\sqrt{B} = \sqrt{A^2 B}\ (A\ge 0) \ ; \ -\sqrt{A^2 B}\ (A<0)$",
                            ],
                            "example": r"$\sqrt{50} = 5\sqrt{2}$; $\ -3\sqrt{2} = -\sqrt{18}$; $\ 2\sqrt{5} = \sqrt{20}$.",
                        },
                    ],
                },
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 7,
                            "theme": "blue",
                            "head_pill": "BIẾN ĐỔI CỐT LÕI",
                            "title": "Trục căn thức ở mẫu (Liên hợp) & Phân tích mẫu",
                            "formula": [
                                r"$\dfrac{A}{\sqrt{B}} = \dfrac{A\sqrt{B}}{B} \quad ; \quad \dfrac{C}{\sqrt{A}\pm\sqrt{B}} = \dfrac{C(\sqrt{A}\mp\sqrt{B})}{A - B}$",
                                r"$x - 1 = (\sqrt{x}-1)(\sqrt{x}+1) \quad ; \quad x\sqrt{x}\pm 1 = (\sqrt{x}\pm 1)(x\mp\sqrt{x}+1)$",
                            ],
                            "example": r"$\dfrac{2}{\sqrt{3}-1} = \dfrac{2(\sqrt{3}+1)}{3-1} = \sqrt{3}+1$. Coi $\sqrt{x}=t \Rightarrow x=t^2, x\sqrt{x}=t^3$!",
                        },
                        {
                            "num": 7,
                            "cols": 5,
                            "theme": "emerald",
                            "head_pill": "THI VÀO 10",
                            "title": "Quy trình 4 bước rút gọn",
                            "steps": [
                                ("B1", r"Nêu ĐKXĐ."),
                                ("B2", r"Tách mẫu, tìm MTC."),
                                ("B3", r"Quy đồng, chú ý dấu $-$."),
                                ("B4", r"Thu gọn tử, triệt mẫu."),
                            ],
                            "sticky": ("TỰ SOI", r"Thay thử $x=4$ vào đề và kết quả — trùng nhau là đúng 100%!"),
                        },
                    ],
                },
                {
                    "weight": "w-09",
                    "cards": [
                        {
                            "num": 8,
                            "cols": 5,
                            "theme": "purple",
                            "title": r"Căn bậc ba $\sqrt[3]{a}$",
                            "formula": r"$x = \sqrt[3]{a} \iff x^3 = a \quad (\forall a \in \mathbb{R})$",
                            "bullets": [
                                r"Xác định với <mark class='hl'>mọi số thực</mark> (kể cả số âm).",
                                r"$(\sqrt[3]{a})^3 = \sqrt[3]{a^3} = a$; $\ \sqrt[3]{-8} = -2$; $\ \sqrt[3]{27} = 3$.",
                            ],
                        },
                        {
                            "num": 9,
                            "cols": 7,
                            "theme": "trap",
                            "title": "Bẫy kinh điển khi làm bài Căn thức",
                            "svg": "warning",
                            "trap_pair": (
                                r"$\sqrt{a+b} = \sqrt{a}+\sqrt{b}$<br/>$\sqrt{(1-\sqrt{2})^2} = 1-\sqrt{2}$",
                                r"CẤM tách tổng! ($\sqrt{9+16}=5 \neq 7$)<br/>$= |1-\sqrt{2}| = \sqrt{2}-1$",
                            ),
                            "bullets": [
                                r"Trước phân thức có dấu trừ: nhớ <strong>đóng ngoặc toàn bộ tử</strong> khi quy đồng!",
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 5 — CHƯƠNG IV (Bố cục: 7+5 | 5+7 | 8+4 | 12)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG IV",
            "subtitle": "Hệ thức lượng trong tam giác vuông",
            "toc_desc": "Tỉ số lượng giác sin, cos, tan, cot; bảng góc đặc biệt; giải tam giác vuông",
            "quote": "Tìm sin lấy đối chia huyền, cosin lấy cạnh kề huyền chia nhau!",
            "bento_rows": [
                {
                    "weight": "w-11" if False else "w-12",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 7,
                            "theme": "teal",
                            "head_pill": "4 TỈ SỐ CƠ BẢN",
                            "title": r"Tỉ số lượng giác của góc nhọn $\alpha$",
                            "svg": "right_triangle",
                            "formula": [
                                r"$\sin\alpha = \dfrac{\text{đối}}{\text{huyền}}, \quad \cos\alpha = \dfrac{\text{kề}}{\text{huyền}}$",
                                r"$\tan\alpha = \dfrac{\text{đối}}{\text{kề}}, \quad \cot\alpha = \dfrac{\text{kề}}{\text{đối}}$",
                            ],
                            "bullets": [
                                r"Mọi góc nhọn $\alpha$: $0 < \sin\alpha < 1$, $\ 0 < \cos\alpha < 1$.",
                            ],
                            "sticky": ("THẦN CHÚ", r"<em>Sin đi học – Cos không hư – Tan đoàn kết – Cot kết đoàn!</em>"),
                        },
                        {
                            "num": 2,
                            "cols": 5,
                            "theme": "purple",
                            "title": "Hệ thức cơ bản & Góc phụ nhau",
                            "formula": [
                                r"$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} \ ; \ \tan\alpha\cdot\cot\alpha = 1$",
                                r"$\sin^2\alpha + \cos^2\alpha = 1$",
                            ],
                            "bullets": [
                                r"<strong>Phụ nhau ($\alpha+\beta=90^\circ$):</strong> $\sin\alpha=\cos\beta$, $\tan\alpha=\cot\beta$.",
                                r"VD: $\sin 35^\circ = \cos 55^\circ$; $\tan 20^\circ\cdot\tan 70^\circ = 1$.",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 7,
                            "theme": "amber",
                            "head_pill": "HỌC THUỘC",
                            "title": "Bảng giá trị lượng giác góc đặc biệt",
                            "table": {
                                "headers": [r"$\alpha$", r"$30^\circ$", r"$45^\circ$", r"$60^\circ$"],
                                "rows": [
                                    [r"$\sin\alpha$", r"$\dfrac{1}{2}$", r"$\dfrac{\sqrt{2}}{2}$", r"$\dfrac{\sqrt{3}}{2}$"],
                                    [r"$\cos\alpha$", r"$\dfrac{\sqrt{3}}{2}$", r"$\dfrac{\sqrt{2}}{2}$", r"$\dfrac{1}{2}$"],
                                    [r"$\tan\alpha$", r"$\dfrac{\sqrt{3}}{3}$", r"$1$", r"$\sqrt{3}$"],
                                    [r"$\cot\alpha$", r"$\sqrt{3}$", r"$1$", r"$\dfrac{\sqrt{3}}{3}$"],
                                ],
                            },
                            "sticky": ("MẸO", r"Hàng $\sin$: $\frac{\sqrt{1}}{2}, \frac{\sqrt{2}}{2}, \frac{\sqrt{3}}{2}$; hàng $\cos$ đảo ngược!"),
                        },
                        {
                            "num": 4,
                            "cols": 5,
                            "theme": "emerald",
                            "title": "Giải tam giác vuông",
                            "steps": [
                                ("Biết 2 cạnh", r"Pythagore $\to$ $\sin/\cos/\tan$ tìm góc."),
                                ("Biết cạnh + góc", r"Góc kia $=90^\circ-\alpha$ $\to$ hệ thức cạnh–góc."),
                            ],
                            "example": r"$\triangle ABC$ vuông tại $A$, $BC=10\text{ cm}$, $\widehat{B}=30^\circ \Rightarrow AC = 10\sin 30^\circ = 5\text{ cm}$, $AB = 5\sqrt{3}\text{ cm}$.",
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 5,
                            "cols": 8,
                            "theme": "brand",
                            "title": r"Hệ thức giữa cạnh & góc trong $\triangle ABC$ vuông tại $A$",
                            "formula": [
                                r"$b = a\sin B = a\cos C \quad ; \quad c = a\sin C = a\cos B$",
                                r"$b = c\tan B = c\cot C \quad ; \quad c = b\tan C = b\cot B$",
                            ],
                            "bullets": [
                                r"<strong>Cạnh gv</strong> $=$ (huyền) $\times \sin$(góc đối) $=$ (huyền) $\times \cos$(góc kề).",
                                r"<strong>Cạnh gv</strong> $=$ (cạnh gv kia) $\times \tan$(góc đối) $=$ (cạnh gv kia) $\times \cot$(góc kề).",
                            ],
                        },
                        {
                            "num": 6,
                            "cols": 4,
                            "theme": "trap",
                            "title": "Chế độ máy tính & Làm tròn",
                            "svg": "calculator_deg",
                            "bullets": [
                                r"Bật chế độ <strong>DEG (D)</strong>!",
                                r"Làm tròn <strong>1 lần cuối</strong>, dùng $\approx$.",
                                r"Ghi đủ đơn vị &amp; chữ <em>Vậy…</em>",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-09",
                    "cards": [
                        {
                            "num": 7,
                            "cols": 12,
                            "theme": "blue",
                            "title": "Ứng dụng thực tế: Đo chiều cao, khoảng cách (Góc nâng – Góc hạ)",
                            "svg": "angle_elev",
                            "svg_pos": "right",
                            "formula": r"$h = d \cdot \tan\alpha \qquad ; \qquad d = \dfrac{h}{\tan\alpha} = h \cdot \cot\alpha$",
                            "bullets": [
                                r"<strong>Góc nâng:</strong> góc tạo bởi tia nhìn lên và phương ngang; <strong>Góc hạ:</strong> tia nhìn xuống và phương ngang (bằng góc so le trong!).",
                                r"<strong>Lưu ý thực tế:</strong> Nếu đề cho chiều cao mắt người đo $h_0$ (vd $1{,}6\text{ m}$), nhớ <mark class='hl'>cộng thêm $h_0$</mark> vào kết quả chiều cao tháp/cây!",
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 6 — CHƯƠNG V (Bố cục: 4+4+4 | 5+7 | 6+6 | 6+6)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG V",
            "subtitle": "Đường tròn, Tiếp tuyến, Góc & Cung tròn",
            "toc_desc": "Vị trí tương đối, tiếp tuyến, góc ở tâm, góc nội tiếp, cung & quạt tròn",
            "quote": "Vẽ hình chính xác + kí hiệu góc vuông tại tiếp điểm = nhìn ra ngay lời giải!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 4,
                            "theme": "teal",
                            "title": "Đối xứng & Dây cung",
                            "formula": r"$AB \le 2R$",
                            "bullets": [
                                r"Tâm đối xứng $O$; vô số trục đối xứng (mọi đường kính).",
                                r"<mark class='hl'>Đường kính</mark> là dây lớn nhất.",
                            ],
                        },
                        {
                            "num": 2,
                            "cols": 4,
                            "theme": "blue",
                            "title": r"Đường thẳng $d$ & $(O;R)$",
                            "table": {
                                "headers": ["Vị trí", "Giao", "So sánh"],
                                "rows": [
                                    ["Cắt", "2", r"$OH < R$"],
                                    ["<strong>Tiếp xúc</strong>", "1", r"<strong>$OH = R$</strong>"],
                                    ["Ngoài", "0", r"$OH > R$"],
                                ],
                            },
                        },
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "brand",
                            "title": "Dấu hiệu tiếp tuyến",
                            "svg": "circle_tangent",
                            "bullets": [
                                r"$H \in (O; R)$ và <mark class='hl'>$d \perp OH$</mark> tại $H$.",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 4,
                            "cols": 5,
                            "theme": "purple",
                            "head_pill": "HAY THI",
                            "title": "Hai tiếp tuyến cắt nhau",
                            "svg": "two_tangents",
                            "svg_pos": "right",
                            "bullets": [
                                r"$MA = MB$.",
                                r"$MO$ là phân giác $\widehat{AMB}$; $OM$ là phân giác $\widehat{AOB}$.",
                                r"<mark class='hl'>$OM \perp AB$</mark> tại trung điểm $AB$.",
                            ],
                        },
                        {
                            "num": 5,
                            "cols": 7,
                            "theme": "amber",
                            "head_pill": "5 VỊ TRÍ",
                            "title": r"Vị trí tương đối 2 đường tròn $(O;R)$ & $(O';r)$ ($R\ge r$)",
                            "table": {
                                "headers": ["Vị trí", "Ngoài", "TX ngoài", "Cắt nhau", "TX trong", "Đựng nhau"],
                                "rows": [
                                    ["Giao", "0", "1", "2", "1", "0"],
                                    [r"$OO'$", r"$>R+r$", r"$=R+r$", r"$R-r<OO'<R+r$", r"$=R-r$", r"$<R-r$"],
                                ],
                            },
                            "sticky": ("MẸO", r"Tiếp điểm luôn nằm trên đường nối tâm $OO'$!"),
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 6,
                            "theme": "teal",
                            "title": "Góc ở tâm & Số đo cung",
                            "formula": r"$\text{sđ}\overset{\frown}{AB}_{\text{nhỏ}} = \widehat{AOB} \ ; \ \text{sđ}\overset{\frown}{AB}_{\text{lớn}} = 360^\circ - \widehat{AOB}$",
                            "bullets": [
                                r"Số đo nửa đường tròn $= 180^\circ$; cả đường tròn $= 360^\circ$.",
                                r"$C \in \overset{\frown}{AB} \Rightarrow \text{sđ}\overset{\frown}{AB} = \text{sđ}\overset{\frown}{AC} + \text{sđ}\overset{\frown}{CB}$.",
                            ],
                        },
                        {
                            "num": 7,
                            "cols": 6,
                            "theme": "brand",
                            "head_pill": "HỆ QUẢ VÀNG",
                            "title": "Góc nội tiếp",
                            "svg": "inscribed_angle",
                            "formula": r"$\widehat{AMB} = \dfrac{1}{2}\text{sđ}\overset{\frown}{AB} = \dfrac{1}{2}\widehat{AOB}$",
                            "bullets": [
                                r"Các góc nội tiếp cùng chắn 1 cung thì <strong>bằng nhau</strong>.",
                                r"<mark class='hl'>Góc nội tiếp chắn nửa đường tròn $= 90^\circ$!</mark>",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-09",
                    "cards": [
                        {
                            "num": 8,
                            "cols": 6,
                            "theme": "emerald",
                            "title": r"Độ dài đường tròn & cung $n^\circ$",
                            "formula": r"$C = 2\pi R = \pi d \qquad ; \qquad l = \dfrac{\pi R n}{180}$",
                            "example": r"$R = 6\text{ cm}, n = 60^\circ \Rightarrow l = \dfrac{\pi\cdot 6\cdot 60}{180} = 2\pi \approx 6{,}28\text{ cm}$.",
                        },
                        {
                            "num": 9,
                            "cols": 6,
                            "theme": "blue",
                            "title": "Diện tích hình tròn, quạt tròn & vành khuyên",
                            "formula": r"$S = \pi R^2 \ ; \ S_{\text{quạt}} = \dfrac{\pi R^2 n}{360} = \dfrac{l\cdot R}{2} \ ; \ S_{\text{vk}} = \pi(R^2-r^2)$",
                            "example": r"$R=5, r=3 \Rightarrow S_{\text{vk}} = \pi(25-9) = 16\pi \approx 50{,}27$.",
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 7 — CHƯƠNG VI (Bố cục: 7+5 | 6+6 | 12 Spotlight Viète | 7+5)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG VI",
            "subtitle": "Hàm số $y = ax^2$ & Phương trình bậc hai",
            "toc_desc": "Đồ thị Parabol, công thức nghiệm Δ & Δ', định lí Viète, tương giao (P) & (d)",
            "quote": "Trước khi viết định lí Viète, LUÔN kiểm tra điều kiện $\\Delta \\ge 0$!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 7,
                            "theme": "teal",
                            "title": r"Hàm số $y = ax^2\ (a\neq 0)$ & Đồ thị Parabol",
                            "svg": "parabola_both",
                            "bullets": [
                                r"Đỉnh $O(0;0)$, nhận trục $Oy$ làm <mark class='hl'>trục đối xứng</mark>.",
                                r"$a > 0$: nằm trên $Ox$, $O$ là điểm <strong>thấp nhất</strong>.",
                                r"$a < 0$: nằm dưới $Ox$, $O$ là điểm <strong>cao nhất</strong>.",
                            ],
                            "example": r"$y=\frac{1}{2}x^2$: chọn $x \in \{-4;-2;0;2;4\} \Rightarrow y \in \{8;2;0;2;8\}$ (5 điểm đẹp!).",
                        },
                        {
                            "num": 2,
                            "cols": 5,
                            "theme": "blue",
                            "title": "Tương giao Parabol $(P)$ & đường thẳng $(d)$",
                            "svg": "parabola_line",
                            "svg_pos": "right",
                            "formula": r"$ax^2 - mx - n = 0 \ (*)$",
                            "bullets": [
                                r"Số giao điểm $=$ số nghiệm của $(*)$.",
                                r"Tìm xong $x$ nhớ thay tìm <mark class='hl'>tung độ $y$</mark>!",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 6,
                            "theme": "brand",
                            "title": r"Công thức nghiệm PT $ax^2 + bx + c = 0$",
                            "formula": r"$\Delta = b^2 - 4ac$",
                            "bullets": [
                                r"$\Delta > 0$: 2 nghiệm phân biệt $x_{1,2} = \dfrac{-b \pm \sqrt{\Delta}}{2a}$.",
                                r"$\Delta = 0$: nghiệm kép $x_1 = x_2 = -\dfrac{b}{2a}$; $\ \Delta < 0$: vô nghiệm.",
                            ],
                        },
                        {
                            "num": 4,
                            "cols": 6,
                            "theme": "purple",
                            "title": r"Công thức thu gọn ($b = 2b'$) & Dấu hiệu nhanh",
                            "formula": r"$\Delta' = b'^2 - ac \quad \left(b' = \dfrac{b}{2}\right) \implies x_{1,2} = \dfrac{-b' \pm \sqrt{\Delta'}}{a}$",
                            "sticky": ("MẸO CỰC NHANH", r"Nếu $a \cdot c < 0 \Rightarrow \Delta > 0$, PT <strong>luôn có 2 nghiệm trái dấu</strong>!"),
                        },
                    ],
                },
                {
                    "weight": "w-13",
                    "cards": [
                        {
                            "num": 5,
                            "cols": 12,
                            "theme": "amber",
                            "spotlight": True,
                            "head_pill": "TRỌNG TÂM THI VÀO 10",
                            "title": "Định lí Viète — Nhẩm nghiệm — Biểu thức đối xứng",
                            "split_left": {
                                "formula": [
                                    r"$x_1 + x_2 = -\dfrac{b}{a} \quad ; \quad x_1 x_2 = \dfrac{c}{a} \quad (\Delta \ge 0)$",
                                    r"$a+b+c=0 \Rightarrow x_1=1,\ x_2=\dfrac{c}{a}$",
                                    r"$a-b+c=0 \Rightarrow x_1=-1,\ x_2=-\dfrac{c}{a}$",
                                ],
                                "bullets": [
                                    r"Tìm 2 số biết tổng $S$, tích $P$: là nghiệm của $X^2 - SX + P = 0$ (ĐK: $S^2 \ge 4P$).",
                                ],
                            },
                            "split_right": {
                                "formula": [
                                    r"$x_1^2 + x_2^2 = S^2 - 2P \qquad ; \qquad (x_1 - x_2)^2 = S^2 - 4P$",
                                    r"$\dfrac{1}{x_1} + \dfrac{1}{x_2} = \dfrac{S}{P} \qquad ; \qquad x_1^3 + x_2^3 = S^3 - 3PS$",
                                ],
                                "example": r"$3x^2 - 5x + 2 = 0$: $a+b+c = 0 \Rightarrow x_1 = 1, x_2 = \frac{2}{3}$.",
                            },
                        },
                    ],
                },
                {
                    "weight": "w-09",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 5,
                            "theme": "emerald",
                            "title": "Giải bài toán bằng lập PT bậc hai",
                            "steps": [
                                ("B1. Chọn ẩn", r"Đơn vị + ĐK ($x>0$)."),
                                ("B2. Lập PT", r"Quy đồng $\to$ bậc 2."),
                                ("B3. Lọc ĐK", r"Loại nghiệm âm/sai ĐK."),
                            ],
                        },
                        {
                            "num": 7,
                            "cols": 7,
                            "theme": "trap",
                            "title": "Bẫy kinh điển ở Chương VI",
                            "svg": "warning",
                            "trap_pair": (
                                r"$x_1 + x_2 = \frac{b}{a}$ (thiếu dấu $-$)<br/>Quên lọc $m$ theo $\Delta \ge 0$ (hay $>0$)",
                                r"$x_1 + x_2 = -\frac{b}{a}$<br/>Luôn giải ĐK $a\neq 0, \Delta \ge 0$ trước!",
                            ),
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 8 — CHƯƠNG VII (Bố cục: 5+7 | 4+4+4 | 7+5)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG VII",
            "subtitle": "Tần số và tần số tương đối",
            "toc_desc": "Bảng & biểu đồ tần số, tần số tương đối, biểu đồ quạt tròn & dữ liệu ghép nhóm",
            "quote": "Kiểm tra nhanh: Tổng tần số bằng N, tổng tần số tương đối bằng 100%!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 5,
                            "theme": "teal",
                            "title": r"Mẫu số liệu & Tần số ($m_i$)",
                            "svg": "notebook",
                            "formula": r"$m_1 + m_2 + \dots + m_k = N$",
                            "bullets": [
                                r"<strong>Cỡ mẫu $N$:</strong> tổng số giá trị quan sát.",
                                r"<strong>Tần số $m_i$:</strong> số lần xuất hiện của giá trị $x_i$.",
                            ],
                            "example": r"$\{7;8;8;9;8\}$: $N=5$, tần số của $8$ là $3$.",
                        },
                        {
                            "num": 2,
                            "cols": 7,
                            "theme": "brand",
                            "head_pill": "CÔNG THỨC CỐT LÕI",
                            "title": r"Tần số tương đối ($f_i$) & Suy ngược",
                            "formula": r"$f_i = \dfrac{m_i}{N} \cdot 100\% \qquad ; \qquad m_i = N \cdot f_i \qquad ; \qquad \sum f_i = 100\%$",
                            "example": r"$m = 12, N = 40 \Rightarrow f = \dfrac{12}{40}\cdot 100\% = 30\%$. Ngược lại: $N=50, f=20\% \Rightarrow m = 10$.",
                            "sticky": ("MẸO SO SÁNH", r"So sánh 2 mẫu có cỡ mẫu $N$ khác nhau $\to$ luôn so theo <strong>tần số tương đối $f_i$ (%)</strong>!"),
                        },
                    ],
                },
                {
                    "weight": "w-13",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "blue",
                            "title": "Biểu đồ Cột & Đoạn thẳng",
                            "svg": "bar_chart",
                            "svg_pos": "top",
                            "bullets": [
                                r"Trục ngang: giá trị $x_i$; trục đứng: $m_i$ hoặc $f_i$.",
                                r"<strong>Cột:</strong> so sánh cao–thấp. <strong>Đoạn thẳng:</strong> thấy xu hướng.",
                            ],
                        },
                        {
                            "num": 4,
                            "cols": 4,
                            "theme": "amber",
                            "title": "Biểu đồ hình quạt tròn",
                            "svg": "pie_chart",
                            "svg_pos": "top",
                            "formula": r"$\alpha_i = f_i \cdot 360^\circ$",
                            "example": r"$f=25\% \Rightarrow \alpha = 90^\circ$.",
                            "bullets": [
                                r"Thể hiện rõ <mark class='hl'>cơ cấu tỉ lệ %</mark>.",
                            ],
                        },
                        {
                            "num": 5,
                            "cols": 4,
                            "theme": "purple",
                            "title": "Bảng tần số ghép nhóm",
                            "formula": r"$[a_i; a_{i+1}):\ a_i \le x < a_{i+1}$",
                            "bullets": [
                                r"<strong>Lấy đầu trái $a_i$</strong>, không lấy đầu phải $a_{i+1}$.",
                                r"<strong>Độ dài:</strong> $L = b - a$.",
                                r"<strong>Giá trị đại diện:</strong> $c_i = \dfrac{a+b}{2}$.",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 7,
                            "theme": "emerald",
                            "title": "Biểu đồ tần số tương đối ghép nhóm",
                            "bullets": [
                                r"<strong>Biểu đồ cột ghép nhóm:</strong> các cột <mark class='hl'>vẽ liền kề nhau</mark> (không có khe hở), bề rộng đáy mỗi cột ứng với độ dài nhóm $[a_i; a_{i+1})$, chiều cao ứng với $f_i$.",
                                r"<strong>Biểu đồ đoạn thẳng ghép nhóm:</strong> chấm các điểm có hoành độ là <strong>giá trị đại diện</strong> $c_i = \frac{a_i+a_{i+1}}{2}$ và tung độ là $f_i$, rồi nối liên tiếp thành đường gấp khúc.",
                            ],
                            "tags": ["cột liền nhau", "giá trị đại diện"],
                        },
                        {
                            "num": 7,
                            "cols": 5,
                            "theme": "trap",
                            "title": "Bẫy ranh giới & Tự kiểm nhanh",
                            "svg": "warning",
                            "trap_pair": (
                                r"Xếp số $10$ vào $[0; 10)$",
                                r"Số $10 \in [10; 20)$!",
                            ),
                            "bullets": [
                                r"Luôn kiểm tra $\sum m_i = N$ và $\sum f_i = 100\%$.",
                                r"Đọc kỹ trục đứng là <strong>tần số</strong> hay <strong>%</strong>.",
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 9 — CHƯƠNG VIII (Bố cục: 7+5 | 4+4+4 | 7+5)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG VIII",
            "subtitle": "Xác suất của biến cố",
            "toc_desc": "Phép thử, không gian mẫu Ω, công thức P(A) = n(A)/n(Ω), bảng kẻ ô & sơ đồ cây",
            "quote": "Liệt kê không gian mẫu khoa học — không bao giờ đếm thiếu hay trùng!",
            "bento_rows": [
                {
                    "weight": "w-11" if False else "w-12",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 7,
                            "theme": "brand",
                            "head_pill": "CÔNG THỨC VÀNG",
                            "title": r"Không gian mẫu $\Omega$, Biến cố $A$ & Công thức xác suất",
                            "svg": "dice_coin",
                            "formula": r"$P(A) = \dfrac{n(A)}{n(\Omega)} \qquad (0 \le P(A) \le 1)$",
                            "steps": [
                                ("B1. Tìm Ω", r"Mô tả $\Omega$, tính $n(\Omega)$."),
                                ("B2. Tìm A", r"Liệt kê $A$, đếm $n(A)$."),
                                ("B3. Chia & rút gọn", r"Tính $P(A) = \frac{n(A)}{n(\Omega)}$."),
                            ],
                        },
                        {
                            "num": 2,
                            "cols": 5,
                            "theme": "teal",
                            "title": "Các khái niệm cần nắm chắc",
                            "bullets": [
                                r"<strong>Đồng khả năng:</strong> mọi kết quả trong $\Omega$ có cơ hội xảy ra ngang nhau.",
                                r"<strong>Biến cố chắc chắn:</strong> $P = 1$; <strong>Biến cố không thể:</strong> $P = 0$.",
                                r"Xác suất ghi dạng <strong>phân số tối giản</strong>, thập phân hoặc %.",
                            ],
                            "example": r"Gieo 1 xúc xắc: $n(\Omega)=6$; ra mặt chẵn $A=\{2;4;6\} \Rightarrow P(A)=\frac{3}{6}=\frac{1}{2}$.",
                        },
                    ],
                },
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "blue",
                            "title": "Mẹo 1: Bảng kẻ ô (2 lần)",
                            "table": {
                                "headers": [r"L1 \ L2", "S", "N"],
                                "rows": [
                                    ["S", "(S; S)", "(S; N)"],
                                    ["N", "(N; S)", "(N; N)"],
                                ],
                            },
                            "bullets": [
                                r"Gieo 2 xúc xắc ($36$), tung 2 xu ($4$), rút 2 thẻ lần lượt.",
                            ],
                        },
                        {
                            "num": 4,
                            "cols": 4,
                            "theme": "emerald",
                            "title": "Mẹo 2: Sơ đồ cây",
                            "svg": "tree_prob",
                            "svg_pos": "top",
                            "bullets": [
                                r"Dùng khi có <strong>nhiều bước</strong> (tung 3 xu $\Rightarrow 2^3=8$).",
                            ],
                        },
                        {
                            "num": 5,
                            "cols": 4,
                            "theme": "amber",
                            "title": "Có thứ tự vs Đồng thời",
                            "table": {
                                "headers": ["Cách lấy 2 từ $n$ vật", r"$n(\Omega)$"],
                                "left_cols": [0],
                                "rows": [
                                    ["Lần lượt <strong>có hoàn lại</strong>", r"$n^2$"],
                                    ["Lần lượt <strong>ko hoàn lại</strong>", r"$n(n-1)$"],
                                    ["<strong>Đồng thời</strong> (ko thứ tự)", r"$\tfrac{n(n-1)}{2}$"],
                                ],
                            },
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 6,
                            "cols": 7,
                            "theme": "purple",
                            "head_pill": "MẪU TRÌNH BÀY",
                            "title": "Ví dụ mẫu chuẩn điểm tối đa thi vào 10",
                            "bullets": [
                                r"<strong>Đề:</strong> Gieo đồng thời 2 con xúc xắc cân đối. Tính xác suất tổng số chấm trên hai mặt xuất hiện bằng $7$.",
                                r"<strong>Giải:</strong> Phép thử có $n(\Omega) = 6 \times 6 = 36$ kết quả có thể xảy ra và các kết quả là <mark class='hl'>đồng khả năng</mark>.",
                                r"Các kết quả thuận lợi cho biến cố $A$: $(1;6), (2;5), (3;4), (4;3), (5;2), (6;1) \Rightarrow n(A) = 6$.",
                                r"Vậy xác suất của biến cố $A$ là $P(A) = \dfrac{n(A)}{n(\Omega)} = \dfrac{6}{36} = \dfrac{1}{6}$.",
                            ],
                        },
                        {
                            "num": 7,
                            "cols": 5,
                            "theme": "trap",
                            "title": "Bẫy hay mất điểm",
                            "svg": "warning",
                            "trap_pair": (
                                r"Gộp $(2;5)$ và $(5;2)$ làm 1 khi gieo 2 xúc xắc",
                                r"Tính là <strong>2 kết quả khác nhau</strong>!",
                            ),
                            "bullets": [
                                r"Quên câu <em>“các kết quả đồng khả năng”</em> dễ bị trừ điểm trình bày.",
                                r"Tính ra $P(A) > 1$ hoặc $< 0$ là <strong>chắc chắn sai</strong>!",
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 10 — CHƯƠNG IX (Bố cục: 4+4+4 | 12 Spotlight | 5+7)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG IX",
            "subtitle": "Đường tròn ngoại tiếp, nội tiếp & Tứ giác nội tiếp",
            "toc_desc": "Tâm ngoại tiếp/nội tiếp tam giác, 4 dấu hiệu tứ giác nội tiếp, đa giác đều",
            "quote": "Chứng minh tứ giác nội tiếp — chìa khoá vàng của câu hình học thi vào 10!",
            "bento_rows": [
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 4,
                            "theme": "teal",
                            "title": "Đường tròn ngoại tiếp $\\triangle$",
                            "svg": "circum_in_circle",
                            "svg_pos": "top",
                            "bullets": [
                                r"Đi qua <strong>3 đỉnh</strong>; tâm $O$ = giao 3 <mark class='hl'>đường trung trực</mark>.",
                                r"$OA = OB = OC = R$.",
                            ],
                        },
                        {
                            "num": 2,
                            "cols": 4,
                            "theme": "blue",
                            "title": "Bán kính đặc biệt hay thi",
                            "formula": [
                                r"$\triangle\,\text{vuông (huyền }c\text{): } R = \dfrac{c}{2}$",
                                r"$\triangle\,\text{đều (cạnh }a\text{): } R = \dfrac{a\sqrt{3}}{3}$",
                                r"$\triangle\,\text{đều: } r = \dfrac{a\sqrt{3}}{6} = \dfrac{R}{2}$",
                            ],
                            "sticky": ("NHỚ", r"$\triangle$ vuông: tâm = trung điểm cạnh huyền!"),
                        },
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "purple",
                            "title": "Đường tròn nội tiếp $\\triangle$",
                            "formula": r"$S = p \cdot r \quad \left(p = \dfrac{a+b+c}{2}\right)$",
                            "bullets": [
                                r"<strong>Tiếp xúc</strong> 3 cạnh của tam giác.",
                                r"Tâm $I$ = giao 3 <mark class='hl'>phân giác trong</mark>, cách đều 3 cạnh một khoảng $= r$.",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-12",
                    "cards": [
                        {
                            "num": 4,
                            "cols": 12,
                            "theme": "amber",
                            "spotlight": True,
                            "head_pill": "4 DẤU HIỆU VÀNG",
                            "title": "Chứng minh tứ giác $ABCD$ nội tiếp đường tròn",
                            "steps": [
                                ("Cách 1 (70% đề thi)", r"Tổng 2 góc đối $= 180^\circ$ (phổ biến nhất: $90^\circ + 90^\circ$)."),
                                ("Cách 2 (Cùng nhìn cạnh)", r"2 đỉnh kề cùng nhìn cạnh đối dưới 1 góc bằng nhau (đặc biệt $= 90^\circ$)."),
                                ("Cách 3 (Góc ngoài)", r"Góc ngoài tại 1 đỉnh $=$ góc trong ở đỉnh đối diện."),
                                ("Cách 4 (Định nghĩa)", r"Chứng minh 4 đỉnh cách đều 1 điểm $O$: $OA=OB=OC=OD$."),
                            ],
                            "sticky": ("TRÌNH BÀY CHUẨN GDPT 2018", r"Khi 2 tam giác vuông chung cạnh huyền $BC$ $\Rightarrow$ chỉ rõ 4 đỉnh cùng thuộc đường tròn đường kính $BC$ (tâm là trung điểm $BC$)!"),
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 5,
                            "cols": 5,
                            "theme": "brand",
                            "title": "Tính chất tứ giác nội tiếp",
                            "svg": "cyclic_quad",
                            "svg_pos": "right",
                            "formula": r"$\widehat{A}+\widehat{C} = \widehat{B}+\widehat{D} = 180^\circ$",
                            "bullets": [
                                r"Hình chữ nhật, hình vuông, hình thang cân <strong>luôn nội tiếp</strong>.",
                            ],
                        },
                        {
                            "num": 6,
                            "cols": 7,
                            "theme": "emerald",
                            "title": "Đa giác đều, Phép quay & Mẹo khai thác ý 2 Hình học",
                            "split_left": {
                                "formula": [
                                    r"$\text{Góc ở tâm: }\dfrac{360^\circ}{n}$",
                                    r"$\text{Góc trong: }\dfrac{(n-2)\cdot 180^\circ}{n}$",
                                ],
                                "bullets": [
                                    r"Phép quay tâm $O$ góc $\frac{360^\circ}{n}$ biến đa giác đều $n$ cạnh thành chính nó.",
                                ],
                            },
                            "split_right": {
                                "bullets": [
                                    r"Có tứ giác nội tiếp $\Rightarrow$ lập tức khai thác <mark class='hl'>2 góc nội tiếp cùng chắn 1 cung bằng nhau</mark> để chứng minh $\triangle$ đồng dạng!",
                                ],
                                "tags": ["ý 2 hình học", "góc cùng chắn cung"],
                            },
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 11 — CHƯƠNG X (Bố cục ĐỘC ĐÁO: 3 CỘT CAO 4+4+4 cho Trụ | Nón | Cầu + 7+5)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | CHƯƠNG X",
            "subtitle": "Hình trụ, Hình nón và Hình cầu",
            "toc_desc": "Diện tích xung quanh, toàn phần và thể tích của hình trụ, hình nón, hình cầu",
            "quote": "Thể tích hình nón bằng đúng 1/3 thể tích hình trụ cùng đáy, cùng cao!",
            "bento_rows": [
                {
                    "weight": "w-18",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 4,
                            "theme": "blue",
                            "head_pill": "HÌNH TRỤ",
                            "title": "Hình trụ",
                            "svg": "cylinder",
                            "svg_pos": "top",
                            "formula": [
                                r"$S_{xq} = 2\pi R h$",
                                r"$S_{tp} = 2\pi R h + 2\pi R^2$",
                                r"$V = \pi R^2 h$",
                            ],
                            "bullets": [
                                r"Trải mặt xung quanh thành <strong>hình chữ nhật</strong> $2\pi R \times h$.",
                                r"Cốc/bồn <strong>không nắp</strong>: chỉ cộng <strong>1 đáy</strong> ($\pi R^2$).",
                            ],
                            "example": r"$R=4, h=10 \Rightarrow S_{xq}=80\pi,\ V=160\pi$.",
                        },
                        {
                            "num": 2,
                            "cols": 4,
                            "theme": "emerald",
                            "head_pill": "HÌNH NÓN",
                            "title": "Hình nón",
                            "svg": "cone",
                            "svg_pos": "top",
                            "formula": [
                                r"$l = \sqrt{R^2 + h^2}$",
                                r"$S_{xq} = \pi R l \ ; \ S_{tp} = \pi R l + \pi R^2$",
                                r"$V = \dfrac{1}{3}\pi R^2 h$",
                            ],
                            "bullets": [
                                r"Đường sinh $l$ là cạnh huyền tam giác vuông $(R, h, l)$.",
                                r"Trải mặt xung quanh được <strong>hình quạt tròn</strong> bán kính $l$.",
                            ],
                            "example": r"$R=3, h=4 \Rightarrow l=5,\ S_{xq}=15\pi,\ V=12\pi$.",
                        },
                        {
                            "num": 3,
                            "cols": 4,
                            "theme": "amber",
                            "head_pill": "HÌNH CẦU",
                            "title": "Hình cầu",
                            "svg": "sphere",
                            "svg_pos": "top",
                            "formula": [
                                r"$S = 4\pi R^2 = \pi d^2$",
                                r"$V = \dfrac{4}{3}\pi R^3$",
                            ],
                            "bullets": [
                                r"Diện tích mặt cầu bằng <strong>4 lần</strong> diện tích hình tròn lớn cùng bán kính $R$.",
                                r"Bán cầu (nửa quả cầu): $V = \frac{2}{3}\pi R^3$, mặt cong $= 2\pi R^2$.",
                            ],
                            "example": r"$R=3\text{ cm} \Rightarrow S=36\pi\text{ cm}^2,\ V=36\pi\text{ cm}^3$.",
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 4,
                            "cols": 7,
                            "theme": "purple",
                            "title": "So sánh nhanh, Hình ghép & Đổi đơn vị dung tích",
                            "bullets": [
                                r"<strong>Quan hệ vàng:</strong> Cùng bán kính $R$ và chiều cao $h \implies$ <mark class='hl'>$V_{\text{nón}} = \dfrac{1}{3}V_{\text{trụ}}$</mark>.",
                                r"<strong>Hình ghép</strong> (trụ + nón, trụ + bán cầu): $V_{\text{tổng}} = V_1 + V_2$; còn <strong>diện tích bề mặt ngoài</strong> chỉ cộng phần <mark class='hl'>lộ ra ngoài</mark> (trừ mặt tiếp xúc ở giữa!).",
                                r"<strong>Đổi dung tích:</strong> $1\text{ lít} = 1\text{ dm}^3 = 1000\text{ cm}^3$; $\ 1\text{ m}^3 = 1000\text{ lít}$.",
                            ],
                        },
                        {
                            "num": 5,
                            "cols": 5,
                            "theme": "trap",
                            "title": "Bẫy hay mất điểm Chương X",
                            "svg": "warning",
                            "trap_pair": (
                                r"Thay thẳng đường kính $d$ vào $R$<br/>Nhầm $h$ với đường sinh $l$",
                                r"Tính $R = \frac{d}{2}$ trước!<br/>$S_{xq}$ nón dùng $l$; $V$ dùng $h$",
                            ),
                            "bullets": [
                                r"Đọc kỹ đề yêu cầu lấy $\pi \approx 3{,}14$ hay bấm phím $\pi$.",
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # TRANG 12 — TỔNG ÔN VÀO 10 (Bố cục: 6+6 | 7+5 | 8+4 | 12 Dark/Brand)
        # =====================================================================
        {
            "chapter_label": "TOÁN 9 | TỔNG ÔN VÀO 10",
            "subtitle": "Công thức vàng & 8 bẫy mất điểm cần tránh",
            "toc_desc": "Checklist tổng ôn Đại số – Hình học – Trình bày trước kỳ thi vào lớp 10",
            "quote": "Bình tĩnh, chắc câu dễ, kiểm tra ĐKXĐ và đơn vị — điểm cao trong tầm tay!",
            "bento_rows": [
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 1,
                            "cols": 6,
                            "theme": "trap",
                            "title": "Bẫy 1 & 2: ĐKXĐ và trị tuyệt đối",
                            "svg": "warning",
                            "trap_pair": (
                                r"Giải xong quên đối chiếu ĐKXĐ<br/>Bỏ $|\ |$ không xét dấu",
                                r"Lọc nghiệm theo <strong>mọi ĐKXĐ</strong><br/>$\sqrt{A^2}=|A|$, xét dấu trước",
                            ),
                            "bullets": [
                                r"Câu phụ rút gọn phải kết hợp ĐKXĐ của bài rút gọn ban đầu!",
                            ],
                        },
                        {
                            "num": 2,
                            "cols": 6,
                            "theme": "trap",
                            "title": "Bẫy 3 & 4: Dấu BPT & 4 bước Viète tham số $m$",
                            "steps": [
                                ("1. $a\\neq 0$", r"Nếu có $m$ ở $x^2$."),
                                ("2. $\\Delta\\ge 0$", r"Phân biệt: $>0$."),
                                ("3. Viète", r"$S=-\frac{b}{a}, P=\frac{c}{a}$."),
                                ("4. Lọc $m$", r"Đối chiếu B1–2!"),
                            ],
                            "sticky": ("BPT", r"Nhân/chia số âm $\longrightarrow$ <strong>đổi chiều ngay lập tức</strong>!"),
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 3,
                            "cols": 7,
                            "theme": "blue",
                            "title": "Bộ câu hỏi phụ sau rút gọn hay thi vào 10",
                            "bullets": [
                                r"<strong>Tính $P$ tại $x=x_0$:</strong> kiểm ĐKXĐ $\to$ rút gọn $x_0$ (nếu chứa căn) $\to$ thay vào $P$.",
                                r"<strong>Tìm $x \in \mathbb{Z}$ để $P \in \mathbb{Z}$:</strong> tách phần nguyên $P = k + \dfrac{c}{\text{mẫu}}$, cho mẫu $\in \text{Ư}(c)$.",
                                r"<strong>GTLN / GTNN:</strong> đánh giá mẫu $>0$, dùng $(\sqrt{x}-a)^2 \ge 0$ hoặc BĐT Cô-si.",
                            ],
                        },
                        {
                            "num": 4,
                            "cols": 5,
                            "theme": "purple",
                            "title": "BĐT Cô-si (AM–GM) 2 số không âm",
                            "formula": r"$a + b \ge 2\sqrt{ab} \ (a, b \ge 0)$",
                            "example": r"$x>0 \Rightarrow x + \dfrac{4}{x} \ge 2\sqrt{4} = 4$ (dấu “$=$” khi $x=2$).",
                            "sticky": ("HỆ QUẢ", r"$x + \frac{k}{x} \ge 2\sqrt{k}$ ($x, k > 0$)."),
                        },
                    ],
                },
                {
                    "weight": "w-1",
                    "cards": [
                        {
                            "num": 5,
                            "cols": 8,
                            "theme": "emerald",
                            "head_pill": "CHIẾN THUẬT HÌNH HỌC",
                            "title": "Sơ đồ 3 ý chuẩn của bài Hình học thi vào 10",
                            "svg": "target_10",
                            "svg_pos": "right",
                            "bullets": [
                                r"<strong>Ý 1 (Ăn trọn điểm):</strong> Chứng minh tứ giác nội tiếp ($90^\circ+90^\circ$ hoặc chung cạnh huyền).",
                                r"<strong>Ý 2 (Thông hiểu):</strong> Đẳng thức tích $MA\cdot MB = MC^2 \to$ tìm <strong>2 $\triangle$ đồng dạng</strong> (g.g).",
                                r"<strong>Ý 3 (Vận dụng):</strong> Thẳng hàng, song song, tiếp tuyến, điểm cố định (khai thác Ý 1 &amp; 2!).",
                            ],
                        },
                        {
                            "num": 6,
                            "cols": 4,
                            "theme": "brand",
                            "title": "Công thức phụ lớp 8",
                            "formula": [
                                r"$(a\pm b)^2 = a^2\pm 2ab + b^2$",
                                r"$a^2 - b^2 = (a-b)(a+b)$",
                            ],
                            "bullets": [
                                r"Hệ thức lượng ($AH^2=HB\cdot HC$) <mark class='hl'>phải chứng minh</mark> qua $\triangle$ đồng dạng!",
                            ],
                        },
                    ],
                },
                {
                    "weight": "w-09",
                    "cards": [
                        {
                            "num": 7,
                            "cols": 12,
                            "theme": "dark",
                            "head_pill": "120 PHÚT CHINH PHỤC",
                            "title": "Chiến thuật phân bổ 120 phút & Quy tắc trình bày không mất điểm oan",
                            "split_left": {
                                "steps": [
                                    ("0–5′", r"Đọc lướt, gạch chân ĐK &amp; đơn vị."),
                                    ("5–75′", r"Ăn chắc câu cơ bản (8đ)."),
                                    ("75–105′", r"Câu phụ rút gọn, Hình ý 3."),
                                    ("105–120′", r"Soát ĐKXĐ, dấu, chữ Vậy."),
                                ],
                            },
                            "split_right": {
                                "bullets": [
                                    r"Mỗi bước hình học luôn có <strong>căn cứ trước, kết quả sau</strong>; vẽ hình bằng compa + thước.",
                                    r"Đủ đơn vị ở mọi số đo; kết thúc mọi ý bằng <mark class='hl'>“Vậy…”</mark>.",
                                ],
                            },
                        },
                    ],
                },
            ],
        },
    ],
}
