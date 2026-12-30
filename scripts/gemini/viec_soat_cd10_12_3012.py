#!/usr/bin/env python3
"""Giao Gemini soát phiếu CĐ10/11/12 ôn vào 10 lớp 9C (30/12/2026) — mỗi phiếu một việc.
Dữ liệu chuẩn bị bởi scripts/chuan_bi_soat_p10_12_3012.py.
    .venv/bin/python scripts/gemini/viec_soat_cd10_12_3012.py 10 11 12 [--hau-to b]
    python3 scripts/gemini/tho.py --mot cd10-soat-3012
"""
import json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HD = REPO / "storage/gemini/hang-doi"
PRE = REPO / "storage/preview/soat-cd-vao10-3012"
SCHEMA = REPO / "scripts/gemini/schema/soat-cd-vao10-3012-hinh.json"

TEN = {10: "CĐ10 — Vẽ hình và chứng minh bốn điểm cùng thuộc một đường tròn (Câu IV.2a)",
       11: "CĐ11 — Đẳng thức tích và tam giác đồng dạng (Câu IV.2 a, b)",
       12: "CĐ12 — Góc, phân giác, vuông góc, song song, tam giác cân (Câu IV.2 a, b)"}

P = r'''Bạn là giáo viên Toán THCS kiểm định phiếu Hình học ôn thi vào 10 Hà Nội, lớp 9 học sinh yếu–trung bình (SGK Kết nối tri thức). Phiếu: {ten}.
KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file, rồi trả JSON đúng schema.

## File
- khoi.json: danh sách khối của phiếu. Mỗi khối: "label" (Ví dụ k. / Bài k.), "tier" (vi_du = ví dụ GV giảng; onclass = HS làm trên lớp; btvn = bài về nhà), "de_seed" (đề trong phiếu, LaTeX), "loi_giai_seed" (lời giải; chứa hình TikZ đầu lời giải; [[br]] = xuống dòng; [[fill:x]] = chỗ HS điền, bản GV in x), "de_goc_ung_vien" (1–2 đề gốc ngân hàng khớp nhất: "de_goc" chữ OCR, "anh_de_goc" = tên file ảnh trang đề gốc). Ứng viên đầu thường là đề đúng; nếu không khớp thì xét ứng viên hai.
- goc-*.png: ảnh trang đề gốc (để soát chữ OCR mờ/sai).
- Phieu-HS-*.png, Phieu-BTVN-*.png, an-GV-*.png: ảnh các trang PDF đã in (bản học sinh, bài về nhà, đáp án giáo viên).

## Soát từng khối (cả ví dụ, trên lớp, BTVN)
1. Lời giải ĐÚNG toán: tự chứng minh lại; mọi bước suy ra được từ giả thiết hoặc từ bước trước; không vòng quanh; kết luận "Vậy …" đúng điều đề hỏi.
2. Đề chép ĐÚNG đề gốc: so "de_seed" với đề gốc (ảnh là chuẩn, chữ OCR có thể sai): tên điểm, giả thiết (nhọn, AB < AC, nửa đường tròn…), thiếu/thừa giả thiết. Phiếu được phép chỉ lấy một phần ý (vd chỉ ý a, a+b) và bỏ chữ "a)" — KHÔNG coi đó là lỗi. Câu hỏi "Chứng minh tứ giác … nội tiếp" thay cho "bốn điểm cùng thuộc một đường tròn" là tương đương, không phải lỗi.
3. Căn cứ đủ, nhịp đi thi: mỗi kết luận có lí do trong ngoặc, vd "Xét $(O)$: $\widehat{{ABC}} = \widehat{{ADC}}$ (hai góc nội tiếp cùng chắn cung $AC$)", "(giả thiết)", "(tính chất tiếp tuyến)", "(góc nội tiếp chắn nửa đường tròn)"; khi đổi tên góc phải nêu điểm thuộc đoạn/tia. Không văn nói, không viết tắt (cmt, ĐT, TGNT, đpcm…), không dòng nháp ("viết lại", "à", "thử"…). Chính tả tiếng Việt. LaTeX: $ cân, escape \% \& \#.
4. Kiến thức CẤM (ngoài SGK KNTT lớp 9): góc tạo bởi tiếp tuyến và dây cung; chiều ĐẢO của dấu hiệu tứ giác nội tiếp (tứ giác có tổng hai góc đối bằng $180^\circ$ thì nội tiếp; hai đỉnh kề cùng nhìn một cạnh dưới hai góc bằng nhau thì nội tiếp; góc ngoài bằng góc trong đối thì nội tiếp). Chứng minh bốn điểm cùng thuộc đường tròn chỉ được dùng: hai tam giác vuông chung cạnh huyền (trung điểm cạnh huyền cách đều) hoặc cách đều một điểm. Dùng chiều THUẬN (tứ giác nội tiếp ⇒ tổng hai góc đối $180^\circ$, góc nội tiếp cùng chắn cung) là ĐƯỢC.
5. Mức [TH]/[VD] ghi đầu đề hợp lí; thứ tự trong phiếu đi từ dễ đến khó.
6. Ví dụ: ở bản HS, kết luận cuối ("Vậy …") không được in sẵn đáp số/đối tượng cần tìm mà phải là chỗ điền [[fill:…]]; ví dụ không trùng y nguyên cấu hình với bài HS làm ngay sau (chỉ ghi nhận xét, không sửa).
7. HÌNH TikZ trong lời giải: hình khớp đề (đủ điểm, đúng quan hệ: chân đường cao thật vuông góc, điểm nằm trên đường tròn, tiếp tuyến vuông góc bán kính, trung điểm, …) và khớp kết luận; nhãn chữ không đè lên nét vẽ. Soi cả ảnh PDF: chữ/công thức tràn lề, đè hình, trang trắng vô ích, đánh số Bài/Hình lệch, lỗi hiển thị.

## Báo lỗi
- Chỉ báo lỗi THẬT, có căn cứ. Không báo chuyện khẩu vị/văn phong khi câu đúng và rõ.
- Với lỗi sửa được bằng thay chữ: "cu" là một đoạn CHÉP NGUYÊN VĂN, CHÍNH XÁC từng kí tự từ "de_seed" hoặc "loi_giai_seed" (đủ dài để chỉ xuất hiện một lần, KHÔNG chép cả hình TikZ trừ khi lỗi nằm trong TikZ), "moi" là đoạn thay thế (giữ quy ước LaTeX, [[br]], [[fill:…]] như seed). Lỗi chỉ đề xuất (đổi bài, đổi mức, ví dụ trùng, cách dạy) thì "cu" = "" và "moi" = "".
- "truong": "de" hoặc "loi_giai". "chac_chan": "cao" nếu chắc chắn sai khách quan, "thap" nếu còn nghi ngờ (ảnh mờ, cách hiểu khác).
- Mọi chuỗi là JSON hợp lệ: gạch chéo ngược phải nhân đôi (\\widehat). 
- "ghi_chu": tóm tắt ngắn những gì đã soát, khối nào sạch.
'''


