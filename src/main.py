"""Điểm chạy CLI trung tâm — MathTech Engine đầy đủ.

Luồng soạn cả năm (xem README.md; luật soạn: HUONG-DAN-SOAN-BAI.md):
    python -m src.main progress  --todo          # còn thiếu bài nào
    python -m src.main new-lesson <folder tuần>  # sinh khung JSON 5 chặng/4 tầng
    # → đổ đề vào các block TODO (Claude điền theo HUONG-DAN-SOAN-BAI.md)
    python -m src.main validate  <file.json>
    python -m src.main validate-all              # gác cổng cả kho
    python -m src.main approve   <slug>
    python -m src.main build     <file.json>     # ra 3 PDF ở outputs/<mon>/<tuan>/

Tiện ích kế hoạch:
    python -m src.main curriculum-sync           # sinh/cập nhật config/curriculum.json
    python -m src.main rebuild                    # build lại hàng loạt (sau khi đổi design_tokens)
    python -m src.main status                    # trạng thái trong run_state.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# Windows: console mặc định cp1252, in "✓ ⚠ ′ ▶" là nổ UnicodeEncodeError giữa chừng.
# Ép UTF-8 cho stdout/stderr; máy nào không hỗ trợ thì bỏ qua, không được làm chết chương trình.
for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 — không có reconfigure (bị bọc lại) thì thôi
        pass
from datetime import datetime

from src.schema import LessonPackage, ChapterSummary
from src.schema.thuyetminh_spec import ThuyetMinhSpec
from src.schema.de_spec import DeSpec
from src.schema.tier_spec import load_tier_spec, target_counts
from src.compiler import (
    render_handout, render_guide, render_slide, render_summary, build_pdf,
    render_thuyetminh, render_de,
)
from src.compiler.jinja_renderer import co_phieu_btvn, render_btvn
from src.validators.dan_dat_gate import check_dan_dat_canh_bao, check_dan_dat_chan, la_khuon_moi
from src.validators import (
    sanitize,
    UnsafeLatexError,
    check_khoa_la,
    check_lenh_dinh_chu,
    check_loi_giai_thi,
    check_tuong_duong_phieu,
    check_de_thi,
    check_trinh_bay,
    validate_lesson_structure,
    check_difficulty,
    check_ramp,
    find_presentation_warnings,
    find_text_escape_issues,
    check_answers,
    check_duration,
    check_spec_conformance,
    check_sgk_style,
    check_vi_du_style,
    check_goi_ten_canh,
    check_vi_du,
    check_nhan_hinh,
    check_print_layout,
    check_overfull_log,
    check_thuyetminh,
    check_meta_wrap,
    check_de,
    check_figures,
    check_image_paths,
    warn_figures,
)
from config import settings

# ── Checkpoint helpers ─────────────────────────────────────────────────────────

STATE_PATH = settings.STORAGE_DIR / "run_state.json"


def _load_state() -> dict:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            print(f"⚠ {STATE_PATH.name} hỏng/không đọc được — khởi tạo lại checkpoint mới.",
                  file=sys.stderr)
    return {"_doc": "checkpoint", "lessons": {}}


def _save_state(state: dict):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def _set_lesson_status(slug: str, status: str, extra: dict | None = None):
    state = _load_state()
    entry = state.setdefault("lessons", {}).setdefault(slug, {})
    entry["status"] = status
    entry["updated_at"] = datetime.now().isoformat(timespec="seconds")
    if extra:
        entry.update(extra)
    _save_state(state)


# ── Shared helper ──────────────────────────────────────────────────────────────

def _load(lesson_path: str) -> LessonPackage:
    path = Path(lesson_path)
    if not path.exists():
        print(f"✗ Không tìm thấy file lesson: {path}", file=sys.stderr)
        sys.exit(1)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as e:
        print(f"✗ JSON lesson sai cú pháp ({path}): {e}", file=sys.stderr)
        sys.exit(1)
    lesson = LessonPackage.model_validate(data)
    _neo_anh(lesson, path)
    return lesson


def _neo_anh(lesson: LessonPackage, lesson_path: Path) -> None:
    """Neo đường dẫn ảnh TƯƠNG ĐỐI (theo folder phiếu, đúng quy ước schema) thành
    TUYỆT ĐỐI để Tectonic tìm ra — nó compile trong `outputs/`, không phải folder seed.

    Giữ JSON ở dạng tương đối là để phiếu chạy được trên máy thầy cô khác; việc
    nối đường dẫn là của lúc build, không phải của người soạn.
    """
    thu_muc = lesson_path.resolve().parent
    for stage in lesson.stages:
        for b in stage.blocks:
            duong_dan = getattr(b, "image", "") or ""
            # is_absolute() thay cho startswith("/") — Windows đường dẫn tuyệt đối là "C:\…"
            if duong_dan and not Path(duong_dan).is_absolute():
                b.image = str(thu_muc / duong_dan)


def _out_root(lesson_path: str) -> Path:
    """Output mirror theo cây inputs/seeds: nếu file lesson nằm trong inputs/seeds/...
    thì PDF ra outputs/<đường dẫn tương ứng>/; ngược lại về thẳng OUTPUTS_DIR."""
    seeds = settings.ROOT / "inputs" / "seeds"
    parent = Path(lesson_path).resolve().parent
    try:
        return settings.OUTPUTS_DIR / parent.relative_to(seeds.resolve())
    except ValueError:
        return settings.OUTPUTS_DIR


def _iter_text(lesson: LessonPackage):
    for stage in lesson.stages:
        yield f"stage[{stage.kind}].title", stage.title
        for attr in ("solution", "teacher_note"):
            v = getattr(stage, attr, None)
            if v:
                yield f"stage[{stage.kind}].{attr}", v
        for i, b in enumerate(stage.blocks):
            for attr in ("text", "latex", "statement", "caption", "tikz", "image"):
                v = getattr(b, attr, None)
                if v:
                    yield f"stage[{stage.kind}].block[{i}].{attr}", v
            # Mục của DefListBlock cũng phải qua sanitizer, nếu không `%`/`#` thô
            # trong thuật ngữ/giải thích lọt xuống Tectonic và làm vỡ build.
            if getattr(b, "type", "") == "deflist":
                for k, it in enumerate(getattr(b, "items", []) or []):
                    for attr in ("term", "desc"):
                        v = getattr(it, attr, None)
                        if v:
                            yield f"stage[{stage.kind}].block[{i}].item[{k}].{attr}", v
            # Ô bảng (TableBlock) cũng phải qua sanitizer.
            if getattr(b, "type", "") == "table":
                for h in getattr(b, "headers", []) or []:
                    if h:
                        yield f"stage[{stage.kind}].block[{i}].header", h
                for r, row in enumerate(getattr(b, "rows", []) or []):
                    for c, cell in enumerate(row):
                        if cell:
                            yield f"stage[{stage.kind}].block[{i}].cell[{r}][{c}]", cell


# ── Curriculum / cây tuần helpers ───────────────────────────────────────────────

SEEDS_DIR = settings.ROOT / "inputs" / "seeds"
CURRICULUM_PATH = settings.CONFIG_DIR / "curriculum.json"
SUBJECT_LABELS = {"dai-so": "ĐẠI SỐ", "hinh-hoc": "HÌNH HỌC"}
GRADE_LABELS = {"lop-9": "Lớp 9 • Ôn vào 10"}
_BUILD_KINDS = ("handout", "guide", "slide")


def _kinds_for(lesson) -> list[str]:
    """Các bản in của một phiếu: 3 bản chuẩn + PHIẾU BTVN khi phiếu tách BTVN riêng (Thầy 04/11/2026)."""
    return list(_BUILD_KINDS) + (["btvn"] if co_phieu_btvn(lesson) else [])


def _grade_label(grade_slug: str) -> str:
    """`lop-9` → 'Lớp 9 • Ôn vào 10' (đặc thù), `lop-8` → 'Lớp 8' (suy từ số)."""
    if grade_slug in GRADE_LABELS:
        return GRADE_LABELS[grade_slug]
    m = re.match(r"lop-?(\d+)", grade_slug)
    return f"Lớp {m.group(1)}" if m else "Lớp 9 • Ôn vào 10"


_TIER_RE = re.compile(r"^\[([ABCX])\]")


def _class_tier(folder_name: str) -> str:
    """`[C]tuan10-11-...` → 'C'; '' nếu không có tiền tố tầng lớp.

    Phân tầng HS theo năng lực: A/B/C (C = nền) và X (HS chuyên). Tiền tố
    đứng TRƯỚC `tuanNN` để khỏi nhầm với hệ đếm tuần."""
    m = _TIER_RE.match(folder_name)
    return m.group(1) if m else ""


def _strip_tier(folder_name: str) -> str:
    """Bỏ tiền tố tầng lớp `[X]` (nếu có) để lộ phần `tuanNN-<chủ đề>`."""
    return _TIER_RE.sub("", folder_name)


def _week_nums(folder_name: str) -> list[int]:
    """`[C]tuan10-11-...` / `tuan10-11-...` → [10, 11]; [] nếu không khớp."""
    m = re.match(r"tuan(\d+(?:-\d+)*)", _strip_tier(folder_name))
    return [int(x) for x in m.group(1).split("-")] if m else []


def _topic_slug(folder_name: str) -> str:
    """Bỏ tiền tố tầng lớp `[X]` rồi `tuanNN[-NN]-` để lấy phần chủ đề."""
    return re.sub(r"^tuan\d+(?:-\d+)*-", "", _strip_tier(folder_name))


def _week_folders(subject_dir: Path) -> list[Path]:
    folders = []
    for d in subject_dir.iterdir():
        if not d.is_dir():
            continue
        if d.name.startswith("lop-"):
            for wd in d.iterdir():
                if not wd.is_dir():
                    continue
                if "tuan" in wd.name:
                    folders.append(wd)
                    continue
                # Cây chia theo CHƯƠNG: <tầng>/chuong-NN-…/tuanNN-… (lớp 8 trở đi)
                folders.extend(
                    cd for cd in wd.iterdir() if cd.is_dir() and "tuan" in cd.name
                )
        elif "tuan" in d.name:
            folders.append(d)
    return sorted(
        folders,
        key=lambda d: (_week_nums(d.name) or [999], d.name),
    )


def _is_summary_json(json_path: Path) -> bool:
    """Phân biệt file ChapterSummary (phiếu tổng kết) với lesson thường: có khóa
    'mindmap' ở cấp cao nhất và không có 'stages'."""
    try:
        d = json.loads(json_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return False
    return isinstance(d, dict) and "mindmap" in d and "stages" not in d


def _build_status(json_path: Path) -> dict:
    """Đọc slug từ lesson JSON, soi outputs mirror xem 3 bản PDF đã build chưa."""
    try:
        slug = json.loads(json_path.read_text(encoding="utf-8")).get("slug", "")
    except (json.JSONDecodeError, OSError):
        return {"slug": "?", "ok_json": False, "pdfs": {}}
    try:
        rel = json_path.resolve().parent.relative_to(SEEDS_DIR.resolve())
    except ValueError:
        rel = Path()
    out_dir = settings.OUTPUTS_DIR / rel / slug
    from src.exporters.ten_file import BAN_IN
    pdfs = {}
    for fn in _BUILD_KINDS:
        hau_to = BAN_IN.get(fn, fn)
        exists = bool(list(out_dir.glob(f"ca-*-{fn}.pdf")) or list(out_dir.glob(f"*-{hau_to}.pdf")))
        pdfs[fn] = exists
    return {"slug": slug, "ok_json": True, "pdfs": pdfs}


# ── S4 commands ────────────────────────────────────────────────────────────────

def cmd_approve(args: argparse.Namespace) -> int:
    """Đánh dấu APPROVE để mở khoá compile PDF."""
    slug = args.slug
    state = _load_state()
    entry = state.get("lessons", {}).get(slug, {})

    if entry.get("status") not in ("woven", "validated"):
        print(f"✗ Bài '{slug}' chưa ở trạng thái 'woven' hoặc 'validated' (hiện: {entry.get('status', 'chưa có')})", file=sys.stderr)
        return 1

    _set_lesson_status(slug, "approved")
    print(f"✓ '{slug}' đã được APPROVE. Bước tiếp: python -m src.main build <lesson.json>")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    """Xem tình trạng tất cả bài trong run_state.json."""
    state = _load_state()
    lessons = state.get("lessons", {})
    if not lessons:
        print("(Chưa có bài nào được theo dõi. Bắt đầu bằng lệnh `new-lesson`.)")
        return 0
    print(f"{'SLUG':<30} {'STATUS':<15} {'CẬP NHẬT'}")
    print("─" * 65)
    for slug, info in lessons.items():
        print(f"{slug:<30} {info.get('status','?'):<15} {info.get('updated_at','')}")
    return 0


def _gate_before_build(lesson: LessonPackage, force: bool, fast: bool = False,
                       lesson_path: str | None = None) -> bool:
    """Cổng AGENTS.md: 'bắt buộc validate sạch trước build'. Chạy trọng tài S2;
    có vi phạm thì in lý do và trả False (chặn build) trừ khi `force=True` (build
    nháp). Cảnh báo trình bày/độ dốc chỉ in, không chặn. `fast=True` bỏ SymPy (nháp)."""
    violations, warns, ramp_warns = _run_validation(lesson, fast=fast, lesson_path=lesson_path)
    for w in warns + ramp_warns:
        print(f"  ⚠ {w}")
    if not violations:
        return True
    print(f"✗ '{lesson.slug}' CHƯA qua validate — {len(violations)} vi phạm:", file=sys.stderr)
    for v in violations:
        print(f"  {v}", file=sys.stderr)
    if force:
        print("  (--force: build nháp dù còn vi phạm)", file=sys.stderr)
        return True
    print("  → Sửa cho sạch rồi build lại, hoặc dùng --force để build nháp.", file=sys.stderr)
    _set_lesson_status(lesson.slug, "validation_failed")
    return False


def get_ca_prefix(lesson: LessonPackage | None = None, json_path: Path | str | None = None) -> str:
    """Xác định tiền tố Ca ('ca-01-', 'ca-02-'...) cho phiếu học tập.

    1. Ưu tiên slug / filename chứa phieu-(\\d+) hoặc phieu-[a-z]
    2. Soi eyebrow hoặc title chứa PHIẾU \\d+, PHIẾU [A-Z], Ca N, Buổi N
    3. Nhận diện từ khóa tren-lop (ca-01-) hoặc btvn (ca-02-)
    4. Thư mục có nhiều file: vị trí của json_path trong folder
    5. Mặc định: ca-01-
    """
    slug = lesson.slug if lesson else ""
    eyebrow = getattr(lesson, "eyebrow", "") or ""
    title = getattr(lesson, "title", "") or ""
    filename = Path(json_path).name if json_path else ""

    for text in (slug, filename):
        m_num = re.search(r"phieu-(\d+)(?:-|$)", text, re.IGNORECASE)
        if m_num:
            ca_num = int(m_num.group(1))
            return f"ca-{ca_num:02d}-"
        m = re.search(r"phieu-([a-z])(?:-|$)", text, re.IGNORECASE)
        if m:
            ca_num = ord(m.group(1).lower()) - ord("a") + 1
            return f"ca-{ca_num:02d}-"

    for text in (eyebrow, title):
        m_p_num = re.search(r"PHIẾU\s*(\d+)", text, re.IGNORECASE)
        if m_p_num:
            ca_num = int(m_p_num.group(1))
            return f"ca-{ca_num:02d}-"
        m_p = re.search(r"PHIẾU\s+([A-Z])", text, re.IGNORECASE)
        if m_p:
            ca_num = ord(m_p.group(1).upper()) - ord("A") + 1
            return f"ca-{ca_num:02d}-"
        m_c = re.search(r"(?:Ca|Buổi)\s*(\d+)", text, re.IGNORECASE)
        if m_c:
            ca_num = int(m_c.group(1))
            return f"ca-{ca_num:02d}-"

    for text in (slug, filename, eyebrow, title):
        if re.search(r"tren[-_ ]lop", text, re.IGNORECASE):
            return "ca-01-"
        if re.search(r"btvn", text, re.IGNORECASE):
            return "ca-02-"

    if json_path:
        p = Path(json_path)
        if p.parent.exists():
            siblings = sorted([
                f for f in p.parent.glob("*.json")
                if not f.name.startswith("thuyet-minh") and f.name != "curriculum.json"
            ])
            if p in siblings:
                ca_num = siblings.index(p) + 1
                return f"ca-{ca_num:02d}-"

    return "ca-01-"


from src.exporters.ten_file import ten_ban_in

_RENDERERS = {"handout": render_handout, "guide": render_guide, "slide": render_slide, "btvn": render_btvn}


class PrintLayoutError(RuntimeError):
    """Cổng print_gate chặn phiếu `don_trang` còn trang bỏ trắng quá ngưỡng / lỗi bố cục."""


def _build_kinds(lesson: LessonPackage, kinds, out_root: Path, force: bool = False,
                 prefix: str = "", quiet: bool = False, json_path: Path | str | None = None,
                 docx: bool | None = None):
    """Build các bản (handout/guide/slide) SONG SONG với tiền tố Ca (vd 'ca-01-handout.pdf')."""
    import shutil
    ca_pre = get_ca_prefix(lesson, json_path)
    def one(fn):
        # CHỈ ghi một bản. Trước 14/08/2026 còn copy thêm bản tên trơn ('handout.pdf')
        # gọi là "legacy" ⇒ mỗi lần build ra HAI file y hệt nhau, Thầy mở thư mục thấy trùng.
        # Tên file NÓI RA MÌNH LÀ BÀI GÌ (Thầy chốt 06/09/2026) — xem exporters/ten_file.
        pdf = build_pdf(_RENDERERS[fn](lesson), slug=lesson.slug,
                        filename=ten_ban_in(lesson, json_path, fn, ca_pre),
                        out_root=out_root, force=force)
        return fn, pdf

    from src.compiler.docx_builder import DOCX_DEFAULT
    need_docx = "handout" in kinds and (docx if docx is not None else DOCX_DEFAULT)

    with ThreadPoolExecutor(max_workers=max(1, len(kinds) + (1 if need_docx else 0))) as ex:
        fut_docx = ex.submit(_build_docx_one, lesson, out_root, json_path, ca_pre, force, prefix) if need_docx else None
        results = list(ex.map(one, kinds))
        if fut_docx:
            fut_docx.result()

    if not quiet:
        for _fn, pdf in results:
            print(f"{prefix}OK → {pdf}")
        # Bố cục bản IN chỉ lộ ra trên PDF (đầu mục mồ côi, trang loãng, chữ đè chữ).
        # Với phiếu `don_trang`: soi cả `handout` lẫn `btvn`, ngưỡng đáy trắng 5,2cm và CHẶN (trừ --force).
        dau_muc = [f"{s.number}. {s.title}" for s in lesson.stages]
        don_trang = bool(getattr(lesson, "don_trang", False))
        la_de_thi = getattr(lesson, "theme", "") == "de_thi"
        print_errs: list[str] = []
        for fn, pdf in results:
            if fn in ("handout", "btvn"):
                for m in check_print_layout(
                    pdf, dau_muc,
                    max_hut_cm=5.2 if don_trang else None,
                    check_last_page=don_trang,
                ):
                    tag = f"[{fn}] " if fn == "btvn" else ""
                    if don_trang and not force:
                        print_errs.append(f"{tag}{m}")
                        print(f"{prefix}  ✗ {tag}{m}", file=sys.stderr)
                    else:
                        print(f"{prefix}  ⚠ {tag}{m}")
            if fn in ("handout", "guide", "btvn"):
                for m in check_overfull_log(pdf):
                    tag = f"[{fn}] "
                    if la_de_thi and fn in ("handout", "guide") and not force:
                        print_errs.append(f"{tag}{m}")
                        print(f"{prefix}  ✗ {tag}{m}", file=sys.stderr)
                    else:
                        print(f"{prefix}  ⚠ {tag}{m}")
        if print_errs:
            raise PrintLayoutError(
                f"print_gate chặn '{lesson.slug}' ({len(print_errs)} lỗi bố cục bản in — "
                f"đẩy dịch lên hoặc chạy --force để xem nháp).")
    return results


def _build_docx_one(lesson: LessonPackage, out_root: Path, json_path, ca_pre: str,
                    force: bool = False, prefix: str = "") -> Path | None:
    from src.compiler.docx_builder import build_docx
    lesson_dir = Path(json_path).resolve().parent if json_path else None
    path, errs = build_docx(lesson, out_root / lesson.slug,
                            ten_ban_in(lesson, json_path, "handout", ca_pre),
                            lesson_dir=lesson_dir, force=force)
    if path is not None:
        print(f"{prefix}OK → {path}")
    for e in errs[:25]:
        print(f"{prefix}  {'⚠' if path else '✗'} [docx] {e}", file=sys.stderr if not path else sys.stdout)
    if len(errs) > 25:
        print(f"{prefix}  … còn {len(errs) - 25} lỗi [docx] nữa")
    return path


def cmd_build_docx(args: argparse.Namespace) -> int:
    """CHỈ ra bản Word (.docx) của phiếu HS — xem nhanh / sửa trong Word."""
    lesson = _load(args.lesson)
    if not _gate_before_build(lesson, getattr(args, "force", False), lesson_path=args.lesson):
        return 1
    ca_pre = get_ca_prefix(lesson, args.lesson)
    path = _build_docx_one(lesson, _out_root(args.lesson), args.lesson, ca_pre,
                           force=getattr(args, "force", False))
    return 0 if path else 1


def cmd_build_handout(args: argparse.Namespace) -> int:
    lesson = _load(args.lesson)
    if not _gate_before_build(lesson, getattr(args, "force", False), lesson_path=args.lesson):
        return 1
    ca_pre = get_ca_prefix(lesson, args.lesson)
    pdf = build_pdf(render_handout(lesson), slug=lesson.slug,
                    filename=ten_ban_in(lesson, args.lesson, "handout", ca_pre),
                    out_root=_out_root(args.lesson))
    print(f"OK → {pdf}")
    return 0


def cmd_build_guide(args: argparse.Namespace) -> int:
    lesson = _load(args.lesson)
    if not _gate_before_build(lesson, getattr(args, "force", False), lesson_path=args.lesson):
        return 1
    ca_pre = get_ca_prefix(lesson, args.lesson)
    pdf = build_pdf(render_guide(lesson), slug=lesson.slug,
                    filename=ten_ban_in(lesson, args.lesson, "guide", ca_pre),
                    out_root=_out_root(args.lesson))
    print(f"OK → {pdf}")
    return 0


def cmd_build_slide(args: argparse.Namespace) -> int:
    lesson = _load(args.lesson)
    if not _gate_before_build(lesson, getattr(args, "force", False), lesson_path=args.lesson):
        return 1
    ca_pre = get_ca_prefix(lesson, args.lesson)
    pdf = build_pdf(render_slide(lesson), slug=lesson.slug,
                    filename=ten_ban_in(lesson, args.lesson, "slide", ca_pre),
                    out_root=_out_root(args.lesson))
    print(f"OK → {pdf}")
    return 0


def cmd_build_all(args: argparse.Namespace) -> int:
    """Sinh cả 3 bản SONG SONG từ cùng một gói bài (validate sạch trước).
    `--only handout|guide|slide` để dựng nhanh 1 bản khi soạn nháp."""
    lesson = _load(args.lesson)
    if not getattr(args, "skip_validate", False):
        if not _gate_before_build(lesson, getattr(args, "force", False), getattr(args, "fast", False),
                                  lesson_path=args.lesson):
            return 1
    only = getattr(args, "only", None)
    kinds = [only] if only else _kinds_for(lesson)
    try:
        _build_kinds(lesson, kinds, _out_root(args.lesson), force=getattr(args, "force", False),
                     json_path=args.lesson, docx=getattr(args, "docx", None))
    except PrintLayoutError as e:
        print(f"✗ {e}", file=sys.stderr)
        _set_lesson_status(lesson.slug, "print_gate_failed")
        return 1
    _set_lesson_status(lesson.slug, "built")
    return 0


def cmd_build_folder(args: argparse.Namespace) -> int:
    """Build MỌI phiếu trong một folder tuần (vd folder có phieu-a + phieu-b).

    Mỗi file: validate trước, sạch mới build cả 3 bản. File nào còn vi phạm thì
    bỏ qua (trừ --force) — in bảng tổng kết để không sót/không build mù."""
    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"✗ Không phải folder: {folder}", file=sys.stderr)
        return 1
    files = [j for j in sorted(folder.glob("*.json")) if _is_lesson_json(j)]
    if not files:
        print(f"(Không thấy lesson JSON nào trong {folder}.)")
        return 0

    force = getattr(args, "force", False)
    built, skipped, failed = [], [], []
    for j in files:
        try:
            lesson = _load(str(j))
        except SystemExit:
            failed.append((j.name, "không load được"))
            continue
        print(f"\n▶ {lesson.slug} — {lesson.title}")
        if not _gate_before_build(lesson, force, lesson_path=str(j)):
            skipped.append(lesson.slug)
            continue
        out_root = _out_root(str(j))
        try:
            _build_kinds(lesson, _kinds_for(lesson), out_root, force=force, prefix="  ", json_path=str(j),
                         docx=getattr(args, "docx", None))
            _set_lesson_status(lesson.slug, "built")
            built.append(lesson.slug)
        except Exception as e:  # noqa: BLE001 — báo lỗi build 1 phiếu, vẫn chạy tiếp phiếu khác
            failed.append((lesson.slug, str(e).splitlines()[0]))
            print(f"  ✗ build lỗi: {str(e).splitlines()[0]}", file=sys.stderr)

    print(f"\n{'─'*60}")
    print(f"Tổng {len(files)} phiếu: {len(built)} build | {len(skipped)} bỏ (chưa sạch) | {len(failed)} lỗi build")
    for slug in skipped:
        print(f"  ⤳ bỏ qua (chưa sạch): {slug}")
    for name, why in failed:
        print(f"  ✗ {name}: {why}")
    return 1 if (skipped or failed) else 0


def cmd_build_summary(args: argparse.Namespace) -> int:
    """Sinh phiếu TỔNG KẾT CHƯƠNG 1 trang: bản HS (sơ đồ trống) + bản GV (có đáp án)."""
    data = json.loads(Path(args.summary).read_text(encoding="utf-8"))
    summary = ChapterSummary.model_validate(data)
    out_root = _out_root(args.summary)
    pdf = build_pdf(render_summary(summary, show_solution=False), slug=summary.slug,
                    filename="tongket-hs", out_root=out_root)
    print(f"OK → {pdf}")
    pdf = build_pdf(render_summary(summary, show_solution=True), slug=summary.slug,
                    filename="tongket-gv", out_root=out_root)
    print(f"OK → {pdf}")
    return 0


def _thuyetminh_escape_issues(spec: ThuyetMinhSpec) -> list[str]:
    """Cổng hygiene: %/# thô (& thô ngoài $) làm VỠ build — soi mọi field text của spec."""
    issues: list[str] = []
    issues += find_text_escape_issues(spec.title, "title")
    for fld in ("lythuyet", "vidu", "dang_vd", "loisai", "kienthuc_nb"):
        for i, t in enumerate(getattr(spec, fld, [])):
            issues += find_text_escape_issues(t, f"{fld}[{i}]")
    for p in spec.phieu:
        issues += find_text_escape_issues(p.title, f"phiếu {p.code}.title")
        for i, r in enumerate(p.rows):
            issues += find_text_escape_issues(r.dang, f"phiếu {p.code}.row[{i}].dang")
    return issues


