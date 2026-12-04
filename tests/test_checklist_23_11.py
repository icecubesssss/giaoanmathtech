"""Tests cho quy chuẩn Checklist 23/11/2026 (§16):
- Token [[nguon:...]] ẩn ở bản HS/BTVN/Slide, hiện in nghiêng ở Sổ tay GV (LaTeX + DOCX).
- OpenerBlock.title hỗ trợ "KIỂM TRA BÀI CŨ (3--5 phút)" (mặc định vẫn MỞ MÀN THỰC TẾ).
- dan_dat_gate: check_an_nguon_hs chặn nguồn đề trần; check_khung_ly_thuyet cảnh báo thiếu khung.
"""
from __future__ import annotations

from src.compiler.docx_renderer import _texify_light
from src.compiler.jinja_renderer import _texify, render_guide, render_handout, render_slide
from src.main import _skeleton
from src.schema.lesson_package import FigureBlock, LessonPackage, NotedBlock, OpenerBlock, ParaBlock, ProblemBlock, ProblemFigure, Stage
from src.validators.dan_dat_gate import (
    check_an_nguon_hs,
    check_de_thi_de_den_kho,
    check_hinh_ly_thuyet_hinh_hoc,
    check_khung_ly_thuyet,
    check_mo_man_23_11,
)
from src.validators.sgk_style_gate import check_sgk_style


def _mau_lesson(statement: str, concept_blocks=None, opener_title: str = "", luat_16_11: bool = True) -> LessonPackage:
    if concept_blocks is None:
        concept_blocks = [NotedBlock(variant="theory", title="1. Định lí", text="Nội dung chuẩn SGK.")]
    return LessonPackage(
        slug="test-checklist-23-11",
        title="Phiếu thử nghiệm",
        class_tier="C",
        luat_16_11=luat_16_11,
        stages=[
            Stage(kind="review", number=1, title="Khám phá",
                  blocks=[OpenerBlock(title=opener_title, text="Tình huống mở đầu.")]),
            Stage(kind="concept", number=2, title="Kiến thức cần nhớ", blocks=concept_blocks),
            Stage(kind="practice1", number=3, title="Luyện tập 1",
                  blocks=[ProblemBlock(label="Bài 1.", tier="onclass", level=1, statement=statement, solution="Lời giải.")]),
            Stage(kind="practice2", number=4, title="Luyện tập 2", blocks=[]),
            Stage(kind="reflection", number=5, title="Tổng kết", blocks=[]),
        ],
    )


def test_nguon_an_o_hs_hien_o_gv_latex_va_docx():
    raw = r"[TH] Giải phương trình $x^2-3x+2=0$. [[nguon:HK2 THCS Thăng Long, 2025--2026]]"
    hs_tex = _texify(raw, show_solution=False)
    gv_tex = _texify(raw, show_solution=True)
    assert "Thăng Long" not in hs_tex
    assert hs_tex.endswith("=0$.")
    assert r"\textit{(HK2 THCS Thăng Long, 2025--2026)}" in gv_tex

    assert "Thăng Long" not in _texify_light(raw, show_solution=False)
    assert r"\textit{(HK2 THCS Thăng Long, 2025--2026)}" in _texify_light(raw, show_solution=True)


def test_opener_title_va_an_nguon_qua_render():
    lesson = _mau_lesson(
        statement=r"[TH] Tìm $m$. [[nguon:GK2 THCS Mai Dịch, 2024--2025]]",
        opener_title="KIỂM TRA BÀI CŨ (3--5 phút)",
    )
    hs = render_handout(lesson)
    gv = render_guide(lesson)
    sl = render_slide(lesson)
    assert "Mai Dịch" not in hs
    assert "Mai Dịch" not in sl
    assert r"\textit{(GK2 THCS Mai Dịch, 2024--2025)}" in gv
    assert r"\begin{openerbox}[KIỂM TRA BÀI CŨ (3--5 phút)]" in hs
    assert "KIỂM TRA BÀI CŨ (3--5 phút)" in sl


