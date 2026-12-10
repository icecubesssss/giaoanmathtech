#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 4 ch.I Đại số 9C (Ôn tập chương I) theo luật 30/11 (10/12/2026).

Hai việc:
  dung-1012-p4-ch1-9c-lop  : kiểm tra bài cũ, 5 khung lý thuyết ôn tập, sơ đồ tư duy, lời giải Bài 1–16 (trên lớp).
  dung-1012-p4-ch1-9c-btvn : lời giải Bài 17–35 (BTVN).
Đề + đáp số đúng (SymPy) lấy từ scripts/dung_phieu_4_ch1_9c.py — Gemini KHÔNG chạy lệnh, mọi dữ liệu nhúng sẵn.

  .venv/bin/python scripts/gemini/viec_1012_p4_ch1_9c.py
  python3 scripts/gemini/tho.py --mot dung-1012-p4-ch1-9c-lop ; --mot dung-1012-p4-ch1-9c-btvn
  (10/12 sau) --nb-moi ⇒ việc dung-1012-p4-ch1-9c-nb-moi (lời giải NB thay thế cd-b2-lt3)
  --vd-moi ⇒ việc dung-1012-p4-ch1-9c-vd-moi (lời giải VD thêm gk1-tam-hiep-2025-3.2)
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import dung_phieu_4_ch1_9c as D  # noqa: E402

SCHEMA = "scripts/gemini/schema/p4-on-tap-ch1-9c.json"

CHUNG = r'''## Quy ước trình bày (bắt buộc)
- KHÔNG chạy lệnh, KHÔNG mở file. Trả đúng JSON theo mẫu ở cuối; gạch chéo ngược trong chuỗi JSON phải nhân đôi.
- LaTeX trong $…$. Hệ phương trình: $\begin{cases}2x+3y=5\\5x-4y=1\end{cases}$. Phân số $\dfrac{a}{b}$. Số thập phân dùng dấu phẩy $0{,}07$. Số lớn tách nghìn $450\,000$. Phần trăm $7\%$ (luôn có gạch chéo trước %). Cặp nghiệm $(x;y)=(1;1)$.
- Các dòng nối bằng [[br]]. MỖI BƯỚC MỘT DÒNG (mỗi phép biến đổi một dòng, như HS trình bày bài thi). Câu "Vậy …" là dòng cuối, đứng riêng, viết MỘT lần.
- Bài có ý a), b): dòng đầu mỗi ý bắt đầu "a) ", "b) "; các dòng tiếp theo của cùng ý bắt đầu bằng "\hspace*{1.4em}".
- CẤM dấu ⇔ và $\Leftrightarrow$ (HS không dùng dấu tương đương; chỉ xuống dòng). Được dùng "nên", "suy ra", $\Rightarrow$.
- Không văn nói, không chữ IN HOA để nhấn, không "Do đó", "Mặt khác", "Như vậy", không lời bình ("dễ thấy", "rõ ràng", "ta nhận thấy"), không ghi chú cho giáo viên trong lời giải. Không viết dòng nháp kiểu "kiểm tra lại:", "à không", "sửa lại".
- Không dùng chữ "biệt thức". Không nhắc "câu a", "theo câu trên".
- ĐÁP SỐ PHẢI KHỚP ĐÚNG đáp số cho sẵn ở từng bài (đã tính bằng máy). Tự kiểm lại từng phép tính; nếu thấy lệch thì vẫn viết theo đáp số cho sẵn và ghi rõ nghi ngờ vào "ghi_chu".

## Khuôn lời giải
- Câu trắc nghiệm: 1–2 dòng căn cứ, dòng cuối "Vậy chọn X."
- Kiểm tra cặp số là nghiệm: "Thay $x=…$, $y=…$ vào phương trình …, ta được $…=…$ (đúng/vô lí)." rồi kết luận. Với hệ: thay vào CẢ HAI phương trình; cặp số chỉ thỏa một phương trình thì không là nghiệm của hệ.
- Giải hệ (phương pháp thế hoặc cộng đại số, theo SGK Toán 9 tập một): nếu có ngoặc thì dòng đầu "Thu gọn hệ phương trình, ta được …" (ghi hệ đã thu gọn), rồi nhân hai vế (nếu cần) → cộng/trừ từng vế → tìm một ẩn → thay vào tìm ẩn còn lại → "Vậy hệ phương trình có nghiệm $(x;y)=(…;…)$."
- Hệ đặt ẩn phụ: "Điều kiện: $x\ne0$, $y\ne0$." → "Đặt $u=\dfrac1x$, $v=\dfrac1y$, hệ trở thành …" → giải hệ theo $u$, $v$ → thay ngược tìm $x$, $y$ → đối chiếu điều kiện → "Vậy …".
- Giải bài toán bằng cách lập hệ phương trình (3 bước SGK, không ghi chữ "Bước 1"):
  "Gọi … là $x$ (đơn vị), … là $y$ (đơn vị)." / "Điều kiện: …" (số người, số xe, số cốc: $x, y\in\mathbb{N}^*$ và nhỏ hơn tổng; tiền, giá: $0<x<…$; thời gian làm chung: $x>12$, $y>12$) /
  mỗi dữ kiện của đề một dòng: "… nên ta có phương trình $…$ (1)." và "(2)" /
  "Từ (1) và (2), ta có hệ phương trình $\begin{cases}…\end{cases}$" / các dòng giải hệ / "Giá trị $x=…$, $y=…$ thỏa mãn điều kiện." / "Vậy …" (trả lời đúng câu hỏi của đề, có đơn vị).
  Phần trăm: "$7\%$ của $x$" viết $0{,}07x$. Đổi đơn vị (nghìn đồng ↔ triệu đồng) ghi thành một dòng riêng "Đổi … ".
- Làm chung: năng suất một giờ của vòi chảy một mình đầy bể trong $x$ giờ là $\dfrac1x$ (bể); lập hệ theo năng suất, đặt $u=\dfrac1x$, $v=\dfrac1y$ khi giải.'''


