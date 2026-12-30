#!/usr/bin/env python3
"""Soát lỗi phiếu chuyên đề ôn vào 10 lớp 9C — trưởng phòng P6, P7, P9 (30/12/2026).

Mỗi phiếu một việc Gemini "cd<N>-soat-3012[hau_to]": Gemini ĐỌC SOÁT (không sửa seed), trả danh sách lỗi
kèm chuỗi cũ → chuỗi mới; Claude tự kiểm rồi mới áp.

    python3 scripts/viec_soat_cd_vao10_p679_3012.py 6 [--hau-to b]   # dựng gói + ghi việc vào hàng đợi
Gói nháp: storage/preview/soat-cd-vao10-3012/p<N>/ (nguon-de-p<N>.md, anh-goc/, anh-pdf/).
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED_DIR = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
OUT_DIR = REPO / "outputs/lop-9/on-thi-vao-10/lop-c"
NHAP = REPO / "storage/preview/soat-cd-vao10-3012"
BANK = REPO / "inputs/refs/ngan-hang-sheet/lop-9/ngan-hang-vao-10-hn-2025-2026.json"

CHU_DE = {
    6: "CĐ6 — Giải bài toán bằng cách lập HỆ phương trình (phần trăm, giảm giá, VAT, lãi suất, vượt mức, làm chung – làm riêng, hình chữ nhật)",
    7: "CĐ7 — Giải bài toán bằng cách lập PHƯƠNG TRÌNH (bậc nhất, bậc hai ẩn ở mẫu: chuyển động, ca nô xuôi ngược dòng, năng suất, hình chữ nhật)",
    9: "CĐ9 — Hình trụ, hình nón, hình cầu; thả vật vào cốc, hộp đựng bóng, khối ghép (Câu IV.1 đề vào 10 Hà Nội)",
}
TRONG_TAM = {
    6: "Bài lời văn: soát KỸ điều kiện của ẩn (đúng đại lượng, đúng chặn trên/dưới), đối chiếu điều kiện sau khi giải, đơn vị, đổi đơn vị (giờ/phút, triệu/nghìn đồng), kết luận trả lời ĐÚNG đại lượng đề hỏi.",
    7: "Bài lời văn: soát KỸ điều kiện của ẩn (x > vận tốc dòng nước, x thuộc N*, chặn trên đề cho…), quy đồng khử mẫu có ghi điều kiện, tính Δ, LOẠI nghiệm đúng lý do, đổi phút ra giờ, đơn vị, kết luận đúng đại lượng đề hỏi.",
    9: "Hình khối: công thức (S_xq, S_tp, V trụ, nón, cầu, nửa cầu), bán kính = đường kính : 2, đổi đơn vị (m³ ↔ lít ↔ cm³), lấy π ≈ 3,14 và LÀM TRÒN đúng như đề yêu cầu (hàng đơn vị / phần mười / phần trăm), làm tròn lên ('ít nhất') hay xuống ('tối đa') đúng ngữ cảnh, so sánh xét tràn.",
}

PROMPT = r'''Bạn là người ĐỌC SOÁT phiếu bài tập Toán lớp 9 ôn thi vào 10 (Hà Nội), học sinh tầng C (trung bình – yếu). Chủ đề: {chu_de}.
KHÔNG chạy lệnh. Đọc các file trong thư mục làm việc (danh sách ở cuối):
- {seed_name}: seed JSON của phiếu. Các khối: "opener" (kiểm tra bài cũ), "noted" variant "theory" (kiến thức cần nhớ), "noted" variant "example" (Ví dụ k, lời giải có ô [[fill:đáp án]] — bản HS ô này bị khoét trống, bản GV in đáp án), "problem" (Bài k: "statement" = đề, "solution" = lời giải; "tier": "onclass" = trên lớp, "btvn" = bài tập về nhà), "mindmap". [[br]] là xuống dòng. Đề bài bắt đầu bằng nhãn mức [TH]/[VD].
- nguon-de-p{N}.md: với từng Bài/Ví dụ — tóm tắt của thuyết minh + ĐỀ GỐC chép từ ngân hàng ("de") + tên ảnh trang đề gốc.
- goc-*.png: ảnh trang đề gốc (để đối chiếu khi chữ ngân hàng nghi chép sai).
- pdf-HS-*.png, pdf-BTVN-*.png, pdf-GV-*.png: ảnh các trang PDF đã dựng (phiếu học sinh, phiếu bài tập về nhà, đáp án giáo viên).

## Việc: soát TỪNG bài, cả Ví dụ, cả trên lớp và BTVN, cả opener/theory/mindmap
1. Đáp án/lời giải ĐÚNG: tự giải lại từ đầu, so đáp số; điều kiện của ẩn, đối chiếu điều kiện, đơn vị, kết luận "Vậy …" trả lời đúng câu hỏi. {trong_tam}
2. Đề chép ĐÚNG NGUYÊN VĂN đề gốc: so "statement" với "de" ngân hàng và ảnh đề gốc — số liệu, đơn vị, điều kiện, câu hỏi, chữ thiếu/thừa/đổi ý. (Được phép: bỏ số thứ tự "1)", "4.1 (1 điểm)", thêm nhãn [TH]/[VD], viết LaTeX, chuẩn chính tả rõ ràng như "ca-nô"→"ca nô", "5h"→"5 giờ", "48km"→"48 km". KHÔNG được: đổi số, đổi ý hỏi, đổi ngữ cảnh, bỏ dữ kiện.) Ví dụ cũng phải đúng đề gốc ghi ở nguon-de.
3. Lời giải nhịp đi thi, đủ căn cứ, không văn nói, không viết tắt, không dòng nháp, chính tả tiếng Việt; LaTeX (\% \& \# phải escape, $ cân, lệnh đúng).
4. Mức [TH]/[VD] hợp lý; thứ tự trên lớp TH → VD; có dùng kiến thức ngoài SGK lớp 9 không.
5. Ví dụ: bản HS có in sẵn đáp số ở dòng "Vậy …" không (chỗ đáp số phải là [[fill:…]]); Ví dụ có trùng cấu hình gần y hệt với Bài HS làm ngay sau không.
6. Trên ảnh PDF: chữ/công thức tràn lề, đè hình, nhãn hình bị nét vẽ đè, hình sai so với đề (số đo ghi trên hình), trang trắng vô ích, đánh số Bài/Hình/Ví dụ lệch.

## Quy tắc báo lỗi
- CHỈ báo lỗi THẬT, có căn cứ. Không chắc ⇒ "chac_chan": "nghi_ngo". Không báo chuyện khẩu vị (thích cách giải khác) như lỗi.
- Với lỗi sửa được bằng thay chữ: "cu" là CHUỖI CON NGUYÊN VĂN có trong seed JSON (đúng từng ký tự như khi đọc JSON đã giải mã, ví dụ một dấu gạch chéo ngược trong LaTeX là \text chứ không phải \\text), đủ dài để duy nhất trong trường đó; "moi" là chuỗi thay thế. Lỗi không sửa bằng thay chữ (hình, dàn trang, đổi bài) ⇒ để "cu", "moi" rỗng và mô tả rõ.
- "vi_tri": "Bài k." | "Ví dụ k." | "opener" | "theory" | "mindmap" | "pdf"; "truong": "statement" | "solution" | "text" | "" .
- "loai": "dap_an" | "chep_de" | "trinh_bay" | "chinh_ta" | "latex" | "muc_do" | "vi_du" | "pdf" | "khac".
- Ngoài danh sách lỗi, ghi "da_soat": mỗi Bài/Ví dụ một dòng "Bài k: đáp số … — khớp/không khớp đề gốc" để chứng tỏ đã soát hết.

Trả về đúng một JSON theo schema.
'''

PROMPT_B = r'''Bạn đối chiếu ĐỀ BÀI của một phiếu Toán lớp 9 ôn thi vào 10 với ẢNH ĐỀ GỐC. Chủ đề: {chu_de}. KHÔNG chạy lệnh.
File trong thư mục làm việc: {seed_name} (seed JSON: "statement" của khối "problem" = đề Bài k; "text" của khối "noted" variant "example" = Ví dụ k, phần đề nằm trước "Lời giải"); nguon-de-p{N}.md (Bài/Ví dụ nào lấy từ mã đề nào, tên ảnh trang đề gốc); goc-*.png (ảnh trang đề gốc).
LƯU Ý: chữ "ĐỀ GỐC (ngân hàng)" trong nguon-de có thể đã bị TÓM TẮT, đổi câu chữ — KHÔNG tin nó. Chỉ tin ẢNH goc-*.png.

Với MỖI Bài và MỖI Ví dụ:
1. Tìm đúng câu trên ảnh (theo mã đề + số câu ghi ở nguon-de). Chép lại NGUYÊN VĂN đề gốc từ ảnh vào "de_goc_anh" (đúng từng chữ, số, dấu câu).
2. So với đề trong seed. Liệt kê MỌI khác biệt về chữ/số/ý ("khac_biet"). KHÔNG tính là khác biệt: bỏ số thứ tự câu ("1)", "Bài III", "4.1 (1 điểm):"), thêm nhãn "[TH] "/"[VD] ", viết công thức/số trong $…$ kiểu LaTeX ($60\text{{ km/h}}$, $1{{,}}5$, $2\,200\,000$, $\pi \approx 3{{,}}14$), "a."→"a)", xuống dòng ý a), b) bằng [[br]], cách khoảng giữa số và đơn vị, "ca-nô"→"ca nô", "5h"→"5 giờ", viết hoa đầu câu bị viết thường, bỏ dấu "?" thừa sau câu mệnh lệnh, bỏ các ghi chú kiểu "[Hình vẽ…]".
3. Nếu có khác biệt thật: viết "de_moi" = đề trong seed sửa lại cho NGUYÊN VĂN đề gốc, GIỮ đúng phong cách LaTeX và nhãn mức của seed (chỉ thay chỗ khác). Không khác biệt ⇒ "de_moi" rỗng.
4. Đề gốc có lỗi đánh máy rõ ràng (ví dụ thiếu đơn vị) mà seed đã chữa ⇒ ghi trong "khac_biet" với chữ "seed chữa lỗi đề gốc", không đưa vào de_moi.
5. Ảnh mờ, không tìm thấy câu ⇒ "trang_thai": "khong_doc_duoc".
"vi_tri" ghi đúng "Bài k." hoặc "Ví dụ k.". Trả về đúng một JSON theo schema.
'''

S = {"type": "string"}


def ds(props):
    return {"type": "object", "required": list(props), "properties": props}


SCH = ds({
    "loi": {"type": "array", "items": ds({
        "vi_tri": S, "truong": S, "loai": S, "chac_chan": {"type": "string", "enum": ["chac", "nghi_ngo"]},
        "mo_ta": S, "cu": S, "moi": S})},
    "da_soat": {"type": "array", "items": S},
    "ghi_chu": S,
})


SCH_B = ds({
    "doi_chieu": {"type": "array", "items": ds({
        "vi_tri": S, "ma_de": S, "anh": S, "trang_thai": {"type": "string", "enum": ["khop", "lech", "khong_doc_duoc"]},
        "de_goc_anh": S, "khac_biet": {"type": "array", "items": S}, "de_moi": S})},
    "ghi_chu": S,
})


def anh_cua(rec) -> list[Path]:
    a = rec.get("anh") or ""
    out = []
    for p in [x.strip() for x in a.split(",") if x.strip()]:
        if not p.startswith("storage/"):
            p = "storage/gemini/vao10-hn/" + p
        if (REPO / p).exists():
            out.append(REPO / p)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("N", type=int)
    ap.add_argument("--hau-to", default="")
    ap.add_argument("--kieu", choices=["soat", "anh"], default="soat",
                    help="anh: chỉ đối chiếu đề với ảnh đề gốc, không gửi ảnh PDF")
    a = ap.parse_args()
    N = a.N
    seed = next(SEED_DIR.glob(f"phieu-{N}-cd{N}-*.json"))
    outd = next(OUT_DIR.glob(f"phieu-{N}-cd{N}-*"))
    d = NHAP / f"p{N}"
    for sub in ("anh-goc", "anh-pdf"):
        shutil.rmtree(d / sub, ignore_errors=True)
        (d / sub).mkdir(parents=True, exist_ok=True)

    bank = {r["id"]: r for r in json.loads(BANK.read_text())["ban_ghi"]}
    tm = json.loads((SEED_DIR / "thuyet-minh.json").read_text())["phieu"][N - 1]
    md = [f"# Nguồn đề phiếu {N} ({tm.get('title', '')})\n"]
    files = []
    for r in tm["rows"]:
        md.append("## Dòng thuyết minh\n" + r["dang"] + "\n")
        for s in r.get("source_refs", []):
            rec = bank.get(s)
            if not rec:
                md.append(f"- {s}: KHÔNG có trong ngân hàng\n")
                continue
            ten_anh = []
            for p in anh_cua(rec):
                ten = f"goc-{rec['ma_de']}-{p.stem}.png"
                if not (d / "anh-goc" / ten).exists():
                    shutil.copy2(p, d / "anh-goc" / ten)
                    files.append(str((d / "anh-goc" / ten).relative_to(REPO)))
                ten_anh.append(ten)
            md.append(f"### {s} — {rec.get('nguon')}\nẢnh đề gốc: {', '.join(ten_anh) or '(không có)'}\n\nĐỀ GỐC (ngân hàng):\n{rec.get('de')}\n")
    (d / f"nguon-de-p{N}.md").write_text("\n".join(md))

    for pdf in sorted(outd.glob("*.pdf")):
        kieu = next((k for k in ("Phieu-HS", "Phieu-BTVN", "Dap-an-GV") if k in pdf.name), None)
        if not kieu:
            continue
        nhan = {"Phieu-HS": "HS", "Phieu-BTVN": "BTVN", "Dap-an-GV": "GV"}[kieu]
        subprocess.run(["pdftoppm", "-r", "80", "-png", str(pdf), str(d / "anh-pdf" / f"pdf-{nhan}")], check=True)
    files += sorted(str(p.relative_to(REPO)) for p in (d / "anh-pdf").glob("*.png"))
    if a.kieu == "anh":
        files = [f for f in files if "/anh-pdf/" not in f]
    files = [str(seed.relative_to(REPO)), str((d / f"nguon-de-p{N}.md").relative_to(REPO))] + files

    vid = f"cd{N}-soat-3012{a.hau_to}"
    sch_p = REPO / f"scripts/gemini/schema/{vid}.json"
    sch_p.write_text(json.dumps(SCH if a.kieu == "soat" else SCH_B, ensure_ascii=False, indent=1))
    if a.kieu == "soat":
        prompt = PROMPT.format(chu_de=CHU_DE[N], seed_name=seed.name, N=N, trong_tam=TRONG_TAM[N])
    else:
        prompt = PROMPT_B.format(chu_de=CHU_DE[N], seed_name=seed.name, N=N)
    viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "prompt": prompt, "files": files,
            "schema": str(sch_p.relative_to(REPO)), "timeout": "1500s",
            "meta": {"seed": str(seed.relative_to(REPO))}}
    (REPO / "storage/gemini/hang-doi" / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", vid, "—", len(files), "file")


if __name__ == "__main__":
    main()
