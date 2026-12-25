"""Unit tests cho `de_thi_gate` và `print_gate.check_overfull_log`."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from src.validators.de_thi_gate import check_de_thi
from src.validators.print_gate import check_overfull_log


def _lesson(blocks, *, theme="de_thi", slug="de-kiem-tra-cuoi-ki-1-de-1",
            title="Đề kiểm tra CK1", grade_label="Lớp 7"):
    st = SimpleNamespace(kind="practice1", number=1, title="Phần II", blocks=blocks)
    return SimpleNamespace(theme=theme, slug=slug, title=title, grade_label=grade_label, stages=[st])


def _prob(statement="", solution="", options=None, label="Bài 1."):
    return SimpleNamespace(type="problem", label=label, statement=statement, solution=solution, options=options or [])


def _para(text=""):
    return SimpleNamespace(type="para", text=text)


def test_skip_non_de_thi():
    ls = _lesson([_prob("Câu 1", options=["A", "B", "C"])], theme="phieu")
    errs, warns = check_de_thi(ls)
    assert errs == [] and warns == []


def test_mcq_phai_du_4_phuong_an():
    ls = _lesson([_prob("Chọn đúng:", options=["1", "2", "3"], label="Câu 1.")])
    errs, _ = check_de_thi(ls)
    assert any("3 phương án" in e for e in errs)

    ls_ok = _lesson([_prob("Chọn đúng:", options=["1", "2", "3", "4"], label="Câu 1.")])
    errs_ok, _ = check_de_thi(ls_ok)
    assert errs_ok == []


def test_goc_sai_chuan_va_tia_hop_le():
    ls_bad = _lesson([_prob(r"Tính $\widehat{cBE}$.", label="Bài 4.")])
    errs, _ = check_de_thi(ls_bad)
    assert any("cBE" in e for e in errs)

    ls_ok = _lesson([_prob(r"Tính $\widehat{xBE}$ và $\widehat{xOy}$.", label="Bài 4.")])
    errs_ok, _ = check_de_thi(ls_ok)
    assert errs_ok == []


def test_tabular_cung_va_dinh_chu():
    ls_wide = _lesson([_prob(r"\par\noindent\begin{tabular}{@{}p{3.9cm}p{3.9cm}p{3.9cm}p{3.9cm}@{}}a&b&c&d\end{tabular}")])
    errs, _ = check_de_thi(ls_wide)
    assert any("15.6cm" in e for e in errs)

    ls_mp = _lesson([_prob(r"\par\noindent\begin{minipage}[c]{0.6\linewidth}\begin{tabular}{@{}p{16cm}@{}}A\end{tabular}\end{minipage}")])
    errs_mp, _ = check_de_thi(ls_mp)
    assert any("trong minipage" in e for e in errs_mp)

    ls_dinh = _lesson([_para("Bảng thống kê:\n\\begin{tabular}{|l|c|}\\hline A & B \\\\ \\hline\\end{tabular}")])
    errs_d, _ = check_de_thi(ls_dinh)
    assert any("dính ngay sau chữ" in e for e in errs_d)

    ls_ok = _lesson([_para("Bảng thống kê: [[br]] \\begin{tabular}{|l|c|}\\hline A & B \\\\ \\hline\\end{tabular}")])
    errs_ok, _ = check_de_thi(ls_ok)
    assert errs_ok == []


def test_minipage_rong_dau_de():
    ls = _lesson([_prob(
        r"\begin{minipage}[t]{0.62\linewidth}Đề\end{minipage}\hfill"
        r"\begin{minipage}[t]{0.35\linewidth}Hình\end{minipage}",
        label="Bài 4.",
    )])
    errs, _ = check_de_thi(ls)
    assert any("0.97\\linewidth" in e for e in errs)

    ls_ok = _lesson([_prob(
        r"\par\noindent\begin{minipage}[t]{0.62\linewidth}Đề\end{minipage}\hfill"
        r"\begin{minipage}[t]{0.35\linewidth}Hình\end{minipage}",
        label="Bài 4.",
    )])
    assert check_de_thi(ls_ok)[0] == []


def test_warnings_lai_suat_khoang_trang():
    ls = _lesson([
        _prob("Gửi ngân hàng với lãi suất 5\\% và lãi suất 7\\%.", label="Bài 3."),
        _prob("Tính 34 mm +16 mm = ... cm.", label="Bài 4."),
        _prob(r"\textbf{(0,5 điểm)} Mua 8 bánh pizza giảm giá và 35 cốc trà sữa, tính tổng tiền.", label="Bài 5."),
    ], grade_label="Lớp 7")
    errs, warns = check_de_thi(ls)
    assert errs == []
    assert any("lãi suất" in w for w in warns)
    assert any("khoảng trắng" in w for w in warns)
    assert not any("phân hóa" in w for w in warns)


def test_check_overfull_log(tmp_path: Path):
    pdf = tmp_path / "demo.pdf"
    log = tmp_path / "demo.log"
    pdf.write_bytes(b"%PDF-1.4")
    log.write_text(
        "Overfull \\hbox (2.1pt too wide) in paragraph at lines 10--11\n"
        "Overfull \\hbox (44.04pt too wide) in paragraph at lines 687--687\n",
        encoding="utf-8",
    )
    hits = check_overfull_log(pdf, max_pt=3.0)
    assert len(hits) == 1
    assert "44.0pt" in hits[0] and "687--687" in hits[0]


# --- Bắt nhầm phát hiện khi quét 208 đề thật (25/12/2026) ---
from src.validators import de_thi_gate as _g


def test_tabular_trong_adjustbox_khong_bi_chan():
    txt = r"Biểu đồ dưới đây.\par\smallskip{\centering\adjustbox{max width=0.86\linewidth}{\begin{tabular}{cc}a&b\end{tabular}}}"
    errs: list[str] = []
    _g._kiem_tabular("[x]", txt, errs)
    assert errs == []


def test_tham_so_m_khong_bi_coi_la_don_vi():
    assert not _g._KHOANG_TRANG_TOAN_TU.search(r"$x^2+(m+1)x+2m-2=0$")
    assert _g._KHOANG_TRANG_TOAN_TU.search("34 mm +16 mm")
