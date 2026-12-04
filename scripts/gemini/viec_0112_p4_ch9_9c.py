#!/usr/bin/env python3
"""Giao Gemini — phiếu 4 ch.IX 9C (Chứng minh hai góc bằng nhau, tia phân giác), luật 30/11 (dựng 01/12/2026).

Claude chốt khung (bài, mức, đề, đáp số, cách giải — đã kiểm bằng toạ độ storage/preview/ch9-p4-0112/kiem_so.py);
Gemini viết chữ: câu NB trắc nghiệm, lời giải bài TH/VD như đi thi, lời giải mẫu điền khuyết 2 ví dụ, thẻ lý thuyết,
KTBC, sơ đồ tư duy.
  .venv/bin/python scripts/gemini/viec_0112_p4_ch9_9c.py → .venv/bin/python scripts/gemini/tho.py --mot dung-0112-p4-ch9-9c
scripts/dung_phieu_4_ch9_9c.py đọc lại storage/gemini/xong/dung-0112-p4-ch9-9c.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA = REPO / "scripts/gemini/schema/dung-phieu-p4-ch9.json"
ID = "dung-0112-p4-ch9-9c"

P = r'''Bạn soạn chữ cho một phiếu bài tập Hình học lớp 9 (lớp học sinh yếu–trung bình, SGK Kết nối tri thức, chương IX, chủ đề "Chứng minh hai góc bằng nhau, tia phân giác" bằng góc nội tiếp cùng chắn một cung). KHÔNG chạy lệnh, KHÔNG mở file. Toàn bộ đáp số, cách giải đã được chốt bên dưới — bạn chỉ viết chữ, KHÔNG đổi cách giải, KHÔNG đổi đáp án.

HS đã học: góc nội tiếp (Bài 27), đường tròn ngoại tiếp tam giác vuông (Bài 28), tứ giác nội tiếp — CHỈ định lí thuận: tổng hai góc đối bằng $180^\circ$ (Bài 29), chứng minh bốn điểm cùng thuộc một đường tròn bằng hai góc vuông. CHƯA học: góc tạo bởi tiếp tuyến và dây, góc ngoài của tứ giác nội tiếp, dấu hiệu đảo. Không dùng các kiến thức chưa học.

## Trình bày chung (bắt buộc)
- LaTeX trong $…$: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\backsim$. Phẩy thập phân {,}. Phân số \dfrac.
- Nhịp đi thi: nêu cấu hình → kết luận, mỗi bước MỘT dòng, các dòng nối bằng [[br]], mỗi bước có căn cứ ngắn trong ngoặc, ví dụ "(hai góc nội tiếp cùng chắn cung $ED$)". Luôn nói rõ "Xét đường tròn …" trước khi dùng góc nội tiếp. Dòng cuối "Vậy …" một lần.
- CẤM: dấu ⇔, "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", dấu ";" nối hai bước, văn nói ("nhé", "ta thấy ngay", "dễ thấy", "rõ ràng"), chữ IN HOA để nhấn, dòng nháp/tự sửa. Dùng $\Rightarrow$ đầu dòng khi cần.
- JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON).

## Việc 1 — câu Nhận biết trắc nghiệm (label, đáp án đúng đã chốt)
Với mỗi câu: "statement" bắt đầu bằng "[NB] ", câu hỏi ngắn, rõ, tự đủ, KHÔNG ghi A/B/C/D trong statement; "options" đúng 4 chuỗi ngắn (không ghi "A." ở đầu), đúng MỘT phương án đúng, 3 nhiễu là lỗi HS hay nhầm, không trùng nhau; "answer" là chữ cái; "solution" 1–2 dòng căn cứ rồi dòng "Vậy chọn X.". Vị trí đáp án đúng rải đều A–D theo đúng chữ cái đã cho dưới đây.
- "Bài 1." Ý: Trong một đường tròn, các góc nội tiếp cùng chắn một cung thì … ⇒ đúng: "bằng nhau". Đặt đáp án ở C.
- "Bài 2." Ý (có Hình 1 vẽ tứ giác $ABCD$ nội tiếp đường tròn $(O)$ và hai đường chéo $AC$, $BD$): Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ (Hình 1). Hai góc $\widehat{ABD}$ và $\widehat{ACD}$ có quan hệ gì? ⇒ đúng: "bằng nhau vì cùng chắn cung $AD$". Nhiễu: cùng chắn cung $BC$ nên bằng nhau; bù nhau; phụ nhau. Đặt đáp án ở A.
- "Bài 4." Ý: Đường thẳng $c$ cắt hai đường thẳng song song $a$ và $b$. Cặp góc nào sau đây luôn bằng nhau? ⇒ đúng: "hai góc so le trong". Nhiễu: hai góc trong cùng phía, hai góc kề bù, hai góc phụ nhau. Đặt đáp án ở B.
- "Bài 5." Ý: $\widehat{ACB}$ là góc nội tiếp, $\widehat{AOB}$ là góc ở tâm cùng chắn cung nhỏ $AB$ của đường tròn $(O)$. Hệ thức đúng? ⇒ đúng: $\widehat{ACB} = \dfrac{1}{2}\widehat{AOB}$. Nhiễu: $\widehat{ACB} = \widehat{AOB}$; $\widehat{ACB} = 2\widehat{AOB}$; $\widehat{ACB} + \widehat{AOB} = 180^\circ$. Đặt đáp án ở D.
- "Bài 6." Ý: Tia $Ox$ nằm giữa hai tia $Oy$ và $Oz$. Muốn chứng minh $Ox$ là tia phân giác của $\widehat{yOz}$, ta chứng minh điều nào? ⇒ đúng: $\widehat{yOx} = \widehat{xOz}$. Nhiễu: $\widehat{yOx} + \widehat{xOz} = 180^\circ$; $\widehat{yOz} = 90^\circ$; $\widehat{yOx} = \widehat{yOz}$. Đặt đáp án ở C.
- "Bài 7." Ý: Tứ giác $ABCD$ nội tiếp đường tròn có $\widehat{BAD} = 70^\circ$. Số đo $\widehat{BCD}$ bằng? ⇒ đúng $110^\circ$. Nhiễu $70^\circ$, $20^\circ$, $140^\circ$. Đặt đáp án ở A.
- "Bài 8." Ý: Hai góc đối đỉnh thì … ⇒ đúng "bằng nhau". Nhiễu: bù nhau; phụ nhau; kề bù. Đặt đáp án ở B.
- "Bài 12." (bài về nhà, có Hình 4) Ý: Cho điểm $I$ nằm ngoài đường tròn $(O)$. Qua $I$ kẻ hai đường thẳng lần lượt cắt $(O)$ tại $A$, $B$ và $C$, $D$ sao cho $A$ nằm giữa $B$ và $I$, $C$ nằm giữa $D$ và $I$ (Hình 4). Góc nào sau đây bằng $\widehat{CBD}$? ⇒ đúng: $\widehat{CAD}$ (hai góc nội tiếp cùng chắn cung $CD$). Nhiễu: $\widehat{ACD}$, $\widehat{ABC}$, $\widehat{BDA}$. Đặt đáp án ở D. Giữ thẻ [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.19]] ở cuối statement.
- "Bài 13." Ý: $\triangle ABC$ cân tại $A$ có $\widehat{B} = 50^\circ$. Số đo $\widehat{A}$? ⇒ đúng $80^\circ$. Nhiễu $50^\circ$, $65^\circ$, $130^\circ$. Đặt đáp án ở B.
- "Bài 14." Ý: Hai góc cùng bù với một góc thứ ba thì … ⇒ đúng "bằng nhau". Nhiễu: bù nhau; phụ nhau; đối đỉnh. Đặt đáp án ở D.

## Việc 2 — lời giải bài tự luận (HS tự làm; lời giải dành cho Sổ tay GV)
Trả về "statement": "" , "options": [], "answer": "" và "solution" = lời giải như bài thi theo đúng cách giải đã chốt:
- "Bài 9." Đề: đường tròn $(O)$ đường kính $AB$, $C$ thuộc $(O)$ ($CA<CB$), $D$ thuộc đoạn $OA$; đường thẳng qua $C$ vuông góc với $CD$ cắt tiếp tuyến của $(O)$ tại $B$ ở $F$. Biết $B$, $C$, $D$, $F$ cùng thuộc đường tròn đường kính $DF$. Chứng minh $\widehat{FCB} = \widehat{FDB}$.
  Cách giải: Xét đường tròn đường kính $DF$: $\widehat{FCB}$ và $\widehat{FDB}$ là hai góc nội tiếp cùng chắn cung $FB$ ⇒ bằng nhau. (Nêu rõ đỉnh $C$, $D$ thuộc đường tròn, cạnh chứa dây.)
- "Bài 10." Đề: đường tròn $(O)$, hai đường kính $AB \perp CD$ tại $O$; $M$ trên tia đối của tia $CA$; $CH \perp BM$ tại $H$. Biết tứ giác $BOCH$ nội tiếp. Chứng minh $HO$ là tia phân giác của $\widehat{BHC}$.
  Cách giải: $OB = OC$ (bán kính), $\widehat{BOC} = 90^\circ$ ⇒ $\triangle OBC$ vuông cân tại $O$ ⇒ $\widehat{OBC} = \widehat{OCB} = 45^\circ$. Xét đường tròn ngoại tiếp tứ giác $BOCH$: $\widehat{BHO} = \widehat{BCO} = 45^\circ$ (cùng chắn cung $BO$), $\widehat{CHO} = \widehat{CBO} = 45^\circ$ (cùng chắn cung $CO$) ⇒ $\widehat{BHO} = \widehat{CHO}$, mà tia $HO$ nằm giữa hai tia $HB$, $HC$. Vậy $HO$ là tia phân giác của $\widehat{BHC}$.
- "Bài 11." Đề: tứ giác $ABCD$ nội tiếp đường tròn $(O)$ đường kính $AD$ ($B$ thuộc cung nhỏ $AC$), $H = AC \cap BD$, $HK \perp AD$ tại $K$. Biết tứ giác $ABHK$ nội tiếp. Chứng minh $BD$ là tia phân giác của $\widehat{CBK}$.
  Cách giải (bắc cầu): Xét đường tròn ngoại tiếp tứ giác $ABHK$: $\widehat{HBK} = \widehat{HAK}$ (cùng chắn cung $HK$), tức $\widehat{DBK} = \widehat{CAD}$ ($H$ thuộc $BD$ và $AC$, $K$ thuộc $AD$). Xét đường tròn $(O)$: $\widehat{CAD} = \widehat{CBD}$ (cùng chắn cung $CD$). ⇒ $\widehat{DBK} = \widehat{CBD}$, tia $BD$ nằm giữa hai tia $BC$, $BK$. Vậy $BD$ là tia phân giác của $\widehat{CBK}$.
- "Bài 15." Đề: tam giác nhọn $ABC$ ($AB<AC$), đường cao $AD$, $N$, $T$ là chân đường vuông góc kẻ từ $D$ đến $AB$, $AC$. Biết $A$, $N$, $D$, $T$ cùng thuộc một đường tròn. Chứng minh $\widehat{DNT} = \widehat{DAT}$.
  Cách giải: Xét đường tròn đi qua $A$, $N$, $D$, $T$ (đường kính $AD$): $\widehat{DNT}$ và $\widehat{DAT}$ là hai góc nội tiếp cùng chắn cung $DT$ ⇒ bằng nhau.
- "Bài 16." Đề: tam giác nhọn $ABC$ nội tiếp $(O)$, đường cao $AD$; tiếp tuyến tại $A$ cắt đường thẳng $BC$ tại $E$; $M$ là chân đường vuông góc từ $O$ đến $BC$; $AH$ là đường cao của $\triangle OAE$. Biết tứ giác $AOME$ nội tiếp. Chứng minh $\widehat{OAM} = \widehat{HAD}$.
  Cách giải (bắc cầu qua $\widehat{OEM}$): Xét đường tròn ngoại tiếp tứ giác $AOME$: $\widehat{OAM} = \widehat{OEM}$ (cùng chắn cung $OM$). $\widehat{AHE} = 90^\circ$, $\widehat{ADE} = 90^\circ$ ⇒ $H$, $D$ thuộc đường tròn đường kính $AE$ (đỉnh góc vuông thuộc đường tròn đường kính cạnh huyền) ⇒ $A$, $H$, $D$, $E$ cùng thuộc đường tròn đường kính $AE$. Xét đường tròn đường kính $AE$: $\widehat{HAD} = \widehat{HED}$ (cùng chắn cung $HD$). $H$ thuộc đoạn $OE$, $D$ và $M$ thuộc đường thẳng $BC$ cùng phía với $E$ ⇒ $\widehat{HED} = \widehat{OEM}$. Vậy $\widehat{OAM} = \widehat{HAD}$ (cùng bằng $\widehat{OEM}$).

## Việc 3 — lời giải mẫu ĐIỀN KHUYẾT cho 2 ví dụ (label "Ví dụ 1", "Ví dụ 2")
Trả về "statement": "", "options": [], "answer": "", "solution" = CHỈ phần lời giải (không ghi chữ "Lời giải", không chép đề, không mở đầu bằng [[br]]).
Quy tắc khoét (Thầy: "điền khuyết mớm quá thì không còn là ví dụ"): in sẵn CHỈ khung câu ("Xét …", "có", "nên", "là hai góc nội tiếp cùng chắn cung", "Vậy", dấu "="); khoét bằng [[fill:đáp án]]: mọi căn cứ/tên định lí ([[fill:hai góc nội tiếp cùng chắn một cung]]), tên đường tròn được xét ($[[fill:AB]]$), tên góc/cung phải chọn ($[[fill:\widehat{ACD}]]$, $[[fill:ED]]$), kết luận. Ô trong công thức đặt TRONG $…$: $\widehat{ABD} = [[fill:\widehat{ACD}]]$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]], đáp án trong ô không chứa ] hay |. Mỗi dòng ≥ 2 ô; dòng có ≥ 3 ô liền nhau thì tách làm hai dòng. Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại. Câu "Vậy …" phải có ô.
- "Ví dụ 1" (mức Thông hiểu, mẫu cho Bài 9, 10). Đề: $\triangle ABC$ vuông tại $A$, $O$ trung điểm $AC$; đường tròn $(O)$ đường kính $AC$ cắt cạnh $BC$ tại $D$; $AE \perp OB$ tại $E$. Biết bốn điểm $A$, $B$, $D$, $E$ cùng thuộc đường tròn đường kính $AB$. Chứng minh $\widehat{EAD} = \widehat{EBD}$.
  Cách giải: Xét đường tròn đường kính $AB$ có $A$, $B$, $D$, $E$ thuộc đường tròn. $\widehat{EAD}$ có đỉnh $A$ thuộc đường tròn, hai cạnh chứa hai dây $AE$, $AD$ ⇒ là góc nội tiếp chắn cung $ED$. $\widehat{EBD}$ có đỉnh $B$ thuộc đường tròn, hai cạnh chứa hai dây $BE$, $BD$ ⇒ là góc nội tiếp chắn cung $ED$. ⇒ hai góc nội tiếp cùng chắn cung $ED$. Vậy $\widehat{EAD} = \widehat{EBD}$. Tổng 8–12 ô.
- "Ví dụ 2" (mức Vận dụng, mẫu bắc cầu cho Bài 11). Đề: $\triangle ABC$ vuông tại $A$ ($AB>AC$), $M$ trên cạnh $AC$; đường tròn đường kính $MC$ cắt $BC$ tại $E$, cắt đường thẳng $BM$ tại $D$. Biết tứ giác $ABCD$ nội tiếp. Chứng minh $\widehat{ABD} = \widehat{MED}$.
  Cách giải: Hai góc nằm ở hai đường tròn khác nhau ⇒ tìm góc trung gian $\widehat{ACD}$. Xét đường tròn ngoại tiếp tứ giác $ABCD$: $\widehat{ABD} = \widehat{ACD}$ (hai góc nội tiếp cùng chắn cung $AD$). Xét đường tròn đường kính $MC$: $\widehat{MCD} = \widehat{MED}$ (hai góc nội tiếp cùng chắn cung $MD$). $M$ thuộc cạnh $AC$ ⇒ tia $CM$ trùng tia $CA$ ⇒ $\widehat{ACD} = \widehat{MCD}$. Vậy $\widehat{ABD} = \widehat{MED}$ (cùng bằng $\widehat{ACD}$). Tổng 12–16 ô.
Tự đếm số ô mỗi ví dụ, ghi vào ghi_chu.

## Việc 4 — các khối chữ khác (mảng "khoi", mỗi phần tử {"ten": ..., "text": ...})
- "ktbc": Kiểm tra bài cũ, 3 câu hỏi miệng ngắn đánh số 1), 2), 3) nối [[br]], mở bằng "Trả lời nhanh (xem hình bên):". Hình: tam giác nhọn $ABC$, hai đường cao $BE$, $CF$, đường tròn đường kính $BC$ vẽ nét đứt. Câu 1: $\widehat{BEC}$, $\widehat{BFC}$ bằng bao nhiêu độ? Câu 2: Bốn điểm $B$, $C$, $E$, $F$ cùng thuộc đường tròn nào? Câu 3: Hai góc $\widehat{EBC}$ và $\widehat{EFC}$ cùng chắn cung nào của đường tròn đó, chúng có bằng nhau không?
- "ktbc_gv": ghi chú GV 1–2 câu: đáp án ba câu (90°; đường tròn đường kính $BC$; cùng chắn cung $EC$, bằng nhau), dẫn vào bài.
- "lt_phuong_phap": thẻ lý thuyết "Chứng minh hai góc bằng nhau bằng góc nội tiếp", ba bước dùng \nhanly{Bước 1.} … : (1) tìm một đường tròn đi qua đỉnh của hai góc và hai đầu cung (đường tròn đề cho, hoặc tứ giác nội tiếp đã biết, hoặc hai góc vuông cùng nhìn một đoạn); (2) chỉ ra hai góc là góc nội tiếp cùng chắn một cung, ghi rõ xét đường tròn nào; (3) kết luận. Thêm \nhanly{Bắc cầu.} hai góc không cùng một đường tròn thì tìm góc thứ ba bằng cả hai (mỗi đẳng thức một đường tròn). 4–6 dòng nối [[br]].
- "lt_phan_giac": thẻ "Chứng minh tia phân giác": tia $Ox$ là tia phân giác của $\widehat{yOz}$ khi tia $Ox$ nằm giữa hai tia $Oy$, $Oz$ và $\widehat{yOx} = \widehat{xOz}$. Cách làm: chứng minh hai góc bằng nhau như trên (thường qua góc nội tiếp, hoặc cùng bằng một số đo), rồi nêu tia nằm giữa. 2–3 dòng.
- "bay": thẻ lỗi hay gặp, 3 gạch đầu dòng "- " nối [[br]]: viết "cùng chắn cung" mà không nêu xét đường tròn nào; đọc sai cung bị chắn (cung bị chắn nằm bên trong góc); chứng minh tia phân giác mà quên nêu tia nằm giữa hai tia.
- "mindmap": JSON-chuỗi KHÔNG dùng; thay vào đó viết 6 nhánh con ngắn dạng "Nhánh|con 1|con 2" mỗi nhánh một dòng nối "\n", 3 nhánh: TÌM ĐƯỜNG TRÒN, CÙNG CHẮN MỘT CUNG, TIA PHÂN GIÁC; mỗi con ≤ 6 chữ, trong mỗi nhánh có đúng một con chứa ô [[blank:1.6cm]] cho HS điền.
- "mindmap_dap_an": đáp án các ô trống của mindmap, một dòng.

## Đầu ra JSON
{"sua": [{"label": "Bài 1.", "statement": "...", "options": [...4], "answer": "C", "solution": "..."}, … các Bài 1, 2, 4, 5, 6, 7, 8, 12, 13, 14 (Việc 1), Bài 9, 10, 11, 15, 16 (Việc 2), Ví dụ 1, Ví dụ 2 (Việc 3)], "khoi": [{"ten": "ktbc", "text": "..."}, …], "ghi_chu": "..."}
Tự soát cuối: đúng đáp án đã chốt; mỗi câu NB đúng một phương án đúng; không dùng chữ cấm; ghi nghi ngờ vào ghi_chu.
'''


def main():
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["sua", "khoi", "ghi_chu"], "properties": {
        "sua": {"type": "array", "items": {"type": "object", "required": ["label", "statement", "options", "answer", "solution"],
                                           "properties": {"label": {"type": "string"}, "statement": {"type": "string"},
                                                          "options": {"type": "array", "items": {"type": "string"}},
                                                          "answer": {"type": "string"}, "solution": {"type": "string"}}}},
        "khoi": {"type": "array", "items": {"type": "object", "required": ["ten", "text"],
                                            "properties": {"ten": {"type": "string"}, "text": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID)


main()
