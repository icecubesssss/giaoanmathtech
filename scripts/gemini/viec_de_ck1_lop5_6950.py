#!/usr/bin/env python3
"""6 việc Gemini Hydrogen: soạn/cập nhật 6 đề CK1 Toán 5 theo Công văn 6950 (12 ô: C1..C8, B1..B4).

    .venv/bin/python scripts/gemini/viec_de_ck1_lop5_6950.py
    .venv/bin/python scripts/gemini/tho.py --tien-to de5-6950- --song-song 3 --tu-duyet
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from ck1_lop5_ke_hoach import DE, DIEM  # noqa: E402

HANG_DOI = REPO / "storage/gemini/hang-doi"
BG = REPO / "inputs/refs/ngan-hang-sheet/tieu-hoc/lop-5/ban-ghi"
OLD_DATA = json.loads((REPO / "scripts/ck1_lop5_de.json").read_text(encoding="utf-8"))
VIEC_BOC = {p.stem.replace(".json", ""): p for p in HANG_DOI.glob("l5-*.json*")}

MAU = r"""Bạn là giáo viên Toán lớp 5 (sách Kết nối tri thức). Nhiệm vụ: soạn MỘT đề kiểm tra cuối học kì I Toán 5 ({ten}) chuẩn Công văn 6950/SGDĐT-GDTrH-GDTH bằng cách CHÉP NGUYÊN VĂN câu nguồn đã chỉ định, chuyển hình thức đúng yêu cầu và viết đáp án + lời giải chuẩn xác.

Thư mục làm việc có:
- l5-*.json: bản ghi từng ý của đề nguồn ("cau" = nhãn ý, "nd" = nội dung, "dap_an", "co_hinh").
- Ảnh đề gốc (…-trang-N.png) của các trường — MỞ XEM khi câu có hình hoặc khi "nd" có vẻ thiếu/sai.
Tham chiếu "ck1-2526-vinhbao#1a" = file l5-ck1-2526-vinhbao.json, phần tử có "cau" = "1a".
Bạn KHÔNG được chạy lệnh; chỉ đọc file rồi trả JSON theo schema.

KẾ HOẠCH 12 Ô (đúng thứ tự, mỗi ô một phần tử "o_cau", "o" = mã ô):
{kh}

DỮ LIỆU CŨ THAM KHẢO (các ô đã được soát trước đó nếu cùng mã nguồn — đặc biệt giữ lại TikZ chuẩn nếu vẫn khớp đề):
{cu}

QUY ĐỊNH HÌNH THỨC & BỐ CỤC 12 Ô (CHUẨN CV 6950)
- Phần I (4,0đ = C1..C8, mỗi câu 0,5đ): BẮT BUỘC có đủ 3 hình thức:
  + 5 câu "TN" (C1, C2, C4, C7, C8): "phuong_an" đủ 4 chuỗi KHÔNG có "A.", giữ đúng 1 đáp án đúng duy nhất.
  + 2 câu "Điền" (C3, C5): dùng \makebox[2.6cm]{{\dotfill}} làm chỗ điền; nếu có 2 ý điền thì để trong "y" (KHÔNG ghi chữ "a)" trong chuỗi của "y"), "dap_an" ghi rõ "a) ...; b) ...".
  + 1 câu "Đ-S" (C6): "hinh_thuc": "Đ-S", "y" gồm ĐÚNG 2 mệnh đề Đúng/Sai (KHÔNG ghi "a)" trong chuỗi), "dap_an": "a) Đ – b) S" (hoặc tương ứng Đ/S thực tế).
- Phần II (6,0đ = ĐÚNG 4 bài tự luận B1..B4):
  + B1 (2,0đ, "TL"): "de_bai": "Đặt tính rồi tính:", "y" = 4 phép tính chỉ là biểu thức toán (mỗi phép 0,5đ).
  + B2 (1,0đ, "TL"): "de_bai": lời dẫn chung (vd "Tính:" hoặc "Tính giá trị biểu thức / Tính:"), "y" = 2 ý (a: 0,5đ, b: 0,5đ — nếu khác yêu cầu thì ghi rõ động từ yêu cầu vào đầu mỗi ý trong "y", KHÔNG ghi "a)").
  + B3 (2,0đ, "TL"): Bài toán thực tế hình thang / hình tam giác. "de_bai" = lời đề đầy đủ, "y" = 2 câu hỏi (a: tính diện tích 1,0đ, b: tính sản lượng / phần còn lại 1,0đ).
  + B4 (1,0đ, "TL"): Bài toán tư duy số thập phân / tính nhanh (1,0đ). "de_bai" = đề đầy đủ, "y" = [].

