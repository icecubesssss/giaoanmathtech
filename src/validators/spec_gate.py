"""spec_gate — so số câu phiếu (JSON) với HỢP ĐỒNG thuyet-minh.json cạnh bên.

CẢNH BÁO (chưa chặn cứng — sẽ nâng cấp khi Thầy duyệt) khi số câu luyện tập lệch
> `spec_count_tol` mỗi band so với spec đã chốt. OPT-IN: chỉ chạy khi folder phiếu
có `thuyet-minh.json`. Khớp phiếu↔spec theo mã (slug `phieu-a-…` ↔ code A).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from src.schema.lesson_package import LessonPackage
from src.schema.thuyetminh_spec import ThuyetMinhSpec, phieu_band_counts
from src.schema.tier_spec import load_tier_spec, subject_block
from src.validators.duration_gate import _TAG_RE, band_counts, _count_items, _grade_subject

_SEGS = ("onclass", "btvn")
_BANDS = ("NB", "TH", "VD", "VDC")


def _match_phieu(spec: ThuyetMinhSpec, lesson: LessonPackage):
    """Phiếu trong spec ứng với lesson: theo tiền tố slug phieu-1/2 hoặc phieu-a/b…,
    hoặc tren-lop (phiếu 1/A), btvn (phiếu 2/B); nếu spec chỉ 1 phiếu thì khớp luôn."""
    slug = lesson.slug or ""
    # 1. phieu-(\d+)
    m_num = re.match(r"phieu-(\d+)-", slug)
    if m_num:
        idx = int(m_num.group(1)) - 1
        if 0 <= idx < len(spec.phieu):
            return spec.phieu[idx]
        # 19/11/2026: phiếu đánh số mà TM không có (vd phiếu 2 ôn tập chương, TM chỉ 1 phiếu) — KHÔNG
        # rơi xuống nhánh "spec chỉ 1 phiếu thì khớp luôn" (so nhầm với phiếu 1, ra hàng chục cảnh báo giả).
        return None

    # 2. phieu-([a-z])
    m = re.match(r"phieu-([a-z])-", slug)
    if m:
        code = m.group(1).upper()
        for p in spec.phieu:
            if p.code.upper() == code:
                return p

    # 3. tren-lop / btvn
    if "tren-lop" in slug or "tren_lop" in slug:
        for p in spec.phieu:
            if p.code.upper() in ("A", "1"):
                return p
        if len(spec.phieu) >= 1:
            return spec.phieu[0]
    if "btvn" in slug:
        for p in spec.phieu:
            if p.code.upper() in ("B", "2"):
                return p
        if len(spec.phieu) >= 2:
            return spec.phieu[1]

    return spec.phieu[0] if len(spec.phieu) == 1 else None


def check_spec_conformance(lesson: LessonPackage, lesson_path: str | Path) -> list[str]:
    """[] nếu không có spec cạnh bên (opt-in) hoặc khớp; ngược lại list cảnh báo."""
    spec_path = Path(lesson_path).parent / "thuyet-minh.json"
    if not spec_path.exists():
        return []
    try:
        spec = ThuyetMinhSpec.model_validate(json.loads(spec_path.read_text(encoding="utf-8")))
    except Exception:                       # noqa: BLE001 — spec hỏng thì báo nhẹ, không chặn
        return ["spec_gate: thuyet-minh.json cạnh bên không đọc được — bỏ qua so khớp."]

    phieu = _match_phieu(spec, lesson)
    m_num = re.match(r"phieu-(\d+)-", lesson.slug or "")
    if phieu is None and m_num and int(m_num.group(1)) > len(spec.phieu):
        return [f"spec_gate: phiếu {m_num.group(1)} không có trong thuyết minh chương ({len(spec.phieu)} phiếu) "
                "— bỏ so hợp đồng số câu."]
    if phieu is None:
        return [f"spec_gate: không khớp phiếu '{lesson.slug}' với spec ({len(spec.phieu)} phiếu) "
                "— đặt slug phieu-a-/b-… để so số câu."]

    try:
        block = subject_block(load_tier_spec(), *_grade_subject(lesson))
        tol = int(block.get("spec_count_tol", 1))
    except KeyError:
        tol = 1

    spec_counts = phieu_band_counts(phieu)   # {vidu|onclass|btvn: {band: n}}
    got_counts = band_counts(lesson)         # {onclass|btvn: {band: n}}
    warns: list[str] = check_co_luat(lesson, spec, phieu)
    for seg in _SEGS:
        for band in _BANDS:
            want = spec_counts.get(seg, {}).get(band, 0)
            got = got_counts.get(seg, {}).get(band, 0)
            if abs(got - want) > tol:
                warns.append(
                    f"spec_gate: phiếu {phieu.code} · {seg} · {band} = {got} câu, "
                    f"spec chốt {want} (lệch > ±{tol}).")
    return warns + check_dang_mapping(lesson, phieu, tol)


def check_co_luat(lesson: LessonPackage, spec: ThuyetMinhSpec, phieu) -> list[str]:
    """Cờ luật của phiếu phải khớp thuyết minh cạnh bên.

    • `luat_16_11` (Thầy 16/11/2026): TM bật mà phiếu quên ⇒ `dan_dat_gate` không chặn điền
      khuyết trong bài tập, phiếu lọt khung cũ; phiếu bật mà TM tắt ⇒ TM còn bị soi mốc cũ.
    • `khuon` (vd "khong_vd", "chung_minh"): lệch thì `duration_gate` và `thuyetminh_gate`
      soi hai tỉ lệ khác nhau cho cùng một buổi."""
    out: list[str] = []
    tm, ph = bool(getattr(spec, "luat_16_11", False)), bool(getattr(lesson, "luat_16_11", False))
    if tm != ph:
        out.append(f"spec_gate: phiếu {phieu.code} — `luat_16_11` lệch thuyết minh (TM {tm}, phiếu {ph}). "
                   f"Chương theo luật hình thức câu 16/11/2026 thì bật ở CẢ HAI.")
    if bool(getattr(spec, "luat_30_11", False)) != bool(getattr(lesson, "luat_30_11", False)):
        out.append(f"spec_gate: phiếu {phieu.code} — `luat_30_11` lệch thuyết minh. "
                   f"Bật ở CẢ HAI.")
    k_tm, k_ph = getattr(phieu, "khuon", "") or "", getattr(lesson, "khuon", "") or ""
    if k_tm != k_ph:
        out.append(f"spec_gate: phiếu {phieu.code} — `khuon` lệch thuyết minh (TM '{k_tm}', phiếu '{k_ph}'): "
                   f"hai cổng sẽ soi hai tỉ lệ khác nhau.")
    return out


def _so_cau(p) -> int:
    """Số CÂU của một bài, dùng ĐÚNG luật của `duration_gate.band_counts`: bài có gắn
    thẻ mức ([NB]/[TH]/…) thì đếm số thẻ, không thì đếm ý a), b)…

    Không dùng chung luật thì hai cổng đếm lệch nhau (phiếu A: 18 câu theo thẻ nhưng
    20 câu theo ý) và Thầy nhận hai con số mâu thuẫn trong cùng một lần validate."""
    text = " ".join([p.statement or ""] + [h or "" for h in (p.hints or [])])
    tags = _TAG_RE.findall(text)
    return len(tags) if tags else _count_items(text)


def _ma_dang(p) -> list[str]:
    """Các mã dạng một bài khai. Bài đề thi nhiều ý khác mức (ý a TH, ý b VD) khai
    'TH2+VD1' (04/11/2026) — mỗi thẻ [TH]/[VD] đếm về mã CÙNG BAND."""
    return [m.strip() for m in re.split(r"[+,]", p.dang_id or "") if m.strip()]


def _dem_theo_ma(p, hop_dong: dict[str, object] | None = None, seg: str = "") -> dict[str, int]:
    """{mã dạng: số câu} của một bài — chia thẻ mức theo band của từng mã.

    Nếu bài gộp nhiều mã CÙNG MỨC (vd `NB3+NB4`, `TH1+TH2+TH3+TH4` khi gộp bài
    cùng lệnh) và có `hop_dong` + `seg`, phân bổ số thẻ cùng mức lần lượt theo
    định mức của từng mã trong hợp đồng (phần dư dồn về mã cuối cùng mức) để
    vẫn phát hiện thiếu/thừa ý mà không báo lệch giả.
    """
    ma = _ma_dang(p)
    if len(ma) <= 1:
        return {ma[0]: _so_cau(p)} if ma else {}
    text = " ".join([p.statement or ""] + [h or "" for h in (p.hints or [])])
    tags = _TAG_RE.findall(text)
    out = {m: 0 for m in ma}
    if not tags:
        total = _so_cau(p)
        if hop_dong is None or not seg:
            out[ma[0]] = total
            return out
        rem = total
        for idx, m in enumerate(ma):
            if idx == len(ma) - 1:
                out[m] += rem
            else:
                cap = getattr(hop_dong.get(m), seg, 0) if m in hop_dong else 1
                take = min(rem, max(0, int(cap)))
                out[m] += take
                rem -= take
        return out
    # Đếm số thẻ theo từng band trước
    by_band: dict[str, int] = {}
    for t in tags:
        by_band[t] = by_band.get(t, 0) + 1
    for t, total in by_band.items():
        cung_band = [m for m in ma if re.match(rf"{t}\d", m)]
        if not cung_band:
            out[ma[0]] += total
        elif len(cung_band) == 1 or hop_dong is None or not seg:
            out[cung_band[0]] += total
        else:
            rem = total
            for idx, m in enumerate(cung_band):
                if idx == len(cung_band) - 1:
                    out[m] += rem
                    rem = 0
                else:
                    cap = getattr(hop_dong.get(m), seg, 0) if m in hop_dong else 1
                    take = min(rem, max(0, int(cap)))
                    out[m] += take
                    rem -= take
    return out


def _spec_dang_ids(phieu) -> dict[str, object]:
    """{'NB1','NB2','TH1'…} → dòng spec. Đánh số THEO THỨ TỰ TRONG NHÓM BAND, khớp
    đúng cách bảng thuyết minh in ra (renderer cũng đánh NB1, NB2… TH1…)."""
    out, dem = {}, {}
    for r in phieu.rows:
        dem[r.band] = dem.get(r.band, 0) + 1
        out[f"{r.band}{dem[r.band]}"] = r
    return out


def check_dang_mapping(lesson: LessonPackage, phieu, tol: int) -> list[str]:
    """Soi phiếu thật có TƯƠNG ỨNG THẬT RÕ với thuyết minh không (Thầy chốt 14/08/2026).

    Mỗi bài khai `dang_id` ('NB5'…) trỏ về một dòng của phiếu trong thuyet-minh.json.
    Bắt ba chuyện mà cổng đếm-theo-band cũ bỏ lọt hoàn toàn:
      • bài trỏ vào mã dạng KHÔNG CÓ trong thuyết minh (gõ nhầm / dạng đã bỏ);
      • dạng đã chốt trong thuyết minh mà phiếu KHÔNG CÓ bài nào;
      • số câu mỗi dạng lệch quá ±tol so với hợp đồng.
    """
    probs = [b for st in lesson.stages for b in st.blocks
             if getattr(b, "type", "") == "problem"]
    if not probs:
        return []
    hop_dong = _spec_dang_ids(phieu)

    chua_khai = [p.label for p in probs if not (p.dang_id or "").strip()]
    if chua_khai:
        return [f"spec_gate: phiếu {phieu.code} — {len(chua_khai)}/{len(probs)} bài CHƯA khai "
                f"`dang_id` (mã dạng trong thuyết minh): {', '.join(chua_khai[:8])}"
                + (" …" if len(chua_khai) > 8 else "")]

    warns: list[str] = []
    la = sorted({m for p in probs for m in _ma_dang(p)} - set(hop_dong))
    if la:
        warns.append(f"spec_gate: phiếu {phieu.code} — mã dạng KHÔNG CÓ trong thuyết minh: "
                     f"{', '.join(la)}. Mã hợp lệ: {', '.join(sorted(hop_dong))}.")

    for seg in _SEGS:
        # Đếm theo Ý (a, b, c…) chứ KHÔNG theo bài — đúng đơn vị "câu = ý" mà spec và
        # duration_gate/band_counts đang dùng. Đếm theo bài thì một bài 8 ý sẽ ra 1,
        # lệch hẳn với con số spec chốt.
        dem: dict[str, int] = {}
        for p in probs:
            if p.tier == seg:
                for ma, n in _dem_theo_ma(p, hop_dong, seg).items():
                    dem[ma] = dem.get(ma, 0) + n
        for ma, r in hop_dong.items():
            want, got = getattr(r, seg), dem.get(ma, 0)
            if want and got == 0:
                warns.append(f"spec_gate: phiếu {phieu.code} · {seg} — dạng {ma} "
                             f"'{r.dang[:44]}' chốt {want} câu nhưng phiếu KHÔNG có bài nào.")
            elif abs(got - want) > tol:
                warns.append(f"spec_gate: phiếu {phieu.code} · {seg} — dạng {ma} có {got} câu, "
                             f"spec chốt {want} (lệch > ±{tol}).")
    return warns
