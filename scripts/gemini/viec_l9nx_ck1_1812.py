#!/usr/bin/env python3
"""6 việc Gemini: sửa 6 đề CK1 Toán 9 theo nhận xét duyệt 18/12/2026 (tab "Đề thi HK1").

Nhận xét (đề chính thức 1, Thầy đồng ý theo hết) và quét lỗi tương tự sang 5 đề còn lại:
  - Bài I ý 2 rút gọn phải có 3 phân thức (form đề Sở); ý 3 không nhân hai biểu thức giống nhau.
  - Bài II: ý 1 giải PT 0,5đ; lập hệ 1,0đ; có CẢ bài lập phương trình VÀ bài lập hệ.
    Khung mới (vẫn đúng "Câu II gồm 02 ý" của CV 6950):
      1) (1,0) a) giải PT 0,5 · b) giải BPT 0,5
      2) (2,0) a) lập PT 1,0 · b) lập hệ 1,0
  - Bài III: ý 2 chỉ 0,5đ ⇒ 1) 1,0 · 2) 0,5; đề chính thức dùng bài lượng giác thực tế.
  - Bài V (CT1) gập tôn: trả về nguyên văn Dịch Vọng + hình minh hoạ rõ cách gập.

    python3 scripts/gemini/viec_l9nx_ck1_1812.py
    python3 scripts/gemini/tho.py --mot l9nx-ct1   (… từng id)
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HANG_DOI = REPO / "storage/gemini/hang-doi"
BG = "inputs/refs/ngan-hang-sheet/lop-9/ck1/ban-ghi"
TEP = "storage/gemini/tep/l9nx"
SEEDS = "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1"

GIU_I = "GIỮ NGUYÊN Bài I của đề cũ (đã có 3 phân thức): chép lại y nguyên `statement` và 3 lời giải từ file đề cũ (chỉ sửa lỗi chính tả nếu có)."


def thay_I(src, mo_ta):
    return (f"THAY Bài I bằng bài của đề thật `{src}` (file `{src}.json`, ảnh trang đề + hướng dẫn chấm `{src}-trang-*.png`): {mo_ta} "
            "Chép NGUYÊN VĂN lời đề và số liệu từ ảnh đề gốc (được đổi tên ý a) b) c) thành 1) 2) 3)). Lời giải viết theo hướng dẫn chấm gốc "
            "nếu có, theo nhịp đi thi.")


SPEC = {
    "ct1": dict(
        ten="Đề chính thức 1", de="de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1.json", mt="ma-tran-va-dap-an-ck1-chinh-thuc-so-1.json",
        nguon=["l9-ck1-2526-mariecurie", "l9-ck1-2425-nhattan", "l9-ck1-2526-ngogiatu", "l9-ck1-2526-taquangbuu", "l9-ck1-2425-chuongmy", "l9-ck1-2526-dichvong"],
        bai1=thay_I("l9-ck1-2526-mariecurie", "A = (√x − 1)/√x, B = 2√x/(√x + 3) + √x/(√x − 3) + 2x/(9 − x) với x > 0, x ≠ 9; 1) tính A khi x = 25 (0,5đ); 2) chứng minh B = √x/(√x + 3) (1,0đ); 3) tìm các giá trị nguyên của x để P < 1/3 với P = A·B (0,5đ). Đáp số đã kiểm: A = 4/5; x ∈ {1; 2; …; 8}. Nguồn ghi: \"Trường Marie Curie (25–26)\"."),
        ii1a="Giải phương trình $\\dfrac{2}{x-3} + \\dfrac{3}{x+3} = \\dfrac{3x+5}{x^2-9}$ (đề thật `l9-ck1-2425-nhattan` câu 1a; đáp số x = 4). Nguồn ghi: \"THCS Nhật Tân (24–25)\".",
        ii1b="Giải bất phương trình $\\dfrac{x+3}{4} - \\dfrac{x}{6} < 1$ (đề thật `l9-ck1-2526-ngogiatu` câu 1.2; đáp số x < 3). Nguồn ghi: \"THCS Ngô Gia Tự (25–26)\".",
        ii2a="Bài lập PHƯƠNG TRÌNH: chép nguyên văn bài bác Mai đi ô tô Mộc Châu – Hà Nội (60 km/h, về 50 km/h, lúc đi ít hơn lúc về 40 phút; tính quãng đường) của đề thật `l9-ck1-2425-nhattan` câu 2.1. Gọi quãng đường là x (km), lập PT x/50 − x/60 = 2/3; đáp số 200 km. Nguồn ghi: \"THCS Nhật Tân (24–25)\".",
        ii2b="Bài lập HỆ phương trình: THAY bài thuê xe 510 người của đề cũ (bản đã bị sửa số, không đúng nguyên văn) bằng NGUYÊN VĂN Bài III đề thật Dịch Vọng (file `l9-ck1-2526-dichvong.pdf`, trang 1): 615 người, thuê 15 xe gồm loại 45 chỗ và 30 chỗ, các xe không còn chỗ trống. Đáp số: 11 xe 45 chỗ, 4 xe 30 chỗ. Nguồn ghi: \"THCS Dịch Vọng (25–26)\".",
        iii="THAY bài khăn trải bàn (hình vành khuyên) bằng BÀI TOÁN LƯỢNG GIÁC thực tế, hai ý độc lập, chép nguyên văn từ hai đề thật:\n"
            "  - ý 1) (1,0 điểm): đề thật `l9-ck1-2526-taquangbuu` câu 4.1 (người cao đến tầm mắt 1,6 m, đứng cách cây 5 m, góc nâng 40°; tính chiều cao cây, làm tròn đến hàng phần mười). Đáp số đã kiểm: 5·tan 40° + 1,6 ≈ 5,8 m.\n"
            "  - ý 2) (0,5 điểm): đề thật `l9-ck1-2425-chuongmy` câu 4.1 (cây tre gãy gập, ngọn chạm đất tạo với mặt đất góc 30°, khoảng cách ngọn đến gốc 8 m; tính chiều cao cây tre khi chưa gãy, làm tròn đến chữ số thập phân thứ nhất). Đáp số đã kiểm: 8·tan 30° + 8/cos 30° ≈ 13,9 m.\n"
            "  `dan` để chuỗi rỗng (hai ý độc lập). `tikz_1`: hình người quan sát và cây (tam giác vuông, góc nâng 40°, đoạn 5 m, 1,6 m). `tikz_2`: hình cây tre gãy (tam giác vuông, góc 30°, cạnh đáy 8 m). Nguồn ghi: \"Trường Tạ Quang Bửu (25–26)\" và \"Phòng GD Chương Mỹ (24–25)\".",
        bai5="THAY Bài V bằng NGUYÊN VĂN Bài V đề thật Dịch Vọng (file `l9-ck1-2526-dichvong.pdf`, trang 2): \"Bác Ba có một tấm tôn phẳng dài, bề ngang (chiều rộng) của tấm tôn là 60 cm. Bác muốn uốn tấm tôn này thành một cái máng dẫn nước hình chữ nhật (như hình vẽ) bằng cách bẻ gập hai bên mép lên vuông góc với đáy. …\" Viết `statement` (mở đầu `\\textbf{(0,5 điểm)} `, KHÔNG chèn TikZ — hình do người khác vẽ), `dap_an` (một chuỗi mở đầu `\\textbf{(0,5đ)} [[br]] `, gọi x là chiều cao mép gập, 0 < x < 30, S = x(60 − 2x) ≤ 450, x = 15 cm, hai mốc 0,25đ). Nguồn ghi: \"THCS Dịch Vọng (25–26)\".",
    ),
    "ct2": dict(
        ten="Đề chính thức 2", de="de-kiem-tra-cuoi-ki-1-chinh-thuc-so-2.json", mt="ma-tran-va-dap-an-ck1-chinh-thuc-so-2.json",
        nguon=["l9-ck1-2526-nguyentruongto", "l9-ck1-2526-hoangliet", "l9-ck1-2526-phucdong", "l9-ck1-2526-trungvuong", "l9-ck1-2526-dongda"],
        bai1=thay_I("l9-ck1-2526-nguyentruongto", "A = (2√x − 1)/(√x + 1), B = (2√x + 5)/(√x + 1) − √x/(√x − 1) + 6/(x − 1) với x ≥ 0, x ≠ 1; 1) tính A tại x = 4; 2) chứng minh B = (√x + 1)/(√x − 1); 3) đặt P = A·B, tìm x để P = 9/4. Đáp số đã kiểm: A = 1; x = 25. Nguồn ghi: \"THCS Nguyễn Trường Tộ (25–26)\"."),
        ii1a="Giải phương trình $(x + 5)(3x - 9) = 0$ (đề thật `l9-ck1-2526-hoangliet` câu 1.1; x = −5 hoặc x = 3). Nguồn ghi: \"THCS Hoàng Liệt (25–26)\".",
        ii1b="GIỮ bất phương trình cũ $3x - 4 < 5(x-2)$ (nguồn cũ THCS Phúc Đồng (25–26)), chỉ chia lại mốc điểm còn 0,5đ.",
        ii2a="Bài lập PHƯƠNG TRÌNH: chép nguyên văn đề thật `l9-ck1-2526-phucdong` câu 3.1 (xe đạp A→B 15 km/h, về 12 km/h, thời gian về nhiều hơn 45 phút; tính quãng đường AB). Đáp số 45 km. Nguồn ghi: \"THCS Phúc Đồng (25–26)\".",
        ii2b="Bài lập HỆ phương trình: GIỮ bài hai tổ công nhân làm chung đoạn đường 12 ngày của đề cũ (THCS Trưng Vương (25–26)), chia lại mốc điểm còn 1,0đ.",
        iii="Bài lượng giác thực tế, hai ý:\n"
            "  - ý 1) (1,0 điểm): GIỮ NGUYÊN câu máy bay cất cánh góc 24°, bay 12 km, tính độ cao (làm tròn hàng phần trăm km) — nguồn THCS Trưng Vương (25–26); đáp số 12·sin 24° ≈ 4,88 km. `tikz_1` = chép nguyên TikZ máy bay của đề cũ.\n"
            "  - ý 2) (0,5 điểm): BỎ ý 2 cũ (ý tự phát triển, không có trong đề thật) và THAY bằng nguyên văn đề thật `l9-ck1-2526-dongda` câu 4.1 (tháp Eiffel cao 325 m, bóng dài 600 m, tính góc tia nắng với mặt đất, làm tròn đến độ); đáp số tan α = 325/600, α ≈ 28°. `tikz_2`: tam giác vuông tháp – bóng – tia nắng, góc α. Nguồn ghi: \"THCS Đống Đa (25–26)\".\n"
            "  `dan` để chuỗi rỗng.",
        bai5=None,
    ),
    "ct3": dict(
        ten="Đề chính thức 3", de="de-kiem-tra-cuoi-ki-1-chinh-thuc-so-3.json", mt="ma-tran-va-dap-an-ck1-chinh-thuc-so-3.json",
        nguon=["l9-ck1-2425-hadong", "l9-ck1-2526-ngocthuy", "l9-ck1-2425-chuvanan", "l9-ck1-2425-donganh", "l9-ck1-2425-quocoai"],
        bai1=thay_I("l9-ck1-2425-hadong", "A = (√x + 3)/(√x − 3), B = √x/(√x + 3) + 2√x/(√x − 3) − (3x + 9)/(x − 9) với x ≥ 0, x ≠ 9; 1) tính A khi x = 121; 2) chứng minh B = 3/(√x + 3); 3) tìm x để A·B > −1. Đáp số đã kiểm: A = 7/4; x > 9. Nguồn ghi: \"Phòng GD Hà Đông (24–25)\"."),
        ii1a="GIỮ phương trình cũ $\\dfrac{x+2}{x-2} - \\dfrac{1}{x} = \\dfrac{2}{x(x-2)}$ (THCS Tân Triều (25–26)), chia lại mốc còn 0,5đ.",
        ii1b="Giải bất phương trình $\\dfrac{x-1}{3} + \\dfrac{3-x}{5} \\ge 2$ (đề thật `l9-ck1-2526-ngocthuy` câu 1.2c; x ≥ 13). Nguồn ghi: \"THCS Ngọc Thụy (25–26)\".",
        ii2a="Bài lập PHƯƠNG TRÌNH: chép nguyên văn đề thật `l9-ck1-2425-chuvanan` câu 3 (bà Hoa dùng 800 nghìn đồng mua thảm; cửa hàng tăng giá 20 nghìn đồng/tấm nên chỉ mua được số tấm bằng 0,8 lần dự kiến; tính giá mỗi tấm thảm đã mua). Gọi giá dự kiến x (nghìn đồng), PT 800/(x + 20) = 0,8·800/x, x = 80, giá đã mua 100 nghìn đồng. Có đặt ĐK, đối chiếu. Nguồn ghi: \"THCS Chu Văn An (24–25)\".",
        ii2b="Bài lập HỆ phương trình: GIỮ bài quạt điện và nồi cơm điện giảm giá của đề cũ (THCS Cầu Diễn (25–26)), chia lại mốc còn 1,0đ.",
        iii="THAY bài bánh Pizza (hình quạt) bằng BÀI TOÁN LƯỢNG GIÁC thực tế, hai ý độc lập, chép nguyên văn từ hai đề thật:\n"
            "  - ý 1) (1,0 điểm): đề thật `l9-ck1-2425-donganh` câu 4.1 (tia nắng tạo với mặt đất góc 40°, bóng toà tháp dài 135 m; tính chiều cao toà tháp, làm tròn đến chữ số thập phân thứ nhất). Đáp số 135·tan 40° ≈ 113,3 m.\n"
            "  - ý 2) (0,5 điểm): đề thật `l9-ck1-2425-quocoai` câu 4.1 (xe đi từ chân dốc lên đỉnh dốc vận tốc 4 m/s hết 1 phút 20 giây, góc dốc 5°; tính độ cao đỉnh dốc, làm tròn đến mét). Đáp số 4·80 = 320 m, 320·sin 5° ≈ 28 m.\n"
            "  `dan` để chuỗi rỗng. `tikz_1`: toà tháp, bóng, tia nắng góc 40°. `tikz_2`: con dốc (tam giác vuông, góc 5° ở chân dốc). Nguồn ghi: \"Phòng GD Đông Anh (24–25)\" và \"Phòng GD Quốc Oai (24–25)\".",
        bai5=None,
    ),
    "on1": dict(
        ten="Đề ôn tập số 1", de="de-on-tap-cuoi-ki-1-so-1.json", mt="ma-tran-va-dap-an-on-tap-ck1-so-1.json",
        nguon=["l9-ck1-2526-nguyenbinhkhiem", "l9-ck1-2526-dongda", "l9-ck1-2526-aimo"],
        bai1=thay_I("l9-ck1-2526-nguyenbinhkhiem", "P = (x + 7)/(3√x), Q = (√x + 1)/(√x − 3) + 2√x/(√x + 3) − (7√x + 3)/(x − 9) với x > 0, x ≠ 9; 1) tính P khi x = 4; 2) chứng minh Q = 3√x/(√x + 3); 3) biết A = P·Q, tìm x để A ≤ 2. Đáp số đã kiểm: P = 11/6; x = 1. Nguồn ghi: \"THCS Nguyễn Bỉnh Khiêm (25–26)\"."),
        ii1a="Giải phương trình $(x + 1)(2x - 3) = 0$ (đề thật `l9-ck1-2526-dongda` câu 1.1; x = −1 hoặc x = 3/2). Nguồn ghi: \"THCS Đống Đa (25–26)\".",
        ii1b="GIỮ bất phương trình cũ $\\dfrac{4x-2}{3} + x \\le \\dfrac{1+5x}{4}$ (Quận Ba Đình (24–25)), chia lại mốc còn 0,5đ.",
        ii2a="Bài lập PHƯƠNG TRÌNH: chép nguyên văn đề thật `l9-ck1-2526-aimo` câu 3.2 (xe máy A→B 40 km/h, về 30 km/h, về nhiều hơn đi 45 phút; tính AB). Đáp số 90 km. Nguồn ghi: \"THCS Ái Mộ (25–26)\".",
        ii2b="Bài lập HỆ phương trình: GIỮ bài hai tổ sản xuất vượt chỉ tiêu (500 sản phẩm, 15%, 25%, vượt 95) của đề cũ (Huyện Quốc Oai (24–25)), chia lại mốc còn 1,0đ.",
        iii="GIỮ NGUYÊN bài quạt giấy (lời đề, số liệu, hình) của đề cũ; chỉ đổi điểm: ý 1) 1,0 điểm, ý 2) 0,5 điểm và chia lại mốc trong lời giải cho khớp. `dan` = câu dẫn chung của bài cũ; `tikz_1` = chép nguyên TikZ cũ; `tikz_2` = chuỗi rỗng.",
        bai5=None,
    ),
    "on2": dict(
        ten="Đề ôn tập số 2", de="de-on-tap-cuoi-ki-1-so-2.json", mt="ma-tran-va-dap-an-on-tap-ck1-so-2.json",
        nguon=["l9-ck1-2526-giangbien", "l9-ck1-2526-ducgiang"],
        bai1=GIU_I,
        ii1a="GIỮ phương trình chứa ẩn ở mẫu cũ (Huyện Hoài Đức (24–25)), chia lại mốc còn 0,5đ.",
        ii1b="Giải bất phương trình $\\dfrac{x+2}{3} - \\dfrac{1}{2} \\ge -1$ (đề thật `l9-ck1-2526-giangbien` câu 1.2a; x ≥ −7/2). Nguồn ghi: \"THCS Giang Biên (25–26)\".",
        ii2a="Bài lập PHƯƠNG TRÌNH: chép nguyên văn đề thật `l9-ck1-2526-ducgiang` câu 3.2 (ca nô đi xuôi khúc sông AB với vận tốc 30 km/h rồi đi ngược lại; thời gian xuôi ít hơn ngược 30 phút; vận tốc dòng nước 3 km/h; vận tốc riêng không đổi; tính AB). Lưu ý: 30 km/h là vận tốc XUÔI ⇒ vận tốc ngược = 30 − 2·3 = 24 km/h; PT x/24 − x/30 = 1/2; đáp số 60 km. Nguồn ghi: \"THCS Đức Giang (25–26)\".",
        ii2b="Bài lập HỆ phương trình: GIỮ bài lãi suất hai khoản đầu tư của đề cũ (THCS Đống Đa (25–26)), chia lại mốc còn 1,0đ.",
        iii="GIỮ NGUYÊN bài tàu ngầm lặn góc 21° (lời đề, số liệu, hình) của đề cũ; chỉ đổi điểm: ý 1) 1,0 điểm, ý 2) 0,5 điểm và chia lại mốc cho khớp. `dan` = câu dẫn chung của bài cũ; `tikz_1` = chép nguyên TikZ cũ; `tikz_2` = chuỗi rỗng.",
        bai5=None,
    ),
    "on3": dict(
        ten="Đề ôn tập số 3", de="de-on-tap-cuoi-ki-1-so-3.json", mt="ma-tran-va-dap-an-on-tap-ck1-so-3.json",
        nguon=["l9-ck1-2425-thanhtri", "l9-ck1-2425-ngosilien", "l9-ck1-2425-xuanla"],
        bai1=thay_I("l9-ck1-2425-thanhtri", "A = (√x − 2)/(√x − 3), B = (−9√x + 10)/(x − 4) + 3/(√x + 2) + √x/(√x − 2) với x ≥ 0, x ≠ 4, x ≠ 9; 1) tính A khi x = 16; 2) chứng minh B = (√x − 2)/(√x + 2); 3) đặt P = B : A, tìm tất cả các giá trị của x để P < 1/2. Đáp số đã kiểm: A = 2; 0 ≤ x < 64, x ≠ 4, x ≠ 9. Nguồn ghi: \"Phòng GD Thanh Trì (24–25)\"."),
        ii1a="Giải phương trình $(2x + 4)(x - \\sqrt{2}) = 0$ (đề thật `l9-ck1-2425-ngosilien` câu 2a; x = −2 hoặc x = √2). Nguồn ghi: \"THCS Ngô Sĩ Liên (24–25)\".",
        ii1b="GIỮ bất phương trình cũ $5x - 1 > 3x + 3$ (Quận Hai Bà Trưng (24–25)), chia lại mốc còn 0,5đ.",
        ii2a="Bài lập PHƯƠNG TRÌNH: chép nguyên văn đề thật `l9-ck1-2425-xuanla` câu 2a (vòng thi Olympic 15 câu, đúng +5, sai −2, bạn Bảo trả lời hết và được 40 điểm; hỏi số câu đúng). Gọi số câu đúng x (x ∈ ℕ, x ≤ 15), PT 5x − 2(15 − x) = 40, x = 10. Nguồn ghi: \"THCS Xuân La (24–25)\".",
        ii2b="Bài lập HỆ phương trình: GIỮ bài du thuyền xuôi – ngược dòng của đề cũ (THCS Trưng Vương (25–26)), chia lại mốc còn 1,0đ.",
        iii="GIỮ NGUYÊN bài quạt giấy 150° (lời đề, số liệu, hình) của đề cũ; chỉ đổi điểm: ý 1) 1,0 điểm, ý 2) 0,5 điểm và chia lại mốc cho khớp. `dan` = câu dẫn chung của bài cũ; `tikz_1` = chép nguyên TikZ cũ; `tikz_2` = chuỗi rỗng.",
        bai5=None,
    ),
}

MAU = r"""Bạn là giáo viên Toán THCS Hà Nội giàu kinh nghiệm ra đề. Nhiệm vụ: SỬA đề kiểm tra cuối học kì I Toán 9 — {ten} — theo nhận xét của tổ duyệt (Thầy đã đồng ý). Bạn KHÔNG được chạy lệnh; đọc file và ảnh trong thư mục làm việc.

