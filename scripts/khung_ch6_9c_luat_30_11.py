"""Khung chương VI 9C (Đại số) theo luật 30/11 — bản 03/12/2026.

Thầy chốt 03/12: dựng lại cả 5 phiếu; mỗi đề gốc một lần trong cả chương (ý thấp thành giả thiết hoặc bỏ);
giữ bộ câu đã chọn (chon-cau.json + seed đã sửa), chỉ xếp lại và soạn NB; P1 giữ khuôn không VD (40-60-0).

Mỗi dòng: (mức, số thẻ, nguồn ngắn, xử lý). Mức: NB/TH/VD hoặc "Ví dụ".
"cũ Bn" = số bài trong seed hiện tại (trước dựng lại). "mới" = câu NB tự soạn (mã tu-soan-p<N>-nb<i>).
Chạy: .venv/bin/python scripts/khung_ch6_9c_luat_30_11.py  → in markdown ra stdout (hoặc --ghi).
"""
import sys
from pathlib import Path

RATE = {"lop": {"NB": 1.5, "TH": 6.0, "VD": 12.0}, "btvn": {"NB": 1.3, "TH": 5.2, "VD": 10.4}}
OUT = Path("outputs/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/ke-hoach-refactor-chuong-vi/KHUNG-CHUONG-VI-LUAT-30-11.md")

