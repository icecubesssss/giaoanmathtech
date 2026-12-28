"""Cổng DẪN DẮT phiếu — gom các góp ý Thầy nhắc đi nhắc lại khi duyệt phiếu 2 ch.V 9C
(03–04/11/2026) thành luật máy soi, để phiếu sau khỏi phải nhắc lại.

Thầy 04/11/2026: *"sao các câu sắp xếp lộn xộn và không nhất quán thế nhỉ? bài ở dưới lại
dùng hình ở trên là sao? … chọn được bài có hình tương tự không được hả??? … mấy cái lưu ý
góp ý ở trên cũng tạo thêm thành cổng đi nhé. Tôi muốn phiếu sẽ cần được dẫn dắt từ dễ đến khó."*

Phạm vi: CHẶN với phiếu theo khuôn thang dẫn dắt (có đoạn "Đích của buổi học" — mọi phiếu
chứng minh dựng từ 03/11/2026); phiếu cũ chỉ CẢNH BÁO (≈150 phiếu cũ vấp luật dễ → khó,
chưa được Thầy giao sửa lại). Xem `la_khuon_moi`.

CHẶN (trả về ở `check_dan_dat_chan`):
  1. `check_muon_hinh` — bài/ví dụ dùng HÌNH của bài khác ("dùng Hình 5 ở Bài 5",
     "tiếp tục với Hình…", "tự trình bày lại Bài 4"). Mỗi bài một hình riêng: muốn luyện lại
     thì bốc bài KHÁC có hình tương tự trong tab phân dạng.
  2. `check_de_den_kho` — trong một chặng luyện tập (và trong BTVN), mức độ không được TỤT
     (bài NB đứng sau bài TH/VD); trong một MẠCH (đoạn giữa hai tiêu đề), hình thức đi
     chọn (trắc nghiệm, Đúng/Sai) → điền khuyết → tự trình bày, không quay ngược.
  3. `check_khuon_bon_diem` — chứng minh "bốn/ba điểm cùng thuộc một đường tròn" theo khuôn
     DUY NHẤT △ABC vuông tại A ⇒ A, B, C cùng thuộc đường tròn đường kính BC (Thầy 03/11):
     cấm "Gọi … là trung điểm", "trung tuyến ứng với cạnh huyền", "nửa cạnh huyền", "cách
     đều" — trừ ví dụ nền có dòng "Ghi nhớ" và chặng lý thuyết.
  4. `check_khung_bai_giai` — câu điền khuyết của bài CHỨNG MINH phải là khung bài giải đi
     thi (Thầy 03/11: "HS điền khuyết thì cũng điền khuyết bài trình bày như đi thi", cả
     BTVN): có cụm "hoàn thành bài giải", có dòng "Vậy …" riêng, mỗi dòng tối đa một ⇒.
  5. `check_tieu_de_truoc_btvn` — tiêu đề (para heading) đứng ngay trước bài BTVN đầu tiên
     rơi lên trang sơ đồ tư duy khi BTVN in trang riêng.

  8. `check_khong_trung_de` — hai bài/ví dụ trong phiếu không được cùng một đề (Thầy 04/11).
  9. `check_hinh_nen_thu_tu` — hình nền không in điểm đề mới dựng ở bước sau (Thầy 04/11).

 11. `check_dien_khuyet_chi_vi_du` — (phiếu `luat_16_11`) bài tập không có ô điền, không
     khung "hoàn thành bài giải": điền khuyết CHỈ trong Ví dụ (Thầy 16/11/2026).
 12. `check_vd_chi_de` — (phiếu `luat_16_11`) bài VD chỉ có đề: không hints, không sơ đồ
     ngược, không lời gợi ý (Thầy 16/11/2026).

CẢNH BÁO (`check_dan_dat_canh_bao`):
 10. `check_mat_do_o_trong` — khung điền khuyết quá ít ô (Thầy 04/11).
  6. `check_dich_buoi` — phiếu chia "Mạch" phải có đoạn "Đích của buổi học" trỏ đúng bài
     đích (bài cuối Luyện tập 2).
"""
from __future__ import annotations

import re

from src.schema import LessonPackage

_HINH = re.compile(r"Hình\s+(\d+)")
_VI_DU = re.compile(r"\\textbf\{\s*Ví dụ\s*(\d+)\s*[.:]?\s*\}")
# "dùng Hình 5 ở Bài 5", "(tiếp tục với Hình 5 …)", "tự trình bày lại Bài 4", "hình của Bài 3"
_MUON = re.compile(
    r"(?:dùng|tiếp tục với|trên|xem|vẽ lại)\s+Hình\s+\d+\s+(?:ở|của)\s+(?:Bài|Ví dụ)"
    r"|tiếp tục với Hình"
    r"|(?:trình bày|làm|giải)\s+lại\s+(?:Bài|Ví dụ)\s*\d+"
    r"|hình (?:của|ở) (?:Bài|Ví dụ)\s*\d+"
    r"|\blàm tiếp\s+(?:(?:các\s+)?(?:Bài|Ví dụ|ý|câu|phần)\b|bài (?:trên|này)|hình)|\bý\s*[a-e]\s*(?:của|ở)\s*(?:Bài|Ví dụ)\s*\d+",   # đề cụt — phải ghi lại ĐỦ đề (Thầy 04/11)
    re.IGNORECASE)
_TIEU_DE = ("heading", "part")
_KG = re.compile(r"hoàn thành (?:bài|lời) giải")
_O_TRONG_RE = re.compile(r"\[\[(?:blank|mblank|fill)[:\]]|\\ldots|\\dots")
# 19/11/2026: "\ldots" giữa hai dấu phẩy / chấm phẩy là dấu lược của DÃY SỐ ("1, 2, 3, \ldots, 20"), không phải ô trống
_LUOC_DAY = re.compile(r"[,;]\s*\\l?dots\s*[,;]")


class _OTrong:
    @staticmethod
    def search(s):
        return _O_TRONG_RE.search(_LUOC_DAY.sub(",", s or ""))


_O_TRONG = _OTrong()
_CM = re.compile(r"Chứng minh|chứng minh")
_SUY = re.compile(r"\\Rightarrow")
_BON_DIEM = re.compile(r"(?:bốn|ba|4|3)\s+điểm[^.]*?cùng\s+(?:thuộc|nằm trên)", re.IGNORECASE)
_KHUON_CU = re.compile(
    r"Gọi\s*\$?[A-Z]\$?\s*là\s*trung điểm|trung tuyến ứng với cạnh huyền|nửa cạnh huyền"
    r"|cách đều (?:bốn|ba|các|4|3) (?:điểm|đỉnh)",
    re.IGNORECASE)