TRONG THƯ MỤC:
- `{de}`: JSON đề HIỆN TẠI (các khối `problem`: Bài I…V, có `statement`, `solution`).
- `{mt}`: JSON ma trận + đáp án chi tiết HIỆN TẠI (bảng ma trận dạng LaTeX, bảng bẫy, lời giải từng bài).
- Các file `l9-ck1-*.json` (bản ghi đề thật) và ảnh trang đề gốc `l9-ck1-*-trang-*.png` (+ `.txt`). Ảnh là NGUỒN SỰ THẬT: chép lời đề đúng từng chữ, từng số theo ảnh; bản ghi JSON có thể chép sai.

KHUNG MỚI (tổng 10,0 điểm; vẫn 5 bài, Bài II vẫn 2 ý lớn theo Công văn 6950):
- Bài I (2,0đ): 1) 0,5 · 2) 1,0 · 3) 0,5.
- Bài II (3,0đ): 1) (1,0đ) Giải phương trình và bất phương trình: a) PT 0,5 · b) BPT 0,5 ; 2) (2,0đ) a) Giải bài toán bằng cách lập phương trình 1,0 · b) Giải bài toán bằng cách lập hệ phương trình 1,0.
- Bài III (1,5đ): 1) 1,0 · 2) 0,5.
- Bài IV (3,0đ) và Bài V (0,5đ): KHÔNG đụng (trừ khi mục Bài V dưới đây yêu cầu).

