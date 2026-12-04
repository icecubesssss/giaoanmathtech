#!/usr/bin/env python3
"""Thuyết minh chương IX hình 9C — dựng lại theo luật 30/11 (Thầy chốt 01/12/2026).

Khung: outputs/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/ke-hoach-refactor-chuong-ix/
KHUNG-CHUONG-IX-LUAT-30-11.md. Bảy phiếu đánh số liền 1–7 theo thứ tự dạy.

Thầy chốt 01/12/2026:
- MỖI CÂU MỘT ĐỀ GỐC KHÁC trong cả chương (ý thấp của đề VD đưa vào giả thiết "Biết …" hoặc bỏ).
- ĐÚNG tỉ lệ 40-40-20 theo phút trên lớp ⇒ ≈ 8 câu NB + 2 TH + 1 VD; trên lớp bài TH/VD cho hình sẵn, BTVN HS tự vẽ.
- Câu NB = nhắc kiến thức tổng quát, tự soạn (`tu-soan-…`), nội dung ở storage/gemini/ch9-9c-0112/nb-cau.json.
- Bảng nội dung phiếu ghi CỤ THỂ: mỗi bài một dòng (ví dụ đi chung dòng với bài nó làm mẫu), câu NB ghi nguyên văn.

  .venv/bin/python scripts/tm_ch9_9c_luat_30_11.py [--ghi]
"""
import json
import sys
from pathlib import Path

OUT = Path("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/thuyet-minh.json")
CU = Path("storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/thuyet-minh.json")
CHU = Path("storage/gemini/ch9-9c-0112/chu-tm.json")
NB = Path("storage/gemini/ch9-9c-0112/nb-cau.json")


def R(muc, mo_ta, vidu=(), onclass=(), btvn=(), ve=0, lt=0):
    """Một dòng = một bài (kèm ví dụ làm mẫu cho nó nếu có). ve = số hình HS tự vẽ ở BTVN."""
    return {"muc": muc, "mo_ta": mo_ta, "vidu": list(vidu), "onclass": list(onclass), "btvn": list(btvn),
            "ve": ve, "lt": lt}


