"""Dựng bản ĐỀ TEST ĐẦU VÀO 60 phút cho lớp 6–9 từ đề CK1 chính thức số 1.

Yêu cầu KhanhNT 27/12/2026 ("đề 6789 cho 1 version nữa bỏ VDC và giảm xuống 60p để test đầu
vào HS"), Thầy chốt: chỉ bỏ câu VDC (lớp 7 không có VDC → bỏ Bài 5 cuối), dồn 0,5đ sang một
câu khác cho đủ 10 điểm, ghi 60 phút. Seed gốc KHÔNG đụng; bản mới nằm ở
inputs/seeds/lop-N/de-kiem-tra-dau-vao-60-phut/.

Chạy:  .venv/bin/python scripts/de_dau_vao_60_phut.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEEDS = ROOT / "inputs" / "seeds"
HET = {"type": "para", "text": r"\begin{center}\textit{$-$ HẾT $-$}\end{center}"}


def R(block: dict, field: str, old: str, new: str, count: int = 1) -> None:
    s = block[field]
    n = s.count(old)
    if n != count:
        raise SystemExit(f"[{field}] cần {count} lần, thấy {n}: {old[:80]!r}")
    block[field] = s.replace(old, new)


def cut(block: dict, field: str, start: str, end: str) -> None:
    """Xoá đoạn từ `start` tới hết `end` đầu tiên sau nó (một lần duy nhất)."""
    s = block[field]
    i = s.find(start)
    if i < 0 or s.find(start, i + 1) >= 0:
        raise SystemExit(f"[{field}] mốc cắt không duy nhất: {start[:80]!r}")
    j = s.find(end, i)
    if j < 0:
        raise SystemExit(f"[{field}] không thấy mốc kết: {end[:80]!r}")
    block[field] = s[:i] + s[j + len(end):]


def load(p: str) -> dict:
    return json.loads((SEEDS / p).read_text(encoding="utf-8"))


def save(grade: int, de: dict, mt: dict) -> None:
    out = SEEDS / f"lop-{grade}" / "de-kiem-tra-dau-vao-60-phut"
    out.mkdir(parents=True, exist_ok=True)
    de["slug"] = "de-kiem-tra-dau-vao-60-phut"
    mt["slug"] = "ma-tran-va-dap-an-dau-vao-60-phut"
    for d in (de, mt):
        (out / f"{d['slug']}.json").write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("ghi", out.relative_to(ROOT))


def drop_last_stage(d: dict, keep: list[dict] | None = None, title: str | None = None) -> None:
    """Bỏ câu VDC ở stage cuối: schema đòi đủ 5 chặng nên giữ stage, chỉ còn các block `keep`."""
    last = d["stages"][-1]
    last["blocks"] = list(keep or [])
    if title is not None:
        last["title"] = title


# ───────────────────────────── LỚP 6 ─────────────────────────────
def lop6() -> None:
    de = load("lop-6/de-cuoi-ki-1/de-kiem-tra-cuoi-ki-1-de-1.json")
    mt = load("lop-6/de-cuoi-ki-1/ma-tran-va-dap-an-cuoi-ki-1-de-1.json")
    de["title"], de["eyebrow"] = f"Đề test đầu vào lớp 6 (60 phút)", "LỚP 6 • ĐỀ TEST ĐẦU VÀO"
    mt["title"], mt["eyebrow"] = "Ma trận đề và đáp án chi tiết — Đề test đầu vào lớp 6 (60 phút)", "TÀI LIỆU GIÁO VIÊN • LỚP 6 • ĐỀ TEST ĐẦU VÀO"

    # Bài 3 nhận thêm 0,5đ: 1,5 → 2,0 (bước BCNN và bước kết luận mỗi bước 0,5đ)
    def bai3(b: dict, f: str) -> None:
        R(b, f, r"$\mathrm{BCNN}(10,12,15)=2^2\cdot3\cdot5=60$. \hfill \textit{(0,25đ)}",
          r"$\mathrm{BCNN}(10,12,15)=2^2\cdot3\cdot5=60$. \hfill \textit{(0,5đ)}")
        R(b, f, r"quyển sách. \hfill \textit{(0,25đ)}", r"quyển sách. \hfill \textit{(0,5đ)}")

    b3 = de["stages"][2]["blocks"][1]
    R(b3, "statement", r"\textbf{(1,5 điểm)}", r"\textbf{(2,0 điểm)}")
    bai3(b3, "solution")
    drop_last_stage(de, keep=[HET])

    s0 = mt["stages"][0]
    s0["title"] = "Ma trận đề test đầu vào"
    k = s0["blocks"][0]
    R(k, "text", "Bài 3 bài toán thực tế BCNN/ƯCLN (1,5đ;", "Bài 3 bài toán thực tế BCNN/ƯCLN (2,0đ;")
    R(k, "text", " · Bài 5 vận dụng cao (0,5đ; 24/24 đề)", "")
    cut(k, "text", r"\textbf{Vai trò:}", "để đo năng lực chứ không đo trí nhớ.")
    k["text"] += (r"\textbf{Vai trò:} đề TEST ĐẦU VÀO 60 phút -- rút gọn từ đề kiểm tra chính "
                  r"thức số 1 cuối kì I: bỏ câu vận dụng cao (Bài 5), dồn 0,5 điểm vào Bài 3. "
                  r"Cột \textit{Phút} là thời gian ước tính học sinh làm từng câu.")
    m = s0["blocks"][1]
    R(m, "text", "MA TRẬN ĐỀ KIỂM TRA CHÍNH THỨC SỐ 1 -- CUỐI HỌC KÌ I TOÁN 6 (90 phút)",
      "MA TRẬN ĐỀ TEST ĐẦU VÀO -- TOÁN 6 (60 phút)")
    R(m, "text", "Cụm CM số 14 2,5đ,", "Cụm CM số 14 3,0đ,")
    R(m, "text", ", Chương Mỹ 0,5đ (mỗi", " (mỗi")
    R(m, "text", "Bài 3 & Bài toán thực tế BCNN & Ch.II & VD & 1,5 & 12",
      "Bài 3 & Bài toán thực tế BCNN & Ch.II & VD & 2,0 & 12")
    cut(m, "text", "Bài 5 & Chứng minh hai số nguyên tố cùng nhau", "\\\\ \\hline\n")
    R(m, "text", r"\textbf{10,0} & \textbf{82}", r"\textbf{10,0} & \textbf{74}")
    t = s0["blocks"][2]
    R(t, "text", r"II. Tính chia hết & 0,5 & -- & 1,5 & 0,5 &", r"II. Tính chia hết & 0,5 & -- & 2,0 & -- &")
    R(t, "text", r"\textbf{3,0} & \textbf{2,75} & \textbf{3,75} & \textbf{0,5}",
      r"\textbf{3,0} & \textbf{2,75} & \textbf{4,25} & \textbf{0,0}")
    R(t, "text", r"30\% & 28\% & 38\% & 5\%", r"30\% & 27,5\% & 42,5\% & 0\%")

    s3 = mt["stages"][3]
    R(s3["blocks"][0], "text", "BÀI 3 (1,5 điểm)", "BÀI 3 (2,0 điểm)")
    bai3(s3["blocks"][1], "text")
    tong = mt["stages"][4]["blocks"][2]
    assert tong["text"].startswith(r"\textbf{Tổng: 10,0 điểm.}")
    drop_last_stage(mt, keep=[tong], title="Tổng điểm")
    save(6, de, mt)


# ───────────────────────────── LỚP 7 ─────────────────────────────
def lop7() -> None:
    de = load("lop-7/de-cuoi-ki-1/de-kiem-tra-cuoi-ki-1-de-1.json")
    mt = load("lop-7/de-cuoi-ki-1/ma-tran-va-dap-an-cuoi-ki-1-de-1.json")
    de["title"], de["eyebrow"] = f"Đề test đầu vào lớp 7 (60 phút)", "LỚP 7 • ĐỀ TEST ĐẦU VÀO"
    mt["title"], mt["eyebrow"] = "Ma trận đề và đáp án chi tiết — Đề test đầu vào lớp 7 (60 phút)", "TÀI LIỆU GIÁO VIÊN • LỚP 7 • ĐỀ TEST ĐẦU VÀO"

    # Đề lớp 7 không có câu VDC → bỏ Bài 5 (0,5đ) và bỏ câu c hình Bài 4c (0,5đ).
    # Dồn 0,5đ vào Bài 3 (a: 0,75đ, b: 0,75đ) và 0,5đ vào Bài 4b (1,0đ → 1,5đ).
    b3 = de["stages"][2]["blocks"][0]
    R(b3, "statement", r"\textbf{(1,0 điểm)}", r"\textbf{(1,5 điểm)}")
    if "solution" in b3:
        R(b3, "solution", r"\textbf{a) (0,5đ)}", r"\textbf{a) (0,75đ)}")
        R(b3, "solution", r"\textbf{b) (0,5đ)}", r"\textbf{b) (0,75đ)}")
        R(b3, "solution", r"\textit{(0,5đ)}", r"\textit{(0,75đ)}", count=b3["solution"].count(r"\textit{(0,5đ)}") or 1)

    def bai4_bo_c(b: dict, f: str) -> None:
        # Bỏ điểm I và đoạn EF trên hình vẽ TikZ (chỉ dùng cho câu c)
        R(b, f, "\\coordinate (I) at (0, 1.124);\n", "")
        R(b, f, "\\draw[thick] (E) -- (F);\n", "")
        R(b, f, "\\node[above right] at (I) {$I$};\n", "")
        # Bỏ dòng c) trong bảng GT - KL
        R(b, f, r" \\ & \text{c) } I\text{ là trung điểm của } EF", "")
        R(b, f, r" \\ & \text{c) } 3\text{ điểm } A, I, D\text{ thẳng hàng}", "")
        # Dồn 0,5đ từ câu c sang câu b: 1,0đ → 1,5đ (0,25→0,5 ở bước góc vuông và 0,25→0,5 ở bước kết luận)
        R(b, f, r"\textbf{b) (1,0đ)}", r"\textbf{b) (1,5đ)}")
        R(b, f, r"nên $\widehat{DFA} = 90^\circ$. \hfill \textit{(0,25đ)}",
          r"nên $\widehat{DFA} = 90^\circ$. \hfill \textit{(0,5đ)}")
        R(b, f, r"(hai cạnh tương ứng). \hfill \textit{(0,25đ)}",
          r"(hai cạnh tương ứng). \hfill \textit{(0,5đ)}")
        # Cắt toàn bộ lời giải câu c
        cut(b, f, r" [[br]] \textbf{c) (0,5đ)}", r"thẳng hàng. \hfill \textit{(0,25đ)}")

    b4 = de["stages"][3]["blocks"][0]
    R(b4, "statement",
      r" [[br]] c) Gọi $I$ là trung điểm của $EF$. Chứng minh 3 điểm $A, I, D$ thẳng hàng.",
      "")
    bai4_bo_c(b4, "solution")
    drop_last_stage(de, keep=[HET])

    s0 = mt["stages"][0]
    s0["title"] = "Ma trận đề test đầu vào"
    k = s0["blocks"][0]
    R(k, "text", "Bài 3 biểu đồ (1,0đ)", "Bài 3 biểu đồ (1,5đ)")
    R(k, "text", " · Bài 5 bài toán phân hoá (0,5đ): bài thực tế nhiều bước hoặc vận dụng cao "
                 "(giá trị lớn nhất -- nhỏ nhất, bất đẳng thức)", "")
    cut(k, "text", r"\textbf{Vai trò:}", "KHÔNG dùng trong 3 đề ôn.")
    R(k, "text", r"[[br]]  [[br]]", r"[[br]] \textbf{Vai trò:} đề TEST ĐẦU VÀO 60 phút -- rút gọn "
      r"từ đề kiểm tra chính thức số 1 cuối kì I: bỏ câu phân hoá cuối (Bài 5) và câu c hình (Bài 4c), "
      r"dồn 0,5 điểm vào Bài 3 và 0,5 điểm vào Bài 4b. [[br]]")
    m = s0["blocks"][1]
    R(m, "text", "MA TRẬN ĐỀ KIỂM TRA CHÍNH THỨC SỐ 1 -- CUỐI HỌC KÌ I TOÁN 7 (90 phút)",
      "MA TRẬN ĐỀ TEST ĐẦU VÀO -- TOÁN 7 (60 phút)")
    R(m, "text", "Bài 3a & Biểu đồ hình quạt tròn & V & NB & 0,5", "Bài 3a & Biểu đồ hình quạt tròn & V & NB & 0,75")
    R(m, "text", "Bài 3b & Biểu đồ hình quạt tròn & V & TH & 0,5", "Bài 3b & Biểu đồ hình quạt tròn & V & TH & 0,75")
    R(m, "text", "Bài 4b & Từ tam giác bằng nhau suy ra & IV & VD & 1,0",
      "Bài 4b & Từ tam giác bằng nhau suy ra & IV & VD & 1,5")
    cut(m, "text", "Bài 4c & Từ tam giác bằng nhau suy ra", "\\\\ \\hline\n")
    cut(m, "text", "Bài 5 & Bài toán thực tế số hữu tỉ, số thực", "\\\\ \\hline\n")
    t = s0["blocks"][2]
    R(t, "text", r"II. Số thực & 1,0 & 0,5 & 0,5 & -- & \textbf{2,0}", r"II. Số thực & 1,0 & 0,5 & -- & -- & \textbf{1,5}")
    R(t, "text", r"V. Thu thập và biểu diễn dữ liệu & 0,5 & 0,5 & -- & -- & \textbf{1,0}",
      r"V. Thu thập và biểu diễn dữ liệu & 0,75 & 0,75 & -- & -- & \textbf{1,5}")
    R(t, "text", r"\textbf{3,0} & \textbf{5,0} & \textbf{2,0} & \textbf{0,0}",
      r"\textbf{3,25} & \textbf{5,25} & \textbf{1,5} & \textbf{0,0}")
    R(t, "text", r"30\% & 50\% & 20\% & 0\%", r"32,5\% & 52,5\% & 15\% & 0\%")

    s3 = mt["stages"][3]
    R(s3["blocks"][0], "text", "BÀI 3 (1,0 điểm)", "BÀI 3 (1,5 điểm)")
    a = s3["blocks"][1]
    R(a, "text", r"\textbf{a) (0,5đ)}", r"\textbf{a) (0,75đ)}")
    R(a, "text", r"\textbf{b) (0,5đ)}", r"\textbf{b) (0,75đ)}")
    R(a, "text", r"\hfill \textit{(0,5đ)}", r"\hfill \textit{(0,75đ)}", count=2)
    bai4_bo_c(s3["blocks"][3], "text")
    tong = mt["stages"][4]["blocks"][2]
    assert tong["text"].startswith(r"\textbf{Tổng: 10,0 điểm.}")
    drop_last_stage(mt, keep=[tong], title="Tổng điểm")
    save(7, de, mt)


# ───────────────────────────── LỚP 8 ─────────────────────────────
def lop8() -> None:
    de = load("lop-8/de-on-tap-cuoi-ki-1/de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1.json")
    mt = load("lop-8/de-on-tap-cuoi-ki-1/ma-tran-va-dap-an-ck1-chinh-thuc-so-1.json")
    de["title"], de["eyebrow"] = f"Đề test đầu vào lớp 8 (60 phút)", "LỚP 8 • ĐỀ TEST ĐẦU VÀO"
    mt["title"], mt["eyebrow"] = "Ma trận đề và đáp án chi tiết — Đề test đầu vào lớp 8 (60 phút)", "TÀI LIỆU GIÁO VIÊN • LỚP 8 • ĐỀ TEST ĐẦU VÀO"

    # Bài 4 nhận thêm 0,5đ từ Bài 6 (VDC): 1,0 → 1,5
    def bai4(b: dict, f: str) -> None:
        R(b, f, r"(tính chất đường trung bình của tam giác). \hfill \textit{(0,25đ)}",
          r"(tính chất đường trung bình của tam giác). \hfill \textit{(0,5đ)}")
        R(b, f, r"= 9\text{ m}$. \hfill \textit{(0,25đ)}", r"= 9\text{ m}$. \hfill \textit{(0,5đ)}")

    # Bài 5 bỏ câu c (1,0đ, 10′), dồn 1,0đ vào Bài 5b (1,0 → 2,0đ), giữ nguyên 5a (1,0đ)
    def bai5_tikz(b: dict, f: str) -> None:
        R(b, f, "  \\coordinate (O) at (0.720,0.960);\n  \\coordinate (I) at (1.440,0.960);\n", "")
        R(b, f, "  \\draw (E)--(K);\n  \\draw[dashed, thick] (O)--(I);\n", "")
        R(b, f, "  \\fill (O) circle (1.5pt);\n  \\node[left=3pt] at (O) {$O$};\n"
                "  \\fill (I) circle (1.5pt);\n  \\node[above right=2pt] at (I) {$I$};\n", "")

    def bai5_b(b: dict, f: str) -> None:
        R(b, f, r"\textbf{b) (1,0đ)}", r"\textbf{b) (2,0đ)}")
        R(b, f, r"$EH = AF$ (tính chất hình chữ nhật). \hfill \textit{(0,25đ)}",
          r"$EH = AF$ (tính chất hình chữ nhật). \hfill \textit{(0,5đ)}")
        R(b, f, r"suy ra $EH \parallel FK$. \hfill \textit{(0,25đ)}",
          r"suy ra $EH \parallel FK$. \hfill \textit{(0,5đ)}")
        R(b, f, r"suy ra $EH = FK$. \hfill \textit{(0,25đ)}",
          r"suy ra $EH = FK$. \hfill \textit{(0,5đ)}")
        R(b, f, r"Vậy tứ giác $EHKF$ là hình bình hành. \hfill \textit{(0,25đ)}",
          r"Vậy tứ giác $EHKF$ là hình bình hành. \hfill \textit{(0,5đ)}")

    b4 = de["stages"][2]["blocks"][1]
    R(b4, "statement", r"\textbf{(1,0 điểm)} [[br]] Ông An", r"\textbf{(1,5 điểm)} [[br]] Ông An")
    bai4(b4, "solution")

    b5 = de["stages"][3]["blocks"][0]
    R(b5, "statement", r"b) \textbf{(1,0 điểm)}", r"b) \textbf{(2,0 điểm)}")
    R(b5, "statement",
      r" [[br]] c) \textbf{(1,0 điểm)} Gọi $O$ là giao điểm của $AH$ và $EF$, $I$ là giao điểm của $HF$ và $EK$. Chứng minh rằng $OI \parallel AC$ và $OI = \dfrac{1}{4}AK$.",
      "")
    bai5_tikz(b5, "solution")
    bai5_b(b5, "solution")
    cut(b5, "solution", r" [[br]] \textbf{c) (1,0đ)}", r"\dfrac{1}{4}AK$. \hfill \textit{(0,25đ)}")

    het = de["stages"][4]["blocks"][1]
    assert "HẾT" in het["text"]
    drop_last_stage(de, keep=[het])

    s0 = mt["stages"][0]
    s0["title"] = "Ma trận đề test đầu vào"
    k = s0["blocks"][0]
    R(k, "text", r"\textbf{ĐỀ KIỂM TRA CUỐI HỌC KÌ I -- ĐỀ CHÍNH THỨC SỐ 1 TOÁN 8 (KNTT)} (90 phút -- 8 câu trắc nghiệm, 6 bài tự luận).",
      r"\textbf{ĐỀ TEST ĐẦU VÀO -- TOÁN 8 (KNTT)} (60 phút -- 8 câu trắc nghiệm, 5 bài tự luận). "
      r"Rút gọn từ đề kiểm tra chính thức số 1 cuối kì I: bỏ câu vận dụng cao (Bài 6) và câu c hình (Bài 5c), "
      r"dồn 0,5 điểm vào Bài 4 và 1,0 điểm vào Bài 5b. "
      r"Cột \textit{Phút} là thời gian ước tính học sinh làm từng câu.")
    R(k, "text", "Bài 4 (1,0đ)", "Bài 4 (1,5đ)")
    R(k, "text", "hình chữ nhật, hình bình hành và đường trung bình của tam giác",
      "hình chữ nhật và hình bình hành")
    R(k, "text", " · Bài 6 (0,5đ) VDC Giá trị nhỏ nhất của đa thức hai biến", "")
    m = s0["blocks"][1]
    R(m, "text", "MA TRẬN ĐỀ KIỂM TRA CUỐI HỌC KÌ I -- ĐỀ CHÍNH THỨC SỐ 1 (90 PHÚT)",
      "MA TRẬN ĐỀ TEST ĐẦU VÀO -- TOÁN 8 (60 PHÚT)")
    R(m, "text", r"Thanh Trì (2,0đ - 20\%), Ba Đình (1,75đ - 17,5\%)", r"Thanh Trì (2,5đ - 25\%), Ba Đình (1,25đ - 12,5\%)")
    R(m, "text", "& HH IV & TH & 1,0 & 8 & THCS Tam Hiệp", "& HH IV & TH & 1,5 & 8 & THCS Tam Hiệp")
    R(m, "text", "Bài 5.b & Chứng minh tứ giác là hình bình hành nối từ tính chất hình chữ nhật & HH III & TH & 1,0 & 8",
      "Bài 5.b & Chứng minh tứ giác là hình bình hành nối từ tính chất hình chữ nhật & HH III & TH & 2,0 & 8")
    cut(m, "text", "Bài 5.c & Chứng minh song song", "\\\\ \\hline\n")
    cut(m, "text", "Bài 6 & Tìm giá trị nhỏ nhất", "\\\\ \\hline\n")
    R(m, "text", r"\textbf{10,0} & \textbf{84}", r"\textbf{10,0} & \textbf{68}")
    t = s0["blocks"][2]
    R(t, "text", r"& 0,75 & 3,75 & 0 & 0,5 & \textbf{5,0}", r"& 0,75 & 3,75 & 0 & 0 & \textbf{4,5}")
    R(t, "text", r"& 0,25 & 3,75 & 1,0 & 0 & \textbf{5,0}", r"& 0,25 & 5,25 & 0 & 0 & \textbf{5,5}")
    R(t, "text", r"\textbf{1,0} & \textbf{7,5} & \textbf{1,0} & \textbf{0,5}", r"\textbf{1,0} & \textbf{9,0} & \textbf{0} & \textbf{0}")
    R(t, "text", r"10\% & 75\% & 10\% & 5\%", r"10\% & 90\% & 0\% & 0\%")
    cut(s0["blocks"][3], "text", "Bài 5.c & Nhầm tỉ số đường trung bình", "\\\\ \\hline\n")
    R(s0["blocks"][4], "text", "Bài thi chính thức 90 phút.", "Bài test đầu vào 60 phút.")

    s3 = mt["stages"][3]
    R(s3["blocks"][0], "text", "BÀI 4 (1,0 điểm)", "BÀI 4 (1,5 điểm)")
    bai4(s3["blocks"][2], "text")
    bai5_tikz(s3["blocks"][5], "tikz")
    bai5_b(s3["blocks"][7], "text")
    # Bỏ block đáp án câu 5c (index 8) và cập nhật lưu ý chấm (index 9 → sau khi pop là index 8)
    assert s3["blocks"][8]["text"].startswith(r"\textbf{c) (1,0đ)}")
    s3["blocks"].pop(8)
    R(s3["blocks"][8], "text",
      "nối mượt từ hình chữ nhật sang hình bình hành và kết nối đường trung bình của tam giác.",
      "nối mượt từ hình chữ nhật sang hình bình hành.")

    s4 = mt["stages"][4]["blocks"]
    bd, tong = s4[3], s4[4]
    assert bd["text"].startswith(r"\textbf{BIỂU ĐIỂM TỔNG HỢP}") and tong["text"].startswith(r"\textbf{Tổng: 10,0")
    R(bd, "text", r"\textbf{Bài 4. (1,0đ):} Bài 4.a 1,0đ", r"\textbf{Bài 4. (1,5đ):} Bài 4.a 1,5đ")
    R(bd, "text", r"\textbf{Bài 5. (3,0đ):} Bài 5.a 1,0đ $-$ Bài 5.b 1,0đ $-$ Bài 5.c 1,0đ",
      r"\textbf{Bài 5. (3,0đ):} Bài 5.a 1,0đ $-$ Bài 5.b 2,0đ")
    R(bd, "text", r" [[br]] \textbf{Bài 6. (0,5đ):} Bài 6 0,5đ", "")
    # Bỏ "bản đồ dạng qua 3 đề" + "phiếu đánh giá 3 đề": chỉ đúng cho bộ 3 đề chính thức 90′
    drop_last_stage(mt, keep=[bd, tong], title="Biểu điểm tổng hợp")
    save(8, de, mt)


# ───────────────────────────── LỚP 9 ─────────────────────────────
def lop9() -> None:
    de = load("lop-9/de-on-tap-cuoi-ki-1/de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1.json")
    mt = load("lop-9/de-on-tap-cuoi-ki-1/ma-tran-va-dap-an-ck1-chinh-thuc-so-1.json")
    de["title"], de["eyebrow"] = f"Đề test đầu vào lớp 9 (60 phút)", "LỚP 9 • ĐỀ TEST ĐẦU VÀO"
    mt["title"], mt["eyebrow"] = "Ma trận đề và đáp án chi tiết — Đề test đầu vào lớp 9 (60 phút)", "TÀI LIỆU GIÁO VIÊN • LỚP 9 • ĐỀ TEST ĐẦU VÀO"

    # Bài III nhận thêm 0,5đ từ Bài V (VDC): ý 2) 1,0 → 1,5
    def bai3(b: dict, f: str) -> None:
        R(b, f, r"\textbf{2) (1,0đ)}", r"\textbf{2) (1,5đ)}")
        R(b, f, r"\approx 10939{,}8$ ($\text{cm}^2$). \hfill \textit{(0,25đ)}",
          r"\approx 10939{,}8$ ($\text{cm}^2$). \hfill \textit{(0,5đ)}")
        R(b, f, r"khoảng $10939{,}8\text{ cm}^2$. \hfill \textit{(0,25đ)}",
          r"khoảng $10939{,}8\text{ cm}^2$. \hfill \textit{(0,5đ)}")

    # Bài IV bỏ câu c (0,5đ, 13′), dồn 0,5đ vào Bài IV.b (1,5 → 2,0đ; 2 ý mỗi ý 1,0đ), giữ nguyên IV.a (1,0đ)
    def bai4_tikz(b: dict, f: str) -> None:
        R(b, f, "  \\coordinate (D) at (-1.6848,0.6336);\n  \\coordinate (E) at (3.8448,-0.6336);\n", "")
        R(b, f, "  \\draw (O)--(D);\n  \\draw (B)--(E);\n", "  \\draw (A)--(B);\n")
        R(b, f, "  \\draw (B)--(D);\n  \\draw (D)--(C);\n  \\draw (D)--(E);\n", "")
        R(b, f, "  \\fill (D) circle (1.4pt); \\node[left=2pt] at (D) {$D$};\n"
                "  \\fill (E) circle (1.4pt); \\node[right=2pt] at (E) {$E$};\n", "")

    def bai4_b(b: dict, f: str) -> None:
        R(b, f, r"\textbf{b) (1,5đ)}", r"\textbf{b) (2,0đ)}")
        R(b, f, r"suy ra $\widehat{OHB} = 90^\circ$. \hfill \textit{(0,25đ)}",
          r"suy ra $\widehat{OHB} = 90^\circ$. \hfill \textit{(0,5đ)}")
        R(b, f, r"nên $OH \cdot OA = R^2$ (điều phải chứng minh). \hfill \textit{(0,25đ)}",
          r"nên $OH \cdot OA = R^2$ (điều phải chứng minh). \hfill \textit{(0,5đ)}")

    b3 = de["stages"][2]["blocks"][0]
    R(b3, "statement", r"\textbf{(1,5 điểm)} \par", r"\textbf{(2,0 điểm)} \par")
    R(b3, "statement", r"2) \textbf{(1,0 điểm)}", r"2) \textbf{(1,5 điểm)}")
    bai3(b3, "solution")

    b4 = de["stages"][3]["blocks"][0]
    R(b4, "statement", r"b) \textbf{(1,5 điểm)}", r"b) \textbf{(2,0 điểm)}")
    R(b4, "statement",
      r" [[br]] c) \textbf{(0,5 điểm)} Lấy điểm $D$ trên $(O)$ ($D \ne C$) sao cho $BD = BC$. Trên tia $BA$, lấy điểm $E$ sao cho $BE = DC$. Chứng minh $OA, BC$ và $DE$ đồng quy.",
      "")
    bai4_tikz(b4, "solution")
    bai4_b(b4, "solution")
    cut(b4, "solution", r" [[br]] \textbf{c) (0,5đ)}", r"tại $H$ (điều phải chứng minh). \hfill \textit{(0,25đ)}")

    het = de["stages"][4]["blocks"][1]
    assert "HẾT" in het["text"]
    drop_last_stage(de, keep=[het])

    s0 = mt["stages"][0]
    s0["title"] = "Ma trận đề test đầu vào"
    m = s0["blocks"][0]
    R(m, "text", "MA TRẬN ĐỀ CHÍNH THỨC 1 -- CUỐI HỌC KÌ I TOÁN 9 (90 PHÚT)",
      "MA TRẬN ĐỀ TEST ĐẦU VÀO -- TOÁN 9 (60 PHÚT)")
    R(m, "text", r"Chuẩn cấu trúc Công văn 6950/SGDĐT-GDTrH-GDTH (04/12/2026): $5$ câu -- $11$ ý, Tự luận $100\%$, thời gian $90$ phút.",
      r"Rút gọn từ đề chính thức 1 cuối kì I (khuôn Công văn 6950): bỏ câu vận dụng cao (Bài V) và câu c hình (Bài IV.c), "
      r"dồn 0,5 điểm vào Bài III và 0,5 điểm vào Bài IV.b; "
      r"còn $4$ câu -- $9$ ý, tự luận $100\%$, thời gian $60$ phút. Cột \textit{Phút} là thời gian ước tính học sinh làm từng câu.")
    R(m, "text", "(hình vành khuyên) & HH V & VD & 1,0 & 8", "(hình vành khuyên) & HH V & VD & 1,5 & 8")
    R(m, "text", "IV2 & Chứng minh $OA$ là trung trực của $BC$ và $OH \\cdot OA = R^2$ qua tam giác đồng dạng (g.g) & HH V & TH & 1,5 & 10",
      "IV2 & Chứng minh $OA$ là trung trực của $BC$ và $OH \\cdot OA = R^2$ qua tam giác đồng dạng (g.g) & HH V & TH & 2,0 & 10")
    cut(m, "text", "\n\\begin{tabular}{|p{1.0cm}|p{5.4cm}|p{1.3cm}|p{0.8cm}|p{0.9cm}|p{0.8cm}|p{3.4cm}|}\nIV3 &",
        "\\\\ \\hline\n\\end{tabular}\\par\\nointerlineskip")
    cut(m, "text", "V & Bài toán thực tế cực trị: gập tôn", "\\\\ \\hline\n")
    R(m, "text", r"\textbf{10,0} & \textbf{88}", r"\textbf{10,0} & \textbf{68}")
    t = s0["blocks"][1]
    R(t, "text", r"Đại số (Chương I, II, III) & 0,5 & 4,0 & 0,5 & 0,5 & \textbf{5,5}",
      r"Đại số (Chương I, II, III) & 0,5 & 4,0 & 0,5 & 0 & \textbf{5,0}")
    R(t, "text", r"Hình học (Chương IV, V) & 1,5 & 1,5 & 1,5 & 0 & \textbf{4,5}",
      r"Hình học (Chương IV, V) & 1,5 & 2,0 & 1,5 & 0 & \textbf{5,0}")
    R(t, "text", r"\textbf{2,0} & \textbf{5,5} & \textbf{2,0} & \textbf{0,5}",
      r"\textbf{2,0} & \textbf{6,0} & \textbf{2,0} & \textbf{0}")
    R(t, "text", r"20\% & 55\% & 20\% & 5\%", r"20\% & 60\% & 20\% & 0\%")
    cut(s0["blocks"][3], "text", "\n\\begin{tabular}{|p{1.6cm}|p{3.6cm}|p{4.5cm}|p{5.0cm}|}\nBài IV.c &",
        "\\\\ \\hline\n\\end{tabular}\\par\\nointerlineskip")
    cut(s0["blocks"][3], "text", "\n\\begin{tabular}{|p{1.6cm}|p{3.6cm}|p{4.5cm}|p{5.0cm}|}\nBài V &",
        "\\\\ \\hline\n\\end{tabular}\\par\\nointerlineskip")

    s3 = mt["stages"][3]
    R(s3["blocks"][0], "text", "BÀI III (1,5 điểm)", "BÀI III (2,0 điểm)")
    bai3(s3["blocks"][3], "text")
    bai4_tikz(s3["blocks"][6], "tikz")
    bai4_b(s3["blocks"][8], "text")
    # Bỏ block đáp án câu IV.c (index 9)
    assert s3["blocks"][9]["text"].startswith(r"\textbf{c) (0,5đ)}")
    s3["blocks"].pop(9)
    tong = {"type": "para", "text": r"\textbf{Tổng: 10,0 điểm.} Học sinh làm cách khác đúng vẫn cho điểm "
                                    r"tối đa từng phần."}
    # Bỏ Bài V + "bản đồ dạng qua 3 đề" + "phiếu theo dõi 3 đề" (chỉ đúng cho bộ 3 đề 90′)
    drop_last_stage(mt, keep=[tong], title="Tổng điểm")
    save(9, de, mt)


if __name__ == "__main__":
    lop6(); lop7(); lop8(); lop9()