def _print_thuyetminh_report(spec: ThuyetMinhSpec) -> tuple[list[str], list[str]]:
    """In kết quả gác cổng spec (escape + giờ vô lý). Trả (errors, warnings).
    errors = escape + timing-error (CHẶN build); warnings chỉ cảnh báo."""
    escape = _thuyetminh_escape_issues(spec)
    timing_err, timing_warn = check_thuyetminh(spec)
    # Xuống dòng bảng đầu: soi LaTeX ĐÃ RENDER (lỗi nằm ở khâu render, không ở spec).
    wrap_err = check_meta_wrap(render_thuyetminh(spec))
    errors = ([f"[escape] {m}" for m in escape]
              + [f"[thuyetminh_gate] {m}" for m in timing_err + wrap_err])

    print(f"  • escape:          {'OK' if not escape else f'{len(escape)} ký tự chưa escape'}")
    print(f"  • thuyetminh_gate: {'OK' if not timing_err else f'{len(timing_err)} giờ VÔ LÝ'}")
    for m in timing_err:
        print(f"    ✗ {m}")
    print(f"  • bảng đầu xuống dòng: {'OK' if not wrap_err else f'{len(wrap_err)} ô ríu rít'}")
    for m in wrap_err:
        print(f"    ✗ {m}")
    print(f"  • cân giờ (cảnh báo): {'OK' if not timing_warn else f'{len(timing_warn)} lệch chuẩn'}")
    for m in timing_warn:
        print(f"    ⚠ {m}")
    return errors, timing_warn


