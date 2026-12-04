#!/usr/bin/env python3
"""Sửa phiếu D ch.IX 9C (buổi 9.4, Bài 29 Tứ giác nội tiếp — dạy t26) theo soát 25/11/2026.

Claude chốt khung + đề (bảng BAI, VD, LT), hình tính toạ độ ở hinh_phieu_d_ch9_9c.py; Gemini viết lời giải
bài + lời giải ví dụ (khoét ô). Sửa:
- Sai toán: Bài 4 cũ (KED, AKC là SO LE TRONG, không phải đồng vị) · Bài 10 cũ (H nằm giữa D, F ⇒ dùng EHD, đồng vị).
- Lý thuyết thuần SGK tr.80–82: bỏ "hệ quả góc ngoài" (không có trong SGK) và thẻ "kĩ thuật bắc cầu" tự đặt;
  thẻ 2 = đường tròn ngoại tiếp hình chữ nhật, hình vuông (SGK tr.82).
- Ví dụ 1 theo đúng H.9.30 (a, b không nội tiếp; c nội tiếp), Ví dụ 2 theo H.9.32.
- "Chứng minh tứ giác nội tiếp" không gắn [NB] nữa: bài TH cho sẵn "Biết tứ giác … nội tiếp" + câu dẫn [NB] một bước;
  bài đích / BTVN cuối giữ ý a [TH] như TM (TH3).
- Bỏ Bài 2 cũ (9.38 hai bước), Ví dụ 4 cũ (trùng phiếu G Bài 2), Bài 11 cũ (trùng phiếu G Bài 3) ⇒ giờ về quỹ.
- Hình nền + tikz_gv cho mọi bài HS vẽ tiếp (thay "HS tự vẽ" ×5′).

    .venv/bin/python scripts/gemini/hinh_phieu_d_ch9_9c.py
    .venv/bin/python scripts/gemini/sua_2711_phieu_d_ch9_9c.py viec
    python3 scripts/gemini/tho.py --mot sua2711-phieu-d-ch9-9c
    .venv/bin/python scripts/gemini/sua_2711_phieu_d_ch9_9c.py lap [--ghi]
"""
import copy
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SEED = ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/"
        "phieu-4-tu-giac-noi-tiep.json")
VID = "sua2711-phieu-d-ch9-9c"
MODEL = "gemini-4-hydrogen-medium"
HINH = json.loads((REPO / "storage/gemini/hinh-phieu-d-ch9-9c.json").read_text())
VE = "Vẽ tiếp vào Hình {n} các yếu tố còn thiếu theo đề."

