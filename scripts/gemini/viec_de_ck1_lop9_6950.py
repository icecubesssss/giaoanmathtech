#!/usr/bin/env python3
"""6 việc Gemini Hydrogen: chuyển toàn bộ 6 đề CK1 Toán 9 (3 ôn + 3 chính thức) sang chuẩn CV 6950 (5 câu — 11 ý, 10,0đ, <= 90 phút).

    .venv/bin/python scripts/gemini/viec_de_ck1_lop9_6950.py
    .venv/bin/python scripts/gemini/tho.py --tien-to de9-6950- --song-song 3 --tu-duyet
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HANG_DOI = REPO / "storage/gemini/hang-doi"
BG = REPO / "inputs/refs/ngan-hang-sheet/lop-9/ck1/ban-ghi"
SEEDS = REPO / "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1"

SPEC = {
    "on1": {
        "ten": "Đề ôn tập số 1",
        "de_seed": "de-on-tap-cuoi-ki-1-so-1.json",
        "mt_seed": "ma-tran-va-dap-an-on-tap-ck1-so-1.json",
        "bai1_note": "Giữ nguyên Bài I (2,0đ: 1) 0,5đ · 2) 1,0đ · 3) 0,5đ) từ đề cũ.",
        "bai2_1": "Giải bất phương trình (lấy từ Bài III.3 cũ của Đề ôn 1, nâng điểm lên 1,0đ, thêm mốc chấm 0,25đ rõ ràng): $\\dfrac{4x-2}{3}+x \\le \\dfrac{1+5x}{4}$ — Nguồn: Quận Ba Đình (24–25).",
        "bai2_2": "Giữ nguyên Bài II lập hệ mua sắm chiết khấu từ đề cũ (Quận Cầu Giấy 24–25), nâng barem chấm từ 1,5đ lên 2,0đ (mỗi phương trình lập đúng 0,5đ).",
        "bai3_src": "l9-ck1-2526-chuvanan",
        "bai3_cau": ["4.1a", "4.1b"],
        "bai3_nguon": "THCS Chu Văn An (25–26)",
        "bai3_chude": "HH V",
        "bai3_mucs": ["NB", "VD"],
        "bai3_note": "Chép nguyên văn bài Quạt giấy nửa hình tròn 2 ý (4.1a, 4.1b). Ý 1 (0,5đ NB), Ý 2 (1,0đ VD). Vẽ TikZ nửa hình tròn minh hoạ (hoặc hình quạt bán kính 2,2 dm và phần không dán 0,6 dm).",
        "bai4_src": "l9-ck1-2425-ththcsngoisao",
        "bai4_nguon": "TH&THCS Ngôi Sao (24–25)",
        "bai4_note": "Chép nguyên văn bài hình (4.2a, 4.2b, 4.2c): hai tiếp tuyến AB, AC; H = AO ∩ BC; đường kính BD; M trung điểm AH, N = BM ∩ (O); a) 4 điểm A,B,O,C (1,0đ NB), b) OA ⊥ BC và ΔDBC ∽ ΔBAH (1,0đ TH), c) D, H, N thẳng hàng (1,0đ VD).",
        "bai5_note": "Giữ nguyên Bài V (0,5đ) tối ưu doanh thu khách sạn (Quận Cầu Giấy 24–25) từ đề cũ.",
    },
    "on2": {
        "ten": "Đề ôn tập số 2",
        "de_seed": "de-on-tap-cuoi-ki-1-so-2.json",
        "mt_seed": "ma-tran-va-dap-an-on-tap-ck1-so-2.json",
        "bai1_note": "Giữ nguyên Bài I (2,0đ: 1) 0,5đ · 2) 1,0đ · 3) 0,5đ) từ đề cũ.",
        "bai2_1": "Giải phương trình chứa ẩn ở mẫu (1,0đ TH — lấy từ l9-ck1-2425-hoaiduc): tìm ĐKXĐ, quy đồng, giải và đối chiếu ĐKXĐ loại nghiệm ngoại lai — Nguồn: Huyện Hoài Đức (24–25).",
        "bai2_2": "Giữ nguyên Bài II lập hệ lãi suất đầu tư từ đề cũ (THCS Đống Đa 25–26), nâng barem chấm từ 1,5đ lên 2,0đ.",
        "bai3_src": "l9-ck1-2526-hoangliet",
        "bai3_cau": ["4.1a", "4.1b"],
        "bai3_nguon": "THCS Hoàng Liệt (25–26)",
        "bai3_chude": "HH IV",
        "bai3_mucs": ["NB", "VD"],
        "bai3_note": "Chép nguyên văn bài Tàu ngầm lặn góc 21° (4.1a: 0,5đ NB, 4.1b: 1,0đ VD). Vẽ TikZ mặt biển, đường lặn và góc 21°.",
        "bai4_src": "l9-ck1-2425-caugiay",
        "bai4_nguon": "Quận Cầu Giấy (24–25)",
        "bai4_note": "Chép nguyên văn bài hình (4.2a, 4.2b, 4.2c): tiếp tuyến AB, đường kính BC, AC cắt (O) tại D, OH ⊥ CD; a) A, B, O, H cùng thuộc đường tròn (1,0đ NB), b) ΔOHC ∽ ΔABC và CH·CA = 2R² (1,0đ TH), c) C, N, I thẳng hàng (1,0đ VD). Chú ý: chứng minh ΔBDC vuông tại D bằng trung tuyến OD = 1/2 BC (KHÔNG dùng góc nội tiếp!).",
        "bai5_note": "Giữ nguyên Bài V (0,5đ) tối ưu chi phí sản xuất bóng tennis (THCS Đống Đa 25–26) từ đề cũ.",
    },
    "on3": {
        "ten": "Đề ôn tập số 3",
        "de_seed": "de-on-tap-cuoi-ki-1-so-3.json",
        "mt_seed": "ma-tran-va-dap-an-on-tap-ck1-so-3.json",
        "bai1_note": "Giữ nguyên Bài I (2,0đ: 1) 0,5đ · 2) 1,0đ · 3) 0,5đ) từ đề cũ.",
        "bai2_1": "Giải bất phương trình (lấy từ Bài III.4 cũ của Đề ôn 3 hoặc mở rộng chuẩn 1,0đ TH từ Quận Hai Bà Trưng 24–25): $5x - 1 > 3x + 3$ (hoặc giải PT/BPT bậc nhất chuẩn 1,0đ từ l9-ck1-2425-haibatrung).",
        "bai2_2": "Giữ nguyên Bài II lập hệ du thuyền xuôi ngược dòng từ đề cũ (THCS Trưng Vương 25–26), nâng barem chấm từ 1,5đ lên 2,0đ.",
        "bai3_src": "l9-ck1-2526-nguyendu",
        "bai3_cau": ["4.1a", "4.1b"],
        "bai3_nguon": "THCS Nguyễn Du (25–26)",
        "bai3_chude": "HH V",
        "bai3_mucs": ["NB", "VD"],
        "bai3_note": "Chép nguyên văn bài Quạt giấy 150° bán kính 25 cm dán 2 mặt (4.1a: 0,5đ NB, 4.1b: 1,0đ VD). Vẽ TikZ hình quạt tròn 150° minh hoạ.",
        "bai4_src": "l9-ck1-2526-phuonggiangvo",
        "bai4_nguon": "Phường Giảng Võ (25–26)",
        "bai4_note": "Chép nguyên văn bài hình (4.2a, 4.2b, 4.2c): đổi ý a) thành chuẩn CV 6950 'Chứng minh bốn điểm A, B, O, C cùng thuộc một đường tròn và OA ⊥ BC tại E' (1,0đ NB); ý b) (1,0đ TH) vẽ đường kính CD, DA cắt (O) tại M và BC tại K, CM ΔCMD vuông (bằng trung tuyến OM=1/2 CD) và AM·AD = AE·AO; ý c) (1,0đ VD) CM ba đường thẳng DH, MO, CK đồng quy.",
        "bai5_note": "Giữ nguyên Bài V (0,5đ) cắt dây ruy-băng 60 cm (Quận Hai Bà Trưng 24–25) từ đề cũ.",
    },
    "ct1": {
        "ten": "Đề chính thức 1",
        "de_seed": "de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1.json",
        "mt_seed": "ma-tran-va-dap-an-ck1-chinh-thuc-so-1.json",
        "bai1_note": "Lấy phần 2) của Bài I cũ (Cho A, B... a, b, c) thành 3 ý 1) 0,5đ · 2) 1,0đ · 3) 0,5đ = 2,0đ (BỎ phần căn dạng số). Nguồn: THCS Dịch Vọng (25–26).",
        "bai2_1": "Giải phương trình chứa ẩn ở mẫu (lấy từ Bài III.1 cũ, nâng lên 1,0đ TH): $\\dfrac{2x}{x+1} - \\dfrac{3}{x-2} = 2$ — Nguồn: THCS Thái Thịnh (25–26).",
        "bai2_2": "Giữ nguyên Bài II lập hệ thuê xe 45 chỗ và 30 chỗ (2,0đ TH) — Nguồn: Phường Hà Đông (25–26).",
        "bai3_src": "l9-ck1-2526-caudien",
        "bai3_cau": ["4.1a", "4.1b"],
        "bai3_nguon": "THCS Cầu Diễn (25–26)",
        "bai3_chude": "HH V",
        "bai3_mucs": ["NB", "VD"],
        "bai3_note": "Chép nguyên văn bài Khăn trải bàn hình tròn d=160 cm phủ mặt bàn tròn d=108 cm (4.1a: 0,5đ NB, 4.1b: 1,0đ VD). Vẽ TikZ hai đường tròn đồng tâm minh hoạ mặt bàn và phần khăn rủ.",
        "bai4_src": "l9-ck1-2526-giangbien",
        "bai4_nguon": "THCS Giang Biên (25–26)",
        "bai4_note": "Chép nguyên văn bài hình (4.2a, 4.2b, 4.2c): 2 tiếp tuyến AB, AC; H = OA ∩ BC; a) 4 điểm A,B,C,O (1,0đ NB), b) OA là trung trực BC và OH·OA = R² (1,0đ TH), c) lấy D trên (O) sao cho BD = BC, trên tia BA lấy E sao cho BE = DC, CM OA, BC, DE đồng quy (1,0đ VD).",
        "bai5_note": "Giữ nguyên Bài V (0,5đ) gập tôn làm máng nước (THCS Cầu Diễn 25–26) từ đề cũ.",
    },
    "ct2": {
        "ten": "Đề chính thức 2",
        "de_seed": "de-kiem-tra-cuoi-ki-1-chinh-thuc-so-2.json",
        "mt_seed": "ma-tran-va-dap-an-ck1-chinh-thuc-so-2.json",
        "bai1_note": "Lấy phần 2) của Bài I cũ (Cho A, B... a, b, c) thành 3 ý 1) 0,5đ · 2) 1,0đ · 3) 0,5đ = 2,0đ (BỎ phần PT căn ở đầu Bài I). Nguồn: THCS Chu Văn An (25–26).",
        "bai2_1": "Giải bất phương trình (lấy từ Bài III.2 cũ, nâng lên 1,0đ TH): $3x - 4 < 5(x-2)$ — Nguồn: THCS Phúc Đồng (25–26).",
        "bai2_2": "Giữ nguyên Bài II lập hệ hai tổ công nhân làm chung đoạn đường 12 ngày (2,0đ TH) — Nguồn: THCS Trưng Vương (25–26).",
        "bai3_src": "l9-ck1-2526-trungvuong",
        "bai3_cau": [],
        "bai3_nguon": "THCS Trưng Vương (25–26) (mở rộng ý 2)",
        "bai3_chude": "HH IV",
        "bai3_mucs": ["NB", "VD"],
        "bai3_note": "Giữ bài Máy bay cất cánh góc 24° bay quãng đường 12 km (THCS Trưng Vương 25–26) cho ý 1) (0,5đ NB: tính độ cao đạt được, làm tròn đến hàng phần trăm km); viết thêm ý 2) (1,0đ VD) gắn cùng mô hình tam giác vuông đó: biết vận tốc bay ổn định của máy bay là $720\\text{ km/h}$ và độ cao cần đạt khi ổn định bay bằng là $10\\text{ km}$ (tiếp tục bay thẳng theo góc nâng $24^\\circ$), tính hình chiếu quãng đường trên mặt đất lúc đầu và tổng thời gian (làm tròn đến phút) từ lúc cất cánh đến khi đạt độ cao $10\\text{ km}$. Giữ hình TikZ máy bay.",
        "bai4_src": "l9-ck1-2526-nguyenbinhkhiem",
        "bai4_nguon": "THCS Nguyễn Bỉnh Khiêm (25–26)",
        "bai4_note": "Chép nguyên văn bài hình (4.2a, 4.2b, 4.2c): nửa đường tròn (O; R) đường kính BC, tiếp tuyến Bx, tiếp tuyến tại A cắt Bx tại D; a) 4 điểm A,D,B,O (1,0đ NB), b) CA∩Bx=E, CM OD ⊥ AB và CA·CE = 4R² (1,0đ TH), c) H hình chiếu A lên BC, I trung điểm AC, K = OD ∩ AB, CM AH, KI, CD đồng quy (1,0đ VD).",
        "bai5_note": "Giữ nguyên Bài V (0,5đ) BĐT Cauchy-Schwarz phân thức (THCS Thái Thịnh 25–26) từ đề cũ.",
    },
    "ct3": {
        "ten": "Đề chính thức 3",
        "de_seed": "de-kiem-tra-cuoi-ki-1-chinh-thuc-so-3.json",
        "mt_seed": "ma-tran-va-dap-an-ck1-chinh-thuc-so-3.json",
        "bai1_note": "Lấy phần 2) của Bài I cũ (Cho A, B... a, b, c) thành 3 ý 1) 0,5đ · 2) 1,0đ · 3) 0,5đ = 2,0đ (BỎ phần căn dạng số). Nguồn: THCS Ngọc Lâm (25–26).",
        "bai2_1": "Giải phương trình chứa ẩn ở mẫu (lấy từ Bài III.1 cũ, nâng lên 1,0đ TH): $\\dfrac{x+2}{x-2} - \\dfrac{1}{x} = \\dfrac{2}{x(x-2)}$ — Nguồn: THCS Tân Triều (25–26).",
        "bai2_2": "Giữ nguyên Bài II lập hệ mua sắm quạt điện và nồi cơm điện (2,0đ TH) — Nguồn: THCS Cầu Diễn (25–26).",
        "bai3_src": "l9-ck1-2526-nhattan",
        "bai3_cau": ["4.1a", "4.1b"],
        "bai3_nguon": "THCS Nhật Tân (25–26)",
        "bai3_chude": "HH V",
        "bai3_mucs": ["NB", "VD"],
        "bai3_note": "Chép nguyên văn bài bánh Pizza đường kính 30 cm (4.1a: 0,5đ NB, 4.1b: 1,0đ VD). Vẽ TikZ hình tròn chia hình quạt minh hoạ.",
        "bai4_src": "l9-ck1-2526-dongda",
        "bai4_nguon": "THCS Đống Đa (25–26)",
        "bai4_note": "Chép nguyên văn bài hình (4.2a, 4.2b, 4.2c): đường kính AB, tiếp tuyến Ax, P trên Ax (AP > R), tiếp tuyến PM; a) 4 điểm A,P,M,O (1,0đ NB), b) OP ⊥ AM và OP // MB (1,0đ TH), c) đường thẳng vuông góc AB tại O cắt BM tại N; K = AN∩OP, I = PM∩ON, J = PN∩OM, CM I, J, K thẳng hàng (1,0đ VD).",
        "bai5_note": "Giữ nguyên Bài V (0,5đ) bồn chứa nước 32 m³ (THCS Chu Văn An 25–26) từ đề cũ.",
    },
}

MAU = r"""Bạn là giáo viên Toán THCS giàu kinh nghiệm tại Hà Nội. Nhiệm vụ: tái cấu trúc MỘT đề thi Toán 9 cuối học kì I ({ten}) theo đúng **Công văn 6950/SGDĐT-GDTrH-GDTH (ngày 04/12/2026)** — cấu trúc **5 câu, tổng 11 ý, 10,0 điểm, thời gian <= 90 phút**.