PHIEU = [
    {"code": "1", "ten": "Phiếu 1 — Góc nội tiếp. Đường tròn ngoại tiếp tam giác vuông",
     "dich": "tính số đo góc nội tiếp $\\widehat{APB}$ qua góc ở tâm (đề thi thử vào 10 Phòng GD\\&ĐT Chương Mỹ, lần 4, 2025--2026)",
     "rows": [
         R("NB", "Ví dụ: nhận dạng góc nội tiếp trên Hình 9.3 (SGK Bài 27, Ví dụ 1). Bài: Đúng/Sai về góc nội tiếp (SGK 9.1)",
           ["sgk-b27-vd1"], ["sgk-9.1"], lt=1),
         R("NB", "Ví dụ: tính góc nội tiếp theo cung (SGK Bài 27, Ví dụ 2). Bài: trắc nghiệm khẳng định đúng về góc nội tiếp (SGK 9.37)",
           ["sgk-b27-vd2"], ["sgk-9.37"]),
         R("NB", "Vị trí tâm đường tròn ngoại tiếp tam giác vuông (SGK 9.7)", onclass=["sgk-9.7"], lt=1),
         R("NB", "Tam giác vuông $AB=6$ cm, cạnh huyền $BC=10$ cm: tính bán kính đường tròn ngoại tiếp (GK1 Ngọc Lâm 2024--2025)",
           onclass=["gk1-ngoc-lam-2024-T901-4.2"]),
         R("NB", "Tam giác vuông cạnh huyền 5 cm: xác định tâm, bán kính đường tròn ngoại tiếp (GK1 Ngọc Lâm 2025--2026)",
           onclass=["gk1-ngoc-lam-2025-4.2-T901"]),
         R("NB", "BTVN: góc nội tiếp không quá $90^\\circ$ có số đo bằng nửa góc ở tâm cùng chắn cung (đề KT HK1, đề 2, câu 7)",
           btvn=["tl-ck1d2-7-tr1"]),
         R("NB", "BTVN: góc nội tiếp chắn nửa đường tròn là góc vuông (đề KT HK1, đề 1, câu 5)", btvn=["tl-ck1d1-5-tr1"]),
         R("NB", "BTVN: hình chữ nhật $3\\times 4$ cm, tính bán kính đường tròn ngoại tiếp (SGK Bài 29, Ví dụ 3)",
           btvn=["sgk-b29-vd3"]),
         R("TH", "Ví dụ: tính góc qua góc nội tiếp, góc ở tâm (SGK 9.2). Bài: $\\widehat{BOC}=120^\\circ$, $\\widehat{OCA}=20^\\circ$, "
                 "tính các góc của tam giác $ABC$ (SGK 9.13)", ["sgk-9.2"], ["sgk-9.13"]),
         R("TH", "Hai dây $AC$, $BD$ cắt nhau tại $X$, $\\widehat{ADB}=30^\\circ$, $\\widehat{DBC}=50^\\circ$: tính $\\widehat{AXB}$ (SGK 9.3)",
           onclass=["sgk-9.3"]),
         R("TH", "Ví dụ: tâm, bán kính đường tròn ngoại tiếp tam giác vuông (SGK Bài 28, Luyện tập 1). BTVN: hình chữ nhật dài gấp đôi rộng, "
                 "$R=2{,}5$ cm, tính diện tích (SGK 9.22)", ["sgk-b28-lt1"], btvn=["sgk-9.22"]),
         R("VD", "Ví dụ: tam giác vuông nhờ góc chắn nửa đường tròn (HK1 Thanh Trì 2024--2025, ý a). Bài: $D$ trung điểm $OQ$, dây $AB\\perp PQ$ "
                 "tại $D$, tính $\\widehat{APB}$ (thi thử vào 10 Chương Mỹ lần 4, 2025--2026)",
           ["ck1-thanh-tri-2024-IV2"], ["v10-chuong-my-l4-2025-IV2"]),
         R("VD", "BTVN: hình thoi cạnh 3 cm, $MNPQ$ (trung điểm các cạnh) là hình chữ nhật, tìm bán kính đường tròn ngoại tiếp (SGK Bài 29, Luyện tập 2)",
           btvn=["sgk-b29-lt2"]),
     ]},
    {"code": "2", "ten": "Phiếu 2 — Tứ giác nội tiếp",
     "dich": "chứng minh $EH$ là tia phân giác của $\\widehat{DEF}$, biết tứ giác $BFEC$ nội tiếp (đề HK2 THCS Đoàn Thị Điểm, 2025--2026, ý b)",
     "rows": [
         R("NB", "Ví dụ: chọn tứ giác nội tiếp trong ba hình (SGK Bài 29, Ví dụ 1). Bài: trắc nghiệm hình nào không luôn nội tiếp (SGK 9.39)",
           ["sgk-b29-vd1"], ["sgk-9.39"], lt=2),
         R("NB", "Ví dụ: tính $\\widehat{BCD}$, $\\widehat{BXC}$ (SGK Bài 29, Ví dụ 2). Bài: biết $\\widehat A$, $\\widehat B$ của tứ giác nội tiếp, "
                 "tính hai góc còn lại (SGK 9.18a)", ["sgk-b29-vd2"], ["sgk-9.18"]),
         R("NB", "BTVN: hình bình hành nội tiếp thì $\\widehat A=90^\\circ$ (SGK 9.20)", btvn=["sgk-9.20"]),
         R("TH", "Tam giác nhọn, ba đường cao: chứng minh tứ giác $BFEC$ nội tiếp (thi thử vào 10 Thọ Lộc lần 4, 2026--2027, ý a)",
           onclass=["v10-tho-loc-l4-2026-IV2"]),
         R("TH", "Đường cao $AH$, đường kính $AK$, $M$ hình chiếu của $C$ trên $AK$, biết $AHMC$ nội tiếp: chứng minh $HM\\parallel BK$ "
                 "(HK2 Nghĩa Tân 2025--2026, ý b1)", onclass=["ck2-nghia-tan-2025-IV2"]),
         R("TH", "BTVN: nửa đường tròn đường kính $AB$, $E=AC\\cap BD$, $H=AD\\cap BC$, biết $CHDE$ nội tiếp: chứng minh "
                 "$\\widehat{DAB}=\\widehat{DEH}$ (HK2 Ngô Gia Tự 2025--2026, ý b)", btvn=["ck2-ngo-gia-tu-2025-d1-4-2"], ve=1),
         R("VD", "Ví dụ: biết $BFEC$ nội tiếp, $BE$, $CF$ cắt $(O)$ tại $P$, $Q$, chứng minh $EF\\parallel PQ$ (GK2 Phúc Lợi 2024--2025). "
                 "Bài (đích): ba đường cao, trực tâm $H$, biết $BFEC$ nội tiếp, chứng minh $EH$ là tia phân giác của $\\widehat{DEF}$ "
                 "(HK2 Đoàn Thị Điểm 2025--2026, ý b)", ["gk2-phuc-loi-2024-4-2"], ["ck2-doan-thi-diem-2025-7"]),
         R("VD", "BTVN: $M$ trung điểm $BC$, $E$, $F$ hình chiếu của $M$ trên $AB$, $AC$, $AM$ cắt $(O)$ tại $K$, biết $AEMF$ nội tiếp: chứng minh "
                 "$\\widehat{KBC}=\\widehat{MEF}$ (thi thử vào 10 THPT Sơn Tây 2024--2025, ý 2a)", btvn=["v10-son-tay-2024-IV"], ve=1),
     ]},
    {"code": "3", "ten": "Phiếu 3 — Chứng minh bốn điểm cùng thuộc một đường tròn",
     "dich": "chứng minh tứ giác $OCMF$ nội tiếp (đề thi thử vào 10 Phòng GD\\&ĐT Chương Mỹ, lần 5, 2025--2026, ý a)",
     "rows": [
         R("NB", "Hai hình chữ nhật chung đường chéo $AC$: Đúng/Sai sáu đỉnh cùng thuộc đường tròn đường kính $AC$ (SGK Bài 29, Thử thách nhỏ 2)",
           onclass=["sgk-b29-tt2"], lt=1),
         R("NB", "BTVN: tứ giác có $\\widehat A=\\widehat C=90^\\circ$, giải thích vì sao bốn đỉnh thuộc đường tròn tâm là trung điểm $BD$ "
                 "(SGK Bài 29, HĐ1)", btvn=["sgk-b29-hd1"]),
         R("TH", "Ví dụ: tam giác đều nội tiếp, $CH\\perp AD$, chứng minh $A$, $C$, $I$, $H$ thuộc đường tròn đường kính $AC$ (khảo sát Mê Linh 2025). "
                 "Bài: tiếp tuyến $AB$, cát tuyến $ADE$, $H$ trung điểm $DE$, chứng minh tứ giác $ABOH$ nội tiếp (GK2 Nam Từ Liêm 2025--2026, ý a)",
           ["tl-btthdt-20-tr6"], ["gk2-nam-tu-liem-2025-IV2"]),
         R("TH", "Tam giác vuông tại $A$, đường cao $AH$, $M$ trung điểm $AC$, $AD\\perp BM$: chứng minh $A$, $B$, $H$, $D$ cùng thuộc một đường tròn "
                 "(GK1 Đền Lừ 2025--2026, ý b)", onclass=["gk1-den-lu-2025-IV2"]),
         R("TH", "BTVN: $N$, $P$ trung điểm $CA$, $AB$ của tam giác nội tiếp $(O)$: chứng minh tứ giác $ANOP$ nội tiếp (SGK 9.41)",
           btvn=["sgk-9.41"], ve=1),
         R("VD", "Ví dụ: nửa đường tròn, $OH\\perp AC$, tia $OH$ cắt tiếp tuyến $Ax$ tại $D$, chứng minh $A$, $D$, $E$, $H$ cùng thuộc một đường tròn "
                 "(ôn HK1 Nghĩa Tân 2024--2025, đề 7). Bài (đích): hai đường kính $AB\\perp CD$, $M$ trên cung nhỏ $BC$, $MD$ cắt $AB$ tại $F$, "
                 "chứng minh tứ giác $OCMF$ nội tiếp (thi thử vào 10 Chương Mỹ lần 5, 2025--2026)",
           ["tl-nt-6-tr7"], ["v10-chuong-my-l5-2025-IV2"]),
         R("VD", "BTVN: $MC\\perp AB$ tại trung điểm $M$ của $OA$, $I$ trên đoạn $MC$, tia $AI$ cắt nửa đường tròn tại $D$: chứng minh $B$, $D$, $I$, $M$ "
                 "cùng thuộc một đường tròn (GK2 Trưng Vương 2024--2025, ý a)", btvn=["gk2-trung-vuong-2024-IV2"], ve=1),
     ]},
    {"code": "4", "ten": "Phiếu 4 — Chứng minh hai góc bằng nhau, tia phân giác",
     "dich": "chứng minh $BD$ là tia phân giác của $\\widehat{CBK}$, biết tứ giác $ABHK$ nội tiếp (đề thi thử vào 10 Phòng GD\\&ĐT Quốc Oai, lần 1, 2024--2025, ý b)",
     "rows": [
         R("NB", "BTVN: hai cát tuyến $IAB$, $ICD$: góc nào bằng $\\widehat{IBD}$ (SGK 9.19)", btvn=["sgk-9.19"]),
         R("TH", "Ví dụ: biết $A$, $B$, $D$, $E$ thuộc đường tròn đường kính $AB$, chứng minh $\\widehat{EAD}=\\widehat{EBD}$ (GK2 Mỹ Đình 2, 2025--2026). "
                 "Bài: $B$, $C$, $D$, $F$ thuộc đường tròn đường kính $DF$, chứng minh $\\widehat{FCB}=\\widehat{FDB}$ (khảo sát Hoàn Kiếm 04/2025)",
           ["gk2-my-dinh-2-2025-4-2"], ["tl-btthdt-1-tr1"]),
         R("TH", "Hai đường kính $AB\\perp CD$, $CH\\perp BM$, biết $BOCH$ nội tiếp: chứng minh $HO$ là tia phân giác của $\\widehat{BHC}$ "
                 "(HK2 Cầu Diễn 2025--2026, ý b)", onclass=["ck2-cau-dien-2025-IV2"]),
         R("TH", "BTVN: đường cao $AD$, $N$, $T$ chân đường vuông góc từ $D$ đến $AB$, $AC$, biết $ANDT$ nội tiếp: chứng minh "
                 "$\\widehat{DNT}=\\widehat{DAT}$ (HK2 Cầu Giấy 2024--2025, ý b)", btvn=["ck2-cau-giay-2024-IV2"], ve=1),
         R("VD", "Ví dụ: biết $ABCD$ nội tiếp, chứng minh $\\widehat{ABD}=\\widehat{MED}$ (GK2 Nguyễn Trường Tộ 2025--2026). Bài (đích): "
                 "$ABCD$ nội tiếp đường tròn đường kính $AD$, $H=AC\\cap BD$, $HK\\perp AD$, biết $ABHK$ nội tiếp, chứng minh $BD$ là tia phân giác "
                 "của $\\widehat{CBK}$ (thi thử vào 10 Quốc Oai lần 1, 2024--2025)",
           ["gk2-nguyen-truong-to-2025-4"], ["v10-quoc-oai-l1-2024-C4"]),
         R("VD", "BTVN: tiếp tuyến tại $A$ cắt $BC$ tại $E$, $OM\\perp BC$, đường cao $AD$, $AH\\perp OE$, biết $AOME$ nội tiếp: chứng minh "
                 "$\\widehat{OAM}=\\widehat{HAD}$ (HK2 Lê Hồng Phong 2025--2026, ý b)", btvn=["ck2-le-hong-phong-2025-V2"], ve=1),
     ]},
    {"code": "5", "ten": "Phiếu 5 — Chứng minh hệ thức tích bằng tam giác đồng dạng",
     "dich": "chứng minh $AB\\cdot AC = AK\\cdot AD$ với $AK$ là đường kính, $AD$ là đường cao (đề giữa kì II THCS Nguyễn Bỉnh Khiêm, Long Biên, 2024--2025, ý b)",
     "rows": [
         R("NB", "Số đo góc nội tiếp trên Hình 9.3 khi các cung bằng $120^\\circ$ (SGK Bài 27, câu hỏi tr.69)", onclass=["sgk-b27-ch1"], lt=1),
         R("NB", "BTVN: tìm góc $\\alpha$ của tứ giác nội tiếp, góc đối bằng $56^\\circ$ (tài liệu Mathtech «Tứ giác nội tiếp»)",
           btvn=["tl-tgnt-1-tr2"]),
         R("TH", "Ví dụ: chứng minh $IM\\cdot IC=IN\\cdot IK$ (GK2 Ban Mai 2024--2025, ý b). Bài: hai tiếp tuyến $AB$, $AC$, đường kính $BD$, "
                 "biết $OA\\perp BC$ tại $H$, chứng minh $\\triangle DBC\\backsim\\triangle BAH$ (HK1 Ngôi Sao 2024--2025, ý b)",
           ["gk2-ban-mai-2024-4"], ["ck1-ngoi-sao-2024-42"]),
         R("TH", "Nửa đường tròn đường kính $AB$, $M$ thuộc đoạn $AD$, $MH\\perp AB$: chứng minh $AD\\cdot AM=AH\\cdot AB$ "
                 "(thi thử vào 10 Quốc Oai lần 2, 2024--2025, ý a2)", onclass=["v10-quoc-oai-l2-2024-C4"]),
         R("VD", "Ví dụ: biết $PDEC$ nội tiếp, chứng minh $PD\\cdot AB=PA\\cdot DE$ (GK2 Mai Dịch 2025--2026, ý b2). Bài (đích): đường kính $AK$, "
                 "đường cao $AD$, chứng minh $AB\\cdot AC=AK\\cdot AD$ (GK2 Nguyễn Bỉnh Khiêm 2024--2025, ý b)",
           ["gk2-mai-dich-2025-4-2"], ["gk2-nguyen-binh-khiem-2024-IV2"]),
         R("VD", "BTVN: hai đường kính $AB\\perp CD$, $I$ trung điểm $OB$, $CI$ cắt $(O)$ tại $E$, $H=AE\\cap CD$: chứng minh $AH\\cdot AE=2R^2$ "
                 "(GK2 Ngọc Lâm 2025--2026, ý b1)", btvn=["gk2-ngoc-lam-2025-T901-IV2"], ve=1),
         R("VD", "BTVN: tam giác vuông tại $A$, đường tròn $(A;AB)$ cắt $BC$ tại $D$, $AC$ tại $E$: chứng minh $DB\\cdot CB=EB^2$ "
                 "(tài liệu Mathtech «Góc nội tiếp», bài 6)", btvn=["tl-gnt-46-tr12"], ve=1),
     ]},
    {"code": "6", "ten": "Phiếu 6 — Hệ thức tích có tiếp tuyến",
     "dich": "chứng minh $\\triangle OIA \\backsim \\triangle OAM$ và $OH\\cdot OK = R^2$ (đề HK2 THCS Mai Dịch, 2025--2026, ý b)",
     "rows": [
         R("TH", "Ví dụ: tiếp tuyến $Bx$, $CA$ cắt $Bx$ tại $E$, chứng minh $CA\\cdot CE=4R^2$ (HK1 Nguyễn Bỉnh Khiêm 2025--2026). Bài: tiếp tuyến "
                 "tại $A$ và $M$ cắt nhau tại $C$, đường thẳng qua $O$ vuông góc $MB$ cắt tia $CM$ tại $D$, chứng minh $OH\\cdot OD=R^2$ "
                 "(HK1 Cụm chuyên môn 14, 2025--2026)", ["ck1-nguyen-binh-khiem-2025-4-2"], ["ck1-cum-chuyen-mon-14-2025-4-2"]),
         R("TH", "Hai tiếp tuyến $MA$, $MB$, $H=MO\\cap AB$: chứng minh $MO\\perp AB$ và $OH\\cdot OM=R^2$ (HK1 Ba Đình 2025--2026, ý b)",
           onclass=["ck1-ba-dinh-2025-IV2"]),
         R("VD", "Ví dụ: tiếp tuyến $MA$, $MB$, đường kính $AD$, $MD$ cắt $(O)$ tại $C$, chứng minh $MA^2=MC\\cdot MD$ rồi "
                 "$\\triangle MBD\\backsim\\triangle MCB$ (HK1 Nhật Tân 2024--2025). Bài (đích): tiếp tuyến $MA$, $MB$, $I=AB\\cap OM$, "
                 "$K=AB\\cap OH$, biết $M$, $H$, $O$, $A$ cùng thuộc một đường tròn, chứng minh $\\triangle OIA\\backsim\\triangle OAM$ và "
                 "$OH\\cdot OK=R^2$ (HK2 Mai Dịch 2025--2026, ý b)", ["ck1-nhat-tan-2024-42"], ["ck2-mai-dich-2025-4-2"]),
         R("VD", "BTVN: đường kính $AB$, tiếp tuyến tại $A$ cắt $BM$ tại $E$, $MH\\perp AB$: chứng minh $ME\\cdot MB=AH\\cdot AB$ "
                 "(HK1 Cầu Diễn 2025--2026, ý b)", btvn=["ck1-cau-dien-2025-B42"], ve=1),
         R("VD", "BTVN: đường thẳng qua $O$ vuông góc $BC$ tại $M$ cắt cung nhỏ tại $K$, $D=AK\\cap BC$: chứng minh $KB^2=KD\\cdot KA$ "
                 "(HK2 Trưng Vương 2025--2026, ý b)", btvn=["ck2-trung-vuong-2025-IV2"], ve=1),
     ]},
    {"code": "7", "ten": "Phiếu 7 — Ôn tập bài hình đề vào 10 (45 phút) \\& Kiểm tra chương IX (45 phút)", "kiem_tra_phut": 45,
     "mien_sgk": "Buổi ôn 45 phút trước kiểm tra chương dùng đề của Sở GD\\&ĐT Hà Nội (2025 và 2026), SGK ở BTVN.",
     "dich": "chứng minh bốn điểm $A$, $H$, $D$, $C$ cùng thuộc một đường tròn và $AE\\cdot BC = EH\\cdot AB$ (đề tuyển sinh lớp 10 Hà Nội 2026--2027, ý a và phần đầu ý b)",
     "rows": [
         R("NB", "Tứ giác $ABCD$ nội tiếp có $\\widehat B=57^\\circ$, $\\widehat C=93^\\circ$: tính các góc còn lại (tài liệu Mathtech «Tứ giác nội tiếp»)",
           onclass=["tl-tgnt-3-tr2"], lt=1),
         R("TH", "Tam giác vuông tại $A$, $H\\in AB$, đường vuông góc với $BC$ tại $D$ cắt $AC$ tại $E$: chứng minh $A$, $H$, $D$, $C$ cùng thuộc "
                 "một đường tròn (tuyển sinh 10 Hà Nội 2026--2027, ý a)", onclass=["so-hn-2026-IV2"]),
         R("TH", "Cùng hình trên (chung đề với dòng trước, một bài hai ý cùng mức TH): chứng minh $AE\\cdot BC=EH\\cdot AB$ (ý b, phần đầu)",
           onclass=["so-hn-2026-IV2"]),
         R("TH", "BTVN: $\\widehat{OAB}=30^\\circ$, $\\widehat{OAC}=40^\\circ$, tính $\\widehat{ACB}$, $\\widehat{ABC}$ (SGK Luyện tập chung sau Bài 28, Ví dụ 1)",
           btvn=["sgk-ltc28-vd1"]),
         R("VD", "Ví dụ: đường cao $AD$ cắt $(O)$ tại $E$, $EK\\perp AB$, chứng minh $E$, $D$, $B$, $K$ cùng thuộc một đường tròn và $EA$ là tia "
                 "phân giác của $\\widehat{CEK}$ (tuyển sinh 10 Hà Nội 2025--2026). BTVN: ba đường cao, $K=EF\\cap BC$, biết $A$, $F$, $D$, $C$ "
                 "cùng thuộc một đường tròn, chứng minh $FB$ là tia phân giác của $\\widehat{DFK}$ (GK2 Lê Ngọc Hân 2025--2026, ý b)",
           ["so-hn-2025-IV2"], btvn=["gk2-le-ngoc-han-2025-IV2"], ve=1),
         R("VD", "BTVN: chứng minh tam giác $BHF$ cân (HK2 Phan Đình Phùng, Đà Nẵng, 2025--2026, ý b; ý a đưa vào giả thiết)",
           btvn=["ck2-phan-dinh-phung-2025-TL5"], ve=1),
     ]},
]

