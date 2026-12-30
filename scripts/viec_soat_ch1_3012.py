#!/usr/bin/env python3
"""Giao Gemini soát một phiếu chương I lớp 9C theo quy trình mới (30/12/2026).

    .venv/bin/python scripts/viec_soat_ch1_3012.py <k|kt> [hau_to]
    → storage/gemini/hang-doi/ch1-p<k>-soat-3012<hau_to>.json  (đề KT: ch1-kt-soat-3012)
    python3 scripts/gemini/tho.py --mot ch1-p<k>-soat-3012

Gói giao: seed JSON, de-goc.md (đề ngân hàng từng bài theo thuyết minh + chữ trang PDF gốc),
ảnh trang đề gốc (goc-*.png), PDF HS/BTVN/GV mới build (tho.py render 80 dpi).
Claude soát lại từng lỗi rồi mới áp bằng scripts/sua_soat_ch1_3012.py.
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
OUT = REPO / "outputs/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"
NH = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01.json"
BG = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-01/ban-ghi"
HD = REPO / "storage/gemini/hang-doi"
PRE = REPO / "storage/preview/soat-ch1-5-9c-3012/ch1"
SCHEMA = REPO / "scripts/gemini/schema/soat-ch1-3012.json"

P = r'''Bạn là giáo viên Toán THCS dày kinh nghiệm và KHÓ TÍNH, SOÁT LỖI một phiếu học lớp 9C (học sinh trung bình, SGK Kết nối tri thức lớp 9), chương I "Phương trình và hệ hai phương trình bậc nhất hai ẩn". Phiếu: {ten}.
KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file, rồi trả JSON đúng schema.

## File
- {seed}: seed JSON. Khối cần soát: "noted" (trường "text": variant theory = Kiến thức cần nhớ, example = "Ví dụ k." gồm đề + lời giải, note = lời dặn), "para" (text), "opener", "mindmap", "problem" (trường "statement", "solution", "options", "answer"; "tier": onclass = trên lớp, btvn = về nhà; "level": 1 NB, 2 TH, 3 VD). Trong chữ: [[br]] = xuống dòng; [[fill:x]] = chỗ khoét cho HS điền ở bản HS (bản GV in x); [[nguon:…]] = nguồn (ẩn khi in). Các "teacher_note" là lời dặn GV.
- de-goc.md: với từng bài/ví dụ theo thuyết minh: mã câu, nguồn, đề ngân hàng (CÓ THỂ ĐÃ BỊ TÓM TẮT), chữ trích trang PDF đề gốc và tên ảnh trang đề gốc goc-*.png. ẢNH ĐỀ GỐC là nguồn sự thật.
- Ảnh trang PDF đã dựng: *Phieu-HS-trang-*.png (bản HS trên lớp), *Phieu-BTVN-trang-*.png (bài về nhà), *Dap-an-GV-trang-*.png (bản GV có lời giải); .txt cùng tên là chữ trích.

## Checklist (soát MỌI bài, cả ví dụ, cả trên lớp và BTVN)
1. Đáp án/lời giải ĐÚNG: tự giải lại từng ý, so đáp số, đáp án trắc nghiệm ("answer"); điều kiện của ẩn (ẩn là số tự nhiên, $x>0$, ĐKXĐ khi ẩn ở mẫu), đối chiếu điều kiện, đơn vị, câu kết luận "Vậy …". Bài lập hệ: kiểm tra từng phương trình lập ra đúng với đề.
2. Đề chép ĐÚNG NGUYÊN VĂN đề gốc (so seed với ẢNH đề gốc): số liệu, giả thiết, câu hỏi, chữ thiếu/thừa, câu bị viết lại gọn. Phiếu ĐƯỢC PHÉP: bỏ ý không thuộc phiếu và đánh lại số ý, thêm nhãn [NB]/[TH]/[VD], thêm lời dẫn "Giải bài toán bằng cách lập hệ phương trình". Câu NB lí thuyết được tự soạn (không có nguồn). Câu TH/VD có nguồn mà khác đề gốc thì báo, ghi "moi" = đoạn đề gốc chép nguyên văn.
3. Lời giải nhịp đi thi, đủ căn cứ, không văn nói, không viết tắt, không dòng nháp/ghi chú cho người soạn; chính tả tiếng Việt; LaTeX ($ cân, \% \& \# phải escape).
4. Luật 30/11: cả phiếu đi hết NB → hết TH → VD; MỘT BÀI MỘT MỨC (mọi ý cùng mức); bài TH/VD CHỈ CÓ ĐỀ (không gợi ý, không sơ đồ, không chia ý a) b) dẫn bước); giàn giáo (điền khuyết, gợi ý) chỉ ở ví dụ. Mức bài lập hệ có phần trăm: % một lần trên ẩn = TH; hai lớp (vốn + lãi, giảm giá rồi VAT, tăng rồi giảm) = VD; bài làm chung làm riêng luôn là VD.
5. Câu NB: một bước tư duy; hỏi kiến thức chung (định nghĩa, nhận dạng, kiểm tra nghiệm, ĐKXĐ…); KHÔNG cắt vụn bước từ một đề lời văn; có kết luận; không lặp ý với câu NB khác; câu thật ra cần nhiều bước (giải trọn hệ, lập hệ) mà ghi NB là sai mức.
6. Lớp C: dạng không có trong đề thi thật (giữa kì, cuối kì, vào 10 Hà Nội) ⇒ đề xuất bỏ; BTVN không có kiến thức mới chưa dạy trên lớp; không dùng kiến thức ngoài SGK hoặc chưa học.
7. Gộp bài: các bài LIỀN NHAU cùng lệnh, cùng mức, cùng mạch (vd "Giải hệ phương trình") nên là một bài a) b) c) ⇒ chỉ đề xuất. Bài có ý mang sao riêng thì nhãn Bài N không in sao.
8. Ví dụ: ở bản HS, kết luận/đáp số của ví dụ không được in sẵn (phải nằm trong [[fill:…]]); ví dụ trùng cấu hình/chỉ đổi số với bài HS làm ngay sau ⇒ ghi đề xuất.
9. Kiến thức cần nhớ: mỗi mục một câu tổng quát ngắn; KHÔNG ghi sẵn kết quả mà một câu NB hỏi; không cùng chữ cái + cùng kết luận với câu NB/ví dụ.
10. KHÔNG nối ý bằng dấu ";" ở khối lý thuyết, phương pháp, các bước, nhắc lại, lời dặn GV: mỗi công thức/mỗi ý một dòng ([[br]]). Dấu ";" trong cặp nghiệm $(x;y)$, tập hợp, giữa các ý a) b) của đề, câu văn lời giải thì GIỮ. Cụm chữ ngắn trong một ý nối bằng dấu phẩy.
11. Trên ảnh PDF: chữ/công thức tràn lề, chữ đè chữ, trang trắng vô ích, đánh số Bài lệch, lời giải GV tràn chân trang, kí tự lạ.

## Cách báo
Mỗi lỗi một mục trong "loi":
- "label": "Bài k." / "Ví dụ k." / "Câu k." / "Kiến thức cần nhớ" / "Khám phá" / "Tổng kết" / "PDF".
- "truong": statement | solution | options | answer | text | teacher_note | pdf.
- "muc": số mục checklist (1..11).
- "chac_chan": "cao" (chắc chắn sai khách quan, đã tự kiểm) | "thap" (còn nghi).
- "mo_ta": mô tả ngắn bằng tiếng Việt, NÊU RÕ phép tính kiểm lại (vd "thay x=3, y=-4 vào 3x+2y được 1 đúng; phiếu ghi y=4").
- "cu": đoạn chữ NGUYÊN VĂN đang có trong seed (đúng từng kí tự sau khi giải mã JSON, đủ dài để chỉ xuất hiện một lần trong trường đó, ≤ 300 kí tự). Lỗi chỉ thấy trên PDF hoặc chỉ đề xuất: "cu": "".
- "moi": đoạn thay thế cùng phạm vi với "cu" (giữ quy ước LaTeX, [[br]], [[fill:…]]). Không chắc: "moi": "".
Lỗi mục 4, 5, 6, 7 (thay đổi bài/mức/gộp), mục 9 và ví dụ trùng: KHÔNG sửa, ghi vào "de_xuat" dạng "Bài k: … ⇒ nên …".
Chỉ báo lỗi THẬT. Không báo góp ý văn phong khi câu đúng và rõ. "da_soat": liệt kê MỌI bài/ví dụ đã tự giải lại xong.
Đầu ra JSON: {{"loi": [...], "de_xuat": [...], "da_soat": [...], "ghi_chu": "..."}}. Gạch chéo ngược trong JSON phải nhân đôi.
'''


def ban_ghi() -> dict:
    bg = {}
    for f in glob.glob(str(BG / "*.json")):
        for x in json.loads(Path(f).read_text()):
            bg[x["id"]] = x
    return bg


def trang(pdf: str, n: int) -> str:
    r = subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), str(REPO / pdf), "-"],
                       capture_output=True, text=True)
    return r.stdout.strip()


def lam(k: str, hau_to: str = "") -> str:
    bank = {r["ma"]: r for r in json.loads(NH.read_text())["rows"]}
    bg = ban_ghi()
    if k == "kt":
        seed = D / "kiem-tra-chuong/de-kiem-tra-chuong-i.json"
        out = OUT / "kiem-tra-chuong/de-kiem-tra-chuong-i-lop-9c"
        ten = "Đề kiểm tra chương I (90 phút). Chỉ soát mục 1, 2, 3, 6 của checklist (đề thi không theo luật 30/11)"
        refs_rows = json.loads((PRE / "kt" / "refs.json").read_text())  # [{"dang": "Câu k.", "source_refs": [...]}]
        wd = PRE / "kt"
    else:
        seed = next(D.glob(f"phieu-{k}-*.json"))
        out = OUT / seed.stem
        tm = json.loads((D / "thuyet-minh.json").read_text())["phieu"][int(k) - 1]
        ten = tm["title"]
        refs_rows = tm["rows"]
        wd = PRE / f"p{k}"
    (wd / "anh-goc").mkdir(parents=True, exist_ok=True)
    files = [str(seed.relative_to(REPO))]
    md = [f"# Đề gốc — {ten}\n"]
    da = set()
    for r in refs_rows:
        md.append("\n## " + r["dang"].strip()[:400] + f"  [band {r.get('band', '')}]\n")
        for ref in r.get("source_refs", []):
            b, g = bank.get(ref), bg.get(ref)
            if not b or not g:
                md.append(f"- {ref}: KHÔNG có trong ngân hàng\n")
                continue
            m = re.search(r"tr\.PDF (\d+)", b["nguon"])
            n = int(m.group(1)) if m else 1
            pdf = g["file"]
            khoa = (pdf, n)
            ten_anh = f"goc-{Path(pdf).stem[-40:]}-tr{n}.png"
            if khoa not in da:
                da.add(khoa)
                dich = wd / "anh-goc" / ten_anh
                if not dich.exists():
                    subprocess.run(["pdftoppm", "-r", "80", "-png", "-f", str(n), "-l", str(n), "-singlefile",
                                    str(REPO / pdf), str(dich.with_suffix(""))], check=True)
                files.append(str(dich.relative_to(REPO)))
            chu = trang(pdf, n)
            md.append(f"### {ref} — {b['nguon']} — band {b.get('band')}\nẢnh đề gốc: {ten_anh}\n\n"
                      f"Đề ngân hàng:\n{b['de']}\n\nChữ trích trang PDF gốc (có thể lỗi font công thức):\n"
                      f"```\n{chu[:3500]}\n```\n")
    (wd / "de-goc.md").write_text("".join(md))
    files.append(str((wd / "de-goc.md").relative_to(REPO)))
    for loai in ("Phieu-HS", "Phieu-BTVN", "Dap-an-GV"):
        pdfs = list(out.glob(f"*-{loai}.pdf"))
        if pdfs:
            files.append(str(pdfs[0].relative_to(REPO)))
    item = {"type": "object",
            "required": ["label", "truong", "muc", "chac_chan", "mo_ta", "cu", "moi"],
            "properties": {"label": {"type": "string"}, "truong": {"type": "string"}, "muc": {"type": "integer"},
                           "chac_chan": {"type": "string", "enum": ["cao", "thap"]},
                           "mo_ta": {"type": "string"}, "cu": {"type": "string"}, "moi": {"type": "string"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "de_xuat", "da_soat", "ghi_chu"],
                                  "properties": {"loi": {"type": "array", "items": item},
                                                 "de_xuat": {"type": "array", "items": {"type": "string"}},
                                                 "da_soat": {"type": "array", "items": {"type": "string"}},
                                                 "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    vid = f"ch1-{'kt' if k == 'kt' else 'p' + k}-soat-3012{hau_to}"
    viec = {"id": vid, "files": files, "render": True, "dpi": 80, "timeout": "2400s",
            "schema": str(SCHEMA.relative_to(REPO)), "prompt": P.format(ten=ten, seed=seed.name),
            "meta": {"seed": str(seed.relative_to(REPO))}}
    (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    return f"{vid}: {len(files)} file, {len(da)} trang gốc"


if __name__ == "__main__":
    print(lam(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""))
