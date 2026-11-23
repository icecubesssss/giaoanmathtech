#!/usr/bin/env python3
"""Sinh 2 việc Gemini: ĐỀ KIỂM TRA CHƯƠNG X 9C (40′, Thầy chốt 21/11/2026) — tờ đề + đáp án/barem.

Buổi 2 chương X (t33): Phiếu 2 luyện tập chung (50′) + KT chương X (40′).
Đề cũ 12/11 (45′, bám phiếu A/C cũ) LÀM LẠI. Claude chốt sơ đồ — mọi câu lấy từ đề THẬT, số liệu đã soi
ảnh đề gốc và kiểm bằng fractions 21/11/2026; Gemini viết chữ; ma trận do lap_kt_ch10_9c.py sinh từ SO_DO.

Luật áp: NB = MỘT bước (trắc nghiệm cho sẵn r, l, h) · không câu nào trùng Phiếu 1, Phiếu 2 ch.X
· không dạng 0% đề Sở (C10-03 nón Pythagore, C10-08 lật chai) · VD ≈ 20% phút.

    python3 scripts/gemini/viec_kt_ch10_9c.py
    python3 scripts/gemini/tho.py --mot kt-9c-ch10-de
    python3 scripts/gemini/tho.py --mot kt-9c-ch10-dap-an
    python3 scripts/gemini/lap_kt_ch10_9c.py [--ghi]
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
D = "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-10-hinh-khoi-trong-thuc-tien"
MAU = "inputs/seeds/lop-9/dai-so/lop-c/chuong-08-xac-suat-cua-bien-co/kiem-tra-chuong"

# Nguồn (ngân hàng inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-10.json, mã câu trong ngoặc) — đã soi ảnh đề gốc.
NGUON = {
    "Câu 1": "SGK Toán 9 tập hai (KNTT), Bài tập cuối chương X, Bài 10.20 (sgk-10.20)",
    "Câu 2": "Học kì II THCS Nghĩa Tân 2025--2026, Bài IV.1a — chuyển thành trắc nghiệm (ck2-nghia-tan-2025-IV1)",
    "Câu 3": "Cuối kì II Phòng GD\\&ĐT Gia Lâm 2024--2025, Bài IV.1a — chuyển thành trắc nghiệm (ck2-gia-lam-2024-IV1)",
    "Câu 4": "Tách bước đổi đơn vị của Bài IV.1b cùng đề Gia Lâm (ck2-gia-lam-2024-IV1)",
    "Câu 5": "Cuối kì II THCS Phúc Đồng 2025--2026, đề số 902, Bài IV.1 (ck2-phuc-dong-2025-IV1)",
    "Câu 6": "Thi thử vào 10 lần 1 Phòng GD\\&ĐT Quốc Oai 2024--2025, Câu 2.2 (v10-quoc-oai-l1-2024-2.2) — thêm ý a)",
    "Câu 7": "Học kì II THCS\\&THPT M.V. Lômônôxốp 2025--2026, Bài IV.1 (ck2-lomonoxop-2025-IV1)",
    "Câu 8": "Học kì II THCS Nguyễn Du (Hoàn Kiếm) 2025--2026, Bài IV.1 (ck2-nguyen-du-2025-IV1)",
}

# (câu, nội dung ma trận, mức, điểm, phút, hình thức, đáp án ngắn) — kiểm bằng fractions 21/11/2026
SO_DO = [
    ("Câu 1", "Diện tích xung quanh hình nón biết $R$, $l$ (C10-02)", "NB", 0.5, 2, "trắc nghiệm", "D. $10\\pi$ cm$^2$"),
    ("Câu 2", "Thể tích hình cầu biết bán kính (C10-02)", "NB", 0.5, 2, "trắc nghiệm", "B. $4{,}5\\pi$ cm$^3$"),
    ("Câu 3", "Thể tích hình trụ biết $r$, $h$ (C10-02)", "NB", 0.5, 2, "trắc nghiệm", "C. $500\\pi$ cm$^3$"),
    ("Câu 4", "Đổi đơn vị: lít sang cm$^3$ (bước của Câu IV.1)", "NB", 0.5, 2, "trắc nghiệm", "A. $1500$ cm$^3$"),
    ("Câu 5a", "Diện tích xung quanh hình trụ, đề cho đường kính (Câu IV.1a, C10-02)", "NB", 1.0, 3, "tự luận", "$150\\pi\\approx 471$ cm$^2$"),
    ("Câu 5b", "Thực tế một khối: diện tích lăn $2000$ vòng, đổi m$^2$, tính tiền (C10-05)", "TH", 1.0, 5, "tự luận", "$94{,}2$ m$^2$; $1\\,582\\,560$ đồng"),
    ("Câu 6a", "Thể tích hình nón, đọc số đo trên hình (C10-02)", "NB", 1.0, 3, "tự luận", "$144\\pi\\approx 452{,}16$ cm$^3$"),
    ("Câu 6b", "Thực tế: thời gian cát chảy hết, làm tròn đến phút (C10-05)", "TH", 1.0, 4, "tự luận", "$\\approx 30$ phút"),
    ("Câu 7a", "Thể tích hình trụ (C10-02)", "NB", 1.0, 3, "tự luận", "$24\\pi$ cm$^3$"),
    ("Câu 7b", "Đúc lại giữ nguyên thể tích: tính ngược chiều cao (C10-04, C10-06)", "TH", 1.0, 4, "tự luận", "$6$ cm"),
    ("Câu 8a", "Thể tích cốc hình trụ, đề cho đường kính (C10-02)", "NB", 0.5, 2, "tự luận", "$135\\pi\\approx 423{,}9$ cm$^3$"),
    ("Câu 8b", "Vật chìm: thể tích bi bằng thể tích nước dâng, tìm bán kính (C10-07)", "VD", 1.5, 8, "tự luận", "$R=\\sqrt[3]{13{,}5}\\approx 2{,}38$ cm"),
]

DUNG = {"Câu 1.": "D", "Câu 2.": "B", "Câu 3.": "C", "Câu 4.": "A"}
DIEM_Y = {"5a": 1.0, "5b": 1.0, "6a": 1.0, "6b": 1.0, "7a": 1.0, "7b": 1.0, "8a": 0.5, "8b": 1.5}

CHUNG = r'''Bạn là thợ soạn đề kiểm tra Toán 9 (HÌNH HỌC — kiểm tra chương X "Một số hình khối trong thực tiễn": hình trụ, hình nón, hình cầu) cho học sinh lớp 9 TẦNG C (học lực trung bình, ôn thi vào 10 Hà Nội). Đề 40 phút, thang 10 điểm. Làm CẨN THẬN, KHÔNG bịa đề: dùng ĐÚNG số liệu và lời đề trong SƠ ĐỒ ĐỀ bên dưới (giáo viên đã chốt từ đề kiểm tra thật, đã soi ảnh đề gốc và kiểm đáp số bằng máy), không đổi số, không thêm bớt câu, ý.

KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm cuối prompt.

## SƠ ĐỒ ĐỀ (bất di bất dịch)
PHẦN I. TRẮC NGHIỆM (2,0 điểm) — mỗi câu 0,5 điểm, 4 phương án, đúng MỘT phương án.
- Câu 1. "Cho hình nón có bán kính đáy $R=2$ cm, độ dài đường sinh $l=5$ cm. Diện tích xung quanh của hình nón đã cho bằng" Phương án theo đúng thứ tự A, B, C, D: $\dfrac{10\pi}{3}$ cm$^2$ ; $\dfrac{50\pi}{3}$ cm$^2$ ; $20\pi$ cm$^2$ ; $10\pi$ cm$^2$. Đúng: D ($S_{xq}=\pi R l=\pi\cdot 2\cdot 5=10\pi$).
- Câu 2. "Một viên bi sắt có dạng hình cầu với bán kính $1{,}5$ cm. Thể tích của viên bi là" Phương án A–D: $3\pi$ cm$^3$ ; $4{,}5\pi$ cm$^3$ ; $9\pi$ cm$^3$ ; $13{,}5\pi$ cm$^3$. Đúng: B ($V=\dfrac{4}{3}\pi R^3=\dfrac{4}{3}\pi\cdot 1{,}5^3=4{,}5\pi$).
- Câu 3. "Một bình thủy tinh hình trụ có bán kính đáy $5$ cm, chiều cao $20$ cm. Thể tích của bình là" Phương án A–D: $100\pi$ cm$^3$ ; $200\pi$ cm$^3$ ; $500\pi$ cm$^3$ ; $2000\pi$ cm$^3$. Đúng: C ($V=\pi r^2h=\pi\cdot 5^2\cdot 20=500\pi$).
- Câu 4. "Đổ $1{,}5$ lít nước vào một bình. Lượng nước đã đổ vào bình bằng" Phương án A–D: $1500$ cm$^3$ ; $150$ cm$^3$ ; $15\,000$ cm$^3$ ; $15$ cm$^3$. Đúng: A ($1$ lít $=1$ dm$^3=1000$ cm$^3$ nên $1{,}5$ lít $=1500$ cm$^3$).

PHẦN II. TỰ LUẬN (8,0 điểm):
- Câu 5 (2,0 điểm). Đề: "Một cái trục lăn sơn có dạng hình trụ. Đường kính ống là $6$ cm, chiều dài trục là $25$ cm (lấy $\pi\approx 3{,}14$)."
  a) (1,0 điểm) Tính diện tích xung quanh của trục lăn sơn. ⇒ bán kính đáy $r=6:2=3$ (cm); $S_{xq}=2\pi r h=2\pi\cdot 3\cdot 25=150\pi\approx 150\cdot 3{,}14=471$ (cm$^2$).
  b) (1,0 điểm) "Tính số tiền phải trả sau khi lăn hết $2000$ vòng sơn liên tiếp, biết cứ $1$ m$^2$ sơn hết $16\,800$ đồng chi phí." ⇒ mỗi vòng lăn, trục sơn được diện tích bằng $S_{xq}=471$ cm$^2$; $2000$ vòng: $471\cdot 2000=942\,000$ (cm$^2$) $=94{,}2$ (m$^2$); số tiền $94{,}2\cdot 16\,800=1\,582\,560$ (đồng).
- Câu 6 (2,0 điểm). Đề (CÓ HÌNH — máy tự chèn hình, bạn chỉ viết chữ): "Một chiếc đồng hồ cát được tạo bởi hai hình nón bằng nhau, có mặt cắt và kích thước như Hình 1. Người ta đổ đầy cát vào một nửa (một hình nón) rồi úp ngược cho cát chảy (lấy $\pi\approx 3{,}14$)." Hình 1: mặt cắt là hai tam giác cân chung đỉnh; nửa dưới ghi chiều cao $12$ cm, cạnh đáy (đường kính đáy hình nón) $12$ cm.
  a) (1,0 điểm) Tính thể tích lượng cát đã đổ vào đồng hồ. ⇒ bán kính đáy $r=12:2=6$ (cm), chiều cao $h=12$ cm; $V=\dfrac{1}{3}\pi r^2h=\dfrac{1}{3}\pi\cdot 6^2\cdot 12=144\pi\approx 452{,}16$ (cm$^3$).
  b) (1,0 điểm) "Biết rằng lượng cát chảy mỗi phút là $15$ cm$^3$. Hỏi sau bao lâu cát chảy hết? (làm tròn đến đơn vị phút)" ⇒ thời gian $452{,}16:15=30{,}144\approx 30$ (phút).
- Câu 7 (2,0 điểm). Đề: "Một khối sắt hình trụ có bán kính đáy $4$ cm và chiều cao $1{,}5$ cm, được nung chảy và đúc thành một khối sắt hình trụ mới có bán kính đáy $2$ cm." (đề gốc KHÔNG cho giá trị gần đúng của $\pi$ ⇒ giữ $\pi$ trong kết quả)
  a) (1,0 điểm) Tính thể tích của khối sắt ban đầu. ⇒ $V=\pi r^2h=\pi\cdot 4^2\cdot 1{,}5=24\pi$ (cm$^3$).
  b) (1,0 điểm) Tính chiều cao của khối sắt mới, bỏ qua sự hao hụt trong quá trình đúc. ⇒ bỏ qua hao hụt nên thể tích khối mới bằng thể tích khối ban đầu, $24\pi$ cm$^3$; gọi $h'$ (cm) là chiều cao khối mới: $\pi\cdot 2^2\cdot h'=24\pi$, suy ra $4h'=24$, $h'=6$ (cm).
- Câu 8 (2,0 điểm). Đề: "Một cốc nước thủy tinh hình trụ có đường kính đáy $6$ cm, chiều cao $15$ cm, đang đựng một lượng nước. Lấy $\pi\approx 3{,}14$."
  a) (0,5 điểm) Tính thể tích của cốc thủy tinh. ⇒ $r=6:2=3$ (cm); $V=\pi r^2h=\pi\cdot 3^2\cdot 15=135\pi\approx 423{,}9$ (cm$^3$).
  b) (1,5 điểm) "Người ta thả một viên bi bằng thủy tinh có dạng hình cầu vào cốc nước, viên bi chìm xuống đáy cốc làm cho cột nước dâng cao thêm $2$ cm và nước không tràn ra ngoài cốc. Tính bán kính của viên bi (làm tròn đến chữ số thập phân thứ hai)." ⇒ viên bi chìm hoàn toàn, nước không tràn nên thể tích viên bi bằng thể tích phần nước dâng thêm (hình trụ bán kính đáy $3$ cm, cao $2$ cm): $V_{\text{bi}}=\pi\cdot 3^2\cdot 2=18\pi$ (cm$^3$); gọi $R$ (cm) là bán kính viên bi: $\dfrac{4}{3}\pi R^3=18\pi$, suy ra $R^3=13{,}5$, $R=\sqrt[3]{13{,}5}\approx 2{,}38$ (cm).

## Luật trình bày (giáo viên đã chốt — vi phạm là bị trả lại)
1. Đề nêu MỤC TIÊU rõ, ghi ĐỦ giả thiết. Không văn nói, không xưng hô: cấm "em", "các em", "Theo em", "hôm nay", "Kiểm" (phải "Xét"/"Kiểm tra"), "Soi". Không viết tắt.
2. Toán trong $…$ (mọi con số, kể cả số trong câu chữ: "$2000$ vòng", "$15$ cm$^3$"); số thập phân viết $1{,}5$; số lớn tách lớp nghìn bằng \, ($1\,582\,560$); phân số dùng \dfrac; đơn vị viết ngoài $…$ kiểu "$6$ cm", "cm$^2$", "m$^2$", "cm$^3$". KHÔNG dùng dấu chấm phẩy ";" nối hai công thức (xuống dòng [[br]] thay vì chấm phẩy). Không dùng \times — dùng \cdot. Không dùng \smallskip. JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).
3. Lời giải trình bày như bài thi, MỖI BƯỚC MỘT DÒNG ([[br]]), dừng đúng chỗ, mỗi ý kết bằng câu "Vậy …". Khuôn: nêu bán kính (nếu đề cho đường kính) → viết công thức rồi thay số trên cùng dòng → kết quả có đơn vị → "Vậy …". Bài thực tế: mỗi phép đổi đơn vị / phép nhân chia một dòng. Không dùng dấu ⇔.
4. TỰ TÍNH LẠI mọi đáp số; thấy sơ đồ sai thì ghi vào "ghi_chu" (KHÔNG tự đổi số).
'''

VIEC_DE = r'''
## Việc của bạn: viết TỜ ĐỀ học sinh (không in đáp án)
Khuôn JSON: y như "Mẫu tờ đề" (đề kiểm tra chương VII+VIII lớp 9C đã dựng) cuối prompt. 5 chặng, "title" để RỖNG "", "teacher_note" để "".
- Chặng {"kind":"review","number":1}: para "\\textbf{PHẦN I. TRẮC NGHIỆM (2,0 điểm).} \\textit{Mỗi câu 0,5 điểm. Chọn phương án đúng.}", rồi 4 problem Câu 1.–Câu 4.: "type":"problem","label":"Câu 1.","level":1,"tier":"onclass","dang_id":"NB1"…"NB4","statement": câu hỏi,"options": 4 chuỗi ĐÚNG thứ tự trong sơ đồ (không ghi "A."), "answer": chữ cái đúng.
- Chặng {"kind":"concept","number":2}: para "\\textbf{PHẦN II. TỰ LUẬN (8,0 điểm).}" rồi problem "Câu 5." (level 2, dang_id "TH1"), statement "\\textbf{(2,0 điểm)} Một cái trục lăn sơn …[[br]]a) \\textbf{(1,0 điểm)} …[[br]]b) \\textbf{(1,0 điểm)} …".
- Chặng {"kind":"practice1","number":3}: problem "Câu 6." (level 2, dang_id "TH2", "\\textbf{(2,0 điểm)} Một chiếc đồng hồ cát …[[br]]a) \\textbf{(1,0 điểm)} …[[br]]b) \\textbf{(1,0 điểm)} …" — KHÔNG tự vẽ hình, chỉ viết "như Hình 1") và problem "Câu 7." (level 2, dang_id "TH3", "\\textbf{(2,0 điểm)} …[[br]]a) \\textbf{(1,0 điểm)} …[[br]]b) \\textbf{(1,0 điểm)} …").
- Chặng {"kind":"practice2","number":4}: problem "Câu 8." (level 3, dang_id "VD1"), "\\textbf{(2,0 điểm)} Một cốc nước thủy tinh …[[br]]a) \\textbf{(0,5 điểm)} …[[br]]b) \\textbf{(1,5 điểm)} …".
- Chặng {"kind":"reflection","number":5}: para "\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}".
Không có "solution", không hình, không writelines, không thẻ [NB]/[TH]/[VD] trong statement, không ghi nguồn đề trong tờ đề.

## Đầu ra
JSON đúng schema: {"stages": [5 chặng], "ghi_chu": "chỗ nghi ngờ hoặc chuỗi rỗng"}.
'''

VIEC_DA = r'''
## Việc của bạn: viết ĐÁP ÁN + BAREM (tài liệu giáo viên)
Khuôn: y như các chặng 2–5 của "Mẫu đáp án" (đáp án kiểm tra chương VII+VIII lớp 9C) cuối prompt — mỗi khối là "type":"para" với "text". Chặng 1 (ma trận) KHÔNG phải viết, máy tự sinh. Hình của Câu 6 máy tự chèn — KHÔNG vẽ.
Mỗi bước chấm kết thúc bằng " \\hfill \\textit{(0,25đ)}" (bước 0,5 điểm thì "(0,5đ)"); TỔNG điểm các bước của mỗi ý PHẢI đúng bằng điểm của ý (5a 1,0 · 5b 1,0 · 6a 1,0 · 6b 1,0 · 7a 1,0 · 7b 1,0 · 8a 0,5 · 8b 1,5). Mỗi dòng một bước, ngăn bằng [[br]]. Mỗi ý bắt đầu bằng "[[br]]a) ", "[[br]]b) " (chữ cái thường, ngay sau [[br]]).
Gợi ý chia điểm: 5a — bán kính $0{,}25$, công thức + thay số $0{,}5$, Vậy $0{,}25$; 5b — diện tích $2000$ vòng $0{,}25$, đổi ra m$^2$ $0{,}25$, số tiền $0{,}25$, Vậy $0{,}25$; 6a — bán kính và chiều cao $0{,}25$, công thức + thay số $0{,}5$, Vậy $0{,}25$; 6b — phép chia $0{,}5$, làm tròn $0{,}25$, Vậy $0{,}25$; 7a — công thức + thay số $0{,}75$, Vậy $0{,}25$; 7b — nêu thể tích không đổi $0{,}25$, lập đẳng thức $0{,}25$, tính $h'$ $0{,}25$, Vậy $0{,}25$; 8a — bán kính + công thức + thay số $0{,}25$, Vậy $0{,}25$; 8b — lập luận thể tích bi bằng thể tích nước dâng $0{,}5$, tính $18\pi$ $0{,}25$, lập đẳng thức $0{,}25$, $R^3=13{,}5$ $0{,}25$, $R\approx 2{,}38$ và Vậy $0{,}25$.
Trả về đúng 4 chặng, "teacher_note" để "":
- {"kind":"concept","number":2,"title":"Đáp án Phần I và Câu 5"}: para đáp án Phần I ("\\textbf{PHẦN I (2,0 điểm).} Mỗi câu đúng $0{,}5$ điểm.[[br]]\\textbf{1 – D} (lí do ngắn bằng phép tính) …" — chữ cái PHẢI là 1 – D, 2 – B, 3 – C, 4 – A, mỗi câu một dòng), rồi para "\\textbf{Câu 5 (2,0 điểm).}[[br]]a) …".
- {"kind":"practice1","number":3,"title":"Đáp án Câu 6 và Câu 7"}: para Câu 6 ("\\textbf{Câu 6 (2,0 điểm).}[[br]]a) …"), para Câu 7 ("\\textbf{Câu 7 (2,0 điểm).}[[br]]a) …").
- {"kind":"practice2","number":4,"title":"Đáp án Câu 8"}: para Câu 8 ("\\textbf{Câu 8 (2,0 điểm).}[[br]]a) …").
- {"kind":"reflection","number":5,"title":"Biểu điểm tổng hợp"}: para tóm tắt điểm từng câu/ý (như mẫu), para "\\textbf{Tổng: 10,0 điểm.} Học sinh giải cách khác đúng vẫn cho điểm tối đa từng phần." + lỗi trừ điểm đặc thù: dùng đường kính thay bán kính trong công thức không cho điểm phần thay số của ý đó; thiếu hoặc sai đơn vị trừ $0{,}25$đ mỗi bài; làm tròn sai yêu cầu đề trừ $0{,}25$đ; thiếu câu "Vậy" trừ $0{,}25$đ mỗi bài; Câu 7 thay $\pi\approx 3{,}14$ cho đáp số gần đúng ($75{,}36$ cm$^3$) vẫn cho đủ điểm; Câu 8b không nêu lí do thể tích bi bằng thể tích nước dâng thêm trừ $0{,}25$đ.

## Đầu ra
JSON đúng schema: {"stages": [4 chặng], "ghi_chu": "chỗ nghi ngờ hoặc chuỗi rỗng"}.
'''


def main():
    de = json.loads((REPO / MAU / "de-kiem-tra-chuong-vii-viii.json").read_text())
    da = json.loads((REPO / MAU / "ma-tran-va-dap-an-kiem-tra-chuong-vii-viii.json").read_text())
    for vid, phan, mau in (
        ("kt-9c-ch10-de", VIEC_DE, "\n\n## Mẫu tờ đề (chương VII+VIII 9C, chỉ để xem khuôn JSON — KHÔNG chép nội dung)\n" + json.dumps(de["stages"], ensure_ascii=False)),
        ("kt-9c-ch10-dap-an", VIEC_DA, "\n\n## Mẫu đáp án (chương VII+VIII 9C, chỉ để xem khuôn JSON — KHÔNG chép nội dung)\n" + json.dumps(da["stages"][1:], ensure_ascii=False)),
    ):
        viec = {"id": vid, "model": "gemini-3.8-flash-high", "prompt": CHUNG + phan + mau,
                "files": [], "schema": "scripts/gemini/schema/dung-chang-phieu.json", "timeout": "1200s",
                "meta": {"loai": "de-kiem-tra", "seed_dich": f"{D}/kiem-tra-chuong/"}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print("Đã ghi", out.relative_to(REPO), f"({len(viec['prompt'])//1000}k ký tự)")


if __name__ == "__main__":
    main()