def _problems_and_examples(lesson: LessonPackage):
    """(chặng, chỉ số, block, nhãn) cho mọi bài + ví dụ của các chặng luyện tập/tổng kết."""
    for st in lesson.stages:
        for i, b in enumerate(st.blocks):
            typ = getattr(b, "type", "")
            if typ == "problem":
                yield st, i, b, (getattr(b, "label", "") or "?").rstrip(".")
            elif typ == "noted" and getattr(b, "variant", "") == "example":
                m = _VI_DU.search(getattr(b, "text", "") or "")
                yield st, i, b, (f"Ví dụ {m.group(1)}" if m else "Ví dụ")


def _de(b) -> str:
    """Phần ĐỀ của block (bài: statement; ví dụ: phần trước 'Lời giải')."""
    if getattr(b, "type", "") == "problem":
        return getattr(b, "statement", "") or ""
    return re.split(r"Lời\s*giải", getattr(b, "text", "") or "")[0]


# ── 1. Mượn hình bài khác ─────────────────────────────────────────────────────
def check_muon_hinh(lesson: LessonPackage) -> list[str]:
    chu: dict[str, str] = {}                 # số hình → nhãn block sở hữu
    for st in lesson.stages:
        for b in st.blocks:
            f = getattr(b, "figure", None)
            cap = (getattr(f, "caption", "") or "") if f is not None else ""
            m = _HINH.match(cap.strip())
            if m:
                nhan = (getattr(b, "label", "") or "").rstrip(".")
                if not nhan and getattr(b, "type", "") == "noted":
                    mv = _VI_DU.search(getattr(b, "text", "") or "")
                    nhan = f"Ví dụ {mv.group(1)}" if mv else "(khối lý thuyết)"
                chu[m.group(1)] = nhan or "(khối khác)"
    out: list[str] = []
    for st, _i, b, nhan in _problems_and_examples(lesson):
        if st.kind in ("review", "concept"):
            continue
        de = _de(b)
        m = _MUON.search(de)
        if m:
            out.append(f"dan_dat: {nhan} — '{m.group(0)}': bài dưới dựa vào hình/bài ở trên. "
                       f"Mỗi bài một hình riêng — bốc bài KHÁC có hình tương tự trong tab phân dạng "
                       f"(Thầy 04/11/2026).")
            continue
        f = getattr(b, "figure", None)
        cua_minh = None
        if f is not None:
            mm = _HINH.match((getattr(f, "caption", "") or "").strip())
            cua_minh = mm.group(1) if mm else None
        for so in dict.fromkeys(_HINH.findall(de)):
            if so != cua_minh and so in chu and chu[so] != nhan:
                out.append(f"dan_dat: {nhan} dùng Hình {so} của {chu[so]} — mỗi bài một hình riêng, "
                           f"không mượn hình bài khác (Thầy 04/11/2026).")
    return out


# ── 2. Dễ → khó ───────────────────────────────────────────────────────────────
def _hinh_thuc(b) -> int:
    """0 = chọn (trắc nghiệm, Đúng/Sai, nối cột) · 1 = điền khuyết · 2 = tự trình bày."""
    st = getattr(b, "statement", "") or ""
    if ("\\begin{mcq}" in st or getattr(b, "options", None) or getattr(b, "dung_sai", None)
            or getattr(b, "noi_cot_trai", None) or re.search(r"Đúng\s*(?:/|hay|hoặc)\s*Sai", st)):
        return 0
    if _O_TRONG.search(st):
        return 1
    return 2


_TEN_HT = {0: "trắc nghiệm/Đúng–Sai", 1: "điền khuyết", 2: "tự trình bày"}


def check_de_den_kho(lesson: LessonPackage) -> list[str]:
    out: list[str] = []
    for st in lesson.stages:
        if st.kind in ("review", "concept"):
            continue
        # Mỗi đoạn soi riêng: bài trên lớp của chặng, và BTVN (tier btvn) gom riêng.
        doan: dict[str, list] = {}
        mach_id = 0
        for b in st.blocks:
            typ = getattr(b, "type", "")
            if typ == "para" and getattr(b, "variant", "") in _TIEU_DE:
                mach_id += 1
                continue
            if typ != "problem":
                continue
            seg = "btvn" if getattr(b, "tier", "") == "btvn" else (
                "extend" if getattr(b, "tier", "") == "extend" else "lop")
            if seg == "extend":
                continue
            doan.setdefault(seg, []).append((mach_id, b))
        for seg, ds in doan.items():
            ten_doan = "BTVN" if seg == "btvn" else st.title
            max_lv, max_nhan = 0, ""
            for mach, b in ds:
                lv = getattr(b, "level", 0) or 0
                nhan = (getattr(b, "label", "") or "?").rstrip(".")
                if lv and lv < max_lv:
                    out.append(f"dan_dat: {ten_doan} — {nhan} (mức {lv}) đứng sau {max_nhan} "
                               f"(mức {max_lv}): phiếu phải dẫn dắt từ dễ đến khó, không tụt mức.")
                if lv >= max_lv:
                    max_lv, max_nhan = lv, nhan
            # Hình thức trong cùng mạch + cùng mức: chọn → điền → trình bày.
            truoc: dict[tuple[int, int], tuple[int, str]] = {}
            for mach, b in ds:
                lv = getattr(b, "level", 0) or 0
                ht = _hinh_thuc(b)
                nhan = (getattr(b, "label", "") or "?").rstrip(".")
                k = (mach, lv)
                if k in truoc and ht < truoc[k][0]:
                    out.append(f"dan_dat: {ten_doan} — {nhan} ({_TEN_HT[ht]}) đứng sau {truoc[k][1]} "
                               f"({_TEN_HT[truoc[k][0]]}) trong cùng mạch: đi chọn → điền khuyết → "
                               f"tự trình bày, không quay ngược.")
                if k not in truoc or ht >= truoc[k][0]:
                    truoc[k] = (ht, nhan)
    return out


# ── 3. Khuôn bốn điểm ─────────────────────────────────────────────────────────
def check_khuon_bon_diem(lesson: LessonPackage) -> list[str]:
    if getattr(lesson, "theme", "") == "de_thi":
        return []
    out: list[str] = []
    for st, _i, b, nhan in _problems_and_examples(lesson):
        if st.kind in ("review", "concept"):
            continue
        texts = [getattr(b, k, "") or "" for k in ("text", "statement", "answer", "solution")]
        toan = " ".join(texts)
        if not _BON_DIEM.search(toan) or "Ghi nhớ" in toan:
            continue
        m = _KHUON_CU.search(toan)
        if m:
            out.append(f"dan_dat: {nhan} chứng minh điểm cùng thuộc đường tròn bằng khuôn cũ ('{m.group(0)}'). "
                       f"Khuôn duy nhất (Thầy 03/11/2026): △ABC vuông tại A ⇒ A, B, C cùng thuộc "
                       f"đường tròn đường kính BC — không gọi trung điểm, không viết lại trung tuyến.")
    return out


