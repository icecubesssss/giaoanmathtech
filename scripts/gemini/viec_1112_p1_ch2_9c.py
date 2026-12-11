#!/usr/bin/env python3
"""Giao Gemini viết CHỮ phiếu 1 ch.II Đại số 9C (PT tích, PT chứa ẩn ở mẫu, lập PT) — 11/12/2026.

Claude chốt khung (đề nguyên văn, mức, thứ tự, đáp số đã kiểm SymPy) ở scripts/dung_phieu_1_ch2_9c.py.
Ba việc chạy song song:
  p1ch2-1112-a : thẻ lý thuyết, mở màn, nhắc lại, đích, ghi chú GV, sơ đồ tư duy, 4 ví dụ điền khuyết
  p1ch2-1112-b : lời giải Bài 1–30 (trên lớp)
  p1ch2-1112-c : lời giải Bài 31–56 (BTVN)

  .venv/bin/python scripts/gemini/viec_1112_p1_ch2_9c.py
  python3 scripts/gemini/tho.py --tien-to p1ch2-1112- --song-song 3
  .venv/bin/python scripts/dung_phieu_1_ch2_9c.py --ghi

Việc sửa: --sua "Bài 5.,Bài 7." "yêu cầu sửa" ⇒ p1ch2-1112-suaN (lời giải mới đè bản cũ khi --ghi).
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_phieu_1_ch2_9c import BAI, VIDU  # noqa: E402

SCHEMA_DIR = REPO / "scripts/gemini/schema"
MODEL = "gemini-4-hydrogen-medium"

CHUNG = r'''Bạn viết CHỮ cho một phiếu Đại số lớp 9 (lớp HỌC SINH YẾU, tầng C), chương II, phiếu 1 "Phương trình quy về phương trình bậc nhất một ẩn": phương trình tích, đưa về phương trình tích (đặt nhân tử chung, hằng đẳng thức, đổi dấu), phương trình chứa ẩn ở mẫu, giải bài toán bằng cách lập phương trình. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (bắt buộc — HS chép lời giải mẫu đi thi)
- Nhịp bài thi: căn cứ ngắn trước, kết quả sau; MỖI phép biến đổi MỘT dòng, các dòng nối bằng [[br]]; dòng cuối "Vậy …".
- TUYỆT ĐỐI không dùng dấu $\Leftrightarrow$ hay chữ "tương đương" (SGK mới không dùng phương trình tương đương); không dùng ";" để nối hai bước. Xuống dòng là đủ.
- Không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", "Suy ra", "suy ra", "Ta thấy ngay". Được dùng "nên", "Ta có", "Thay … vào …, ta được", "Chuyển vế, ta được", "Khử mẫu, ta được", "Ta giải hai phương trình sau".
- Phương trình tích: viết "$(x-10)(3x+4)=0$" rồi "Ta giải hai phương trình sau:" rồi từng dòng "$x-10=0$ nên $x=10$." … Kết luận: "Vậy phương trình có hai nghiệm $x=10$; $x=-\dfrac{4}{3}$." (ba nghiệm thì "có ba nghiệm …").
- Đưa về phương trình tích: chuyển mọi hạng tử sang vế trái (một dòng) → đặt nhân tử chung / hằng đẳng thức / đổi dấu (nêu tên ngắn, một dòng) → phương trình tích → giải từng nhân tử. Không chia hai vế cho biểu thức chứa ẩn.
- Phương trình chứa ẩn ở mẫu: dòng đầu "Điều kiện xác định: $x\ne 3$ và $x\ne 0$." → "Quy đồng mẫu hai vế, ta được $\dfrac{…}{x(x-3)}=\dfrac{…}{x(x-3)}$" → "Khử mẫu, ta được …" → giải từng dòng → đối chiếu: "$x=-\dfrac{3}{2}$ thoả mãn điều kiện xác định." hoặc "$x=2$ không thoả mãn điều kiện xác định." → "Vậy phương trình có nghiệm …" hoặc "Vậy phương trình vô nghiệm." Mẫu có dạng $2-x$ thì đổi dấu: $\dfrac{x-8}{2-x}=\dfrac{8-x}{x-2}$ (đổi dấu cả tử). Mẫu $x^2-9$ thì ghi $x^2-9=(x-3)(x+3)$ trước khi tìm điều kiện.
- Giải bài toán bằng cách lập phương trình: "Gọi … là $x$ (đơn vị, điều kiện)." → biểu diễn các đại lượng theo $x$ (mỗi đại lượng một dòng, có đơn vị) → "Theo đề bài, ta có phương trình: …" → giải từng dòng → "$x=…$ (thoả mãn điều kiện)." → "Vậy …" trả lời đúng câu hỏi, có đơn vị.
- LaTeX: phân số $\dfrac{a}{b}$, số thập phân $0{,}5$, căn $\sqrt{3}$. Escape \% \& \#. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi).
- Đáp số trong khung ĐÃ được kiểm bằng máy, GIỮ ĐÚNG. Tự tính lại từng bước; nếu thấy khung sai thì ghi vào "ghi_chu", không tự đổi.
- Không ghi chữ "Lời giải" ở đầu, không bắt đầu bằng [[br]], không viết [[nguon:…]], không để dòng nháp (kiểu "viết lại:", "kiểm tra lại").
'''

BAI_YC = r'''
## Việc: viết "solution" (lời giải in ở Sổ tay giáo viên) cho từng bài dưới đây
- Bài trắc nghiệm (có phương án A, B, C, D): 1–3 dòng giải thích ngắn (giải nhanh hoặc thay số kiểm tra), dòng cuối "Vậy chọn X."
- Bài nhận biết có nhiều ý a), b)…: mỗi ý một đoạn bắt đầu bằng "a) ", "b) " ở đầu dòng; mỗi ý 1–3 dòng, có kết luận ngắn ("Vậy phương trình có nghiệm $x=6$.", "Vậy $9x^2-16=(3x-4)(3x+4)$.", "Vậy điều kiện xác định là $x\ne -7$ và $x\ne 5$.").
- Bài phân tích đa thức thành nhân tử: một dòng nêu cách (đặt nhân tử chung … / dùng hằng đẳng thức $A^2-B^2=(A-B)(A+B)$ …) rồi dòng biến đổi, dòng "Vậy …".
- Bài thông hiểu, vận dụng: lời giải đầy đủ như bài thi (xem văn phong).
- Theo dòng "Yêu cầu" riêng của từng bài nếu có.

## Các bài
{DS}

## Đầu ra JSON
{"bai":[{"label":"Bài N.","solution":"…"}, … đủ mọi bài ở trên, đúng nhãn], "ghi_chu":"nghi ngờ nếu có, không thì rỗng"}
'''

A_YC = r'''
## Việc 1: "the" — đúng 5 thẻ lý thuyết (chặng "Kiến thức cần nhớ"), theo thứ tự, mỗi thẻ ≤ 6 dòng in, các dòng nối bằng [[br]], gạch đầu dòng dùng "$\bullet$\; ". Bám SGK Toán 9 (Bài 4 KNTT, Bài 1 CTST, §1 Cánh Diều), gọn như tài liệu ôn thi. Không dùng ⇔.
1. title "1. Phương trình tích": dạng $(ax+b)(cx+d)=0$ ($a\ne0$, $c\ne0$); muốn giải thì giải hai phương trình $ax+b=0$ và $cx+d=0$, lấy tất cả các nghiệm; ý chính: tích bằng $0$ khi có một nhân tử bằng $0$.
2. title "DẠNG 1. Đưa về phương trình tích": "\nhanly{Phương pháp giải.}" rồi các bước: chuyển mọi hạng tử sang vế trái để vế phải bằng $0$; phân tích vế trái thành nhân tử (đặt nhân tử chung, đổi dấu $A(3-x)=-A(x-3)$, hằng đẳng thức $A^2-B^2=(A-B)(A+B)$); giải phương trình tích rồi kết luận. Lưu ý: không chia hai vế cho biểu thức chứa ẩn (mất nghiệm).
3. title "2. Điều kiện xác định của phương trình": điều kiện xác định (ĐKXĐ) là điều kiện để tất cả các mẫu trong phương trình khác $0$; ví dụ $\dfrac{1}{x-2}+3=\dfrac{x}{x+1}$ có ĐKXĐ $x\ne2$ và $x\ne-1$; giá trị không thoả mãn ĐKXĐ không thể là nghiệm.
4. title "DẠNG 2. Giải phương trình chứa ẩn ở mẫu": "\nhanly{Phương pháp giải.}": Bước 1 tìm ĐKXĐ; Bước 2 quy đồng mẫu hai vế rồi khử mẫu; Bước 3 giải phương trình vừa nhận được; Bước 4 đối chiếu ĐKXĐ, loại giá trị không thoả mãn, kết luận.
5. title "DẠNG 3. Giải bài toán bằng cách lập phương trình": "\nhanly{Phương pháp giải.}": Bước 1 chọn ẩn, đặt đơn vị và điều kiện; biểu diễn các đại lượng chưa biết theo ẩn; lập phương trình. Bước 2 giải phương trình. Bước 3 đối chiếu điều kiện rồi trả lời. Một dòng công thức hay dùng: quãng đường $=$ vận tốc $\times$ thời gian, thời gian $=\dfrac{\text{quãng đường}}{\text{vận tốc}}$; thời gian làm $=\dfrac{\text{số sản phẩm}}{\text{năng suất}}$.

## Việc 2: "mo_man" — hộp MỞ MÀN THỰC TẾ (3–5 phút), lấy phần Khởi động SGK Toán 9 Chân trời sáng tạo tập một Bài 1, GIỮ NGUYÊN câu: "Độ cao $h$ (mét) của một quả bóng gôn sau khi được đánh $t$ giây được cho bởi công thức $h=t(20-5t)$. Có thể tính được thời gian bay của quả bóng từ khi được đánh đến khi chạm đất không?" Sau đó 2 câu hỏi gợi mở ngắn, mỗi câu một dòng (CHƯA nêu tên "phương trình tích"): khi quả bóng chạm đất thì độ cao $h$ bằng bao nhiêu? tích $t(20-5t)$ bằng $0$ khi nào? (Đáp số để GV biết: $t=0$ lúc đánh, $t=4$ giây lúc chạm đất — KHÔNG ghi đáp số vào mo_man.)

## Việc 3: "nhac_lai" — hộp "Nhắc lại kiến thức đã học", 4 gạch đầu dòng "$\bullet$\; ", mỗi dòng một kiến thức lớp 8 dùng trong phiếu: giải phương trình bậc nhất một ẩn $ax+b=0$ ($a\ne0$) có nghiệm $x=-\dfrac{b}{a}$; phân tích đa thức thành nhân tử bằng đặt nhân tử chung và hằng đẳng thức $A^2-B^2=(A-B)(A+B)$, $(A\pm B)^2=A^2\pm2AB+B^2$; điều kiện xác định của phân thức $\dfrac{A}{B}$ là $B\ne0$; tìm mẫu thức chung: phân tích các mẫu thành nhân tử rồi lấy tích các nhân tử (ví dụ $2x+6=2(x+3)$, $x^2-9=(x-3)(x+3)$ có MTC $2(x-3)(x+3)$). Ghi "(Toán 8)" cuối mỗi dòng.

## Việc 4: "dich" — một câu: "\textbf{Đích của buổi học:} Bài 30 — giải bài toán bằng cách lập phương trình (chuyển động, ẩn ở mẫu), dạng bài có trong đề tuyển sinh vào 10 Hà Nội."

## Việc 5: "gv" — ghi chú GV, mỗi chặng 2–3 câu, có số phút, KHÔNG văn nói:
- "review" (≈5 phút: mở màn quả bóng gôn, HS tự nêu $h=0$ và hỏi khi nào tích bằng 0, chưa giải; nhắc nhanh 4 kiến thức lớp 8).
- "concept" (≈15 phút: thẻ 1, 3 là khái niệm; thẻ Dạng 1–3 là phương pháp; nhấn mạnh không chia hai vế cho biểu thức chứa ẩn, luôn viết ĐKXĐ trước và đối chiếu sau, không dùng dấu tương đương).
- "practice1" (≈45 phút: Bài 1–20 nhận biết, HS làm nhanh, chữa nhanh; Bài 3, 4 ôn giải phương trình bậc nhất; Bài 7–13 ôn phân tích nhân tử để dùng ở Bài 21–24; Bài 14–18 ôn ĐKXĐ, MTC để dùng ở Bài 25–28).
- "practice2" (≈72 phút HS tự làm + ≈24 phút ví dụ: GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm, không gợi ý: Ví dụ 1 cho Bài 21–24, Ví dụ 2 cho Bài 25–28, Ví dụ 3 và Ví dụ 4 cho Bài 29–30; Bài 27, 28 có giá trị bị loại; Bài 30 làm cá nhân rồi gọi lên bảng).
- "reflection" (sơ đồ tư duy 3 phút; BTVN Bài 31–56 in phiếu riêng, khoảng 91 phút; buổi sau chữa Bài 52, 54, 56 trước).

## Việc 6: "so_do" — sơ đồ tư duy điền khuyết: "root" = "Phương trình quy về phương trình bậc nhất một ẩn"; "branches" = đúng 4 nhánh: "Phương trình tích", "Đưa về phương trình tích", "Phương trình chứa ẩn ở mẫu", "Lập phương trình"; mỗi nhánh "children" 2 chuỗi ngắn (≤ 40 ký tự), mỗi chuỗi có đúng một ô [[blank:2.4cm]] cho HS điền (ví dụ "Tích bằng 0 khi một nhân tử [[blank:2.4cm]]", "Chuyển vế để vế phải bằng [[blank:2.4cm]]", "Bước 1: tìm [[blank:2.4cm]]", "Giải xong phải đối chiếu [[blank:2.4cm]]", "Chọn ẩn và đặt [[blank:2.4cm]]"). "dap_an" = một dòng "Đáp án sơ đồ tư duy: … · … · …" liệt kê đáp án 8 ô theo thứ tự.

## Việc 7: "vi_du" — LỜI GIẢI MẪU ĐIỀN KHUYẾT cho 4 ví dụ dưới đây (đề đã có, KHÔNG viết lại đề).
- "solution" chỉ in KHUNG câu ("Chuyển vế, ta được", "Ta giải hai phương trình sau:", "Điều kiện xác định:", "Khử mẫu, ta được", "Gọi … là $x$", "Theo đề bài, ta có phương trình:", "nên", "Vậy …"), KHOÉT bằng [[fill:đáp án]]: nhân tử chung, phương trình tích thu được, nghiệm từng nhân tử, ĐKXĐ, MTC, phương trình sau khi khử mẫu, giá trị trung gian, biểu thức biểu diễn đại lượng theo ẩn, phương trình lập được, chữ "thoả mãn"/"không thoả mãn", và TOÀN BỘ giá trị trong câu "Vậy …".
- Mỗi dòng có ≥ 1 ô, tổng mỗi ví dụ 10–16 ô; dòng có ≥ 3 ô thì tách hai dòng. Ô trong công thức đặt TRONG $…$: "$x=[[fill:10]]$", "$[[fill:6(x+2)]]=7x$"; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án ô không chứa "]" hay "|".
- Ví dụ có ý a), b): mỗi ý một đoạn, bắt đầu "a) ", "b) " ở đầu dòng.
- Ví dụ 2b: giải ra $x=2$, đối chiếu thấy không thoả mãn ĐKXĐ ⇒ "Vậy phương trình vô nghiệm." (khoét chữ "không thoả mãn" và "vô nghiệm").
- Văn phong, nhịp từng dòng như mục "Văn phong lời giải".

{VD}

## Đầu ra JSON
{"the":[{"title":"…","text":"…"}×5], "mo_man":"…", "nhac_lai":"…", "dich":"…",
 "gv":{"review":"…","concept":"…","practice1":"…","practice2":"…","reflection":"…"},
 "so_do":{"root":"…","branches":[{"label":"…","children":["…","…"]}×4],"dap_an":"…"},
 "vi_du":[{"label":"Ví dụ 1","solution":"…"}, … Ví dụ 1–4], "ghi_chu":"số ô từng ví dụ; nghi ngờ nếu có"}
'''


def mo_ta(k):
    s = f"### {k['nhan']} — mức {k['muc']}" + (", trắc nghiệm" if k["kieu"] == "tn" else "") + "\n"
    s += f"Đề: {k['de']}\n"
    if k["options"]:
        s += "Phương án: " + " | ".join(f"{c}. {o}" for c, o in zip("ABCD", k["options"])) + "\n"
    s += f"Đáp số đúng (đã kiểm): {k['dap']}\n"
    if k["yc"]:
        s += f"Yêu cầu / gợi ý cho người viết lời giải: {k['yc']}\n"
    return s


def schema_bai():
    return {"type": "object", "required": ["bai", "ghi_chu"], "properties": {
        "bai": {"type": "array", "items": {"type": "object", "required": ["label", "solution"],
                                            "properties": {"label": {"type": "string"}, "solution": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}


def schema_vd():
    return {"type": "object", "required": ["vi_du", "ghi_chu"], "properties": {
        "vi_du": {"type": "array", "items": {"type": "object", "required": ["label", "solution"],
                                              "properties": {"label": {"type": "string"}, "solution": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}


def schema_a():
    s = {"type": "string"}
    return {"type": "object",
            "required": ["the", "mo_man", "nhac_lai", "dich", "gv", "so_do", "vi_du", "ghi_chu"],
            "properties": {
                "the": {"type": "array", "items": {"type": "object", "required": ["title", "text"],
                                                    "properties": {"title": s, "text": s}}},
                "mo_man": s, "nhac_lai": s, "dich": s,
                "gv": {"type": "object", "required": ["review", "concept", "practice1", "practice2", "reflection"],
                       "properties": {k: s for k in ("review", "concept", "practice1", "practice2", "reflection")}},
                "so_do": {"type": "object", "required": ["root", "branches", "dap_an"], "properties": {
                    "root": s, "dap_an": s,
                    "branches": {"type": "array", "items": {"type": "object", "required": ["label", "children"],
                                                             "properties": {"label": s,
                                                                            "children": {"type": "array", "items": s}}}}}},
                "vi_du": {"type": "array", "items": {"type": "object", "required": ["label", "solution"],
                                                      "properties": {"label": s, "solution": s}}},
                "ghi_chu": s}}


def ghi(id_, prompt, schema):
    sf = SCHEMA_DIR / f"{id_}.json"
    sf.write_text(json.dumps(schema, ensure_ascii=False, indent=1), encoding="utf-8")
    viec = {"id": id_, "model": MODEL, "files": [], "timeout": "1500s",
            "schema": str(sf.relative_to(REPO)), "prompt": prompt}
    (REPO / "storage/gemini/hang-doi" / f"{id_}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1),
                                                                  encoding="utf-8")
    print("Đã ghi việc", id_, len(prompt), "ký tự")


def mo_ta_vd(v):
    return f"### {v['nhan']} — mức {v['muc']}\nĐề: {v['de']}\nĐáp số đúng (đã kiểm): {v['dap']}\n"


def main():
    if "--sua" in sys.argv:   # --sua <id> "Bài 5.,Bài 7." "yêu cầu sửa"
        i = sys.argv.index("--sua")
        id_, nhan, yc = sys.argv[i + 1], sys.argv[i + 2].split(","), sys.argv[i + 3]
        ks = [k for k in BAI if k["nhan"] in nhan]
        vs = [v for v in VIDU if v["nhan"] in nhan]
        if vs:
            p = CHUNG + "\n## SỬA (Claude soát): " + yc + "\n" + A_YC.split("## Việc 7")[1].split("## Đầu ra")[0] \
                .replace("{VD}", "\n".join(mo_ta_vd(v) for v in vs)) \
                + '\n## Đầu ra JSON\n{"vi_du":[{"label":"Ví dụ N","solution":"…"}], "ghi_chu":"…"}\n'
            ghi(id_, p, schema_vd())
        else:
            ghi(id_, CHUNG + "\n## SỬA (Claude soát): " + yc + "\n"
                + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in ks)), schema_bai())
        return
    vd = "\n".join(mo_ta_vd(v) for v in VIDU)
    ghi("p1ch2-1112-a", CHUNG + A_YC.replace("{VD}", vd), schema_a())
    lop = [k for k in BAI if k["tier"] == "onclass"]
    btvn = [k for k in BAI if k["tier"] == "btvn"]
    ghi("p1ch2-1112-b", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in lop)), schema_bai())
    ghi("p1ch2-1112-c", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in btvn)), schema_bai())


if __name__ == "__main__":
    main()