Trong thư mục làm việc đã cung cấp sẵn:
1. File JSON đề cũ và ma trận-đáp án cũ (`de-*.json`, `ma-tran-*.json`) của chính đề này.
2. File JSON bản ghi đề thật (`l9-ck1-*.json`) và ảnh trang đề gốc (`*-trang-*.png`) cho Câu III và Câu IV mới (và Câu II.1 nếu đổi).
Bạn KHÔNG được chạy lệnh; đọc kỹ đề gốc + ảnh để chép chính xác và tính toán kiểm chứng từng dòng.

KHUNG ĐIỂM & CẤU TRÚC BẮT BUỘC (5 CÂU — 11 Ý = 10,0 ĐIỂM):
- **Bài I (2,0 điểm — 3 ý: 0,5 + 1,0 + 0,5):** {bai1_note}
- **Bài II (3,0 điểm — 2 ý: 1,0 + 2,0):**
  + Ý 1) (1,0 điểm — TH): {bai2_1}
  + Ý 2) (2,0 điểm — TH): {bai2_2}
- **Bài III (1,5 điểm — 2 ý: 0,5 + 1,0 — Bài toán Hình học thực tiễn):**
  + Nguồn: {bai3_nguon} (file `{bai3_src}.json`).
  + Yêu cầu: {bai3_note}
  + Ghi rõ `tikz_de` (TikZ đặt cạnh đề bài bằng minipage) và `caption` (vd `"Minh hoạ Bài III"`).