# ── 4. Điền khuyết = khung bài giải đi thi ─────────────────────────────────────
def _la_phieu_hinh(lesson: LessonPackage) -> bool:
    t = " ".join([getattr(lesson, "grade_label", "") or "", getattr(lesson, "eyebrow", "") or "",
                  getattr(lesson, "title", "") or ""]).lower()
    return "hình" in t or "hinh" in t


def check_khung_bai_giai(lesson: LessonPackage) -> list[str]:
    # luat_30_11: bài tập không có ô điền (check_dien_khuyet_chi_vi_du chặn) ⇒ không đòi khung bài giải.
    if (getattr(lesson, "theme", "") == "de_thi" or not _la_phieu_hinh(lesson)
            or getattr(lesson, "luat_30_11", False)):
        return []
    out: list[str] = []
    for st in lesson.stages:
        if st.kind in ("review", "concept"):
            continue
        for b in st.blocks:
            if getattr(b, "type", "") != "problem":
                continue
            s = getattr(b, "statement", "") or ""
            if not (_CM.search(s) and re.search(r"\[\[(?:blank|mblank)", s)) or _hinh_thuc(b) == 0:
                continue
            nhan = (getattr(b, "label", "") or "?").rstrip(".")
            loi: list[str] = []
            if not _KG.search(s):
                loi.append("thiếu lời dẫn \"Điền vào chỗ chấm để hoàn thành bài giải\" (đang là mẩu điền rời)")
                khung = s
            else:
                khung = _KG.split(s, 1)[1]
            dong = [d.strip() for d in khung.split("[[br]]") if d.strip()]
            if len(dong) < 3:
                loi.append(f"khung chỉ {len(dong)} dòng — bài giải đi thi phải đủ các bước")
            if not any(re.sub(r"^[a-z]\)\s*(\[(?:NB|TH|VD|VDC)\]\s*)?", "", d).startswith("Vậy") for d in dong):
                loi.append("thiếu dòng kết luận \"Vậy …\" riêng")
            hai = [d for d in dong if len(_SUY.findall(d)) >= 2]
            if hai:
                loi.append(f"{len(hai)} dòng có hai dấu ⇒ (mỗi mắt suy luận một dòng): '{hai[0][:60]}…'")
            if loi:
                out.append(f"dan_dat: {nhan} — câu điền khuyết bài chứng minh chưa là khung bài giải đi thi: "
                           f"{'; '.join(loi)}. (Thầy 03/11/2026: điền khuyết = điền vào bài trình bày như đi thi, cả BTVN.)")
    return out


# ── 5. Tiêu đề trước BTVN đầu tiên ─────────────────────────────────────────────
def check_tieu_de_truoc_btvn(lesson: LessonPackage) -> list[str]:
    if not (getattr(lesson, "btvn_trang_rieng", False) or getattr(lesson, "btvn_phieu_rieng", False)):
        return []
    for st in lesson.stages:
        trc = None
        for b in st.blocks:
            if getattr(b, "type", "") == "problem" and getattr(b, "tier", "") == "btvn":
                if trc is not None and getattr(trc, "type", "") == "para" and getattr(trc, "variant", "") in _TIEU_DE:
                    return [f"dan_dat: tiêu đề '{(trc.text or '')[:40]}' đứng ngay trước bài BTVN đầu tiên — "
                            f"BTVN in trang riêng nên tiêu đề rơi lại trang trước (trang sơ đồ tư duy). Bỏ tiêu đề này."]
                return []
            trc = b
    return []


# ── 6. Đích của buổi ───────────────────────────────────────────────────────────
def check_dich_buoi(lesson: LessonPackage) -> list[str]:
    luyen = [st for st in lesson.stages if st.kind in ("practice1", "practice2")]
    co_mach = any(getattr(b, "type", "") == "para" and getattr(b, "variant", "") in _TIEU_DE
                  and (getattr(b, "text", "") or "").startswith("Mạch")
                  for st in luyen for b in st.blocks)
    if not co_mach:
        return []
    dich = next(((getattr(b, "text", "") or "") for st in luyen for b in st.blocks
                 if getattr(b, "type", "") == "para" and "Đích của buổi" in (getattr(b, "text", "") or "")), "")
    if not dich:
        return ["dan_dat: phiếu chia Mạch nhưng thiếu đoạn \"Đích của buổi học\" (đề thi đích + ý nào ứng với mạch nào)."]
    m = re.search(r"Bài\s*(\d+)", dich)
    p2 = next((st for st in lesson.stages if st.kind == "practice2"), None)
    cuoi = [b for b in (p2.blocks if p2 else []) if getattr(b, "type", "") == "problem"]
    if m and cuoi and (getattr(cuoi[-1], "label", "") or "").rstrip(".") != f"Bài {m.group(1)}":
        return [f"dan_dat: \"Đích của buổi học\" trỏ Bài {m.group(1)} nhưng bài cuối Luyện tập 2 là "
                f"{(cuoi[-1].label or '?').rstrip('.')} — đích phải là bài chốt buổi."]
    return []


def la_khuon_moi(lesson: LessonPackage) -> bool:
    """Phiếu dựng theo khuôn thang dẫn dắt (03/11/2026): có btvn_phieu_rieng hoặc có stage practice2."""
    return (getattr(lesson, "btvn_phieu_rieng", False) or getattr(lesson, "luat_16_11", False)
            or any("Đích của buổi" in (getattr(b, "text", "") or "")
                   for st in lesson.stages for b in st.blocks if getattr(b, "type", "") == "para")
            or any(st.kind == "practice2" for st in lesson.stages))


# ── 7. Lời xưng hô với HS trong đề (Thầy 04/11/2026: "bỏ những lời kiểu em làm cái này cái nọ") ──
# "trẻ em" là danh từ trong đề gốc (18/11/2026, phiếu thống kê ch.VII), không phải xưng hô
_XUNG_HO = re.compile(r"\b(?:các em|em hãy|em đã|em vẽ|em làm|hôm nay|ở lớp)\b|(?<!trẻ )\bem\b(?=\s+[a-zà-ỹ])",
                      re.IGNORECASE)


def check_loi_xung_ho(lesson: LessonPackage) -> list[str]:
    out: list[str] = []
    for st, _i, b, nhan in _problems_and_examples(lesson):
        if st.kind in ("review", "concept"):
            continue
        m = _XUNG_HO.search(_de(b))
        if m:
            out.append(f"dan_dat: {nhan} — đề có lời xưng hô với HS ('{m.group(0)}'): đề viết như đề thi, "
                       f"bỏ lời dặn kiểu 'em làm…', 'trên hình em vẽ hôm nay' (Thầy 04/11/2026).")
    return out