def khoi_bai(ds, dap):
    out = []
    for b in ds:
        de = re.sub(r"\[\[nguon:[^\]]*\]\]", "", b["de"]).replace("  ", " ")
        de = re.sub(r"\[(NB|TH|VD)\] ?", "", de)
        tn = ""
        if "options" in b:
            tn = "\nPhương án: " + "  ".join(f"{c}. {o}" for c, o in zip("ABCD", b["options"])) + f"\nĐáp án: {b['answer']}"
        out.append(f"### {b['label']} (mức {b['muc']})\nĐề: {de}{tn}\nĐáp số đúng: {dap[b['label']]}\n")
    return "\n".join(out)


def viec_lop(dap):
    ds = [b for b in D.BAI if b["tier"] == "onclass"]
    return r'''Bạn viết chữ cho phiếu "Ôn tập chương I" — Đại số lớp 9 (lớp học sinh trung bình yếu, ôn vào 10 Hà Nội), chương I: Phương trình và hệ hai phương trình bậc nhất hai ẩn (SGK Toán 9 tập một). Buổi học: khoảng 57 phút ôn tập, sau đó 90 phút làm bài kiểm tra chương.

## Phần 1 — "opener_text": kiểm tra bài cũ (3–5 phút)
Đúng 3 câu hỏi nhớ lại kiến thức, đánh số "1) ", "2) ", "3) ", nối bằng [[br]], mở đầu bằng một dòng "Trả lời nhanh các câu hỏi sau:". Câu hỏi CHỈ hỏi kiến thức (định nghĩa, cách làm), KHÔNG chứa bài toán có số liệu mới. Gợi ý nội dung: (1) dạng tổng quát của phương trình bậc nhất hai ẩn và điều kiện của hệ số; (2) muốn biết một cặp số có là nghiệm của hệ hai phương trình hay không thì làm thế nào; (3) nêu các bước giải bài toán bằng cách lập hệ phương trình.

## Phần 2 — "concept_blocks": đúng 5 khung lý thuyết ôn tập (in trong hộp "Kiến thức cần nhớ")
Mỗi khung {"title": "1. …", "text": "…"}; mỗi ý một dòng (nối [[br]]), ý liệt kê bắt đầu "$\bullet$\; ". Ngắn gọn, đúng SGK, không ghi nguồn/số trang, không ví dụ có số. Nội dung:
1. Phương trình bậc nhất hai ẩn: dạng $ax+by=c$ ($a$, $b$, $c$ là các số đã biết, $a\ne0$ hoặc $b\ne0$); cặp số $(x_0;y_0)$ là nghiệm nếu $ax_0+by_0=c$; mỗi phương trình bậc nhất hai ẩn có vô số nghiệm.
2. Hệ hai phương trình bậc nhất hai ẩn: dạng $\begin{cases}ax+by=c\\a'x+b'y=c'\end{cases}$; nghiệm của hệ là nghiệm chung của hai phương trình; kiểm tra một cặp số bằng cách thay vào cả hai phương trình.
3. Giải hệ bằng phương pháp thế và phương pháp cộng đại số: các bước của mỗi phương pháp (theo SGK, mỗi bước một dòng); thử lại nghiệm bằng máy tính cầm tay.
4. Hệ quy về hệ bậc nhất hai ẩn: hệ có dấu ngoặc thì phá ngoặc, chuyển vế, thu gọn về dạng $ax+by=c$; hệ có ẩn ở mẫu: nêu điều kiện xác định → đặt ẩn phụ ($u=\dfrac1x$, $v=\dfrac1y$) → giải hệ theo $u$, $v$ → thay ngược tìm $x$, $y$ → đối chiếu điều kiện.
5. Giải bài toán bằng cách lập hệ phương trình (3 bước SGK): Bước 1 lập hệ (chọn hai ẩn và đặt điều kiện; biểu diễn các đại lượng chưa biết theo ẩn; lập hai phương trình); Bước 2 giải hệ; Bước 3 đối chiếu điều kiện rồi trả lời.

## Phần 3 — "mindmap": sơ đồ tư duy HS điền ô trống để tự tóm tắt chương
Dạng JSON: {"caption": "Điền các ô trống để tự tóm tắt chương I", "root": "…", "branches": [{"label": "…", "children": [{"label": "…"}, …]}, …]}. Đúng 3 nhánh: "Phương trình $ax+by=c$", "Giải hệ", "Lập hệ phương trình"; mỗi nhánh 2–3 con, mỗi con ngắn (≤ 45 kí tự). Tổng 5–7 ô trống viết [[blank:1.8cm]] (hoặc [[blank:2.4cm]] cho cụm chữ), đặt vào chỗ HS cần nhớ (điều kiện $a\ne0$ hoặc $b\ne0$; nghiệm của hệ thỏa … phương trình; tên hai phương pháp; đặt ẩn phụ $u=…$; đối chiếu …). Ô trống trong công thức đặt trong $…$ được: $u=[[blank:1.2cm]]$.

## Phần 4 — "loi_giai": lời giải Bài 1 đến Bài 16 (in ở Sổ tay GV)
''' + CHUNG + "\n\n## Các bài\n" + khoi_bai(ds, dap) + r'''
## Đầu ra JSON
{"opener_text": "...", "concept_blocks": [{"title": "1. ...", "text": "..."}, ... 5 khung], "mindmap": {...}, "loi_giai": [{"label": "Bài 1.", "solution": "..."}, ... đủ 16 bài, label đúng như trên], "ghi_chu": "tự kiểm: đáp số từng bài khớp; nghi ngờ nếu có"}'''