V = "Ví dụ"
PHIEU = [
    {
        "ten": "Phiếu 1 — Bài 19: phương trình bậc hai, biện luận số nghiệm theo Δ",
        "khuon": "khong_vd (40-60-0)", "moc": {"NB": 40, "TH": 60, "VD": 0}, "quy": 120,
        "lop": [
            (V, 0, "SGK Bài 19 VD1 tr.11", "giữ"),
            ("NB", 1, "cũ B1 (tự soạn)", "giữ: $mx^2+2x+1=0$ có là PT bậc hai? (Đ/S)"),
            ("NB", 1, "cũ B2 (tự soạn)", "giữ: $a$, $c$ trái dấu ⇒ hai nghiệm phân biệt"),
            ("NB", 1, "cũ B3 (SGK 6.41)", "giữ: biểu thức tính Δ"),
            ("NB", 2, "cũ B4", "giữ: đưa về $ax^2+bx+c=0$, đọc hệ số"),
            ("NB", 3, "cũ B5", "giữ: biết Δ, nói số nghiệm"),
            (V, 0, "SGK Bài 19 VD2, VD3", "giữ: PT khuyết $b$, khuyết $c$"),
            ("NB", 1, "cũ B6 (CK2 Phan Đình Phùng ĐN)", "giữ"),
            ("NB", 4, "cũ B7 (GK1 Thạch Bàn, Nghĩa Tân)", "giữ"),
            ("NB", 1, "cũ B8", "giữ: công thức hai nghiệm phân biệt"),
            ("NB", 1, "cũ B9", "giữ: công thức nghiệm kép"),
            ("NB", 1, "cũ B10", "giữ: điều kiện Δ (Đ/S)"),
            ("NB", 1, "cũ B11", "giữ: thay nghiệm vào PT"),
            ("NB", 1, "cũ B12", "giữ: thay giá trị $m$ vào PT"),
            ("NB", 1, "cũ B13", "giữ: PT nào luôn có hai nghiệm phân biệt"),
            ("NB", 1, "cũ B14", "giữ: Δ là bình phương ⇒ luôn có nghiệm"),
            ("NB", 4, "cũ B15 (SGK 6.24)", "giữ: nhẩm nghiệm $a+b+c$, $a-b+c$ (nhận xét, không thành dạng)"),
            ("NB", 2, "mới", "tính Δ của PT có tham số (một câu $b$ chứa $m$, một câu $c$ chứa $m$)"),
            ("NB", 2, "mới", "bình phương cộng số dương: $(m-1)^2+4>0$ với mọi $m$; $m^2+3$ có bằng 0 được không (Đ/S)"),
            ("NB", 2, "mới", "giải bất phương trình bậc nhất ẩn $m$ ($-8m+20>0$; $4m+1<0$) — kiến thức lớp 8"),
            ("NB", 1, "mới", "muốn chứng minh PT luôn có hai nghiệm phân biệt với mọi $m$ thì cần chỉ ra điều gì (trắc nghiệm)"),
            ("NB", 1, "mới", "khai triển $(2m-1)^2$ — hằng đẳng thức lớp 8"),
            (V, 0, "SGK Bài 19 VD5, VD6", "giữ: giải bằng công thức nghiệm"),
            ("TH", 1, "CK2 Hát Môn 25–26 (cũ B16)", "chỉ đề: giải $3x^2-4x+5=0$; bỏ ý a, b [NB]"),
            ("TH", 1, "HK2 Ba Đình 24–25 (cũ B17)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "GK2 Phan Đình Giót 24–25 (cũ B18)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 2, "GK2 Đông Anh 25–26 (cũ B19)", "giữ hai PT, cả hai ý là TH \"giải PT\" (HS tự thấy $a+b+c=0$)"),
            (V, 0, "GK1 Giảng Võ 24–25, GK1 Nguyễn Du 25–26", "giữ: đưa về dạng chuẩn rồi giải"),
            (V, 0, "cũ Ví dụ 5", "giữ: tìm $m$ theo số nghiệm (a, b, c)"),
            ("TH", 1, "CK2 Cầu Diễn 25–26 (cũ B21)", "chỉ đề: tìm $m$ để có hai nghiệm phân biệt"),
            ("TH", 1, "minh hoạ Tam Khương 25–26 (cũ B22)", "chỉ đề: tìm $m$ để vô nghiệm"),
            ("TH", 1, "cũ B23 (chưa có nguồn)", "chỉ ý b: tìm $m$ để có nghiệm kép; bỏ ý a [NB] — tra nguồn khi dựng"),
            (V, 0, "cũ Ví dụ 6", "giữ: biết một nghiệm, tìm $m$"),
            ("TH", 1, "GK2 Phan Đình Giót 24–25 (cũ B24)", "giữ"),
            (V, 0, "HK2 Hai Bà Trưng 24–25", "giữ: chứng minh luôn có hai nghiệm phân biệt"),
            ("TH", 1, "HK2 Xuân Đỉnh 25–26 (cũ B25)", "chỉ đề; bỏ ý a [NB] tính $a\\cdot c$"),
            ("TH", 2, "GK2 Nguyễn Trường Tộ 25–26 (cũ B26)", "giữ hai ý (cùng mức TH)"),
        ],
        "btvn": [
            ("NB", 4, "cũ B27", "giữ"), ("NB", 2, "cũ B28", "giữ"), ("NB", 4, "cũ B29", "giữ"),
            ("NB", 5, "cũ B30", "giữ"), ("NB", 6, "cũ B31", "giữ"), ("NB", 3, "cũ B32", "giữ"),
            ("NB", 2, "cũ B33", "giữ"),
            ("TH", 1, "GK1 Thành Công 25–26 (cũ B20)", "từ lớp xuống BTVN để lớp đủ 12 thẻ TH = 72′"),
            ("TH", 1, "GK2 Ban Mai 25–26 (cũ B34)", "giữ"), ("TH", 1, "GK2 Tây Mỗ 3 25–26 (cũ B35)", "giữ"),
            ("TH", 1, "CK2 Bế Văn Đàn 25–26 (cũ B36)", "giữ (cùng vế trái $x^2+3x+m$ với P2 Bài TH Thái Thịnh, khác đề gốc)"),
            ("TH", 1, "GK2 Ban Mai 25–26 (cũ B37)", "giữ"), ("TH", 1, "GK1 Thạch Bàn 24–25 (cũ B38)", "giữ"),
            ("TH", 1, "GK1 Giảng Võ 24–25 (cũ B39)", "giữ"), ("TH", 1, "cũ B40", "giữ"), ("TH", 1, "cũ B41", "giữ"),
            ("TH", 1, "GK2 Cầu Diễn 25–26 (cũ B42)", "giữ"), ("TH", 1, "thi thử Thanh Oai l1 24–25 (cũ B43)", "giữ"),
        ],
    },
    {
        "ten": "Phiếu 2 — Bài 20: định lí Viète, biểu thức đối xứng, tìm $m$ theo hệ thức đối xứng",
        "khuon": "40-40-20", "moc": {"NB": 40, "TH": 40, "VD": 20}, "quy": 120,
        "lop": [
            (V, 0, "SGK Bài 20 VD1 tr.21", "giữ"),
            ("NB", 1, "cũ B1", "giữ: Δ<0 thì không có tổng, tích (Đ/S)"),
            ("NB", 1, "cũ B2", "giữ: $x_1^2+x_2^2$ theo $S$, $P$"),
            ("NB", 3, "cũ B3 (SGK 6.23)", "giữ"),
            ("NB", 2, "cũ B4 (HK2 Gia Lâm 24–25)", "về đúng đề gốc 2 yêu cầu (chứng minh; tính $x_1+x_2-x_1x_2$), bỏ 3 ý dẫn"),
            ("NB", 1, "cũ B5", "giữ, đổi số (tránh $x^2-2x+m$ của P5 BTVN)"),
            ("NB", 3, "cũ B6", "giữ: biết một nghiệm, dùng tổng tìm nghiệm kia"),
            ("NB", 1, "cũ B7", "giữ: $(x_1-x_2)^2$ theo $S$, $P$"),
            ("NB", 1, "cũ B8", "giữ: $x_1^3+x_2^3$ theo $S$, $P$"),
            ("NB", 1, "cũ B9", "giữ: quy đồng $\\frac{x_1}{x_2}+\\frac{x_2}{x_1}$ (công thức tổng quát)"),
            ("NB", 1, "cũ B10", "giữ: điều kiện cần đặt khi tìm $m$"),
            ("NB", 1, "cũ B11", "giữ: quy đồng $\\frac1{x_1-4}+\\frac1{x_2-4}$"),
            ("NB", 4, "cũ B12", "giữ"),
            ("NB", 2, "cũ B13", "giữ"),
            ("NB", 2, "mới (thay cũ B14 cắt vụn)", "viết $S$, $P$ theo $m$ cho một PT có tham số"),
            ("NB", 1, "mới", "$\\frac1{x_1}+\\frac1{x_2}=\\frac SP$ (trắc nghiệm)"),
            ("NB", 1, "mới", "hai nghiệm khác 0 khi nào ($P\\ne0$) — Đ/S"),
            ("NB", 1, "mới", "giải PT bậc hai ẩn $m$ (kiến thức P1)"),
            ("NB", 1, "mới", "đối chiếu điều kiện: $m\\le\\frac94$, tìm được $m=3$, $m=-2$, giữ giá trị nào"),
            ("NB", 1, "mới", "tìm nghiệm còn lại bằng tích $P$"),
            ("NB", 1, "mới", "Đ/S: mọi PT bậc hai đều có $x_1+x_2=-\\frac ba$ (sai: cần có nghiệm)"),
            ("NB", 1, "mới", "hệ số $a$ chứa $m$: cần $a\\ne0$ trước khi dùng Viète"),
            ("NB", 1, "mới", "Đ/S: $x_1^2+x_2^2\\ge0$ nên hệ thức $x_1^2+x_2^2=-3$ không xảy ra"),
            (V, 0, "SGK Bài 20 VD1 tr.28, 6.35", "giữ: tổng bình phương"),
            ("TH", 1, "GK2 Cổ Đông 24–25 (cũ B15)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "HK2 Thăng Long 25–26 (cũ B16)", "giữ"),
            (V, 0, "minh hoạ Lý Thường Kiệt 25–26", "giữ: biểu thức chứa phân thức"),
            ("TH", 1, "thi thử Cầu Giấy l1 25–26 (cũ B17)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "HK2 Ba Đình 24–25 (cũ B18)", "chỉ đề; bỏ ý a [NB]"),
            (V, 0, "minh hoạ Nguyễn Trường Tộ 25–26", "giữ"),
            ("TH", 1, "minh hoạ Thái Thịnh 25–26 (cũ B19)", "giữ"),
            (V, 0, "minh hoạ Quang Trung 25–26", "giữ: tổng lập phương"),
            ("TH", 1, "minh hoạ Thái Thịnh 25–26 (cũ B20)", "giữ"),
            (V, 0, "HK2 Phúc Đồng 24–25", "giữ: biết một nghiệm, tính biểu thức"),
            ("TH", 1, "minh hoạ Sở HN (cũ B21)", "giữ"),
            (V, 0, "minh hoạ Bế Văn Đàn 25–26", "giữ: tìm $m$ theo hệ thức đối xứng (ví dụ cho dạng VD)"),
            ("TH", 1, "HK2 Thái Thịnh 25–26 (cũ B22)", "chỉ đề; bỏ ý a [NB]"),
            ("VD", 1, "HK2 Hoài Đức 24–25 (cũ B23)", "chỉ đề; bỏ ý a [NB]; HS tự đặt điều kiện"),
            ("VD", 1, "HK2 Lômônôxốp 24–25 (cũ B24)", "chỉ đề; bỏ ý a [NB]"),
        ],
        "btvn": [
            ("NB", 1, "cũ B25", "giữ"), ("NB", 1, "cũ B26", "giữ"), ("NB", 3, "cũ B27", "giữ"),
            ("NB", 2, "cũ B28", "giữ"), ("NB", 2, "cũ B29", "giữ"), ("NB", 1, "cũ B30", "giữ"),
            ("NB", 2, "cũ B31", "giữ"), ("NB", 2, "cũ B32", "giữ"), ("NB", 2, "cũ B33", "giữ"),
            ("NB", 3, "cũ B34", "giữ"), ("NB", 1, "cũ B35", "giữ"),
            ("NB", 2, "mới (thay cũ B36 cắt vụn)", "viết $S$, $P$ theo $m$; điều kiện có hai nghiệm phân biệt (PT khác)"),
            ("TH", 1, "HK2 Chu Văn An ĐN 25–26 (cũ B37)", "giữ"), ("TH", 1, "thi thử Thái Thịnh 26–27 (cũ B38)", "giữ"),
            ("TH", 1, "GK2 Nguyễn Du 24–25 (cũ B39)", "giữ"), ("TH", 1, "minh hoạ Tô Vĩnh Diện 25–26 (cũ B40)", "giữ"),
            ("TH", 1, "HK2 Phúc Lợi 24–25 (cũ B41)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "thi thử Thọ Lộc l3 25–26 (cũ B42)", "giữ"), ("TH", 1, "HK2 Đại Áng 25–26 (cũ B43)", "giữ"),
            ("TH", 1, "GK2 Đông Anh 25–26 (cũ B44)", "giữ"),
            ("VD", 1, "GK2 Mai Dịch 24–25 (cũ B45)", "chỉ đề; bỏ ý a [NB]"),
            ("VD", 1, "thi thử Thanh Oai l2 25–26 (cũ B46)", "chỉ đề; bỏ ý a [NB]"),
        ],
    },
    {
        "ten": "Phiếu 3 — Bài 20 (tiếp): biểu thức không đối xứng, tìm $m$ theo hệ thức không đối xứng",
        "khuon": "40-40-20", "moc": {"NB": 40, "TH": 40, "VD": 20}, "quy": 120,
        "lop": [
            ("NB", 2, "mới (thay cũ B1, B2 cắt từ Ví dụ 1)", "tổng quát: kết hợp $x_1+x_2=S$ với $ax_1+bx_2=c$ thành hệ; tìm được $x_1$, $x_2$ thì thay vào tích để tìm $m$"),
            ("NB", 1, "cũ B3", "giữ: sau khi tìm $m$ phải đối chiếu điều kiện Δ (Đ/S)"),
            ("NB", 2, "cũ B4 (SGK 1.7, 1.6)", "giữ: giải hệ hai PT bậc nhất — kiến thức chương I (Thầy dặn)"),
            ("NB", 1, "mới", "giải thêm một hệ dạng $\\begin{cases}x_1+x_2=S\\\\x_1-2x_2=c\\end{cases}$ bằng chữ số cụ thể"),
            ("NB", 2, "mới (thay cũ B5 cắt vụn)", "tổng quát: $x_1=kx_2$ và $x_1+x_2=S$ ⇒ $x_2=\\frac S{k+1}$"),
            ("NB", 1, "cũ B9", "giữ: $|x_2|$ khi $x_2<0$"),
            ("NB", 1, "mới", "định nghĩa $|a|$ (hai trường hợp)"),
            ("NB", 1, "cũ B10", "giữ: thay ngược $4=x_1+x_2$"),
            ("NB", 1, "cũ B11", "giữ: $a\\cdot c<0$, $x_1>x_2$ ⇒ $x_1>0>x_2$"),
            ("NB", 1, "cũ B12", "giữ (Đ/S tổng hai nghiệm)"),
            ("NB", 4, "cũ B13", "giữ, đổi số (đang trùng PT với B11, B12)"),
            ("NB", 3, "cũ B14", "giữ"),
            ("NB", 2, "mới", "thay ngược: $x_1$ là nghiệm của $x^2-5x+3=0$ thì $x_1^2=\\ldots$; $5x_1-3=\\ldots$"),
            ("NB", 1, "mới", "$x_1>x_2$ thì $x_1-x_2=\\sqrt{(x_1-x_2)^2}$"),
            ("NB", 2, "mới", "giải PT bậc hai ẩn $m$ rồi đối chiếu điều kiện"),
            ("NB", 1, "mới", "Đ/S: $x_1-2x_2=1$ là hệ thức đối xứng (sai)"),
            ("NB", 1, "mới", "đặt nhân tử chung $x_1^2-x_1x_2=x_1(x_1-x_2)$"),
            ("NB", 1, "mới", "ôn P2: viết $S$, $P$ theo $m$ (PT khác các bài trong phiếu)"),
            ("NB", 1, "mới", "bình phương hai vế: $x_1-x_2=4$ ⇒ $(x_1-x_2)^2=16$, rồi viết theo $S$, $P$"),
            ("NB", 1, "mới", "khai triển $x_1(x_1-2)+x_2(x_2-2)$ — kiến thức lớp 8"),
            ("NB", 1, "mới", "Đ/S: từ $x_1+x_2=S$ suy ra $x_1=S-x_2$"),
            (V, 0, "cũ Ví dụ 1", "giữ: hệ thức bậc nhất $ax_1+bx_2=c$"),
            ("TH", 1, "GK2 Ba Đình 24–25 (cũ B6)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "GK2 Mai Dịch 25–26 (cũ B7)", "chỉ đề; bỏ ý a [NB]"),
            (V, 0, "tài liệu Viète Dạng 2 Bài 2", "giữ: hệ thức tỉ lệ $x_1=kx_2$"),
            ("TH", 1, "thi thử Quốc Oai l1 24–25 (cũ B8)", "chỉ ý c; bỏ ý a, b [NB]"),
            ("TH", 1, "GK2 Cầu Giấy 24–25 (cũ BTVN B32)", "từ BTVN lên lớp để đủ 8 thẻ TH"),
            (V, 0, "HK2 Văn Điển 24–25", "giữ: thay ngược tổng, tích vào biểu thức"),
            ("TH", 1, "HK2 Phúc Đồng 25–26 (cũ B16)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "GK2 Trưng Vương 25–26 (cũ B17)", "chỉ đề; bỏ ý a [NB]"),
            (V, 0, "tài liệu Viète Dạng 5 Bài 10", "giữ: biểu thức chứa giá trị tuyệt đối"),
            ("TH", 1, "thi thử Cụm trường 26–27 (cũ B18)", "chỉ đề; bỏ ý a [NB]"),
            (V, 0, "thi thử Thọ Lộc l5 25–26", "giữ: tìm $m$ bằng thay ngược (ví dụ cho dạng VD)"),
            ("TH", 1, "đề luyện số 8 Mathtech (cũ B19)", "chỉ ý c; bỏ ý a, b [NB]"),
            ("VD", 1, "tuyển sinh 10 Hà Nội 25–26 (cũ B20)", "giữ"),
            ("VD", 1, "tuyển sinh 10 Hà Nội 26–27 (cũ B21)", "giữ"),
        ],
        "btvn": [
            ("NB", 1, "cũ B22", "giữ"), ("NB", 1, "cũ B23", "giữ"),
            ("NB", 3, "cũ B24", "viết lại tổng quát (đang cắt bước một bài $x_1=2x_2$)"),
            ("NB", 7, "cũ B25", "viết lại tổng quát (đang \"thực hiện từng bước\")"),
            ("NB", 6, "cũ B26", "viết lại, đổi PT (đang trùng $x^2-3x+m+1$ với B22)"),
            ("NB", 2, "cũ B27", "giữ, đổi số (trùng PT với Bài 11 trên lớp)"),
            ("NB", 6, "cũ B28", "viết lại tổng quát"),
            ("TH", 1, "đề luyện số 17 (cũ B29)", "giữ"), ("TH", 1, "HK2 Phúc Đồng 901 24–25 (cũ B30)", "giữ"),
            ("TH", 1, "đề luyện số 20 (cũ B31)", "giữ"), ("TH", 1, "HK2 Trưng Vương 25–26 (cũ B33)", "giữ"),
            ("VD", 1, "tài liệu Viète Dạng 1 Bài 18 (`tl-viete-24-tr4`)", "THAY cũ B34 (`tl-viete-19-tr4` = đề Hà Đông, trùng P5); SymPy: $m<\\frac76$, ra $m=-4$ (loại $m=2$)"),
            ("VD", 1, "tài liệu Viète Dạng 2 (cũ B35)", "giữ"), ("VD", 1, "tài liệu Viète Dạng 1 (cũ B36)", "giữ"),
        ],
        "them": "Bài làm thêm cũ B37–B44 giữ nguyên (ngoài giờ, không tính phút); B42 bỏ ý a [NB].",
    },
    {
        "ten": "Phiếu 4 — Bài 21: giải bài toán bằng cách lập phương trình",
        "khuon": "40-40-20", "moc": {"NB": 40, "TH": 40, "VD": 20}, "quy": 120,
        "lop": [
            ("NB", 1, "mới", "sắp xếp các bước giải bài toán bằng cách lập phương trình"),
            ("NB", 2, "mới", "điều kiện của ẩn: chiều rộng $x>0$; số xe $x\\in\\mathbb N^*$ (Đ/S)"),
            ("NB", 2, "mới", "chu vi, diện tích hình chữ nhật viết theo $x$"),
            ("NB", 1, "cũ B2", "giữ: thời gian = khối lượng : năng suất"),
            ("NB", 1, "cũ B3", "giữ: $A$ tấn chia đều $k$ xe (đã tổng quát)"),
            ("NB", 1, "cũ B4", "giữ"),
            ("NB", 2, "cũ B5", "giữ"),
            ("NB", 1, "mới", "điều kiện xác định của PT chứa ẩn ở mẫu"),
            ("NB", 1, "cũ B1", "giữ: nhân hai vế với mẫu chung"),
            ("NB", 2, "mới", "giải PT bậc hai thu được rồi loại nghiệm không thoả điều kiện"),
            ("NB", 1, "cũ B9", "giữ: $t=\\frac sv$"),
            ("NB", 1, "cũ B11", "giữ: vận tốc xuôi, ngược dòng (Đ/S)"),
            ("NB", 1, "mới", "thời gian đi + thời gian nghỉ + thời gian về = tổng thời gian"),
            ("NB", 1, "cũ B10", "giữ: làm một mình $t$ giờ ⇒ 1 giờ làm $\\frac1t$"),
            ("NB", 1, "mới", "làm chung: $\\frac1x+\\frac1y=\\frac1t$"),
            ("NB", 1, "cũ B12", "giữ (Đ/S hai vòi)"),
            ("NB", 5, "cũ B13", "giữ: đổi phút ra giờ"),
            ("NB", 7, "cũ B14", "giữ: viết đại lượng theo $x$"),
            (V, 0, "SGK Bài 21 VD1", "giữ: hình chữ nhật"),
            ("TH", 1, "SGK 6.15 (cũ B6)", "chỉ đề; bỏ ý a, b [NB]"),
            (V, 0, "minh hoạ Đống Đa đề 14 (Thái Thịnh)", "giữ: năng suất"),
            ("TH", 1, "minh hoạ Sở HN (cũ B7)", "chỉ đề; bỏ ý a, b [NB]"),
            (V, 0, "SGK Bài 21 Luyện tập", "giữ: chở hàng"),
            ("TH", 1, "GK2 Ba Đình 24–25 (cũ B8)", "giữ"),
            (V, 0, "SGK Bài 21 VD2", "giữ: chuyển động"),
            ("TH", 1, "minh hoạ Đống Đa đề 18 (cũ B15)", "chỉ đề; bỏ ý a, b [NB]"),
            ("TH", 1, "SGK 6.31 (cũ B16)", "chỉ đề; bỏ ý a [NB]"),
            (V, 0, "GK1 Nguyễn Bỉnh Khiêm 25–26", "giữ"),
            ("TH", 1, "GK2 Nguyễn Du 24–25 (cũ B17)", "chỉ đề; bỏ ý a [NB]"),
            ("TH", 1, "HK2 Lômônôxốp 25–26 (cũ B18)", "giữ"),
            (V, 0, "HK1 Cầu Diễn 25–26", "giữ: làm chung, làm riêng (ví dụ cho dạng VD)"),
            ("TH", 1, "thi thử Ứng Hòa l3 24–25 (cũ B19)", "chỉ đề; bỏ ý a, b [NB]"),
            (V, 0, "GK2 Lê Ngọc Hân 25–26", "giữ: hai giai đoạn (ví dụ cho dạng VD)"),
            ("VD", 1, "thi thử Quốc Oai l2 24–25 (cũ B20)", "giữ"),
            ("VD", 1, "thi thử Tự Lập 25–26 (cũ B21)", "giữ"),
        ],
        "btvn": [
            ("NB", 1, "cũ B22", "giữ"), ("NB", 1, "cũ B23", "giữ"), ("NB", 1, "cũ B24", "giữ"),
            ("NB", 1, "cũ B25", "giữ"), ("NB", 4, "cũ B26", "giữ"), ("NB", 9, "cũ B27", "giữ"),
            ("NB", 9, "cũ B28", "giữ"),
            ("TH", 1, "SGK 6.13 (cũ B29)", "giữ; sửa `dang_id` NB2+TH1 → một mã"),
            ("TH", 1, "SGK 6.28 (cũ B30)", "như trên"), ("TH", 1, "minh hoạ Đống Đa đề 03 (cũ B31)", "như trên"),
            ("TH", 1, "GK1 Sơn Đồng 24–25 (cũ B32)", "như trên"), ("TH", 1, "minh hoạ Đống Đa đề 11 (cũ B33)", "như trên"),
            ("TH", 1, "HK2 Thái Thịnh 25–26 (cũ B34)", "như trên"), ("TH", 1, "minh hoạ Đống Đa đề 15 (cũ B35)", "như trên"),
            ("TH", 1, "GK2 Tây Mỗ 3 25–26 (cũ B36)", "như trên"),
            ("VD", 1, "thi thử Thọ Lộc l5 25–26 (cũ B37)", "giữ; sửa `dang_id`"),
            ("VD", 1, "minh hoạ Đống Đa đề 07 (cũ B38)", "giữ; sửa `dang_id`"),
        ],
    },
    {
        "ten": "Phiếu 5 — Luyện tập chung, bài tập cuối chương VI + kiểm tra chương 90′",
        "khuon": "40-40-20", "moc": {"NB": 40, "TH": 40, "VD": 20}, "quy": 57,
        "lop": [
            ("NB", 1, "cũ B1 (SGK 6.42)", "giữ"),
            ("NB", 1, "cũ B2", "giữ: khai triển $(x_1+x_2)^2$"),
            ("NB", 1, "cũ B3", "giữ"),
            ("NB", 2, "mới (thay cũ B5 cắt vụn)", "Δ là bình phương ⇒ luôn có nghiệm; viết $S$, $P$ theo $m$ (PT khác)"),
            ("NB", 1, "cũ B8 (SGK 6.44)", "giữ"),
            ("NB", 1, "cũ B9", "giữ: tiền lãi sau 1 năm"),
            ("NB", 2, "cũ B10", "giữ"),
            ("NB", 1, "mới", "ôn: bốn trường hợp của Δ"),
            ("NB", 1, "mới", "ôn: $x_1^2+x_2^2$ theo $S$, $P$ (đổi hình thức so với P2)"),
            ("NB", 1, "mới", "ôn: hệ thức bậc nhất thì kết hợp tổng lập hệ"),
            ("NB", 1, "mới", "ôn: thay ngược tổng, tích"),
            ("NB", 1, "mới", "ôn: các bước giải bài toán bằng cách lập PT"),
            ("NB", 1, "mới", "ôn: đối chiếu điều kiện với nghiệm của bài toán thực tế"),
            (V, 0, "minh hoạ Đống Đa đề 18", "giữ"),
            ("TH", 2, "GK2 Đức Giang 25–26 (cũ B6)", "giữ hai ý (cùng mức TH)"),
            (V, 0, "HK2 Nghĩa Tân 25–26", "giữ: biểu thức không đối xứng"),
            ("TH", 1, "GK2 Lê Ngọc Hân 24–25 (cũ B7)", "chỉ đề; bỏ ý a, b [NB]"),
            (V, 0, "SGK Bài 21 HĐ1–HĐ3", "giữ: lãi kép"),
            ("TH", 1, "SGK 6.51 (cũ B11)", "chỉ đề; bỏ ý a, b [NB]"),
            (V, 0, "HK2 Lê Hồng Phong (Hà Đông) 25–26", "giữ: tìm $m$ tổng hợp (ví dụ cho dạng VD)"),
            ("VD", 1, "HK2 Hà Đông 24–25 (cũ B12)", "giữ"),
        ],
        "btvn": [
            ("NB", 2, "cũ B13", "giữ"), ("NB", 2, "cũ B14", "giữ"), ("NB", 2, "cũ B15", "giữ"),
            ("NB", 2, "cũ B16", "viết lại tổng quát"), ("NB", 3, "cũ B17", "viết lại tổng quát"),
            ("NB", 3, "cũ B18", "viết lại tổng quát"), ("NB", 2, "cũ B19", "rút 6 → 2 ý: đổi phút ra giờ"),
            ("NB", 2, "cũ B20", "rút 6 → 2 ý, tổng quát"),
            ("TH", 2, "GK2 Cầu Diễn 25–26 (cũ lớp B4)", "từ lớp xuống, về đúng đề gốc \"giải các PT\" (bỏ 3 ý dẫn)"),
            ("TH", 1, "GK1 Ngô Sỹ Liên 24–25 (cũ B21)", "giữ"), ("TH", 1, "minh hoạ Đống Đa đề 16 (cũ B22)", "giữ"),
            ("TH", 1, "đề luyện số 23 (cũ B23)", "giữ"), ("TH", 1, "HK2 Nguyễn Du 25–26 (cũ B24)", "giữ"),
            ("TH", 1, "minh hoạ Phương Mai 25–26 (cũ B25)", "giữ"), ("TH", 1, "đề luyện số 5 (cũ B26)", "giữ"),
            ("TH", 1, "GK2 Nghĩa Tân 24–25 (cũ B27)", "giữ"), ("TH", 1, "SGK 6.52 (cũ B28)", "giữ"),
            ("VD", 1, "GK2 Nghĩa Tân 24–25 (cũ B29)", "giữ"), ("VD", 1, "GK2 Tây Mỗ 3 25–26 (cũ B30)", "giữ"),
        ],
        "kt": "Đề kiểm tra chương VI (90′, `theme: de_thi`) giữ nguyên — đề thi đứng ngoài luật 30/11. Máy đã so: không PT nào của đề KT trùng phiếu.",
    },
]


def phut(rows, tier):
    t = {"NB": 0.0, "TH": 0.0, "VD": 0.0}
    n = {"NB": 0, "TH": 0, "VD": 0}
    for muc, the, *_ in rows:
        if muc in t:
            t[muc] += the * RATE[tier][muc]
            n[muc] += the
    return n, t


def bang(rows, start=1):
    out = ["| Vị trí | Mức | Thẻ | Đề gốc | Xử lý |", "|---|---|---|---|---|"]
    b, v = start, 1
    for muc, the, nguon, xl in rows:
        if muc == V:
            out.append(f"| Ví dụ {v} | mẫu | – | {nguon} | {xl} |")
            v += 1
        else:
            out.append(f"| Bài {b} | {muc} | {the} | {nguon} | {xl} |")
            b += 1
    return out, b


def check_thu_tu(rows):
    order = {"NB": 1, "TH": 2, "VD": 3}
    lv = [order[m] for m, *_ in rows if m in order]
    return all(a <= b for a, b in zip(lv, lv[1:]))


def main():
    L = ["# Khung chương VI 9C (Đại số) theo luật 30/11 — bản 03/12/2026, chờ Thầy duyệt", "",
         "Sinh bởi `scripts/khung_ch6_9c_luat_30_11.py`. Thầy chốt 03/12: dựng lại cả 5 phiếu; mỗi đề gốc một lần "
         "trong cả chương (ý thấp của đề gốc thành giả thiết hoặc bỏ); giữ bộ câu đã chọn, chỉ xếp lại và soạn NB; "
         "phiếu 1 giữ khuôn không VD.", "",
         "Luật áp: hết NB → hết TH → VD; mỗi bài một mức; TH và VD chỉ có đề; điền khuyết chỉ ở ví dụ; "
         "NB là câu nhắc kiến thức tổng quát, không cắt bước của bài sau. Phút/thẻ: lớp NB 1,5 · TH 6 · VD 12; "
         "BTVN NB 1,3 · TH 5,2 · VD 10,4. Quỹ: lớp 120′ (phiếu 5: 57′ vì có KT 90′), BTVN 90′, ví dụ ≤ 45′ "
         "(ví dụ giữ như bản đã duyệt). \"Mới\" = câu NB tự soạn, nội dung câu viết ở bước thuyết minh.", ""]
    tong = []
    for i, p in enumerate(PHIEU, 1):
        nl, tl = phut(p["lop"], "lop")
        nb, tb = phut(p["btvn"], "btvn")
        sl, sb = sum(tl.values()), sum(tb.values())
        ti = {k: round(100 * tl[k] / sl) for k in tl}
        moi = sum(r[1] for r in p["lop"] + p["btvn"] if r[2].startswith("mới"))
        L += [f"## {p['ten']}", "",
              f"Khuôn {p['khuon']} · **lớp {sl:g}′ / {p['quy']}′** (NB {nl['NB']} thẻ, TH {nl['TH']}, VD {nl['VD']}; "
              f"tỉ lệ phút {ti['NB']}-{ti['TH']}-{ti['VD']}) · **BTVN {sb:.1f}′ / 90′** "
              f"(NB {nb['NB']}, TH {nb['TH']}, VD {nb['VD']}) · NB tự soạn: {moi} thẻ", "",
              "**Trên lớp**", ""]
        t, nxt = bang(p["lop"])
        L += t + ["", "**BTVN**", ""]
        t, _ = bang(p["btvn"], nxt)
        L += t + [""]
        for k in ("them", "kt"):
            if p.get(k):
                L += [p[k], ""]
        assert check_thu_tu(p["lop"]) and check_thu_tu(p["btvn"]), p["ten"]
        lech = [k for k in ti if abs(ti[k] - p["moc"][k]) > 10]
        tong.append((i, sl, p["quy"], ti, sb, moi, lech))
    L += ["## Tổng hợp", "", "| Phiếu | Lớp | Tỉ lệ phút lớp | BTVN | NB tự soạn | Lệch mốc > 10 điểm |", "|---|---|---|---|---|---|"]
    for i, sl, q, ti, sb, moi, lech in tong:
        L.append(f"| {i} | {sl:g}′/{q}′ | {ti['NB']}-{ti['TH']}-{ti['VD']} | {sb:.1f}′ | {moi} | {', '.join(lech) or 'không'} |")
    L += ["", "## Còn lại sau khi Thầy duyệt khung", "",
          "1. Thuyết minh: bật `luat_30_11` (TM + từng phiếu), mỗi dòng một mức, mỗi bài một dòng; viết nguyên văn câu NB tự soạn "
          "(Gemini viết, Claude soát, kiểm số SymPy); build PDF thuyết minh.",
          "2. Dựng từng phiếu theo lịch dạy, mỗi phiên một phiếu: 6.1 (tuần 26, 07–13/12) → 6.2 → 6.3 → 6.4 → 6.5. "
          "Sao lưu seed cũ vào `storage/thung-rac/` trước khi ghi; `validate` sạch → `build` → soi PDF → Thầy duyệt → đè Drive giữ ID.",
          "3. Chạy lại máy kiểm trùng PT toàn chương sau khi soạn câu NB mới (số liệu NB không trùng bài nào)."]
    text = "\n".join(L) + "\n"
    if "--ghi" in sys.argv:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(text, encoding="utf-8")
        print("Đã ghi", OUT)
    else:
        print(text)


if __name__ == "__main__":
    main()
