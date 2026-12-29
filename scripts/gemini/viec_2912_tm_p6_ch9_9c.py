#!/usr/bin/env python3
"""Giao Gemini (29/12/2026): chữ mô tả thuyết minh ch.IX 9C cho phiếu 2, 3, 4 (khớp seed đã sửa) + dòng TM và
lời giải bài BTVN thay ở phiếu 6 (GK2 Nhật Tân 2024–2025, MF·ME = MB·MC). Claude chốt số câu/mã/nguồn bằng script.
  .venv/bin/python scripts/gemini/viec_2912_tm_p6_ch9_9c.py → python3 scripts/gemini/tho.py --mot tm-p6-2912-ch9-9c --tu-duyet
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/tm-p6-2912-ch9.json"

P = r'''Bạn là giáo viên Toán viết THUYẾT MINH chương (văn bản cho tổ chuyên môn duyệt) và một lời giải hình học lớp 9 (SGK Kết nối tri thức), lớp học sinh yếu–trung bình (lớp 9C). KHÔNG chạy lệnh, KHÔNG mở file. Chỉ trả JSON đúng schema.

## Luật chữ
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC \backsim \triangle DEF$, $\cdot$, $\perp$, $\dfrac{a}{b}$, $\Rightarrow$. Dấu % viết \%, dấu & viết \&. Gạch nối khoảng năm viết "2024--2025". JSON hợp lệ (gạch chéo nhân đôi).
- KHÔNG dùng chữ viết tắt "ĐT", "TGNT", "cmt"; không dùng "⇒" Unicode; không dùng góc tạo bởi tiếp tuyến và dây; không dùng dấu hiệu đảo tứ giác nội tiếp.
- Văn viết, gọn, đúng sự thật được cho dưới đây; KHÔNG bịa thêm bài, nguồn, số liệu.

## Bối cảnh (đúng sự thật, chỉ dùng các số này)
Chương IX (6 buổi). Phiếu 2, 3, 4 là cụm 3 buổi "chuyển đổi góc nội tiếp → tam giác đồng dạng → hệ thức tích" (Câu IV.2b đề GK2, CK2, thi thử vào 10 Hà Nội). Sau lần sửa 29/12, MỖI phiếu 2, 3, 4 có: trên lớp 8 NB + 2 TH + 1 VD = 71′ (NB 20′ · TH 30′ · VD 21′, gồm 3 bài HS tự vẽ hình ×5′), tỉ lệ NB 28\%; BTVN 2 NB + 1 TH + 1 VD ≈ 37′ (quỹ 40′). Lý do lệch (Thầy chốt): "≤ 71′ thì nâng quỹ" nên trên lớp được 71′ thay quỹ 55′; NB 28\% (thấp hơn mốc 40\%) vì phiếu hình VD cần 2 TH + 1 VD tự vẽ hình trong 71′, thêm NB thì phải bớt bài tự luận ra tích; BTVN chỉ 2 NB + 1 TH + 1 VD vì quỹ 40′. Mọi bài TH/VD trên lớp đều KẾT THÚC bằng hệ thức tích. Tổng 3 phiếu: 9 bài tự luận thi thật trên lớp + 6 bài tự luận BTVN.
Ví dụ GV giảng: Phiếu 2 có 2 ví dụ TH + 1 ví dụ VD; Phiếu 3, Phiếu 4 mỗi phiếu 1 ví dụ TH + 1 ví dụ VD.

### Phiếu 2 — Chuyển góc nội tiếp trong $(O)$
NB1 [TỰ SOẠN] hai góc nội tiếp cùng chắn cung $AB$ (bốn điểm $A, B, C, D$ trên $(O)$, $C, D$ cùng trên cung lớn $AB$, Hình 1) · NB2 [TỰ SOẠN] đường kính $AB \perp$ dây $MN$ ⇒ hai cung bằng nhau ⇒ $\widehat{AKM} = \widehat{AMN}$ · NB3 [TỰ SOẠN] $K$ là điểm chính giữa cung nhỏ $BC$ ⇒ $\widehat{BAK} = \widehat{CAK}$ · NB4 [TỰ SOẠN] Đúng/Sai: góc chắn nửa đường tròn, hai góc cùng phụ · NB5 [TỰ SOẠN] góc chắn nửa đường tròn + kề bù ⇒ $\widehat{BCE} = 90^\circ$ · NB6 [TỰ SOẠN] $\triangle MAB \backsim \triangle MCD$ ⇒ hệ thức tích (chiều xuôi) · NB7 [TỰ SOẠN] $EA \cdot EB = EC \cdot ED$ ⇒ chọn cặp tam giác đúng thứ tự đỉnh · NB8 [TỰ SOẠN] $PT^2 = PU \cdot PV$ ⇒ chọn cặp tam giác · NB9 (BTVN) [TỰ SOẠN] điểm chính giữa cung lớn ⇒ đường kính $PQ \perp AB$ · NB10 (BTVN) [TỰ SOẠN] $\triangle NXY \backsim \triangle NYZ$ ⇒ $NY^2 = NX \cdot NZ$.
TH1 = Ví dụ 1 (GK2 Ban Mai School 2024--2025, Bài 4b: $IM \cdot IC = IN \cdot IK$) + bài HS (Thi thử vào 10 lần 2 Quốc Oai 2024--2025, Câu 4a: nửa đường tròn đường kính $AB$, $M \in AD$, $MH \perp AB$, chứng minh $AD \cdot AM = AH \cdot AB$).
TH2 = Ví dụ 2 (GK2 THCS Trưng Vương 2024--2025, Bài IV.2b: $\triangle AMI \backsim \triangle KMB$ và $MI \cdot MK = \dfrac{3R^2}{4}$) + bài HS (Thi thử vào 10 lần 5 Chương Mỹ 2025--2026, Bài IV.2b: hai đường kính $AB \perp CD$, chứng minh $SF \cdot SO = SK \cdot SD$).
TH3 (BTVN) = GK2 THCS Đức Giang 2025--2026, Bài IV.b: dây $CD \perp AB$ tại trung điểm $I$ của $OA$, chứng minh $AH \cdot AK = R^2$.
VD1 = Ví dụ 3 (Thi thử vào 10 lần 4 Chương Mỹ 2025--2026, Bài IV.2b: $QI \cdot QM = QB^2$) + bài đích HS (CK2 THCS Trưng Vương 2025--2026, Bài IV.2b: đường qua $O$ vuông góc $BC$ cắt cung nhỏ $BC$ tại $K$, chứng minh $KB^2 = KD \cdot KA$).
VD2 (BTVN) = CK2 Phòng GD\&ĐT Hai Bà Trưng 2024--2025, Bài IV.2b: nửa đường tròn đường kính $AB$, $HK \perp AB$, chứng minh $KA \cdot KB = KH \cdot KD$ (hai góc cùng phụ).

### Phiếu 3 — Chuyển góc nội tiếp + đường kính phụ $2R$
NB1 [TỰ SOẠN] góc chắn nửa đường tròn khi kẻ đường kính $AK$, $AK = 2R$ (Hình 1) · NB2 [TỰ SOẠN] cặp góc nội tiếp cùng chắn cung khi kẻ đường kính $AK$ ($\widehat{ABC} = \widehat{AKC}$) · NB3 [TỰ SOẠN] $\triangle ADB \backsim \triangle ACK$ ⇒ $AB \cdot AC = 2R \cdot AD$ · NB4 [TỰ SOẠN] $\triangle ADB \backsim \triangle ACQ$ ⇒ $\widehat{BAD} = \widehat{QAC}$ · NB5 [TỰ SOẠN] soi lỗi trình bày góc nội tiếp (thiếu tên đường tròn, cung bị chắn) · NB6 [TỰ SOẠN] $MN$ là đường kính của $(O; R)$ ⇒ $MO \cdot MN = 2R^2$ · NB7 [TỰ SOẠN] $MA \cdot MB = MC \cdot MD$ ⇒ chọn cặp tam giác đúng thứ tự đỉnh · NB8 [TỰ SOẠN] bắc cầu qua tích trung gian $AD \cdot AK$ · NB9 (BTVN) [TỰ SOẠN] tỉ lệ thức ⇒ hệ thức tích (nhân chéo) · NB10 (BTVN) [TỰ SOẠN] góc kề bù với góc chắn nửa đường tròn bằng $90^\circ$.
TH1 = Ví dụ 1 (GK2 THCS Ba Đình 2024--2025, Bài IV.2b: $\triangle ADB \backsim \triangle ACK$ và $AB \cdot AC = 2AD \cdot R$) + bài HS (GK2 THCS Ngọc Lâm 2025--2026 mã đề T902, Bài IV.2b: hai đường kính $MN \perp PQ$, chứng minh $MG \cdot MF = 2R^2$).
TH2 = bài HS (Thi thử vào 10 lần 1 Quốc Oai 2024--2025, Câu 4a: đường kính $AD$, $HK \perp AD$, chứng minh $AH \cdot AC = AK \cdot AD$).
TH3 (BTVN) = CK2 THCS Thăng Long (Giảng Võ) 2025--2026, Câu IV.2b: đường kính $AK$, chứng minh $AB \cdot AC = AK \cdot AD$.
VD1 = Ví dụ 2 (GK2 THCS Chương Dương 2024--2025, Bài IV.2b: $\widehat{BAD} = \widehat{QAC}$ và $AE \cdot AQ = AB \cdot AH$, bắc cầu hai tích) + bài đích HS (Thi thử vào 10 THCS Mỹ Đình 2 2026--2027, Bài IV.2b: đường kính $FP$, chứng minh $\triangle FDN \backsim \triangle FPE$ và $FN \cdot FP = FG \cdot FH$).
VD2 (BTVN) = Thi thử vào 10 Cụm trường THCS công lập 2026--2027, Bài IV.2b: đường kính $PQ$ qua điểm chính giữa cung lớn $AB$, chứng minh $CI \cdot CP = CK \cdot CD$.

### Phiếu 4 — Chuyển góc qua tứ giác nội tiếp, bắc cầu hai tầng
NB1 [TỰ SOẠN] góc cùng chắn cung trong đường tròn ngoại tiếp tứ giác $BCEF$ (Hình 1) · NB2 [TỰ SOẠN] góc ngoài tứ giác nội tiếp $\widehat{KFB} = \widehat{KCE}$ (Hình 2) · NB3 [TỰ SOẠN] bốn điểm trên $(O)$ ⇒ tổng hai góc đối $180^\circ$ · NB4 [TỰ SOẠN] đổi tên góc trùng tia ($B$ nằm giữa $K$, $C$) · NB5 [TỰ SOẠN] $SA \cdot SB = SC \cdot SD$ ⇒ chọn cặp tam giác · NB6 [TỰ SOẠN] $\triangle IAB \backsim \triangle IDC$ ⇒ hệ thức tích · NB7 [TỰ SOẠN] góc chung của $\triangle ADE$ và $\triangle ACB$ · NB8 [TỰ SOẠN] Đúng/Sai: bắc cầu góc, bắc cầu hai tích, nêu tên đường tròn · NB9 (BTVN) [TỰ SOẠN] góc cùng chắn cung trong tứ giác $PDEC$ (Hình 5) · NB10 (BTVN) [TỰ SOẠN] $CA \cdot CI = CD \cdot CM$ ⇒ chọn cặp tam giác.
TH1 = Ví dụ 1 (CK2 Phòng GD\&ĐT Gia Lâm 2024--2025, Bài IV.2b: góc ngoài tứ giác $BEDC$ nội tiếp $(O)$ ⇒ $AB \cdot AE = AC \cdot AD$) + bài HS (Thi thử vào 10 lần 3 THCS Thọ Lộc 2026--2027, Bài IV.2b: góc ngoài tứ giác $CDHE$ ⇒ $AE \cdot AC = AH \cdot AD$).
TH2 = bài HS (GK2 THCS Mai Dịch 2025--2026, Bài 4.2b: bắc cầu tứ giác $PDEC$ với $(O)$ ⇒ $\widehat{DPE} = \widehat{APB}$ và $PD \cdot AB = PA \cdot DE$).
TH3 (BTVN) = GK2 THCS Nguyễn Du (Hoàn Kiếm) 2024--2025, Bài 4b1: tứ giác $ABDE$ nội tiếp ⇒ $DB \cdot DC = DH \cdot DA$.
VD1 = Ví dụ 2 (CK2 THCS Thái Thịnh 2025--2026, Câu IV.2b: bắc cầu $(O)$ với tứ giác $AEHF$ ⇒ $CE^2 = CN \cdot CI$) + bài đích HS (GK2 THCS Phúc Đồng 2024--2025 đề số 901, Bài IV.2b--c: góc ngoài $BCEF$ ⇒ $KB \cdot KC = KE \cdot KF$; góc ngoài tứ giác $AMBC$ ⇒ $KE \cdot KF = KA \cdot KM$, bắc cầu hai tích).
VD2 (BTVN) = GK2 THCS Nam Từ Liêm 2025--2026, Bài IV.2b: tứ giác $ABOH$ nội tiếp và $EK \parallel AO$ ⇒ $IB \cdot IK = IH \cdot IE$.

## Các khối cần viết
1. "rows_p2", "rows_p3", "rows_p4": mỗi mảng ĐÚNG 15 chuỗi theo thứ tự NB1, NB2, …, NB10, TH1, TH2, TH3, VD1, VD2. Mỗi chuỗi là ô "Dạng" của bảng thuyết minh, 1–2 câu:
   - NB: bắt đầu "[TỰ SOẠN] " (NB9, NB10 bắt đầu "BTVN [TỰ SOẠN]: "), nêu kiến thức tổng quát câu hỏi nhắc.
   - TH/VD có ví dụ: "Ví dụ (…): <tóm tắt> (<nguồn>). Bài (…): <tóm tắt, kết luận tích> (<nguồn>)". TH/VD không ví dụ: "Bài (…): …". BTVN: bắt đầu "BTVN (TH — …): " hoặc "BTVN (VD — …): ". Nguồn ghi gọn kiểu "(GK2 Ban Mai 2024--2025, Bài 4b)".
2. "mien_sgk_p2", "mien_sgk_p3", "mien_sgk_p4": 1–2 câu: "100\% đề GK2, CK2 \& Vào 10: <mô hình của phiếu> ⇒ đồng dạng (g-g) ⇒ hệ thức tích." rồi câu lý do lệch giờ/tỉ lệ (≤ 71′ nâng quỹ; trên lớp 8 NB + 2 TH + 1 VD = 71′, NB 28\% vì phiếu hình VD cần 2 TH + 1 VD tự vẽ hình; BTVN 2 NB + 1 TH + 1 VD vì quỹ 40′). Dùng $\Rightarrow$.
3. "dich_p2", "dich_p3", "dich_p4": "Dòng 14: <bài đích> (<nguồn>)" — bài đích là bài HS của VD1.
4. "dang_vd_p2", "dang_vd_p3", "dang_vd_p4": một gạch đầu dòng cho khối "Dạng vận dụng", bắt đầu "\textbf{Phiếu N (…):} " và liệt kê các hệ thức tích THẬT trong phiếu (chỉ lấy từ danh sách trên).
5. "loisai_p2", "loisai_p3", "loisai_p4": một gạch đầu dòng "\textbf{Phiếu N (…):} " 1–2 lỗi HS hay mắc khi làm đúng các bài trên (thực tế, cụ thể).
6. "kienthuc_nb_p2", "kienthuc_nb_p3", "kienthuc_nb_p4": "\textbf{Phiếu N (… — 8 NB trên lớp + 2 NB BTVN):} " tóm 10 câu NB ở trên.
7. "lythuyet_truc": thay gạch đầu dòng "Trục P2--P4": bắt đầu "\textbf{Trục P2--P4 (Câu IV.2b chuyển đổi góc nội tiếp $\to$ đồng dạng $\to$ tỉ lệ/tích — 77/90 ý GK2+CK2+V10):} ", nêu 3 cơ chế của 3 buổi và số bài (8 NB + 2 TH + 1 VD trên lớp mỗi buổi, 71′, NB 28\% kèm lý do; 9 bài tự luận thi thật trên lớp + 6 bài tự luận BTVN).
8. "thoiluong_tong": thay câu "Cắt gọn NB còn 5 câu/buổi…": nói P2--P4 mỗi buổi 8 NB + 2 TH + 1 VD trên lớp (71′, Thầy chốt ≤ 71′ thì nâng quỹ), NB 28\% và lý do, BTVN 2 NB + 1 TH + 1 VD ≈ 37′ vì quỹ 40′; tổng 9 bài tự luận trên lớp + 6 bài tự luận BTVN.
9. "vidu_phanbo": thay câu phân bổ ví dụ: "\textbf{Phân bổ:} P1 có 1 ví dụ NB $+$ 2 ví dụ TH; P2 và P5 mỗi phiếu 2 ví dụ TH $+$ 1 ví dụ VD; P3, P4 mỗi phiếu 1 ví dụ TH $+$ 1 ví dụ VD; …; P6 có 1 ví dụ VD ôn tập đề Sở." (mỗi ví dụ đặt ngay trước nhóm bài cùng mức).
10. "p6_dang": ô "Dạng" cho bài BTVN mới ở phiếu 6: "BTVN: <tóm tắt, kết luận $MF \cdot ME = MB \cdot MC$> (GK2 THCS Nhật Tân 2024--2025, Bài IV.2b)".
11. "p6_loigiai": lời giải ĐẦY ĐỦ, nhịp đi thi, xuống dòng bằng [[br]], cho bài sau (chép đúng đề):
   "Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), nội tiếp đường tròn $(O; R)$, các đường cao $AD$, $BE$, $CF$. Đường thẳng $EF$ cắt đường thẳng $BC$ tại điểm $M$. Biết bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một đường tròn. Chứng minh $MF \cdot ME = MB \cdot MC$."
   Ý đồ (vì $AB < AC$ nên $M$ nằm trên tia đối của tia $BC$: $B$ nằm giữa $M$ và $C$, $F$ nằm giữa $M$ và $E$):
   (1) Vì bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một đường tròn nên tứ giác $BFEC$ nội tiếp $\Rightarrow \widehat{BFE} + \widehat{BCE} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp).
   (2) $\widehat{MFB} + \widehat{BFE} = 180^\circ$ (hai góc kề bù, $F$ nằm giữa $M$ và $E$) $\Rightarrow \widehat{MFB} = \widehat{BCE}$, hay $\widehat{MFB} = \widehat{MCE}$ (vì $B$ nằm giữa $M$ và $C$).
   (3) Xét $\triangle MFB$ và $\triangle MCE$ có: $\widehat{FMB}$ là góc chung; $\widehat{MFB} = \widehat{MCE}$ (chứng minh trên) $\Rightarrow \triangle MFB \backsim \triangle MCE$ (g.g).
   (4) $\Rightarrow \dfrac{MF}{MC} = \dfrac{MB}{ME}$ (tỉ số đồng dạng) $\Rightarrow MF \cdot ME = MB \cdot MC$. Vậy $MF \cdot ME = MB \cdot MC$.
   Mỗi bước một dòng, dòng có phân số thêm \rule[-1.2ex]{0pt}{3.7ex} ở cuối dòng. Không mở đầu bằng "Vẽ hình đúng".

## Đầu ra
{"rows_p2": [15 chuỗi], "rows_p3": [...], "rows_p4": [...], "mien_sgk_p2": "...", "mien_sgk_p3": "...", "mien_sgk_p4": "...", "dich_p2": "...", "dich_p3": "...", "dich_p4": "...", "dang_vd_p2": "...", "dang_vd_p3": "...", "dang_vd_p4": "...", "loisai_p2": "...", "loisai_p3": "...", "loisai_p4": "...", "kienthuc_nb_p2": "...", "kienthuc_nb_p3": "...", "kienthuc_nb_p4": "...", "lythuyet_truc": "...", "thoiluong_tong": "...", "vidu_phanbo": "...", "p6_dang": "...", "p6_loigiai": "...", "ghi_chu": "..."}
'''

KEYS_STR = ["mien_sgk_p2", "mien_sgk_p3", "mien_sgk_p4", "dich_p2", "dich_p3", "dich_p4", "dang_vd_p2", "dang_vd_p3",
            "dang_vd_p4", "loisai_p2", "loisai_p3", "loisai_p4", "kienthuc_nb_p2", "kienthuc_nb_p3", "kienthuc_nb_p4",
            "lythuyet_truc", "thoiluong_tong", "vidu_phanbo", "p6_dang", "p6_loigiai", "ghi_chu"]


def main():
    arr = {"type": "array", "items": {"type": "string"}, "minItems": 15, "maxItems": 15}
    props = {k: arr for k in ("rows_p2", "rows_p3", "rows_p4")} | {k: {"type": "string"} for k in KEYS_STR}
    SCHEMA.write_text(json.dumps({"type": "object", "required": list(props), "properties": props},
                                 ensure_ascii=False, indent=1))
    viec = {"id": "tm-p6-2912-ch9-9c", "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", viec["id"])


main()
