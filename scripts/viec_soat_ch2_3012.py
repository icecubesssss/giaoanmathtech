#!/usr/bin/env python3
"""Giao Gemini soát một phiếu chương II 9C theo quy trình mới (30/12/2026) — mỗi phiếu một việc.

    .venv/bin/python scripts/viec_soat_ch2_3012.py 1 2 3 4 kt [--hau-to b]
    → storage/gemini/hang-doi/ch2-p<k>-soat-3012.json (đề KT: ch2-kt-soat-3012)
    python3 scripts/gemini/tho.py --tien-to ch2- --song-song 2

Gói giao: seed JSON, de-goc.md (theo khung chương: mỗi bài một dòng, mã câu, đề ngân hàng, nguồn, tên ảnh),
ảnh trang đề gốc (pdftoppm 80 dpi trang tr.PDF; SGK lớp 6–8 ngoài ngân hàng: trang in p..p+2),
PDF HS/BTVN/GV vừa build 30/12 (tho.py render 80 dpi). Gemini trả lỗi dạng thay chuỗi (cu → moi);
Claude tự kiểm từng lỗi rồi áp bằng scripts/sua_soat_ch2_3012.py.
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import khung_ch2_9c_luat_30_11 as K  # noqa: E402  (chỉ đọc PHIEU, DE_KT)

CH = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
OUT = REPO / "outputs/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
BG = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02/ban-ghi"
HD = REPO / "storage/gemini/hang-doi"
PRE = REPO / "storage/preview/soat-ch1-5-9c-3012/ch2"
SCHEMA = REPO / "scripts/gemini/schema/soat-ch2-3012.json"
SACH = {"CD": "cd", "CTST": "ctst"}

P = r'''Bạn là giáo viên Toán THCS dày kinh nghiệm, KHÓ TÍNH, SOÁT LỖI một phiếu học lớp 9C (học sinh yếu–trung bình, SGK Kết nối tri thức), chương II Đại số: phương trình quy về phương trình bậc nhất một ẩn, bất đẳng thức, bất phương trình bậc nhất một ẩn. Phiếu: {ten}.
KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc bằng read_file, rồi trả JSON đúng schema.

## File
- {seed}: seed JSON. Khối cần soát: "opener"/"noted"/"para" (trường "text"; "Ví dụ k." nằm ở noted variant example), "problem" (trường "statement", "solution", "options", "answer"). [[br]] = xuống dòng; [[fill:…]] = chỗ khoét HS điền ở bản HS (bản GV hiện đáp án); [[nguon:…]] = nguồn (không in ở bản HS); "tier": onclass = trên lớp, btvn = bài về nhà. Nhãn [NB]/[TH]/[VD] đầu đề hoặc đầu ý là mức.
- de-goc.md: KHUNG phiếu: theo thứ tự, mỗi dòng một bài/ví dụ (mã câu ngân hàng, mức, mô tả, đáp số khung), kèm ĐỀ GỐC ngân hàng (có thể đã tóm tắt hoặc OCR sai) và tên ẢNH trang đề gốc (goc-*.png). ẢNH ĐỀ GỐC là nguồn sự thật. Một bài gộp a) b) c) ứng với nhiều dòng khung liền nhau.
- goc-*.png: ảnh trang đề gốc. Với SGK lớp 6–8 (mã "ngoai:…") có 3 trang liền nhau quanh số trang in, tự tìm đúng bài.
- *-Phieu-HS-trang-*.png (HS trên lớp), *-Phieu-BTVN-trang-*.png (bài về nhà), *-Dap-an-GV-trang-*.png (GV có lời giải). File .txt cùng tên là chữ trích từ PDF.
{them}
## Soát gì (MỌI bài, cả ví dụ, cả trên lớp và BTVN)
1. Đáp án/lời giải ĐÚNG: tự giải lại từng ý; điều kiện xác định, đối chiếu điều kiện (loại nghiệm), điều kiện của ẩn trong bài lời văn (số nguyên dương…), đơn vị, câu kết luận "Vậy …" đúng điều đề hỏi; trắc nghiệm: "answer" khớp phương án đúng, Đúng/Sai khớp. Nhân/chia hai vế BPT với số âm phải đổi chiều. Ghi rõ phép tính kiểm lại.
2. Đề chép ĐÚNG NGUYÊN VĂN đề gốc (so ẢNH): số liệu, dấu, hệ số, giả thiết, câu hỏi, chữ thiếu/thừa. Phiếu ĐƯỢC PHÉP: chỉ lấy một phần ý, đánh lại a) b), gộp nhiều đề cùng lệnh thành một bài a) b) c), đổi sang trắc nghiệm/Đúng-Sai giữ lời và số, thêm nhãn mức — KHÔNG phải lỗi. Chỉ báo khi số liệu/biểu thức/điều kiện/câu hỏi/lời khác gốc. Bài không có đề gốc và không có cờ ⚠️ trong nguồn ⇒ ghi vào "de_xuat" (tự soạn chưa gắn cờ).
3. Lời giải nhịp bài thi: đủ căn cứ, không văn nói, không viết tắt (ĐKXĐ, MTC được chấp nhận), không dòng nháp/ghi chú cho người soạn ("viết lại", "à", "thử lại", "kiểm tra:"…); chính tả tiếng Việt; LaTeX ($ cân, \% \& \# phải escape, lệnh đúng).
4. Luật xếp bài: đi hết NB → hết TH → VD (riêng trên lớp và riêng BTVN); MỘT BÀI MỘT MỨC (mọi ý cùng mức); bài TH/VD CHỈ CÓ ĐỀ: không gợi ý, không câu hỏi dẫn, không chia ý dẫn bước, không điền khuyết (giàn giáo chỉ ở ví dụ). Vi phạm ⇒ "de_xuat".
5. Câu NB: một bước TƯ DUY (nhớ/áp một kiến thức; phép tính quen tay theo sau thì vẫn NB; nối hai kiến thức, phát hiện cách biến đổi, hay chính là kỹ thuật của dạng TH như đưa về phương trình tích, giải phương trình chứa ẩn ở mẫu thì KHÔNG phải NB); phục vụ được một bài TH/VD trong phiếu; có kết luận; không lặp ý câu NB khác; hỏi kiến thức chung, KHÔNG cắt vụn từ một đề lời văn (vd "gọi x… thì điều kiện…" của một bài toán cụ thể). Vi phạm ⇒ "de_xuat".
6. Lớp C: câu/dạng không có trong đề thi thật (chứng minh bất đẳng thức bình phương, xét hiệu, Cauchy, cực trị…) ⇒ "de_xuat" bỏ. BTVN không dùng kiến thức/cách làm chưa dạy trên lớp. Không dùng kiến thức ngoài SGK (trục số biểu diễn tập nghiệm không dạy).
7. Gộp bài (Thầy chốt 12/12): các bài tự luận LIỀN NHAU, cùng lệnh (vd "Giải phương trình…"), cùng mức, cùng mạch ⇒ phải là MỘT bài a) b) c), đầu bài không ghi sao/nhãn mức, nhãn mức ở từng ý. Chưa gộp ⇒ "de_xuat". Đầu bài gộp còn ghi [NB]/[TH] ⇒ lỗi sửa được.
8. Ví dụ: ở bản HS (ảnh Phieu-HS) kết luận/đáp số của ví dụ có bị in sẵn không; ví dụ có trùng cấu hình (chỉ đổi số) với bài HS làm ngay sau không ⇒ "de_xuat".
9. "Kiến thức cần nhớ" (noted variant theory): mỗi mục một câu tổng quát ngắn; KHÔNG ghi sẵn kết quả mà một câu NB hỏi; không cùng chữ cái + cùng kết luận với NB/ví dụ ⇒ "de_xuat".
10. KHÔNG nối nhiều ý/công thức bằng dấu ";" trên một dòng ở khối lý thuyết, phương pháp, các bước, nhắc lại, lời dặn GV: mỗi công thức/mỗi ý một dòng ([[br]]). Dấu ";" trong tập hợp $\{{1; 4\}}$, cặp nghiệm, nghiệm liệt kê trong phương án trắc nghiệm, hay câu văn thường của lời giải thì GIỮ. Cụm chữ ngắn trong một ý thì nối bằng dấu phẩy, đừng ngắt máy móc. Lỗi này sửa được: "cu" là đoạn có ";", "moi" thay bằng [[br]] (giữ ký hiệu đầu dòng như $\bullet$\; nếu các dòng khác có).
11. Trên ảnh PDF: chữ/công thức tràn lề, đè hình, hình sai so với đề, trang trắng vô ích, đánh số Bài/Hình lệch, lời giải GV tràn chân trang, kí tự lạ.

## Cách báo
Mỗi lỗi một mục trong "loi":
- "label": "Bài k." / "Ví dụ k." / "Câu k." / "Khám phá" / "Kiến thức cần nhớ" / "Nhắc lại" / "PDF".
- "truong": statement | solution | text | options | answer | pdf.
- "loai": số mục 1..11 ở trên.
- "nghiem_trong": "cao" (sai toán, sai đề gốc), "vua" (thiếu căn cứ, chính tả, LaTeX, dấu ;), "thap" (trình bày).
- "mo_ta": tiếng Việt, NÊU RÕ phép tính kiểm lại / chữ trong ảnh đề gốc.
- "cu": đoạn chữ NGUYÊN VĂN đang có trong seed (đúng từng kí tự sau khi giải mã JSON, đủ dài để DUY NHẤT trong trường đó, tối đa ~300 kí tự). Lỗi chỉ thấy trên PDF hoặc không sửa bằng thay chữ: "cu": "".
- "moi": đoạn thay thế cùng phạm vi "cu" (giữ quy ước LaTeX, [[br]], [[fill:…]], \hspace*{{1.4em}} như seed). Không chắc: "moi": "" và nói trong mo_ta.
Chỉ báo lỗi THẬT, đã tự kiểm; không góp ý văn phong chung chung. Vi phạm mục 4–9 (đổi/bỏ/gộp bài, đổi mức, cách dạy) ghi vào "de_xuat" dạng "Bài m: … ⇒ nên …".
Đầu ra JSON: {{"loi": [...], "de_xuat": [...], "da_soat": ["Ví dụ 1.", "Bài 1.", ...], "ghi_chu": "..."}}. "da_soat" liệt kê MỌI bài/ví dụ đã tự giải lại xong. Gạch chéo ngược trong JSON phải nhân đôi.
'''

THEM_KT = """- ma-tran-*.json: seed ma trận + đáp án chi tiết (barem) của đề kiểm tra. Đây là ĐỀ KIỂM TRA (xếp câu như đề thi): CHỈ soát mục 1, 2, 3, 6; thêm: barem cộng đúng tổng điểm từng câu và tổng 10 điểm; đáp án ma trận khớp lời giải đề.
"""


def ban_ghi() -> dict:
    d = {}
    for f in glob.glob(str(BG / "*.json")):
        for r in json.loads(Path(f).read_text()):
            d[r["id"]] = r
    return d


def anh(pdf: Path, trang: int, dich: Path) -> str | None:
    ten = f"goc-{pdf.stem[:60]}-tr{trang:03d}"
    png = dich / f"{ten}.png"
    if not png.exists():
        subprocess.run(["pdftoppm", "-r", "80", "-f", str(trang), "-l", str(trang), "-png", "-singlefile",
                        str(pdf), str(dich / ten)], check=False, capture_output=True)
    return png.name if png.exists() else None


def lam(k: str, hau: str) -> str:
    bg = ban_ghi()
    wd = PRE / (f"p{k}" if k != "kt" else "kt")
    goc_dir = wd / "anh-goc"
    goc_dir.mkdir(parents=True, exist_ok=True)
    if k == "kt":
        seed = CH / "kiem-tra-chuong/de-kiem-tra-chuong-ii.json"
        mt = CH / "kiem-tra-chuong/ma-tran-va-dap-an-kiem-tra-chuong-ii.json"
        dong = [("Câu", c[1], c[2], f"{c[0]} — {c[3]} điểm — {c[5]}") for c in K.DE_KT]
        ten = "Đề kiểm tra chương II (90 phút)"
        pdfs = sorted((OUT / "kiem-tra-chuong").glob("*/*-Phieu-HS.pdf")) + \
            sorted((OUT / "kiem-tra-chuong").glob("*/*-Dap-an-GV.pdf"))
        pdfs = [p for p in pdfs if "Ma-tran" not in p.name or "Dap-an" in p.name]
        files = [str(seed.relative_to(REPO)), str(mt.relative_to(REPO))]
    else:
        p = K.PHIEU[int(k) - 1]
        seed = next(CH.glob(f"phieu-{k}-*.json"))
        dong = [(f"{'lớp' if doan == 'lop' else 'BTVN'} {x[0]}", x[1], x[2], f"{x[3]} ý — {x[4]}")
                for doan in ("lop", "btvn") for x in p[doan]]
        ten = p["ten"]
        thu = next(d for d in OUT.iterdir() if d.name == seed.stem)
        pdfs = [next(thu.glob(f"*-{l}.pdf")) for l in ("Phieu-HS", "Phieu-BTVN", "Dap-an-GV")]
        files = [str(seed.relative_to(REPO))]
    md = [f"# Khung + đề gốc — {ten}\n\nThứ tự đúng như khung chương (trên lớp rồi BTVN). Cột: loại dòng | mã câu | mức | ghi chú khung.\n"]
    anh_ds: list[str] = []
    for loai, ma, muc, ghi in dong:
        md.append(f"\n## {loai} · `{ma}` · {muc}\n{ghi}\n")
        if ma.startswith("ngoai:"):
            m = re.search(r"SGK (CD|CTST) (\d) tập (\d) tr\.(\d+)", ma)
            if m:
                pdf = REPO / f"inputs/refs/sgk/lop-{m[2]}/sgk-toan-{m[2]}-tap-{m[3]}-{SACH[m[1]]}.pdf"
                tr = int(m[4])
                ten_anh = [a for t in range(tr, tr + 3) if (a := anh(pdf, t, goc_dir))]
                anh_ds += ten_anh
                md.append(f"Ngoài ngân hàng ({ma[6:]}). Ảnh SGK (trang PDF {tr}–{tr + 2}): {', '.join(ten_anh)}\n")
            else:
                md.append(f"Ngoài ngân hàng, không có ảnh: {ma[6:]}\n")
            continue
        r = bg.get(ma.split("/")[0])
        if not r:
            md.append("KHÔNG có trong ngân hàng.\n")
            continue
        m = re.search(r"tr\.PDF (\d+)", r["nguon"])
        a = anh(REPO / r["file"], int(m[1]), goc_dir) if m and (REPO / r["file"]).exists() else None
        if a:
            anh_ds.append(a)
        md.append(f"Nguồn: {r['nguon']}\nẢnh đề gốc: {a or 'không có'}\n\nĐề ngân hàng:\n{r['de']}\n")
    (wd / "de-goc.md").write_text("".join(md))
    files.append(str((wd / "de-goc.md").relative_to(REPO)))
    files += [str((goc_dir / a).relative_to(REPO)) for a in dict.fromkeys(anh_ds)]
    files += [str(p.relative_to(REPO)) for p in pdfs]
    item = {"type": "object",
            "required": ["label", "truong", "loai", "nghiem_trong", "mo_ta", "cu", "moi"],
            "properties": {k2: {"type": "string"} for k2 in
                           ("label", "truong", "nghiem_trong", "mo_ta", "cu", "moi")} | {"loai": {"type": "integer"}}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["loi", "de_xuat", "da_soat", "ghi_chu"],
                                  "properties": {"loi": {"type": "array", "items": item},
                                                 "de_xuat": {"type": "array", "items": {"type": "string"}},
                                                 "da_soat": {"type": "array", "items": {"type": "string"}},
                                                 "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    vid = f"ch2-{'p' + k if k != 'kt' else 'kt'}-soat-3012{hau}"
    viec = {"id": vid, "files": files, "render": True, "dpi": 80, "timeout": "1800s",
            "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.format(ten=ten, seed=seed.name, them=THEM_KT if k == "kt" else ""),
            "meta": {"seed": str(seed.relative_to(REPO))}}
    (HD / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    return f"{vid}: {len(files)} file ({len(set(anh_ds))} ảnh gốc, {len(dong)} dòng khung)"


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    hau = ""
    if "--hau-to" in sys.argv:
        hau = "-" + sys.argv[sys.argv.index("--hau-to") + 1]
        a = [x for x in a if x != hau[1:]]
    for k in a:
        print(lam(k, hau))
