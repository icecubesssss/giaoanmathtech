#!/usr/bin/env python3
"""Việc Gemini: chép NGUYÊN VĂN một đề trong "Bộ đề ôn tập cuối HK I Toán 5 theo thông tư mới"
(inputs/refs/tailieuthamkhao/Dethilop5theothongtumoi.pdf, scan 10 trang) + viết đáp án, lời giải.

    .venv/bin/python scripts/gemini/viec_de_ck1_lop5_mau_tt.py de1          # sinh việc de5-mautt-de1
    python3 scripts/gemini/tho.py --mot de5-mautt-de1 --tu-duyet             # chạy thợ (Bash nền, allowed_domains Google)
    .venv/bin/python scripts/de_ck1_lop5_mau_tt.py --gom de1                 # gom kết quả → scripts/ck1_lop5_mau_tt/de1.json

key = de1..de5 (mỗi đề 2 trang PDF), de6 (ghép từ câu 6 đề cũ trong scripts/ck1_lop5_de.json — xem MAU_DE6).
Thêm chỉ dẫn riêng cho một đề: sửa SUA_BIET[key] dưới đây, hoặc `--them "…"` (nối vào cuối prompt).
Giao lại lần 2 (sau khi soát): `--them "…" --lan 2` ⇒ id de5-mautt-de1-l2 (giữ bản lần 1 để so).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HANG_DOI = REPO / "storage/gemini/hang-doi"
PREVIEW = REPO / "storage/preview/ck1-lop5-mau-tt"
PDF = REPO / "inputs/refs/tailieuthamkhao/Dethilop5theothongtumoi.pdf"
KHUNG = json.loads((REPO / "config/khung-phan-dang/tieu-hoc-lop-5-kntt.json").read_text(encoding="utf-8"))

# key → (trang đầu, trang cuối) trong PDF nguồn; de6 không có trang (ghép từ đề cũ)
TRANG = {"de1": (1, 2), "de2": (3, 4), "de3": (5, 6), "de4": (7, 8), "de5": (9, 10)}
SO_DE = {"de1": 1, "de2": 2, "de3": 3, "de4": 4, "de5": 5}

# Lỗi đề gốc đã biết (Thầy/trưởng phòng đã soát) — thợ phải sửa đúng như vậy và ghi sua_so_voi_goc.
SUA_BIET = {
    "de1": "- Câu 1 đề gốc in A. 812,45 và D. 812,45 (hai phương án trùng nhau). Đáp án đúng là B. 821,54 "
           "(8 trăm, 2 chục, 1 đơn vị = 821; 5 phần mười, 4 phần trăm = 0,54). SỬA phương án D thành $821{,}45$ "
           "(giữ nguyên A, B, C), đáp án vẫn là B; \"sua_so_voi_goc\" ghi ngắn gọn cho giáo viên đọc: gốc in gì → sửa thành gì, vì sao.\n"
           "- Đề này IN ĐIỂM từng câu: diem_in_de = true, diem = đúng điểm in (Phần I tổng 5, Phần II tổng 5).",
}

MAU_DAU = r"""Bạn là giáo viên Toán lớp 5 (sách Kết nối tri thức với cuộc sống). Nhiệm vụ: CHÉP NGUYÊN VĂN Đề {so} trong tài liệu
"Bộ đề ôn tập cuối học kì I Toán 5 theo thông tư mới" (ảnh scan trong thư mục làm việc: trang-1.png, trang-2.png — đúng 2 trang
của đề này, không có lớp chữ) thành JSON theo schema, rồi viết đáp án + lời giải chuẩn xác.
Bạn KHÔNG được chạy lệnh; chỉ mở xem ảnh rồi trả JSON.
"""

MAU_CHUNG = r"""CÁCH ĐỌC ẢNH
- Đọc TỪNG CHỮ, TỪNG SỐ. Chú ý dấu phẩy thập phân, số mũ (cm², m²), phân số/hỗn số, chữ cái tên điểm trên hình.
- Chữ mờ/không chắc ⇒ chép theo cách đọc hợp lí nhất VÀ ghi vào "nghi_ngo" của câu đó.
- Giữ đúng THỨ TỰ câu, nhãn câu ("Câu 1", "Bài 2"), thứ tự phương án, thứ tự ý a/b/c/d như ảnh.

QUY ƯỚC TỪNG KIỂU ("kieu")
- "TN": câu khoanh A–D. "phuong_an" = 4 chuỗi theo thứ tự A–D, KHÔNG ghi "A.". Câu có hai phần 3a/3b mỗi phần một bộ
  A–D ⇒ "kieu":"TN", "phuong_an":[], mỗi phần là một phần tử "y" (nhan "a"/"b", "de" = lời của phần, "phuong_an" riêng,
  "dap_an" = chữ cái).
- "Điền": câu điền chỗ chấm. Chỗ chấm viết \makebox[3.2cm]{{\dotfill}} (số/từ ngắn) hoặc \makebox[4.5cm]{{\dotfill}} (cụm dài,
  vd "tam giác gì?"). KHÔNG viết "……" hay \dots làm chỗ điền. Nhiều chỗ điền/nhiều dòng gạch đầu dòng ⇒ mỗi chỗ là một "y".
