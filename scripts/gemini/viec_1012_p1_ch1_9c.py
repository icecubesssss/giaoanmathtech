#!/usr/bin/env python3
"""Giao Gemini viết CHỮ phiếu 1 ch.I Đại số 9C (giải hệ: thế, cộng, quy về bậc nhất, đặt ẩn phụ) — 10/12/2026.

Claude chốt khung (đề nguyên văn, mức, thứ tự, đáp số đã kiểm SymPy) ở scripts/dung_phieu_1_ch1_9c.py.
Ba việc chạy song song:
  p1ch1-1012-a : thẻ lý thuyết, mở màn, nhắc lại, đích, ghi chú GV, sơ đồ tư duy, 4 ví dụ điền khuyết
  p1ch1-1012-b : lời giải Bài 1–24 (trên lớp)
  p1ch1-1012-c : lời giải Bài 25–50 (BTVN)

  .venv/bin/python scripts/gemini/viec_1012_p1_ch1_9c.py
  python3 scripts/gemini/tho.py --tien-to p1ch1-1012- --song-song 3
  .venv/bin/python scripts/dung_phieu_1_ch1_9c.py --ghi
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_phieu_1_ch1_9c import BAI, VIDU  # noqa: E402

SCHEMA_DIR = REPO / "scripts/gemini/schema"
MODEL = "gemini-4-hydrogen-medium"

CHUNG = r'''Bạn viết CHỮ cho một phiếu Đại số lớp 9 (lớp HỌC SINH YẾU, tầng C), chương I "Phương trình và hệ hai phương trình bậc nhất hai ẩn", phiếu 1: giải hệ bằng phương pháp thế, cộng đại số, hệ quy về bậc nhất (phá ngoặc, bỏ mẫu), hệ đặt ẩn phụ. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (bắt buộc — HS chép lời giải mẫu đi thi)
- Nhịp bài thi: căn cứ ngắn trước, kết quả sau; MỖI phép biến đổi MỘT dòng, các dòng nối bằng [[br]]; dòng cuối "Vậy …".
- TUYỆT ĐỐI không dùng dấu $\Leftrightarrow$ hay chữ "tương đương" (SGK mới không dùng hệ tương đương); không dùng ";" để nối hai bước. Xuống dòng là đủ.
- Không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", "Suy ra", "suy ra", "Ta thấy ngay". Được dùng "nên", "Ta có", "Thay … vào …, ta được", "Từ (1) ta có", "Cộng từng vế hai phương trình, ta được", "Trừ từng vế …".
- Giải hệ: nêu rõ phương pháp ở dòng đầu (rút ẩn nào từ phương trình nào, nhân phương trình nào với số nào). Kết luận đúng mẫu: "Vậy hệ phương trình có nghiệm $(x;y)=(3;-4)$." (giá trị $x$ trước, dấu chấm phẩy giữa).
- Hệ đặt ẩn phụ: dòng đầu "Điều kiện xác định: $x\ne 1$, $y\ne -2$." → "Đặt $u=\dfrac{1}{x-1}$, $v=\dfrac{1}{y+2}$, hệ trở thành $\begin{cases}…\\…\end{cases}$" → giải hệ theo $u$, $v$ (từng dòng) → thay ngược "$\dfrac{1}{x-1}=1$ nên $x-1=1$, $x=2$ (thoả mãn điều kiện)" → kết luận.
- Hệ phá ngoặc: phá ngoặc từng phương trình (một dòng), rút gọn hạng tử $xy$ ở hai vế, đưa về hệ bậc nhất viết bằng $\begin{cases}…\end{cases}$, rồi giải bằng phương pháp cộng hoặc thế.
- Hệ có mẫu là hằng số: nhân hai vế mỗi phương trình với mẫu chung (nêu số nhân), đưa về hệ không có mẫu.
- LaTeX: phân số $\dfrac{a}{b}$, hệ $\begin{cases}a\\b\end{cases}$ (hai dòng nối bằng "\\"), số thập phân $0{,}5$, cặp số $(x;y)$. Escape \% \& \#. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi).
- Đáp số trong khung ĐÃ được kiểm bằng máy, GIỮ ĐÚNG. Tự tính lại từng bước; nếu thấy khung sai thì ghi vào "ghi_chu", không tự đổi.
- Không ghi chữ "Lời giải" ở đầu, không bắt đầu bằng [[br]], không viết [[nguon:…]].
'''

BAI_YC = r'''
## Việc: viết "solution" (lời giải in ở Sổ tay giáo viên) cho từng bài dưới đây
- Bài trắc nghiệm (có phương án A, B, C, D): 1–3 dòng giải thích ngắn (thay số/kiểm tra), dòng cuối "Vậy chọn X."
- Bài nhận biết có nhiều ý a), b)…: mỗi ý một đoạn bắt đầu bằng "a) ", "b) " ở đầu dòng; mỗi ý 1–2 dòng, có kết luận ngắn ("Vậy cặp số $(1;-1)$ là nghiệm của phương trình.").
- Bài kiểm tra cặp số là nghiệm của hệ: thay vào CẢ HAI phương trình, kết luận.
- Bài thông hiểu, vận dụng: lời giải đầy đủ như bài thi (xem văn phong).
- Bài 10 (máy tính cầm tay) và các yêu cầu riêng: theo dòng "Yêu cầu".

## Các bài
{DS}

## Đầu ra JSON
{"bai":[{"label":"Bài N.","solution":"…"}, … đủ mọi bài ở trên, đúng nhãn], "ghi_chu":"nghi ngờ nếu có, không thì rỗng"}
'''

A_YC = r'''
## Việc 1: "the" — đúng 6 thẻ lý thuyết (chặng "Kiến thức cần nhớ"), theo thứ tự, mỗi thẻ ≤ 6 dòng in, các dòng nối bằng [[br]], gạch đầu dòng dùng "$\bullet$\; ". Bám SGK Toán 9 Kết nối tri thức tập một (Bài 1, Bài 2), gọn như tài liệu ôn thi.
1. title "1. Phương trình bậc nhất hai ẩn": dạng $ax+by=c$ ($a$, $b$, $c$ là các số đã biết, $a\ne 0$ hoặc $b\ne 0$); cặp số $(x_0;y_0)$ là nghiệm khi $ax_0+by_0=c$ là khẳng định đúng; mỗi phương trình bậc nhất hai ẩn có vô số nghiệm; tập nghiệm biểu diễn bởi đường thẳng $ax+by=c$ (ví dụ $0x+y=-2$ là đường thẳng $y=-2$, $x+0y=3$ là đường thẳng $x=3$).
2. title "2. Hệ hai phương trình bậc nhất hai ẩn": dạng $\begin{cases}ax+by=c\\a'x+b'y=c'\end{cases}$; nghiệm của hệ là nghiệm chung của hai phương trình; muốn kiểm tra cặp số có là nghiệm của hệ không thì thay vào CẢ HAI phương trình.
3. title "DẠNG 1. Giải hệ bằng phương pháp thế": "\nhanly{Phương pháp giải.}" rồi các bước ngắn: rút một ẩn từ một phương trình (chọn ẩn có hệ số $1$ hoặc $-1$); thế vào phương trình còn lại được phương trình một ẩn; giải tìm ẩn đó; thay ngược tìm ẩn kia; kết luận nghiệm $(x;y)$.
4. title "DẠNG 2. Giải hệ bằng phương pháp cộng đại số": "\nhanly{Phương pháp giải.}": nhân hai vế mỗi phương trình với số thích hợp (nếu cần) để hệ số của một ẩn bằng nhau hoặc đối nhau; trừ (hoặc cộng) từng vế được phương trình một ẩn; giải rồi thay ngược; kết luận. Dòng cuối: dùng máy tính cầm tay để thử lại nghiệm.
5. title "DẠNG 3. Hệ quy về hệ bậc nhất hai ẩn": "\nhanly{Phương pháp giải.}": phá ngoặc, chuyển vế, rút gọn (hạng tử $xy$ ở hai vế triệt tiêu); hệ có mẫu là số thì nhân hai vế với mẫu chung; đưa về hệ $\begin{cases}ax+by=c\\a'x+b'y=c'\end{cases}$ rồi giải bằng thế hoặc cộng.
6. title "DẠNG 4. Hệ đặt ẩn phụ": "\nhanly{Phương pháp giải.}": Bước 1 tìm điều kiện xác định; Bước 2 đặt ẩn phụ (ví dụ $u=\dfrac{1}{x-1}$, $v=\dfrac{1}{y+2}$) đưa về hệ bậc nhất theo $u$, $v$; Bước 3 giải tìm $u$, $v$; Bước 4 thay ngược tìm $x$, $y$, đối chiếu điều kiện rồi kết luận.

## Việc 2: "mo_man" — hộp MỞ MÀN THỰC TẾ (3–5 phút), lấy bài toán cổ ở đầu chương I SGK Toán 9 KNTT, GIỮ NGUYÊN 6 câu thơ (mỗi câu một dòng, nối [[br]], in nghiêng bằng \textit{…}):
"Quýt, cam mười bảy quả tươi / Đem chia cho một trăm người cùng vui. / Chia ba mỗi quả quýt rồi, / Còn cam, mỗi quả chia mười vừa xinh. / Trăm người, trăm miếng ngọt lành. / Quýt, cam mỗi loại tính rành là bao?"
Sau thơ 2 câu hỏi gợi mở ngắn (chưa nêu khái niệm "phương trình bậc nhất hai ẩn", "hệ"): nếu gọi số cam là $x$, số quýt là $y$ thì câu thơ thứ nhất cho ta đẳng thức nào? câu thơ thứ ba, tư, năm cho ta đẳng thức nào? Có tìm được $x$, $y$ thoả mãn cả hai đẳng thức không? (Đáp số để GV biết: 7 quả cam, 10 quả quýt — KHÔNG ghi đáp số vào mo_man.)

## Việc 3: "nhac_lai" — hộp "Nhắc lại kiến thức đã học", 4 gạch đầu dòng "$\bullet$\; ", mỗi dòng một kiến thức lớp 7–8 dùng trong phiếu: quy tắc chuyển vế, giải phương trình bậc nhất một ẩn $ax+b=0$ ($a\ne0$) có nghiệm $x=-\dfrac{b}{a}$; nhân đa thức với đa thức (ví dụ $(x+1)(y-1)=xy-x+y-1$); điều kiện xác định của phân thức $\dfrac{A}{B}$ là $B\ne 0$; quy đồng, bỏ mẫu là số (nhân hai vế với mẫu chung). Ghi "(Toán 7)", "(Toán 8)" ở cuối dòng tương ứng.

## Việc 4: "dich" — một câu: "\textbf{Đích của buổi học:} Bài 24 — giải hệ phương trình đặt ẩn phụ (ẩn ở mẫu), dạng bài hay gặp trong đề giữa kì I."

## Việc 5: "gv" — ghi chú GV, mỗi chặng 2–3 câu, có số phút, KHÔNG văn nói:
- "review" (≈5 phút: mở màn bài toán cổ, HS tự viết hai đẳng thức, chưa giải; nhắc nhanh 4 kiến thức cũ).
- "concept" (≈15 phút: thẻ 1–2 là khái niệm, thẻ Dạng 1–4 là phương pháp; nhấn mạnh thay vào CẢ HAI phương trình, không dùng dấu tương đương, viết nghiệm $(x;y)$ với $x$ trước).
- "practice1" (≈32 phút: Bài 1–12 nhận biết, HS trả lời miệng hoặc viết nhanh, chữa nhanh; Bài 11, 12 ôn kiến thức cũ cho phá ngoặc và ẩn phụ).
- "practice2" (≈84 phút: GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm, không gợi ý: Ví dụ 1 cho Bài 13–14, Ví dụ 2 cho Bài 15–17, Ví dụ 3 cho Bài 18–22, Ví dụ 4 cho Bài 23–24; Bài 21 nghiệm là phân số; Bài 24 làm cá nhân rồi gọi lên bảng).
- "reflection" (sơ đồ tư duy 3 phút; BTVN Bài 25–50 in phiếu riêng, khoảng 87 phút; buổi sau chữa Bài 45, 47, 50 trước).

## Việc 6: "so_do" — sơ đồ tư duy điền khuyết: "root" = "Giải hệ hai phương trình bậc nhất hai ẩn"; "branches" = đúng 4 nhánh: "Phương pháp thế", "Phương pháp cộng đại số", "Hệ quy về bậc nhất", "Đặt ẩn phụ"; mỗi nhánh "children" 2 chuỗi ngắn (≤ 40 ký tự), mỗi chuỗi có đúng một ô [[blank:2.4cm]] cho HS điền (ví dụ "Rút một ẩn từ [[blank:2.4cm]]", "Nhân để hệ số một ẩn [[blank:2.4cm]]", "Phá ngoặc, khử hạng tử [[blank:2.4cm]]", "Trước khi đặt: tìm [[blank:2.4cm]]"). "dap_an" = một dòng "Đáp án sơ đồ tư duy: … · … · …" liệt kê đáp án 8 ô theo thứ tự.

## Việc 7: "vi_du" — LỜI GIẢI MẪU ĐIỀN KHUYẾT cho 4 ví dụ dưới đây (đề đã có, KHÔNG viết lại đề).
- "solution" chỉ in KHUNG câu ("Từ phương trình thứ nhất ta có", "Thay … vào phương trình thứ hai, ta được", "Trừ từng vế …", "nên", "Vậy hệ phương trình có nghiệm"), KHOÉT bằng [[fill:đáp án]]: biểu thức rút ra, phương trình một ẩn thu được, giá trị trung gian, số nhân, hệ thu gọn, điều kiện xác định, và TOÀN BỘ giá trị trong câu "Vậy …".
- Mỗi dòng có ≥ 1 ô, tổng mỗi ví dụ 10–16 ô; dòng có ≥ 3 ô thì tách hai dòng. Ô trong công thức đặt TRONG $…$: "$x=[[fill:y+7]]$", "$(x;y)=([[fill:3]];[[fill:-4]])$"; ô là chữ đặt NGOÀI $…$. Không lồng $ trong [[fill:…]]; đáp án ô không chứa "]" hay "|"; không đặt cả một hệ cases vào một ô (khoét từng vế phải hoặc từng hệ số).
- Ví dụ có ý a), b): mỗi ý một đoạn, bắt đầu "a) ", "b) " ở đầu dòng.
- Văn phong, nhịp từng dòng như mục "Văn phong lời giải".

{VD}

## Đầu ra JSON
{"the":[{"title":"…","text":"…"}×6], "mo_man":"…", "nhac_lai":"…", "dich":"…",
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


def main():
    if "--d" in sys.argv:  # Thầy duyệt 10/12: Bài 21 thay câu ⇒ chỉ sinh việc lời giải Bài 21
        k = [k for k in BAI if k["nhan"] == "Bài 21."]
        ghi("p1ch1-1012-d", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(x) for x in k)), schema_bai())
        return
    vd = "\n".join(f"### {v['nhan']} — mức {v['muc']}\nĐề: {v['de']}\nĐáp số đúng (đã kiểm): {v['dap']}\n" for v in VIDU)
    ghi("p1ch1-1012-a", CHUNG + A_YC.replace("{VD}", vd), schema_a())
    lop = [k for k in BAI if k["tier"] == "onclass"]
    btvn = [k for k in BAI if k["tier"] == "btvn"]
    ghi("p1ch1-1012-b", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in lop)), schema_bai())
    ghi("p1ch1-1012-c", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in btvn)), schema_bai())


if __name__ == "__main__":
    main()