# ── bài: nhãn mới -> (nhãn cũ, trường đổi, hình (khoá, số hình, ve_tiep) | None, ghi chú cho thợ)
BAI = {
    "Bài 1.": ("Bài 1.", dict(dang_id="NB1"), None, "GIỮ lời giải cũ."),
    "Bài 2.": ("Bài 3.", dict(dang_id="NB1"), None, "GIỮ lời giải cũ."),
    "Bài 3.": ("Bài 4.", dict(level=1, dang_id="NB2", statement=(
        r"Cho đường tròn $(O)$, dây $BC$, điểm $A$ trên cung nhỏ $BC$ ($AB < AC$), đường kính $AK$, $AD \perp BC$ tại $D$ "
        r"và $BE \perp AK$ tại $E$ (Hình 3). Biết tứ giác $ABDE$ nội tiếp. [[nguon:HK2 Phòng GD\&ĐT Ba Đình, 2024--2025, Bài IVb]]"
        r"[[br]]a) [NB] Trong tứ giác nội tiếp $ABDE$, tổng $\widehat{AED} + \widehat{ABD}$ bằng bao nhiêu độ?"
        r"[[br]]b) [NB] Trong $(O)$, góc $\widehat{AKC}$ bằng góc nào của tam giác $ABC$ (cùng chắn cung $AC$)?"
        r"[[br]]c) [NB] Hai góc $\widehat{KED}$ và $\widehat{AKC}$ (cát tuyến $AK$ cắt hai đường thẳng $DE$, $KC$) ở vị trí nào?"
        r"[[br]]\hspace*{1.4em}\makebox[0.24\linewidth][l]{A. So le trong.}\makebox[0.24\linewidth][l]{B. Đồng vị.}"
        r"\makebox[0.24\linewidth][l]{C. Trong cùng phía.}\makebox[0.24\linewidth][l]{D. Đối đỉnh.}")),
        ("bai4", 3, None),
        "a) $180^\\circ$ (tổng hai góc đối của tứ giác nội tiếp $ABDE$). b) $\\widehat{AKC}=\\widehat{ABC}$. "
        "c) Chọn A: $E$ nằm giữa $A$ và $K$, hai điểm $D$, $C$ nằm khác phía đối với $AK$ ⇒ so le trong. "
        "Mỗi ý MỘT dòng, không chứng minh $DE \\parallel KC$."),
    "Bài 4.": ("Bài 5.", dict(level=2, dang_id="NB2+TH1", tier="btvn", statement=(
        r"Cho nửa đường tròn $(O)$ đường kính $AB$. Lấy điểm $D$ thuộc nửa đường tròn, điểm $C$ thuộc cung $AD$; $AC$ cắt $BD$ "
        r"tại $E$, $AD$ cắt $BC$ tại $H$ (Hình 4). Biết tứ giác $CHDE$ nội tiếp. " + VE.format(n=4) +
        r" [[nguon:HK2 THCS Ngô Gia Tự, 2025--2026, đề 01, Bài 4.2b]]"
        r"[[br]]a) [NB] Trong đường tròn đi qua bốn điểm $C$, $H$, $D$, $E$, góc $\widehat{DEH}$ bằng góc nào (cùng chắn cung $DH$)?"
        r"[[br]]b) [TH] Chứng minh $\widehat{DAB} = \widehat{DEH}$.")),
        ("bai5", 4, 3),
        "Hình: $E$ nằm NGOÀI nửa đường tròn (trên tia đối của tia $CA$ và $DB$), $H$ nằm trong. "
        "a) $\\widehat{DEH}=\\widehat{DCH}$ (cùng chắn cung $DH$), một dòng. "
        "b) Theo câu a) $\\widehat{DEH}=\\widehat{DCH}$, mà $H$ thuộc đoạn $BC$ nên $\\widehat{DCH}=\\widehat{DCB}$; "
        "trong $(O)$ $\\widehat{DAB}=\\widehat{DCB}$ (cùng chắn cung $DB$); kết luận."),
    "Bài 5.": ("Bài 6.", dict(level=2, dang_id="NB2+TH2", statement=(
        r"Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Kẻ đường cao $AH$ của $\triangle ABC$ và đường kính "
        r"$AK$ của $(O)$. Gọi $M$ là hình chiếu của $C$ trên $AK$ (Hình 6). Biết tứ giác $AHMC$ nội tiếp. " + VE.format(n=6) +
        r" [[nguon:HK2 THCS Nghĩa Tân, 2025--2026, Bài IV.2b1]]"
        r"[[br]]a) [NB] Trong đường tròn đi qua bốn điểm $A$, $H$, $M$, $C$, góc $\widehat{AMH}$ bằng góc nào (cùng chắn cung $AH$)?"
        r"[[br]]b) [TH] Chứng minh $HM \parallel BK$.")),
        ("bai6", 6, 3),
        "a) $\\widehat{AMH}=\\widehat{ACH}$ (cùng chắn cung $AH$). "
        "b) Theo câu a) $\\widehat{AMH}=\\widehat{ACH}=\\widehat{ACB}$ ($H$ thuộc $BC$); trong $(O)$ $\\widehat{AKB}=\\widehat{ACB}$ "
        "(cùng chắn cung $AB$); nên $\\widehat{AMH}=\\widehat{AKB}$, hai góc ĐỒNG VỊ (cát tuyến $AK$, $M$ nằm giữa $A$ và $K$); kết luận."),
    "Bài 6.": ("Bài 7.", dict(level=3, dang_id="TH3+VD1", statement=(
        r"Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O; R)$. Các đường cao $BE$, $CF$ của $\triangle ABC$ "
        r"cắt nhau tại $H$; tia $AH$ cắt $BC$ tại $D$ (Hình 7). " + VE.format(n=7) +
        r" [[nguon:HK2 THCS Đoàn Thị Điểm, 2025--2026, Bài 7a--b1]]"
        r"[[br]]a) [TH] Chứng minh $BFEC$ là tứ giác nội tiếp và $AD \perp BC$."
        r"[[br]]b) [VD] Chứng minh $EH$ là tia phân giác của góc $\widehat{DEF}$.")),
        ("bai7", 7, 4),
        "BÀI ĐÍCH. a) khuôn: $BE \\perp AC$ ⇒ $\\triangle BEC$ vuông tại $E$ ⇒ $E$ thuộc đường tròn đường kính $BC$; tương tự $F$; "
        "Vậy $B, F, E, C$ cùng thuộc đường tròn đường kính $BC$; $H$ là trực tâm ⇒ $AH \\perp BC$, hay $AD \\perp BC$. "
        "b) $\\triangle HEC$ vuông tại $E$, $\\triangle HDC$ vuông tại $D$ ⇒ $C, E, H, D$ cùng thuộc đường tròn đường kính $HC$ "
        "⇒ $\\widehat{DEH}=\\widehat{DCH}$ (cùng chắn cung $DH$) $=\\widehat{BCF}$; $BFEC$ nội tiếp (câu a) ⇒ "
        "$\\widehat{FEB}=\\widehat{FCB}$ (cùng chắn cung $BF$), tức $\\widehat{FEH}=\\widehat{BCF}$; ⇒ $\\widehat{DEH}=\\widehat{FEH}$, "
        "tia $EH$ nằm giữa hai tia $ED$, $EF$; kết luận. Mỗi mắt một dòng, KHÔNG nối \"Do đó / suy ra / Mặt khác\"."),
    "Bài 7.": ("Bài 8.", dict(dang_id="NB3"), None, "GIỮ lời giải cũ."),
    "Bài 8.": ("Bài 9.", dict(level=1, dang_id="NB1", statement=(
        r"[NB] Cho hình bình hành $ABCD$ nội tiếp đường tròn $(O)$. Vì $ABCD$ là hình bình hành nên $\widehat{A} = \widehat{C}$, "
        r"vì $ABCD$ nội tiếp nên $\widehat{A} + \widehat{C} = 180^\circ$. Khi đó số đo góc $\widehat{A}$ là "
        r"[[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.20]][[br]]\hspace*{1.4em}"
        r"\makebox[0.24\linewidth][l]{A. $45^\circ$.}\makebox[0.24\linewidth][l]{B. $60^\circ$.}"
        r"\makebox[0.24\linewidth][l]{C. $90^\circ$.}\makebox[0.24\linewidth][l]{D. $120^\circ$.}")),
        None, "Chọn C. Một dòng: $2\\widehat{A}=180^\\circ$ nên $\\widehat{A}=90^\\circ$."),
    "Bài 9.": ("Bài 10.", dict(level=2, dang_id="NB2+TH2", statement=(
        r"Cho đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ ($C \neq A, B$) thuộc $(O)$, lấy điểm $D$ trên cung nhỏ $BC$; "
        r"$AC$ cắt $BD$ tại $E$; hạ $EH \perp AB$ tại $H$; tia $DH$ cắt $(O)$ tại điểm thứ hai $F$ (Hình 8). "
        r"Biết tứ giác $AHDE$ nội tiếp. " + VE.format(n=8) +
        r" [[nguon:Thi thử vào 10 lần 2 Phòng GD\&ĐT Thanh Oai, 2025--2026, Bài IV.2b1]]"
        r"[[br]]a) [NB] Trong đường tròn đi qua bốn điểm $A$, $H$, $D$, $E$, góc $\widehat{EHD}$ bằng góc nào (cùng chắn cung $ED$)?"
        r"[[br]]b) [TH] Chứng minh $EH \parallel CF$.")),
        ("bai10", 8, 3),
        "Hình: $E$ nằm ngoài $(O)$ ($C$ giữa $A$, $E$; $D$ giữa $B$, $E$), $H$ nằm giữa $D$ và $F$. "
        "a) $\\widehat{EHD}=\\widehat{EAD}$ (cùng chắn cung $ED$). "
        "b) Theo câu a) $\\widehat{EHD}=\\widehat{EAD}=\\widehat{CAD}$ ($C$ thuộc đoạn $AE$); trong $(O)$ $\\widehat{CAD}=\\widehat{CFD}$ "
        "(cùng chắn cung $CD$); nên $\\widehat{EHD}=\\widehat{CFD}$, hai góc ĐỒNG VỊ (cát tuyến $DF$); kết luận. "
        "TUYỆT ĐỐI không viết góc EHF, không viết so le trong."),
    "Bài 10.": ("Bài 12.", dict(level=3, dang_id="TH3+VD1", statement=(
        r"Cho tam giác $ABC$ ($AB > AC$) nội tiếp đường tròn tâm $O$. Gọi $M$ là trung điểm của đoạn thẳng $BC$; $E$, $F$ lần lượt "
        r"là chân đường vuông góc kẻ từ $M$ đến các đường thẳng $AB$, $AC$. Đường thẳng $AM$ cắt đường tròn $(O)$ tại điểm thứ hai "
        r"là $K$ (Hình 9). " + VE.format(n=9) +
        r" [[nguon:Thi thử vào 10 lần 1 THPT Sơn Tây, 2024--2025, Bài IV ý 1--2a]]"
        r"[[br]]a) [TH] Chứng minh tứ giác $AEMF$ nội tiếp."
        r"[[br]]b) [VD] Chứng minh $\widehat{KBC} = \widehat{MEF}$.")),
        ("bai12", 9, 3),
        "a) khuôn hai tam giác vuông ⇒ $A, E, M, F$ cùng thuộc đường tròn đường kính $AM$. "
        "b) $\\widehat{MEF}=\\widehat{MAF}$ (cùng chắn cung $MF$) $=\\widehat{KAC}$; trong $(O)$ $\\widehat{KAC}=\\widehat{KBC}$ "
        "(cùng chắn cung $KC$); kết luận."),
}
# nhãn trong việc Gemini -> nhãn in (27/11 sau cổng: Ngô Gia Tự xuống BTVN = TH1 của TM, bỏ Thanh Oai)
DOI_NHAN = {"Bài 1.": "Bài 1.", "Bài 2.": "Bài 2.", "Bài 3.": "Bài 3.", "Bài 5.": "Bài 4.", "Bài 6.": "Bài 5.",
            "Bài 8.": "Bài 6.", "Bài 4.": "Bài 7.", "Bài 10.": "Bài 8."}   # bỏ HĐ2 (Bài 7 việc) để BTVN về quỹ