- "Đ-S": "de_bai" = lời dẫn, mỗi khẳng định là một "y" ("de" KHÔNG ghi "a."), "dap_an" của ý = "Đ" hoặc "S".
- "Nối": "noi.trai" = các ô cột trái (từ trên xuống), "noi.phai" = các ô cột phải (từ trên xuống), "noi.cap" = các cặp
  đúng (chỉ số từ 1). Kiểu khác: "noi" = {{"trai":[],"phai":[],"cap":[]}}.
- "Đặt tính": "de_bai" = lời dẫn ("Đặt tính rồi tính"), mỗi phép tính là một "y" ("de" chỉ là biểu thức, vd "$8{{,}}271 + 29{{,}}483$",
  "dap_an" = kết quả). "so_dong" = số dòng chấm dưới mỗi phép trong đề gốc.
- "TL": bài tự luận (bài toán lời văn, tính giá trị biểu thức, tính thuận tiện, đố vui…). "so_dong" = số dòng chấm đề gốc chừa,
  "bai_giai" = true nếu đề in chữ "Bài giải". Bài lời văn có ý a/b ⇒ mỗi ý một "y". Bài tính nhanh có chỗ chấm ngay sau dấu "="
  thì giữ chỗ chấm trong "de_bai" và "so_dong" = số dòng chấm phía dưới.
- "Vẽ": bài vẽ (vd vẽ đường cao) — "tikz" vẽ lại các hình để HS vẽ thêm, "loi_giai" mô tả cách vẽ đúng.
- Câu có hình: "tikz" = MỘT tikzpicture hoàn chỉnh vẽ lại đúng hình gốc (đúng tên điểm, đúng vị trí tương đối, góc vuông
  đánh dấu nếu có, KHÔNG thêm số đo đề không ghi), gọn trong khoảng 5 cm × 4 cm, nhãn không đè nét.
  "hinh_vi_tri": "trai"/"phai" nếu ảnh gốc đặt hình cạnh chữ, "duoi" nếu hình ở dưới. Không có hình ⇒ "tikz":"", "hinh_vi_tri":"khong".

QUY ƯỚC LaTeX (bắt buộc)
- Mọi số, phép tính trong $...$; dấu phẩy thập phân {{,}} (vd $28{{,}}743$); số ≥ 10 000 tách nghìn bằng \, (vd $11\,304$).
- Nhân $\times$ (đề gốc in "x" thì vẫn viết $\times$), chia $:$, so sánh $<$ $>$ $=$; đơn vị viết ngoài $...$, vd $14$ cm, $161$ cm$^2$, $3$ m$^2$ $80$ dm$^2$.
- Phân số $\dfrac{{a}}{{b}}$, hỗn số $3\dfrac{{5}}{{100}}$. Không dùng ký tự unicode ×, ÷, ², −, ≤ ngoài $...$. Escape \% nếu có.
- "de_bai" KHÔNG gồm nhãn câu và KHÔNG gồm "(0.5 điểm)" — điểm ghi ở trường "diem".

ĐIỂM
- "diem_in_de" = true nếu đề in điểm câu đó; "diem" = đúng điểm in. Đề KHÔNG in điểm ⇒ "diem_in_de": false và "diem" = điểm
  đề xuất hợp lí cho ma trận (Phần I + Phần II = 10). Ý con có chia điểm thì ghi "diem" của ý, không thì 0.

ĐÁP ÁN, LỜI GIẢI, MỨC, DẠNG
- "dap_an": gọn một dòng (TN: chữ cái; Đ-S: "a) Đ; b) S; c) Đ; d) Đ"; Điền: các số điền; Nối: "1 – b; 2 – d; …"; TL: đáp số).
- "loi_giai": lời giải mẫu cho HS lớp 5, mỗi bước một dòng nối bằng " [[br]] ", có câu lời giải + phép tính + đơn vị trong
  ngoặc, kết thúc "Đáp số: …" với bài lời văn. Phần II: điểm thành phần ở cuối dòng dạng \hfill \textit{{(0,25đ)}}, cộng
  đúng bằng "diem" của bài. Đặt tính: mỗi phép một dòng "a) $8{{,}}271 + 29{{,}}483 = 37{{,}}754$ \hfill \textit{{(0,5đ)}}".
  Phần I: giải ngắn 1–3 dòng, câu TN kết bằng "Chọn …". KHÔNG để dòng nháp, KHÔNG xưng "em", KHÔNG viết "ta thấy ngay".
- BẮT BUỘC TỰ TÍNH LẠI MỌI ĐÁP SỐ (làm tính cẩn thận từng chữ số). Kiểm tra mỗi câu TN có ĐÚNG MỘT phương án đúng, không có
  hai phương án trùng nhau. Đề gốc sai (không phương án nào đúng, hai phương án trùng, số vô lí) ⇒ sửa NHỎ NHẤT có thể,
  ghi rõ vào "sua_so_voi_goc" (gốc in gì → sửa thành gì, vì sao). Không sửa gì thì "sua_so_voi_goc": "".
