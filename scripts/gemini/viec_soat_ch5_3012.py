#!/usr/bin/env python3
"""Giao Gemini soát một phiếu chương V (Đường tròn) lớp 9C theo quy trình mới (30/12/2026).

    .venv/bin/python scripts/gemini/viec_soat_ch5_3012.py <k|kt>
    → storage/gemini/hang-doi/ch5-p<k>-soat-3012.json  (đề KT: ch5-kt-soat-3012)

Gói giao: seed JSON, de-goc.txt (đề ngân hàng từng dòng thuyết minh), ảnh trang đề gốc
(sách/SGK theo số trang, đề thi 1–3 trang đầu), PDF HS/BTVN/GV (tho.py render 80 dpi).
Gemini trả lỗi dạng thay chuỗi (cu → moi); Claude tự kiểm rồi mới áp bằng scripts/sua_soat_ch5_3012.py.
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
D = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2"
OUT = REPO / "outputs/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2"
BG = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-05/ban-ghi"
HINH = REPO / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-05/hinh"
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/soat-ch5-3012.json"

P = r'''Bạn là giáo viên Toán THCS dày kinh nghiệm, rất KHÓ TÍNH, SOÁT LỖI một {loai} lớp 9 (SGK Kết nối tri thức, lớp C = học sinh trung bình yếu), chương V Hình học: Đường tròn. KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file.

## File
- {seed}: seed JSON. Khối cần soát: "opener"/"noted"/"para" (trường "text"; noted mở đầu "\textbf{{Ví dụ k.}}" là ví dụ mẫu, có cả lời giải), "problem" (trường "statement", "solution", có thể "options"/"answer"/"figure"/"hints"). [[br]] = xuống dòng; [[fill:…]] = chỗ khoét cho học sinh điền ở bản HS (bản GV hiện đáp án).
- de-goc.txt: từng dòng thuyết minh (mức, trên lớp/BTVN) + đề GỐC trong ngân hàng (mã câu, nguồn, đề). Chữ ngân hàng có thể đã TÓM TẮT hoặc MẤT KÍ HIỆU (số mũ, dấu cung, phân số) ⇒ ảnh trang đề gốc (goc-<mã>-*.png) là nguồn sự thật.
- Ảnh trang PDF đã dựng: *-Phieu-HS-trang-*.png (học sinh, trên lớp), *-Phieu-BTVN-trang-*.png (bài về nhà), *-Dap-an-GV-trang-*.png (bản GV có lời giải). Các .txt cùng tên là chữ trích từ PDF.

## Soát gì (MỌI bài, cả ví dụ, cả trên lớp và BTVN)
1. Đáp án/lời giải ĐÚNG: tự giải lại từng ý. Độ dài cung $l=\dfrac{{\pi R n}}{{180}}$, diện tích quạt $S=\dfrac{{\pi R^2 n}}{{360}}$, vành khuyên $\pi(R^2-r^2)$: tính lại số, kiểm lấy $\pi$ hay $\pi\approx 3{{,}}14$ đúng như đề yêu cầu, làm tròn đúng chữ số đề yêu cầu (đơn vị cm, cm², m²…). Đáp án trắc nghiệm đúng phương án. Chứng minh hình: mỗi bước có căn cứ đúng, suy luận từ giả thiết, kết luận "Vậy …".
2. Đề chép ĐÚNG NGUYÊN VĂN đề gốc (so ảnh): số liệu, giả thiết, kí hiệu, phương án trắc nghiệm, chữ thiếu/thừa. Phiếu ĐƯỢC bỏ bớt ý không dùng, chỉ giữ giả thiết cần cho ý đó, thêm nhãn mức — KHÔNG phải lỗi. Chỉ báo khi số liệu/giả thiết/câu hỏi khác gốc.
3. Lời giải nhịp bài thi, đủ căn cứ, không văn nói, không viết tắt, không dòng nháp/ghi chú cho người soạn; chính tả tiếng Việt; LaTeX ($ cân, \% \& \# phải escape).
4. Luật phiếu: đi hết NB → hết TH → VD; MỘT BÀI MỘT MỨC; bài TH/VD chỉ có đề (không gợi ý, không sơ đồ, không chia ý dẫn bước trong bài học sinh); giàn giáo (điền khuyết, sơ đồ) chỉ ở ví dụ.
5. Câu NB: một bước tư duy, nhắc kiến thức chung, có kết luận, không lặp ý nhau, phục vụ một bài TH/VD trong phiếu, KHÔNG cắt vụn từ một đề bài khác.
6. KIẾN THỨC CHƯA HỌC (rất quan trọng ở chương V): KHÔNG được dùng góc nội tiếp, "góc nội tiếp chắn nửa đường tròn", tứ giác nội tiếp, cung bị chắn của góc nội tiếp (chương IX mới học). Góc vuông khi có đường kính (vd $\widehat{{ACB}}=90^\circ$ vì $AB$ là đường kính) PHẢI chứng minh bằng: $OA=OB=OC$ ⇒ trung tuyến $CO$ bằng nửa cạnh $AB$ ⇒ tam giác $ABC$ vuông tại $C$ — và phải viết lại lí do mỗi lần dùng. Song song (phiếu tiếp tuyến) dùng đường trung bình. Bài đồng dạng: lời giải phải nêu rõ bước tìm hai cặp góc bằng nhau (hoặc góc chung + một cặp góc), có căn cứ.
7. Bài liền nhau cùng lệnh, cùng mức, cùng mạch nên gộp thành một bài a) b) (chỉ ghi vào "de_xuat"); đầu bài có ý mang sao thì nhãn bài không có sao.
8. Ví dụ: ở bản HS ví dụ chỉ in đề; ở bản GV các kết quả/căn cứ quan trọng nằm trong [[fill:…]]; ví dụ trùng cấu hình bài học sinh làm ngay sau thì ghi "de_xuat".
9. Kiến thức cần nhớ: mỗi mục một câu tổng quát ngắn, không ghi sẵn kết quả mà câu NB hỏi, không dùng cùng chữ cái + cùng kết luận với câu NB/ví dụ.
10. KHÔNG nối nhiều ý bằng dấu ";" ở khối lý thuyết, phương pháp, các bước, nhắc lại, lời dặn GV: mỗi công thức/mỗi ý một dòng ([[br]]). ";" trong toạ độ, cặp số, câu văn thường của lời giải thì GIỮ. Báo loại 10 với "cu"/"moi" thay "; " bằng "[[br]]" đúng chỗ (cụm chữ ngắn trong một ý thì dùng dấu phẩy, đừng ngắt máy móc).
11. Trên ảnh PDF: chữ/công thức tràn lề, đè hình, nhãn hình đè nét, hình SAI so với đề (điểm, tiếp tuyến, đường kính, số đo), trang trắng vô ích, đánh số Bài/Hình lệch, lời giải GV tràn chân trang, kí tự lạ.

## Cách báo
Mỗi lỗi một mục trong "loi":
- "label": "Bài k." hoặc "Ví dụ k." hoặc "Kiến thức cần nhớ"/"Khám phá"/"Tổng kết"/"PDF" (đề KT: "Câu k").
- "truong": statement | solution | text | options | answer | figure | pdf.
- "loai": 1..11 theo danh mục trên.
- "nghiem_trong": "cao" (sai toán, sai đề gốc, dùng kiến thức chưa học), "vua" (thiếu căn cứ, chính tả, LaTeX, dấu ;), "thap" (trình bày).
- "mo_ta": tiếng Việt ngắn, NÊU RÕ phép tính kiểm lại (vd "π·6·60/180 = 2π ≈ 6,28 cm, phiếu ghi 6,3").
- "cu": đoạn chữ NGUYÊN VĂN đang có trong seed (đúng từng kí tự sau khi giải mã JSON, đủ dài để duy nhất trong trường đó, tối đa ~300 kí tự). Lỗi chỉ thấy trên PDF hoặc không sửa bằng thay chữ: "cu": "".
- "moi": đoạn thay thế (cùng phạm vi với "cu"). Không chắc cách sửa: "moi": "" và nói rõ trong mo_ta.
Chỉ báo lỗi THẬT, đã tự kiểm. Không góp ý văn phong chung chung. Đổi/bỏ/thêm bài, đổi mức, gộp bài, cân giờ ⇒ chỉ ghi "de_xuat" dạng "Bài k: … ⇒ nên …".
Đầu ra JSON: {{"loi": [...], "de_xuat": [...], "da_soat": ["Ví dụ 1.", "Bài 1.", ...], "ghi_chu": "..."}}
"da_soat" liệt kê MỌI bài/ví dụ bạn đã tự giải lại xong. Gạch chéo ngược trong JSON phải nhân đôi.
'''


def ban_ghi() -> dict:
    idx = {}
    for f in BG.glob("*.json"):
        d = json.loads(f.read_text())
        if isinstance(d, dict):
            d = d.get("ban_ghi") or d.get("rows") or d.get("cau") or next(iter(d.values()))
        for r in d:
            if isinstance(r, dict) and (r.get("id") or r.get("ma")):
                idx[r.get("id") or r.get("ma")] = r
    return idx


def goc(ma: str) -> str:
    return re.sub(r"\.[a-z]$", "", ma.split("/")[0])


def anh_goc(ma: str, r: dict, wd: Path) -> list[Path]:
    ra = []
    h = HINH / f"{ma}.png"
    if h.exists():
        ra.append(h)
    f = r.get("file")
    if not f or not (REPO / f).exists():
        return ra
    m = re.search(r"tr\.(?:PDF )?(\d+)", r.get("nguon", ""))
    if m:
        a = b = int(m.group(1))
    else:
        a, b = 1, 3
    dich = wd / f"goc-{ma}"
    subprocess.run(["pdftoppm", "-r", "80", "-png", "-f", str(a), "-l", str(b), str(REPO / f), str(dich)],
                   check=False, capture_output=True)
    ra += sorted(wd.glob(f"goc-{ma}-*.png"))
    return ra


def lam(k: str) -> str:
    if k == "kt":
        seed = D / "kiem-tra-chuong/de-kiem-tra-chuong-v.json"
        out_dir = OUT / "kiem-tra-chuong/de-kiem-tra-chuong-v-lop-9c-ban-2"
        wd = REPO / "storage/preview/soat-ch1-5-9c-3012/ch5/kt"
        loai = "ĐỀ KIỂM TRA CHƯƠNG 45 phút (chỉ soát mục 1, 2, 3, 6; đề kiểm tra xếp câu như đề thi, không áp mục 4, 5, 7–10)"
        vid = "ch5-kt-soat-3012"
    else:
        seed = Path(glob.glob(str(D / f"phieu-{k}-*.json"))[0])
        out_dir = OUT / seed.stem
        wd = REPO / f"storage/preview/soat-ch1-5-9c-3012/ch5/p{k}"
        loai = "PHIẾU BÀI HỌC (trên lớp + BTVN)"
        vid = f"ch5-p{k}-soat-3012"
    (wd / "anh-goc").mkdir(parents=True, exist_ok=True)
    files = [str(seed.relative_to(REPO)), str((wd / "de-goc.txt").relative_to(REPO))]
    idx = ban_ghi()
    txt = (wd / "de-goc.txt").read_text() + (wd / "seed.txt").read_text()
    mas = sorted({goc(m) for m in re.findall(r"\[([a-z0-9][a-zA-Z0-9.\-/]+)\]", txt)} | {goc(m) for m in re.findall(r'"(?:source_ref|nguon_ma|ma)": "([^"]+)"', seed.read_text())})
    so_anh = 0
    for ma in mas:
        r = idx.get(ma)
        if r is None:
            continue
        for p in anh_goc(ma, r, wd / "anh-goc"):
            files.append(str(p.relative_to(REPO)))
            so_anh += 1
    for pdf in sorted(out_dir.glob("*.pdf")):
        if any(x in pdf.name for x in ("Phieu-HS", "Phieu-BTVN", "Dap-an-GV")) or k == "kt":
            files.append(str(pdf.relative_to(REPO)))
    item = {"type": "object",
            "required": ["label", "truong", "loai", "nghiem_trong", "mo_ta", "cu", "moi"],
            "properties": {x: {"type": "string"} for x in
                           ("label", "truong", "nghiem_trong", "mo_ta", "cu", "moi")} | {"loai": {"type": "integer"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "de_xuat", "da_soat", "ghi_chu"],
                                  "properties": {"loi": {"type": "array", "items": item},
                                                 "de_xuat": {"type": "array", "items": {"type": "string"}},
                                                 "da_soat": {"type": "array", "items": {"type": "string"}},
                                                 "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    viec = {"id": vid, "files": files, "render": True, "dpi": 80, "timeout": "1800s",
            "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.format(seed=seed.name, loai=loai), "meta": {"seed": str(seed.relative_to(REPO))}}
    (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    return f"{vid}: {len(files)} file, {so_anh} ảnh gốc, mã {len(mas)}"


if __name__ == "__main__":
    print(lam(sys.argv[1]))