- **Bài IV (3,0 điểm — 3 ý: 1,0 + 1,0 + 1,0 — Hình học phẳng thuần HK1):**
  + Nguồn: {bai4_nguon} (file `{bai4_src}.json`).
  + Yêu cầu: {bai4_note}
  + Trong `dap_an[0]` bắt buộc có `Vẽ hình đúng (như hình vẽ). \hfill \textit{{(0,25đ)}}` và trong `tikz_da` viết hoàn chỉnh `\begin{{tikzpicture}}...\end{{tikzpicture}}` với toạ độ tính chính xác (góc vuông đúng, tiếp điểm đúng, giao điểm đúng, nhãn điểm không đè nét vẽ); ghi công thức tính toạ độ kiểm chứng vào `toa_do_check`.
- **Bài V (0,5 điểm — 1 ý — VD/VDC):** {bai5_note}

LUẬT CỨNG CỔNG `loi_giai_thi_gate` & CHƯƠNG TRÌNH HK1 (VI PHẠM LÀ BỊ CHẶN):
1. **TUYỆT ĐỐI KHÔNG dùng dấu `\Leftrightarrow`** (kể cả trong lời giải hay chú thích) — mỗi phép biến đổi xuống một dòng mới bằng ` [[br]] `.
2. **TUYỆT ĐỐI KHÔNG dùng hệ thức lượng tam giác vuông trực tiếp** (cấm viết "hệ thức lượng", cấm nhảy thẳng `$AB^2 = BH \cdot BC$`) — MỌI hệ thức tích phải chứng minh qua xét 2 tam giác đồng dạng (g.g) rồi suy ra tỉ số.
3. **TUYỆT ĐỐI KHÔNG dùng kiến thức HK2** ở Bài IV (CẤM nói "góc nội tiếp", "tứ giác nội tiếp", "tổng hai góc đối 180°", "góc tạo bởi tiếp tuyến và dây cung"):
   - Chứng minh tam giác vuông tại điểm trên đường tròn $(O)$ đường kính $BC$: dùng **trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền** ($OA = OB = OC = \frac{{1}}{{2}}BC \Rightarrow \triangle ABC$ vuông tại $A$), KHÔNG dùng "góc nội tiếp chắn nửa đường tròn".
   - Chứng minh 4 điểm cùng thuộc đường tròn: chỉ ra hai tam giác vuông chung cạnh huyền nên 4 đỉnh cách đều trung điểm cạnh huyền bán kính $R' = \frac{{1}}{{2}}$ cạnh huyền.
