#!/usr/bin/env python3
"""Giao Gemini soát phiếu ch.IV 9C (Hệ thức lượng trong tam giác vuông) — 30/12/2026, mỗi phiếu một việc.
Dữ liệu: scripts/chuan_bi_soat_ch4_3012.py (khoi.json + anh-goc/).
    .venv/bin/python scripts/gemini/viec_soat_ch4_3012.py 1 2 3 4 kt
    python3 scripts/gemini/tho.py --tien-to ch4- --song-song 2
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HD = REPO / "storage/gemini/hang-doi"
PRE = REPO / "storage/preview/soat-ch1-5-9c-3012/ch4"
OUT = REPO / "outputs/lop-9/hinh-hoc/lop-c/chuong-04-he-thuc-luong-tam-giac-vuong"
SCHEMA = REPO / "scripts/gemini/schema/soat-ch4-3012.json"
TEN = {"1": "Phiếu 1 — Tỉ số lượng giác của góc nhọn", "2": "Phiếu 2 — Hệ thức giữa cạnh và góc, giải tam giác vuông, ứng dụng thực tế",
       "3": "Phiếu 3 — Hệ thức về cạnh và đường cao trong tam giác vuông", "4": "Phiếu 4 — Luyện tập chung, ôn tập chương IV",
       "kt": "Đề kiểm tra chương IV (45 phút) + ma trận và đáp án"}
DIR = {"1": "phieu-1-ti-so-luong-giac-goc-nhon", "2": "phieu-2-he-thuc-canh-va-goc", "3": "phieu-3-he-thuc-duong-cao",
       "4": "phieu-4-luyen-tap-chung-chuong-iv"}

P = r'''Bạn là trưởng nhóm Toán THCS KHÓ TÍNH, soát phiếu Hình học lớp 9C (học sinh yếu–trung bình, SGK Kết nối tri thức), Chương IV "Hệ thức lượng trong tam giác vuông". Phiếu: {ten}.
KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file, rồi trả JSON đúng schema.

## File
- khoi.json: "khoi" = danh sách khối của phiếu theo thứ tự in. Khối "problem": "label" (Bài k. / Câu k.), "tier" (onclass = HS làm trên lớp; btvn = bài về nhà), "level" (1 NB, 2 TH, 3 VD), "statement" (đề), "options"/"answer" (trắc nghiệm), "solution" (lời giải; có thể chứa hình TikZ), "figure" (hình TikZ của đề). Khối khác ("noted"/"opener"): "label" = tiêu đề (lý thuyết, Bẫy, Ghi nhớ) hoặc "Ví dụ k.", trường "text". Quy ước: [[br]] = xuống dòng; [[fill:x]] = chỗ khoét (bản HS để trống, bản GV in x); [[nguon:…]] = nguồn (ẩn ở bản HS). "de_goc_ung_vien": đề gốc ngân hàng ("de_goc" là chữ đã gõ lại, CÓ THỂ ĐÃ TÓM TẮT/SAI), "anh_de_goc" = tên ảnh trang đề gốc (goc-*.png) — ẢNH LÀ CHUẨN.{them_kt}
- goc-*.png: ảnh trang đề gốc. *-Phieu-HS-*.png, *-Phieu-BTVN-*.png, *-Dap-an-GV-*.png (hoặc tên tương tự): ảnh trang PDF đã in.

## Soát MỌI khối (lý thuyết, ví dụ, bài trên lớp, BTVN)
1. Đáp án/lời giải ĐÚNG: tự tính lại MỌI số (tỉ số lượng giác, Pythagore, hệ thức đường cao, giải tam giác vuông); kiểm LÀM TRÒN đúng yêu cầu đề (độ / phút / hàng phần mười / phần trăm / mét), không làm tròn sớm ở bước giữa gây lệch kết quả cuối; đơn vị (cm, m, km/h…) đúng và đủ; câu kết luận "Vậy …" trả lời đúng điều đề hỏi. Trắc nghiệm: "answer" phải là phương án đúng. Bài thực tế (thang, bóng cây, góc nâng, góc hạ, dốc, máy bay, tàu ngầm): đúng góc nào là góc nâng/hạ, đúng cạnh đối/kề.
2. Đề chép ĐÚNG NGUYÊN VĂN đề gốc (so với ẢNH): số liệu, tên điểm, giả thiết (AB < AC…), yêu cầu làm tròn, câu hỏi. Phiếu được phép: chỉ lấy một ý của đề gốc và bỏ chữ "a)", thêm nhãn [NB]/[TH]/[VD], đổi sang trắc nghiệm, đổi "Hình k" theo số hình của phiếu — KHÔNG coi là lỗi. Khối không có đề gốc mà không có cờ ⚠️ thì ghi nhận ở de_xuat (câu tự soạn).
3. Lời giải theo nhịp bài thi: đủ căn cứ ("Xét $\triangle ABC$ vuông tại $A$, ta có …", "(định lí Pythagore)", "(hai góc phụ nhau)"); không văn nói, không viết tắt (cmt, đpcm, MTCT ở lời giải được chấp nhận nếu đã định nghĩa), không dòng nháp ("viết lại", "thử", "à"); chính tả tiếng Việt; LaTeX: $ cân, escape \% \& \#.
4. Luật thứ tự: hết NB → hết TH → VD (riêng trên lớp và riêng BTVN); MỘT BÀI MỘT MỨC (mọi ý cùng mức); bài TH/VD chỉ có đề: không gợi ý, không chia ý dẫn bước, không sơ đồ, không điền khuyết, không hình cho sẵn (HS tự vẽ) — chỉ ví dụ/NB đọc hình mới có hình. Vi phạm ⇒ chỉ ĐỀ XUẤT (cu = moi = "").
5. Câu NB: một bước tư duy; ôn kiến thức chung (định nghĩa, công thức, hai góc phụ nhau, đọc hình, máy tính cầm tay); phục vụ được một bài TH/VD của phiếu; không lặp ý câu NB khác; không cắt vụn một bước của bài lời văn thực tế. Vi phạm ⇒ ĐỀ XUẤT.
6. Kiến thức ngoài SGK lớp 9 KNTT hoặc chưa học (vd định lí sin/cos tổng quát, công thức lượng giác lớp 10, sin² + cos² = 1 nếu SGK chỉ nêu ở dạng bài tập vẫn được) ⇒ ĐỀ XUẤT. BTVN không có kiến thức/cách làm mới chưa dạy trên lớp.
7. Gộp bài: các bài LIỀN NHAU cùng lệnh, cùng mức, cùng mạch (vd ba câu "Dùng máy tính cầm tay, tính …") ⇒ đề xuất gộp thành một bài a) b) c). Bài có ý a) [NB] … thì nhãn đầu bài không cần sao.
8. Ví dụ: ở bản HS ví dụ chỉ in đề; trong lời giải ví dụ (bản GV) kết luận cuối phải nằm trong [[fill:…]]; ví dụ không trùng y nguyên cấu hình/số liệu với bài HS làm ngay sau (chỉ đề xuất).
9. "Kiến thức cần nhớ"/lý thuyết: mỗi mục một câu tổng quát ngắn (+ hình đơn giản kiểu SGK); KHÔNG ghi sẵn kết quả mà một câu NB hỏi; không cùng chữ cái + cùng kết luận với câu NB/ví dụ ⇒ ĐỀ XUẤT.
10. KHÔNG nối nhiều công thức/ý bằng dấu ";" trên một dòng ở lý thuyết, phương pháp, các bước, bẫy, ghi nhớ, nhắc lại ⇒ SỬA: tách thành dòng riêng bằng [[br]] (giữ ";" trong tập hợp, cặp số, toạ độ, câu văn lời giải). Cụm chữ ngắn trong một ý thì nối bằng dấu phẩy, đừng ngắt máy móc.
11. HÌNH TikZ (trong "figure", "tikz", hoặc đầu "solution"/"text"): khớp đề — số đo/độ dài ghi trên hình đúng số đề, góc vuông đặt đúng đỉnh, đúng vị trí góc α, chân đường cao thật vuông góc, nhãn đúng điểm; nhãn chữ không đè nét. Soi ảnh PDF: tràn lề, đè hình, nhãn đè nét, trang trắng vô ích, đánh số Bài/Hình lệch, lời giải GV tràn chân trang, kí tự lạ.

## Báo lỗi
- Chỉ báo lỗi THẬT, có căn cứ; nêu phép tính kiểm lại trong "mo_ta" (vd "tan 40° ≈ 0,8391 ⇒ 12·0,8391 ≈ 10,07, phiếu ghi 10,1"). Không báo khẩu vị văn phong khi câu đúng và rõ.
- Lỗi sửa được bằng thay chữ (mục 1, 2, 3, 8 khoét fill, 10, nhãn hình): "cu" = đoạn CHÉP NGUYÊN VĂN, CHÍNH XÁC từng kí tự từ trường "truong" của khối (sau khi giải mã JSON), đủ dài để chỉ xuất hiện một lần trong trường đó, tối đa ~300 kí tự, KHÔNG chép cả hình TikZ trừ khi lỗi nằm trong TikZ; "moi" = đoạn thay (giữ quy ước LaTeX, [[br]], [[fill:…]]). Lỗi chỉ đề xuất (mục 4, 5, 6, 7, 9) thì cu = moi = "" (hoặc đưa vào "de_xuat").
- "truong": statement | solution | options | answer | text | figure | tikz | pdf. "loai": số mục 1..11. "chac_chan": "cao" nếu chắc chắn sai khách quan, "thap" nếu còn nghi ngờ.
- "de_xuat": mỗi mục dạng "Bài m: … ⇒ nên …". "da_soat": liệt kê MỌI khối đã tự giải/đọc xong. Gạch chéo ngược trong JSON phải nhân đôi.
'''

THEM_KT = ('\n- Việc này là ĐỀ KIỂM TRA (theme de_thi): chỉ soát mục 1, 2, 3, 6 và hình/PDF (mục 11). "dap_an" trong khoi.json là '
           'khối của file ma trận + đáp án (lời giải chi tiết, biểu điểm) — soát đáp án đó đúng với đề (label "Câu k" trong dap_an là '
           'đoạn text của khối; ghi "truong": "text" và "label" là tiêu đề khối dap_an + số câu). Tổng điểm phải là 10.')


def main():
    item = {"type": "object", "required": ["label", "truong", "loai", "mo_ta", "cu", "moi", "chac_chan"],
            "properties": {"label": {"type": "string"}, "truong": {"type": "string"}, "loai": {"type": "integer"},
                           "mo_ta": {"type": "string"}, "cu": {"type": "string"}, "moi": {"type": "string"},
                           "chac_chan": {"type": "string", "enum": ["cao", "thap"]}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "de_xuat", "da_soat", "ghi_chu"], "properties": {
        "loi": {"type": "array", "items": item}, "de_xuat": {"type": "array", "items": {"type": "string"}},
        "da_soat": {"type": "array", "items": {"type": "string"}}, "ghi_chu": {"type": "string"}}},
        ensure_ascii=False, indent=1))
    for k in sys.argv[1:]:
        wd = PRE / ("kt" if k == "kt" else f"p{k}")
        files = [str((wd / "khoi.json").relative_to(REPO))]
        files += [str(f.relative_to(REPO)) for f in sorted((wd / "anh-goc").glob("*.png"))]
        if k == "kt":
            kt = OUT / "kiem-tra-chuong"
            pdfs = [next((kt / "de-kiem-tra-chuong-iv-lop-9c").glob("*-Phieu-HS.pdf")),
                    next((kt / "ma-tran-va-dap-an-kiem-tra-chuong-iv-lop-9c").glob("*-Dap-an-GV.pdf"))]
        else:
            pdfs = [next((OUT / DIR[k]).glob(f"*-{t}.pdf")) for t in ("Phieu-HS", "Phieu-BTVN", "Dap-an-GV")]
        files += [str(p.relative_to(REPO)) for p in pdfs]
        vid = f"ch4-{'kt' if k == 'kt' else 'p' + k}-soat-3012"
        viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "files": files, "render": True, "dpi": 80,
                "timeout": "1800s", "schema": str(SCHEMA.relative_to(REPO)),
                "prompt": P.format(ten=TEN[k], them_kt=THEM_KT if k == "kt" else ""), "meta": {"k": k}}
        (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print("Đã ghi việc", vid, len(files), "file")


main()
