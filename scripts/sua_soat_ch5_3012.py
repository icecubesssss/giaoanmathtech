#!/usr/bin/env python3
"""Sửa lỗi khách quan chương V (Đường tròn) lớp 9C sau đợt soát 30/12/2026.

Nguồn lỗi: việc Gemini ch5-p<k>-soat-3012, ch5-kt-soat-3012 + Claude tự soát (đối chiếu ảnh đề gốc).
Chỉ sửa: chép sai nguyên văn (mục 2), ";" nối ý ở lý thuyết/nhắc lại/lời dặn GV (mục 10).
Mỗi thay thế phải khớp ĐÚNG 1 lần, không thì dừng. Sao lưu: storage/thung-rac/2026-12-30-soat-ch1-5-9c/ch5/.
    .venv/bin/python scripts/sua_soat_ch5_3012.py [--ghi]
Vị trí: "stage:<kind>" (teacher_note/solution của stage), "label:Bài k."/"label:Câu k.",
        "vd:Ví dụ k." (noted mở đầu \\textbf{Ví dụ k.}), "noted:<chuỗi đầu text>" (noted/opener có text chứa chuỗi).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2"
BR = "[[br]]"

SUA = {
    "phieu-1-do-dai-cung-dien-tich-quat-vanh-khuyen.json": [
        ("stage:review", "teacher_note",
         r"Đáp số: 1) $\dfrac{1}{8}$; 2) $360^\circ : 8 = 45^\circ$; 3) có, diện tích",
         r"Đáp số:[[br]]1) $\dfrac{1}{8}$.[[br]]2) $360^\circ : 8 = 45^\circ$.[[br]]3) Có, diện tích"),
        ("stage:review", "teacher_note", r"diện tích cả ổ bánh. Từ kết quả đó", r"diện tích cả ổ bánh.[[br]]Từ kết quả đó"),
        ("stage:practice1", "teacher_note", r"rồi thay vào công thức; giáo viên làm mẫu",
         r"rồi thay vào công thức.[[br]]Giáo viên làm mẫu"),
        ("stage:practice2", "teacher_note", r"đề không cho $\pi \approx 3{,}14$; bấm $\pi$",
         r"đề không cho $\pi \approx 3{,}14$, bấm $\pi$"),
        ("noted:Đường tròn tâm $O$ bán kính", "text",
         r"Đường kính là dây đi qua tâm, $AB = 2R$; đường kính là dây lớn nhất của đường tròn.",
         r"Đường kính là dây đi qua tâm, $AB = 2R$.[[br]]$\bullet$\; Đường kính là dây lớn nhất của đường tròn."),
        # Ví dụ 2 — nguyên văn đề Nam Từ Liêm: "với số đo cung AB bằng 120°"
        ("vd:Ví dụ 2.", "text", r"(phần tô màu) với $\widehat{AOB} = 120^\circ$ được dùng",
         r"(phần tô màu) với số đo cung $AB$ bằng $120^\circ$ được dùng"),
    ],
    "phieu-2-bon-diem-cung-thuoc-duong-tron-tiep-tuyen.json": [
        ("stage:review", "teacher_note",
         r"Đáp án: 1) $AO$ là đường trung tuyến ứng với cạnh huyền $BC$, $AO = 5$ cm; 2) $OA = OB = OC = 5$ cm; 3) Có,",
         r"Đáp án:[[br]]1) $AO$ là đường trung tuyến ứng với cạnh huyền $BC$, $AO = 5$ cm.[[br]]2) $OA = OB = OC = 5$ cm.[[br]]3) Có,"),
        ("stage:concept", "teacher_note",
         r"Trình bày khoảng 8 phút: thẻ 1 nhắc nhanh kiến thức lớp 7, 8; thẻ 2 nhấn mạnh căn cứ vuông góc tại tiếp điểm. Dạng 1 chốt ba bước giải và cách xác định đường kính; Dạng 2 chốt lí do trung tuyến bằng nửa cạnh. Không nhắc",
         r"Trình bày khoảng 8 phút.[[br]]Thẻ 1 nhắc nhanh kiến thức lớp 7, 8.[[br]]Thẻ 2 nhấn mạnh căn cứ vuông góc tại tiếp điểm.[[br]]Dạng 1 chốt ba bước giải và cách xác định đường kính.[[br]]Dạng 2 chốt lí do trung tuyến bằng nửa cạnh.[[br]]Không nhắc"),
        ("stage:practice1", "teacher_note",
         r"chữa miệng tại lớp. Bài 1, 2 chuẩn bị cho Bài 7, 8; Bài 4 dùng cho Bài 8; Bài 3, 5, 6 ôn tính chất hai tiếp tuyến cắt nhau. Lưu ý",
         r"chữa miệng tại lớp.[[br]]Bài 1, 2 chuẩn bị cho Bài 7, 8.[[br]]Bài 4 dùng cho Bài 8.[[br]]Bài 3, 5, 6 ôn tính chất hai tiếp tuyến cắt nhau.[[br]]Lưu ý"),
    ],
    "phieu-3-tiep-tuyen-vuong-goc-song-song-chung-minh-tiep-tuyen.json": [
        ("stage:review", "teacher_note",
         r"lấy đáp án miệng: 1) $90^\circ$ (tính chất tiếp tuyến); 2) $AB = AC$; 3) cân tại $O$ vì $OB = OC$ là bán kính. Dẫn",
         r"lấy đáp án miệng:[[br]]1) $90^\circ$ (tính chất tiếp tuyến).[[br]]2) $AB = AC$.[[br]]3) Cân tại $O$ vì $OB = OC$ là bán kính.[[br]]Dẫn"),
        ("stage:practice1", "teacher_note",
         r"làm nhanh Bài 1–3. Bài 1 dùng cho Ví dụ 1, Bài 4, Bài 5; Bài 2 là bước chuyển góc vuông dùng ở Ví dụ 2, Bài 6; Bài 3 rèn",
         r"làm nhanh Bài 1–3.[[br]]Bài 1 dùng cho Ví dụ 1, Bài 4, Bài 5.[[br]]Bài 2 là bước chuyển góc vuông dùng ở Ví dụ 2, Bài 6.[[br]]Bài 3 rèn"),
        ("noted:Nhắc lại kiến thức đã học", "text",
         r"thuộc đường trung trực của đoạn thẳng đó; điểm thuộc đường trung trực",
         r"thuộc đường trung trực của đoạn thẳng đó (Lớp 7).[[br]]$\bullet$\; Điểm thuộc đường trung trực"),
        ("noted:Nhắc lại kiến thức đã học", "text",
         r"song song với cạnh thứ ba; tam giác có đường trung tuyến",
         r"song song với cạnh thứ ba (Lớp 8).[[br]]$\bullet$\; Tam giác có đường trung tuyến"),
    ],
    "phieu-4-chung-minh-he-thuc-tich-bang-dong-dang.json": [
        ("stage:review", "teacher_note",
         r"Đáp án: $AB = AC$, $OB = OC$ nên $OA$ là đường trung trực của $BC$; các góc vuông gồm $\widehat{ABO}$, $\widehat{ACO}$ và các góc tại $H$; tổng hai góc nhọn bằng $90^\circ$.",
         r"Đáp án:[[br]]1) $AB = AC$, $OB = OC$ nên $OA$ là đường trung trực của $BC$.[[br]]2) Các góc vuông gồm $\widehat{ABO}$, $\widehat{ACO}$ và các góc tại $H$.[[br]]3) Tổng hai góc nhọn bằng $90^\circ$."),
        ("stage:practice2", "teacher_note",
         r"khoảng 7 phút trước Bài 5, 6; Ví dụ 2 và Ví dụ 3 mỗi ví dụ khoảng 10 phút trước Bài 7; Bài 5, 6 mỗi bài",
         r"khoảng 7 phút trước Bài 5, 6.[[br]]Ví dụ 2 và Ví dụ 3 mỗi ví dụ khoảng 10 phút trước Bài 7.[[br]]Bài 5, 6 mỗi bài"),
        ("stage:practice2", "teacher_note", r"vào vở). Ở Ví dụ 2", r"vào vở).[[br]]Ở Ví dụ 2"),
    ],
    "phieu-5-on-tap-chuong-v.json": [
        ("stage:review", "teacher_note", r"3 câu khởi động; GV nhấn mạnh", r"3 câu khởi động.[[br]]GV nhấn mạnh"),
        ("stage:reflection", "teacher_note", r"in thành phiếu riêng; HS tự vẽ", r"in thành phiếu riêng.[[br]]HS tự vẽ"),
        ("stage:reflection", "solution", r"$R^2 - r^2$; cạnh huyền; tia phân giác; $(O)$; g.g.",
         r"$R^2 - r^2$ · cạnh huyền · tia phân giác · $(O)$ · g.g"),
        ("noted:Nhắc lại kiến thức nền", "text", r"(g.g) suy ra đẳng thức tích; trường hợp",
         r"(g.g) suy ra đẳng thức tích.[[br]]$\bullet$\; \textbf{Tam giác đồng dạng} (Toán 8): trường hợp"),
        ("noted:Cung và hình quạt tròn", "text",
         r"số đo cung $n^\circ$: $l = \dfrac{n}{180}\pi R$;\quad $S_q",
         r"số đo cung $n^\circ$:[[br]]Độ dài cung: $l = \dfrac{n}{180}\pi R$.[[br]]Diện tích hình quạt tròn: $S_q"),
        ("noted:Hai tiếp tuyến cắt nhau", "text",
         r"tại $P$: $PA = PB$; $PO$ là tia phân giác của $\widehat{APB}$; $OP$ là",
         r"tại $P$:[[br]]$PA = PB$.[[br]]$PO$ là tia phân giác của $\widehat{APB}$.[[br]]$OP$ là"),
        ("noted:thay thẳng vào công thức bán kính", "text", r"công thức bán kính; viết nhầm",
         r"công thức bán kính.[[br]]- Viết nhầm"),
    ],
    "kiem-tra-chuong/de-kiem-tra-chuong-v.json": [
        # Câu 6 — nguyên văn đề Nghĩa Tân (giữ thêm "làm tròn" vì câu trả lời ngắn cần một đáp số)
        ("label:Câu 6.", "statement",
         r"được tạo bởi một hình chữ nhật có chiều rộng $1{,}2$ m, chiều dài $2$ m ghép với",
         r"được tạo bởi một mặt hình chữ nhật có kích thước $1{,}2 \times 2$ m ghép với"),
        ("label:Câu 6.", "statement", r"Tính diện tích mặt bàn đó (lấy", r"Tính diện tích mặt bàn của chiếc bàn ăn đó (lấy"),
        # Câu 7 — nguyên văn đề Ngọc Lâm T902
        ("label:Câu 7.", "statement",
         r"có dạng một hình quạt tròn tâm $O$. Biết chiều dài nan quạt (tính từ tâm $O$ đến mép ngoài của vành giấy)",
         r"có dạng một phần hình quạt tròn. Biết chiều dài nan quạt (tính từ tâm đến mép ngoài của vành giấy)"),
        ("label:Câu 7.", "statement",
         r"(Hình 2). Lấy $\pi \approx 3{,}14$ và làm tròn kết quả đến chữ số thập phân thứ nhất.",
         r"(Hình 2). (Lấy $\pi \approx 3{,}14$ và kết quả làm tròn đến phần mười)"),
        # Câu 8 — nguyên văn đề Xuân La
        ("label:Câu 8.", "statement", r"đoạn thẳng $AC$ cắt đường tròn $(O)$", r"$AC$ cắt đường tròn $(O)$"),
    ],
}


def khoi(seed, vi_tri):
    """Trả về (dict chứa trường)."""
    loai, _, khoa = vi_tri.partition(":")
    ra = []
    for s in seed["stages"]:
        if loai == "stage" and s.get("kind") == khoa:
            ra.append(s)
        for b in s.get("blocks", []):
            t = b.get("text", "")
            if loai == "label" and b.get("label") == khoa:
                ra.append(b)
            elif loai == "vd" and b.get("type") == "noted" and ("\\textbf{" + khoa + "}") in t:
                ra.append(b)
            elif loai == "noted" and b.get("type") in ("noted", "opener") and khoa in t:
                ra.append(b)
    if len(ra) != 1:
        raise SystemExit(f"{vi_tri}: thấy {len(ra)} khối")
    return ra[0]


def main():
    ghi = "--ghi" in sys.argv
    for ten, ds in SUA.items():
        p = D / ten
        seed = json.loads(p.read_text())
        for vi_tri, truong, cu, moi in ds:
            b = khoi(seed, vi_tri)
            goc = b.get(truong, "")
            n = goc.count(cu)
            if n != 1:
                raise SystemExit(f"{ten} {vi_tri} {truong}: khớp {n} lần — {cu[:70]}")
            b[truong] = goc.replace(cu, moi)
            print(f"✓ {ten[:9]} {vi_tri[:28]} {truong}: {cu[:45]}… → {moi[:45]}…")
        if ghi:
            p.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
            print("Đã ghi", p.relative_to(REPO))


if __name__ == "__main__":
    main()
