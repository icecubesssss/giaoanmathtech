#!/usr/bin/env python3
"""Sửa lỗi khách quan phiếu chương I lớp 9C sau đợt soát 30/12/2026 (quy trình mới).

Nguồn lỗi: việc Gemini ch1-p<k>-soat-3012 + Claude tự soát (SymPy, đọc seed). Mỗi thay thế phải khớp
ĐÚNG 1 lần trong trường chỉ định, không thì dừng. Sao lưu ở storage/thung-rac/2026-12-30-soat-ch1-5-9c/ch1/.
    .venv/bin/python scripts/sua_soat_ch1_3012.py [--ghi]
Vị trí: "Bài N." / "Ví dụ N." / ("noted", variant, chuỗi nhận diện) / ("tn", tiêu đề chặng) / ("para", chuỗi nhận diện).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-01-phuong-trinh-va-he-hai-phuong-trinh-bac-nhat-hai-an"

SUA = {
    "phieu-1-giai-he-phuong-trinh-the-cong-dat-an-phu.json": [
        # mục 10: nối hai ví dụ bằng ";" ở thẻ lý thuyết
        (("noted", "theory", "Tập nghiệm biểu diễn bởi đường thẳng"), "text",
         r"là đường thẳng $y=-2$; $x+0y=3$ là đường thẳng $x=3$.",
         r"là đường thẳng $y=-2$, $x+0y=3$ là đường thẳng $x=3$."),
        # mục 1 + 10: lời dặn GV sai sự thật (Bài 21 nghiệm (4;7), không phải phân số) và nối ý bằng ";"
        (("tn", "Luyện tập 2"), "teacher_note",
         r" Lưu ý Bài 21 có nghiệm là phân số; Bài 24 cho HS",
         r" Bài 24 cho HS"),
    ],
    "phieu-2-giai-bai-toan-bang-cach-lap-he-phuong-trinh.json": [
        (("noted", "note", "Nhắc lại kiến thức đã học"), "text",
         r"phương pháp cộng đại số; thử lại nghiệm", r"phương pháp cộng đại số, thử lại nghiệm"),
        (("tn", "Kiến thức cần nhớ"), "teacher_note",
         r"điều kiện của ẩn; lướt thẻ công thức.", r"điều kiện của ẩn, lướt thẻ công thức."),
        (("noted", "theory", r"\textit{Phần trăm.}"), "text",
         r"là $b\cdot\dfrac{a}{100}$; biết $a\%$", r"là $b\cdot\dfrac{a}{100}$.[[br]]Biết $a\%$"),
        (("noted", "theory", r"\textit{Phần trăm.}"), "text",
         r"giá gốc $\cdot(100\%-a\%)$; vượt mức (tăng)", r"giá gốc $\cdot(100\%-a\%)$.[[br]]Vượt mức (tăng)"),
        (("noted", "theory", r"\textit{Phần trăm.}"), "text",
         r"tiền gửi $\cdot$ lãi suất; cả vốn lẫn lãi", r"tiền gửi $\cdot$ lãi suất.[[br]]Cả vốn lẫn lãi"),
        (("noted", "theory", r"\textit{Phần trăm.}"), "text",
         r"$s=v\cdot t$; đổi phút ra giờ:", r"$s=v\cdot t$.[[br]]Đổi phút ra giờ:"),
        (("tn", "Luyện tập 1"), "teacher_note",
         r"(dùng thử lại nghiệm mọi bài sau); Bài 3, 5, 6, 8", r"(dùng thử lại nghiệm mọi bài sau).[[br]]Bài 3, 5, 6, 8"),
        (("tn", "Luyện tập 1"), "teacher_note", r"(cho Bài 22, 24, 25); Bài 9", r"(cho Bài 22, 24, 25).[[br]]Bài 9"),
        (("tn", "Luyện tập 1"), "teacher_note", r"(cho Bài 23); Bài 4", r"(cho Bài 23).[[br]]Bài 4"),
        (("tn", "Luyện tập 1"), "teacher_note", r"(cho Bài 16); Bài 11", r"(cho Bài 16).[[br]]Bài 11"),
        (("tn", "Luyện tập 1"), "teacher_note", r"(cho Bài 17); Bài 12--13", r"(cho Bài 17).[[br]]Bài 12--13"),
        (("tn", "Luyện tập 1"), "teacher_note", r"(cho Bài 15); Bài 10, 14", r"(cho Bài 15).[[br]]Bài 10, 14"),
        (("para", r"\textbf{Đích của buổi học:}"), "text",
         r"viết biểu thức; Bài 15--24 giải trọn", r"viết biểu thức.[[br]]Bài 15--24 giải trọn"),
        (("para", r"\textbf{Đích của buổi học:}"), "text",
         r"hình chữ nhật; Bài 25--26 vận dụng.", r"hình chữ nhật.[[br]]Bài 25--26 vận dụng."),
        (("tn", "Luyện tập 2"), "teacher_note", r"(HS tự làm ngay); Ví dụ 1", r"(HS tự làm ngay).[[br]]Ví dụ 1"),
        (("tn", "Luyện tập 2"), "teacher_note", r"(số, đơn giá); Ví dụ 2", r"(số, đơn giá).[[br]]Ví dụ 2"),
        (("tn", "Luyện tập 2"), "teacher_note", r"(lãi suất, vượt mức); Ví dụ 3", r"(lãi suất, vượt mức).[[br]]Ví dụ 3"),
        (("tn", "Luyện tập 2"), "teacher_note", r"(giảm giá một lần). Vận dụng:", r"(giảm giá một lần).[[br]]Vận dụng:"),
    ],
    "phieu-3-giai-bai-toan-bang-cach-lap-he-phuong-trinh-lam-chung-lam-rieng.json": [
        (("tn", "Kiến thức cần nhớ"), "teacher_note",
         r"chứ không cộng thời gian; hệ có", r"chứ không cộng thời gian.[[br]]Hệ có"),
        (("tn", "Luyện tập 1"), "teacher_note", r"dùng ở Bài 18--21; Bài 6--8", r"dùng ở Bài 18--21.[[br]]Bài 6--8"),
        (("tn", "Luyện tập 2"), "teacher_note", r"(chuyển động); Bài 14--17", r"(chuyển động).[[br]]Bài 14--17"),
        (("tn", "Luyện tập 2"), "teacher_note", r"(HS tự làm như Phiếu 2); Ví dụ 2", r"(HS tự làm như Phiếu 2).[[br]]Ví dụ 2"),
        (("tn", "Luyện tập 2"), "teacher_note", r"mức vận dụng; Bài 18 áp dụng", r"mức vận dụng, Bài 18 áp dụng"),
    ],
    "phieu-4-on-tap-chuong-i.json": [
        (("noted", "note", "Giải phương trình bậc nhất một ẩn"), "text",
         r"là $\dfrac{a}{100}x$; tiền lãi; năng suất $\dfrac1x$ công việc mỗi giờ",
         r"là $\dfrac{a}{100}x$, tiền lãi.[[br]]$\bullet$\; Năng suất $\dfrac1x$ công việc mỗi giờ"),
        (("noted", "theory", "Bước 1 (Lập hệ phương trình)"), "text",
         r"Bước 1 (Lập hệ phương trình): chọn hai ẩn và đặt điều kiện thích hợp; biểu diễn các đại lượng chưa biết theo ẩn; lập hai phương trình biểu thị mối quan hệ giữa các đại lượng.",
         r"Bước 1 (Lập hệ phương trình):[[br]]-- Chọn hai ẩn và đặt điều kiện thích hợp.[[br]]-- Biểu diễn các đại lượng chưa biết theo ẩn.[[br]]-- Lập hai phương trình biểu thị mối quan hệ giữa các đại lượng."),
        (("tn", "Luyện tập 1"), "teacher_note", r"(thay vào phương trình); Bài 4--7:", r"(thay vào phương trình).[[br]]Bài 4--7:"),
        (("tn", "Luyện tập 1"), "teacher_note", r"CẢ HAI phương trình; Bài 8:", r"CẢ HAI phương trình.[[br]]Bài 8:"),
        (("para", r"\textbf{Đích của buổi học:}"), "text", r"và nghiệm của nó; Bài 4--7", r"và nghiệm của nó.[[br]]Bài 4--7"),
        (("para", r"\textbf{Đích của buổi học:}"), "text", r"và nghiệm của hệ; Bài 8", r"và nghiệm của hệ.[[br]]Bài 8"),
        (("para", r"\textbf{Đích của buổi học:}"), "text", r"của phân thức; Bài 9--10", r"của phân thức.[[br]]Bài 9--10"),
        (("para", r"\textbf{Đích của buổi học:}"), "text", r"(có phá ngoặc); Bài 11--12 lập hệ; Bài 13 vận dụng.",
         r"(có phá ngoặc).[[br]]Bài 11--12 lập hệ.[[br]]Bài 13 vận dụng."),
        (("tn", "Luyện tập 2"), "teacher_note", r"(thế hoặc cộng đại số; Bài 10 phá ngoặc, thu gọn trước); Bài 11--12",
         r"(thế hoặc cộng đại số, Bài 10 phá ngoặc, thu gọn trước).[[br]]Bài 11--12"),
    ],
}


def tim(seed, vi_tri):
    for s in seed["stages"]:
        if isinstance(vi_tri, tuple) and vi_tri[0] == "tn":
            if s.get("title", "").startswith(vi_tri[1]):
                return s
            continue
        for b in s.get("blocks", []):
            if isinstance(vi_tri, tuple):
                if vi_tri[0] == "noted" and b.get("type") == "noted" and b.get("variant") == vi_tri[1] \
                        and vi_tri[2] in b.get("text", ""):
                    return b
                if vi_tri[0] == "para" and b.get("type") == "para" and vi_tri[1] in b.get("text", ""):
                    return b
            elif b.get("type") == "problem" and b.get("label") == vi_tri:
                return b
            elif b.get("type") == "noted" and b.get("text", "").startswith(r"\textbf{" + vi_tri + "}"):
                return b
    return None


def main() -> int:
    ghi = "--ghi" in sys.argv
    loi = 0
    for ten, ds in SUA.items():
        p = D / ten
        seed = json.loads(p.read_text())
        for vt, truong, cu, moi in ds:
            b = tim(seed, vt)
            if b is None:
                print("KHÔNG THẤY", ten, vt); loi += 1; continue
            n = b.get(truong, "").count(cu)
            if n != 1:
                print(f"KHỚP {n} LẦN", ten, vt, truong, cu[:60]); loi += 1; continue
            b[truong] = b[truong].replace(cu, moi)
            print("OK", ten[:9], vt, truong, "|", cu[:50], "→", moi[:50])
        if ghi and not loi:
            p.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n")
    if loi:
        print("CÓ LỖI, không ghi"); return 1
    print("ĐÃ GHI" if ghi else "(chạy thử — thêm --ghi để ghi)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
