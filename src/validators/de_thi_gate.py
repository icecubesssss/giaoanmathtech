"""de_thi_gate — cổng gác đề kiểm tra / đề ôn tập (`theme: de_thi`) trước khi build.

Đúc rút từ đợt rà soát 30 nhận xét + lỗi tràn lề đề CK1 lớp 3–9 (18/12/2026):
  • CHẶN (errors):
    1. Trắc nghiệm không đủ 4 phương án A–D (trừ Đúng/Sai, Nối cột, Điền khuyết).
    2. Kí hiệu góc sai chuẩn dùng tên đường thẳng chữ thường (vd `\\widehat{cBE}`).
    3. Bảng `tabular` đặt độ rộng cứng `p{Ncm}` vượt bề ngang trang/minipage, hoặc
       `\\begin{tabular}` đặt dính ngay sau chữ mà thiếu `\\par` / `[[br]]` / `\\begin{center}`.
    4. Cặp `minipage` tổng rộng >= 0.90\\linewidth đặt ngay đầu đề (cùng dòng nhãn `Bài N.`).
  • CẢNH BÁO (warnings):
    1. Bài toán lãi suất có `%` nhưng thiếu đơn vị thời gian (`/ năm`, `/ tháng`, `kỳ hạn`…).
    2. Khoảng trắng lỗi quanh dấu `+`/`-` cạnh đơn vị đo (vd `34 mm +16 mm`).
  (Bỏ 25/12/2026 cảnh báo 'bài cuối 0,5đ thiếu dấu hiệu phân hóa': báo nhầm 18/208 đề,
   bài % / lãi suất nhiều bước là phân hóa thật ⇒ để checklist soi mắt mục 1 lo.)

Chỉ áp cho tài liệu `theme == "de_thi"`. Không ảnh hưởng phiếu học tập thường.
"""
from __future__ import annotations

import re

from src.schema import LessonPackage

__all__ = ["check_de_thi"]

_MCQ_ENV = re.compile(r"\\begin\{mcq\}\{[^}]*\}(.*?)\\end\{mcq\}", re.S)
_MCQ_ITEM = re.compile(r"\\mcqitem\b")
# Kí hiệu góc dùng chữ thường tên đường thẳng (a, b, c, d, p, q) ở đầu/cuối;
# giữ nguyên tia chuẩn (x, y, z, t, m, n như \widehat{xOy}, \widehat{xBE}).
_GOC_SAI = re.compile(r"\\widehat\{([abcdpq][A-Z]{2}|[A-Z]{2}[abcdpq])\}")
_TABULAR_START = re.compile(r"\\begin\{tabular\}\{")
_P_CM = re.compile(r"p\{(\d+(?:\.\d+)?)cm\}")
_MINIPAGE_W = re.compile(r"\\begin\{minipage\}(?:\[[^\]]*\])?\{(\d+(?:\.\d+)?)\\linewidth\}")
_TABULAR_DINH_CHU = re.compile(
    # Không tính `{`/`}`/`]` đứng trước: bảng nằm trong nhóm/đối số hộp (vd \adjustbox{…}{\begin{tabular}…).
    r"(?:[^\s\\{}\]]|[:.,;?!])\s*(?:\n\s*)?\\begin\{tabular\}"
)
_LAI_SUAT = re.compile(r"lãi\s+suất", re.I)
_DON_VI_THOI_GIAN = re.compile(r"/\s*năm|/\s*tháng|mỗi\s+năm|mỗi\s+tháng|1\s+năm|một\s+năm|k[ỳì]\s+hạn|hàng\s+năm|hằng\s+năm", re.I)
# Số + DẤU CÁCH + đơn vị (để `2m-2` trong biểu thức chứa tham số m không bị bắt nhầm).
_KHOANG_TRANG_TOAN_TU = re.compile(r"\b\d+\s+(?:mm|cm|dm|km|kg|ml|m|g|l)\b\s*[+-]\d")


def _doc_ngoac(txt: str, start: int) -> str:
    """Đọc nội dung trong cặp `{...}` cân bằng bắt đầu ngay sau `{` tại `start`."""
    depth, i = 1, start
    while i < len(txt) and depth > 0:
        if txt[i] == "{":
            depth += 1
        elif txt[i] == "}":
            depth -= 1
        i += 1
    return txt[start:i - 1] if depth == 0 else ""


