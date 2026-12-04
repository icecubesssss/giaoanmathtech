#!/usr/bin/env python3
"""Sinh 3 việc Gemini — KHUNG A cho 3 ĐỀ CHÍNH THỨC CK1 lớp 9 (Thầy duyệt 02/12/2026).

Claude chốt cấu trúc bằng code (scripts/ck1_ct_lop9_khung_a.py: bỏ ý, chuyển ý, đánh nhãn, điểm);
Gemini viết CHỮ: lời giải Bài IV.1 chia lại 1,0đ (4 mốc 0,25) + lưu ý chấm Bài I, Bài III.
Kết quả storage/gemini/xong/ck1ct-a-ct{1,2,3}.json ⇒ Claude soát rồi chép vào CHU của
scripts/ck1_ct_lop9_khung_a.py, chạy lại scripts/de_chinh_thuc_ck1_lop9.py.

    python3 scripts/gemini/viec_ck1_ct_lop9_a.py
    python3 scripts/gemini/tho.py --tien-to ck1ct-a- --song-song 3
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

CHUNG = r'''Bạn là thợ sửa ĐỀ KIỂM TRA CUỐI HỌC KÌ I Toán 9 (Hà Nội, sách Kết nối tri thức, 90 phút, tự luận). Làm CẨN THẬN, CHỈ làm đúng phạm vi, KHÔNG đổi số liệu đề, KHÔNG đổi đáp số, KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Bối cảnh: giáo viên đã chốt khung mới (12 ý, tổng 10 điểm)
- Bài I (2,5đ): 1) (0,5đ) câu căn thức DẠNG SỐ (chuyển từ Bài III cũ lên); 2) Cho hai biểu thức A, B …: a) 0,5 · b) 1,0 · c) 0,5 (chính là ý 1, 2, 3 của Bài I cũ, chỉ đánh nhãn lại).
- Bài II (2,0đ): bài toán lập hệ (giữ nguyên).
- Bài III (1,0đ): "Giải phương trình và bất phương trình sau" — 1) 0,5 · 2) 0,5 (là ý 2, ý 3 của Bài III cũ). Ý hệ phương trình và một ý căn dạng số cũ đã BỊ BỎ.
- Bài IV (4,0đ): 1) bài lượng giác thực tế, giữ nguyên đề, NÂNG từ 0,5đ lên 1,0đ; 2) hình đường tròn a, b, c mỗi ý 1,0 (giữ).
- Bài V (0,5đ): giữ.

## Việc của bạn (3 phần)
### Phần 1 — "iv1": viết lại lời giải Bài IV.1 thang 1,0 điểm
- Giữ NGUYÊN cách giải, kí hiệu điểm, số liệu và đáp số của lời giải cũ bên dưới (đáp số đã kiểm bằng máy). Chỉ tách bước rõ hơn và chia lại điểm.
- Đúng 4 mốc, mỗi mốc 0,25 điểm (tổng "diem" đúng 1.0). Gợi ý chia mốc như barem đề thật: (1) gọi tên/mô tả hình: đoạn nào là gì, vuông góc ở đâu, góc bao nhiêu; (2) xét tam giác vuông và viết đúng hệ thức tỉ số lượng giác; (3) thay số, tính và làm tròn đúng yêu cầu đề; (4) câu kết luận "Vậy …" có đơn vị.
- MỖI phần tử của mảng là MỘT dòng lời giải: dòng kết thúc một mốc chấm có "diem" = 0.25, dòng khác "diem" = 0. Không gộp hai bước vào một dòng dài.
- Trình bày như bài thi: "Xét", "Ta có", "Suy ra", "Vậy". Không văn nói, không xưng hô, không viết tắt (trừ "ĐKXĐ"), KHÔNG dùng $\Leftrightarrow$. Toán đặt trong $…$; góc \widehat{…}; số thập phân dùng dấu phẩy kiểu {,} như $8{,}6$. KHÔNG thêm câu "Vẽ hình" (bài có sẵn hình minh hoạ).
### Phần 2 — "note_I": lưu ý chấm Bài I (một đoạn ngắn, 1–3 câu)
- Gộp nội dung lưu ý cũ của Bài I (đổi số ý cho khớp nhãn mới: ý 1 cũ → ý 2a, ý 3 cũ → ý 2c …) với lưu ý cho ý 1 mới (căn thức dạng số — lấy ý từ câu "Ý 4, 5 (căn thức dạng số)…" trong lưu ý cũ Bài III, chỉ giữ phần đúng với câu ý 1 mới; câu ý 1 là tính giá trị thì không nhắc ĐKXĐ phương trình; là phương trình chứa căn thì nhắc điều kiện vế phải).
- Gọi ý theo nhãn mới: "Ý 1", "Ý 2a", "Ý 2b", "Ý 2c".
### Phần 3 — "note_III": lưu ý chấm Bài III mới (1–2 câu)
- Từ lưu ý cũ Bài III, BỎ câu nói về "Ý 4, 5 (căn thức dạng số)" và mọi ý nói về hệ phương trình; đổi số ý cho khớp nhãn mới ("Ý 1" = phương trình, "Ý 2" = bất phương trình).

## Tự soát trước khi trả
- Tính lại đáp số IV.1 (ghi phép tính kiểm vào "ghi_chu"); tổng điểm iv1 = 1.0; không có dòng nháp, không có câu "viết lại", không có chữ tiếng Anh.
- Chuỗi JSON: gạch chéo ngược nhân đôi (\\widehat, \\dfrac, \\tan…). Dấu % phải viết \\%.
- Nghi ngờ gì về đề/đáp án thì ghi vào "ghi_chu", KHÔNG tự đổi.

## Đầu ra
JSON đúng schema: {"iv1": [{"text": "...", "diem": 0}, ...], "note_I": "...", "note_III": "...", "ghi_chu": "..."}

## DỮ LIỆU ĐỀ NÀY
'''

DU_LIEU = {
    "ct1": r'''### Bài IV.1 (đề giữ nguyên, nay 1,0 điểm)
Một cây cau có bóng in trên mặt đất dài $6$ m khi tia nắng mặt trời tạo với mặt đất một góc $55^\circ$. Tính chiều cao của cây cau (kết quả làm tròn đến chữ số thập phân thứ nhất).
Hình minh hoạ có sẵn: cây $AB$ thẳng đứng, $B$ là gốc cây trên mặt đất, $C$ là đầu bóng, $BC = 6$ m, góc tại $C$ là $55^\circ$, vuông tại $B$.
Lời giải cũ (thang 0,5đ; mỗi dòng; [0,25] là mốc):
- Gọi $AB$ là chiều cao cây cau ($AB \perp BC$), $BC$ là bóng trên mặt đất ($BC = 6$ m).
- Góc tia nắng với mặt đất là $\widehat{ACB} = 55^\circ$.
- Xét tam giác $ABC$ vuông tại $B$: $AB = BC \cdot \tan \widehat{ACB} = 6 \cdot \tan 55^\circ$ [0,25]
- $AB \approx 6 \cdot 1{,}4281 \approx 8{,}6$ (m).
- Vậy cây cau cao khoảng $8{,}6$ mét. [0,25]
Đáp số đúng: $6\tan 55^\circ \approx 8{,}569 \approx 8{,}6$ m.

### Bài I mới (để biết nhãn)
1) (0,5đ) Tính: $5 - 2\sqrt{27} + \sqrt{(\sqrt{3}-2)^2}$.   (đáp số $7 - 7\sqrt{3}$)
2) Cho $A = \dfrac{\sqrt{x}}{\sqrt{x}+3}$ và $B = \dfrac{x+9}{x-9} - \dfrac{3}{\sqrt{x}-3}$ với $x \ge 0; x \ne 9$.
 a) Tính $A$ khi $x = 4 - 2\sqrt{3}$. b) Rút gọn $B$. c) Cho $P = A \cdot B$. Tìm $x$ để $P = \dfrac{1}{4}$ (giải ra $x = 9$, loại ⇒ không có $x$).
Lưu ý cũ Bài I: "Bẫy loại nghiệm: giải ra $x = 9$ phải đối chiếu ĐKXĐ để kết luận không có $x$ thoả mãn."
Lưu ý cũ Bài III: "Phương trình chứa ẩn ở mẫu luôn phải có bước đối chiếu ĐKXĐ. Ý 4, 5 (căn thức dạng số): luôn viết $\sqrt{A^2} = |A|$ rồi xét dấu $A$; phương trình chứa căn phải có ĐKXĐ hoặc điều kiện vế phải."
### Bài III mới
1) $\dfrac{2x}{x+1} - \dfrac{3}{x-2} = 2$ (phương trình chứa ẩn ở mẫu, nghiệm $x = \dfrac{1}{5}$).  2) $\dfrac{2x-3}{4} - 1 \le \dfrac{x+1}{3}$ (bất phương trình, $x \le 12{,}5$).
''',
    "ct2": r'''### Bài IV.1 (đề giữ nguyên, nay 1,0 điểm)
Một chiếc máy bay cất cánh tạo với phương nằm ngang một góc $24^\circ$. Hỏi sau khi bay được quãng đường $12$ km theo đường bay thì máy bay đạt độ cao bao nhiêu kilômét so với mặt đất? (Làm tròn đến chữ số thập phân thứ hai).
Hình minh hoạ có sẵn: $A$ là điểm cất cánh, $C$ là vị trí máy bay, $AC = 12$ km, $B$ là hình chiếu của $C$ trên mặt đất, vuông tại $B$, góc tại $A$ là $24^\circ$.
Lời giải cũ (thang 0,5đ):
- Gọi $AC$ là quãng đường máy bay đã bay ($AC = 12$ km), $BC$ là độ cao so với mặt đất ($BC \perp AB$).
- Góc cất cánh là $\widehat{CAB} = 24^\circ$.
- Xét tam giác $ABC$ vuông tại $B$, ta có: $BC = AC \cdot \sin \widehat{CAB} = 12 \cdot \sin 24^\circ$ [0,25]
- $BC \approx 12 \cdot 0{,}4067 \approx 4{,}88$ (km).
- Vậy máy bay đạt độ cao khoảng $4{,}88$ km. [0,25]
Đáp số đúng: $12\sin 24^\circ \approx 4{,}881 \approx 4{,}88$ km.

### Bài I mới (để biết nhãn)
1) (0,5đ) Tìm $x$ biết: $\sqrt{x^2-6x+9} = 2x - 1$.   (điều kiện $2x - 1 \ge 0$; nghiệm $x = \dfrac{4}{3}$, loại $x = -2$)
2) Cho $A = \dfrac{\sqrt{x}+1}{\sqrt{x}-2}$ và $B = \dfrac{\sqrt{x}}{\sqrt{x}+2} + \dfrac{4\sqrt{x}}{x-4}$ với $x \ge 0; x \ne 4$.
 a) Tính $A$ khi $x = 25$. b) Rút gọn $B$. c) Cho $P = \dfrac{B}{A}$. Tìm các giá trị nguyên của $x$ để $P \le \dfrac{1}{2}$ (đáp số $x \in \{0; 1\}$).
Lưu ý cũ Bài I: "Học sinh nhớ lấy nghiệm $x = 0$ (thoả mãn điều kiện không âm)."
Lưu ý cũ Bài III: "Bất phương trình: lưu ý chia số âm đổi chiều. Ý 4, 5 (căn thức dạng số): luôn viết $\sqrt{A^2} = |A|$ rồi xét dấu $A$; phương trình chứa căn phải có ĐKXĐ hoặc điều kiện vế phải."
### Bài III mới
1) $(2x-5)(x+3) = 0$ (phương trình tích).  2) $3x - 4 < 5(x-2)$ (bất phương trình, chia cho số âm đổi chiều, $x > 3$).
''',
    "ct3": r'''### Bài IV.1 (đề giữ nguyên, nay 1,0 điểm)
Một ngọn hải đăng cao $45$ m so với mặt nước biển. Từ đỉnh ngọn hải đăng, một người quan sát nhìn thấy một con thuyền đang neo đậu trên biển dưới một góc hạ $28^\circ$. Tính khoảng cách từ chân ngọn hải đăng đến con thuyền (kết quả làm tròn đến mét).
Hình minh hoạ có sẵn: tháp $AB$ thẳng đứng ($A$ đỉnh, $B$ chân), $AB = 45$ m, $C$ là thuyền, tia nằm ngang qua $A$ vẽ nét đứt, góc hạ $28^\circ$ giữa tia nằm ngang và $AC$; vuông tại $B$.
Lời giải cũ (thang 0,5đ):
- Gọi $AB$ là chiều cao ngọn hải đăng ($AB \perp BC$ tại chân tháp $B$, $AB = 45$ m).
- Góc hạ bằng góc nâng: $\widehat{ACB} = 28^\circ$ (hai góc so le trong).
- Xét tam giác $ABC$ vuông tại $B$: $BC = \dfrac{AB}{\tan \widehat{ACB}} = \dfrac{45}{\tan 28^\circ}$ [0,25]
- $BC \approx \dfrac{45}{0{,}5317} \approx 85$ (m).
- Vậy khoảng cách từ chân ngọn hải đăng đến con thuyền khoảng $85$ mét. [0,25]
Đáp số đúng: $45/\tan 28^\circ \approx 84{,}63 \approx 85$ m.

### Bài I mới (để biết nhãn)
1) (0,5đ) Tính giá trị biểu thức: $M = \dfrac{14}{3+\sqrt{2}} + \sqrt{(1-2\sqrt{2})^2}$.   (trục căn thức, $\sqrt{A^2} = |A|$; đáp số $M = 5$)
2) Cho $A = \dfrac{\sqrt{x}}{\sqrt{x}-3}$ và $B = \dfrac{x-3}{x-9} - \dfrac{1}{3-\sqrt{x}}$ với $x > 0; x \ne 9$.
 a) Tính $A$ khi $x = 16$. b) Chứng minh $B = \dfrac{\sqrt{x}(\sqrt{x}+1)}{x-9}$. c) Cho $P = \dfrac{B}{A}$. So sánh $P$ với $\sqrt{P}$.
Lưu ý cũ Bài I: "Bẫy đổi dấu: $3-\sqrt{x} = -(\sqrt{x}-3)$ có dấu trừ phía trước thành $+$. Bẫy so sánh: vì $0 < P < 1$ nên $\sqrt{P} > P$."
Lưu ý cũ Bài III: "Ý b: $x = 0$ vi phạm ĐKXĐ nên phải loại, không kết luận phương trình có 2 nghiệm. Ý 4, 5 (căn thức dạng số): luôn viết $\sqrt{A^2} = |A|$ rồi xét dấu $A$; phương trình chứa căn phải có ĐKXĐ hoặc điều kiện vế phải."
### Bài III mới
1) $\dfrac{x+2}{x-2} - \dfrac{1}{x} = \dfrac{2}{x(x-2)}$ (ẩn ở mẫu; ĐKXĐ $x \ne 0, x \ne 2$; giải ra $x = 0$ hoặc $x = -1$, loại $x = 0$).  2) $\dfrac{3x+5}{2} - 1 \ge x + 2$ (bất phương trình).
''',
}

for k, du_lieu in DU_LIEU.items():
    viec = {
        "id": f"ck1ct-a-{k}",
        "model": "gemini-4-hydrogen-medium",
        "prompt": CHUNG + du_lieu,
        "files": [],
        "schema": "scripts/gemini/schema/ck1-ct-khung-a.json",
        "timeout": "900s",
        "meta": {"loai": "ck1-ct-khung-a", "script": "scripts/ck1_ct_lop9_khung_a.py", "de": k},
    }
    p = REPO / "storage/gemini/hang-doi" / f"{viec['id']}.json"
    p.write_text(json.dumps(viec, ensure_ascii=False, indent=2))
    print("ghi", p.relative_to(REPO))