VIỆC CỤ THỂ CHO ĐỀ NÀY:
* Bài I: {bai1}
* Bài II 1a: {ii1a}
* Bài II 1b: {ii1b}
* Bài II 2a: {ii2a}
* Bài II 2b: {ii2b}
* Bài III: {iii}
* Bài V: {bai5}

ĐỊNH DẠNG ĐẦU RA (JSON theo schema):
- `bai1.statement`: `\textbf{{(2,0 điểm)}} Cho hai biểu thức: [[br]] $A = …$ và $B = …$ với … [[br]] 1) \textbf{{(0,5 điểm)}} … [[br]] 2) \textbf{{(1,0 điểm)}} … [[br]] 3) \textbf{{(0,5 điểm)}} …` (giữ tên biểu thức như đề gốc).
  `bai1.dap_an`: 3 chuỗi, mở đầu lần lượt `\textbf{{1) (0,5đ)}} [[br]] `, `\textbf{{2) (1,0đ)}} [[br]] `, `\textbf{{3) (0,5đ)}} [[br]] `.
- `bai2.statement` ĐÚNG khuôn:
  `\textbf{{(3,0 điểm)}} [[br]] 1) \textbf{{(1,0 điểm)}} Giải phương trình và bất phương trình sau: [[br]] a) \textbf{{(0,5 điểm)}} $…$; [[br]] b) \textbf{{(0,5 điểm)}} $…$. [[br]] 2) \textbf{{(2,0 điểm)}} [[br]] a) \textbf{{(1,0 điểm)}} Giải bài toán sau bằng cách lập phương trình: [[br]] <lời đề> [[br]] b) \textbf{{(1,0 điểm)}} Giải bài toán sau bằng cách lập hệ phương trình: [[br]] <lời đề>`
  (bỏ câu dẫn "Giải bài toán bằng cách lập phương trình hoặc hệ phương trình" nằm sẵn trong lời đề gốc nếu có, vì đã có ở câu lệnh).
  `bai2.dap_an`: 4 chuỗi mở đầu `\textbf{{1a) (0,5đ)}} [[br]] `, `\textbf{{1b) (0,5đ)}} [[br]] `, `\textbf{{2a) (1,0đ)}} [[br]] `, `\textbf{{2b) (1,0đ)}} [[br]] `.
  Mốc: 1a, 1b mỗi ý hai mốc 0,25đ (biến đổi đúng · nghiệm/tập nghiệm + kết luận; PT chứa ẩn ở mẫu thì mốc đầu gồm ĐKXĐ + quy đồng khử mẫu). 2a, 2b mỗi bài bốn mốc 0,25đ: gọi ẩn + đơn vị + điều kiện · biểu diễn đại lượng và lập phương trình/hệ · giải · đối chiếu điều kiện và kết luận.