def check_luyen_tap_2_va_btvn_chung_minh(lesson: LessonPackage) -> list[str]:
    """Luyện tập 2 (Chặng 4 - practice2) và bài chứng minh tự luận BTVN:
    HS bắt buộc phải tự vẽ hình (bật draw: true) và tự trình bày lời giải,
    chỉ có đề bài, KHÔNG được điền khuyết (Thầy chốt 04/11/2026:
    'Phần BTVN cũng tương tự nhé! HS cần đọc lại để làm được... Với cái luật Hình HS phải tự vẽ đâu r? Fix thành luật cứng với bài chứng minh và phải vẽ hình nhé')."""
    if getattr(lesson, "theme", "") == "de_thi" or not la_khuon_moi(lesson):
        return []
    out: list[str] = []
    is_hinh = _la_phieu_hinh(lesson)

    # 1. Luyện tập 2 (Chặng 4)
    p2 = next((st for st in lesson.stages if st.kind == "practice2"), None)
    if p2:
        for b in p2.blocks:
            if getattr(b, "type", "") != "problem":
                continue
            s = getattr(b, "statement", "") or ""
            nhan = (getattr(b, "label", "") or "?").rstrip(".")
            if _O_TRONG.search(s) or _KG.search(s):
                out.append(
                    f"dan_dat: {nhan} (Luyện tập 2) — Luyện tập 2 HS bắt buộc phải tự trình bày lời giải, "
                    f"chỉ có đề bài, KHÔNG được điền khuyết (Thầy chốt 04/11/2026: 'Luyện Tập 2 HS bắt buộc "
                    f"phải trình bày lời giải, chỉ có đề thôi nhé!')."
                )
            if is_hinh and _CM.search(s) and not getattr(b, "draw", False):
                out.append(
                    f"dan_dat: {nhan} (Luyện tập 2) — bài chứng minh hình học ở Luyện tập 2 HS bắt buộc "
                    f"phải tự vẽ hình (bật draw: true) (Thầy chốt 04/11/2026: 'Với cái luật Hình HS phải tự vẽ đâu r? Fix thành luật cứng với bài chứng minh và phải vẽ hình nhé')."
                )

    # 2. BTVN
    for st in lesson.stages:
        for b in st.blocks:
            if getattr(b, "type", "") != "problem" or getattr(b, "tier", "") != "btvn":
                continue
            s = getattr(b, "statement", "") or ""
            nhan = (getattr(b, "label", "") or "?").rstrip(".")
            lvl = getattr(b, "level", 1) or 1
            has_options = bool(getattr(b, "options", None) or getattr(b, "dung_sai", None) or getattr(b, "noi_cot_trai", None))
            if is_hinh and lvl >= 2 and _CM.search(s) and not has_options:
                if _O_TRONG.search(s) or _KG.search(s):
                    out.append(
                        f"dan_dat: {nhan} (BTVN) — bài chứng minh tự luận ở BTVN HS bắt buộc phải tự trình bày lời giải, "
                        f"chỉ có đề bài, KHÔNG được điền khuyết (Thầy chốt 04/11/2026: 'Phần BTVN cũng tương tự nhé! HS cần đọc lại để làm được...')."
                    )
                if not getattr(b, "draw", False):
                    out.append(
                        f"dan_dat: {nhan} (BTVN) — bài chứng minh tự luận ở BTVN HS bắt buộc phải tự vẽ hình "
                        f"(bật draw: true) (Thầy chốt 04/11/2026: 'Với cái luật Hình HS phải tự vẽ đâu r? Fix thành luật cứng với bài chứng minh và phải vẽ hình nhé')."
                    )
    return out


def check_phieu_btvn(lesson: LessonPackage) -> list[str]:
    """Thầy chốt 04/11/2026: phiếu tạo từ giờ (khuôn mới) phải tách BTVN thành Phiếu BTVN riêng."""
    co_btvn = any(getattr(b, "type", "") == "problem" and getattr(b, "tier", "") == "btvn"
                  for st in lesson.stages for b in st.blocks)
    if co_btvn and not getattr(lesson, "btvn_phieu_rieng", False):
        return ["dan_dat: phiếu có BTVN nhưng chưa bật `btvn_phieu_rieng: true` — từ 04/11/2026 mọi phiếu "
                "mới tách BTVN thành file Phiếu BTVN riêng (Thầy chốt)."]
    return []