def viec_btvn(dap):
    ds = [b for b in D.BAI if b["tier"] == "btvn"]
    return r'''Bạn viết LỜI GIẢI bài tập về nhà cho phiếu "Ôn tập chương I" — Đại số lớp 9 (lớp học sinh trung bình yếu, ôn vào 10 Hà Nội), chương I: Phương trình và hệ hai phương trình bậc nhất hai ẩn (SGK Toán 9 tập một). Lời giải in ở Sổ tay GV, HS chép theo khi chữa bài.

''' + CHUNG + r'''
- Bài "Nêu hai nghiệm": cho $x$ một giá trị, tính $y$ (mỗi nghiệm hai dòng), dùng đúng hai nghiệm trong đáp số cho sẵn ($(1;-1)$ và $(6;5)$).
- Bài "Viết phân thức biểu thị theo $x$": nêu số sản phẩm mỗi ngày theo dự định, số sản phẩm thực tế và số ngày thực tế, số sản phẩm mỗi ngày thực tế, rồi hiệu hai phân thức, quy đồng, rút gọn.
- Bài xác định hệ số: mỗi ý một dòng.

## Các bài
''' + khoi_bai(ds, dap) + r'''
## Đầu ra JSON
{"loi_giai": [{"label": "Bài 17.", "solution": "..."}, ... đủ 19 bài từ Bài 17. đến Bài 35., label đúng như trên], "ghi_chu": "tự kiểm: đáp số từng bài khớp; nghi ngờ nếu có"}'''