P2 = r"""

## LƯỢT 2 — CHỈ SOÁT TOÁN (không có ảnh PDF; bỏ qua mục 6–7 phần trình bày PDF và nhãn hình)
Lượt 1 đã soát lướt. Lượt này đọc CHẬM từng dòng lời giải của TỪNG khối, tự chứng minh lại từng bước:
- Mỗi dòng "Xét …", "⇒ …": kết luận có thật sự suy ra từ dòng trước/giả thiết không? Cặp góc bằng nhau có đúng "cùng chắn" một cung không (kiểm tra hai đỉnh góc cùng phía, đúng tên cung)? Tam giác đồng dạng có viết ĐÚNG thứ tự đỉnh tương ứng không? Tỉ số suy ra từ đồng dạng có đúng cặp cạnh tương ứng không? Đẳng thức tích cuối cùng có đúng là đẳng thức đề hỏi không?
- Điểm có thuộc đoạn/tia như lời giải nói không (đổi tên góc phải đúng)? Góc "kề bù", "đối đỉnh", "cùng phụ" có đúng không?
- Có dùng kiến thức cấm (mục 4) không, kể cả trong "Kiến thức cần nhớ"/ví dụ? Có ngầm dùng điều chưa chứng minh không?
- Đề chép có thiếu/thừa giả thiết so với ảnh đề gốc không (kể cả chữ "nhọn", "AB < AC", "cung nhỏ/lớn")?
Chỉ báo lỗi chắc chắn; mỗi lỗi chỉ rõ dòng sai và vì sao.
"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    hau = ""
    if "--hau-to" in sys.argv:
        hau = "-" + sys.argv[sys.argv.index("--hau-to") + 1]
        args = [a for a in args if a != hau[1:]]
    item = {"type": "object", "required": ["label", "loai", "truong", "mo_ta", "cu", "moi", "chac_chan"],
            "properties": {"label": {"type": "string"},
                           "loai": {"type": "string", "enum": ["dap_an", "chep_de", "can_cu", "chinh_ta", "latex",
                                                              "muc_do", "kien_thuc_cam", "vi_du", "hinh", "trinh_bay_pdf"]},
                           "truong": {"type": "string"}, "mo_ta": {"type": "string"},
                           "cu": {"type": "string"}, "moi": {"type": "string"},
                           "chac_chan": {"type": "string", "enum": ["cao", "thap"]}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "ghi_chu"], "properties": {
        "loi": {"type": "array", "items": item}, "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    for n in map(int, args):
        p = PRE / f"p{n}"
        files = [str((p / "khoi.json").relative_to(REPO))]
        files += [str(f.relative_to(REPO)) for f in sorted((p / "anh-goc").glob("*.png"))]
        files += [str(f.relative_to(REPO)) for f in sorted((p / "anh-pdf").glob("*.png"))]
        if "--toan" in sys.argv:
            # lượt 2: chỉ soát toán + căn cứ + chép đề, không ảnh PDF, effort cao
            files = [f for f in files if "/anh-pdf/" not in f]
        vid = f"cd{n}-soat-3012{hau}"
        viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "files": files, "timeout": "1500s",
                "schema": str(SCHEMA.relative_to(REPO)), "prompt": P.format(ten=TEN[n]) + (P2 if "--toan" in sys.argv else ""),
                "meta": {"seed_n": n}}
        if "--toan" in sys.argv:
            pass  # hydrogen-medium không nhận --effort
        (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print("Đã ghi việc", vid, len(files), "file")


main()