- `bai3.dan`: câu dẫn chung (nếu có, không chứa ý 1); `bai3.y1`: `1) \textbf{{(1,0 điểm)}} …`; `bai3.y2`: `2) \textbf{{(0,5 điểm)}} …`. KHÔNG chèn TikZ vào chữ. `bai3.tikz_1`, `bai3.tikz_2`: mã `\begin{{tikzpicture}}…\end{{tikzpicture}}` đầy đủ (hoặc chuỗi rỗng theo yêu cầu), nét 0.8pt, nhãn chữ `\scriptsize`, ghi số đo đã cho (góc, độ dài), KHÔNG ghi đáp số lên hình, đúng tỉ lệ góc (góc 40° phải trông như 40°). `bai3.dap_an`: 2 chuỗi mở đầu `\textbf{{1) (1,0đ)}} [[br]] ` và `\textbf{{2) (0,5đ)}} [[br]] `; ý 1 bốn mốc 0,25đ (hoặc hai mốc 0,5đ), ý 2 hai mốc 0,25đ. Lời giải lượng giác: "Xét $\triangle ABC$ vuông tại …" → tỉ số lượng giác → thay số → làm tròn đúng yêu cầu → "Vậy …". Đặt tên điểm cho tam giác trong lời giải và trên hình khớp nhau.
- `bai5`: nếu không phải đề có yêu cầu Bài V thì để cả ba trường là chuỗi rỗng.
- Mọi `note`: một câu "lưu ý chấm" ngắn (không ghi chữ "Lưu ý chấm:").
- `mt`: ĐÚNG 13 dòng theo thứ tự mã `I1, I2, I3, II1a, II1b, II2a, II2b, III1, III2, IV1, IV2, IV3, V`. Dòng IV1–IV3 và V chép nguyên từ ma trận cũ (trừ khi Bài V đổi). `nd` ngắn gọn (≤ 90 kí tự) mô tả kiến thức, kĩ năng; `chu_de` dạng `ĐS I`, `ĐS II`, `ĐS III`, `HH IV`, `HH V`; `muc` một trong NB/TH/VD/VDC (I1 NB, I2 TH, I3 VD, II1a/II1b TH, II2a/II2b TH hoặc VD, III1 NB hoặc TH, III2 VD); `diem` đúng khung mới (tổng 10); `phut` ước tính thực tế cho HS trung bình, TỔNG ≤ 90; `nguon` đúng chuỗi nguồn đã nêu ở trên (giữ nguyên chuỗi nguồn cũ cho phần giữ lại).
- `bay`: 6–9 dòng bẫy tiêu biểu cho đề MỚI (chép lại các dòng cũ còn đúng cho Bài IV, V; viết mới cho phần đã thay). `vi_tri` dạng `Bài II.2a`.
- `ghi_chu`: liệt kê chỗ ảnh đề gốc khác bản ghi JSON (nếu có), chỗ nào phải diễn đạt lại, và xác nhận đã tự tính lại mọi đáp số.