# Mục lý thuyết gắn vào câu NB tự soạn đầu tiên ở phiếu không có dòng NB bốc nguồn trên lớp.
LT_TS = {"4": 1, "6": 2}

LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}
RANK = {"NB": 0, "TH": 1, "VD": 2}

THOILUONG = [
    "Mỗi buổi 1 ca $=$ 90 phút (GV giảng 25′ $+$ trên lớp 55′ $+$ giải lao 10′), BTVN 40′. Bảy phiếu đánh số theo thứ tự dạy.",
    "Phiếu 1 (đã dạy, dựng lại theo luật mới): Bài 27 góc nội tiếp, cốt lõi Bài 28.",
    "Phiếu 2 (07--13/12): Bài 29 tứ giác nội tiếp.",
    "Phiếu 3 (14--20/12): chứng minh bốn điểm cùng thuộc một đường tròn.",
    "Phiếu 4 (21--27/12): chứng minh hai góc bằng nhau, tia phân giác.",
    "Phiếu 5 (28/12--03/01): chứng minh hệ thức tích bằng tam giác đồng dạng.",
    "Phiếu 6 (04--10/01): hệ thức tích có tiếp tuyến (không dùng góc tạo bởi tiếp tuyến và dây cung).",
    "Phiếu 7 (11--17/01): ôn tập 45′ $+$ kiểm tra chương IX 45′.",
    "\\textbf{Luật soạn (Thầy chốt 30/11 và 01/12/2026):} hết NB rồi hết TH rồi VD; mỗi bài một mức; bài TH, VD chỉ có đề; "
    "điền khuyết chỉ ở ví dụ; mỗi câu một đề gốc khác nhau trong cả chương.",
    "\\textbf{Tỉ lệ 40-40-20 theo phút trên lớp (Thầy 01/12/2026):} mỗi phiếu khoảng 8 câu NB nhắc kiến thức (tự soạn, phát biểu tổng quát), "
    "2 bài TH, 1 bài VD; trên lớp bài TH, VD cho hình sẵn, BTVN HS tự vẽ hình.",
    "\\textbf{Không dạy:} tam giác đều $R$, $r$; năm điểm cùng thuộc đường tròn; ý c phân loại; Bài 30 (đa giác đều).",
]