4. Dùng `/\!/` thay cho `\parallel` nếu cần (hoặc tránh viết chuỗi chứa `\par`). Escape `\%`, `\&`, `\#`.
5. Định dạng từng bài (`statement`) và lời giải (`dap_an`):
   - `statement` của mỗi `baiK`: mở đầu bằng `\textbf{{(X,X điểm)}} ...`, các ý con ghi `1) \textbf{{(0,5 điểm)}} ...`, `2) \textbf{{(1,0 điểm)}} ...` (hoặc `a) \textbf{{(1,0 điểm)}} ...` với Bài IV), ngăn cách dòng bằng ` [[br]] `.
   - `dap_an`: mảng chuỗi đúng bằng số ý của bài; mỗi chuỗi mở đầu bằng `\textbf{{1) (0,5đ)}} [[br]] ...` (hoặc `\textbf{{a) (1,0đ)}} ...` với Bài IV; Bài II.2 và Bài V mở đầu bằng `\textbf{{(2,0đ)}}` / `\textbf{{(0,5đ)}}` hoặc ý `2) (2,0đ)`). Mỗi bước tính điểm gắn `\hfill \textit{{(0,25đ)}}` hoặc `\hfill \textit{{(0,5đ)}}` sao cho **tổng các mốc `\textit{{(...đ)}}` trong mỗi ý ĐÚNG BẰNG điểm của ý đó**!
   - `mt`: mảng **ĐÚNG 11 dòng** theo thứ tự `I1, I2, I3, II1, II2, III1, III2, IV1, IV2, IV3, V`; tổng `diem` = `10.0`; tổng `phut` trong khoảng `82`–`90` (tuyệt đối `<= 90`).
   - `bay`: bảng các bẫy tử huyệt (6–8 dòng tiêu biểu cho các bài trong đề).