# ── ví dụ: số mới -> (số cũ, hình (khoá, số) | None, ghi chú)
VD = {
    1: (1, ("vd1", 1), "Đề giữ. Hình 1 theo SGK H.9.30: a) có MỘT đỉnh nằm TRONG đường tròn ⇒ không nội tiếp; b) có MỘT đỉnh nằm "
        "NGOÀI đường tròn ⇒ không nội tiếp; c) cả bốn đỉnh nằm trên đường tròn ⇒ nội tiếp. Ô: 'trong', 'ngoài', 'không', 'là', "
        "và kết luận 'Vậy chỉ có Hình [[fill:c)]] vẽ tứ giác nội tiếp đường tròn.'"),
    2: (2, ("vd2", 2), "Đề giữ (SGK Ví dụ 2, H.9.32). Đi đúng SGK: tứ giác nội tiếp ⇒ $\\widehat{DAB}+\\widehat{BCD}=180^\\circ$ ⇒ "
        "$\\widehat{BCD}=110^\\circ$; $\\widehat{ABC}+\\widehat{CDA}=180^\\circ$ ⇒ $\\widehat{CDA}=50^\\circ$; tam giác $AXD$: "
        "$\\widehat{BXC}=\\widehat{AXD}=180^\\circ-70^\\circ-50^\\circ=60^\\circ$. 7–9 ô, kết luận 'Vậy … = [[fill:…]]' khoét cả hai số."),
    3: (3, None, "Đề giữ (SGK 9.21). Khoét thêm kết luận: 'Vậy hình thang $ABCD$ có hai góc kề một đáy bằng nhau nên là [[fill:hình thang cân]].'"),
    4: (5, None, "Đề + hình giữ (Ví dụ 5 cũ; đổi chữ 'Hình 4' thành 'Hình 5'). Lời giải cũ đúng ($E$ nằm giữa $B$, $P$ nên "
        "$\\widehat{BEF}$, $\\widehat{EPQ}$ đồng vị). Khoét thêm kết luận 'Vậy $EF [[fill:\\parallel]] PQ$.'"),
}

