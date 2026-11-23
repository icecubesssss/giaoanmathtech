#!/usr/bin/env python3
"""Việc Gemini — sửa Phiếu 1 ch.VI 9C theo góp ý checklist 23/11/2026 (3 việc: lt, lop, btvn).

Đề/thẻ/đáp số do Claude chốt ở so_do_gopy_p1_ch6_9c.py. Gemini viết: chữ "Kiến thức cần nhớ" (có ảnh SGK),
lời giải các bài mới/đổi đề, thêm dòng "Ta có a=…, b=…, c=…" vào Ví dụ 3, 4, 6.

    .venv/bin/python scripts/gemini/viec_gopy_p1_ch6_9c.py
    python3 scripts/gemini/tho.py --song-song 3     (hoặc --mot gopy-p1-ch6-9c-lt / -lop / -btvn)
    .venv/bin/python scripts/gemini/lap_gopy_p1_ch6_9c.py [--ghi]
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from so_do_gopy_p1_ch6_9c import DE_MOI, GOC, SEED  # noqa: E402
from viec_dung_p1_ch6_9c import CHUNG, MODEL  # noqa: E402

VID_LT, VID_LOP, VID_BTVN = "gopy-p1-ch6-9c-lt", "gopy-p1-ch6-9c-lop", "gopy-p1-ch6-9c-btvn"
ANH = [f"storage/gemini/tep/p1-ch6-9c/sgk9t2-tr{p}.png" for p in (10, 11, 12, 13, 14, 22, 23)]


def seed():
    return json.loads((REPO / SEED).read_text())


def bai_cu():
    out = {}
    for s in seed()["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                out[b["label"]] = b
            elif b.get("type") == "noted" and b.get("text", "").startswith(r"\textbf{Ví dụ"):
                out[b["text"][8:b["text"].index("}")]] = b
    return out


LUAT_LOI_GIAI = r'''
## Luật lời giải (thêm cho đợt sửa này)
- Bài trắc nghiệm: "solution" = "Chọn X. <lí do MỘT dòng, đúng một bước>". Không giải dài.
- Bài Đúng/Sai nhiều khẳng định: "solution" = "a) Đúng. <lí do ngắn>[[br]]b) Sai. <lí do ngắn>[[br]]…".
- Bài tự luận MỘT ý (đề mở đầu "[TH]"): lời giải KHÔNG có nhãn a), b). Dòng đầu viết liền, mọi dòng sau mở đầu
  "[[br]]\hspace*{1.4em}". Kết thúc bằng dòng "Vậy …" riêng.
- Bài nhiều ý: "a) …[[br]]\hspace*{1.4em}…[[br]]b) …". Mỗi ý trả lời ĐÚNG cái ý đó hỏi. Ý [NB] một hai dòng.
- MỌI chỗ giải phương trình bằng công thức nghiệm (kể cả có tham số) trình bày ĐỒNG NHẤT:
  "Ta có $a=…$, $b=…$, $c=…$." rồi dòng sau "$\Delta=b^2-4ac=…$" (thay số) "nên phương trình có …", rồi nghiệm, rồi "Vậy …".
  Phương trình phải biến đổi trước (khai triển, chuyển vế) thì biến đổi xong mới "Ta có $a=…$, $b=…$, $c=…$.".
- Chỉ viết "$\Delta$", KHÔNG viết chữ "biệt thức" trong lời giải.
- KHÔNG "Do đó", "Suy ra", "suy ra". Không dấu ";". Không "$\Leftrightarrow$". Không $\pm$ trong kết luận (viết hai nghiệm riêng).
- Đầu ra {"sua":[{"label","statement","solution"}],"ghi_chu"}: "statement" CHÉP NGUYÊN đề được giao (không sửa chữ nào),
  "solution" là lời giải mới. Ví dụ: "label":"Ví dụ N.", "statement" = TOÀN BỘ trường text mới của ví dụ, "solution":"".
'''


def mo_ta_bai(nhan, cu):
    d = DE_MOI[nhan]
    s = f"### {nhan} (tier={d['tier']}, dang_id={d['dang_id']})\nĐỀ (giữ nguyên): {d['statement']}\n"
    if d.get("options"):
        s += "Phương án A–D: " + " | ".join(d["options"]) + "\n"
    if d.get("dung_sai"):
        s += "Các khẳng định a), b), c), d): " + " | ".join(d["dung_sai"]) + "\n"
    s += f"Đáp án đúng (máy đã kiểm): {d['dap']}\n"
    g = GOC.get(nhan)
    if g and g in cu:
        s += f"Lời giải cũ (đề cũ có câu dẫn, chỉ để tham khảo số liệu, viết lại theo đề mới): {cu[g]['solution']}\n"
    return s


def prompt_lop():
    cu = bai_cu()
    nhan = ["Bài 3.", "Bài 8.", "Bài 9.", "Bài 10.", "Bài 11.", "Bài 12.", "Bài 13.", "Bài 14.",
            "Bài 17.", "Bài 19.", "Bài 20.", "Bài 23.", "Bài 24.", "Bài 26."]
    vd = {k: cu[k]["text"] for k in ("Ví dụ 3.", "Ví dụ 4.", "Ví dụ 6.")}
    return CHUNG + LUAT_LOI_GIAI + r'''
## Việc: lời giải 14 bài trên lớp (đề đã chốt) + sửa 3 ví dụ
Đây là phiếu ĐÃ CÓ, giáo viên duyệt sửa: bớt câu hỏi dẫn, thêm câu nhận biết đứng riêng.
A. Viết "solution" cho 14 bài dưới đây theo đề mới (đề giữ nguyên từng chữ).
   - Bài 23 ý a): "Thay $x=3$ vào vế trái …" ra $0$ với mọi $m$ rồi "Vậy phương trình luôn có nghiệm $x=3$ với mọi $m$.".
     Ý b): Ta có $a=1$, $b=m-5$, $c=-3(m-2)$, tính $\Delta=(m+1)^2$, nghiệm kép khi $\Delta=0$, "Vậy $m=-1$.".
   - Bài 24 (một ý): thay $x_1=1$ tìm $m$, giải phương trình còn lại bằng công thức nghiệm (có dòng "Ta có $a=…$"), tính $A$, "Vậy $A=-2026$.".
   - Bài 26 (BÀI ĐÍCH, hai ý của đề gốc): a) với $m=5$ phương trình trở thành $x^2+4x-5=0$, giải bằng công thức nghiệm.
     b) Ta có $a=1$, $b=2(m-3)$, $c=-2m+5$. $\Delta=\left[2(m-3)\right]^2-4\cdot 1\cdot(-2m+5)=4m^2-24m+36+8m-20=4m^2-16m+16=4(m-2)^2$.
     Vì $(m-2)^2\ge 0$ với mọi $m$ nên $\Delta\ge 0$ với mọi $m$. Dòng "Vậy phương trình luôn có hai nghiệm với mọi $m$ (khi $m=2$ thì $\Delta=0$, hai nghiệm trùng nhau)."
   - Bài 17 ý b) có dòng $\sqrt{\Delta}=\sqrt{92}=2\sqrt{23}$ rồi hai nghiệm rút gọn.
   - Bài 19 ý a) rút gọn nghiệm về $\dfrac{2+\sqrt{10}}{6}$, $\dfrac{2-\sqrt{10}}{6}$. Ý b) như lời giải cũ (Ta có $a=1$, $b=-\sqrt{3}$, $c=\sqrt{3}-1$, $a+b+c=0$, hai nghiệm).
B. Sửa trường text của Ví dụ 3, Ví dụ 4, Ví dụ 6 cho ĐỒNG NHẤT: mọi ý giải bằng công thức nghiệm đều có dòng
   "Ta có $a=…$, $b=…$, $c=…$." ngay trước dòng $\Delta$ (Ví dụ 3 ý b, c · Ví dụ 4 ý b sau khi đưa về $x^2-5x-6=0$ ·
   Ví dụ 6 ý a khi phương trình trở thành $x^2-x-6=0$, và ý b trước khi tính $\Delta$ theo $m$: $a=1$, $b=2m+3$, $c=3m$).
   Ví dụ 3 ý a đã đúng mẫu — các ý khác viết y như ý a: dòng "Ta có $a=…$, $b=…$, $c=…$." riêng, dòng sau "$\Delta=…$ nên phương trình …".
   Ví dụ 4 ý b: sau "$\Delta=…$ nên phương trình có hai nghiệm phân biệt" thêm dòng hai nghiệm "$x_1=\dfrac{5+7}{2}=6$ và $x_2=\dfrac{5-7}{2}=-1$" trước dòng "Vậy".
   GIỮ các ô [[fill:…]] đang có (được đổi chỗ ô cho hợp dòng mới, mỗi ý giữ 3–4 ô; ô có thể đặt vào hệ số $b$ hoặc $c$ vừa thêm).
   Ô không được lộ đáp án ở dòng dưới. Giữ nguyên các chữ khác, nguồn, dòng "Vậy".

## 14 bài
''' + "\n".join(mo_ta_bai(n, cu) for n in nhan) + r'''

## 3 ví dụ (bản hiện tại — sửa từ đây)
''' + json.dumps(vd, ensure_ascii=False, indent=1) + "\n"


def prompt_btvn():
    cu = bai_cu()
    nhan = [f"Bài {n}." for n in range(31, 44)]
    return CHUNG + LUAT_LOI_GIAI + r'''
## Việc: lời giải 13 bài tập về nhà (đề đã chốt)
Đề bài tập về nhà nay là ĐỀ GỐC nguyên văn (bỏ câu hỏi dẫn). Viết lại lời giải đầy đủ theo nhịp bài thi.
- Bài 31: mỗi ý một dòng "a) $\Delta=(-5)^2-4\cdot 2\cdot 1=25-8=17$." (chỉ tính $\Delta$, không kết luận số nghiệm).
- Bài 32: mỗi ý một dòng, ví dụ "a) $\Delta=0$.".
- Bài 33: a) "Ta có $a=1$, $c=-3$ nên $a\cdot c=-3<0$." rồi "Vậy $a$ và $c$ trái dấu." · b) một hai dòng, lí do $(m+3)^2\ge 0$ với mọi $m$.
- Bài 34–39: giải bằng công thức nghiệm, có dòng "Ta có $a=…$, $b=…$, $c=…$." (Bài 37–39 biến đổi về dạng $ax^2+bx+c=0$ trước,
  mỗi phép biến đổi một dòng; Bài 39 chia hai vế cho 3 được $x^2+8x-48=0$ như lời giải cũ).
- Bài 40, 41: "Ta có $a=…$, $b=…$, $c=…$.", tính $\Delta$ theo $m$, "Phương trình có … khi …", giải, "Vậy …".
- Bài 42: dùng $a\cdot c<0$ (giống lời giải cũ). Bài 43: $\Delta=(m-2)^2\ge 0$.

## 13 bài
''' + "\n".join(mo_ta_bai(n, cu) for n in nhan) + "\n"


def prompt_lt():
    st = next(s for s in seed()["stages"] if s["kind"] == "concept")
    return CHUNG + r'''
## Việc: viết lại chặng "Kiến thức cần nhớ" (giáo viên duyệt góp ý)
Được giao ảnh trang SGK Toán 9 tập hai (Kết nối tri thức): sgk9t2-tr10.png … tr14.png (Bài 19), tr22.png, tr23.png
(Bài 20, nhẩm nghiệm). Tên file = số trang IN. ĐỌC ẢNH để chép đúng chữ SGK.
Kiến thức cần nhớ CHỈ LÀ LÝ THUYẾT SGK, MỖI Ý MỘT DÒNG (xuống dòng bằng "[[br]]$\bullet$\; "), không cách làm bài, không mẹo.
Đầu ra {"concept_blocks":[…], "ghi_chu":"…"}: đúng 14 khối = 7 mục × 2 khối
{"type":"para","variant":"heading","text":"N. Tên"} rồi {"type":"para","text":"<nội dung>"}.
1. Mục 1 "Định nghĩa phương trình bậc hai một ẩn": GIỮ NGUYÊN như bản hiện tại.
2. Mục 2 "Giải phương trình bậc hai dạng khuyết": rút còn MỖI TRƯỜNG HỢP MỘT DÒNG, bỏ câu "áp dụng tính chất nếu $A\cdot B=0$…"
   (đã có ở hộp Nhắc lại kiến thức đã học). Ví dụ:
   "$\bullet$\; Khuyết $c$: $ax^2+bx=0$ đưa về $x(ax+b)=0$, nên $x=0$ hoặc $x=-\dfrac{b}{a}$."
   "$\bullet$\; Khuyết $b$: $ax^2+c=0$ đưa về $x^2=k$ (hoặc $(x+p)^2=k$), nếu $k>0$ thì $x=\sqrt{k}$ hoặc $x=-\sqrt{k}$, nếu $k<0$ thì phương trình vô nghiệm."
   (Chữ "nên" được dùng, không dùng "suy ra".) Ghi trang SGK Ví dụ 2, Ví dụ 3 theo ảnh.
3. Mục 3 "Công thức nghiệm của phương trình bậc hai": chép đúng khung SGK tr.13; dòng "Tính biệt thức $\Delta=b^2-4ac$" GIỮ chữ
   "biệt thức" và thêm ngay sau đó phần đọc như SGK: ($\Delta$ đọc là \textquotedblleft đenta\textquotedblright). Hai nghiệm nối bằng "và" (không ";").
   Đây là chỗ DUY NHẤT trong chặng có chữ "biệt thức".
4. Mục 4 "Nhận xét khi $a$ và $c$ trái dấu": ĐÚNG MỘT DÒNG: "Nếu $a$ và $c$ trái dấu ($ac<0$) thì phương trình có hai nghiệm phân biệt."
   SGK tr.14 chỉ có câu hỏi Thử thách nhỏ (không in sẵn nhận xét) ⇒ ghi nguồn "\textit{(trả lời Thử thách nhỏ, SGK Toán 9 tập hai, tr.14)}".
5. Mục 5 "Tính nhẩm nghiệm": giữ hai trường hợp $a+b+c=0$ và $a-b+c=0$ (chép khung SGK tr.22–23), MỖI Ý MỘT DÒNG.
   BỎ câu "Kết quả này dùng để kiểm tra nhanh nghiệm vừa tìm." (không gài cách làm bài vào lý thuyết).
6. Mục 6 đổi tên "Biện luận số nghiệm theo $m$". Mở đầu "Phương trình $ax^2+bx+c=0$ ($a\ne 0$):" rồi 4 dòng:
   $\Delta>0$ thì phương trình có hai nghiệm phân biệt · $\Delta=0$ thì phương trình có nghiệm kép · $\Delta<0$ thì phương trình vô nghiệm ·
   phương trình có nghiệm khi $\Delta\ge 0$. Cuối ghi "\textit{(suy ra từ công thức nghiệm)}".
7. Mục 7 MỚI "Biết một nghiệm của phương trình": một dòng "Số $x_0$ là nghiệm của phương trình $ax^2+bx+c=0$ khi $ax_0^2+bx_0+c=0$."
   KHÔNG ghi "(suy ra từ công thức nghiệm)" (đây là định nghĩa nghiệm), không ghi nguồn.
Ghi trang các mục 1, 2, 3, 5 dạng "\textit{(SGK Toán 9 tập hai, tr.N)}" ở cuối nội dung, đúng theo ảnh.

## Bản hiện tại của chặng (sửa từ đây)
''' + json.dumps(st["blocks"], ensure_ascii=False, indent=1) + "\n"


SCHEMA_LT = "scripts/gemini/schema/gopy-p1-ch6-9c-lt.json"


def main():
    sch = REPO / SCHEMA_LT
    sch.write_text(json.dumps({
        "type": "object", "required": ["concept_blocks", "ghi_chu"],
        "properties": {"concept_blocks": {"type": "array", "items": {
            "type": "object", "required": ["type", "text"],
            "properties": {"type": {"type": "string"}, "variant": {"type": "string"}, "text": {"type": "string"}}}},
            "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    viec = [(VID_LT, prompt_lt(), SCHEMA_LT, ANH),
            (VID_LOP, prompt_lop(), "scripts/gemini/schema/sua-bai-phieu.json", []),
            (VID_BTVN, prompt_btvn(), "scripts/gemini/schema/sua-bai-phieu.json", [])]
    for vid, prompt, schema, files in viec:
        v = {"id": vid, "model": MODEL, "prompt": prompt, "files": files, "schema": schema,
             "timeout": "1800s", "meta": {"loai": "gopy-p1-ch6-9c", "seed": SEED}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
        print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự, {len(files)} ảnh)")


if __name__ == "__main__":
    main()
