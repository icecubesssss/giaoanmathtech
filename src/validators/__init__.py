"""Tầng trọng tài — kiểm thử KHÔNG ba phải trước khi cho compile.

Mỗi module một việc, có thể gọi lẻ; CLI `validate` gom các kiểm tra áp dụng được
cho LessonPackage (sanitizer + schema + difficulty), còn `sympy_solver` /
`geometry_gate` dùng cho MathProblem trong ngân hàng đề (S4).
"""
from .latex_sanitizer import sanitize, find_unsafe, UnsafeLatexError
from .trinh_bay_gate import check_trinh_bay, check_lenh_dinh_chu
from .schema_validator import validate_lesson_structure, SchemaReport, check_khoa_la
from .difficulty_gate import check_difficulty, check_ramp, load_profile, DifficultyProfile, DifficultyReject
from .geometry_gate import check_geometry_problems, is_geometry, GeometryViolation
from .figure_gate import check_figures, check_image_paths, warn_figures, check_figure_symbols, check_clone_problems, check_hinh_thieu, FigureViolation
from .visual_linter import wrap_long_math, scan_build_log, BuildLogReport, find_presentation_warnings, find_text_escape_issues
from .answer_gate import check_answers
from .duration_gate import check_duration, band_counts, check_vdc_cuoi_bai
from .print_gate import check_print_layout, check_overfull_log
from .staleness_gate import check_stale, tom_tat as tom_tat_stale
from .sgk_style_gate import check_sgk_style, check_vi_du_style, check_goi_ten_canh
from .vi_du_gate import (check_vi_du, check_vi_du_trung_bai, check_vi_du_di_cung_bai,
                         check_vi_du_dien_khuyet, check_goi_y_thong_hieu,
                         check_fill_math_long_nhau, check_so_tren_hinh_vi_du,
                         check_vi_du_ket_luan, check_vi_du_lo_dap_an)
from .nhan_hinh_gate import check_nhan_hinh
from .loi_giai_thi_gate import check_loi_giai_thi, check_tuong_duong_phieu
from .spec_gate import check_spec_conformance
from .thuyetminh_gate import check_meta_wrap, check_thuyetminh
from .de_gate import check_de
from .de_thi_gate import check_de_thi
from . import sympy_solver

__all__ = [
    "check_loi_giai_thi",
    "check_tuong_duong_phieu",
    "sanitize", "find_unsafe", "UnsafeLatexError",
    "validate_lesson_structure", "SchemaReport", "check_khoa_la",
    "check_trinh_bay", "check_lenh_dinh_chu",
    "check_difficulty", "check_ramp", "load_profile", "DifficultyProfile", "DifficultyReject",
    "check_geometry_problems", "is_geometry", "GeometryViolation",
    "check_figures", "check_image_paths", "warn_figures", "check_figure_symbols", "check_clone_problems",
    "check_hinh_thieu", "FigureViolation",
    "wrap_long_math", "scan_build_log", "BuildLogReport", "find_presentation_warnings",
    "find_text_escape_issues",
    "check_answers",
    "check_duration", "band_counts", "check_vdc_cuoi_bai",
    "check_spec_conformance",
    "check_sgk_style",
    "check_vi_du_style",
    "check_goi_ten_canh",
    "check_vi_du",
    "check_vi_du_trung_bai",
    "check_vi_du_di_cung_bai",
    "check_vi_du_dien_khuyet",
    "check_goi_y_thong_hieu",
    "check_fill_math_long_nhau",
    "check_so_tren_hinh_vi_du",
    "check_vi_du_ket_luan",
    "check_vi_du_lo_dap_an",
    "check_nhan_hinh",
    "check_stale",
    "tom_tat_stale",
    "check_print_layout",
    "check_overfull_log",
    "check_thuyetminh",
    "check_meta_wrap",
    "check_de",
    "check_de_thi",
    "sympy_solver",
]