LT = [
    ("1. Tứ giác nội tiếp và định lí tổng hai góc đối",
     r"\nhanly{Định nghĩa.} Tứ giác có bốn đỉnh nằm trên một đường tròn được gọi là tứ giác nội tiếp đường tròn (hoặc đơn giản là "
     r"tứ giác nội tiếp) và đường tròn được gọi là đường tròn ngoại tiếp tứ giác.[[br]]\nhanly{Định lí.} Trong một tứ giác nội tiếp, "
     r"tổng số đo hai góc đối nhau bằng $180^\circ$: $\widehat{A}+\widehat{C}=180^\circ$ và $\widehat{B}+\widehat{D}=180^\circ$."
     r"[[br]]\textit{(SGK Toán 9 tập hai, Bài 29, tr.80--81)}", "lt1"),
    ("2. Đường tròn ngoại tiếp hình chữ nhật, hình vuông",
     r"Hình chữ nhật và hình vuông là các tứ giác nội tiếp. Đường tròn ngoại tiếp của chúng có tâm là giao điểm của hai đường "
     r"chéo và bán kính bằng một nửa độ dài đường chéo.[[br]]\textit{(SGK Toán 9 tập hai, Bài 29, tr.82)}", "lt2"),
]

CHUNG = r'''Bạn là thợ soạn phiếu học tập Toán 9 (HÌNH HỌC — chương IX, Bài 29 "Tứ giác nội tiếp", SGK Kết nối tri thức với cuộc sống, tập hai) cho học sinh lớp 9 TẦNG C (học lực trung bình yếu). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt. Học sinh đã học: góc nội tiếp, hai góc nội tiếp cùng chắn một cung thì bằng nhau, góc nội tiếp chắn nửa đường tròn, "tam giác vuông thì đỉnh góc vuông thuộc đường tròn đường kính cạnh huyền", dấu hiệu song song (so le trong, đồng vị), tia phân giác. Buổi này thêm: định nghĩa tứ giác nội tiếp, định lí tổng hai góc đối bằng $180^\circ$. KHÔNG dùng "góc ngoài của tứ giác nội tiếp", KHÔNG dùng dấu hiệu nhận biết tứ giác nội tiếp bằng tổng hai góc đối (chưa học).

## Luật cứng (vi phạm bị trả lại)
- CẤM chữ: "khuôn", "dạng đề", "Câu IV", điểm số, "tầng C", "mẹo", "chìa khóa", "bẫy", "bắc cầu", "Do đó", "do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy". CẤM xưng hô, văn nói: "em", "các em", "ta đi", "hôm nay", "nhé", "nào". Không chữ IN HOA để nhấn. Không dấu ba chấm, không câu cụt, không nháp.
- Lời giải theo NHỊP BÀI THI giống SGK: mỗi bước (mỗi mắt suy luận) một dòng, căn cứ trong ngoặc ở cuối dòng: "(hai góc nội tiếp cùng chắn cung $DH$)", "(tổng hai góc đối của tứ giác nội tiếp)". Dòng con mở đầu "[[br]]\hspace*{1.4em}" (đúng MỘT \hspace*{1.4em}, chỉ ở ĐẦU dòng). Mở dòng bằng "Xét …", "Ta có …", "Khi đó …", "Theo câu a), …", hoặc "$\Rightarrow$ …". Dòng "Vậy …" riêng ở cuối mỗi ý [TH]/[VD].
- Câu [NB]: MỘT dòng, trả lời đúng cái được hỏi, có căn cứ, không làm thêm. Trắc nghiệm mở đầu "Chọn X." rồi lí do ngắn.
- Toán trong $…$, góc viết \widehat{ABC}, song song \parallel, vuông góc \perp. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi). Escape \& trong "GD\&ĐT".
- Ghi chú sơ đồ đã được máy kiểm bằng toạ độ (góc bằng nhau, điểm nằm giữa, so le trong / đồng vị) — dùng ĐÚNG. Vẫn tự soát từng dòng; thấy lệch thì ghi vào "ghi_chu", không tự đổi. Chữ trong ghi chú (như "BÀI ĐÍCH", "7–9 ô") là cho người soạn, KHÔNG in.

## Đầu ra
{"sua":[…],"ghi_chu":"…"} — đủ mọi mục dưới đây, đúng nhãn:
- BÀI: {"label":"Bài N.","statement":<chép NGUYÊN đề sơ đồ, không đổi một chữ>,"solution":"a) …[[br]]\hspace*{1.4em}…[[br]]b) …"}. Bài ghi "GIỮ lời giải cũ" thì trả lại nguyên lời giải cũ.
- VÍ DỤ: {"label":"Ví dụ N.","statement":<ĐỀ ví dụ, KHÔNG có chữ "\textbf{Ví dụ N.}", giữ [[nguon:…]]>,"solution":<CHỈ các dòng lời giải, ngăn bằng [[br]], không có chữ "Lời giải", không \hspace>}. Ví dụ là giáo viên làm cùng lớp: khoét NHIỀU ô [[fill:đáp án]] (7–9 ô) ở chỗ giáo viên hỏi lớp (số đo góc, tên góc, tên cung, căn cứ, vị trí hai góc, kết luận). Ô trong $…$ thì đáp án KHÔNG bọc $ (vd "$\widehat{BCD}=[[fill:110^\circ]]$"). Một số đã nằm trong ô thì không in sẵn ở dòng phía dưới. Dòng cuối "Vậy …" có ô ở giá trị kết luận.
'''