def test_check_an_nguon_hs_chan_nguon_tran_va_cho_qua_token():
    bad = _mau_lesson(r"[TH] Giải phương trình. \textit{(đề minh họa Đống Đa, đề 08 (THCS Láng Thượng), 2025--2026)}")
    assert len(check_an_nguon_hs(bad)) == 1

    good = _mau_lesson(r"[TH] Giải phương trình. [[nguon:đề minh họa Đống Đa, đề 08 (THCS Láng Thượng), 2025--2026]]")
    assert check_an_nguon_hs(good) == []

    legacy = _mau_lesson(r"[TH] Giải PT. \textit{(HK2 THCS A, 2025--2026)}", luat_16_11=False)
    assert check_an_nguon_hs(legacy) == []


def test_check_khung_ly_thuyet():
    plain = _mau_lesson("Bài 1", concept_blocks=[ParaBlock(variant="heading", text="1. Mục"), ParaBlock(text="Chữ trơn.")])
    assert len(check_khung_ly_thuyet(plain)) == 1

    boxed = _mau_lesson("Bài 1")
    assert check_khung_ly_thuyet(boxed) == []


def test_check_an_nguon_hs_quet_para_va_de_thi_hs():
    les = _mau_lesson("Bài 1")
    les.stages[0].blocks.append(ParaBlock(text="Đích của buổi học: bài III.2 đề THCS Phan Chu Trinh."))
    assert len(check_an_nguon_hs(les)) == 1

    # Đề kiểm tra HS không có luat_16_11 vẫn bị chặn nếu lộ nguồn đề trần
    de_hs = LessonPackage(
        slug="de-kiem-tra-chuong-vi-lop-9c",
        title="Đề kiểm tra",
        theme="de_thi",
        stages=[Stage(kind="practice1", number=1, title="Đề", blocks=[
            ProblemBlock(label="Câu 1.", level=1, statement=r"Giải PT. \textit{(HK2 THCS A, 2025--2026)}", solution="OK")
        ])],
    )
    assert len(check_an_nguon_hs(de_hs)) == 1

    # Ma trận & đáp án GV (chứa 'ma-tran') không bị chặn
    ma_tran = de_hs.model_copy(update={"slug": "ma-tran-va-dap-an-kiem-tra-chuong-vi-lop-9c"})
    assert check_an_nguon_hs(ma_tran) == []


def test_check_mo_man_23_11():
    thieu_title = _mau_lesson("Bài 1", opener_title="")
    assert len(check_mo_man_23_11(thieu_title)) == 1

    chuan_1 = _mau_lesson("Bài 1", opener_title="MỞ MÀN THỰC TẾ (3--5 phút)")
    chuan_2 = _mau_lesson("Bài 1", opener_title="KIỂM TRA BÀI CŨ (3--5 phút)")
    assert check_mo_man_23_11(chuan_1) == []
    assert check_mo_man_23_11(chuan_2) == []

    khong_opener = _mau_lesson("Bài 1")
    khong_opener.stages[0].blocks = [ParaBlock(text="Chỉ có chữ.")]
    assert len(check_mo_man_23_11(khong_opener)) == 1


def test_check_hinh_ly_thuyet_hinh_hoc():
    hinh_thieu = _mau_lesson("Bài 1").model_copy(update={"eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 1"})
    assert len(check_hinh_ly_thuyet_hinh_hoc(hinh_thieu)) == 1

    hinh_co_fig = _mau_lesson(
        "Bài 1",
        concept_blocks=[
            NotedBlock(variant="theory", title="1. Góc nội tiếp", text="Định nghĩa."),
            FigureBlock(tikz=r"\begin{tikzpicture}\draw (0,0) circle (1);\end{tikzpicture}"),
        ],
    ).model_copy(update={"eyebrow": "HÌNH HỌC — CHƯƠNG IX · PHIẾU 1"})
    assert check_hinh_ly_thuyet_hinh_hoc(hinh_co_fig) == []

    hinh_co_noted_tikz = _mau_lesson(
        "Bài 1",
        concept_blocks=[
            NotedBlock(variant="theory", title="1. Hình trụ", text="Định nghĩa.",
                       figure=ProblemFigure(tikz=r"\begin{tikzpicture}\draw (0,0) circle (1);\end{tikzpicture}")),
        ],
    ).model_copy(update={"eyebrow": "HÌNH HỌC — CHƯƠNG X · PHIẾU 1"})
    assert check_hinh_ly_thuyet_hinh_hoc(hinh_co_noted_tikz) == []

    dai_so = _mau_lesson("Bài 1").model_copy(update={"eyebrow": "ĐẠI SỐ — CHƯƠNG VI · PHIẾU 1"})
    assert check_hinh_ly_thuyet_hinh_hoc(dai_so) == []