LUẬT TRÌNH BÀY (vi phạm là bị chặn):
1. KHÔNG dùng dấu `\Leftrightarrow` hay ⇔. Mỗi phép biến đổi một dòng, xuống dòng bằng ` [[br]] `.
2. Nhịp lời giải đi thi: nêu căn cứ ngắn → biến đổi → "Vậy …" một lần ở cuối mỗi ý. Không giảng giải định nghĩa.
3. Mỗi mốc điểm viết cuối dòng: `\hfill \textit{{(0,25đ)}}` (hoặc `(0,5đ)`); TỔNG các mốc trong mỗi ý ĐÚNG BẰNG điểm ý đó.
4. Dấu cách quanh `+ - = < >` trong công thức; số thập phân viết `5{{,}}8`; đơn vị `\text{{ m}}`, `\text{{ km}}`; escape `\%`.
5. Dùng `\dfrac`, `\sqrt{{x}}`; điều kiện viết `x \ge 0; x \ne 9`.
6. Tự tính lại MỌI đáp số (rút gọn, nghiệm, làm tròn); đáp số phải khớp các đáp số đã kiểm ở trên.
"""


def main():
    HANG_DOI.mkdir(parents=True, exist_ok=True)
    for k, c in SPEC.items():
        files = [f"{SEEDS}/{c['de']}", f"{SEEDS}/{c['mt']}"]
        for s in c["nguon"]:
            if (REPO / BG / f"{s}.json").exists():
                files.append(f"{BG}/{s}.json")
            files.append(f"{TEP}/{s}.pdf")
        cfg = dict(c)
        cfg["bai5"] = c["bai5"] or "KHÔNG đổi (để trống cả ba trường của `bai5`)."
        viec = {
            "id": f"l9nx-{k}",
            "model": "gemini-4-hydrogen-medium",
            "prompt": MAU.format(**cfg),
            "files": files,
            "render": True,
            "dpi": 110,
            "schema": "scripts/gemini/schema/l9nx-ck1-1812.json",
            "timeout": "1500s",
            "meta": {"loai": "l9nx-ck1-1812", "de": k},
        }
        (HANG_DOI / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"ghi {viec['id']}: {len(files)} file")


if __name__ == "__main__":
    main()