def bai(seed):
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def vidu(seed):
    out = {}
    for s in seed["stages"]:
        for b in s["blocks"]:
            m = re.search(r"\\textbf\{Ví dụ (\d+)\.\}", b.get("text", "")[:200]) if b.get("variant") == "example" else None
            if m:
                out[int(m.group(1))] = b
    return out


def tach_vd(text):
    """Đề (bỏ \\textbf{Ví dụ N.} và hình nhúng) + lời giải của ví dụ cũ, cho thợ đọc."""
    de, _, lg = text.partition(r"{\sffamily\bfseries\color{brand}Lời giải}")
    de = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "[hình]", de, flags=re.S)
    de = re.sub(r"\\(interlinepenalty|clubpenalty|widowpenalty)=\d+|\\noindent|\\par|\\nopagebreak|\\smallskip|\\hfill", " ", de)
    de = re.sub(r"\\begin\{minipage\}\[t\]\{[0-9.]+\\linewidth\}\\vspace\{0pt\}|\\end\{minipage\}", " ", de)
    de = re.sub(r"\\textbf\{Ví dụ \d+\.\}", "", de)
    return re.sub(r"\s+", " ", de).strip(), lg.strip()


def viec():
    seed = json.loads((REPO / SEED).read_text())
    B, V = bai(seed), vidu(seed)
    dong = ["### BÀI"]
    for moi, (cu, tr, hinh, ghi) in BAI.items():
        st = tr.get("statement", B[cu]["statement"])
        dong.append(f"- {moi}\n    ĐỀ: {st}\n    LỜI GIẢI CŨ (tham khảo, có thể sai): {B[cu]['solution']}\n    GHI CHÚ: {ghi}")
    dong.append("### VÍ DỤ")
    for moi, (cu, hinh, ghi) in VD.items():
        de, lg = tach_vd(V[cu]["text"])
        dong.append(f"- Ví dụ {moi}.\n    ĐỀ CŨ: {de}\n    LỜI GIẢI CŨ: {lg}\n    GHI CHÚ: {ghi}")
    prompt = CHUNG + "\n## Sơ đồ\n" + "\n".join(dong) + "\n"
    labels = list(BAI) + [f"Ví dụ {k}." for k in VD]
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": SEED, "labels": labels}}
    out = REPO / f"storage/gemini/hang-doi/{VID}.json"
    out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), len(labels), "mục", len(prompt) // 1000, "k ký tự")