def viec_nb_moi(dap):
    """Việc thứ ba (Thầy chốt 10/12): lời giải câu NB thay thế cd-b2-lt3 — chỉ chạy việc này, hai việc cũ đã xong."""
    b = next(b for b in D.BAI if b["ma"] == "cd-b2-lt3")
    k = khoi_bai([b], dap).replace(f"### {b['label']}", "### cd-b2-lt3")
    return (r'''Bạn viết LỜI GIẢI một câu Nhận biết cho phiếu "Ôn tập chương I" — Đại số lớp 9 (lớp học sinh trung bình yếu), chương I: Phương trình và hệ hai phương trình bậc nhất hai ẩn. Lời giải in ở Sổ tay GV.
- 2–3 dòng: dòng đầu nhắc dạng hệ hai phương trình bậc nhất hai ẩn (mỗi phương trình có dạng $ax+by=c$, $a$ và $b$ không đồng thời bằng $0$); dòng sau nêu ví dụ đúng như đáp số cho sẵn; dòng cuối "Vậy …".
''' + CHUNG + "\n\n## Câu\n" + k + '''
## Đầu ra JSON
{"loi_giai": [{"label": "cd-b2-lt3", "solution": "..."}], "ghi_chu": "tự kiểm"}''')


def viec_vd_moi(dap):
    """Việc thứ tư (Thầy duyệt 10/12): lời giải VD thêm cuối BTVN — gk1-tam-hiep-2025-3.2."""
    b = next(b for b in D.BAI if b["ma"] == "gk1-tam-hiep-2025-3.2")
    k = khoi_bai([b], dap).replace(f"### {b['label']}", "### gk1-tam-hiep-2025-3.2")
    return (r'''Bạn viết LỜI GIẢI một bài Vận dụng (làm chung – làm riêng) cho phiếu bài tập về nhà "Ôn tập chương I" — Đại số lớp 9 (lớp học sinh trung bình yếu, ôn vào 10 Hà Nội). Lời giải in ở Sổ tay GV, HS chép theo khi chữa bài.
''' + CHUNG + "\n\n## Bài\n" + k + '''
## Đầu ra JSON
{"loi_giai": [{"label": "gk1-tam-hiep-2025-3.2", "solution": "..."}], "ghi_chu": "tự kiểm"}''')


def main():
    dap = D.dap_so()
    if "--vd-moi" in sys.argv:
        viec = {"id": D.ID_VD_MOI, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "600s",
                "schema": SCHEMA, "prompt": viec_vd_moi(dap)}
        (REPO / "storage/gemini/hang-doi" / f"{D.ID_VD_MOI}.json").write_text(
            json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", D.ID_VD_MOI)
        return
    if "--nb-moi" in sys.argv:
        viec = {"id": D.ID_NB_MOI, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "600s",
                "schema": SCHEMA, "prompt": viec_nb_moi(dap)}
        (REPO / "storage/gemini/hang-doi" / f"{D.ID_NB_MOI}.json").write_text(
            json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", D.ID_NB_MOI)
        return
    hd = REPO / "storage/gemini/hang-doi"
    for id_, prompt in ((D.ID_LOP, viec_lop(dap)), (D.ID_BTVN, viec_btvn(dap))):
        viec = {"id": id_, "model": "gemini-4-hydrogen-medium", "files": [], "timeout": "900s",
                "schema": SCHEMA, "prompt": prompt}
        (hd / f"{id_}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(prompt), "ký tự")


if __name__ == "__main__":
    main()