def cmd_validate_thuyetminh(args: argparse.Namespace) -> int:
    """Gác cổng PHIẾU THUYẾT MINH (spec) — soi giờ vô lý TRƯỚC khi Thầy chốt số câu."""
    spec = ThuyetMinhSpec.model_validate(json.loads(Path(args.spec).read_text(encoding="utf-8")))
    print(f"▶ Soi spec '{spec.slug}' — {spec.title} (tầng {spec.tier}, {spec.grade}/{spec.subject})")
    errors, _ = _print_thuyetminh_report(spec)
    if errors:
        print("\n✗ TỪ CHỐI — spec có vấn đề cần sửa:")
        for m in errors:
            print(f"  {m}")
        return 1
    print("\n✓ Spec qua cổng. Bước kế: build-thuyetminh → Thầy chốt số câu.")
    return 0


def cmd_build_thuyetminh(args: argparse.Namespace) -> int:
    """Render PHIẾU THUYẾT MINH (spec) → PDF cho Thầy xem & chốt số câu (spec-first)."""
    spec = ThuyetMinhSpec.model_validate(json.loads(Path(args.spec).read_text(encoding="utf-8")))
    force = getattr(args, "force", False)

    errors, _ = _print_thuyetminh_report(spec)
    if errors and not force:
        print("\n✗ TỪ CHỐI BUILD — spec có vấn đề (thêm --force để build nháp):", file=sys.stderr)
        for m in errors:
            print(f"  {m}", file=sys.stderr)
        return 1
    if errors and force:
        print("  (--force: bỏ qua lỗi spec, build nháp)")

    # Đặt tên file PDF đầu ra cho thuyết minh:
    # Tự động chèn lớp + tầng (ví dụ lop-9c, lop-7b) vào tên file PDF thuyết minh
    parent_name = Path(args.spec).parent.name.lower()
    is_chuong = "chuong" in parent_name or "phan-so" in parent_name or "chuong" in spec.slug.lower()

    if is_chuong:
        pdf_filename = spec.slug
        grade_tier = f"{spec.grade}{spec.tier.lower()}" if spec.grade and spec.tier else spec.grade
        if grade_tier and grade_tier not in pdf_filename:
            if pdf_filename.startswith("thuyet-minh-"):
                # Thay thuyet-minh-lop-9- bằng thuyet-minh-lop-9c-
                if f"thuyet-minh-{spec.grade}-" in pdf_filename:
                    pdf_filename = pdf_filename.replace(f"thuyet-minh-{spec.grade}-", f"thuyet-minh-{grade_tier}-")
                else:
                    pdf_filename = f"thuyet-minh-{grade_tier}-" + pdf_filename[12:]
            elif pdf_filename == "thuyet-minh":
                pdf_filename = f"thuyet-minh-{grade_tier}"
            else:
                pdf_filename = f"thuyet-minh-{grade_tier}-{pdf_filename}"
    else:
        pdf_filename = "thuyet-minh"

    pdf = build_pdf(render_thuyetminh(spec), slug=spec.slug, filename=pdf_filename,
                    out_root=_out_root(args.spec), force=force)
    print(f"OK → {pdf}")
    from src.compiler.docx_builder import DOCX_DEFAULT, build_thuyetminh_docx
    want = getattr(args, "docx", None)
    if want if want is not None else DOCX_DEFAULT:
        path, errs = build_thuyetminh_docx(spec, pdf.parent, pdf_filename, force=force)
        if path:
            print(f"OK → {path}")
        for e in errs[:25]:
            print(f"  {'⚠' if path else '✗'} [docx] {e}")
    return 0


def _print_de_report(spec: DeSpec) -> tuple[list[str], list[str]]:
    """In kết quả gác cổng thuyết minh đề. Trả (errors, warnings)."""
    errors, warns = check_de(spec)
    print(f"  • de_gate: {'OK' if not errors else f'{len(errors)} chỗ VÔ LÝ'}")
    for m in errors:
        print(f"    ✗ {m}")
    print(f"  • cân đề (cảnh báo): {'OK' if not warns else f'{len(warns)} lệch chuẩn'}")
    for m in warns:
        print(f"    ⚠ {m}")
    return [f"[de_gate] {m}" for m in errors], warns


def cmd_validate_de(args: argparse.Namespace) -> int:
    """Gác cổng THUYẾT MINH ĐỀ — soi điểm/giờ vô lý TRƯỚC khi Thầy chốt cấu trúc đề."""
    spec = DeSpec.model_validate(json.loads(Path(args.spec).read_text(encoding="utf-8")))
    print(f"▶ Soi thuyết minh đề '{spec.slug}' — {spec.title} "
          f"(tầng {spec.tier}, {spec.grade}/{spec.subject}, {len(spec.de)} đề)")
    errors, _ = _print_de_report(spec)
    if errors:
        print("\n✗ TỪ CHỐI — thuyết minh đề có vấn đề cần sửa:")
        for m in errors:
            print(f"  {m}")
        return 1
    print("\n✓ Qua cổng. Bước kế: build-de → Thầy chốt cấu trúc đề.")
    return 0


def cmd_build_de(args: argparse.Namespace) -> int:
    """Render THUYẾT MINH ĐỀ (DeSpec) → PDF cho Thầy xem & chốt trước khi ra đề thật."""
    spec = DeSpec.model_validate(json.loads(Path(args.spec).read_text(encoding="utf-8")))
    force = getattr(args, "force", False)

    errors, _ = _print_de_report(spec)
    if errors and not force:
        print("\n✗ TỪ CHỐI BUILD — thuyết minh đề có vấn đề (thêm --force để build nháp):",
              file=sys.stderr)
        for m in errors:
            print(f"  {m}", file=sys.stderr)
        return 1
    if errors and force:
        print("  (--force: bỏ qua lỗi, build nháp)")

    pdf = build_pdf(render_de(spec), slug=spec.slug, filename=spec.slug,
                    out_root=_out_root(args.spec), force=force)
    print(f"OK → {pdf}")
    return 0