def test_check_de_thi_de_den_kho():
    de_lon_xon = LessonPackage(
        slug="de-kiem-tra-chuong-vi-lop-9c",
        title="Đề kiểm tra",
        theme="de_thi",
        stages=[Stage(kind="practice1", number=1, title="Đề", blocks=[
            ProblemBlock(label="Câu 1.", level=2, statement="A", solution="OK"),
            ProblemBlock(label="Câu 2.", level=1, statement="B", solution="OK"),
        ])],
    )
    assert len(check_de_thi_de_den_kho(de_lon_xon)) == 1

    de_chuan = LessonPackage(
        slug="de-kiem-tra-chuong-vi-lop-9c",
        title="Đề kiểm tra",
        theme="de_thi",
        stages=[Stage(kind="practice1", number=1, title="Đề", blocks=[
            ProblemBlock(label="Câu 1.", level=1, statement="A", solution="OK"),
            ProblemBlock(label="Câu 2.", level=2, statement="B", solution="OK"),
            ProblemBlock(label="Câu 3.", level=3, statement="C", solution="OK"),
        ])],
    )
    assert check_de_thi_de_den_kho(de_chuan) == []


def test_sgk_style_cam_biet_thuc_va_bo_qua_adjustbox():
    co_bt = _mau_lesson(
        "Tính biệt thức $\\Delta = b^2 - 4ac$.",
        concept_blocks=[NotedBlock(variant="theory", title="1. Công thức", text="Biệt thức $\\Delta$.")],
    )
    warns = check_sgk_style(co_bt)
    assert sum("biệt thức" in w for w in warns) == 2

    adj = _mau_lesson(r"Khảo sát bảng sau: \adjustbox{scale=1.45,max width=\linewidth}{abc}")
    assert not any("DẤU CHẤM" in w for w in check_sgk_style(adj))


def test_skeleton_mac_dinh_23_11():
    sk_hinh = _skeleton("p1", "Bài 1", "HÌNH HỌC", "Lớp 9", "C", "chuong-09", subject="hinh-hoc")
    opener = sk_hinh["stages"][0]["blocks"][0]
    assert opener["type"] == "opener" and "3--5 phút" in opener["title"]
    concept_blocks = sk_hinh["stages"][1]["blocks"]
    assert any(b.get("type") == "noted" and b.get("variant") == "theory" for b in concept_blocks)
    assert any(b.get("type") == "figure" for b in concept_blocks)


def test_scaffold_rails_hinh_hoc_luat_16_11():
    from src.schema.thuyetminh_spec import SpecPhieu, SpecRow, ThuyetMinhSpec
    from src.validators.thuyetminh_gate import check_scaffold_rails

    spec = ThuyetMinhSpec(
        slug="thuyet-minh-lop-9c-chuong-09-test",
        title="Chương IX test",
        grade="lop-9",
        subject="hinh-hoc",
        tier="C",
        luat_16_11=True,
        phieu=[SpecPhieu(code="A", title="Phiếu A", rows=[
            SpecRow(band="NB", dang="Vẽ tiếp", loai="NB ghép bài", gian_giao="ve-hinh", onclass=1, source_refs=["sgk-1"]),
            SpecRow(band="TH", dang="Chứng minh", loai="TH ghép bài", vidu=1, onclass=1, source_refs=["sgk-2"]),
        ])],
    )
    assert check_scaffold_rails(spec) == []
