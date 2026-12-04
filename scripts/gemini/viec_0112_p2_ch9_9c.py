#!/usr/bin/env python3
"""Giao Gemini dựng chữ phiếu 2 ch.IX 9C (Tứ giác nội tiếp) theo luật 30/11 (01/12/2026).

Hai việc:
  dung-0112-p2-ch9-9c-nb : câu NB lẻ → trắc nghiệm 4 phương án (Claude chốt đáp án đúng).
  dung-0112-p2-ch9-9c-lg : lời giải Bài 9, 10, 11 (TH/VD chỉ đề) + khoét lại lời giải 3 ví dụ (12–20 ô).
Nội dung gốc: phiếu D/phiếu 4 cũ (thùng rác 01/12, đã soát toán) + storage/gemini/ch9-9c-0112/nb-cau.json.

  .venv/bin/python scripts/gemini/viec_0112_p2_ch9_9c.py
  python3 scripts/gemini/tho.py --mot dung-0112-p2-ch9-9c-nb ; --mot dung-0112-p2-ch9-9c-lg
scripts/dung_phieu_2_ch9_9c.py đọc lại storage/gemini/xong/<id>.json.
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CU = REPO / "storage/thung-rac/2026-12-01-chuong-09-9c/seed-truoc-dung-lai-luat-30-11/phieu-4-tu-giac-noi-tiep.json"
NB = REPO / "storage/gemini/ch9-9c-0112/nb-cau.json"
M = "{\\sffamily\\bfseries\\color{brand}Lời giải}"

CHUNG = r'''Quy ước chung: KHÔNG chạy lệnh, KHÔNG mở file. LaTeX: $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\parallel$, $\perp$. JSON hợp lệ (gạch chéo ngược nhân đôi trong chuỗi JSON). Các dòng nối bằng [[br]]. KHÔNG dùng dấu ⇔. Không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", không ";" nối bước. Dùng "$\Rightarrow$" hoặc "nên". Mỗi bước suy luận có căn cứ NGẮN trong ngoặc. "Vậy …" một lần ở cuối.'''

# ---------------- Việc NB ----------------
NB_DAP_AN = {
    "Bài 2.": ("[NB] Cho $ABCD$ là tứ giác nội tiếp (Hình 3), biết $\\widehat{A} = 60^\\circ$, $\\widehat{B} = 80^\\circ$. "
               "Số đo hai góc còn lại của tứ giác là [[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.18a]]",
               "$\\widehat{C} = 120^\\circ$, $\\widehat{D} = 100^\\circ$ (tổng hai góc đối bằng $180^\\circ$)"),
    "Bài 12.": ("[NB] Cho hình bình hành $ABCD$ nội tiếp đường tròn $(O)$. Số đo góc $\\widehat{A}$ là "
                "[[nguon:SGK Toán 9 tập hai, Bài 29, Bài tập 9.20]]",
                "$90^\\circ$ (hình bình hành có $\\widehat A=\\widehat C$, tứ giác nội tiếp có $\\widehat A+\\widehat C=180^\\circ$)"),
}


def nb_viec():
    nb = next(p for p in json.loads(NB.read_text(encoding="utf-8"))["phieu"] if p["code"] == "2")
    tl, bt = nb["tren_lop"], nb["btvn"]
    cau = dict(NB_DAP_AN)
    for lab, x in (("Bài 3.", tl[0]), ("Bài 4.", tl[1]), ("Bài 5.", tl[2]), ("Bài 7.", tl[4]), ("Bài 8.", tl[5]),
                   ("Bài 13.", bt[0]), ("Bài 14.", bt[1])):
        cau[lab] = ("[NB] " + x["cau"], x["dap_an"] + f" (kiến thức: {x['kien_thuc']})")
    khoi = "\n".join(f"### {k}\nCâu hiện tại: {v[0]}\nĐáp án đúng (bắt buộc giữ): {v[1]}\n" for k, v in cau.items())
    return r'''Bạn viết câu Nhận biết TRẮC NGHIỆM cho phiếu Hình học lớp 9 (lớp học sinh yếu, SGK Kết nối tri thức, Bài 29 tứ giác nội tiếp). Câu NB = nhắc lại kiến thức tổng quát, HS làm nhanh.

## Yêu cầu mỗi câu
- "statement": giữ thẻ "[NB] " ở đầu, giữ nguyên thẻ [[nguon:…]] và chữ "(Hình 3)" nếu có. Viết lại thành câu hỏi trắc nghiệm ngắn, rõ, tự đủ, KẾT THÚC bằng câu hỏi hoặc vế cần chọn. KHÔNG ghi A, B, C, D hay phương án vào statement. Câu "Điền vào chỗ trống" đổi thành câu hỏi chọn (không còn dấu "…").
- "options": đúng 4 chuỗi ngắn (không ghi "A." ở đầu). ĐÚNG MỘT phương án đúng; 3 nhiễu là lỗi HS yếu hay mắc (nhầm $90^\circ$ với $180^\circ$, nhầm cặp góc kề với cặp góc đối, nhầm tâm là trung điểm cạnh góc vuông, nhầm trọng tâm/trực tâm, quên trừ…). Không trùng nhau, không hai phương án cùng đúng. Phương án đúng ở vị trí khác nhau giữa các câu (không dồn một chữ).
- "answer": chữ cái phương án đúng.
- "solution": 1–3 dòng, căn cứ trước, kết quả sau, dòng cuối "Vậy chọn X." (X = answer).
- Câu Bài 4 phải khác Bài 3: Bài 3 hỏi TỔNG số đo hai góc đối bằng bao nhiêu; Bài 4 hỏi CẶP GÓC nào có tổng $180^\circ$ (phương án là các đẳng thức, không có phương án nào chỉ khác Bài 3 ở con số).
- Bài 14 gộp hai ý thành một câu chọn: phương án dạng "Trực tâm; $AH \perp BC$".
''' + CHUNG + "\n\n## Các câu\n" + khoi + '''
## Đầu ra JSON
{"sua": [{"label": "Bài 2.", "statement": "...", "options": ["...","...","...","..."], "answer": "B", "solution": "..."}, ... đủ 9 câu], "ghi_chu": "tự kiểm: mỗi câu đúng một phương án đúng"}'''


# ---------------- Việc lời giải ----------------
DE = {
    "Bài 9.": "Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Các đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$. "
              "Chứng minh tứ giác $BFEC$ nội tiếp.",
    "Bài 10.": "Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$. Kẻ đường cao $AH$ của $\\triangle ABC$ và đường kính "
               "$AK$ của $(O)$. Gọi $M$ là hình chiếu của $C$ trên $AK$. Biết tứ giác $AHMC$ nội tiếp. Chứng minh $HM \\parallel BK$.",
    "Bài 11.": "Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$) nội tiếp đường tròn $(O; R)$. Các đường cao $AD$, $BE$, $CF$ của "
               "$\\triangle ABC$ cắt nhau tại $H$. Biết tứ giác $BFEC$ nội tiếp. Chứng minh $EH$ là tia phân giác của góc $\\widehat{DEF}$.",
}


def lg_viec():
    cu = json.loads(CU.read_text(encoding="utf-8"))
    bai = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
    vidu = {}
    for s in cu["stages"]:
        for b in s["blocks"]:
            if b.get("variant") == "example":
                n = re.search(r"Ví dụ \d+", b["text"]).group(0)
                de, lg = b["text"].split(M, 1)
                de = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", de, flags=re.S)
                de = re.search(r"\\textbf\{Ví dụ \d+\.\}(.*?)\[\[nguon", de, re.S).group(1).strip()
                vidu[n] = (de, lg.removeprefix("[[br]]"))
    s5 = bai["Bài 5."]["solution"]
    s5a, s5b = s5.split("[[br]]b) ", 1)
    khoi_bai = (
        f"### Bài 9. (TH)\nĐề: {DE['Bài 9.']}\nLời giải cũ đã soát (của đề khác cùng cấu hình, chỉ lấy phần BFEC nội tiếp): {s5a}\n\n"
        f"### Bài 10. (TH)\nĐề: {DE['Bài 10.']}\nLời giải cũ đã soát (còn nhắc 'câu a', phải viết lại liền mạch): {bai['Bài 4.']['solution']}\n\n"
        f"### Bài 11. (VD)\nĐề: {DE['Bài 11.']}\nLời giải cũ đã soát (đề cũ chưa cho AD là đường cao, nay ĐÃ cho; BFEC nội tiếp là GIẢ THIẾT, "
        f"không chứng minh lại): b) {s5b}\n")
    khoi_vd = "\n".join(f"### {n}\nĐề: {de}\nLời giải hiện tại: {lg}\n" for n, (de, lg) in vidu.items())
    return r'''Bạn viết LỜI GIẢI cho phiếu Hình học lớp 9 (lớp học sinh yếu, Bài 29 tứ giác nội tiếp). Hai phần.

## Phần 1 — lời giải đầy đủ Bài 9, 10, 11 (in ở Sổ tay GV, HS chép theo khi chữa bài)
- Nhịp đi thi: nêu cấu hình → $\Rightarrow$ → kết quả, mỗi bước một dòng, căn cứ ngắn trong ngoặc. Không lập luận tắt: tứ giác nội tiếp phải nêu hai tam giác vuông chung cạnh huyền ⇒ hai đỉnh thuộc đường tròn đường kính đó; hai góc nội tiếp bằng nhau phải nói "cùng chắn cung …" trong đường tròn nào; đổi tên góc phải nêu điểm nằm giữa / thuộc tia.
- KHÔNG có ô [[fill:…]], không có chữ "a)", "b)", "câu a", "theo câu trên". Dòng tiếp theo dòng đầu thụt bằng "\hspace*{1.4em}" giống lời giải cũ là KHÔNG cần — viết các dòng nối [[br]] bình thường.
- Chỉ dùng kiến thức: góc nội tiếp, góc nội tiếp chắn nửa đường tròn, tâm đường tròn ngoại tiếp tam giác vuông, định nghĩa tứ giác nội tiếp, tổng hai góc đối của tứ giác nội tiếp, trực tâm, góc đồng vị/so le trong, tia phân giác. KHÔNG dùng dấu hiệu "tổng hai góc đối bằng $180^\circ$ thì nội tiếp" hay góc ngoài.
- Các đáp số/quan hệ góc đã kiểm bằng toạ độ: Bài 10: $\widehat{AMH}=\widehat{ACH}=\widehat{AKB}$, $M$ nằm giữa $A$ và $K$, hai góc đồng vị. Bài 11: $\widehat{DEH}=\widehat{DCH}=\widehat{BCF}=\widehat{BEF}=\widehat{FEH}$ (tứ giác $CEHD$ nội tiếp đường tròn đường kính $HC$).

## Phần 2 — khoét lại lời giải mẫu điền khuyết của 3 ví dụ
Thầy chê: "Phần điền khuyết vẫn quá nhiều chữ in sẵn, mớm quá, cần điền nhiều hơn". Quy tắc:
- GIỮ cách giải và số dòng gần như cũ; chỉ đổi chữ in sẵn thành ô [[fill:đáp án]].
- In sẵn CHỈ khung câu ("Xét …", "Theo …", "ta có", "nên", "cùng chắn cung", "Vậy", dấu "=", tên điểm có trong đề).
- KHOÉT: căn cứ / tên định lí / lí do ([[fill:tứ giác nội tiếp]], [[fill:hai góc nội tiếp cùng chắn một cung]], [[fill:đồng vị]]…), tên góc / cung / tam giác phải chọn ($[[fill:\widehat{BCF}]]$, $[[fill:BF]]$), kết quả trung gian, kết luận "Vậy" khoét hết giá trị.
- Mỗi dòng ÍT NHẤT 2 ô. Dòng có ≥ 3 ô liền nhau thì tách thành 2 dòng. Tổng ô: Ví dụ 1 từ 9 đến 12, Ví dụ 2 từ 12 đến 16, Ví dụ 3 từ 14 đến 20.
- Giá trị đã khoét ở dòng trên thì dòng dưới cũng khoét, không in lại.
- Ô trong công thức đặt TRONG $…$: $\widehat{BCD} = [[fill:110^\circ]]$; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án không chứa "]" hay "|".
- Ví dụ 1 giữ ý: hình a có một đỉnh nằm TRONG đường tròn, hình b có một đỉnh nằm NGOÀI, hình c bốn đỉnh TRÊN đường tròn ⇒ chỉ hình c.
''' + CHUNG + "\n\n## Bài\n" + khoi_bai + "\n## Ví dụ\n" + khoi_vd + '''
## Đầu ra JSON
{"sua": [{"label": "Bài 9.", "solution": "..."}, {"label": "Bài 10.", ...}, {"label": "Bài 11.", ...}, {"label": "Ví dụ 1", "solution": "..."}, {"label": "Ví dụ 2", ...}, {"label": "Ví dụ 3", ...}], "ghi_chu": "số ô từng ví dụ; nghi ngờ nếu có"}
"solution" của ví dụ là CHỈ phần sau chữ "Lời giải" (không ghi chữ "Lời giải", không bắt đầu bằng [[br]]).'''


def main():
    hd = REPO / "storage/gemini/hang-doi"
    for id_, schema, prompt in (("dung-0112-p2-ch9-9c-nb", "scripts/gemini/schema/nb-trac-nghiem.json", nb_viec()),
                                ("dung-0112-p2-ch9-9c-lg", "scripts/gemini/schema/vi-du-loi-giai.json", lg_viec())):
        viec = {"id": id_, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s", "schema": schema, "prompt": prompt}
        (hd / f"{id_}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(prompt), "ký tự")


if __name__ == "__main__":
    main()