# ── 8. Không trùng đề trong một phiếu (Thầy 04/11/2026: "Thêm luật cứng không được trùng") ──
_NHAN_NGUON = re.compile(r"^\s*(?:\\textbf\{\s*Ví dụ\s*\d+\s*[.:]?\s*\}\s*)?(?:\([^)]*\)\s*)?")
_HET_GIA_THIET = re.compile(r"Vẽ tiếp|Điền vào|\[\[br\]\]\s*[a-e1-9]\)|Chứng minh|\(Hình\s*\d+\)")
_THE = re.compile(r"\[(?:NB|TH|VD|VDC)\]\s*")
_TIKZ = re.compile(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", re.S)
NGUONG_TRUNG_CHU = 0.85      # giả thiết gần như y nguyên, kể cả tên điểm
NGUONG_TRUNG_DOI_TEN = 0.92  # cùng câu chữ, chỉ đổi tên điểm
NGUONG_TRUNG_TOAN = 0.7      # cùng cấu hình, cùng tên điểm, chỉ khác lời dẫn


def _gia_thiet(b) -> str:
    """Phần giả thiết của đề: bỏ nhãn "Ví dụ N", ngoặc nguồn đầu đề và phần yêu cầu.

    Hình TikZ nhúng trong đề (minipage chữ trái – hình phải, ch.VII–X 9C) KHÔNG phải giả thiết: nhãn
    $S$, $O$, $A$ trong hình làm hai đề khác nhau "trùng ký hiệu" (19/11/2026, Phiếu 1 ch.X 9C) ⇒ bỏ trước khi so."""
    s = _THE.sub("", _TIKZ.sub(" ", _de(b)))
    s = _NHAN_NGUON.sub("", s, count=1)
    m = _HET_GIA_THIET.search(s)
    return re.sub(r"\s+", " ", s[:m.start()] if m else s).strip()


def _yeu_cau(b) -> str:
    """Phần YÊU CẦU của đề (sau giả thiết): "Chứng minh tứ giác BFEC nội tiếp." …"""
    s = _THE.sub("", _TIKZ.sub(" ", _de(b)))
    s = _NHAN_NGUON.sub("", s, count=1)
    m = _HET_GIA_THIET.search(s)
    return re.sub(r"\s+", " ", s[m.start():] if m else "").strip()


def _gia_thiet_an_ten(s: str) -> str:
    return re.sub(r"\$[^$]*\$", "$", s)


def _ky_hieu(s: str) -> set[str]:
    """Các đoạn thẳng, điểm trong giả thiết: "$AB$", "$OA$"… (bỏ khoảng trắng, ngoặc)."""
    return {re.sub(r"[\s(),;]", "", m) for m in re.findall(r"\$([^$]*)\$", s)} - {""}


def _giong_ky_hieu(s1: str, s2: str) -> float:
    a, b = _ky_hieu(s1), _ky_hieu(s2)
    return len(a & b) / len(a | b) if a and b else 0.0


def _muc_bai(b) -> int:
    """Mức của bài (0 với ví dụ): thẻ cao nhất trong đề, không thẻ thì `level`."""
    if getattr(b, "type", "") != "problem":
        return 0
    return max((_BAC[t] for t in _the_cua_bai(b)), default=getattr(b, "level", 0) or 0)


def check_khong_trung_de(lesson: LessonPackage) -> list[str]:
    """Hai bài (hoặc ví dụ và bài) trong một phiếu không được cùng một đề.

    Thầy chốt sau khi Bài 3 + Bài 5 phiếu 3 ch.V 9C chép chính đề đích Phúc Đồng rồi Bài 6 lại
    yêu cầu HS "tự trình bày" đúng đề đó. Muốn luyện cùng khuôn thì bốc ĐỀ KHÁC trong tab phân dạng.
    """
    from difflib import SequenceMatcher as _SM
    out: list[str] = []
    luat_30_11 = bool(getattr(lesson, "luat_30_11", False))
    bai = [(n, _gia_thiet(b), _muc_bai(b), _yeu_cau(b)) for st, _i, b, n in _problems_and_examples(lesson)
           if st.kind not in ("review", "concept") and not getattr(b, "options", None)]
    # Đề quá ngắn ("Tính độ dài đường tròn (lấy π ≈ 3,14).") không đủ ký hiệu để gọi là trùng cấu hình.
    bai = [(n, gt, m, yc) for n, gt, m, yc in bai if len(gt) >= 40 and len(_ky_hieu(gt)) >= 4]
    hinh = _la_phieu_hinh(lesson)
    for i, (n1, s1, m1, y1) in enumerate(bai):
        for n2, s2, m2, y2 in bai[i + 1:]:
            # Luật 01/12/2026: bài VD được tách thành 1–3 bài TH riêng (ý TH của đề, hoặc từng bước làm /
            # cách giải), mỗi bài ghi đủ giả thiết ⇒ chung đề gốc nhưng KHÁC yêu cầu thì không tính trùng
            # (hai bài khác mức, hoặc ít nhất một bài là TH). Cùng yêu cầu vẫn là trùng.
            if (luat_30_11 and m1 and m2 and (m1 != m2 or min(m1, m2) <= 2)
                    and _SM(None, y1, y2).ratio() < NGUONG_TRUNG_CHU):
                continue
            chu = _SM(None, s1, s2).ratio()
            ten = _SM(None, _gia_thiet_an_ten(s1), _gia_thiet_an_ten(s2)).ratio()
            toan = _giong_ky_hieu(s1, s2)
            if hinh:
                trung = chu >= NGUONG_TRUNG_CHU or ten >= NGUONG_TRUNG_DOI_TEN or toan >= NGUONG_TRUNG_TOAN
            else:
                # Đại số (12/11/2026, phiếu Viète 9C): che $…$ thì đề nào cũng còn "Cho phương trình $ có
                # hai nghiệm $, $" ⇒ "đổi tên" vô nghĩa. Trùng = câu chữ gần y nguyên VÀ cùng công thức.
                trung = chu >= NGUONG_TRUNG_CHU and toan >= NGUONG_TRUNG_TOAN
            if trung:
                out.append(f"dan_dat: {n1} và {n2} trùng đề (giống {max(chu, ten, toan):.0%}) — mỗi bài trong phiếu "
                           f"một đề gốc khác nhau, kể cả câu khung bài giải và đề đích; luyện cùng khuôn thì "
                           f"bốc đề KHÁC trong tab phân dạng (Thầy 04/11/2026).")
    return out


# ── 9. Hình nền đúng thứ tự vẽ (Thầy 04/11/2026: "sao tự dưng HS lại có điểm C rồi? vẽ phải theo thứ tự") ──
_BUOC_DUNG = re.compile(r"(?<![\w$])(?:Kẻ|kẻ|Vẽ|vẽ|Lấy|lấy|Gọi|gọi|Từ|Qua|Trên|Nối|Tiếp tuyến tại|Hai tiếp tuyến)\b")
_NHAN_TIKZ = re.compile(r"\\node[^\n]*\{\$([A-Z])\$\}")


def check_hinh_nen_thu_tu(lesson: LessonPackage) -> list[str]:
    """Hình nền (có `tikz_gv`) chỉ in điểm đề CHO SẴN, trước bước dựng đầu tiên."""
    out: list[str] = []
    for st, _i, b, nhan in _problems_and_examples(lesson):
        if st.kind in ("review", "concept"):
            continue
        fig = getattr(b, "figure", None)
        if not fig or not getattr(fig, "tikz_gv", None) or not getattr(fig, "tikz", None):
            continue
        gt = _gia_thiet(b)
        m = _BUOC_DUNG.search(gt)
        da_cho = set(re.findall(r"[A-Z]", " ".join(re.findall(r"\$([^$]*)\$", gt[:m.start()] if m else gt))))
        thua = sorted(set(_NHAN_TIKZ.findall(fig.tikz)) - da_cho)
        if thua:
            out.append(f"dan_dat: {nhan} — hình nền in sẵn {', '.join(thua)} nhưng đề mới dựng các điểm đó ở bước sau. "
                       f"Hình nền chỉ có yếu tố đề cho trước bước dựng đầu tiên, HS vẽ tiếp đúng thứ tự (Thầy 04/11/2026).")
    return out


# ── 10. Ô trống rơi đúng chỗ, đủ dày (Thầy 04/11/2026: "điền khuyết của bạn hơi random, và cũng ít phải điền quá") ──
_O_KHUNG = re.compile(r"\[\[(?:blank|mblank|fill)[:\]]")
MAT_DO_O_TOI_THIEU = 0.6     # số ô / số dòng lời giải


def check_mat_do_o_trong(lesson: LessonPackage) -> list[str]:
    out: list[str] = []
    for st, _i, b, nhan in _problems_and_examples(lesson):
        if st.kind in ("review", "concept"):
            continue
        if getattr(b, "type", "") == "problem":
            s = getattr(b, "statement", "") or ""
            if not _KG.search(s):
                continue
            khung = _KG.split(s, 1)[1]
        else:
            phan = re.split(r"Lời\s*giải", getattr(b, "text", "") or "", maxsplit=1)
            if len(phan) < 2:
                continue
            khung = phan[1]
        dong = [d for d in khung.split("[[br]]") if d.strip() and not re.match(r"\s*[a-e]\)", d.strip())]
        if len(dong) >= 3 and len(_O_KHUNG.findall(khung)) / len(dong) < MAT_DO_O_TOI_THIEU:
            out.append(f"dan_dat: {nhan} — khung có {len(_O_KHUNG.findall(khung))} ô / {len(dong)} dòng, quá ít. "
                       f"Ô phải rơi vào từ khoá cần nhớ hoặc chỗ phải suy ra (Thầy 04/11/2026).")
    return out


# ── 11–12. Luật hình thức câu 16/11/2026 (phiếu khai `luat_16_11: true`) ──────────
# Thầy 16/11/2026 (ch.VI 9C): *"bài tập điền khuyết nhiều quá, HS bị thụ động … Điền khuyết
# chắc là chỉ cho VD thôi"* và *"20 VD thì chỉ cần đề, HS tự xử lý"*. Hai luật này ĐÈ nhịp
# "chọn → điền khuyết → tự trình bày" của `check_de_den_kho` (bài tập không còn bậc điền).
_GOI_Y_TRONG_DE = re.compile(r"Gợi ý|Hướng dẫn|\textit\{\s*Gợi ý", re.IGNORECASE)


def _the_cua_bai(b) -> list[str]:
    return re.findall(r"\[(NB|TH|VD|VDC)\]", getattr(b, "statement", "") or "")


def check_dien_khuyet_chi_vi_du(lesson: LessonPackage) -> list[str]:
    """CHẶN (luat_16_11): bài tập TH/VD — mọi chặng, cả BTVN — không có ô điền / khung "hoàn thành
    bài giải". Điền khuyết chỉ nằm trong Ví dụ (`noted` example) GV làm mẫu, hoặc câu NB (`level == 1`)
    luyện trình bày (Thầy chốt 24/12/2026)."""
    if not getattr(lesson, "luat_16_11", False):
        return []
    out: list[str] = []
    for st in lesson.stages:
        for b in st.blocks:
            if getattr(b, "type", "") != "problem":
                continue
            if getattr(b, "level", 0) == 1:
                continue
            phan = [("đề", getattr(b, "statement", "") or ""),
                    ("lời giải", getattr(b, "solution", "") or "")]
            phan += [("gợi ý", h or "") for h in (getattr(b, "hints", None) or [])]
            loi = [noi for noi, t in phan if _O_KHUNG.search(t) or _KG.search(t)]
            if loi:
                nhan = (getattr(b, "label", "") or "?").rstrip(".")
                bt = " (BTVN)" if getattr(b, "tier", "") == "btvn" else ""
                out.append(f"dan_dat: {nhan}{bt} — có ô điền / khung \"hoàn thành bài giải\" ở "
                           f"{', '.join(dict.fromkeys(loi))}. Luật 16/11/2026: điền khuyết CHỈ trong Ví dụ; "
                           f"bài tập dùng trắc nghiệm, Đúng/Sai, trả lời ngắn hoặc câu hỏi gợi ý bước, "
                           f"HS tự trình bày vào vở (Thầy: \"điền khuyết nhiều quá, HS bị thụ động\").")
    return out


def check_vd_chi_de(lesson: LessonPackage) -> list[str]:
    """CHẶN (luat_16_11): bài VD (mọi thẻ trong đề là [VD]/[VDC], hoặc không thẻ mà level ≥ 3)
    chỉ có ĐỀ — không `hints`, không sơ đồ ngược, không lời "Gợi ý/Hướng dẫn" trong đề.
    Muốn dẫn thì tách lẻ thành các bước [TH] bằng câu hỏi định hướng (bài đó là TH)."""
    if not getattr(lesson, "luat_16_11", False):
        return []
    out: list[str] = []
    for st in lesson.stages:
        for b in st.blocks:
            if getattr(b, "type", "") != "problem":
                continue
            the = _the_cua_bai(b)
            # luat_30_11 (Thầy 01/12/2026): TH cũng chỉ đề — "vào bài TH hay VD thì HS cần tự tư duy và tự làm".
            nguong = 2 if getattr(lesson, "luat_30_11", False) else 3
            la_vd = (all(_BAC[t] >= nguong for t in the) if the
                     else (getattr(b, "level", 0) or 0) >= nguong)
            if not la_vd:
                continue
            loi = []
            if getattr(b, "hints", None):
                loi.append("có `hints`")
            if getattr(b, "so_do_nguoc", ""):
                loi.append("có sơ đồ ngược")
            if _GOI_Y_TRONG_DE.search(getattr(b, "statement", "") or ""):
                loi.append("đề có lời gợi ý/hướng dẫn")
            if loi:
                nhan = (getattr(b, "label", "") or "?").rstrip(".")
                if getattr(lesson, "luat_30_11", False):
                    out.append(f"dan_dat: {nhan} (TH/VD) — {', '.join(loi)}. Luật 01/12/2026: bài TH và VD "
                               f"CHỈ CÓ ĐỀ, HS tự tư duy và tự làm. Cách nghĩ đặt ở Ví dụ (GV làm mẫu) "
                               f"trước nhóm bài, không đặt trong bài.")
                    continue
                out.append(f"dan_dat: {nhan} (VD) — {', '.join(loi)}. Luật 16/11/2026: VD = CHỈ ĐỀ, HS tự "
                           f"giải như đi thi. Muốn dẫn thì tách lẻ thành các bước [TH] bằng câu hỏi định "
                           f"hướng (khi đó bài là TH, không phải VD).")
    return out


_NGUON_THO = re.compile(
    r"\\textit\{\((?:[^{}]|\{[^{}]*\})*(?:HK[12I]|GK[12I]|CK[12I]|SGK|SBT|THCS|THPT|Phòng\s*GD|Sở\s*GD|"
    r"tách từ|tài liệu|minh ho[ạa]|thi thử|KSCL|vào 10|cùng dạng đề|ngân hàng đề|khảo sát|tuyển sinh|học kì|quận|huyện)(?:[^{}]|\{[^{}]*\})*\)\}",
    re.IGNORECASE,
)
_NGUON_PARA = re.compile(
    r"(?:\b(?:THCS|THPT|Phòng\s*GD|Sở\s*GD|KSCL|GK[12]|HK[12]|CK[12])\b|đề thi thử|đề minh ho[ạa]|đề khảo sát)",
    re.IGNORECASE,
)
_MO_MAN_TITLE = re.compile(r"(?:MỞ MÀN THỰC TẾ|KIỂM TRA BÀI CŨ)", re.IGNORECASE)
_MO_MAN_PHUT = re.compile(r"3\s*(?:--|–|-)\s*5\s*phút", re.IGNORECASE)


def _la_de_thi_hs(lesson: LessonPackage) -> bool:
    return getattr(lesson, "theme", "") == "de_thi" and "ma-tran" not in (getattr(lesson, "slug", "") or "").lower()


def check_an_nguon_hs(lesson: LessonPackage) -> list[str]:
    """CHẶN (luat_16_11 hoặc đề thi HS, §16 — 23/11/2026): bản HS không được in nguồn đề trần.
    Bọc bằng `[[nguon:…]]` để ẩn trên Phiếu HS/BTVN/Slide và chỉ hiện ở Sổ tay GV."""
    la_de_hs = _la_de_thi_hs(lesson)
    if not (getattr(lesson, "luat_16_11", False) or la_de_hs):
        return []
    if getattr(lesson, "theme", "") == "de_thi" and not la_de_hs:
        return []
    out: list[str] = []
    for st in lesson.stages:
        if st.kind == "concept" and not la_de_hs:
            continue
        for b in st.blocks:
            typ = getattr(b, "type", "")
            if typ == "problem":
                nhan = (getattr(b, "label", "") or "?").rstrip(".")
                txt = " ".join([getattr(b, "statement", "") or "",
                                *(getattr(b, "options", None) or []),
                                *(getattr(b, "dung_sai", None) or [])])
                hit = _NGUON_THO.search(txt)
            elif typ == "noted" and getattr(b, "variant", "") == "example":
                txt = getattr(b, "text", "") or ""
                m = re.search(r"\\textbf\{(Ví dụ [^}]*)\}", txt)
                nhan = m.group(1).strip() if m else "Ví dụ"
                hit = _NGUON_THO.search(txt)
            elif typ == "opener":
                nhan = "Mở màn"
                txt = getattr(b, "text", "") or ""
                hit = _NGUON_THO.search(txt) or _NGUON_PARA.search(txt)
            elif typ == "para":
                nhan = f"Đoạn văn ({st.kind})"
                txt = getattr(b, "text", "") or ""
                # Bóc token [[nguon:...]] trước khi soi tên trường/đề nguồn trần trong para.
                txt_sach = re.sub(r"\[\[nguon:[^\]]+\]\]", " ", txt)
                hit = _NGUON_THO.search(txt_sach) or _NGUON_PARA.search(txt_sach)
            else:
                continue
            if hit:
                out.append(f"dan_dat: {nhan} — còn nguồn đề trần trên bản HS ({hit.group(0)[:60]}). "
                           f"Luật 23/11/2026 (§16): bọc bằng `[[nguon:…]]` (hoặc bỏ tên trường/đề khỏi lời dẫn) để ẩn trên phiếu HS và chỉ hiện ở Sổ tay GV.")
    return out


def check_khung_ly_thuyet(lesson: LessonPackage) -> list[str]:
    """CẢNH BÁO (luat_16_11, §16 — 23/11/2026): chặng Kiến thức cần nhớ nên chia khung `noted`
    variant `theory` cho trực quan thay vì chữ trơn."""
    if not getattr(lesson, "luat_16_11", False) or getattr(lesson, "theme", "") == "de_thi":
        return []
    for st in lesson.stages:
        if st.kind == "concept" and st.blocks:
            co_khung = any(getattr(b, "type", "") == "noted" and getattr(b, "variant", "") == "theory"
                           for b in st.blocks)
            if not co_khung:
                return ["dan_dat: Chặng Kiến thức cần nhớ chưa dùng thẻ khung `noted` (`variant: \"theory\"`). "
                        "Checklist 23/11/2026 (§16.3): đóng khung từng mục lý thuyết cho trực quan."]
    return []


def check_mo_man_23_11(lesson: LessonPackage) -> list[str]:
    """CẢNH BÁO (luat_16_11, §16 — 23/11/2026): đầu chặng `review` phải có `opener` 3–5 phút,
    tiêu đề ghi rõ `MỞ MÀN THỰC TẾ (3--5 phút)` (phiếu đầu chương) hoặc `KIỂM TRA BÀI CŨ (3--5 phút)`."""
    if not getattr(lesson, "luat_16_11", False) or getattr(lesson, "theme", "") == "de_thi":
        return []
    for st in lesson.stages:
        if st.kind != "review":
            continue
        openers = [b for b in st.blocks if getattr(b, "type", "") == "opener"]
        if not openers:
            return ["dan_dat: Chặng Khám phá thiếu block `opener` (Mở màn 3–5 phút). "
                    "Checklist 23/11/2026 (§16.2): đầu chương dùng `MỞ MÀN THỰC TẾ (3--5 phút)`, các buổi sau dùng `KIỂM TRA BÀI CŨ (3--5 phút)`."]
        title = (getattr(openers[0], "title", "") or "").strip()
        if not (_MO_MAN_TITLE.search(title) and _MO_MAN_PHUT.search(title)):
            return [f"dan_dat: Block `opener` chưa ghi đúng tiêu đề quy trình 3–5 phút (`title={title!r}`). "
                    "Checklist 23/11/2026 (§16.2): đặt `MỞ MÀN THỰC TẾ (3--5 phút)` hoặc `KIỂM TRA BÀI CŨ (3--5 phút)`."]
    return []


def check_hinh_ly_thuyet_hinh_hoc(lesson: LessonPackage) -> list[str]:
    """CẢNH BÁO (luat_16_11, §16 — 23/11/2026, cột E checklist): phiếu Hình học phải có hình
    minh họa (`figure` hoặc TikZ/ảnh) trong chặng Kiến thức cần nhớ (`concept`)."""
    if not getattr(lesson, "luat_16_11", False) or getattr(lesson, "theme", "") == "de_thi":
        return []
    eyebrow = (getattr(lesson, "eyebrow", "") or "").lower()
    if "hình học" not in eyebrow:
        return []
    for st in lesson.stages:
        if st.kind == "concept" and st.blocks:
            co_hinh = any(
                getattr(b, "type", "") == "figure"
                or getattr(b, "figure", None) is not None
                or bool((getattr(b, "tikz", "") or "").strip())
                or bool((getattr(b, "image", "") or "").strip())
                or r"\begin{tikzpicture}" in (getattr(b, "text", "") or "")
                or r"\includegraphics" in (getattr(b, "text", "") or "")
                for b in st.blocks
            )
            if not co_hinh:
                return ["dan_dat: Phiếu Hình học chưa có hình minh họa (TikZ/`figure`) trong chặng Kiến thức cần nhớ. "
                        "Checklist 23/11/2026 (cột E / §16.3): bổ sung hình minh họa lý thuyết."]
    return []


def check_de_thi_de_den_kho(lesson: LessonPackage) -> list[str]:
    """CẢNH BÁO (§16 — 23/11/2026): đề kiểm tra HS nên sắp câu hỏi theo thứ tự từ dễ đến khó
    (`level` không giảm: NB → TH → VD)."""
    if not _la_de_thi_hs(lesson):
        return []
    prev_lv = 0
    prev_lb = ""
    out: list[str] = []
    for st in lesson.stages:
        for b in st.blocks:
            if getattr(b, "type", "") != "problem":
                continue
            lv = getattr(b, "level", None) or 0
            if lv <= 0:
                continue
            lb = (getattr(b, "label", "") or "?").rstrip(".")
            if lv < prev_lv:
                out.append(f"dan_dat: Đề kiểm tra chưa xếp tăng dần độ khó — {lb} (level {lv}) đứng sau {prev_lb} (level {prev_lv}).")
            prev_lv, prev_lb = lv, lb
    return out


# ── Luật 30/11/2026: NB xong → TH → VD; bài TH/VD không tách ý [NB] ───────────
_BAC = {"NB": 1, "TH": 2, "VD": 3, "VDC": 4}


_TEN_BAC = {1: "NB", 2: "TH", 3: "VD", 4: "VDC"}


def check_nb_th_vd_30_11(lesson: LessonPackage) -> list[str]:
    """CHẶN (luat_30_11): trên cả phiếu (riêng phần trên lớp, riêng BTVN) đi hết NB rồi TH
    rồi VD, không quay lại theo mạch. MỘT BÀI MỘT MỨC (Thầy 01/12/2026: "Bài 1, 2, 3 là NB,
    bài 4, 5, 6 là TH, bài 7 là VD, chỉ thế thôi"): mọi thẻ trong đề cùng một mức và khớp
    `level`; `dang_id` không gộp mã khác mức ('TH2+VD1'). Ý TH của đề VD tách thành bài TH riêng."""
    if not getattr(lesson, "luat_30_11", False) or getattr(lesson, "theme", "") == "de_thi":
        return []
    out: list[str] = []
    cao_nhat: dict[str, tuple[int, str]] = {}
    for st in lesson.stages:
        if st.kind in ("review", "concept"):
            continue
        for b in st.blocks:
            if getattr(b, "type", "") != "problem" or getattr(b, "tier", "") == "extend":
                continue
            the = _the_cua_bai(b)
            lv = getattr(b, "level", 0) or 0
            bac = max((_BAC[t] for t in the), default=lv)
            if not bac:
                continue
            nhan = (getattr(b, "label", "") or "?").rstrip(".")
            muc = sorted({_BAC[t] for t in the})
            if len(muc) > 1:
                ten = " + ".join(f"[{_TEN_BAC[m]}]" for m in muc)
                out.append(f"dan_dat: {nhan} — một bài lẫn nhiều mức ({ten}). Luật 01/12/2026: một bài "
                           f"một mức. Ý mức thấp của đề gốc tách thành bài riêng xếp vào nhóm của mức đó "
                           f"(ghi đủ giả thiết); bài VD chỉ còn các ý VD. NB là câu ôn kiến thức, không "
                           f"phải bước của bài TH/VD.")
            elif muc and lv and muc[0] != lv:
                out.append(f"dan_dat: {nhan} — thẻ [{_TEN_BAC[muc[0]]}] trong đề lệch `level: {lv}`.")
            ma = [m.strip() for m in re.split(r"[+,]", getattr(b, "dang_id", "") or "") if m.strip()]
            band_ma = {re.match(r"[A-Z]+", m).group(0) for m in ma if re.match(r"[A-Z]+", m)}
            if len(band_ma) > 1:
                out.append(f"dan_dat: {nhan} — `dang_id` {getattr(b, 'dang_id', '')!r} gộp mã khác mức. "
                           f"Luật 01/12/2026: một bài một mức, tách ý khác mức thành bài riêng.")
            doan = "BTVN" if getattr(b, "tier", "") == "btvn" else "Trên lớp"
            truoc = cao_nhat.get(doan, (0, ""))
            if bac < truoc[0]:
                out.append(f"dan_dat: {doan} — {nhan} (mức {bac}) đứng sau {truoc[1]} (mức "
                           f"{truoc[0]}). Luật 30/11: hết NB mới tới TH, hết TH mới tới VD.")
            else:
                cao_nhat[doan] = (bac, nhan)
    return out


def check_dan_dat_chan(lesson: LessonPackage) -> list[str]:
    return (check_nb_th_vd_30_11(lesson) + check_dien_khuyet_chi_vi_du(lesson) + check_vd_chi_de(lesson) + check_an_nguon_hs(lesson)
            + check_muon_hinh(lesson) + check_de_den_kho(lesson) + check_khuon_bon_diem(lesson)
            + check_khung_bai_giai(lesson) + check_tieu_de_truoc_btvn(lesson) + check_loi_xung_ho(lesson)
            + (check_phieu_btvn(lesson) if la_khuon_moi(lesson) else [])
            + check_luyen_tap_2_va_btvn_chung_minh(lesson)
            + (_luat_04_11(lesson) if _co_dich_hoac_btvn_rieng(lesson) else []))


def _luat_04_11(lesson: LessonPackage) -> list[str]:
    return check_khong_trung_de(lesson) + check_hinh_nen_thu_tu(lesson)


def _co_dich_hoac_btvn_rieng(lesson: LessonPackage) -> bool:
    """Phiếu dựng từ khuôn 04/11/2026: phiếu cũ chưa dựng lại chỉ cảnh báo, không chặn rebuild."""
    return bool(getattr(lesson, "btvn_phieu_rieng", False)) or any(
        "Đích của buổi" in (getattr(b, "text", "") or "")
        for st in lesson.stages for b in st.blocks if getattr(b, "type", "") == "para")


def check_dan_dat_canh_bao(lesson: LessonPackage) -> list[str]:
    cu = _luat_04_11(lesson) if not _co_dich_hoac_btvn_rieng(lesson) else []
    return (check_dich_buoi(lesson) + check_mat_do_o_trong(lesson)
            + check_khung_ly_thuyet(lesson) + check_mo_man_23_11(lesson)
            + check_hinh_ly_thuyet_hinh_hoc(lesson) + check_de_thi_de_den_kho(lesson) + cu)