def _run_validation(lesson: LessonPackage, fast: bool = False,
                    lesson_path: str | None = None) -> tuple[list[str], list[str], list[str]]:
    """Chạy toàn bộ trọng tài S2 trên 1 gói bài. Trả về (vi phạm chặn, cảnh báo
    trình bày, cảnh báo độ dốc). Dùng chung cho `validate` lẫn `validate-all`.

    `fast=True` BỎ QUA answer_gate (SymPy — chậm nhất) để soi nhanh lúc soạn nháp;
    full validate (có SymPy) vẫn BẮT BUỘC trước approve."""
    violations: list[str] = []
    for loc, text in _iter_text(lesson):
        try:
            sanitize(text)
        except UnsafeLatexError as e:
            violations.append(f"[latex_sanitizer] {loc}: {e}")

    sch = validate_lesson_structure(lesson)
    for e in sch.errors:
        violations.append(f"[schema_validator] {e}")

    # Khoá lạ trong JSON thô: pydantic đã vứt đi TRƯỚC khi tới đây, nên phải đọc lại
    # file gốc mới thấy. Đây là lưới chặn họ lỗi "dữ liệu có trong seed mà không tới
    # được bản in" đã tái diễn ba lần (solution / writelines / answer).
    khoa_la_warns: list[str] = []
    if lesson_path:
        try:
            khoa_la_warns = [
                f"[schema_validator] {m}"
                for m in check_khoa_la(json.loads(Path(lesson_path).read_text(encoding="utf-8")))
            ]
        except (OSError, ValueError):
            pass    # đọc lại được thì tốt, không thì thôi — cổng chính đã chạy trên object

    # Lệnh LaTeX trần dính liền chữ Việt (`\parĐáp`) làm Tectonic chết lúc build —
    # bắt ở validate để khỏi phải đọc log Tectonic mới biết.
    violations.extend(f"[trinh_bay_gate] {m}" for m in check_lenh_dinh_chu(lesson))

    # Đáp án đề kiểm tra / đề ôn: trình bày như HS đi thi — không ⇔, không hệ thức lượng
    # trực tiếp (phải qua đồng dạng), bài hình phải có hình (Thầy chốt 01/10/2026).
    violations.extend(f"[loi_giai_thi_gate] {m}" for m in check_loi_giai_thi(lesson))
    # Phiếu học tập cũng KHÔNG dùng ⇔ (Thầy 16/11/2026) — trước chỉ gác đề thi.
    violations.extend(f"[loi_giai_thi_gate] {m}" for m in check_tuong_duong_phieu(lesson))
    # Cổng duyệt đề thi (Thầy chốt 18/12/2026): 4 phương án TN, kí hiệu góc chuẩn,
    # tabular không cứng/dính chữ, minipage không đè nhãn Bài N., cảnh báo lãi suất/khoảng trắng.
    dt_errs, dt_warns = check_de_thi(lesson)
    violations.extend(f"[de_thi_gate] {m}" for m in dt_errs)

    diff = check_difficulty(lesson)
    for r in diff.reasons:
        violations.append(f"[difficulty_gate] {r}")

    # Đề ↔ hình: hình thiếu nhãn mà đề đang hỏi, nhãn tia sai quy ước, bài chép nhân bản.
    violations.extend(f"[figure_gate] {m}" for m in check_figures(lesson))

    # Ảnh: đường dẫn tuyệt đối / trỏ vào file không có → Tectonic gãy lúc build.
    if lesson_path:
        violations.extend(f"[figure_gate] {v}" for v in check_image_paths(lesson_path))

    warns = khoa_la_warns + [f"[de_thi_gate] {m}" for m in dt_warns] + find_presentation_warnings(lesson)
    ramp_warns = check_ramp(lesson)

    # Dẫn dắt phiếu (Thầy 04/11/2026): mượn hình bài trên, tụt mức / lộn hình thức, khuôn bốn
    # điểm cũ, điền khuyết không ra khung bài giải, tiêu đề rơi trước BTVN. CHẶN phiếu khuôn
    # mới (có "Đích của buổi học"); phiếu cũ chỉ cảnh báo.
    dd = [f"[dan_dat_gate] {m}" for m in check_dan_dat_chan(lesson)]
    if la_khuon_moi(lesson):
        violations.extend(dd)
    else:
        warns = warns + dd
    warns = warns + [f"[dan_dat_gate] {m}" for m in check_dan_dat_canh_bao(lesson)]

    if not fast:  # answer_gate chạy SymPy (đắt) — bỏ khi --fast, bắt buộc lại trước approve
        ans_fail, ans_incon = check_answers(lesson)
        violations.extend(f"[answer_gate] {m}" for m in ans_fail)
        warns = warns + [f"[answer_gate] (cần kiểm tay) {m}" for m in ans_incon]

    # Phiếu phân tầng: kiểm quỹ phút + tỉ lệ 40-40-20 từng phiếu (Thầy chốt 2026-06-11).
    warns = warns + [f"[figure_gate] {m}" for m in warn_figures(lesson)]
    warns = warns + [f"[trinh_bay_gate] {m}" for m in check_trinh_bay(lesson)]
    warns = warns + [f"[duration_gate] {m}" for m in check_duration(lesson)]
    return violations, warns, ramp_warns


def cmd_validate(args: argparse.Namespace) -> int:
    lesson = _load(args.lesson)
    fast = getattr(args, "fast", False)
    note = "  (--fast: BỎ SymPy answer_gate — nhớ chạy full trước approve)" if fast else ""
    print(f"▶ Đang trọng tài '{lesson.slug}' — {lesson.title}{note}")
    violations, warns, ramp_warns = _run_validation(lesson, fast=fast, lesson_path=args.lesson)

    n_unsafe = sum(1 for v in violations if v.startswith("[latex_sanitizer]"))
    n_schema = sum(1 for v in violations if v.startswith("[schema_validator]"))
    n_diff = sum(1 for v in violations if v.startswith("[difficulty_gate]"))
    n_ans = sum(1 for v in violations if v.startswith("[answer_gate]"))
    n_fig = sum(1 for v in violations if v.startswith("[figure_gate]"))
    print(f"  • latex_sanitizer:  {'OK' if n_unsafe == 0 else f'{n_unsafe} vi phạm'}")
    print(f"  • schema_validator: {'OK' if n_schema == 0 else f'{n_schema} lỗi'}")
    print(f"  • difficulty_gate:  {'OK' if n_diff == 0 else f'{n_diff} lý do từ chối'}")
    print(f"  • answer_gate:      {'OK' if n_ans == 0 else f'{n_ans} đáp án SAI'}")
    print(f"  • figure_gate:      {'OK' if n_fig == 0 else f'{n_fig} lệch đề↔hình / bài nhân bản'}")
    print(f"  • visual_linter:    {'OK' if not warns else f'{len(warns)} cảnh báo trình bày'}")
    for w in warns:
        print(f"    ⚠ {w}")
    print(f"  • gradient_gate:    {'OK' if not ramp_warns else f'{len(ramp_warns)} cảnh báo độ dốc'}")
    for w in ramp_warns:
        print(f"    ⚠ {w}")

    spec_warns = check_spec_conformance(lesson, args.lesson)
    spec_warns += [f"[sgk_style] {m}" for m in check_sgk_style(lesson)]
    spec_warns += [f"[sgk_style] {m}" for m in check_vi_du_style(lesson)]
    spec_warns += [f"[sgk_style] {m}" for m in check_goi_ten_canh(lesson)]
    # Ví dụ ↔ bài tập: trùng khuôn / không đi cùng bài / chưa điền khuyết / TH thiếu gợi ý.
    spec_warns += [f"[vi_du_gate] {m}" for m in check_vi_du(lesson)]
    # Nhãn điểm bị nét vẽ đè qua (góp ý chương V lớp 9C, 26/09/2026).
    spec_warns += [f"[nhan_hinh] {m}" for m in check_nhan_hinh(lesson)]
    print(f"  • spec_gate:        {'OK (hoặc không có spec)' if not spec_warns else f'{len(spec_warns)} lệch hợp đồng'}")
    for w in spec_warns:
        print(f"    ⚠ {w}")

    if violations:
        print("\n✗ TỪ CHỐI — vi phạm cần dệt lại:")
        for v in violations:
            print(f"  {v}")
        _set_lesson_status(lesson.slug, "validation_failed")
        return 1

    _set_lesson_status(lesson.slug, "validated")
    print("\n✓ Gói bài qua cổng S2. Bước kế tiếp: approve → build")
    return 0