LUẬT CỨNG
1. CHÉP NGUYÊN VĂN số liệu của câu nguồn; khi kế hoạch yêu cầu đổi hình thức (vd TN -> Điền, hoặc sang Đ-S 2 ý) thì biên tập tự nhiên, toán học chính xác tuyệt đối, ghi chú ngắn vào "doi_so_voi_goc". Không bịa câu mới ngoài chỉ định.
2. LaTeX: mọi số và phép tính trong $...$; dấu phẩy thập phân viết {{,}} (vd $29{{,}}62$); số >= 10 000 tách nghìn bằng \, (vd $18\,261$); nhân $\times$, chia $:$, đơn vị diện tích m$^2$, km$^2$, dm$^2$; phân số $\dfrac{{a}}{{b}}$; hỗn số $5\dfrac{{34}}{{1000}}$. KHÔNG dùng ký tự unicode (×, ÷, ², ≤, −) ngoài $...$. Escape \% nếu có. KHÔNG xưng "em" trong đề.
3. "dap_an": ngắn gọn, chính xác 100%.
   "loi_giai": lời giải chuẩn mực cho HS lớp 5, mỗi bước một dòng nối bằng " [[br]] ", có điểm thành phần dạng \hfill \textit{{(0,25đ)}} hoặc \hfill \textit{{(0,5đ)}} cho Phần II (B1: tổng 2,0đ; B2: tổng 1,0đ; B3: tổng 2,0đ [ý a 1,0đ + ý b 1,0đ]; B4: tổng 1,0đ). BẮT BUỘC TỰ TÍNH LẠI TẤT CẢ ĐÁP SỐ, kiểm tra không có hai phương án TN cùng đúng.
4. "tikz": câu cần hình vẽ (C7 hình tròn có hình, C6 tam giác/hình thang có hình, B3 hình thang có hình, B4 4 nửa đường tròn nối tiếp...) thì viết một tikzpicture hoàn chỉnh, gọn đẹp, nhãn rõ ràng không đè nét; không cần hình thì "".
5. Trả về ĐỦ 12 ô: C1..C8, B1..B4.

"ghi_chu": nêu các điểm đã chuyển hình thức, các phép kiểm tra đáp số hoặc nghi ngờ nếu có.
"""


def main():
    HANG_DOI.mkdir(parents=True, exist_ok=True)
    ten = {"on1": "Đề ôn tập số 1", "on2": "Đề ôn tập số 2", "on3": "Đề ôn tập số 3",
           "ct1": "Đề chính thức 1", "ct2": "Đề chính thức 2", "ct3": "Đề chính thức 3"}
    for k, ds in DE.items():
        kh, nguon = [], set()
        for o, refs, g in ds:
            kh.append(f"  {o} ({str(DIEM[o]).replace('.', ',')}đ) ← {', '.join(refs)}" + (f"  [{g}]" if g else ""))
            nguon |= {r.split("#")[0] for r in refs}
        files = [str((BG / f"l5-{n}.json").relative_to(REPO)) for n in sorted(nguon) if (BG / f"l5-{n}.json").exists()]
        for n in sorted(nguon):
            v = VIEC_BOC.get(f"l5-{n}")
            if v:
                pdf_p = json.loads(v.read_text())["meta"]["pdf"]
                if (REPO / pdf_p).exists():
                    files.append(pdf_p)
            elif n == "tt-2526-kntt":
                files.append("inputs/refs/de-thi/lop-5/de-trung-tam/LOP5-KNTT-De-kiem-tra-HKI-Toan5.pdf")
                files.append("inputs/refs/de-thi/lop-5/de-trung-tam/Ca1-De-on-tap-so-1-T5-HKI-2025.pdf")
        # deduplicate files preserving order
        files = list(dict.fromkeys(files))
        cu_snip = {}
        if k in OLD_DATA:
            for o_old, q_old in OLD_DATA[k]["o_cau"].items():
                if q_old.get("tikz"):
                    cu_snip[o_old] = {"de_bai": q_old.get("de_bai"), "tikz": q_old.get("tikz")}
        viec = {
            "id": f"de5-6950-{k}",
            "model": "gemini-4-hydrogen-high",
            "prompt": MAU.format(
                ten=ten[k],
                kh="\n".join(kh),
                cu=json.dumps(cu_snip, ensure_ascii=False, indent=1),
            ),
            "files": files,
            "render": True,
            "dpi": 100,
            "schema": "scripts/gemini/schema/de-ck1-lop5.json",
            "timeout": "1200s",
            "meta": {"loai": "de-ck1-lop5-6950", "de": k},
        }
        (HANG_DOI / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"ghi {viec['id']}: {len(files)} file")


if __name__ == "__main__":
    main()
