#!/usr/bin/env python3
"""Giao Gemini viết CHỮ cho phần sửa phiếu 3 ch.IX 9C (đường kính phụ ⇒ hệ thức tích) — 29/12/2026.

Claude đã chốt khung (bài nào, đề gốc nào, mức nào, mạch chứng minh). Gemini chỉ viết lời giải / câu NB.
    python3 scripts/gemini/viec_2912_p3_ch9_9c.py      # ghi việc p3ch9-2912 vào hàng đợi
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ID = "p3ch9-2912"
PROMPT = r'''Bạn viết CHỮ cho một phiếu Hình học lớp 9 (học sinh YẾU, tầng C), chương IX, phiếu "Đường kính phụ và góc nội tiếp suy hệ thức tích". KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (học sinh chép để đi thi)
- MỖI bước MỘT dòng, các dòng nối bằng [[br]]. Dòng cuối là "Vậy …" nhắc lại đúng điều phải chứng minh.
- Đi ĐÚNG mạch chứng minh cho sẵn, đủ mắt xích, không thêm điều đề không cho. Mỗi dòng tối đa một dấu $\Rightarrow$ (riêng dòng tỉ số rồi suy tích được viết "$\Rightarrow \dfrac{..}{..} = \dfrac{..}{..}$" một dòng, "$\Rightarrow$ tích" dòng sau).
- Góc nội tiếp viết: "Xét $(O)$: $\widehat{ABC} = \widehat{AKC}$ (hai góc nội tiếp cùng chắn cung $AC$), hay $\widehat{ABD} = \widehat{AKC}$ (vì $D \in BC$)." — khi đổi tên góc phải nêu điểm thuộc đoạn.
- Góc chắn nửa đường tròn viết: "Xét $(O)$ đường kính $AK$: $\widehat{ACK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)."
- Đồng dạng viết: "Xét $\triangle ADB$ và $\triangle ACK$ có:" [[br]] "$\widehat{ADB} = \widehat{ACK} = 90^\circ$;\quad $\widehat{ABD} = \widehat{AKC}$ (chứng minh trên)." [[br]] "$\Rightarrow \triangle ADB \backsim \triangle ACK$ (g.g)." Thứ tự đỉnh phải tương ứng. Góc chung ghi "(góc chung)" và nêu điểm thuộc đoạn.
- Sau tỉ số thêm \rule[-1.2ex]{0pt}{3.7ex} ngay sau công thức có \dfrac (như mẫu: "$\Rightarrow \dfrac{AB}{AK} = \dfrac{AD}{AC}$\rule[-1.2ex]{0pt}{3.7ex}").
- CẤM: góc tạo bởi tiếp tuyến và dây; dấu hiệu "hai đỉnh kề cùng nhìn"; dấu $\Leftrightarrow$; "Do đó", "Mặt khác", "Như vậy", "Từ đó suy ra", "Ta thấy", "dễ thấy", "tương tự"; văn nói; xưng "em". Được dùng "nên", "Mà", "Ta có", "có", "Vậy", "hay".
- LaTeX: $\widehat{ABC}$, $\triangle ABC$, $\backsim$, $\perp$, $90^\circ$, $\dfrac{a}{b}$, $\cdot$. Mọi tên điểm, đoạn trong $…$. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi trong JSON).
- Không ghi "Lời giải" hay nhãn bài ở đầu, không bắt đầu bằng [[br]], không viết [[nguon:…]], không chữ nháp.
- Tự soát từng dòng: căn cứ đã có chưa, tên điểm đúng chưa. Nghi ngờ thì ghi "ghi_chu", không tự đổi đề.

## Việc 1: "nb" — 5 câu trắc nghiệm NB (đề, 4 phương án, đáp án, lời giải 1–3 dòng kết thúc "Vậy chọn X."). Đề bắt đầu bằng "[NB] ". GIỮ ĐÚNG nội dung, phương án và đáp án Claude cho, chỉ chuốt câu chữ cho gọn, rõ.
N6. Cho $MN$ là một đường kính của đường tròn $(O; R)$. Tích $MO \cdot MN$ bằng: A. $R^2$  B. $2R^2$  C. $4R^2$  D. $\dfrac{R^2}{2}$. Đáp án B ($MO = R$ là bán kính, $MN = 2R$ là đường kính).
N7. Để chứng minh $MA \cdot MB = MC \cdot MD$, ta chứng minh cặp tam giác nào sau đây đồng dạng (viết đúng thứ tự đỉnh)? A. $\triangle MAC \backsim \triangle MBD$  B. $\triangle MAD \backsim \triangle MBC$  C. $\triangle MAC \backsim \triangle MDB$  D. $\triangle MAB \backsim \triangle MCD$. Đáp án C (từ $\triangle MAC \backsim \triangle MDB \Rightarrow \dfrac{MA}{MD} = \dfrac{MC}{MB} \Rightarrow MA \cdot MB = MC \cdot MD$).
N8. Để chứng minh $AB \cdot AC = AE \cdot AF$ bằng cách bắc cầu qua một tích trung gian, ta có thể chứng minh hai hệ thức nào sau đây? A. $AB \cdot AE = AD \cdot AK$ và $AC \cdot AF = AD \cdot AK$  B. $AB \cdot AD = AC \cdot AK$ và $AE \cdot AK = AF \cdot AD$  C. $AB \cdot AC = AD \cdot AK$ và $AE \cdot AD = AF \cdot AK$  D. $AB \cdot AC = AD \cdot AK$ và $AE \cdot AF = AD \cdot AK$. Đáp án D (hai tích cùng bằng tích trung gian $AD \cdot AK$).
N9. Từ tỉ lệ thức $\dfrac{AH}{AD} = \dfrac{AK}{AC}$ suy ra hệ thức nào sau đây? A. $AH \cdot AD = AK \cdot AC$  B. $AH \cdot AC = AK \cdot AD$  C. $AH \cdot AK = AD \cdot AC$  D. $AH + AC = AK + AD$. Đáp án B (nhân chéo).
N10. Cho $AB$ là đường kính của đường tròn $(O)$, điểm $M$ thuộc $(O)$ ($M$ khác $A$, $B$) và $N$ là một điểm trên tia đối của tia $MA$ (Hình 8). Số đo $\widehat{NMB}$ bằng: A. $45^\circ$  B. $60^\circ$  C. $90^\circ$  D. $180^\circ$. Đáp án C ($\widehat{AMB} = 90^\circ$ góc nội tiếp chắn nửa đường tròn; $\widehat{NMB}$ kề bù với $\widehat{AMB}$).

## Việc 2: "bai" — lời giải bài tự luận (dòng đầu "Vẽ hình đúng.").
B-QO. Đề: Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$, đường kính $AD$ (điểm $B$ thuộc cung nhỏ $AC$). Gọi $H$ là giao điểm của $AC$ và $BD$; kẻ $HK$ vuông góc với $AD$ tại $K$. Chứng minh $AH \cdot AC = AK \cdot AD$.
Mạch: Xét $(O)$ đường kính $AD$: $\widehat{ACD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) → $HK \perp AD$ tại $K$ nên $\widehat{AKH} = 90^\circ$ → Xét $\triangle AKH$ và $\triangle ACD$: $\widehat{AKH} = \widehat{ACD} = 90^\circ$, $\widehat{HAK} = \widehat{DAC}$ (góc chung, vì $H \in AC$, $K \in AD$) → $\triangle AKH \backsim \triangle ACD$ (g.g) → $\dfrac{AK}{AC} = \dfrac{AH}{AD}$ → $AH \cdot AC = AK \cdot AD$ → Vậy.
B-CUM. Đề: Cho đường tròn $(O)$ và dây cung $AB$ khác đường kính. Trên tia đối của tia $AB$ lấy điểm $C$. Từ điểm chính giữa $P$ của cung lớn $AB$ kẻ đường kính $PQ$ của đường tròn $(O)$ cắt dây $AB$ tại $D$. Tia $CP$ cắt đường tròn $(O)$ tại điểm $I$ (điểm $I$ khác điểm $P$). Các dây $AB$ và $QI$ cắt nhau tại $K$. Chứng minh rằng $CI \cdot CP = CK \cdot CD$.
Mạch: $P$ là điểm chính giữa cung lớn $AB$ nên $PA = PB$ (hai cung bằng nhau căng hai dây bằng nhau) → $OA = OB$ (bán kính) → $PO$ là đường trung trực của $AB$, nên $PQ \perp AB$ tại $D$, $\widehat{CDP} = 90^\circ$ ($C$ thuộc đường thẳng $AB$) → Xét $(O)$ đường kính $PQ$: $\widehat{PIQ} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) → $I$ nằm giữa $C$ và $P$ nên $\widehat{CIQ} = 180^\circ - \widehat{PIQ} = 90^\circ$ (hai góc kề bù), hay $\widehat{CIK} = 90^\circ$ (vì $K \in IQ$) → Xét $\triangle CIK$ và $\triangle CDP$: $\widehat{CIK} = \widehat{CDP} = 90^\circ$; $\widehat{ICK} = \widehat{DCP}$ (góc chung, vì $I \in CP$, $K, D$ thuộc tia $CA$) → $\triangle CIK \backsim \triangle CDP$ (g.g) → $\dfrac{CI}{CD} = \dfrac{CK}{CP}$ → $CI \cdot CP = CK \cdot CD$ → Vậy.

## Việc 3: "vi_du" — lời giải ví dụ mẫu (GV chữa trên bảng, bản GV in đủ). Khoét 8–12 ô [[fill:đáp án]] ở chỗ phải suy ra hoặc từ khoá (90^\circ, góc nội tiếp chắn nửa đường tròn, hai góc nội tiếp, tên cung, tên tam giác, g.g, tích). Ô trong công thức đặt TRONG $…$: "$\widehat{ACK} = [[fill:90^\circ]]$"; ô chữ đặt NGOÀI $…$: "([[fill:góc nội tiếp chắn nửa đường tròn]])". Trong ô KHÔNG có dấu $, "]" hay "|". Dòng "Vậy …" viết đủ, không khoét. Không viết phần phân tích, chỉ "solution".
VD1 (mức TH). Đề: Cho $\triangle ABC$ nhọn nội tiếp đường tròn $(O; R)$. Hai đường cao $AD$, $BE$ của $\triangle ABC$ cắt nhau tại $H$. Kẻ đường kính $AK$ của $(O)$. Chứng minh $\triangle ADB \backsim \triangle ACK$ và $AB \cdot AC = 2AD \cdot R$.
Mạch: $\widehat{ACK} = 90^\circ$ (chắn nửa đường tròn, đường kính $AK$) → $AD \perp BC$ nên $\widehat{ADB} = 90^\circ$ → Xét $(O)$: $\widehat{ABC} = \widehat{AKC}$ (cùng chắn cung $AC$), hay $\widehat{ABD} = \widehat{AKC}$ ($D \in BC$) → $\triangle ADB \backsim \triangle ACK$ (g.g) → $\dfrac{AB}{AK} = \dfrac{AD}{AC}$ → $AB \cdot AC = AK \cdot AD$ → $AK = 2R$ (đường kính của $(O; R)$) nên $AB \cdot AC = 2AD \cdot R$ → Vậy.
VD2 (mức VD, cách nghĩ "bắc cầu hai tích"). Đề: Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Vẽ các đường cao $AD$, $BE$, $CF$ của $\triangle ABC$ ($D \in BC$, $E \in AC$, $F \in AB$), $H$ là trực tâm của $\triangle ABC$. Gọi $AQ$ là đường kính của đường tròn $(O)$. Chứng minh $\widehat{BAD} = \widehat{QAC}$ và $AE \cdot AQ = AB \cdot AH$.
Mạch: Xét $(O)$ đường kính $AQ$: $\widehat{ACQ} = 90^\circ$ → $AD \perp BC$ nên $\widehat{ADB} = 90^\circ$ → Xét $(O)$: $\widehat{ABC} = \widehat{AQC}$ (cùng chắn cung $AC$), hay $\widehat{ABD} = \widehat{AQC}$ ($D \in BC$) → $\triangle ADB \backsim \triangle ACQ$ (g.g) → $\widehat{BAD} = \widehat{QAC}$ (hai góc tương ứng) → $\dfrac{AB}{AQ} = \dfrac{AD}{AC}$ → $AB \cdot AC = AD \cdot AQ$ (1) → $BE \perp AC$ nên $\widehat{AEH} = 90^\circ$ → Xét $\triangle AEH$ và $\triangle ADC$: $\widehat{AEH} = \widehat{ADC} = 90^\circ$, $\widehat{EAH} = \widehat{DAC}$ (góc chung, vì $E \in AC$, $H \in AD$) → $\triangle AEH \backsim \triangle ADC$ (g.g) → $\dfrac{AE}{AD} = \dfrac{AH}{AC}$ → $AE \cdot AC = AD \cdot AH$ (2) → Chia vế theo vế (1) cho (2): $\dfrac{AB}{AE} = \dfrac{AQ}{AH}$ → $AE \cdot AQ = AB \cdot AH$ → Vậy $\widehat{BAD} = \widehat{QAC}$ và $AE \cdot AQ = AB \cdot AH$.

## Đầu ra JSON
{"nb":[{"ma":"N6","statement":"[NB] …","options":["…","…","…","…"],"answer":"B","solution":"…"}, … N6–N10],
 "bai":[{"ma":"B-QO","solution":"…"},{"ma":"B-CUM","solution":"…"}],
 "vi_du":[{"ma":"VD1","solution":"…"},{"ma":"VD2","solution":"…"}],
 "ghi_chu":"nghi ngờ nếu có, không thì rỗng"}
'''
S = {"type": "string"}


def ds(props):
    return {"type": "object", "required": list(props), "properties": props}


SCH = ds({
    "nb": {"type": "array", "items": ds({"ma": S, "statement": S, "options": {"type": "array", "items": S}, "answer": S, "solution": S})},
    "bai": {"type": "array", "items": ds({"ma": S, "solution": S})},
    "vi_du": {"type": "array", "items": ds({"ma": S, "solution": S})},
    "ghi_chu": S,
})

if __name__ == "__main__":
    p = REPO / f"scripts/gemini/schema/{ID}.json"
    p.write_text(json.dumps(SCH, ensure_ascii=False, indent=1))
    viec = {"id": ID, "model": "gemini-4-hydrogen-medium", "prompt": PROMPT, "files": [],
            "schema": str(p.relative_to(REPO)), "timeout": "900s"}
    (REPO / "storage/gemini/hang-doi" / f"{ID}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", ID, len(PROMPT))