def _kiem_tabular(noi: str, txt: str, errors: list[str]) -> None:
    """Chặn bảng tabular có cột p{Ncm} quá rộng hoặc đặt dính ngay sau chữ."""
    in_minipage = "\\begin{minipage}" in txt
    for m in _TABULAR_START.finditer(txt):
        spec = _doc_ngoac(txt, m.end())
        widths = [float(x) for x in _P_CM.findall(spec)]
        if not widths:
            continue
        tong = sum(widths)
        if in_minipage and tong > 10.0:
            # Kiểm tra xem tabular này có thực sự nằm TRONG minipage không
            before = txt[:m.start()]
            if before.count("\\begin{minipage}") > before.count("\\end{minipage}"):
                errors.append(
                    f"{noi} bảng tabular trong minipage dùng cột cứng tổng {tong:.1f}cm (> 10cm) "
                    f"— sẽ đè sang hình; dùng \\linewidth hoặc \\dimexpr(\\linewidth-…)/n.")
                continue
        # Mỗi cột thêm ~2\tabcolsep (~0,42cm); có @{} ở hai biên thì bớt 1 cặp tabcolsep.
        n_sep = max(0, len(widths) - (1 if spec.startswith("@{}") and spec.endswith("@{}") else 0))
        tong_thuc = tong + 0.42 * n_sep
        if tong_thuc > 16.7:
            errors.append(
                f"{noi} bảng tabular dùng cột cứng tổng {tong:.1f}cm (gồm đệm ≈ {tong_thuc:.1f}cm > 16,7cm, vượt khổ trang A4) "
                f"— co lại hoặc dùng \\dimexpr(\\linewidth-…)/n.")

    # Kiểm tra \begin{tabular} đặt dính ngay sau chữ (thiếu \par / [[br]] / \\ / \begin{center})
    for m in _TABULAR_DINH_CHU.finditer(txt):
        truoc = txt[max(0, m.start() - 35):m.start() + 1]
        if re.search(r"\\[a-zA-Z]+\s*$", truoc):
            continue
        if any(tok in truoc for tok in ("[[br]]", "\\par", "\\begin{center}", "\\\\", "\\noindent", "\\smallskip")):
            continue
        errors.append(
            f"{noi} \\begin{{tabular}} đặt dính ngay sau chữ (thiếu \\par hoặc [[br]]) "
            f"— TeX sẽ xếp bảng cùng dòng với chữ gây tràn lề mạnh.")


def check_de_thi(lesson: LessonPackage) -> tuple[list[str], list[str]]:
    """Trả (errors, warnings) cho tài liệu `theme: de_thi`."""
    if getattr(lesson, "theme", "") != "de_thi":
        return [], []

    errors: list[str] = []
    warnings: list[str] = []

    for st in lesson.stages:
        for idx, b in enumerate(st.blocks, 1):
            btype = getattr(b, "type", "")
            label = getattr(b, "label", "") or f"khối {idx}"
            noi = f"[{st.kind} · {label}]"

            if btype == "problem":
                stmt = getattr(b, "statement", "") or ""
                sol = getattr(b, "solution", "") or ""
                opts = getattr(b, "options", None) or []

                # 1. Trắc nghiệm đủ 4 phương án A–D
                la_dung_sai = len(opts) == 2 and all(
                    re.search(r"đúng|sai", str(getattr(o, "text", o)), re.I) for o in opts)
                if opts and len(opts) != 4 and not la_dung_sai:
                    errors.append(
                        f"{noi} trắc nghiệm có {len(opts)} phương án (chuẩn là 4 phương án A–D).")
                for mm in _MCQ_ENV.finditer(stmt):
                    cnt = len(_MCQ_ITEM.findall(mm.group(1)))
                    if cnt and cnt != 4:
                        errors.append(
                            f"{noi} khối \\begin{{mcq}} có {cnt} phương án (chuẩn là 4 phương án A–D).")

                # 2. Kí hiệu góc sai chuẩn (\widehat{cBE})
                for fld_name, fld_txt in (("đề", stmt), ("lời giải", sol)):
                    bad_ang = _GOC_SAI.findall(fld_txt)
                    if bad_ang:
                        errors.append(
                            f"{noi} ({fld_name}) kí hiệu góc sai chuẩn \\widehat{{{bad_ang[0]}}} "
                            f"— không dùng chữ thường tên đường thẳng (a,b,c,d,p,q) làm cạnh góc; đổi sang tia xy hoặc góc số.")

                # 3. tabular cứng / dính chữ
                _kiem_tabular(f"{noi} (đề)", stmt, errors)
                _kiem_tabular(f"{noi} (lời giải)", sol, errors)

                # 4. minipage tổng rộng >= 0.90\linewidth ngay đầu đề (thiếu \par\noindent)
                stripped = stmt.lstrip()
                if stripped.startswith("\\begin{minipage}"):
                    ws = [float(x) for x in _MINIPAGE_W.findall(stmt)[:2]]
                    if len(ws) >= 2 and sum(ws) >= 0.90:
                        errors.append(
                            f"{noi} cặp minipage rộng {sum(ws):.2f}\\linewidth đặt ngay đầu đề (cùng dòng với nhãn {label}) "
                            f"— thêm \\par\\noindent trước \\begin{{minipage}} để khỏi tràn lề.")

                # W1. Lãi suất thiếu đơn vị thời gian
                if _LAI_SUAT.search(stmt) and "%" in stmt and not _DON_VI_THOI_GIAN.search(stmt):
                    warnings.append(
                        f"{noi} đề có 'lãi suất' (%) nhưng thiếu đơn vị thời gian (vd '%/năm', '%/tháng', 'kỳ hạn 1 năm').")

                # W2. Khoảng trắng sai quanh dấu +/- sau đơn vị đo
                if _KHOANG_TRANG_TOAN_TU.search(stmt):
                    warnings.append(
                        f"{noi} thiếu khoảng trắng quanh dấu +/- cạnh đơn vị đo (vd '34 mm +16 mm').")

            elif btype == "para":
                txt = getattr(b, "text", "") or ""
                _kiem_tabular(noi, txt, errors)
                bad_ang = _GOC_SAI.findall(txt)
                if bad_ang:
                    errors.append(
                        f"{noi} kí hiệu góc sai chuẩn \\widehat{{{bad_ang[0]}}} "
                        f"— không dùng chữ thường tên đường thẳng làm cạnh góc.")


    return errors, warnings