def gon(B):
    """Gọn giờ theo duration_gate (27/11): trên lớp 64′→~56′, BTVN 48′→~43′."""
    # Bài 2 (9.18): chỉ giữ ý a
    b = B["Bài 2."]
    b["statement"] = (b["statement"].split("[[br]]a) [NB] ")[0].replace("Tính số đo hai góc còn lại của tứ giác trong mỗi trường hợp sau:",
                      "Tính số đo hai góc còn lại của tứ giác, biết") + r" $\widehat{A} = 60^\circ$, $\widehat{B} = 80^\circ$.")
    b["statement"] = "[NB] " + b["statement"].replace("Bài tập 9.18a--b", "Bài tập 9.18a")
    b["solution"] = (r"$\widehat{C} = 180^\circ - \widehat{A} = 180^\circ - 60^\circ = 120^\circ$ và "
                     r"$\widehat{D} = 180^\circ - \widehat{B} = 180^\circ - 80^\circ = 100^\circ$ (tổng hai góc đối của tứ giác nội tiếp).")
    # Bài 3 (Ba Đình): chỉ giữ câu trắc nghiệm vị trí hai góc (TM: NB2 một câu)
    b = B["Bài 3."]
    dau, _, duoi = b["statement"].partition("[[br]]a) [NB] ")
    tn = duoi.split("[[br]]c) [NB] ")[1]
    b["statement"] = "[NB] " + dau.replace(" Biết tứ giác $ABDE$ nội tiếp.", "") + "[[br]]" + tn.replace(
        "Hai góc $\\widehat{KED}$", "Hai góc $\\widehat{KED}$")
    b["solution"] = b["solution"].split("[[br]]c) ")[1]
    b["statement"] = b["statement"].split(r"[[br]]\hspace*{1.4em}\makebox")[0].replace(
        " (cát tuyến $AK$ cắt hai đường thẳng $DE$, $KC$)", " (đối với hai đường thẳng $DE$, $KC$ và cát tuyến $AK$)")
    b["options"] = ["So le trong.", "Đồng vị.", "Trong cùng phía.", "Đối đỉnh."]
    b["answer"] = "A"
    # Bài 4 cũ = Ngô Gia Tự (BTVN): một ý [TH]
    b = B["Bài 4."]
    dau, _, duoi = b["statement"].partition("[[br]]a) [NB] ")
    b["statement"] = "[TH] " + dau + r"[[br]]Chứng minh $\widehat{DAB} = \widehat{DEH}$."
    a, _, bb = b["solution"].partition("[[br]]b) ")
    dong = bb.split("[[br]]")
    assert dong[0].startswith("Theo câu a)"), dong[0]
    b["solution"] = a[3:] + "[[br]]" + "[[br]]".join(dong[1:])
    b["level"], b["dang_id"] = 2, "TH1"
    b["hints"] = [r"Trong đường tròn đi qua bốn điểm $C$, $H$, $D$, $E$, góc $\widehat{DEH}$ bằng góc nào cùng chắn cung $DH$? "
                  r"Trong $(O)$, góc vừa tìm bằng góc nào cùng chắn cung $DB$?"]


