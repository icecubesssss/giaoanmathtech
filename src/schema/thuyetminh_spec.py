"""PHIẾU THUYẾT MINH (spec) — artifact MÁY-ĐỌC, là HỢP ĐỒNG chốt số câu trước khi soạn.

Quy trình mới (Thầy chốt): dựng spec này TRƯỚC → render PDF cho Thầy đọc & chỉnh &
KHOÁ → rồi mới 'bốc câu' theo spec. Số câu mỗi band do Thầy chốt ở đây; thời gian +
tổng do renderer TỰ TÍNH từ `config/tier_spec.json` (không gõ tay như script cũ).

Đơn vị 'câu' = ý nhỏ (đếm giờ), khớp duration_gate. `decompose` khai mức cắt bước
(scaffold-decompose) cho dòng bài giàu: vdc/vd/th2nb (xem AGENTS scaffold-decompose).
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator

from src.schema.tier_spec import (
    BANDS, draw_minutes, khung_minutes, load_tier_spec, quick_minutes, rates_for, subject_block,
)

Band = Literal["NB", "TH", "VD", "VDC"]

# HỢP ĐỒNG giữa renderer và gate: renderer bọc BẢNG ĐẦU (Tên bài / Thời gian / Thời
# lượng) giữa hai mốc này để `thuyetminh_gate.check_meta_wrap` soi được ô nào bị dồn
# thành một đoạn không ngắt dòng. Đổi chuỗi ở đây thì đổi cả hai bên.
META_MARK_BEGIN = "% <<THUYETMINH-META-BEGIN>>"
META_MARK_END = "% <<THUYETMINH-META-END>>"


class SpecRow(BaseModel):
    """Một DẠNG bài trong phiếu, gắn band + số câu mỗi đoạn. Thời gian tự tính."""
    dang: str = Field(..., description="Mô tả dạng + nguồn, vd 'Giải BPT một bước (Bài 2 / BTVN 12)'")
    band: Band = Field(..., description="Mức nhận thức của dạng: NB/TH/VD/VDC")
    lythuyet: int = Field(0, ge=0, description="Số MỤC lý thuyết (GV chốt)")
    vidu: int = Field(0, ge=0, description="Số câu ví dụ mẫu (GV giảng)")
    onclass: int = Field(0, ge=0, description="Số câu luyện tập TRÊN LỚP")
    btvn: int = Field(0, ge=0, description="Số câu BÀI TẬP VỀ NHÀ")
    source_refs: list[str] = Field(default_factory=list, description="id câu bank để bốc, vd ['gk1-bat-trang-2c']")
    decompose: Literal["none", "vdc", "vd", "th2nb"] = Field(
        "none", description="Mức cắt bước: vdc→NB/TH/VD/VDC, vd→NB/TH, th2nb→2 NB; none=giữ nguyên"
    )
    # Bài HÌNH đề không cho sẵn hình ⇒ HS phải tự vẽ, tốn thêm `draw_minutes` (5′).
    # Đếm theo BÀI (một bài vẽ một hình dùng cho mọi ý), KHÔNG theo ý a),b),c…
    ve_hinh: dict[str, int] = Field(
        default_factory=dict,
        description="Số HÌNH HS phải tự vẽ mỗi đoạn, vd {'onclass': 2, 'btvn': 1}; mỗi hình +draw_minutes",
    )
    # HS VẼ TIẾP lên hình nền in sẵn (Thầy 04/11/2026: +2–4′ mỗi câu): tổng PHÚT vẽ tiếp mỗi đoạn.
    ve_tiep: dict[str, float] = Field(
        default_factory=dict,
        description="Tổng phút HS vẽ tiếp lên hình nền mỗi đoạn, vd {'onclass': 9, 'btvn': 7}",
    )
    # Dòng dạng gồm câu TRẮC NGHIỆM / ĐIỀN KHUYẾT trên hình VẼ SẴN (Thầy chốt
    # 2026-07-27). Rate hình ×2 trả cho khâu dựng hình + trình bày; những câu này
    # không có hai khâu đó nên phút/câu về lại mức đại số (×0,5). Không áp cho dòng
    # có `ve_hinh` (mâu thuẫn: vừa vẽ sẵn vừa bắt HS vẽ).
    hinh_san: bool = Field(
        False, description="Dạng trắc nghiệm/điền khuyết trên hình vẽ sẵn → phút/câu ×0,5"
    )
    # KHUNG BÀI GIẢI đi thi (Thầy 04/11/2026: "HS sẽ không kịp học, tôi cũng không kịp
    # dạy — HS lớp C mà"): câu NB điền khuyết mà mỗi thẻ là 3–5 dòng lời giải ⇒ tính
    # `khung_minutes` (3′/thẻ) thay cho 1′ của câu trắc nghiệm trên hình in sẵn.
    khung: bool = Field(
        False, description="Câu NB là khung bài giải đi thi (điền khuyết nhiều dòng) → khung_minutes/thẻ"
    )
    # Bảy LOẠI câu hỏi của §4b HUONG-DAN-THUYET-MINH-LOP-C (Thầy chốt 2026-08-05) — cho
    # thấy dòng này là câu LẺ từ lý thuyết, câu TÁCH làm bước đệm, hay một Ý của bài GHÉP.
    # Để trống ⇒ renderer KHÔNG in cột Loại (spec cũ giữ nguyên bố cục).
    loai: str = Field(
        "", description="Loại §4b: 'NB lẻ LT' | 'NB tách TH' | 'NB ghép bài' | 'NB kiến thức cũ' | "
                        "'TH lẻ LT' | 'TH ghép bài' | 'TH tách VD' | 'VD lẻ'"
    )
    # GIÀN GIÁO bắt buộc mỗi phiếu (Thầy chốt 14/08/2026, rút từ bản mẫu lớp 7 chương IV).
    # Khai TƯỜNG MINH thay vì dò từ khoá trong `dang`: bản mẫu viết "Vẽ tam giác vuông…",
    # "Vẽ hình từ giả thiết…" — dò chữ kiểu gì cũng sót.
    gian_giao: Literal["", "ve-hinh", "dien-khuyet"] = Field(
        "", description="Vai trò giàn giáo: 've-hinh' = vẽ hình từ giả thiết + đánh dấu "
                        "dữ kiện; 'dien-khuyet' = điền khuyết bài giải/chứng minh mẫu"
    )
    # Bài HS trình bày theo sơ đồ ngược (Thầy 05/11/2026): sơ đồ cũng là giàn giáo điền khuyết, bài vẫn
    # là TH. Phút/câu theo từng đoạn do scripts/phut_so_do.py tính từ chính bài đó, chưa gồm phút vẽ.
    phut_so_do: dict[str, float] = Field(
        default_factory=dict, description="{đoạn: phút/câu} của bài có sơ đồ ngược; có khoá thì thay định mức"
    )
    # QUY TRÌNH GIẢI BÀI (Thầy chốt 30/08/2026): mọi dạng VẬN DỤNG — không phải VDC —
    # phải in sẵn quy trình giải NGAY Ở TỪNG BÀI trong phiếu, chứ không để HS mò.
    # Khai các bước ở đây; thuyetminh_gate CHẶN dòng band VD của tầng B mà bỏ trống.
    quy_trinh: list[str] = Field(
        default_factory=list,
        description="Các BƯỚC của quy trình giải dạng này, vd ['Bước 1 — đọc giả thiết…', "
                    "'Bước 2 — chọn hệ thức…']; BẮT BUỘC với dòng band VD (tầng B)",
    )
    # Dòng bài tập bắt HS TỰ VIẾT LẠI + GIẢI THÍCH quy trình làm bài (Thầy chốt
    # 30/08/2026) — bắt buộc có ít nhất một dòng như vậy ở phiếu ÔN TẬP CHƯƠNG.
    viet_quy_trinh: bool = Field(
        False, description="Dòng này là bài tập cho HS tự viết lại & giải thích quy trình làm bài"
    )


class SpecPhieu(BaseModel):
    """Một phiếu trong buổi (A = kỹ thuật, B = thực tế…)."""
    code: str = Field(..., description="Mã phiếu: A/B/C/D")
    title: str = Field(..., description="Tên phiếu")
    # SỐ CA (buổi) mà phiếu này trải ra. Mặc định 1 = một phiếu dạy trong một buổi,
    # đúng mô hình cũ. Thầy chốt 16/08/2026: có phiếu cố ý gộp nhiều buổi vào MỘT
    # file (vd chương III lớp 9 tầng B gộp tuần 16+17 thành 1 phiếu 2 ca) — khai
    # `so_ca` để gate nhân quỹ giờ lên, thay vì báo oan "vượt quỹ MỘT BUỔI".
    so_ca: int = Field(1, ge=1, le=6, description="Số ca (buổi) phiếu này trải ra; quỹ giờ ×so_ca")
    # PHÚT KIỂM TRA CHƯƠNG cắt ra từ chính buổi của phiếu (Thầy chốt 26/09/2026: cuối
    # MỖI chương có bài kiểm tra 45′ — buổi cuối chương V lớp 9C = 45′ luyện + 45′ kiểm
    # tra). Quỹ ví dụ/luyện tập/giờ trên lớp co theo phần còn lại; BTVN giữ nguyên.
    kiem_tra_phut: int = Field(0, ge=0, le=180, description="Phút kiểm tra chương trong buổi của phiếu")
    # KHUÔN phiếu (Thầy chốt 10/11/2026), khớp `LessonPackage.khuon`: "chung_minh" ⇒
    # thuyetminh_gate soi tỉ lệ theo `ratio_khuon` của tầng thay cho tỉ lệ chuẩn.
    khuon: str = Field("", description="Khuôn phiếu cho cổng tỉ lệ, vd 'chung_minh'")
    # MIỄN mức SGK ≥20% của tỉ lệ nguồn lớp C (Thầy chốt 17/11/2026, Phiếu 3 ch.VI 9C: tab không có
    # câu SGK nào ở dạng biểu thức không đối xứng). Ghi lí do — rỗng = không miễn.
    mien_sgk: str = Field("", description="Lí do Thầy miễn mức SGK ≥20% cho phiếu này (rỗng = không miễn)")
    rows: list[SpecRow] = Field(default_factory=list)


class ThuyetMinhSpec(BaseModel):
    """Đặc tả 1 buổi học (≥1 phiếu) — hợp đồng số câu + nội dung khung."""
    slug: str
    title: str
    grade: str = Field("lop-9", description="vd lop-9")
    subject: str = Field("dai-so", description="vd dai-so")
    tier: str = Field("C", description="Tầng lớp A/B/C/X")
    tuan: str = Field("", description="vd '10-11'")
    # CHƯƠNG — bắt buộc với tầng B (Thầy chốt 30/08/2026): tỉ lệ NB-TH-VD của tầng B
    # KHÔNG còn cố định mà chọn theo chương (chương có bài VD/VDC trong đề thi hay
    # không). Khai đúng `slug` hoặc `ma` trong config/ban_do_vd_vdc.json; thiếu thì
    # thuyetminh_gate KHÔNG soi được tỉ lệ và sẽ cảnh báo.
    chuong: str = Field(
        "", description="Chương trong ban_do_vd_vdc.json, vd 'chuong-04-he-thuc-luong-tam-giac-vuong' hoặc 'IV'")
    thoiluong: list[str] = Field(
        default_factory=list,
        description="THỜI LƯỢNG đối chiếu SGK/PPCT, vd 'Buổi 1 — Bài 7 + Bài 8: 1 ca'; "
                    "bản mẫu Thầy duyệt (lớp 7) luôn có mục này để thấy lệch bao nhiêu tiết",
    )
    # KIẾN THỨC NỀN — kiến thức lớp dưới phải dùng lại để học nổi chương này (Thầy chốt
    # 14/08/2026). Tách thành KHỐI RIÊNG có tiêu đề chứ không để lẫn trong `kienthuc_nb`:
    # ở chương IV lớp 9 nó là Pythagore + tam giác đồng dạng, trước đây nằm lẫn giữa ~15
    # gạch đầu dòng nên Thầy đọc dễ trôi mất.
    kien_thuc_nen: list[str] = Field(
        default_factory=list,
        description="Kiến thức lớp dưới phải dùng lại, vd 'Định lí Pythagore', 'Tam giác đồng dạng (g.g)'",
    )
    lythuyet: list[str] = Field(default_factory=list, description="Bullet lý thuyết trọng tâm")
    vidu: list[str] = Field(default_factory=list, description="Bullet ví dụ GV làm mẫu")
    dang_vd: list[str] = Field(default_factory=list, description="Các dạng VẬN DỤNG trong đề")
    loisai: list[str] = Field(default_factory=list, description="Lỗi sai thường gặp")
    kienthuc_nb: list[str] = Field(default_factory=list, description="Kiến thức NHẬN BIẾT cần nhớ")
    # Thầy chốt 01/10 (9B) và 07/10/2026 (8B): chương VII KHÔNG kiểm tra riêng mà gộp bài 45′ với
    # chương sau. Khai slug chương có bài kiểm tra gộp thì `check_kiem_tra_chuong` không đòi
    # `kiem_tra_phut` ở phiếu cuối chương này (khối thời lượng vẫn phải ghi rõ kiểm tra chương).
    kiem_tra_gop: str = Field("", description="Slug chương có bài kiểm tra 45′ gộp với chương này")
    # Thầy cho BỎ kiểm tra chương này (15/10/2026: 8B chỉ KT ch.III, IV, VI, VII, IX — ch.I, II, V,
    # VIII, X không còn đất trong tiến độ mới). Trước đó agent phải lách bằng `kiem_tra_gop` giả.
    khong_kiem_tra: bool = Field(False, description="Thầy chốt chương này KHÔNG có kiểm tra chương 45′")
    # LUẬT HÌNH THỨC CÂU + BẢN CHẤT 40-40-20 (Thầy chốt 16/11/2026, AGENTS.md khối đầu file):
    # NB = câu nhỏ gắn đề ⇒ phần lớn NB là 'NB tách TH', mốc 30–40% của quy trình 30/10 không
    # còn đúng. Bật ⇒ `check_nb_theo_ppd` bỏ mốc đó. Khớp `LessonPackage.luat_16_11`.
    luat_16_11: bool = Field(False, description="Chương soạn theo luật hình thức câu 16/11/2026")
    # LUẬT DỰNG PHIẾU 30/11/2026 (docs/luat-dung-phieu.md) — phiếu MỚI bật cờ này. Kéo theo
    # `luat_16_11` (điền khuyết chỉ ở Ví dụ, VD chỉ đề, ẩn nguồn); BỎ tỉ lệ 40-40-20, nhãn §4b,
    # giàn giáo NB và gợi ý bắt buộc ở TH; THÊM thứ tự NB→TH→VD và cấm ý [NB] trong bài TH/VD.
    luat_30_11: bool = Field(False, description="Soạn theo luật dựng phiếu 30/11/2026")

    @model_validator(mode="after")
    def _luat_30_11_keo_theo_16_11(self):
        if self.luat_30_11:
            self.luat_16_11 = True
        return self
    phieu: list[SpecPhieu] = Field(default_factory=list)


# ── Tính toán thời gian / tổng từ tier_spec (renderer dùng) ──────────────────

_SEG_ATTRS = ("vidu", "onclass", "btvn")  # cột có band-rate; lythuyet tính theo vidu-rate


def row_minutes(row: SpecRow, rates: dict) -> dict[str, float]:
    """Phút mỗi đoạn của 1 dòng = số câu × phút/câu(đoạn, band) + số hình HS tự vẽ
    × `draw_minutes` (bài hình vẽ hình tốn thêm — Thầy chốt 2026-07-26).

    Dòng khai `hinh_san` (trắc nghiệm/điền khuyết trên hình vẽ sẵn): band NB tính
    `quick_minutes` (1′/câu — Thầy chốt 2026-07-27), band TH/VD chỉ giảm NỬA rate
    (tự luận điền khuyết vẫn phải tính toán, chỉ đỡ khâu dựng hình).

    Dòng NB khai `khung` (khung bài giải đi thi nhiều dòng) tính `khung_minutes` (3′/thẻ —
    Thầy 04/11/2026: lớp C không kịp làm khung bài giải trong 1′)."""
    ts = load_tier_spec()
    dm = draw_minutes(ts)

    def per_cau(seg: str) -> float:
        if seg in row.phut_so_do:
            return row.phut_so_do[seg]
        rate = rates.get(seg, {}).get(row.band, 0.0)
        if row.khung and row.band == "NB" and seg != "vidu":   # ví dụ = GV giảng
            return rates.get("_khung_minutes", khung_minutes(ts))
        if not row.hinh_san:
            return rate
        return rates.get("_quick_minutes", quick_minutes(ts)) if row.band == "NB" else rate * 0.5

    dm = rates.get("_draw_minutes", dm)
    return {seg: getattr(row, seg) * per_cau(seg) + row.ve_hinh.get(seg, 0) * dm + row.ve_tiep.get(seg, 0)
            for seg in _SEG_ATTRS}


def phieu_band_counts(phieu: SpecPhieu) -> dict[str, dict[str, int]]:
    """Tổng số câu theo {đoạn: {band: count}} của 1 phiếu (để so spec_gate sau)."""
    out = {seg: {b: 0 for b in BANDS} for seg in _SEG_ATTRS}
    for r in phieu.rows:
        for seg in _SEG_ATTRS:
            out[seg][r.band] += getattr(r, seg)
    return out


def phieu_band_minutes(phieu: SpecPhieu, rates: dict) -> dict[str, dict[str, float]]:
    """Phút theo {đoạn: {band: phút}} — ĐÃ gồm phút vẽ hình (`ve_hinh`), cộng vào
    band của chính dòng dạng. Dùng để soi tỉ lệ NB-TH-VD, cho khớp `duration_gate`
    (bên đó phút vẽ hình cũng tính vào band của bài)."""
    out = {seg: {b: 0.0 for b in BANDS} for seg in _SEG_ATTRS}
    for r in phieu.rows:
        m = row_minutes(r, rates)
        for seg in _SEG_ATTRS:
            out[seg][r.band] += m[seg]
    return out


def phieu_totals(phieu: SpecPhieu, rates: dict) -> dict:
    """Tổng số câu + phút mỗi đoạn của phiếu."""
    counts = {seg: 0 for seg in _SEG_ATTRS}
    minutes = {seg: 0.0 for seg in _SEG_ATTRS}
    for r in phieu.rows:
        m = row_minutes(r, rates)
        for seg in _SEG_ATTRS:
            counts[seg] += getattr(r, seg)
            minutes[seg] += m[seg]
    return {"counts": counts, "minutes": minutes}


def rates_for_spec(spec: ThuyetMinhSpec) -> dict:
    """Phút/câu áp cho spec này (theo lớp/môn của spec)."""
    return rates_for(load_tier_spec(), spec.grade, spec.subject, spec.tier)


def he_so_con_lai(session_minutes: float | None, so_ca: int = 1, kiem_tra_phut: int = 0) -> float:
    """Phần buổi CÒN LẠI cho phiếu sau khi cắt giờ kiểm tra chương (1.0 = cả buổi).

    Buổi 90′ cắt 45′ kiểm tra ⇒ 0,5: quỹ ví dụ, luyện tập và giờ trên lớp nhân 0,5.
    Dùng chung cho thuyetminh_gate, duration_gate và dòng "Cân buổi" của PDF."""
    ca = max(1, so_ca or 1)
    if not session_minutes or not kiem_tra_phut:
        return 1.0
    tong = session_minutes * ca
    return max(0.0, (tong - kiem_tra_phut) / tong)


def session_info(spec: ThuyetMinhSpec) -> dict:
    """Thông tin buổi (phút buổi, giải lao, ngân sách) từ tier_spec."""
    block = subject_block(load_tier_spec(), spec.grade, spec.subject)
    return {
        "session_minutes": block.get("session_minutes"),
        "break_minutes": block.get("break_minutes"),
        "budgets": block.get("budgets", {}),
    }