def nb_tu_soan():
    """Dòng NB tự soạn: mỗi câu một dòng, ghi nguyên văn câu (Thầy 01/12: ghi rõ nội dung câu NB)."""
    d = json.loads(NB.read_text(encoding="utf-8"))
    out = {}
    for p in d["phieu"]:
        rows = []
        for seg, ten in (("tren_lop", "nb"), ("btvn", "btvn")):
            for i, x in enumerate(p[seg], 1):
                ma = f"tu-soan-p{p['code']}-{ten}{i}"
                pre = "BTVN: " if seg == "btvn" else ""
                rows.append(R("NB", f"{pre}{x['cau']} \\textit{{({x['kien_thuc']})}}",
                              onclass=[ma] if seg == "tren_lop" else [], btvn=[ma] if seg == "btvn" else [],
                              lt=LT_TS.get(p["code"], 0) if (seg, i) == ("tren_lop", 1) else 0))
        out[p["code"]] = rows
    return out


def dung():
    cu = json.loads(CU.read_text(encoding="utf-8"))
    chu = json.loads(CHU.read_text(encoding="utf-8")) if CHU.exists() else {}
    ts = nb_tu_soan()
    phieu = []
    for p in PHIEU:
        rows = p["rows"] + ts.get(p["code"], [])
        # NB trên lớp trước NB BTVN; sorted ổn định giữ thứ tự khai trong cùng nhóm.
        rows = sorted(rows, key=lambda r: (RANK[r["muc"]], 0 if (r["onclass"] or r["vidu"]) else 1))
        ph = {"code": p["code"], "title": p["ten"], "so_ca": 1, "rows": []}
        for f in ("kiem_tra_phut", "mien_sgk"):
            if p.get(f):
                ph[f] = p[f]
        for i, r in enumerate(rows, 1):
            row = {"dang": r["mo_ta"], "band": r["muc"], "loai": LOAI[r["muc"]], "decompose": "none",
                   "vidu": len(r["vidu"]), "onclass": len(r["onclass"]), "btvn": len(r["btvn"]), "lythuyet": r["lt"],
                   "source_refs": list(dict.fromkeys(r["vidu"] + r["onclass"] + r["btvn"])),
                   "gian_giao": "dien-khuyet" if r["vidu"] else ""}
            if r["ve"]:
                row["ve_hinh"] = {"btvn": r["ve"]}
            row["stt"] = i
            ph["rows"].append(row)
        # Đích: chỉ số dòng có chữ "(đích)" hoặc dòng TH cuối của phiếu 7.
        k = next((i for i, r in enumerate(rows, 1) if "(đích)" in r["mo_ta"]), None)
        if k is None:
            k = max(i for i, r in enumerate(rows, 1) if r["muc"] == "TH" and r["onclass"])
        ph["dich"] = f"Dòng {k}: {p['dich']}"
        phieu.append(ph)
    lay = lambda f: chu.get(f) or cu[f]  # noqa: E731
    return {
        "slug": cu["slug"],
        "title": "Chương IX. Đường tròn ngoại tiếp và đường tròn nội tiếp (Bài 27 – Bài 29 SGK)",
        "grade": "lop-9", "subject": "hinh-hoc", "tier": "C", "tuan": "7 buổi", "chuong": "chuong-09",
        "luat_16_11": True, "luat_30_11": True, "thoiluong": THOILUONG,
        **{f: lay(f) for f in ("kien_thuc_nen", "lythuyet", "vidu", "dang_vd", "loisai", "kienthuc_nb")},
        "phieu": phieu,
    }


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        print(p["code"], p["title"], "|", p["dich"][:60])
        for r in p["rows"]:
            print(f"  {r['stt']:2} {r['band']} vd={r['vidu']} oc={r['onclass']} bt={r['btvn']} {r['dang'][:70]}")
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