# ── lắp ráp
def hop_vd(so, de, lg, hinh):
    """Khối ví dụ: đề (+ hình bên phải) rồi lời giải."""
    dau = rf"\textbf{{Ví dụ {so}.}} {de}"
    if hinh:
        k, n = hinh
        tz = HINH[k]
        if k == "vd1":   # ba hình ngang dưới đề (như SGK)
            dau += (r"\par\nopagebreak\smallskip\nopagebreak{\centering\adjustbox{max totalheight=2.8cm,max width=0.85\linewidth}{"
                    + tz + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}Hình " + str(n) + r"}\par}\smallskip ")
        else:
            dau = (r"\noindent\begin{minipage}[t]{0.62\linewidth}\vspace{0pt}" + dau + r"\end{minipage}\hfill"
                   r"\begin{minipage}[t]{0.35\linewidth}\vspace{0pt}\centering\adjustbox{max width=\linewidth,max totalheight=3.4cm}{"
                   + tz + r"}\par\vspace{2pt}{\sffamily\scriptsize\itshape\color{muted}Hình " + str(n) + r"}\end{minipage}\par\smallskip ")
    return (r"\interlinepenalty=10000\clubpenalty=10000\widowpenalty=10000 " + dau +
            r" \interlinepenalty=0\clubpenalty=150\widowpenalty=150 {\sffamily\bfseries\color{brand}Lời giải}[[br]]" + lg)