"""


def main():
    HANG_DOI.mkdir(parents=True, exist_ok=True)
    for k, cfg in SPEC.items():
        files = [
            f"inputs/seeds/lop-9/de-on-tap-cuoi-ki-1/{cfg['de_seed']}",
            f"inputs/seeds/lop-9/de-on-tap-cuoi-ki-1/{cfg['mt_seed']}",
            f"inputs/refs/ngan-hang-sheet/lop-9/ck1/ban-ghi/{cfg['bai3_src']}.json",
            f"inputs/refs/ngan-hang-sheet/lop-9/ck1/ban-ghi/{cfg['bai4_src']}.json",
        ]
        # Attach PDFs of bai3_src, bai4_src, and hoaiduc if needed
        extra_srcs = [cfg["bai3_src"], cfg["bai4_src"]]
        if k == "on2":
            files.append("inputs/refs/ngan-hang-sheet/lop-9/ck1/ban-ghi/l9-ck1-2425-hoaiduc.json")
            extra_srcs.append("l9-ck1-2425-hoaiduc")
        for s in extra_srcs:
            d = json.loads((BG / f"{s}.json").read_text(encoding="utf-8"))
            pdf = d.get("pdf")
            if pdf:
                p1 = REPO / "inputs/refs/de-thi/lop-9/cuoi-ki-1" / pdf
                p2 = REPO / pdf
                if p1.exists():
                    files.append(str(p1.relative_to(REPO)))
                elif p2.exists():
                    files.append(str(p2.relative_to(REPO)))
        files = list(dict.fromkeys(files))
        viec = {
            "id": f"de9-6950-{k}",
            "model": "gemini-4-hydrogen-high",
            "prompt": MAU.format(**cfg),
            "files": files,
            "render": True,
            "dpi": 100,
            "schema": "scripts/gemini/schema/de-ck1-lop9-6950.json",
            "timeout": "1500s",
            "meta": {"loai": "de-ck1-lop9-6950", "de": k},
        }
        (HANG_DOI / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"ghi {viec['id']}: {len(files)} file")


if __name__ == "__main__":
    main()