def _is_lesson_json(json_path: Path) -> bool:
    """Lesson thường: có 'stages' ở cấp cao nhất (phân biệt với phiếu tổng kết /
    file metadata chương trình)."""
    try:
        d = json.loads(json_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return False
    return isinstance(d, dict) and "stages" in d


def _iter_lesson_files(grade: str | None, subject: str | None):
    """Duyệt mọi file lesson JSON dưới inputs/seeds (bỏ chuong-trinh-hoc, bỏ tổng kết
    & metadata). Trả về Path, lọc theo --grade/--subject nếu có."""
    if not SEEDS_DIR.exists():
        return
    for j in sorted(SEEDS_DIR.rglob("*.json")):
        rel = j.resolve().relative_to(SEEDS_DIR.resolve())
        if "chuong-trinh-hoc" in rel.parts or not _is_lesson_json(j):
            continue
        g = rel.parts[0] if len(rel.parts) >= 1 else ""
        s = rel.parts[1] if len(rel.parts) >= 2 else ""
        if grade and g != grade:
            continue
        if subject and s != subject:
            continue
        yield j


def cmd_validate_all(args: argparse.Namespace) -> int:
    """Chạy trọng tài S2 trên TẤT CẢ lesson JSON — gác cổng cả kho trước khi build/commit."""
    files = list(_iter_lesson_files(args.grade, args.subject))
    if not files:
        print("(Không thấy lesson JSON nào khớp bộ lọc.)")
        return 0

    n_fail = n_warn = 0
    for j in files:
        try:
            lesson = LessonPackage.model_validate(json.loads(j.read_text(encoding="utf-8")))
        except Exception as e:  # noqa: BLE001 — báo file hỏng, không dừng cả mẻ
            n_fail += 1
            print(f"  ✗ {j.name:<40} [KHÔNG LOAD ĐƯỢC] {e}")
            continue
        violations, warns, ramp_warns = _run_validation(lesson, lesson_path=str(j))
        nw = len(warns) + len(ramp_warns)
        if violations:
            n_fail += 1
            print(f"  ✗ {lesson.slug:<40} {len(violations)} vi phạm")
            for v in violations:
                print(f"        {v}")
        else:
            if nw:
                n_warn += 1
            tag = "OK" if not nw else f"OK ({nw} cảnh báo)"
            print(f"  ✓ {lesson.slug:<40} {tag}")

    print(f"\n{'─'*60}")
    print(f"Tổng: {len(files)} bài | {len(files) - n_fail} qua | {n_fail} TỪ CHỐI | {n_warn} có cảnh báo")
    return 1 if n_fail else 0


def cmd_audit(args: argparse.Namespace) -> int:
    """SOI CẢ KHO — ba thứ mà `validate` từng phiếu KHÔNG bao giờ thấy.

    Sinh ra sau ngày 19/08/2026: Thầy hỏi "sao thuyết minh chương V khác chương IV?" —
    hoá ra PDF trên Drive là bản build cũ hơn renderer 4 ngày, và luật ví dụ mới thêm
    hôm trước chưa hề áp cho 38 phiếu còn lại. Cả hai đều là thứ chỉ lộ khi nhìn TOÀN KHO.
    """
    from src.validators.staleness_gate import check_stale, tom_tat as _tom_tat
    from src.validators import check_vi_du_style, check_goi_ten_canh, check_vi_du, check_nhan_hinh
    from src.schema.thuyetminh_spec import ThuyetMinhSpec
    from src.validators.thuyetminh_gate import check_thuyetminh

    loi = 0
    # Bộ lọc dùng chung cho cả ba mục, để `make audit GRADE=lop-9` nhất quán.
    def _khop(path: Path) -> bool:
        parts = path.parts
        return ((not args.grade or args.grade in parts)
                and (not args.subject or args.subject in parts))

    # ── 1. PDF lỗi thời ──────────────────────────────────────────────────
    outs = [d for d in sorted(settings.OUTPUTS_DIR.rglob("*"))
            if d.is_dir() and any(d.glob("*.pdf")) and _khop(d)]
    stale = check_stale(outs)
    print(f"1. BẢN IN LỖI THỜI — {_tom_tat(stale) if stale else 'không có'}")
    if stale:
        loi += 1
        thu_muc = sorted({s.pdf.parent for s in stale})
        for d in thu_muc[:12]:
            n = sum(1 for s in stale if s.pdf.parent == d)
            print(f"     {d.relative_to(settings.ROOT)}  ({n} PDF)")
        if len(thu_muc) > 12:
            print(f"     … và {len(thu_muc) - 12} thư mục nữa")
        print("     → `make rebuild` (đổi template) hoặc `make b Q=…` (sửa lẻ một phiếu)")

    # ── 2. Ví dụ chưa đúng khuôn bài giải mẫu ────────────────────────────
    print()
    xau = []
    for j in _iter_lesson_files(args.grade, args.subject):
        try:
            les = LessonPackage.model_validate(json.loads(j.read_text(encoding="utf-8")))
        except Exception:
            continue
        w = check_vi_du_style(les) + check_goi_ten_canh(les) + check_vi_du(les) + check_nhan_hinh(les)
        if w:
            xau.append((j, w))
    tong = sum(len(w) for _, w in xau)
    print(f"2. VÍ DỤ / LỜI GIẢI SAI KHUÔN — {tong} cảnh báo ở {len(xau)} phiếu"
          if xau else "2. VÍ DỤ / LỜI GIẢI SAI KHUÔN — không có")
    if xau:
        loi += 1
        for j, w in xau[:15]:
            print(f"     {len(w):3}  {j.relative_to(settings.ROOT)}")
        if len(xau) > 15:
            print(f"     … và {len(xau) - 15} phiếu nữa")

    # ── 3. Phiếu thuyết minh trượt cổng ──────────────────────────────────
    print()
    specs = [f for f in sorted((settings.ROOT / "inputs" / "seeds").rglob("thuyet-minh*.json"))
             if _khop(f)]
    hong = []
    for f in specs:
        try:
            spec = ThuyetMinhSpec.model_validate(json.loads(f.read_text(encoding="utf-8")))
        except Exception as e:  # noqa: BLE001
            hong.append((f, [f"KHÔNG LOAD ĐƯỢC: {e}"]))
            continue
        v, _warn = check_thuyetminh(spec)          # (lỗi CHẶN, cảnh báo) — chỉ lấy lỗi
        v = v + _thuyetminh_escape_issues(spec)
        if v:
            hong.append((f, v))
    print(f"3. PHIẾU THUYẾT MINH TRƯỢT CỔNG — {len(hong)}/{len(specs)} spec"
          if hong else f"3. PHIẾU THUYẾT MINH — {len(specs)} spec đều sạch")
    if hong:
        loi += 1
        for f, v in hong:
            print(f"     {len(v):3}  {f.relative_to(settings.ROOT)}")

    print(f"\n{'─' * 60}")
    print("✓ Cả kho sạch." if not loi else f"✗ {loi}/3 mục cần xử lý trước khi giao Thầy.")
    return 1 if loi else 0


def cmd_rebuild(args: argparse.Namespace) -> int:
    """Build LẠI mọi bài ĐÃ CÓ output (đủ 3 PDF) — để lan thay đổi design_tokens /
    template ra toàn bộ phiếu, không sót. Dùng --all để build cả bài chưa từng build."""
    files = list(_iter_lesson_files(args.grade, args.subject))
    if not files:
        print("(Không thấy lesson JSON nào khớp bộ lọc.)")
        return 0

    n_ok = n_skip = n_err = 0
    for j in files:
        status = _build_status(j)
        if not args.all and not (status["ok_json"] and all(status["pdfs"].values())):
            n_skip += 1
            continue
        try:
            lesson = _load(str(j))
            out_root = _out_root(str(j))
            # rebuild = lan thay đổi template/design_tokens → FORCE compile lại (bỏ skip-hash).
            _build_kinds(lesson, _kinds_for(lesson), out_root, force=True, quiet=True, json_path=str(j))
            _set_lesson_status(lesson.slug, "built")
            n_ok += 1
            print(f"  ✓ {lesson.slug}")
        except SystemExit:
            raise
        except Exception as e:  # noqa: BLE001 — 1 bài lỗi không chặn cả mẻ
            n_err += 1
            print(f"  ✗ {j.name}: {e}")

    print(f"\n{'─'*60}")
    print(f"Rebuild: {n_ok} bài OK | {n_skip} bỏ qua (chưa từng build) | {n_err} lỗi")
    return 1 if n_err else 0


# ── Curriculum / progress / scaffold commands ───────────────────────────────────

def _load_curriculum_meta() -> dict:
    """Đọc curriculum.json → {folder: row}, chấp nhận cả schema cũ (`subjects`)
    lẫn mới (`grades` → `subjects`). Dùng để giữ metadata Thầy điền tay khi sync."""
    meta: dict = {}
    if not CURRICULUM_PATH.exists():
        return meta
    try:
        data = json.loads(CURRICULUM_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return meta
    subject_blocks = (
        [s for g in data["grades"].values() for s in g.values()]
        if "grades" in data
        else list(data.get("subjects", {}).values())
    )
    for rows in subject_blocks:
        for wk in rows:
            meta[wk.get("folder", "")] = wk
    return meta


def _scan_tree() -> dict:
    """Quét inputs/seeds/<lớp>/<môn>/<tuần>/ → {grade: {subject: [ {folder, weeks,
    topic, has_source_pdf, lessons:[{file, slug, ok_json, pdfs}]} ]}}.
    Bỏ folder chuong-trinh-hoc (ở cấp môn)."""
    tree: dict = {}
    if not SEEDS_DIR.exists():
        return tree
    for grade_dir in sorted(d for d in SEEDS_DIR.iterdir() if d.is_dir()):
        subjects: dict = {}
        for subject_dir in sorted(d for d in grade_dir.iterdir() if d.is_dir()):
            if subject_dir.name == "chuong-trinh-hoc":
                continue
            weeks = []
            for wf in _week_folders(subject_dir):
                lessons = [
                    {"file": j.name, **_build_status(j)}
                    for j in sorted(wf.glob("*.json")) if _is_lesson_json(j)
                ]
                weeks.append({
                    "folder": wf.name,
                    "weeks": _week_nums(wf.name),
                    "topic": _topic_slug(wf.name),
                    "has_source_pdf": any(wf.glob("*.pdf")),
                    "lessons": lessons,
                })
            subjects[subject_dir.name] = weeks
        tree[grade_dir.name] = subjects
    return tree


def cmd_curriculum_sync(args: argparse.Namespace) -> int:
    """Sinh/cập nhật config/curriculum.json từ cây tuần — giữ lại metadata Thầy
    đã điền tay (deadline, duration_hours, target_lessons, note) theo folder."""
    old = _load_curriculum_meta()

    tree = _scan_tree()
    manifest = {
        "_doc": "Manifest chương trình — sinh tự động từ inputs/seeds bởi `curriculum-sync`. "
                "Cấu trúc: grades → subjects → tuần. "
                "Các trường deadline/duration_hours/target_lessons/note được giữ nguyên khi sync lại; "
                "Thầy điền tay vào đây.",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "grades": {},
    }
    n_weeks = n_subjects = 0
    for grade, subjects in tree.items():
        grade_block: dict = {}
        for subject, weeks in subjects.items():
            rows = []
            for wk in weeks:
                prev = old.get(wk["folder"], {})
                rows.append({
                    "folder": wk["folder"],
                    "weeks": wk["weeks"],
                    "topic": wk["topic"],
                    "deadline": prev.get("deadline"),
                    "duration_hours": prev.get("duration_hours"),
                    "target_lessons": prev.get("target_lessons"),
                    "note": prev.get("note", ""),
                })
                n_weeks += 1
            grade_block[subject] = rows
            n_subjects += 1
        manifest["grades"][grade] = grade_block

    CURRICULUM_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"✓ Manifest → {CURRICULUM_PATH}  ({len(tree)} lớp, {n_subjects} môn, {n_weeks} tuần)")
    print("  Mở file để điền deadline/duration_hours/target_lessons cho từng tuần.")
    return 0


def cmd_progress(args: argparse.Namespace) -> int:
    """Quét sống cây tuần, báo trạng thái: PDF nguồn? lesson JSON? đã build chưa?"""
    tree = _scan_tree()
    if not tree:
        print("(Chưa có cây seeds. Tạo inputs/seeds/<lớp>/<mon>/tuanNN-<chu-de>/ trước.)")
        return 0

    meta = _load_curriculum_meta()

    tot = dict(weeks=0, src=0, json=0, built=0)
    for grade, subjects in tree.items():
        if args.grade and args.grade != grade:
            continue
        print(f"\n{'═'*60}\n{_grade_label(grade)}  [{grade}]")
        for subject, weeks in subjects.items():
            if args.subject and args.subject != subject:
                continue
            print(f"\n{SUBJECT_LABELS.get(subject, subject.upper())}")
            for wk in weeks:
                tot["weeks"] += 1
                has_src = wk["has_source_pdf"]
                lessons = wk["lessons"]
                n_built = sum(1 for l in lessons if l["ok_json"] and all(l["pdfs"].values()))
                if has_src:
                    tot["src"] += 1
                if lessons:
                    tot["json"] += 1
                if lessons and n_built == len(lessons):
                    tot["built"] += 1

                done = bool(lessons) and n_built == len(lessons)
                if args.todo and done:
                    continue

                src_tag = "PDF✓" if has_src else "PDF✗"
                md = meta.get(wk["folder"], {})
                extra = ""
                if md.get("deadline"):
                    extra += f"  ⏰{md['deadline']}"
                if md.get("duration_hours"):
                    extra += f"  {md['duration_hours']}h"
                print(f"  {wk['folder']:<42} [{src_tag}] {len(lessons)} bài{extra}")
                for l in lessons:
                    if not l["ok_json"]:
                        print(f"      • {l['file']:<36} [JSON LỖI]")
                        continue
                    b = l["pdfs"]
                    btag = " ".join(f"{k}{'✓' if v else '✗'}" for k, v in b.items())
                    print(f"      • {l['slug']:<36} [build: {btag}]")

    print(f"\n{'─'*60}")
    print(f"Tổng: {tot['weeks']} tuần | {tot['src']} có nguồn | "
          f"{tot['json']} có JSON | {tot['built']} build xong cả phiếu")
    if not CURRICULUM_PATH.exists():
        print("Gợi ý: chạy `python -m src.main curriculum-sync` để có manifest + deadline.")
    return 0


def _skeleton(slug: str, title: str, eyebrow: str, grade: str, class_tier: str = "",
              chuong: str = "", subject: str = "") -> dict:
    """Khung 5 chặng map 4 tầng: concept=Kiến thức cần nhớ (đóng khung), practice1/2=BT trên lớp,
    reflection=BTVN + Bài tập mở rộng. Đánh số bài LIỀN MẠCH cả phiếu khi điền."""
    def stage(kind, number, title, blocks, solution="", note=""):
        return {"kind": kind, "number": number, "title": title,
                "blocks": blocks, "solution": solution, "teacher_note": note}

    concept_blocks: list[dict] = [
        {"type": "noted", "variant": "theory", "title": "1. Khái niệm / Định lí",
         "text": "TODO: phát biểu ngắn gọn, chuẩn SGK (mỗi ý 1 dòng, đóng khung riêng từng mục; không dùng từ 'biệt thức')."},
    ]
    if subject == "hinh-hoc":
        concept_blocks.append(
            {"type": "figure", "width": "0.55\\linewidth",
             "caption": "TODO: Hình minh họa lý thuyết (BẮT BUỘC cho bài Hình học — checklist 23/11/2026 cột E).",
             "tikz": "\\begin{tikzpicture}[scale=0.9]\\draw (0,0) circle (1.2);\\end{tikzpicture}"}
        )
    concept_blocks.extend([
        {"type": "noted", "variant": "example", "text": "TODO: 1–2 ví dụ GV làm mẫu cùng kỹ thuật với bài luyện tập (KHÔNG ghi chú \"GV\" trong block HS; bọc nguồn bằng [[nguon:...]])."},
        # Thẻ callout có nhãn màu: variant "trap" = bẫy điểm; "target" = đích thi.
        {"type": "noted", "variant": "trap", "text": "TODO: BẪY ĐIỂM — lỗi HS hay mất điểm oan ở dạng này (vd quên ĐKXĐ, quên dấu, quên loại nghiệm)."},
        {"type": "noted", "variant": "target", "text": "TODO: ĐÍCH THI VÀO 10 — kỹ thuật này tái xuất ở câu nào của đề vào 10; mục tiêu buổi học (KHÔNG ghi tên trường/đề nguồn trần)."},
    ])

    return {
        "slug": slug,
        "title": title,
        "eyebrow": eyebrow,
        "grade_label": grade,
        "class_tier": class_tier,
        # Tầng B chọn tỉ lệ NB-TH-VD THEO CHƯƠNG (config/ban_do_vd_vdc.json) — thiếu
        # trường này thì duration_gate không soi được tỉ lệ lẫn luật gộp phiếu.
        "chuong": chuong,
        # Thầy chốt 04/11/2026: mọi phiếu mới tách BTVN thành file "Phiếu BTVN" riêng.
        "btvn_phieu_rieng": True,
        "stages": [
            stage("review", 1, "Khám phá — Mở màn / KT bài cũ", [
                # QUY TRÌNH MỞ MÀN 23/11/2026 (§16.2):
                # - Phiếu ĐẦU CHƯƠNG: title = "MỞ MÀN THỰC TẾ (3--5 phút)" (gắn kiến thức cũ dẫn vào kiến thức mới, không đi sâu kiến thức mới).
                # - Các phiếu SAU:    title = "KIỂM TRA BÀI CŨ (3--5 phút)" (2-3 câu NB nhanh bài trước / chữa BTVN tiêu biểu).
                {"type": "opener", "title": "MỞ MÀN THỰC TẾ (3--5 phút)",
                 "text": "TODO: tình huống ngắn 3–5 phút gắn kiến thức cũ dẫn vào bài (hoặc đổi title thành 'KIỂM TRA BÀI CŨ (3--5 phút)' nếu không phải phiếu đầu chương; xem 3 ví dụ mẫu ở docs/quy-chuan-hoc-lieu.md §16.2)."},
                {"type": "para", "text": "TODO: Đích của buổi học (KHÔNG ghi tên trường/đề nguồn trần)."},
            ], solution="TODO: đáp án phần mở màn / kiểm tra bài cũ.", note="TODO: điều phối đúng 3–5 phút."),
            stage("concept", 2, "Kiến thức cần nhớ", concept_blocks,
                  solution="TODO: lời giải đầy đủ ví dụ mẫu.", note="TODO: trọng tâm buổi học, lỗi sai phổ biến."),
            stage("practice1", 3, "Luyện tập 1 — BÀI TẬP TRÊN LỚP (nền)", [
                {"type": "problem", "label": "Bài 1.", "statement": "TODO: bài nền, dạng cơ bản từ nguồn. [[nguon:SGK/HK2 ...]]", "tier": "onclass"},
            ], solution="TODO: lời giải Bài 1…", note="TODO: phần nền, làm nhanh."),
            stage("practice2", 4, "Luyện tập 2 — BÀI TẬP TRÊN LỚP (vận dụng, trọng tâm thi)", [
                {"type": "problem", "label": "Bài 2.", "statement": "TODO: bài vận dụng (CHỈ ĐỀ, không hints, không chia ý gợi ý nếu là VD). [[nguon:...]]", "tier": "onclass"},
            ], solution="TODO: lời giải đầy đủ Bài 2…", note="TODO: kỹ thuật mới so với Luyện tập 1."),
            # Chặng 5 = TỔNG KẾT (tóm tắt + sơ đồ tư duy). BTVN & Mở rộng tự tách
            # thành 2 MỤC RIÊNG nhờ tier (renderer.split_reflection) — không cần
            # tự đặt tiêu đề mục, chỉ cần gắn tier="btvn"/"extend".
            stage("reflection", 5, "Tổng kết", [
                {"type": "para", "text": "TODO: tóm tắt 1–2 câu vũ khí/kỹ thuật chính của buổi."},
                # --- Sơ đồ tư duy điền khuyết (thuộc Tổng kết): thay ô tự chấm nhàm. ---
                {"type": "mindmap", "caption": "Sơ đồ tư duy — em điền các ô trống để chốt kiến thức bài học",
                 "root": "TODO: chủ đề bài",
                 "branches": [
                     {"label": "TODO: nhánh 1 (vd Khái niệm) [[blank:2.5cm]]",
                      "children": [{"label": "[[blank:2cm]]"}]},
                     {"label": "TODO: nhánh 2 (vd Kỹ thuật chính) [[blank:2.5cm]]",
                      "children": [{"label": "TODO: bước 1"}, {"label": "[[blank:2cm]]"}]},
                     {"label": "TODO: nhánh 3 (vd Dấu \"=\" / điều kiện) [[blank:2.5cm]]"},
                 ]},
                # --- Mục BÀI TẬP VỀ NHÀ (gắn tier="btvn"). ---
                {"type": "problem", "label": "Bài 3.", "statement": "TODO: BTVN cùng kiểu (BẮT BUỘC có lời giải đầy đủ trong solution; bọc nguồn bằng [[nguon:...]]).", "tier": "btvn"},
                # --- Mục BÀI TẬP MỞ RỘNG = THANG 2–3 bậc (đừng để 1 bài dốc đứng). ---
                {"type": "para", "text": "\\textbf{Nhịp cầu.} TODO: chỉ rõ kỹ thuật mới ở mở rộng khác bài trên lớp ở đâu (vd: 2 biến đã quen, lên 3 biến cần tổng ba bình phương)."},
                {"type": "problem", "label": "Bài 4.", "statement": "TODO: mở rộng bậc 1 — biến thể Bài 2 thêm 1 yếu tố. [[nguon:...]]", "tier": "extend",
                 "hints": ["TODO: gợi ý định hướng (KHÔNG lộ lời giải).", "TODO: gợi ý thứ 2 nếu vẫn bí."]},
                {"type": "problem", "label": "Bài 5.", "statement": "TODO: mở rộng bậc 2 — nâng cao nhất, vẫn không vượt tầm vào 10. [[nguon:...]]", "tier": "extend",
                 # QR video lời giải (DÀNH BẢN THƯƠNG MẠI): thêm "video":"https://…" vào
                 # problem để in QR cạnh bài. Mặc định KHÔNG bật (bản hiện tại bỏ QR).
                 "hints": ["TODO: gợi ý mở dần cho bài khó nhất."]},
            ], solution="TODO: LỜI GIẢI ĐẦY ĐỦ mọi bài BTVN + mở rộng (để GV ứng phó HS giỏi) + ĐÁP ÁN các ô trống của sơ đồ tư duy.",
               note="TODO: gợi ý chữa BTVN buổi sau; chốt sơ đồ tư duy cùng HS."),
        ],
    }


def cmd_new_lesson(args: argparse.Namespace) -> int:
    """Sinh khung lesson JSON 5 chặng/4 tầng trong folder tuần để đổ đề vào."""
    folder = Path(args.folder)
    if not folder.exists() or not folder.is_dir():
        print(f"✗ Không thấy folder: {folder}", file=sys.stderr)
        return 1

    topic = _topic_slug(folder.name)
    slug = args.slug or topic or folder.name
    out_path = folder / f"{slug}.json"
    if out_path.exists() and not args.force:
        print(f"✗ Đã tồn tại {out_path} — dùng --force để ghi đè.", file=sys.stderr)
        return 1

    # Suy ra eyebrow/grade từ vị trí folder dưới seeds (<lớp>/<môn>/<phân_lớp>/<tuần>).
    grade = subject = tier_from_path = ""
    try:
        rel = folder.resolve().relative_to(SEEDS_DIR.resolve())
        grade = rel.parts[0] if rel.parts else ""
        subject = rel.parts[1] if len(rel.parts) >= 2 else ""
        if len(rel.parts) >= 3 and rel.parts[2].startswith("lop-"):
            tier_from_path = rel.parts[2].split("-")[1].upper()
    except ValueError:
        pass
    subj_label = SUBJECT_LABELS.get(subject, "")
    title = args.title or topic.replace("-", " ").strip().capitalize() or slug
    # Tầng lớp: ưu tiên cờ --tier, sau đó suy từ tiền tố `[X]` của folder, rồi tới folder cha `lop-x`.
    # Tầng KHÔNG nhồi vào eyebrow — badge "LỚP X" trên PDF do `class_tier` lo.
    tier = (getattr(args, "tier", "") or _class_tier(folder.name) or tier_from_path).upper()
    eyebrow = f"CHỦ ĐỀ • {subj_label}".rstrip(" •") if subj_label else "CHỦ ĐỀ"

    # CHƯƠNG lấy từ đường dẫn seeds (…/chuong-04-…), cho phép --chuong đè.
    chuong = getattr(args, "chuong", "") or next(
        (part for part in folder.resolve().parts if part.startswith("chuong-")), "")
    skeleton = _skeleton(slug, title, eyebrow, _grade_label(grade), tier, chuong, subject=subject)
    skeleton["luat_30_11"] = True   # docs/luat-dung-phieu.md — mọi phiếu mới (Thầy 01/12/2026)
    skeleton["don_trang"] = True    # đẩy dịch trang, không bỏ trống > 5,2cm (Thầy 02/12/2026)
    # Thuyết minh cạnh bên theo luật 16/11/2026 ⇒ phiếu mang cờ + khuôn của dòng phiếu
    # (spec_gate soi lệch; quên cờ thì dan_dat_gate không chặn điền khuyết trong bài tập).
    tm_path = folder / "thuyet-minh.json"
    if tm_path.exists():
        try:
            from src.schema.thuyetminh_spec import ThuyetMinhSpec
            from src.validators.spec_gate import _match_phieu
            tm = ThuyetMinhSpec.model_validate(json.loads(tm_path.read_text(encoding="utf-8")))
            if tm.luat_16_11:
                skeleton["luat_16_11"] = True
            if not tm.luat_30_11:
                print("  ⚠ thuyet-minh.json chưa bật `luat_30_11` — luật 01/12/2026 áp cho MỌI phiếu: "
                      "bật cờ ở thuyết minh (spec_gate sẽ báo lệch) và soạn lại dòng mỗi dòng một mức.")
            ph = _match_phieu(tm, LessonPackage.model_validate(skeleton))
            if ph is not None and ph.khuon:
                skeleton["khuon"] = ph.khuon
        except Exception:                   # noqa: BLE001 — TM hỏng thì khung vẫn sinh
            pass
    out_path.write_text(
        json.dumps(skeleton, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    srcs = [p.name for p in folder.glob("*.pdf")]
    print(f"✓ Khung bài → {out_path}")
    if srcs:
        print(f"  Nguồn trong folder: {', '.join(srcs)}")
    print("  Đổ đề vào các block TODO, rồi: "
          f"validate → approve → build {out_path}")
    return 0


def _summary_skeleton(slug: str, title: str, eyebrow: str, grade: str, lessons: list[str]) -> dict:
    """Khung ChapterSummary: sơ đồ tư duy TO gom cả chương, đầy nút TODO để điền."""
    return {
        "slug": slug,
        "title": title,
        "eyebrow": eyebrow,
        "grade_label": grade,
        "intro": "TODO: 1–2 câu chốt mạch kiến thức cả chương (cho HS hệ thống lại).",
        "lessons": lessons,
        "mindmap": {
            "type": "mindmap",
            "size": "large",
            "caption": "Sơ đồ tư duy TỔNG KẾT CHƯƠNG — em điền các ô trống để nối các phiếu lại",
            "root": "TODO: tên chương",
            "branches": [
                {"label": "TODO: nhánh từ Phiếu 1 [[blank:2.5cm]]",
                 "children": [{"label": "TODO: ý chính"}, {"label": "[[blank:2cm]]"}]},
                {"label": "TODO: nhánh từ Phiếu 2 [[blank:2.5cm]]",
                 "children": [{"label": "TODO: ý chính"}, {"label": "[[blank:2cm]]"}]},
                {"label": "TODO: cầu nối / đích thi vào 10 [[blank:2.5cm]]"},
            ],
        },
        "solution": "TODO: ĐÁP ÁN đầy đủ mọi ô trống của sơ đồ (mỗi ý một dòng [[br]]).",
    }


def cmd_new_summary(args: argparse.Namespace) -> int:
    """Sinh khung phiếu TỔNG KẾT CHƯƠNG. Một chương = NHIỀU tuần (mỗi tuần 1 bài,
    xem cột 'Nội dung đưa cho HS' của tiến độ); truyền TẤT CẢ folder tuần của chương
    để gom phiếu thành viên. File tổng kết đặt ở cấp môn (cha chung) khi >1 tuần."""
    folders = [Path(f) for f in args.folders]
    for folder in folders:
        if not folder.exists() or not folder.is_dir():
            print(f"✗ Không thấy folder: {folder}", file=sys.stderr)
            return 1

    # Nhiều tuần → đặt ở thư mục cha chung (cấp môn); một tuần → chính folder đó.
    base = folders[0] if len(folders) == 1 else folders[0].parent
    if args.slug:
        slug = args.slug
    elif len(folders) == 1:
        slug = f"tong-ket-{_topic_slug(folders[0].name) or folders[0].name}"
    else:
        slug = "tong-ket-chuong"
    out_path = base / f"{slug}.json"
    if out_path.exists() and not args.force:
        print(f"✗ Đã tồn tại {out_path} — dùng --force để ghi đè.", file=sys.stderr)
        return 1

    grade = subject = ""
    try:
        rel = base.resolve().relative_to(SEEDS_DIR.resolve())
        grade = rel.parts[0] if rel.parts else ""
        subject = rel.parts[1] if len(rel.parts) >= 2 else ""
    except ValueError:
        pass
    eyebrow = SUBJECT_LABELS.get(subject, "")
    title = args.title or slug.replace("tong-ket-", "").replace("-", " ").strip().capitalize() or slug

    # Gom phiếu thành viên qua TẤT CẢ folder tuần (bỏ file tổng kết).
    members = []
    for folder in folders:
        for j in sorted(folder.glob("*.json")):
            if _is_summary_json(j) or j.resolve() == out_path.resolve():
                continue
            try:
                members.append(json.loads(j.read_text(encoding="utf-8")).get("slug", j.stem))
            except Exception:
                members.append(j.stem)

    skeleton = _summary_skeleton(slug, title, eyebrow, _grade_label(grade), members)
    out_path.write_text(json.dumps(skeleton, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"✓ Khung phiếu tổng kết → {out_path}")
    print(f"  {len(folders)} tuần → phiếu thành viên: {', '.join(members) if members else '(chưa có)'}")
    if not args.slug and len(folders) > 1:
        print("  ⚠ Nên đặt --slug --title cho chương (vd --slug tong-ket-bdt-bpt).")
    print(f"  Điền sơ đồ rồi: build-summary {out_path}")
    return 0


def _thuyetminh_skeleton(slug, title, grade, subject, tier, tuan, chuong="") -> dict:
    """Khung spec: mỗi band 1 dòng TODO, onclass/btvn = SỐ CÂU MỤC TIÊU (tier_spec).
    Build ngay là ra PDF khung đúng quỹ giờ để Thầy thấy hợp đồng, rồi tách dạng.

    `chuong` cần cho tầng B: tỉ lệ NB-TH-VD chọn theo chương (ban_do_vd_vdc.json)."""
    tc = target_counts(load_tier_spec(), grade, subject, tier, chuong)  # {} nếu chưa có tỉ lệ
    bands = [b for b in ("NB", "TH", "VD", "VDC") if any(tc.get(seg, {}).get(b) for seg in tc)]
    # docs/luat-dung-phieu.md — áp cho MỌI phiếu: mọi lớp, mọi tầng, đại số lẫn hình (Thầy 01/12/2026:
    # "Tất cả các phiếu luôn"). Đề thi/kiểm tra không qua khung này.
    luat_moi = True
    rows = [{
        "dang": f"TODO ({b}) — mô tả dạng + nguồn (Bài … / BTVN …)",
        "band": b, "lythuyet": 0, "vidu": 0,
        "onclass": tc.get("onclass", {}).get(b, 0),
        "btvn": tc.get("btvn", {}).get(b, 0),
        "source_refs": [],
        # §4b (7 loại câu) chỉ còn dùng cho spec KHÔNG theo luật 30/11.
        **({} if luat_moi else {"loai": "TODO §4b"}),
        "decompose": ("vdc" if b == "VDC" else "vd" if b == "VD" else "none"),
    } for b in bands]
    return {
        "slug": slug, "title": title, "grade": grade, "subject": subject, "tier": tier, "tuan": tuan,
        # CHƯƠNG — tầng B chọn tỉ lệ NB-TH-VD theo chương (config/ban_do_vd_vdc.json).
        "chuong": chuong,
        "luat_30_11": luat_moi,
        # Hai khối này TRƯỚC 19/08/2026 không có trong khung ⇒ phiên làm việc mới không
        # biết mà điền, 70/75 spec trong kho thiếu chúng. Nay khung sinh sẵn + cổng CHẶN.
        "thoiluong": ["TODO: Buổi 1 (Bài …): 1 ca $=$ 90 phút (SGK n tiết)",
                      "TODO: \\textbf{Tổng N ca $=$ … phút $\\approx$ … tiết} (SGK chương …: … tiết)"],
        "kien_thuc_nen": ["TODO: kiến thức LỚP DƯỚI dùng lại (vd Định lí Pythagore — Lớp 8). "
                          "Chạy `make check-tm` để cổng tự dò xem spec đang dùng chùa nền nào."],
        "lythuyet": ["TODO: lý thuyết trọng tâm."],
        "vidu": ["TODO: ví dụ GV làm mẫu."],
        "dang_vd": ["TODO: dạng VẬN DỤNG trong đề (bám GKI)."],
        "loisai": ["TODO: lỗi sai thường gặp."],
        "kienthuc_nb": ["TODO: kiến thức NHẬN BIẾT cần nhớ."],
        "phieu": [{"code": "A", "title": "TODO tên phiếu", "rows": rows}],
    }


def _tieu_de_output(out_dir: Path) -> str | None:
    """Tiêu đề phiếu (để đặt tên folder Ca trên Drive) — đọc ngược từ JSON seed cùng tên slug."""
    for j in SEEDS_DIR.rglob(f"{out_dir.name}.json"):
        try:
            return json.loads(j.read_text(encoding="utf-8")).get("title")
        except Exception:                     # noqa: BLE001 — không đọc được thì để renderer tự suy tên
            return None
    return None


def cmd_sync_drive(args: argparse.Namespace) -> int:
    """Chép PDF từ outputs/ sang Google Drive, tạo thư mục còn thiếu."""
    from src.exporters.drive_sync import drive_root, sync_dir

    out_root = settings.OUTPUTS_DIR
    if not out_root.exists():
        print(f"✗ chưa có {out_root} — build trước đã."); return 1

    if args.target:
        tgt = Path(args.target)
        # `_out_root` nhận đường dẫn FILE và soi thư mục cha ⇒ folder thì mượn một tên file giả.
        base = _out_root(str(tgt if tgt.is_file() else tgt / "x.json"))
        cands = [d for d in sorted(base.rglob("*")) if d.is_dir() and any(d.glob("*.pdf"))]
        if tgt.is_file():
            slug = json.loads(tgt.read_text(encoding="utf-8")).get("slug", tgt.stem)
            cands = [d for d in cands if d.name == slug] or cands
    else:
        cands = [d for d in sorted(out_root.rglob("*")) if d.is_dir() and any(d.glob("*.pdf"))]

    if not cands:
        print("✗ không tìm thấy thư mục output nào có PDF — build trước đã."); return 1

    # Không được đẩy bản LỖI THỜI lên Drive: thuyết minh chương V từng nằm trên Drive
    # 6 ngày ở bản build cũ hơn renderer, Thầy mở ra thấy bố cục khác hẳn chương IV.
    from src.validators.staleness_gate import check_stale, tom_tat as _tom_tat_stale
    stale = check_stale(cands)
    if stale and not args.force:
        print(f"✗ TỪ CHỐI đẩy Drive — {_tom_tat_stale(stale)}:")
        for s in stale[:10]:
            print(f"    {s}")
        if len(stale) > 10:
            print(f"    … và {len(stale) - 10} PDF nữa (xem `make audit`)")
        print("  Build lại rồi đẩy; thật sự cần đẩy bản cũ thì thêm FORCE=1.")
        return 1
    if stale:
        print(f"⚠ FORCE: vẫn đẩy dù {_tom_tat_stale(stale)}")

    root = drive_root()
    if not args.dry_run and not root.exists():
        print(f"✗ không thấy Google Drive ở {root}\n"
              f"  (đặt biến môi trường MATHTECH_DRIVE_ROOT nếu Drive nằm chỗ khác)"); return 1

    n_dir = n_file = 0
    for d in cands:
        dest, files = sync_dir(d, out_root, _tieu_de_output(d), dry_run=args.dry_run)
        if dest is None:
            print(f"  – bỏ qua {d.relative_to(out_root)} (không suy được lớp/tầng/chương)")
            continue
        n_dir += 1
        n_file += len(files)
        try:
            hien = dest.relative_to(root)
        except ValueError:
            hien = dest
        print(f"  {'→ (thử)' if args.dry_run else '✓'} {hien}  [{', '.join(files)}]")

    verb = "sẽ chép" if args.dry_run else "đã chép"
    print(f"\n{verb} {n_file} PDF vào {n_dir} thư mục trên Drive: {root}")
    return 0


def cmd_new_thuyetminh(args: argparse.Namespace) -> int:
    """Sinh khung PHIẾU THUYẾT MINH (spec) — số câu mục tiêu auto từ tier_spec."""
    folder = Path(args.folder)
    if not folder.exists() or not folder.is_dir():
        print(f"✗ Không thấy folder: {folder}", file=sys.stderr)
        return 1
    grade = subject = ""
    try:
        rel = folder.resolve().relative_to(SEEDS_DIR.resolve())
        grade = rel.parts[0] if rel.parts else ""
        subject = rel.parts[1] if len(rel.parts) >= 2 else ""
    except ValueError:
        pass
    tier = (getattr(args, "tier", "") or _class_tier(folder.name)).upper()
    if not tier:
        print("✗ Cần --tier A/B/C/X (hoặc folder tiền tố [X]).", file=sys.stderr)
        return 1
    tuan = "-".join(str(n) for n in _week_nums(folder.name))
    # CHƯƠNG: tầng B chọn tỉ lệ theo chương ⇒ lấy từ đường dẫn seeds (…/chuong-04-…),
    # cho phép --chuong đè khi cây thư mục không đặt theo chương.
    chuong = getattr(args, "chuong", "") or next(
        (part for part in folder.resolve().parts if part.startswith("chuong-")), "")
    topic = _topic_slug(folder.name)
    slug = args.slug or f"thuyet-minh-{topic or folder.name}"
    title = args.title or topic.replace("-", " ").strip().capitalize() or slug
    out_path = folder / "thuyet-minh.json"
    if out_path.exists() and not args.force:
        print(f"✗ Đã tồn tại {out_path} — dùng --force để ghi đè.", file=sys.stderr)
        return 1
    try:
        skel = _thuyetminh_skeleton(slug, title, grade, subject, tier, tuan, chuong)
    except KeyError:
        print(f"✗ tier_spec.json chưa có rate card cho {grade}/{subject}/tầng {tier}.", file=sys.stderr)
        return 1

    out_path.write_text(json.dumps(skel, ensure_ascii=False, indent=2), encoding="utf-8")
    tc = target_counts(load_tier_spec(), grade, subject, tier, chuong)
    print(f"✓ Khung thuyết minh → {out_path}")
    if tc:
        print("  Mục tiêu số câu (tầng " + tier + "): " + " | ".join(
            f"{seg}: " + " ".join(f"{b}{n}" for b, n in bands.items()) for seg, bands in tc.items()))
    else:
        print(f"  ⚠ Tầng {tier} chưa chốt tỉ lệ (tầng B: chương '{chuong or '?'}' chưa có "
              f"trong config/ban_do_vd_vdc.json hoặc còn để 'bien') → khung rỗng (điền tay).")
    print(f"  Điền dạng/nguồn rồi: build-thuyetminh {out_path}")
    return 0


# ── Main ───────────────────────────────────────────────────────────────────────

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="mathtech",
        description="MathTech Engine — Hệ thống soạn phiếu học tập tự động"
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    # Soạn bài (human-in-the-loop)
    ap = sub.add_parser("approve", help="Đánh dấu APPROVE để mở khoá compile")
    ap.add_argument("slug", help="Mã bài học cần duyệt")
    ap.set_defaults(func=cmd_approve)

    st = sub.add_parser("status", help="Xem trạng thái tất cả bài trong run_state.json")
    st.set_defaults(func=cmd_status)

    # S3 commands
    b = sub.add_parser("build-handout", help="Render + compile phiếu HS từ file lesson JSON")
    b.add_argument("lesson", help="Đường dẫn file lesson .json")
    b.add_argument("--force", action="store_true", help="Build nháp dù validate còn vi phạm")
    b.set_defaults(func=cmd_build_handout)

    g = sub.add_parser("build-guide", help="Render + compile Sổ tay GV (có đáp án + mẹo)")
    g.add_argument("lesson", help="Đường dẫn file lesson .json")
    g.add_argument("--force", action="store_true", help="Build nháp dù validate còn vi phạm")
    g.set_defaults(func=cmd_build_guide)

    s = sub.add_parser("build-slide", help="Render + compile Slide TV (Beamer 16:9)")
    s.add_argument("lesson", help="Đường dẫn file lesson .json")
    s.add_argument("--force", action="store_true", help="Build nháp dù validate còn vi phạm")
    s.set_defaults(func=cmd_build_slide)

    a = sub.add_parser("build", help="Sinh cả 3 bản SONG SONG (handout, guide, slide) — validate sạch trước")
    a.add_argument("lesson", help="Đường dẫn file lesson .json")
    a.add_argument("--force", action="store_true", help="Build nháp dù validate còn vi phạm")
    a.add_argument("--only", choices=["handout", "guide", "slide", "btvn"], help="Chỉ dựng 1 bản (xem nhanh khi nháp)")
    a.add_argument("--fast", action="store_true", help="Bỏ SymPy answer_gate khi build nháp (nhớ build full trước approve)")
    a.add_argument("--docx", dest="docx", action="store_true", default=None, help="Ra thêm bản Word (.docx) cạnh phiếu HS")
    a.add_argument("--no-docx", dest="docx", action="store_false", help="Không ra bản Word")
    a.add_argument("--skip-validate", action="store_true", help="Bỏ qua validate trước build (dùng khi caller đã validate trước)")
    a.set_defaults(func=cmd_build_all)

    bw = sub.add_parser("build-docx", help="CHỈ ra bản Word (.docx) của phiếu HS (header/footer/watermark như PDF)")
    bw.add_argument("lesson", help="Đường dẫn file lesson .json")
    bw.add_argument("--force", action="store_true", help="Ghi file dù cổng docx còn lỗi + build lại dù không đổi")
    bw.set_defaults(func=cmd_build_docx)

    bf = sub.add_parser("build-folder", help="Build MỌI phiếu trong 1 folder tuần (validate từng file trước)")
    bf.add_argument("folder", help="Folder tuần dưới inputs/seeds/<lop>/<mon>/")
    bf.add_argument("--force", action="store_true", help="Build nháp dù validate còn vi phạm")
    bf.add_argument("--docx", dest="docx", action="store_true", default=None, help="Ra thêm bản Word (.docx)")
    bf.add_argument("--no-docx", dest="docx", action="store_false", help="Không ra bản Word")
    bf.set_defaults(func=cmd_build_folder)

    bs = sub.add_parser("build-summary", help="Render phiếu TỔNG KẾT CHƯƠNG 1 trang (bản HS + GV)")
    bs.add_argument("summary", help="Đường dẫn file ChapterSummary .json")
    bs.set_defaults(func=cmd_build_summary)

    tm = sub.add_parser("build-thuyetminh", help="Render PHIẾU THUYẾT MINH (spec) ra PDF A4 ngang")
    tm.add_argument("spec", help="Đường dẫn file ThuyetMinhSpec .json")
    tm.add_argument("--force", action="store_true", help="Bỏ qua lỗi giờ vô lý + build lại dù .tex không đổi")
    tm.add_argument("--docx", dest="docx", action="store_true", default=None, help="Ra thêm bản Word (.docx)")
    tm.add_argument("--no-docx", dest="docx", action="store_false", help="Không ra bản Word")
    tm.set_defaults(func=cmd_build_thuyetminh)

    vtm = sub.add_parser("validate-thuyetminh", help="Soi GIỜ VÔ LÝ trong spec trước khi chốt số câu")
    vtm.add_argument("spec", help="Đường dẫn file ThuyetMinhSpec .json")
    vtm.set_defaults(func=cmd_validate_thuyetminh)

    bd = sub.add_parser("build-de", help="Render THUYẾT MINH ĐỀ KIỂM TRA (ma trận đề) ra PDF A4 ngang")
    bd.add_argument("spec", help="Đường dẫn file DeSpec .json")
    bd.add_argument("--force", action="store_true", help="Bỏ qua lỗi de_gate + build lại dù .tex không đổi")
    bd.set_defaults(func=cmd_build_de)

    vd = sub.add_parser("validate-de", help="Soi ĐIỂM/GIỜ VÔ LÝ trong thuyết minh đề")
    vd.add_argument("spec", help="Đường dẫn file DeSpec .json")
    vd.set_defaults(func=cmd_validate_de)

    # S2 command
    v = sub.add_parser("validate", help="Chạy trọng tài S2: sanitizer + schema + difficulty_gate")
    v.add_argument("lesson", help="Đường dẫn file lesson .json")
    v.add_argument("--fast", action="store_true", help="Bỏ SymPy answer_gate (soi nhanh khi nháp)")
    v.set_defaults(func=cmd_validate)

    va = sub.add_parser("validate-all", help="Chạy trọng tài S2 trên TẤT CẢ lesson JSON (gác cổng cả kho)")
    va.add_argument("--grade", help="Lọc theo lớp (vd lop-9)")
    va.add_argument("--subject", help="Lọc theo môn (vd dai-so, hinh-hoc)")
    va.set_defaults(func=cmd_validate_all)

    rb = sub.add_parser("rebuild", help="Build LẠI mọi bài đã có output (lan thay đổi design_tokens/template)")
    rb.add_argument("--grade", help="Lọc theo lớp (vd lop-9)")
    rb.add_argument("--subject", help="Lọc theo môn (vd dai-so, hinh-hoc)")
    rb.add_argument("--all", action="store_true", help="Build cả bài CHƯA từng build (không chỉ bài đã có PDF)")
    rb.set_defaults(func=cmd_rebuild)

    # Curriculum / kế hoạch cả năm
    cs = sub.add_parser("curriculum-sync", help="Sinh/cập nhật config/curriculum.json từ cây tuần")
    cs.set_defaults(func=cmd_curriculum_sync)

    pr = sub.add_parser("progress", help="Báo trạng thái từng tuần: PDF nguồn / JSON / build")
    pr.add_argument("--grade", help="Lọc theo lớp (vd lop-9, lop-8)")
    pr.add_argument("--subject", help="Lọc theo môn (vd dai-so, hinh-hoc)")
    pr.add_argument("--todo", action="store_true", help="Chỉ hiện tuần CHƯA build xong")
    pr.set_defaults(func=cmd_progress)

    nl = sub.add_parser("new-lesson", help="Sinh khung lesson JSON 5 chặng/4 tầng vào folder tuần")
    nl.add_argument("folder", help="Folder tuần dưới inputs/seeds/<lop>/<mon>/")
    nl.add_argument("--slug", help="Mã bài (mặc định = chủ đề trong tên folder)")
    nl.add_argument("--title", help="Tiêu đề bài (mặc định suy từ chủ đề)")
    nl.add_argument("--tier", choices=["A", "B", "C", "X"], help="Tầng lớp (mặc định suy từ tiền tố [X] của folder)")
    nl.add_argument("--chuong", default="", help="Slug chương trong config/ban_do_vd_vdc.json "
                                                "(mặc định lấy từ đường dẫn …/chuong-NN-…); TẦNG B bắt buộc")
    nl.add_argument("--force", action="store_true", help="Ghi đè nếu file đã tồn tại")
    nl.set_defaults(func=cmd_new_lesson)

    ns = sub.add_parser("new-summary", help="Sinh khung phiếu TỔNG KẾT CHƯƠNG (truyền các folder tuần của chương)")
    ns.add_argument("folders", nargs="+", help="Các folder tuần của chương dưới inputs/seeds/<lop>/<mon>/")
    ns.add_argument("--slug", help="Mã phiếu tổng kết (nên đặt cho chương nhiều tuần)")
    ns.add_argument("--title", help="Tiêu đề chương")
    ns.add_argument("--force", action="store_true", help="Ghi đè nếu đã tồn tại")
    ns.set_defaults(func=cmd_new_summary)

    ntm = sub.add_parser("new-thuyetminh", help="Sinh khung PHIẾU THUYẾT MINH (spec) — số câu mục tiêu auto từ tier_spec")
    ntm.add_argument("folder", help="Folder tuần dưới inputs/seeds/<lop>/<mon>/")
    ntm.add_argument("--tier", choices=["A", "B", "C", "X"], help="Tầng lớp (mặc định suy từ tiền tố [X] của folder)")
    ntm.add_argument("--slug", help="Mã spec (mặc định thuyet-minh-<chủ đề>)")
    ntm.add_argument("--title", help="Tiêu đề bài")
    ntm.add_argument("--chuong", default="", help="Slug chương trong config/ban_do_vd_vdc.json "
                                                 "(mặc định lấy từ đường dẫn …/chuong-NN-…); "
                                                 "TẦNG B bắt buộc có để chọn đúng tỉ lệ")
    ntm.add_argument("--force", action="store_true", help="Ghi đè nếu đã tồn tại")
    ntm.set_defaults(func=cmd_new_thuyetminh)

    au = sub.add_parser("audit", help="Soi CẢ KHO: PDF lỗi thời + ví dụ sai khuôn + spec trượt cổng")
    au.add_argument("--grade", default="", help="Lọc theo lớp (vd lop-9)")
    au.add_argument("--subject", default="", help="Lọc theo môn (vd hinh-hoc)")
    au.set_defaults(func=cmd_audit)

    sd = sub.add_parser("sync-drive", help="Chép PDF đã build sang Google Drive đúng cây lop/tầng/chương")
    sd.add_argument("target", nargs="?", help="File JSON phiếu/spec, hoặc folder seed; bỏ trống = MỌI thứ đã build")
    sd.add_argument("--dry-run", action="store_true", help="Chỉ in chỗ sẽ chép, không đụng Drive")
    sd.add_argument("--force", action="store_true",
                    help="Đẩy cả khi PDF cũ hơn seed/template (mặc định: từ chối)")
    sd.set_defaults(func=cmd_sync_drive)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