- "muc": M1 (nhận biết, 1 bước), M2 (kết nối, 2–3 bước), M3 (vận dụng, bài lời văn nhiều bước / tư duy) theo Thông tư 27.
- "dang": mã dạng trong khung dưới (chọn mã khớp nhất với nội dung câu):
{khung}

{sua}
"ghi_chu": tổng điểm Phần I và Phần II đọc được, danh sách câu đã sửa, các nghi ngờ khi đọc ảnh.
"""

MAU_DE6 = r"""Bạn là giáo viên Toán lớp 5 (KNTT). Nhiệm vụ: soạn Đề 6 cùng KHUÔN với Bộ đề ôn tập cuối HK I Toán 5 theo thông tư mới
(Phần I trắc nghiệm 6–8 câu trộn TN A–D, Đ-S nhiều ý, Điền, Nối, câu có hình; Phần II tự luận 3–6 bài: Đặt tính, bài lời văn
có "Bài giải", tính giá trị biểu thức/tính thuận tiện, đổi đơn vị…) bằng cách CHỌN và CHÉP NGUYÊN VĂN câu có sẵn trong file
ck1_lop5_de.json (6 đề cũ, khoá on1..ct3, mỗi đề "o_cau" C1..C8, B1..B4). Mỗi câu ghi "nguon_cu" = "<đề>#<ô>" (vd "ct1#C3").
KHÔNG chọn câu trùng nội dung với 5 đề trong bộ đề thông tư mới (danh sách nội dung dưới đây).
{khung_de6}
Câu chép từ đề cũ đã ở dạng LaTeX đúng quy ước; giữ nguyên lời, chỉ đổi bố cục sang schema mới.
Các quy ước kiểu câu, LaTeX, điểm, đáp án, lời giải, mức, dạng như dưới (phần "CÁCH ĐỌC ẢNH" không áp dụng).
"""


def cat_trang(key: str) -> Path:
    """Cắt riêng 2 trang của đề ra storage/preview/ck1-lop5-mau-tt/<key>.pdf (thợ chỉ thấy đề mình)."""
    a, b = TRANG[key]
    PREVIEW.mkdir(parents=True, exist_ok=True)
    tam = [PREVIEW / f"{key}-tach-{i}.pdf" for i in range(a, b + 1)]
    subprocess.run(["pdfseparate", "-f", str(a), "-l", str(b), str(PDF), str(PREVIEW / f"{key}-tach-%d.pdf")], check=True)
    out = PREVIEW / f"{key}.pdf"
    subprocess.run(["pdfunite", *map(str, tam), str(out)], check=True)
    for t in tam:
        t.unlink()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key", choices=[*TRANG, "de6"])
    ap.add_argument("--them", default="", help="chỉ dẫn thêm nối vào cuối prompt (vd khi giao lại)")
    ap.add_argument("--lan", type=int, default=1, help="lần giao (≥2 ⇒ id thêm hậu tố -lN)")
    ap.add_argument("--model", default="gemini-4-hydrogen-high")
    ap.add_argument("--khung-de6", default="", help="(de6) file text mô tả khung/danh sách câu chọn do trưởng phòng chốt")
    a = ap.parse_args()

    khung = "\n".join(f"  {d['ma']}: {d['ten']}" for d in KHUNG["dang"])
    sua = SUA_BIET.get(a.key, "")
    sua = ("CHỈ DẪN RIÊNG CHO ĐỀ NÀY (bắt buộc làm đúng):\n" + sua + "\n") if sua else ""
    if a.them:
        sua += "\nCHỈ DẪN THÊM:\n" + a.them.strip() + "\n"
    if a.key == "de6":
        kd6 = Path(a.khung_de6).read_text(encoding="utf-8") if a.khung_de6 else ""
        prompt = MAU_DE6.format(khung_de6=kd6) + MAU_CHUNG.format(khung=khung, sua=sua)
        files = ["scripts/ck1_lop5_de.json"]
    else:
        pdf = cat_trang(a.key)
        prompt = MAU_DAU.format(so=SO_DE[a.key]) + MAU_CHUNG.format(khung=khung, sua=sua)
        files = [str(pdf.relative_to(REPO))]
    vid = f"de5-mautt-{a.key}" + (f"-l{a.lan}" if a.lan > 1 else "")
    viec = {
        "id": vid,
        "model": a.model,
        "prompt": prompt,
        "files": files,
        "render": True,
        "dpi": 150,
        "schema": "scripts/gemini/schema/de-ck1-lop5-mau-tt.json",
        "timeout": "1500s",
        "meta": {"loai": "de-ck1-lop5-mau-tt", "key": a.key, "lan": a.lan},
    }
    HANG_DOI.mkdir(parents=True, exist_ok=True)
    (HANG_DOI / f"{vid}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ghi storage/gemini/hang-doi/{vid}.json ({len(prompt)} ký tự, file: {files})")
    print(f"chạy: python3 scripts/gemini/tho.py --mot {vid} --tu-duyet")


if __name__ == "__main__":
    sys.exit(main())
