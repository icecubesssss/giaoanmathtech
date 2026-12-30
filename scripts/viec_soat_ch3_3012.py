#!/usr/bin/env python3
"""Giao Gemini soát phiếu ch.III lớp 9C (căn bậc hai, căn bậc ba) theo quy trình mới 30/12/2026.

    .venv/bin/python scripts/viec_soat_ch3_3012.py 1 2 3 4 kt [--hau-to b]
    python3 scripts/gemini/tho.py --tien-to ch3- --song-song 2
Mỗi phiếu một việc ch3-p<k>-soat-3012 (đề KT: ch3-kt-soat-3012). Gói: seed JSON, de-goc.md (đề ngân hàng
theo từng dòng thuyết minh), PDF HS/BTVN/GV (tho.py render 80 dpi). Claude soát lại từng lỗi rồi mới sửa
bằng scripts/sua_soat_ch3_3012.py.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
OUT = REPO / "outputs/lop-9/dai-so/lop-c/chuong-03-can-bac-hai-can-bac-ba"
NH = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-03.json"
HD = REPO / "storage/gemini/hang-doi"
PRE = REPO / "storage/preview/soat-ch1-5-9c-3012/ch3"
SCHEMA = REPO / "scripts/gemini/schema/soat-ch1-5-9c-3012.json"

P = r'''Bạn là giáo viên Toán THCS dày kinh nghiệm, KHÓ TÍNH, SOÁT LỖI một phiếu học lớp 9 (SGK Kết nối tri thức, lớp C = học sinh yếu–trung bình), chương III Căn bậc hai và căn bậc ba. Phiếu: {ten}. KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file.

## File
- {seed}: seed JSON của phiếu. Khối cần soát: "opener"/"noted"/"para" (trường "text"; "noted" variant "theory" = Kiến thức cần nhớ, "note" = Nhắc lại, "example" = Ví dụ k., "tip" = lưu ý), "problem" (trường "statement", "solution"; "tier": onclass = trên lớp, btvn = bài về nhà; "level" 1 NB, 2 TH, 3 VD). Trong chữ: [[br]] = xuống dòng; [[fill:…]] = chỗ khoét cho HS điền ở bản HS (bản GV hiện đáp án); [[nguon:…]] = nguồn ẩn, không in.
- de-goc.md: đề GỐC trong ngân hàng theo từng dòng thuyết minh (mã câu, nguồn, đề). Chữ ngân hàng là OCR, có thể đã tóm tắt.
- Ảnh trang PDF đã dựng (bản cũ): *-Phieu-HS-trang-*.png, *-Phieu-BTVN-trang-*.png, *-Dap-an-GV-trang-*.png.

## Soát gì (MỌI bài, cả ví dụ, trên lớp và BTVN)
1. Đáp án/lời giải ĐÚNG: tự giải lại từng ý. Rút gọn biểu thức chứa căn: kiểm ĐIỀU KIỆN XÁC ĐỊNH (biểu thức dưới căn ≥ 0, mẫu ≠ 0, cả mẫu sau khi phân tích như $x-4=(\sqrt x-2)(\sqrt x+2)$ ⇒ $x\ne 4$), kết quả rút gọn (thay thử 2–3 giá trị x thoả ĐKXĐ vào biểu thức GỐC và kết quả rồi so), câu phụ (so sánh, bất phương trình: đối chiếu ĐKXĐ, nghiệm cuối có loại giá trị bị cấm không), tìm x nguyên, phương trình chứa căn (điều kiện, thử lại nghiệm), $\sqrt{{A^2}}=|A|$ (xét dấu đúng), căn bậc ba. Câu kết luận "Vậy …" đúng điều đề hỏi.
2. Đề chép ĐÚNG nguồn: so với de-goc.md: số liệu, biểu thức, ĐKXĐ, câu hỏi. Phiếu ĐƯỢC PHÉP tách ý, bỏ ý, đổi định dạng trắc nghiệm/Đúng-Sai, thêm nhãn [NB]/[TH]/[VD], gộp nhiều bài cùng lệnh thành ý a) b) c) — KHÔNG phải lỗi. Chỉ báo khi số liệu/biểu thức/điều kiện/câu hỏi khác gốc. Chữ ngân hàng tóm tắt/OCR mơ hồ ⇒ "nghiem_trong": "thap" và ghi "cần soát đề gốc".
3. Lời giải nhịp bài thi, đủ căn cứ, không văn nói, không viết tắt (ĐKXĐ được chấp nhận), không dòng nháp/ghi chú cho người soạn ("viết lại", "thử", "à"); chính tả tiếng Việt; LaTeX ($ cân, \% \& \# phải escape).
4. Thứ tự hết NB → hết TH → VD; MỘT BÀI MỘT MỨC (mọi ý cùng mức); bài TH/VD chỉ có đề, không gợi ý/không chia ý dẫn bước.
5. Câu NB: một bước tư duy, hỏi kiến thức chung, có kết luận, không lặp ý với câu NB khác; câu thật ra là TH (nối hai kiến thức, kỹ thuật của dạng TH) ⇒ báo.
6. Lớp C: dạng không có trong đề thi thật (đề kiểm tra/thi vào 10) ⇒ đề xuất bỏ; BTVN không có kiến thức/cách làm mới chưa dạy trên lớp.
7. Bài LIỀN NHAU cùng lệnh, cùng mức, cùng mạch mà chưa gộp ⇒ đề xuất gộp. Bài có ý a) [NB] b) [NB] thì đầu bài không ghi sao.
8. Ví dụ: ở bản HS, kết luận/đáp số ví dụ có bị in sẵn không (phải ở [[fill:…]] hoặc chỉ bản GV); ví dụ trùng y nguyên cấu hình bài HS làm ngay sau.
9. Kiến thức cần nhớ: mỗi mục một câu tổng quát ngắn; KHÔNG ghi sẵn kết quả mà một câu NB hỏi.
10. KHÔNG nối nhiều ý/công thức bằng dấu ";" trên một dòng ở khối lý thuyết, nhắc lại, phương pháp, các bước, lưu ý, lời dặn GV ⇒ phải xuống dòng [[br]], mỗi ý một dòng. Dấu ";" trong tập hợp $\{{1; 4\}}$, cặp số $(x; y)$, giữa các số liệt kê trong ĐỀ bài (vd "$\sqrt{{18}}$; $\sqrt{{45}}$" trong đề), hay câu văn lời giải thì GIỮ, KHÔNG báo. Cụm chữ ngắn trong cùng một ý nối bằng dấu phẩy. Với lỗi mục 10: "cu" = đoạn nguyên văn, "moi" = đoạn đã thay "; " bằng "[[br]]" (hoặc ".[[br]]"), giữ nguyên mọi kí tự khác.
11. Trên ảnh PDF: tràn lề, chữ đè, trang trắng vô ích, đánh số Bài lệch, lời giải GV tràn chân trang, kí tự lạ.

## Cách báo
Mỗi lỗi một mục trong "loi":
- "label": "Bài k." / "Ví dụ k." / "Câu k." / "Khám phá" / "Kiến thức cần nhớ" / "Nhắc lại" / "Lưu ý" / "PDF".
- "truong": statement | solution | text | pdf.
- "loai": 1..11 theo danh mục trên.
- "nghiem_trong": "cao" (sai toán, sai đề gốc), "vua" (thiếu căn cứ, chính tả, LaTeX, dấu ;), "thap" (trình bày, nghi ngờ).
- "mo_ta": mô tả ngắn tiếng Việt, NÊU RÕ phép kiểm (vd "thay x=4: gốc = 1/3, kết quả phiếu = 1/2").
- "cu": đoạn chữ NGUYÊN VĂN đang có trong seed (đúng từng kí tự sau khi giải mã JSON, đủ dài để duy nhất trong trường đó, tối đa ~300 kí tự). Lỗi chỉ đề xuất (mục 4–7, 9, đổi bài) hoặc chỉ thấy trên PDF: "cu": "".
- "moi": đoạn thay thế. Không chắc cách sửa: "moi": "" và nói trong mo_ta.
Chỉ báo lỗi THẬT, đã tự kiểm. Không góp ý văn phong chung chung. Đề xuất đổi bài/đổi mức/gộp/bỏ ghi vào "de_xuat" dạng "Bài k: … ⇒ nên …".
Đầu ra JSON: {{"loi": [...], "de_xuat": [...], "da_soat": ["Ví dụ 1.", "Bài 1.", ...], "ghi_chu": "..."}}. "da_soat" liệt kê MỌI bài/ví dụ đã tự giải lại xong. Gạch chéo ngược trong JSON phải nhân đôi.
'''

PKT = r'''

## RIÊNG ĐỀ KIỂM TRA
Đây là ĐỀ KIỂM TRA chương (xếp câu như đề thi thật, KHÔNG áp mục 4, 5, 7, 8, 9, 10). File ma-tran-va-dap-an-*.json chứa ma trận + đáp án + biểu điểm: soát đáp án từng câu (mục 1), đề chép đúng nguồn (mục 2), trình bày/LaTeX (mục 3), câu ngoài dạng đề thi lớp C (mục 6), tổng điểm 10, điểm từng câu khớp giữa đề và đáp án.
'''


def de_goc(code_idx: int | None, wd: Path) -> Path:
    tm = json.loads((D / "thuyet-minh.json").read_text())
    nh = {r["ma"]: r for r in json.loads(NH.read_text())["rows"]}
    md = []
    phs = tm["phieu"] if code_idx is None else [tm["phieu"][code_idx]]
    for ph in phs:
        md.append(f"# {ph.get('code', '')} — {ph.get('title', '')}\n")
        for r in ph["rows"]:
            md.append(f"\n## Dòng TM {r.get('stt')} [{r.get('band')}] {r.get('dang', '').strip()}\n")
            for ref in r.get("source_refs", []):
                b = nh.get(ref)
                md.append(f"### {ref} — {b.get('nguon', '') if b else 'KHÔNG có trong ngân hàng'}\n{b['de'] if b else ''}\n")
    f = wd / "de-goc.md"
    f.write_text("".join(md))
    return f


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    hau = ""
    if "--hau-to" in sys.argv:
        hau = "-" + sys.argv[sys.argv.index("--hau-to") + 1]
        args = [a for a in args if a != hau[1:]]
    item = {"type": "object", "required": ["label", "truong", "loai", "nghiem_trong", "mo_ta", "cu", "moi"],
            "properties": {k: {"type": "string"} for k in ("label", "truong", "nghiem_trong", "mo_ta", "cu", "moi")}
            | {"loai": {"type": "integer"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "de_xuat", "da_soat", "ghi_chu"],
                                  "properties": {"loi": {"type": "array", "items": item},
                                                 "de_xuat": {"type": "array", "items": {"type": "string"}},
                                                 "da_soat": {"type": "array", "items": {"type": "string"}},
                                                 "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    for a in args:
        if a == "kt":
            wd = PRE / "kt"
            wd.mkdir(parents=True, exist_ok=True)
            seeds = [D / "kiem-tra-chuong/de-kiem-tra-chuong-iii.json", D / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-iii.json"]
            files = [str(s.relative_to(REPO)) for s in seeds]
            files.append(str(de_goc(None, wd).relative_to(REPO)))
            files += [str(p.relative_to(REPO)) for p in sorted((OUT / "kiem-tra-chuong").glob("*/*.pdf"))]
            vid, ten, prompt = f"ch3-kt-soat-3012{hau}", "Đề kiểm tra chương III (90 phút)", None
            prompt = P.format(ten=ten, seed=seeds[0].name) + PKT
        else:
            k = int(a)
            wd = PRE / f"p{k}"
            wd.mkdir(parents=True, exist_ok=True)
            seed = next(D.glob(f"phieu-{k}-*.json"))
            files = [str(seed.relative_to(REPO)), str(de_goc(k - 1, wd).relative_to(REPO))]
            files += [str(p.relative_to(REPO)) for p in sorted((OUT / seed.stem).glob("*.pdf")) if "Slide" not in p.name]
            ten = json.loads(seed.read_text())["title"]
            vid = f"ch3-p{k}-soat-3012{hau}"
            prompt = P.format(ten=ten, seed=seed.name)
        viec = {"id": vid, "files": files, "render": True, "dpi": 80, "timeout": "1800s",
                "schema": str(SCHEMA.relative_to(REPO)), "prompt": prompt, "meta": {"chuong": 3, "phieu": a}}
        (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
        print("Đã ghi việc", vid, len(files), "file")


if __name__ == "__main__":
    main()