def lap(ghi):
    seed = json.loads((REPO / SEED).read_text())
    B, V = bai(seed), vidu(seed)
    kq = json.loads((REPO / f"storage/gemini/xong/{VID}.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    R = {r["label"].strip(): r for r in data["sua"]}
    print("## ghi chú thợ:", data["ghi_chu"])
    can = set(BAI) | {f"Ví dụ {k}." for k in VD}
    assert can == set(R), can ^ set(R)
    cam = re.compile(r"[Dd]o đó|[Ss]uy ra|Mặt khác|Như vậy|bắc cầu|khuôn|nháp|…|\.\.\.|góc ngoài|\bem\b|EHF|\\hspace\*\{1\.4em\}\\hspace")

    moi_bai = {}
    for moi, (cu, tr, hinh, gc) in BAI.items():
        b = copy.deepcopy(B[cu])
        b.update(tr)
        b["label"] = moi
        b.pop("draw", None); b.pop("hints", None)
        r = R[moi]
        assert r["statement"].strip() == b["statement"].strip(), f"{moi}: thợ đổi đề"
        if gc != "GIỮ lời giải cũ.":
            assert not cam.search(r["solution"]), (moi, cam.search(r["solution"]).group())
            b["solution"] = (r["solution"].replace(r", $\Rightarrow", r"[[br]]\hspace*{1.4em}$\Rightarrow")
                             .replace("Khi đó tia $EH$ nằm giữa", "Mà tia $EH$ nằm giữa"))
        if hinh:
            k, n, ve = hinh
            b["figure"] = {"tikz": HINH[k], "caption": f"Hình {n}", "pos": "right", "width": "0.30"}
            if ve:
                b["figure"]["tikz_gv"] = HINH[k + "_gv"]
                b["figure_given"] = False
                b["ve_tiep"] = ve
        moi_bai[moi] = b
        print(f"--- {moi}\n   " + b["solution"].replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))

    # luật cứng 04/11 (dan_dat_gate): bài chứng minh ở LT2/BTVN HS TỰ VẼ ⇒ bỏ hình nền; đổi nhãn theo bố cục mới
    for k, b in moi_bai.items():
        if BAI[k][2] and BAI[k][2][2]:
            n = BAI[k][2][1]
            b["statement"] = b["statement"].replace(f" (Hình {n})", "").replace(" " + VE.format(n=n), "")
            for t in ("figure", "figure_given", "ve_tiep"):
                b.pop(t, None)
            b["draw"] = True
        b["solution"] = b["solution"].replace(r"$\Rightarrow$ Bốn điểm $A$, $E$, $M$, $F$", r"$\Rightarrow A$, $E$, $M$, $F$")
    gon(moi_bai)
    moi_bai = {moi: dict(moi_bai[cu], label=moi) for cu, moi in DOI_NHAN.items()}

    moi_vd = {}
    for moi, (cu, hinh, _gc) in VD.items():
        r = R[f"Ví dụ {moi}."]
        assert not cam.search(r["solution"] + r["statement"]), (moi, cam.search(r["solution"] + r["statement"]).group())
        assert "[[fill:" in r["solution"].split("[[br]]")[-1], f"Ví dụ {moi}: kết luận chưa khoét"
        b = copy.deepcopy(V[cu])
        if moi == 4:     # giữ đề + hình nhúng của Ví dụ 5 cũ
            dau = V[cu]["text"].split(r"{\sffamily\bfseries\color{brand}Lời giải}")[0]
            b["text"] = dau.replace("Ví dụ 5.", "Ví dụ 3.") + \
                r"{\sffamily\bfseries\color{brand}Lời giải}[[br]]" + r["solution"]
        else:
            de = re.match(r"(.*?\[\[nguon:[^\]]*\]\])", r["statement"], re.S).group(1)   # bỏ mã bố cục thợ chép theo
            b["text"] = hop_vd(moi, de, r["solution"], hinh)
        moi_vd[moi] = b
        print(f"--- Ví dụ {moi}: {r['statement'][:120]}\n   " + r["solution"].replace("[[br]]", "\n   "))

    # dựng lại các chặng
    for s in seed["stages"]:
        if s["kind"] == "concept":
            for b, (t, txt, k) in zip([x for x in s["blocks"] if x.get("variant") == "theory"], LT):
                b["title"], b["text"] = t, txt
                b["figure"] = {"type": "tikz", "tikz": HINH[k], "caption": "", "pos": "right"}
            s["teacher_note"] = "5 phút: định nghĩa, định lí tổng hai góc đối (SGK tr.80--81) và đường tròn ngoại tiếp hình chữ nhật, hình vuông (tr.82)."
        if s["kind"] == "practice1":
            dich = next(b for b in s["blocks"] if "Đích của buổi học" in b.get("text", ""))
            dich["text"] = (r"\textbf{Đích của buổi học:} Bài 5 — chứng minh tứ giác $BFEC$ nội tiếp và $EH$ là tia phân giác "
                            r"của $\widehat{DEF}$.[[br]]Mạch 1: nhận biết tứ giác nội tiếp, tính góc. Mạch 2: dùng góc nội tiếp "
                            r"của hai đường tròn để chứng minh hai đường thẳng song song, tia phân giác.")
            h1 = next(b for b in s["blocks"] if b.get("variant") == "heading")
            s["blocks"] = [dich, h1, moi_vd[1], moi_bai["Bài 1."], moi_vd[2], moi_bai["Bài 2."]]
            s["teacher_note"] = "Ví dụ 1 dẫn sang Bài 1; Ví dụ 2 dẫn sang Bài 2."
        if s["kind"] == "practice2":
            hd = [b for b in s["blocks"] if b.get("variant") == "heading"]
            hd[1]["text"] = "Mạch 2. Chứng minh hai đường thẳng song song và tia phân giác"
            s["blocks"] = [hd[1], moi_bai["Bài 3."], moi_vd[4], moi_bai["Bài 4."], moi_bai["Bài 5."]]
            s["teacher_note"] = ("Bài 3 nhận ra cặp góc so le trong trên hình in sẵn; Ví dụ 3 dẫn sang Bài 4; "
                                 "Bài 5 (đích) làm độc lập như đi thi. HS tự vẽ hình vào vở.")
        if s["kind"] == "reflection":
            mm = next(b for b in s["blocks"] if b.get("type") == "mindmap")
            mm["branches"][0]["children"][1]["label"] = r"HCN, hình vuông: tâm là giao điểm hai [[blank:1.6cm]]"
            mm["root"] = "Tứ giác nội tiếp"
            mm["branches"][1]["label"] = "Góc nội tiếp"
            mm["branches"][1]["children"][0]["label"] = r"Hai góc bằng nhau $\Rightarrow$ tia [[blank:1.5cm]]"
            para = [b for b in s["blocks"] if b.get("type") == "para"]
            s["blocks"] = [mm] + para + [moi_bai[k] for k in ("Bài 6.", "Bài 7.", "Bài 8.")]
            s["solution"] = r"Đáp án sơ đồ tư duy: $180^\circ$ · đường chéo · phân giác · song song."
            s["teacher_note"] = "Sơ đồ tư duy 2 phút cuối buổi. BTVN Bài 6--8 in thành phiếu riêng."
    seed["title"] = "Bài 29. Tứ giác nội tiếp"
    seed["khuon"] = "chung_minh"
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED)


if __name__ == "__main__":
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
