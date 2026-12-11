#!/usr/bin/env python3
"""Giao Gemini viết chữ phiếu 4 ch.II Đại số 9C (Ôn tập chương II) theo luật 30/11 (11/12/2026).
Khuôn: scripts/gemini/viec_1012_p4_ch1_9c.py.

Ba việc (tiền tố p4ch2-1112-):
  p4ch2-1112-lop     : kiểm tra bài cũ, 5 khung lý thuyết ôn tập, sơ đồ tư duy, lời giải Bài 1–15 (trên lớp).
  p4ch2-1112-btvn-nb : lời giải Bài 16–31 (BTVN, nhận biết).
  p4ch2-1112-btvn-th : lời giải Bài 32–40 (BTVN, thông hiểu + vận dụng).
Đề + đáp số đúng (SymPy) lấy từ scripts/dung_phieu_4_ch2_9c.py — Gemini KHÔNG chạy lệnh, mọi dữ liệu nhúng sẵn.

  .venv/bin/python scripts/gemini/viec_1112_p4_ch2_9c.py [--chi <id>…]
  python3 scripts/gemini/tho.py --tien-to p4ch2-1112- --song-song 3
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import dung_phieu_4_ch2_9c as D  # noqa: E402

SCHEMA = "scripts/gemini/schema/p4-on-tap-ch1-9c.json"   # dùng chung (loi_giai, opener_text, concept_blocks, mindmap)
MODEL = "gemini-4-hydrogen-medium"

CHUNG = r'''## Quy ước trình bày (bắt buộc)
- KHÔNG chạy lệnh, KHÔNG mở file. Trả đúng JSON theo mẫu ở cuối; gạch chéo ngược trong chuỗi JSON phải nhân đôi.
- LaTeX trong $…$. Phân số $\dfrac{a}{b}$. Số thập phân dùng dấu phẩy $0{,}3$. Số lớn tách nghìn $150\,000$. Dấu $\ge$, $\le$, $\ne$. Phần trăm (nếu có) $7\%$.
- Các dòng nối bằng [[br]]. MỖI BƯỚC MỘT DÒNG (mỗi phép biến đổi một dòng, như HS trình bày bài thi). Câu "Vậy …" là dòng cuối, đứng riêng, viết MỘT lần.
- Bài có ý a), b), c)… (hoặc 1), 2)…): dòng đầu mỗi ý bắt đầu "a) ", "b) "…; các dòng tiếp theo của cùng ý bắt đầu bằng "\hspace*{1.4em}".
- CẤM dấu ⇔, $\Leftrightarrow$ và chữ "tương đương" (HS không dùng; chỉ xuống dòng). Được dùng "nên", $\Rightarrow$.
- CẤM các chữ: "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", lời bình ("dễ thấy", "rõ ràng", "ta nhận thấy"), chữ IN HOA để nhấn, ghi chú cho giáo viên trong lời giải, dòng nháp kiểu "kiểm tra lại:", "à không", "sửa lại". Không nhắc "câu a", "theo câu trên".
- ĐÁP SỐ PHẢI KHỚP ĐÚNG đáp số cho sẵn ở từng bài (đã tính bằng máy). Tự kiểm lại từng phép tính; nếu thấy lệch thì vẫn viết theo đáp số cho sẵn và ghi rõ nghi ngờ vào "ghi_chu".

## Khuôn lời giải
- Phương trình tích: "$A\cdot B=0$ nên $A=0$ hoặc $B=0$." rồi mỗi trường hợp một dòng ("• $x+5=0$ nên $x=-5$."); dòng cuối "Vậy phương trình có hai nghiệm $x=…$ và $x=…$." (một nghiệm thì "Vậy phương trình có nghiệm $x=…$.").
- Đưa về phương trình tích (TH): chuyển vế cho vế phải bằng $0$ → đặt nhân tử chung (hoặc hằng đẳng thức), mỗi bước một dòng → giải phương trình tích → "Vậy …".
- Điều kiện xác định: "ĐKXĐ: $x+3\ne0$ nên $x\ne-3$." (mỗi mẫu một dòng) rồi "Vậy ĐKXĐ của phương trình là $x\ne…$." Lưu ý mẫu $4-x\ne0$ nên $x\ne4$.
- Phương trình chứa ẩn ở mẫu (4 bước SGK, không ghi chữ "Bước"): "ĐKXĐ: …" → "Quy đồng mẫu hai vế, ta được $…$" → "Khử mẫu, ta được $…$" → giải phương trình vừa nhận, mỗi bước một dòng → đối chiếu: "$x=…$ thoả mãn ĐKXĐ." (giá trị bị loại thì "không thoả mãn ĐKXĐ, loại") → "Vậy phương trình có nghiệm …".
- Viết bất đẳng thức: mỗi ý một dòng "a) $a<0$." Cộng/nhân hai vế: nêu tính chất ("Cộng $-4$ vào hai vế của bất đẳng thức $m>5$, ta được …"); nhân với số dương giữ chiều, nhân với số âm đổi chiều — nói rõ.
- Kiểm tra nghiệm của bất phương trình: "Thay $x=3$ vào vế trái/hai vế, ta được $…$ (khẳng định đúng/sai)." rồi kết luận "nên $x=3$ là (không là) nghiệm của bất phương trình".
- Nhận biết bất phương trình bậc nhất một ẩn: nêu dạng $ax+b<0$ ($ax+b>0$, $ax+b\le0$, $ax+b\ge0$) với $a\ne0$; mỗi bất phương trình không phải thì nêu lí do ngắn ($a=0$; có $x^2$; có $\sqrt{x}$; có hai ẩn).
- Giải bất phương trình: mỗi phép biến đổi một dòng (nhân hai vế với mẫu chung dương, phá ngoặc, chuyển vế, thu gọn, chia hai vế). Khi nhân/chia hai vế với số âm viết rõ: "Chia hai vế cho $-5<0$ (đổi chiều bất phương trình): $x>-\dfrac25$". Kết luận "Vậy nghiệm của bất phương trình là $x>…$."
- Giải bài toán bằng cách lập phương trình / bất phương trình (3 bước SGK, không ghi chữ "Bước"): "Gọi … là $x$ (đơn vị). Điều kiện: …" / biểu diễn các đại lượng theo $x$, mỗi đại lượng một dòng / "… nên ta có phương trình (bất phương trình) $…$" / giải, mỗi bước một dòng / đối chiếu điều kiện / "Vậy …" (trả lời đúng câu hỏi của đề, có đơn vị). Đổi phút ra giờ ghi một dòng riêng "Đổi $45$ phút $=\dfrac34$ giờ."
- Chứng minh bất đẳng thức bằng xét hiệu: "Xét hiệu $H=…$" → biến đổi (nhân $2$, nhóm thành tổng bình phương), mỗi bước một dòng → "$H\ge0$ với mọi $a$, $b$" → "Vậy $…$. Dấu bằng xảy ra khi …".'''


def khoi_bai(ds, dap):
    out = []
    for b in ds:
        de = re.sub(r"\[\[nguon:[^\]]*\]\]", "", b["de"]).replace("  ", " ")
        de = re.sub(r"\[(NB|TH|VD)\] ?", "", de)
        tn = ""
        if "options" in b:
            tn = "\nPhương án: " + "  ".join(f"{c}. {o}" for c, o in zip("ABCD", b["options"])) + f"\nĐáp án: {b['answer']}"
        if b["ma"] == "tl-bdt-tr003-5":
            tn += "\n(Hình a: biển báo tròn viền đỏ ghi 70 — tốc độ tối đa 70 km/h; Hình b: biển báo tròn viền đỏ ghi 10t — trọng tải tối đa 10 tấn.)"
        out.append(f"### {b['label']} (mức {b['muc']})\nĐề: {de}{tn}\nĐáp số đúng: {dap[b['label']]}\n")
    return "\n".join(out)


def viec_lop(dap):
    ds = [b for b in D.BAI if b["tier"] == "onclass"]
    return r'''Bạn viết chữ cho phiếu "Ôn tập chương II" — Đại số lớp 9 (lớp học sinh trung bình yếu, ôn vào 10 Hà Nội), chương II: Phương trình và bất phương trình bậc nhất một ẩn (SGK Toán 9 tập một): phương trình quy về phương trình bậc nhất một ẩn (phương trình tích, phương trình chứa ẩn ở mẫu, giải bài toán bằng cách lập phương trình), bất đẳng thức và tính chất, bất phương trình bậc nhất một ẩn. Buổi học: khoảng 57 phút ôn tập, sau đó 90 phút làm bài kiểm tra chương.

## Phần 1 — "opener_text": kiểm tra bài cũ (3–5 phút)
Đúng 3 câu hỏi nhớ lại kiến thức, đánh số "1) ", "2) ", "3) ", nối bằng [[br]], mở đầu bằng một dòng "Trả lời nhanh các câu hỏi sau:". Câu hỏi CHỈ hỏi kiến thức (định nghĩa, cách làm), KHÔNG chứa bài toán có số liệu. Nội dung: (1) muốn giải phương trình tích $(ax+b)(cx+d)=0$ thì làm thế nào; (2) nêu các bước giải phương trình chứa ẩn ở mẫu; (3) khi nhân hai vế của một bất đẳng thức (bất phương trình) với cùng một số âm thì chiều thay đổi thế nào.

## Phần 2 — "concept_blocks": đúng 5 khung lý thuyết ôn tập (in trong hộp "Kiến thức cần nhớ")
Mỗi khung {"title": "1. …", "text": "…"}; mỗi ý một dòng (nối [[br]]), ý liệt kê bắt đầu "$\bullet$\; ". Ngắn gọn, đúng SGK, không ghi nguồn/số trang, không ví dụ có số. Nội dung:
1. Phương trình tích: $(ax+b)(cx+d)=0$ thì $ax+b=0$ hoặc $cx+d=0$; giải từng phương trình rồi lấy tất cả các nghiệm. Phương trình chưa ở dạng tích thì chuyển vế, đặt nhân tử chung hoặc dùng hằng đẳng thức.
2. Phương trình chứa ẩn ở mẫu: điều kiện xác định là mọi mẫu khác $0$; 4 bước: tìm ĐKXĐ → quy đồng mẫu hai vế rồi khử mẫu → giải phương trình vừa nhận được → đối chiếu ĐKXĐ, kết luận.
3. Giải bài toán bằng cách lập phương trình (3 bước): lập phương trình (chọn ẩn, đặt điều kiện; biểu diễn các đại lượng chưa biết theo ẩn; lập phương trình) → giải phương trình → đối chiếu điều kiện rồi trả lời. Nhắc $t=\dfrac{s}{v}$.
4. Bất đẳng thức: hệ thức dạng $a>b$, $a<b$, $a\ge b$, $a\le b$; tính chất bắc cầu; cộng cùng một số vào hai vế thì giữ chiều; nhân hai vế với số dương thì giữ chiều, với số âm thì đổi chiều.
5. Bất phương trình bậc nhất một ẩn: dạng $ax+b<0$ (hoặc $>$, $\le$, $\ge$) với $a\ne0$; $x_0$ là nghiệm nếu thay vào được khẳng định đúng; giải bằng chuyển vế (đổi dấu hạng tử) và nhân/chia hai vế (số âm thì đổi chiều); kết luận "nghiệm của bất phương trình là …".

## Phần 3 — "mindmap": sơ đồ tư duy HS điền ô trống để tự tóm tắt chương
Dạng JSON: {"caption": "Điền các ô trống để tự tóm tắt chương II", "root": "Chương II", "branches": [{"label": "…", "children": [{"label": "…"}, …]}, …]}. Đúng 3 nhánh: "Phương trình quy về bậc nhất", "Bất đẳng thức", "Bất phương trình bậc nhất"; mỗi nhánh đúng 2 con, mỗi con ngắn (≤ 45 kí tự) và MỖI con có đúng một ô trống. Ô trống viết [[blank:1.8cm]] (hoặc [[blank:2.4cm]] cho cụm chữ), đặt vào chỗ HS cần nhớ (ví dụ: $A\cdot B=0$ thì $A=0$ hoặc …; mọi mẫu … $0$; nhân với số âm thì … chiều; dạng $ax+b<0$ với $a$ …). Ô trống nằm trong công thức thì đặt trong $…$ được: $a[[blank:1.2cm]]0$.

## Phần 4 — "loi_giai": lời giải Bài 1 đến Bài 15 (in ở Sổ tay GV)
''' + CHUNG + "\n\n## Các bài\n" + khoi_bai(ds, dap) + r'''
## Đầu ra JSON
{"opener_text": "...", "concept_blocks": [{"title": "1. ...", "text": "..."}, ... 5 khung], "mindmap": {...}, "loi_giai": [{"label": "Bài 1.", "solution": "..."}, ... đủ 15 bài, label đúng như trên], "ghi_chu": "tự kiểm: đáp số từng bài khớp; nghi ngờ nếu có"}'''


def viec_btvn(dap, ds, mo_ta):
    a, b = ds[0]["label"], ds[-1]["label"]
    return (r'''Bạn viết LỜI GIẢI bài tập về nhà (''' + mo_ta + r''') cho phiếu "Ôn tập chương II" — Đại số lớp 9 (lớp học sinh trung bình yếu, ôn vào 10 Hà Nội), chương II: Phương trình và bất phương trình bậc nhất một ẩn (SGK Toán 9 tập một). Lời giải in ở Sổ tay GV, HS chép theo khi chữa bài. Câu nhận biết thì lời giải ngắn (2–4 dòng mỗi ý).

''' + CHUNG + "\n\n## Các bài\n" + khoi_bai(ds, dap) + r'''
## Đầu ra JSON
{"loi_giai": [{"label": "''' + a + r'''", "solution": "..."}, ... đủ ''' + str(len(ds)) + r''' bài từ ''' + a + " đến " + b
            + r''', label đúng như trên], "ghi_chu": "tự kiểm: đáp số từng bài khớp; nghi ngờ nếu có"}''')


def viec_sua(dap):
    """Thầy chốt 11/12 (NB lệch mức thì thay): lời giải 3 câu NB mới; nhãn = mã ngân hàng."""
    ds = [b for b in D.BAI if b["ma"] in D.MOI]
    k = khoi_bai(ds, dap)
    for b in ds:
        k = k.replace(f"### {b['label']}", f"### {b['ma']}")
    return (r'''Bạn viết LỜI GIẢI ba câu Nhận biết cho phiếu "Ôn tập chương II" — Đại số lớp 9 (lớp học sinh trung bình yếu, ôn vào 10 Hà Nội), chương II: Phương trình và bất phương trình bậc nhất một ẩn. Lời giải in ở Sổ tay GV, ngắn (2–4 dòng mỗi ý), dòng cuối "Vậy …".
''' + CHUNG + "\n\n## Các câu\n" + k + '''
## Đầu ra JSON
{"loi_giai": [{"label": "<mã câu đúng như tiêu đề ###>", "solution": "..."}, ... đủ 3 câu], "ghi_chu": "tự kiểm"}''')


def main():
    dap = D.dap_so()
    if "--sua" in sys.argv:
        v = {"id": D.ID_SUA, "model": MODEL, "files": [], "timeout": "600s", "schema": SCHEMA, "prompt": viec_sua(dap)}
        (REPO / "storage/gemini/hang-doi" / f"{D.ID_SUA}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1),
                                                                         encoding="utf-8")
        print("Đã ghi việc", D.ID_SUA)
        return
    nha = [b for b in D.BAI if b["tier"] == "btvn"]
    viec = {D.ID_LOP: viec_lop(dap),
            D.ID_NB: viec_btvn(dap, [b for b in nha if b["muc"] == "NB"], "phần nhận biết"),
            D.ID_TH: viec_btvn(dap, [b for b in nha if b["muc"] != "NB"], "phần thông hiểu và vận dụng")}
    chi = sys.argv[sys.argv.index("--chi") + 1:] if "--chi" in sys.argv else list(viec)
    hd = REPO / "storage/gemini/hang-doi"
    for id_ in chi:
        v = {"id": id_, "model": MODEL, "files": [], "timeout": "900s", "schema": SCHEMA, "prompt": viec[id_]}
        (hd / f"{id_}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã ghi việc", id_, len(viec[id_]), "ký tự")


if __name__ == "__main__":
    main()
