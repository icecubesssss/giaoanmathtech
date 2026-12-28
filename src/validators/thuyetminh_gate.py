"""thuyetminh_gate — soi GIỜ VÔ LÝ trong phiếu THUYẾT MINH (spec) TRƯỚC khi Thầy chốt.

`duration_gate` chỉ soi phiếu JSON đã điền; còn spec (hợp đồng số câu) trước nay chỉ
có hàm TÍNH giờ (`thuyetminh_spec.phieu_totals`) chứ không có ai gác. Gate này lấp chỗ
đó: dùng ĐÚNG hằng số `config/tier_spec.json` mà duration_gate dùng (budgets / rates /
tier_ratio / tolerance) nên spec và phiếu nhất quán.

Hai mức:
  • errors (CHẶN build): giờ BẤT KHẢ THI / gần như chắc gõ nhầm số — soi TỪNG PHIẾU
      (mỗi phiếu = 1 buổi, khớp duration_gate; unit ≥2 phiếu = ≥2 buổi, KHÔNG cộng dồn):
      giờ trên lớp một phiếu > quỹ buổi (session − break); một dạng nuốt cả quỹ
      onclass; band VDC ở tầng cấm VDC; phiếu rỗng giờ.
  • warnings (KHÔNG chặn): mất cân — lệch quỹ/tỉ lệ quá ±tol, BTVN hụt quỹ.

Tầng chưa chốt tỉ lệ (X chuyên) hoặc (lớp, môn) chưa có rate card → bỏ qua êm.
"""
from __future__ import annotations

import re

from src.schema.thuyetminh_spec import (
    META_MARK_BEGIN,
    META_MARK_END,
    ThuyetMinhSpec,
    phieu_band_minutes,
    phieu_totals,
    rates_for_spec,
    he_so_con_lai,
    row_minutes,
    session_info,
)
from src.schema.exam_bank import lookup as bank_lookup
from src.schema.tier_spec import (
    BANDS, chuong_co_vd, gop_vd_vdc, load_tier_spec, so_ca_yeu_cau, subject_block,
    khuon_ratio, tier_ratio,
)

# Một dạng (row) chiếm quá tỉ lệ này của quỹ onclass cả buổi ⇒ nghi gõ nhầm số câu.
_ROW_HOG_FRAC = 0.60
_BAND_RANK = {b: i for i, b in enumerate(BANDS)}


def _source_ref_band_warnings(spec_rows, tag: str) -> list[str]:
    """Cảnh báo khi source_refs trỏ câu bank lệch band ≥2 mức so với band row khai
    (vd row 'NB' nhưng trỏ câu 'VDC'). An toàn: bỏ qua id không khớp/không có band."""
    warns: list[str] = []
    for i, r in enumerate(spec_rows):
        refs = getattr(r, "source_refs", None) or []
        if not refs:
            continue
        # Dòng loại "… tách …" / "… ghép bài" CỐ Ý trỏ về bài GỐC khó hơn: 'NB tách TH'
        # là bước đệm cắt ra từ chính bài TH/VD đó, nên lệch band là ĐÚNG chứ không sai.
        # Không bỏ qua thì mỗi phiếu dựng theo §4b đều kêu oan hàng loạt.
        lab = (getattr(r, "loai", "") or "").strip()
        if "tách" in lab or "ghép" in lab:
            continue
        for cid, rec in bank_lookup(refs):
            cb = rec.get("band")
            if cb not in _BAND_RANK:
                continue
            if abs(_BAND_RANK[cb] - _BAND_RANK[r.band]) >= 2:
                warns.append(
                    f"thuyetminh: {tag} dạng [{i}] khai band {r.band} nhưng source_refs "
                    f"'{cid}' là band {cb} (lệch ≥2 mức) — soát lại band/nguồn.")
    return warns


def check_thuyetminh(spec: ThuyetMinhSpec) -> tuple[list[str], list[str]]:
    """Trả (errors, warnings). errors CHẶN build; warnings chỉ cảnh báo.

    Tầng/lớp chưa có chuẩn giờ ⇒ bỏ phần soi GIỜ, nhưng vẫn soi phần NỘI DUNG
    (§4b, giàn giáo, nguồn câu) — xem _noi_dung_warnings."""
    # Soi NỘI DUNG trước và LUÔN LUÔN chạy. Trước 14/08/2026 mấy cổng này nằm sau
    # `return [], []` ở dưới nên hễ (lớp, môn, tầng) chưa có trong tier_spec là im
    # hoàn toàn — chính vì vậy bản mẫu chương IV lớp 7 tầng C (tier_spec chỉ có tầng B)
    # đi qua mà KHÔNG một cổng nào lên tiếng.
    noi_dung = _noi_dung_errors(spec)
    ppd_loi, ppd_canh_bao = check_nb_theo_ppd(spec)
    noi_dung += ppd_loi
    bg_loi, bg_canh_bao = check_bai_goc(spec)
    noi_dung += bg_loi
    ppd_canh_bao = ppd_canh_bao + _bank_canh_bao(spec) + check_ti_le_nguon(spec) + bg_canh_bao

    try:
        ts = load_tier_spec()
        block = subject_block(ts, spec.grade, spec.subject)
        rates = rates_for_spec(spec)
        ratio_target = tier_ratio(ts, spec.grade, spec.subject, spec.tier, spec.chuong)
    except KeyError:
        return noi_dung, [
            f"thuyetminh: CHƯA có chuẩn giờ cho {spec.grade}/{spec.subject} tầng "
            f"{spec.tier} trong tier_spec.json — ĐÃ BỎ QUA toàn bộ cổng giờ/tỉ lệ "
            f"(quỹ buổi, tỉ lệ NB-TH-VD). Thêm tầng vào tier_spec để được soi."] + ppd_canh_bao

    info = session_info(spec)
    session = info.get("session_minutes") or 0
    brk = info.get("break_minutes") or 0
    budgets = info.get("budgets", {})
    budget_tol = block.get("budget_tol", 0.10)
    ratio_tol = block.get("ratio_tol", 5.0)

    # Quỹ giờ được nhân theo `so_ca` của TỪNG phiếu ngay trong vòng lặp dưới.
    tier_block = block.get("tiers", {}).get(spec.tier, {})
    # Tầng GỘP VD+VDC (tầng B từ 30/08/2026) có ratio VDC = 0 vì VDC nằm chung khối
    # 55% với VD — KHÔNG phải là "cấm VDC". Cấm hay không đọc ở `max_level`.
    gop = gop_vd_vdc(ts, spec.grade, spec.subject, spec.tier)
    ca_yeu_cau = so_ca_yeu_cau(ts, spec.grade, spec.subject, spec.tier, spec.chuong)
    vdc_allowed = tier_block.get("max_level", 4) >= 4 and (
        gop or bool(ratio_target and ratio_target.get("VDC", 0) > 0))

    errors: list[str] = []
    warnings: list[str] = list(ppd_canh_bao)

    # Tầng chọn tỉ lệ THEO CHƯƠNG (tầng B từ 30/08/2026): không tra ra tỉ lệ thì nói rõ
    # vì sao, thay vì im lặng bỏ cổng tỉ lệ như trước.
    if tier_block.get("ratio_variants") and ratio_target is None:
        co_vd = chuong_co_vd(spec.grade, spec.chuong)
        if not spec.chuong:
            warnings.append(
                f"thuyetminh: tầng {spec.tier} chọn tỉ lệ THEO CHƯƠNG nhưng spec chưa khai "
                f"`chuong` — ĐÃ BỎ cổng tỉ lệ NB-TH-VD. Thêm `\"chuong\": \"<slug>\"` "
                f"(xem config/ban_do_vd_vdc.json).")
        elif co_vd is None:
            warnings.append(
                f"thuyetminh: không tìm thấy chương '{spec.chuong}' của {spec.grade} trong "
                f"config/ban_do_vd_vdc.json — ĐÃ BỎ cổng tỉ lệ NB-TH-VD.")
        else:
            warnings.append(
                f"thuyetminh: chương '{spec.chuong}' ({spec.grade}) trong ban_do_vd_vdc.json "
                f"còn để 'bien' — THẦY CHƯA CHỐT có bài VD/VDC trong đề hay không, nên chưa "
                f"soi được tỉ lệ. Chốt xong hãy soạn phiếu chương này.")

    # Budget + tỉ lệ áp cho TỪNG PHIẾU — mỗi phiếu = 1 BUỔI (khớp duration_gate;
    # unit nhiều tuần như tuần 6-7 hay [C]tuần 10-11 có ≥2 phiếu = ≥2 buổi, KHÔNG cộng dồn).
    def _budget_warn(tag: str, label: str, total: float, budget: float):
        if budget and abs(total - budget) > budget * budget_tol:
            warnings.append(
                f"thuyetminh: {tag} {label} {total:.0f}′ lệch quỹ {budget:.0f}′ "
                f"quá ±{budget_tol*100:.0f}%.")

    for p in spec.phieu:
        # Phiếu cố ý trải nhiều CA (vd 1 phiếu dày dạy trong 2 buổi) thì quỹ giờ nhân
        # lên bấy nhiêu — không thì mọi phiếu ≥2 ca đều bị chặn oan "vượt quỹ MỘT BUỔI".
        ca = max(1, getattr(p, "so_ca", 1) or 1)
        # Buổi có KIỂM TRA CHƯƠNG thì quỹ dạy chỉ còn phần còn lại (buổi 90′ − 45′ ⇒ ×0,5).
        kt = getattr(p, "kiem_tra_phut", 0) or 0
        f = he_so_con_lai(session, ca, kt)
        onclass_budget = budgets.get("onclass", 0.0) * ca * f
        vidu_budget = budgets.get("vidu", 0.0) * ca * f
        btvn_budget = budgets.get("btvn", 0.0) * ca
        usable = ((session - brk) * ca * f) if session else 0

        tag = (f"phiếu {p.code}" + (f" ({ca} ca)" if ca > 1 else "")
               + (f" (còn {session * ca - kt}′ sau {kt}′ kiểm tra)" if kt and session else ""))

        # (E) GỘP PHIẾU (anh An chốt 30/08/2026): chương KHÔNG có VD-VDC thì hai buổi
        # dùng CHUNG một phiếu (so_ca = 2); chương có VD-VDC thì một phiếu một buổi.
        # Chương có SỐ CA LẺ (vd 5 ca) thì gộp đôi xong còn dư đúng một ca: cho phiếu
        # CUỐI khai `so_ca: 1` (thường là ca ôn tập + kiểm tra chương) — 08/10/2026.
        tong_ca = sum(max(1, getattr(q, "so_ca", 1) or 1) for q in spec.phieu)
        le_cuoi = (ca_yeu_cau == 2 and ca == 1 and len(spec.phieu) > 1 and p is spec.phieu[-1] and tong_ca % 2 == 1)
        if ca_yeu_cau and ca != ca_yeu_cau and not le_cuoi:
            errors.append(
                f"thuyetminh: {tag} khai `so_ca` = {ca} nhưng chương '{spec.chuong}' "
                + ("KHÔNG có bài VD-VDC trong đề nên phải GỘP 2 PHIẾU THÀNH 1 "
                   "(`so_ca: 2`, mỗi buổi gánh 15% NB + 35% TH)"
                   if ca_yeu_cau == 2 else
                   "CÓ bài VD-VDC nên mỗi phiếu chỉ một buổi (`so_ca: 1`)")
                + " — anh An chốt 30/08/2026.")
        m = phieu_totals(p, rates)["minutes"]
        on_min = m.get("onclass", 0.0)
        btvn_min = m.get("btvn", 0.0)
        # GV giảng = LÝ THUYẾT + ví dụ, đúng như dòng "Cân buổi" in trên PDF. Trước
        # 14/08/2026 chỉ so phần ví dụ nên phiếu chất 21′ lý thuyết vẫn qua cổng êm,
        # còn PDF thì hiện "GV giảng ≈46′ (quỹ 25′)" — Thầy đọc thấy vô lý mà gate im.
        lt_min = sum(r.lythuyet * rates.get("vidu", {}).get(r.band, 0.0) for r in p.rows)
        vidu_min = m.get("vidu", 0.0) + lt_min

        # (E) phiếu rỗng giờ — không có gì để dạy/làm
        if on_min == 0 and vidu_min == 0:
            errors.append(f"thuyetminh: {tag} RỖNG GIỜ — không có ví dụ lẫn bài luyện tập trên lớp.")
            continue

        # (W) CHƯƠNG KHÔNG CÓ VD-VDC: phần NB phải là ~5 DẠNG, MỖI DẠNG 2 CÂU (Thầy
        # chốt 30/08/2026 — đây là ràng buộc CỨNG, tỉ lệ 30% chỉ để tham chiếu).
        #
        # 07/09/2026 — số câu ĐÍCH nay CO GIÃN THEO QUỸ của chính phiếu, không còn
        # đóng cứng ở 10. Con số "5 dạng × 2 câu = 10 câu" Thầy chốt là cho buổi có
        # quỹ onclass 60′ (lớp 8 hình học): 30% × 60′ ÷ 1,5′ = 12 câu ≈ 10. Phiếu
        # lớp 9 đại số GỘP 2 CA có quỹ 240′ nên cùng tỉ lệ 30% ra 48 câu — giữ số 10
        # thì phần NB chỉ còn 6% quỹ và cổng tỉ lệ bên cạnh lại kêu lệch 24 điểm %.
        # Ràng buộc "2–3 câu mỗi dạng" (AGENTS §9: tối đa 3 câu NB một dạng) được
        # giữ nguyên và chính là cái sinh ra khoảng 4–6 dạng khi đích là 12 câu.
        if gop and ratio_target and not ratio_target.get("VD"):
            nb = [r for r in p.rows if r.band == "NB" and r.onclass]
            so_cau = sum(r.onclass for r in nb)
            rate_nb = rates.get("onclass", {}).get("NB", 0.0)
            dich = round(onclass_budget * ratio_target["NB"] / 100 / rate_nb) if rate_nb else 0
            if dich:
                lo_dang, hi_dang = -(-dich // 3), -(-dich // 2)   # 2–3 câu mỗi dạng
                if not (lo_dang <= len(nb) <= hi_dang):
                    warnings.append(
                        f"thuyetminh: {tag} phần NHẬN BIẾT có {len(nb)} dạng — chương không "
                        f"có VD-VDC thì mỗi dạng 2–3 câu, tức {lo_dang}–{hi_dang} dạng cho "
                        f"{dich} câu (Thầy chốt 30/08/2026: buổi 60′ là ~5 dạng).")
                if abs(so_cau - dich) > dich * 0.25:
                    warnings.append(
                        f"thuyetminh: {tag} phần NHẬN BIẾT có {so_cau} câu trên lớp — đích "
                        f"là {dich} câu ({ratio_target['NB']}% × quỹ {onclass_budget:.0f}′ "
                        f"÷ {rate_nb:g}′/câu), lệch quá ±25% (Thầy chốt 30/08/2026: số câu "
                        f"NB là ràng buộc CỨNG).")

        # QUY TRÌNH GIẢI BÀI (Thầy chốt 30/08/2026). CHẶN CỨNG với spec đã chuyển sang
        # luật mới (khai `chuong` và tra ra tỉ lệ); spec CŨ chưa khai chương thì chỉ
        # CẢNH BÁO — không tự ý đánh trượt hàng chục phiếu Thầy đã duyệt trước đó.
        if gop:
            theo_luat_moi = ratio_target is not None
            ghi = errors.append if theo_luat_moi else warnings.append
            duoi = "" if theo_luat_moi else " (spec chưa chuyển sang luật mới nên chỉ cảnh báo)"
            thieu = [i for i, r in enumerate(p.rows)
                     if r.band == "VD" and not r.quy_trinh]
            if thieu:
                ghi(f"thuyetminh: {tag} dạng VẬN DỤNG ở dòng {thieu} chưa khai `quy_trinh` — "
                    f"Thầy chốt 30/08/2026: mọi dạng VD (không phải VDC) phải in QUY TRÌNH "
                    f"GIẢI BÀI ngay tại từng bài trong phiếu.{duoi}")
            # Phiếu ÔN TẬP CHƯƠNG phải có bài bắt HS tự viết lại & giải thích quy trình.
            ten = (p.title or "").lower()
            la_on_tap = any(k in ten for k in ("ôn tập", "on tap", "cuối chương",
                                               "cuoi chuong", "luyện tập chung"))
            if la_on_tap and not any(r.viet_quy_trinh for r in p.rows):
                ghi(f"thuyetminh: {tag} là phiếu ÔN TẬP CHƯƠNG nhưng chưa có dòng nào khai "
                    f"`viet_quy_trinh: true` — Thầy chốt 30/08/2026: phần ôn tập chương phải "
                    f"có bài cho HS tự VIẾT LẠI và GIẢI THÍCH quy trình làm bài.{duoi}")

        # (E) một DẠNG nuốt quá nửa quỹ onclass ⇒ gần như chắc gõ nhầm số câu
        if onclass_budget:
            for i, r in enumerate(p.rows):
                rm = row_minutes(r, rates).get("onclass", 0.0)
                # 1 câu thì không thể gõ nhầm số câu: buổi ôn 45′ + kiểm tra, một bài VD HS tự vẽ
                # hình đã 21′/28′ (Thầy 16/12/2026). Quá giờ cả buổi vẫn bị chặn ở dưới.
                if r.onclass > 1 and rm > onclass_budget * _ROW_HOG_FRAC:
                    errors.append(
                        f"thuyetminh: {tag} dạng [{i}] '{r.dang[:40]}' chiếm {rm:.0f}′ "
                        f"= {rm/onclass_budget*100:.0f}% quỹ onclass {onclass_budget:.0f}′ "
                        f"(onclass={r.onclass} câu) — nghi gõ nhầm số câu.")

        # Luật 30/11: ví dụ ưu tiên cho VD — mỗi dạng VD phải có ví dụ (TH thì tuỳ).
        if spec.luat_30_11:
            thieu_vd = [i for i, r in enumerate(p.rows)
                        if r.band == "VD" and r.onclass and not r.vidu]
            if thieu_vd:
                warnings.append(f"thuyetminh: {tag} dạng VẬN DỤNG ở dòng {thieu_vd} chưa có ví dụ "
                                f"(`vidu`) — luật 30/11: VD phải có ví dụ GV làm mẫu.")

        # (W) source_refs trỏ câu bank lệch band so với row khai
        warnings.extend(_source_ref_band_warnings(p.rows, tag))

        # (E) band VDC ở tầng cấm VDC
        if not vdc_allowed:
            vdc_rows = [i for i, r in enumerate(p.rows) if r.band == "VDC"]
            if vdc_rows:
                errors.append(
                    f"thuyetminh: {tag} có dạng VDC (row {vdc_rows}) nhưng tầng {spec.tier} "
                    f"({spec.grade}/{spec.subject}) KHÔNG cho VDC — bỏ hoặc hạ band.")

        # (W) tỉ lệ NB-TH-VD(-VDC) trên lớp lệch chuẩn tầng
        # Thầy chốt 10/11/2026: buổi có kiểm tra chương (`kt`) không soi tỉ lệ; phiếu khai
        # `khuon` (vd "chung_minh") soi theo `ratio_khuon` của tầng thay tỉ lệ chuẩn.
        if ratio_target and on_min > 0 and not kt:   # luật 30/11: vẫn soi, là MỐC (Thầy 01/12/2026)
            band_min = dict(phieu_band_minutes(p, rates)["onclass"])   # gồm cả phút vẽ hình
            muc = dict(khuon_ratio(ts, spec.grade, spec.subject, spec.tier,
                                   getattr(p, "khuon", "")) or ratio_target)
            if gop:      # Thầy chốt 30/08/2026: VD và VDC là MỘT khối, soi tổng
                band_min["VD"] = band_min.get("VD", 0.0) + band_min.pop("VDC", 0.0)
                # Gộp PHÚT thì phải gộp cả ĐÍCH: từ 04/09/2026 `tier_ratio` tách khối
                # 55% thành VD 35 + VDC 20 theo tần suất chương, nên đích chưa gộp là
                # sai mốc — chương nhóm cao nào cũng bị kêu oan.
                muc["VD"] = muc.get("VD", 0) + muc.pop("VDC", 0)
            for band, target in muc.items():
                share = band_min.get(band, 0.0) / on_min * 100
                if target == 0 and band_min.get(band, 0.0) == 0:
                    continue
                if abs(share - target) > ratio_tol:
                    ten = "VD+VDC" if (gop and band == "VD") else band
                    # Luật 16/11/2026: phiếu cố ý không VD soi 40-60-0 (ratio_khuon "khong_vd").
                    goi_y = (" Phiếu cố ý không VD (luật 16/11: 32 NB + 12 TH) ⇒ khai "
                             "`khuon: \"khong_vd\"`."
                             if spec.luat_16_11 and not getattr(p, "khuon", "")
                             and not any(r.band in ("VD", "VDC") and r.onclass for r in p.rows)
                             else "")
                    warnings.append(
                        f"thuyetminh: {tag} tỉ lệ {ten} = {share:.0f}% lệch chuẩn {target:.0f}% "
                        f"quá ±{ratio_tol:.0f} điểm (tier_spec {spec.tier}).{goi_y}"
                        + (" Tỉ lệ là mốc, không cố định: lệch vì bài thì ghi lý do."
                           if spec.luat_30_11 else ""))

        # (E) phiếu (1 buổi) vượt quỹ giờ trên lớp
        on_class = vidu_min + on_min
        if usable and on_class > usable * (1 + budget_tol):
            errors.append(
                f"thuyetminh: {tag} giờ TRÊN LỚP {on_class:.0f}′ (ví dụ {vidu_min:.0f}′ + "
                f"luyện tập {on_min:.0f}′) VƯỢT quỹ {'MỘT BUỔI' if ca == 1 else f'{ca} BUỔI'} "
                f"{usable:.0f}′ ({ca}×({session}′ − giải lao {brk}′)"
                f"{f' − {kt}′ kiểm tra' if kt else ''}) quá "
                f"±{budget_tol*100:.0f}% — không dạy kịp.")

        # (W) lệch quỹ phiếu (vidu / onclass / btvn-hụt)
        _budget_warn(tag, "ví dụ GV giảng", vidu_min, vidu_budget)
        _budget_warn(tag, "luyện tập trên lớp", on_min, onclass_budget)
        if btvn_budget and btvn_min < btvn_budget * (1 - budget_tol):
            warnings.append(
                f"thuyetminh: {tag} BTVN {btvn_min:.0f}′ HỤT quỹ {btvn_budget:.0f}′ "
                f"(>{budget_tol*100:.0f}%) — BTVN nên thừa hơn thiếu.")

    errors += noi_dung
    return errors, warnings


# ── Giàn giáo NB bắt buộc + nguồn câu (Thầy chốt 14/08/2026) ────────────────
# Rút từ BẢN MẪU ĐÃ DUYỆT: thuyết minh chương IV lớp 7 tầng C (6 phiếu).
#   • "Vẽ hình từ giả thiết + đánh dấu dữ kiện": có ở 6/6 phiếu — dạng NB này không
#     dạy thêm kiến thức, nó gác khâu HS hay mất điểm nhất là dựng hình.
#   • "Điền khuyết bài giải/chứng minh mẫu": bản mẫu mới có ở 3/6 phiếu, nhưng Thầy
#     chốt BẮT BUỘC cả hai ⇒ 3 phiếu kia coi như còn sót.
# Nhận dạng theo TỪ KHOÁ trong `dang` vì đó đúng là ngôn ngữ bản mẫu đang dùng.
# Giàn giáo "vẽ hình" chỉ bắt buộc với môn HÌNH — phiếu đại số không có hình để vẽ.
_SUBJ_CAN_HINH = ("hinh-hoc",)
# Loại §4b DUY NHẤT được phép tự soạn (Thầy chốt: "NB lẻ dạng lý thuyết thì được,
# còn lại thì nghiêm cấm bịa, phải trích dẫn ngay trong phiếu thuyết minh").
LOAI_MIEN_TRICH_DAN = "NB lẻ LT"


def check_scaffold_rails(spec: ThuyetMinhSpec) -> list[str]:
    """Mỗi phiếu phải có ĐỦ hai giàn giáo NB: 've-hinh' (môn hình) và 'dien-khuyet'.
    Khai bằng trường `gian_giao` của dòng, không dò từ khoá."""
    out: list[str] = []
    can_hinh = spec.subject in _SUBJ_CAN_HINH
    for p in spec.phieu:
        co = {r.gian_giao for r in p.rows if r.band == "NB"}
        if any(r.phut_so_do for r in p.rows):   # sơ đồ ngược cũng là giàn giáo điền khuyết (Thầy 05/11/2026)
            co.add("dien-khuyet")
        if any(r.phut_so_do and r.ve_tiep for r in p.rows):   # HS vẽ tiếp hình nền của chính bài có sơ đồ
            co.add("ve-hinh")
        # Luật 16/11/2026 (AGENTS.md "LUẬT HÌNH THỨC CÂU"): phiếu áp luật 16/11 (hoặc Đại số) chỉ
        # điền khuyết trong Ví dụ, không còn dòng NB khung điền khuyết ở bài tập ⇒ ví dụ GV làm mẫu
        # là giàn giáo điền khuyết.
        if (spec.subject == "dai-so" or spec.luat_16_11) and any(r.vidu for r in p.rows):
            co.add("dien-khuyet")
        thieu = []
        if can_hinh and "ve-hinh" not in co:
            thieu.append("'ve-hinh' (vẽ hình từ giả thiết + đánh dấu dữ kiện)")
        if "dien-khuyet" not in co:
            thieu.append("'dien-khuyet' (điền khuyết bài giải/chứng minh mẫu)")
        if thieu:
            out.append(
                f"thuyetminh: phiếu {p.code} THIẾU giàn giáo NB bắt buộc: "
                f"{' và '.join(thieu)} — mỗi phiếu phải có đủ (bản mẫu lớp 7 chương IV). "
                f"Khai bằng trường `gian_giao` ở dòng NB tương ứng.")
    return out


def check_source_refs(spec: ThuyetMinhSpec) -> list[str]:
    """KHÔNG BỊA ĐỀ: mọi dòng phải trỏ nguồn, TRỪ dòng loại 'NB lẻ LT' (câu hỏi thẳng
    lý thuyết vừa học — được tự soạn).

    Dòng 'NB tách TH' / 'TH tách VD' / '… ghép bài' thì trỏ chính BÀI GỐC mà nó cắt
    bước ra hoặc là một ý của nó."""
    out: list[str] = []
    for p in spec.phieu:
        # Dòng `viet_quy_trinh` (HS tự viết lại & giải thích quy trình — Thầy chốt
        # 30/08/2026) KHÔNG phải bài toán bốc từ đề nên không có nguồn để trỏ.
        thieu = [f"{r.band}{i}" for i, r in enumerate(p.rows, 1)
                 if not r.source_refs and not r.viet_quy_trinh
                 and (r.loai or "").strip() != LOAI_MIEN_TRICH_DAN
                 # Luật 30/11: câu NB hỏi kiến thức được tự soạn.
                 and not (spec.luat_30_11 and r.band == "NB")]
        if thieu:
            out.append(
                f"thuyetminh: phiếu {p.code} — {len(thieu)}/{len(p.rows)} dòng BỊA ĐỀ "
                f"(chưa trỏ nguồn `source_refs`, mà loại không phải "
                f"'{LOAI_MIEN_TRICH_DAN}'): {', '.join(thieu[:8])}"
                + (" …" if len(thieu) > 8 else ""))
    return out


TU_SOAN_NB = "tu-soan-"


def check_nguon_sheet(spec: ThuyetMinhSpec) -> list[str]:
    """CHỈ BỐC BÀI TỪ SHEET PHÂN DẠNG (Thầy chốt 22/10/2026): chương nào đã có tab phân
    dạng (snapshot `inputs/refs/ngan-hang-sheet/<grade>/<subject>/chuong-NN.json`) thì
    MỌI `source_refs` phải là Mã câu của tab đó (được trỏ một ý: '<mã>.b' / '<mã>b').
    Chương chưa có tab ⇒ im (spec cũ không vỡ); xem scripts/ngan_hang_sheet.py."""
    from src.schema import ngan_hang_sheet as nhs
    so = nhs.chuong_of_slug(spec.slug) or nhs.chuong_of_slug(getattr(spec, "chuong", ""))
    snap = nhs.load(spec.grade, spec.subject, so) if so else None
    if not snap:
        return []
    idx = nhs.index(snap)
    out: list[str] = []
    # Cổng chất lượng tab (03/11/2026): tab còn lỗi chép đề thì chưa được bốc bài.
    from src.validators.bank_gate import check_bank
    loi_tab, _ = check_bank(snap)
    out += [f"thuyetminh: {x}" for x in loi_tab]
    for p in spec.phieu:
        # Luật 30/11 §2 + Thầy 01/12/2026: câu NB là câu NHẮC KIẾN THỨC tổng quát, được tự soạn
        # (kiến thức lớp 7, 8 không có trong tab chương) ⇒ dòng NB khai mã `tu-soan-…` được qua.
        # TH/VD vẫn bắt buộc bốc từ tab.
        ngoai = [f"{r.band}{i}:{ref}" for i, r in enumerate(p.rows, 1)
                 for ref in (r.source_refs or []) if nhs.resolve(ref, idx) is None
                 and not (r.band == "NB" and ref.startswith(TU_SOAN_NB))]
        if ngoai:
            out.append(
                f"thuyetminh: phiếu {p.code} — {len(ngoai)} source_refs KHÔNG có trong tab "
                f"'{snap.get('tab')}' (chỉ được bốc bài từ sheet phân dạng): "
                f"{', '.join(ngoai[:6])}" + (" …" if len(ngoai) > 6 else ""))
    return out


def _bank_canh_bao(spec: ThuyetMinhSpec) -> list[str]:
    """Cảnh báo chất lượng tab phân dạng của chương (đề trùng, mức/phút để mặc định,
    cột Phân loại câu trống) — xem src/validators/bank_gate.py. Chương chưa có tab ⇒ im."""
    from src.schema import ngan_hang_sheet as nhs
    from src.validators.bank_gate import check_bank
    so = nhs.chuong_of_slug(spec.slug) or nhs.chuong_of_slug(getattr(spec, "chuong", ""))
    snap = nhs.load(spec.grade, spec.subject, so) if so else None
    if not snap:
        return []
    return [f"thuyetminh: {x}" for x in check_bank(snap)[1]]


# ── BÀI GỐC + TRẠNG THÁI trên tab (Thầy chốt 03/11/2026, mục 7 sheet quy chuẩn) ────
_LOAI_TACH = ("tách", "ghép")  # dòng cắt bước / ghép ý: được trỏ chung bài gốc với dòng chính


def check_bai_goc(spec: ThuyetMinhSpec) -> tuple[list[str], list[str]]:
    """LỖI: bốc câu đã ghi 'Bỏ' ở cột Trạng thái. CẢNH BÁO: trong một phiếu, hai dòng
    chính (không phải dòng tách/ghép) bốc cùng một bài gốc — mỗi bài gốc chỉ bốc MỘT dòng."""
    from src.schema import ngan_hang_sheet as nhs
    so = nhs.chuong_of_slug(spec.slug) or nhs.chuong_of_slug(getattr(spec, "chuong", ""))
    snap = nhs.load(spec.grade, spec.subject, so) if so else None
    if not snap:
        return [], []
    idx = nhs.index(snap)
    loi: list[str] = []
    canh_bao: list[str] = []
    for p in spec.phieu:
        bo: list[str] = []
        goc_dong: dict[str, set[int]] = {}
        for i, r in enumerate(p.rows, 1):
            tach = any(k in (r.loai or "").lower() for k in _LOAI_TACH)
            for ref in r.source_refs or []:
                hit = nhs.resolve(ref, idx)
                if not hit:
                    continue
                if (hit.get("trang_thai") or "").strip().lower().startswith("bỏ"):
                    bo.append(f"{r.band}{i}:{ref}")
                if not tach:
                    goc_dong.setdefault(hit.get("ma_goc") or hit["ma"], set()).add(i)
        if bo:
            loi.append(f"thuyetminh: phiếu {p.code} bốc câu đã ghi 'Bỏ' trên tab: "
                       f"{', '.join(bo[:6])}" + (" …" if len(bo) > 6 else ""))
        hai = [g for g, ds in goc_dong.items() if len(ds) > 1]
        if hai:
            canh_bao.append(f"thuyetminh: phiếu {p.code} bốc nhiều dòng của cùng bài gốc "
                            f"{', '.join(hai[:5])} — mỗi bài gốc chỉ bốc một dòng (bốc liền mạch).")
    return loi, canh_bao


# ── TỈ LỆ NGUỒN lớp C THCS (Thầy chốt 03/11/2026, mục 5 sheet quy chuẩn) ──────────
# Tính theo BÀI GỐC (câu NB tách từ bài đề thi vẫn là đề thi), chỉ câu TRÊN LỚP.
NGUON_LOP_C = {"de_thi": 0.50, "sgk": 0.20, "stk_toi_da": 0.30}
SO_BAI_GOC_TOI_THIEU = 5  # phiếu ít bài gốc quá thì tỉ lệ không có nghĩa


def check_ti_le_nguon(spec: ThuyetMinhSpec) -> list[str]:
    """Cảnh báo phiếu lớp C THCS lệch tỉ lệ nguồn: đề thi ≥50% · SGK ≥20% · STK ≤30%."""
    from src.schema import ngan_hang_sheet as nhs
    if (spec.tier or "").upper() != "C" or spec.grade not in ("lop-6", "lop-7", "lop-8", "lop-9"):
        return []
    so = nhs.chuong_of_slug(spec.slug) or nhs.chuong_of_slug(getattr(spec, "chuong", ""))
    snap = nhs.load(spec.grade, spec.subject, so) if so else None
    if not snap:
        return []
    idx = nhs.index(snap)
    out: list[str] = []
    for p in spec.phieu:
        goc: dict[str, int] = {}
        for r in p.rows:
            if not r.onclass:
                continue
            for ref in r.source_refs or []:
                hit = nhs.resolve(ref, idx)
                if hit:
                    goc[hit["ma"]] = nhs.uu_so(hit.get("uu", ""))
        n = len(goc)
        if n < SO_BAI_GOC_TOI_THIEU:
            continue
        de = sum(1 for u in goc.values() if u == 1) / n
        sgk = sum(1 for u in goc.values() if u == 2) / n
        stk = 1 - de - sgk
        lech = []
        if de < NGUON_LOP_C["de_thi"]:
            lech.append(f"đề thi {de:.0%} < 50%")
        if sgk < NGUON_LOP_C["sgk"] and not (p.mien_sgk or "").strip():
            lech.append(f"SGK {sgk:.0%} < 20%")
        if stk > NGUON_LOP_C["stk_toi_da"]:
            lech.append(f"sách tham khảo {stk:.0%} > 30%")
        if lech:
            out.append(f"thuyetminh: phiếu {p.code} — tỉ lệ nguồn lớp C lệch ({n} bài gốc trên lớp): "
                       f"{'; '.join(lech)} (chuẩn: đề thi ≥50% · SGK ≥20% · STK ≤30%).")
    return out


def check_chuong_level(spec: ThuyetMinhSpec) -> list[str]:
    """Thầy chốt 14/08/2026: TỪ GIỜ CHỈ LÀM THUYẾT MINH CẤP CHƯƠNG, mọi khối.
    Nhận biết qua slug/tiêu đề có chữ 'chuong'/'chương' (spec theo tuần thì không)."""
    dau = f"{spec.slug} {spec.title}".lower()
    if "chuong" in dau or "chương" in dau:
        return []
    return [f"thuyetminh: spec '{spec.slug}' KHÔNG phải cấp CHƯƠNG — từ 14/08/2026 chỉ "
            f"làm thuyết minh cấp chương (mọi khối). Gộp các buổi của cả chương vào "
            f"MỘT spec, mỗi buổi là một phiếu."]


# ── KIỂM TRA CHƯƠNG 45′ — LUẬT CỨNG (Thầy chốt 26/09/2026) ───────────────────
# Góp ý chương V lớp 9C: *"Thời gian ca này là 45p + 45p kiểm tra"*, rồi Thầy chốt
# *"thêm luật cứng là sẽ có kiểm tra chương 45 phút cuối mỗi chương"*. Trước đó không
# spec nào chừa giờ kiểm tra — buổi cuối chương soạn đủ 90′ phiếu, dạy thật thì mất
# nửa buổi cho bài kiểm tra.
KIEM_TRA_CHUONG_PHUT = 45
# Spec có từ ngần này phiếu trở lên là kế hoạch CẢ CHƯƠNG (spec theo tuần có 1–2 phiếu).
SO_PHIEU_CAP_CHUONG = 3


def check_kiem_tra_chuong(spec: ThuyetMinhSpec) -> list[str]:
    """Spec cả chương phải chừa ≥45′ kiểm tra chương ở PHIẾU CUỐI (`kiem_tra_phut`)
    và dòng thời lượng của buổi đó phải ghi rõ bài kiểm tra."""
    phieu = [p for p in spec.phieu if p.rows]
    if len(phieu) < SO_PHIEU_CAP_CHUONG or getattr(spec, "khong_kiem_tra", False):
        return []
    cuoi = phieu[-1]
    out: list[str] = []
    gop = (getattr(spec, "kiem_tra_gop", "") or "").strip()
    # KT không bắt buộc ở phiếu CUỐI: tiến độ 2026-2027 (Thầy chốt 15/09) có chương đặt
    # "Luyện tập chương + KT" giữa chương rồi mới tới các ca luyện dạng mượn ca Hình
    # (vd lớp 6C ch.I: KT tuần 8, luyện dạng tuần 12-13) — 15/10/2026.
    co_kt = any((getattr(p, "kiem_tra_phut", 0) or 0) >= KIEM_TRA_CHUONG_PHUT for p in phieu)
    if not gop and not co_kt:
        out.append(
            f"thuyetminh: THIẾU KIỂM TRA CHƯƠNG — phiếu của buổi luyện tập chương (thường là phiếu cuối, {cuoi.code}) phải khai "
            f"`kiem_tra_phut: {KIEM_TRA_CHUONG_PHUT}` (Thầy chốt 26/09/2026: cuối MỖI chương "
            f"có bài kiểm tra {KIEM_TRA_CHUONG_PHUT} phút, buổi đó chỉ còn phần còn lại cho "
            f"phiếu). Kèm `de-kiem-tra.json` cạnh thuyết minh để chốt ma trận đề.")
    if spec.thoiluong and not any(re.search(r"kiểm\s*tra\s*chương", d, re.I) for d in spec.thoiluong):
        out.append(
            "thuyetminh: khối THỜI LƯỢNG chưa ghi buổi KIỂM TRA CHƯƠNG "
            f"{KIEM_TRA_CHUONG_PHUT}′ — thêm vào dòng của buổi cuối, vd "
            f"\"Buổi 7: 45 phút luyện tập $+$ {KIEM_TRA_CHUONG_PHUT} phút kiểm tra chương\".")
    return out


def _noi_dung_errors(spec: ThuyetMinhSpec) -> list[str]:
    """Cổng NỘI DUNG — CHẶN build (Thầy yêu cầu 'codebase NGHIÊM NGẶT' 14/08/2026).
    Không phụ thuộc chuẩn giờ nên luôn chạy được. `--force` vẫn qua để build nháp."""
    return (check_kien_thuc_nen(spec) + check_thoiluong(spec)
            + check_chuong_level(spec)
            + ([] if spec.luat_30_11 else check_loai_4b(spec) + check_scaffold_rails(spec))
            + check_source_refs(spec)
            + check_nguon_sheet(spec) + check_kiem_tra_chuong(spec))


# ── Cổng XUỐNG DÒNG cho BẢNG ĐẦU (Tên bài / Thời gian / Thời lượng) ─────────
# Thầy phản hồi 14/08/2026: "bảng đầu để khá ríu rít… có dấu bullet mà lại không
# xuống dòng, thành ra RẤT KHÓ ĐỌC". Nguyên nhân: renderer nối 6 phiếu bằng ';' và
# nối `thoiluong` bằng '$\bullet$' NẰM NGANG trong ô p{22,4cm} → cả ô là một đoạn văn.
# Cổng này soi LaTeX ĐÃ RENDER (không soi spec) vì lỗi nằm ở khâu render.

# Số ký tự NHÌN THẤY tối đa của một đoạn không ngắt dòng trong ô bảng đầu.
# Một dòng phiếu dài nhất hiện nay ~80 ký tự; dòng "Thời gian" ~90 → 220 vẫn rộng cửa,
# mà đoạn dồn 6 phiếu (~500) thì trượt.
_MAX_RUN_CHARS = 220
_META_ROW = re.compile(r"^(?P<lbl>[^&]+?)\s*&\s*(?P<val>.*?)\s*\\\\\s*\\hline\s*$")
_TEX_CMD = re.compile(r"\\[A-Za-z@]+\s*|\\[^A-Za-z]")
# Mọi cách ngắt dòng hợp lệ bên trong một ô p{}
_BREAKS = (r"\newline", r"\par", r"\item", r"\\")


def _visible_len(tex: str) -> int:
    """Số ký tự Thầy THỰC SỰ nhìn thấy (bỏ lệnh LaTeX, ngoặc, $, ~)."""
    s = _TEX_CMD.sub(" ", tex)
    s = re.sub(r"[{}$~^_&]", "", s)
    return len(re.sub(r"\s+", " ", s).strip())


def check_meta_wrap(tex: str) -> list[str]:
    """Soi BẢNG ĐẦU của thuyết minh ĐÃ RENDER: ô nào nhiều mục mà không xuống dòng,
    hoặc có đoạn liền quá dài → RẤT KHÓ ĐỌC. Trả danh sách lỗi (CHẶN build).

    Không thấy mốc META (bản render cũ / template khác) ⇒ trả [] chứ không báo lỗi."""
    i, j = tex.find(META_MARK_BEGIN), tex.find(META_MARK_END)
    if i < 0 or j < 0 or j < i:
        return []

    out: list[str] = []
    for line in tex[i:j].splitlines():
        m = _META_ROW.match(line.strip())
        if not m:
            continue
        label = re.sub(r"\s+", " ", _TEX_CMD.sub("", m.group("lbl"))).strip() or "(không tên)"
        val = m.group("val")

        n_items = val.count(r"$\bullet$")
        n_breaks = sum(val.count(b) for b in _BREAKS)
        if n_items >= 2 and n_breaks == 0:
            out.append(
                f"thuyetminh: bảng đầu — ô '{label}' có {n_items} mục (chấm đầu dòng) "
                f"nhưng KHÔNG xuống dòng: cả ô dồn thành một đoạn, Thầy đọc rất khó. "
                f"Dùng _cell_lines() để mỗi mục một dòng.")
            continue

        # Đoạn liền dài nhất giữa hai chỗ ngắt dòng
        chunks = re.split(r"\\newline|\\par\b|\\item|\\\\", val)
        worst = max((_visible_len(c) for c in chunks), default=0)
        if worst > _MAX_RUN_CHARS:
            out.append(
                f"thuyetminh: bảng đầu — ô '{label}' có đoạn liền {worst} ký tự "
                f"(quá {_MAX_RUN_CHARS}) không xuống dòng — RẤT KHÓ ĐỌC. "
                f"Tách thành nhiều mục, mỗi mục một dòng.")
    return out


# Bảy loại câu hỏi §4b (HUONG-DAN-THUYET-MINH-LOP-C §4b, Thầy chốt 2026-08-05).
# Tên file có chữ "LOP-C" nhưng luật áp cho MỌI tầng, MỌI khối.
# 30/10/2026 (quy trình tạo phiếu thuyết minh theo phiếu phân dạng — tab "Quy trình tạo
# phiếu TM theo PPD" của sheet tiến độ nhóm): NB tách ba nguồn "NB kiến thức cũ / NB của
# phiếu / NB chia ra từ TH" ⇒ thêm nhãn thứ tám 'NB kiến thức cũ' ("NB của phiếu" chính là
# 'NB lẻ LT' + 'NB ghép bài', "NB chia ra từ TH" là 'NB tách TH').
LOAI_NB_KIEN_THUC_CU = "NB kiến thức cũ"
LOAI_4B = ("NB lẻ LT", "NB tách TH", "NB ghép bài", LOAI_NB_KIEN_THUC_CU,
           "TH lẻ LT", "TH ghép bài", "TH tách VD", "VD lẻ")


def check_loai_4b(spec: ThuyetMinhSpec) -> list[str]:
    """Cảnh báo dòng spec chưa khai `loai`, hoặc khai nhãn không thuộc 7 loại §4b,
    hoặc nhãn lệch band của chính dòng đó ('TH lẻ LT' nằm ở dòng band NB).

    VÌ SAO CÓ HÀM NÀY: trước 2026-08-12 `loai` chỉ được ĐỌC ở renderer để quyết định
    có in cột hay không — không khai thì cột lặng lẽ biến mất, gate im, PDF vẫn đẹp.
    Luật nằm ngoài code nên không thành quy trình; 39/41 spec trong repo bỏ trống."""
    out: list[str] = []
    for phieu in spec.phieu:
        thieu, sai, lech = [], [], []
        for i, r in enumerate(phieu.rows, 1):
            lab = (r.loai or "").strip()
            if not lab or lab.startswith("TODO"):
                thieu.append(f"{r.band}{i}")
            elif lab not in LOAI_4B:
                sai.append(f"{r.band}{i}='{lab}'")
            # §4b chỉ có nhãn cho NB/TH/VD — không có nhãn nào cho VDC. Dòng band VDC
            # (hợp lệ ở tầng B lớp 9, ratio VDC=10%) coi 'VD lẻ' là đúng, nếu không mọi
            # dòng VDC đều bị chặn oan khi §4b thành lỗi chặn (14/08/2026).
            elif lab.split()[0] != ("VD" if r.band == "VDC" else r.band):
                lech.append(f"{r.band}{i}='{lab}'")
        tag = f"phiếu {phieu.code}"
        if thieu:
            out.append(f"thuyetminh: {tag} — {len(thieu)}/{len(phieu.rows)} dòng CHƯA khai "
                       f"`loai` (§4b: {' | '.join(LOAI_4B)}): {', '.join(thieu[:8])}"
                       + (" …" if len(thieu) > 8 else ""))
        if sai:
            out.append(f"thuyetminh: {tag} — nhãn `loai` không thuộc 7 loại §4b: {', '.join(sai)}")
        if lech:
            out.append(f"thuyetminh: {tag} — nhãn `loai` lệch band của dòng: {', '.join(lech)}")
    return out

# ── QUY TRÌNH TẠO PHIẾU THUYẾT MINH THEO PHIẾU PHÂN DẠNG (sếp chốt 30/10/2026) ──
# Tab "Quy trình tạo phiếu TM theo PPD" (sheet tiến độ nhóm 1ucQH5yw…) ghi ba luật đo được:
#   • "Câu TH đề xuất phải tự sinh ra câu NB chia từ TH LIÊN KẾT với câu TH đó"
#   • "Câu NB từ thông hiểu chiếm khoảng 30–40% phần nhận biết"
#   • "Với lớp C thì cần có câu NB sinh ra từ TH, và NB kiến thức cũ"
# Đo trên kho 31/10/2026: phần lớn phiếu 9C để 'NB tách TH' 45–85% phần NB, KHÔNG phiếu nào
# có 'NB kiến thức cũ' ⇒ tỉ lệ chỉ CẢNH BÁO (sheet ghi "khoảng"); hai loại NB bắt buộc của
# lớp C thì CHẶN với chương đã có tab phân dạng (đi theo quy trình mới), còn chương cũ chỉ
# cảnh báo để không đánh trượt hàng loạt phiếu Thầy duyệt trước đó.
NB_TACH_TH_TI_LE = (30.0, 40.0)


def _so_cau(r) -> int:
    return (r.onclass or 0) + (r.btvn or 0)


def check_nb_theo_ppd(spec: ThuyetMinhSpec) -> tuple[list[str], list[str]]:
    """Trả (errors, warnings) theo quy trình tạo phiếu thuyết minh từ phiếu phân dạng."""
    if spec.luat_30_11:      # NB chỉ kiểm tra kiến thức — không còn nhãn 'NB tách TH'
        return [], []
    from src.schema import ngan_hang_sheet as nhs
    so = nhs.chuong_of_slug(spec.slug) or nhs.chuong_of_slug(getattr(spec, "chuong", ""))
    snap = nhs.load(spec.grade, spec.subject, so) if so else None
    co_tab = bool(snap)
    idx = nhs.index(snap) if snap else {}

    def bai_goc(ref: str) -> str:   # '<mã>.b' / '<mã>b' → '<mã>' khi tra được trong tab
        hit = nhs.resolve(ref, idx) if idx else None
        # chưa có tab thì chỉ bỏ đuôi ý dạng '.a' — mã thật có thể chứa '.2' ('…-4.2')
        return hit["ma"] if hit else re.sub(r"\.[a-e]$", "", ref)
    loi: list[str] = []
    canh_bao: list[str] = []
    lo, hi = NB_TACH_TH_TI_LE
    for p in spec.phieu:
        tag = f"phiếu {p.code}"
        nb = [r for r in p.rows if r.band == "NB"]
        if not nb:
            continue
        loai = lambda r: (r.loai or "").strip()  # noqa: E731
        tong = sum(_so_cau(r) for r in nb)
        tach = sum(_so_cau(r) for r in nb if loai(r) == "NB tách TH")
        # Bài theo sơ đồ ngược thay chỗ câu NB tách TH; HS vẫn phải đọc sơ đồ nên bài vẫn là TH (Thầy 05/11/2026).
        co_so_do = any(r.phut_so_do for r in p.rows)
        # Luật 16/11/2026: NB = câu nhỏ gắn với đề (nhắc công thức, điều kiện, bước làm) ⇒ gần
        # như mọi NB là 'NB tách TH' — mốc 30–40% của quy trình 30/10 không còn đúng.
        if tong and not co_so_do and not spec.luat_16_11:
            pct = tach / tong * 100
            if not (lo <= pct <= hi):
                canh_bao.append(
                    f"thuyetminh: {tag} — 'NB tách TH' chiếm {pct:.0f}% số câu NB ({tach}/{tong}); "
                    f"quy trình phân dạng (30/10/2026) đòi khoảng {lo:.0f}–{hi:.0f}%.")
        # NB tách TH phải LIÊN KẾT với một câu TH (hoặc VD — TH tách VD) của chính phiếu:
        # trỏ cùng bài gốc trong source_refs.
        goc = {bai_goc(ref) for r in p.rows if r.band in ("TH", "VD", "VDC")
               for ref in (r.source_refs or [])}
        mo_coi = [f"NB{i}" for i, r in enumerate(p.rows, 1)
                  if r.band == "NB" and loai(r) == "NB tách TH" and r.source_refs
                  and not ({bai_goc(ref) for ref in r.source_refs} & goc)]
        if mo_coi:
            canh_bao.append(
                f"thuyetminh: {tag} — {len(mo_coi)} dòng 'NB tách TH' không trỏ bài gốc nào của "
                f"dòng TH/VD trong cùng phiếu (NB phải sinh ra TỪ câu TH đề xuất): "
                f"{', '.join(mo_coi[:8])}")
        if (spec.tier or "").upper() == "C":
            thieu = [lb for lb in ("NB tách TH", LOAI_NB_KIEN_THUC_CU)
                     if not any(loai(r) == lb for r in nb) and not (co_so_do and lb == "NB tách TH")]
            if thieu:
                msg = (f"thuyetminh: {tag} — lớp C phải có câu {' và '.join(repr(t) for t in thieu)} "
                       f"(quy trình phân dạng 30/10/2026: 'Với lớp C thì cần có câu NB sinh ra từ "
                       f"TH, và NB kiến thức cũ').")
                (loi if co_tab else canh_bao).append(
                    msg if co_tab else msg + " (chương chưa có tab phân dạng nên chỉ cảnh báo)")
    return loi, canh_bao


# ── KIẾN THỨC NỀN + THỜI LƯỢNG — hai khối chương IV/V có mà 70/75 spec khác thiếu ──
# Thầy hỏi 19/08/2026: "sang chat mới soạn lại chương 6 thì có ra đúng output như
# chương 4, 5 không?". Trước đó câu trả lời là KHÔNG: `kien_thuc_nen` và `thoiluong`
# không cổng nào soi, khung `new-thuyetminh` cũng không sinh ra hai trường đó, nên
# phiên mới chỉ đạt chuẩn nếu tình cờ đọc hết AGENTS.md. Nay cổng CHẶN.

# Nền lớp dưới hay bị dùng chùa. Dò trên chính chữ của spec rồi GỢI Ý mục còn thiếu —
# trả lời câu "bạn có tự xác định được kiến thức nền không?".
_NEN = [
    (r"Pythagore", r"Định lí Pythagore (Lớp 8)"),
    (r"đồng dạng|\bg\.g\b", r"Tam giác đồng dạng — trường hợp góc-góc (Lớp 8)"),
    (r"trung tuyến[^.]{0,40}cạnh huyền|cạnh huyền[^.]{0,40}trung tuyến",
     r"Đường trung tuyến ứng với cạnh huyền của tam giác vuông (Lớp 8)"),
    (r"trung trực", r"Đường trung trực của một đoạn thẳng (Lớp 7)"),
    (r"tam giác cân", r"Tam giác cân — phân giác từ đỉnh cũng là đường cao (Lớp 8)"),
    (r"hằng đẳng thức", r"Bảy hằng đẳng thức đáng nhớ (Lớp 8)"),
    (r"phân tích[^.]{0,30}nhân tử", r"Phân tích đa thức thành nhân tử (Lớp 8)"),
    (r"Thal[eè]s", r"Định lí Thalès (Lớp 8)"),
    (r"quy đồng|mẫu thức|ĐKXĐ|điều kiện xác định",
     r"Quy đồng mẫu thức và điều kiện xác định của phân thức (Lớp 8)"),
    (r"tỉ số lượng giác|\\sin|\\cos|\\tan\b", r"Tỉ số lượng giác của góc nhọn (Chương IV)"),
    (r"hệ số góc|hàm số bậc nhất", r"Hàm số bậc nhất $y = ax + b$ và đồ thị (Lớp 8)"),
    (r"diện tích tam giác|diện tích hình chữ nhật",
     r"Công thức diện tích tam giác, hình chữ nhật (Lớp 8)"),
    (r"tỉ lệ thức", r"Tỉ lệ thức và dãy tỉ số bằng nhau (Lớp 7)"),
]


def _chu_cua_spec(spec: ThuyetMinhSpec) -> str:
    """Gộp mọi chữ HỌC SINH/THẦY đọc trong spec, để dò xem nó DÙNG những nền nào."""
    phan = list(spec.lythuyet) + list(spec.kienthuc_nb) + list(spec.vidu) + list(spec.dang_vd)
    phan += [r.dang for p in spec.phieu for r in p.rows]
    return " ".join(phan)


def goi_y_kien_thuc_nen(spec: ThuyetMinhSpec) -> list[str]:
    """Nền mà spec CÓ DÙNG nhưng CHƯA KHAI. Bỏ qua thứ chính là nội dung của chương
    (dò trong `title`) — chương III nói về căn bậc hai thì căn bậc hai không phải nền."""
    dung = _chu_cua_spec(spec)
    da_khai = " ".join(spec.kien_thuc_nen)
    ra = []
    for mau, ten in _NEN:
        if not re.search(mau, dung, re.I):
            continue
        if re.search(mau, spec.title, re.I):          # là nội dung chính, không phải nền
            continue
        khoa = re.split(r"[ —(]", ten)[0]
        if re.search(re.escape(khoa), da_khai, re.I):
            continue
        ra.append(ten)
    return ra


def check_kien_thuc_nen(spec: ThuyetMinhSpec) -> list[str]:
    """Spec CÓ nội dung thì bắt buộc có khối KIẾN THỨC NỀN (bản mẫu chương IV/V)."""
    if not any(p.rows for p in spec.phieu):
        return []                                     # khung rỗng, chưa soạn — bỏ qua
    if not spec.kien_thuc_nen:
        thieu = goi_y_kien_thuc_nen(spec)
        goi_y = (" Dò trên chính chữ của spec, các nền đang dùng chùa: "
                 + "; ".join(thieu) + ".") if thieu else ""
        return [f"thuyetminh: THIẾU khối KIẾN THỨC NỀN (`kien_thuc_nen`) — mọi phiếu thuyết "
                f"minh phải nêu kiến thức lớp dưới dùng lại (bản mẫu chương IV, chương V)."
                + goi_y]
    return []


_BUOI = re.compile(r"^\s*(?:Buổi|Ca)\b")
_TONG = re.compile(r"Tổng|Cộng|ĐỐI CHIẾU")
# Chấp cả "90 phút" lẫn "90′" — chương VI viết bằng dấu phút nên bản đầu đọc ra 0.
_PHUT = re.compile(r"(\d+)\s*(?:phút|[\u2032'])")
# "sau kiểm tra 15′" lẫn "15′ KIỂM TRA đầu buổi" — hai chiều, bản đầu chỉ bắt một.
# "15" đứng riêng (không phải ngày "15/10/2026" hay số "150") — agent lớp 8 bị báo oan 15/10/2026.
_KT15 = re.compile(r"(?:kiểm\s*tra)[^.]{0,40}?\$?(?<![\d/])15(?![\d/])"
                   r"|(?<![\d/])15(?![\d/])\s*[\u2032']?[^.]{0,30}?kiểm\s*tra", re.I)


def check_thoiluong(spec: ThuyetMinhSpec) -> list[str]:
    """Khối THỜI LƯỢNG phải có, không giả định kiểm tra 15′, và TỔNG phải khớp phép cộng.

    Bản chương V cũ ghi 90+55+75×5 (=520′) nhưng dòng tổng lại ghi 630′ — Thầy bắt
    19/08/2026: bỏ giả định kiểm tra 15′, mọi buổi là 1 ca đủ 90 phút.
    """
    if not any(p.rows for p in spec.phieu):
        return []
    if not spec.thoiluong:
        return ["thuyetminh: THIẾU khối THỜI LƯỢNG (`thoiluong`) — phải ghi mỗi buổi mấy ca "
                "và dòng TỔNG đối chiếu số tiết SGK (bản mẫu chương IV, chương V)."]
    out: list[str] = []
    for d in spec.thoiluong:
        if _KT15.search(d):
            out.append(f"thuyetminh: thời lượng còn giả định KIỂM TRA 15′ đầu buổi "
                       f"(Thầy đã bỏ 19/08/2026 — mọi buổi là 1 ca ĐỦ GIỜ, không trừ 15′): {d[:70]}…")
    buoi = [d for d in spec.thoiluong if _BUOI.match(d)]
    tong = [d for d in spec.thoiluong if _TONG.search(d) and not _BUOI.match(d)]
    if buoi and tong:
        cong = sum(int(_PHUT.search(d).group(1)) for d in buoi if _PHUT.search(d))
        khai = _PHUT.search(tong[0])
        if khai and cong and int(khai.group(1)) != cong:
            out.append(f"thuyetminh: dòng TỔNG ghi {khai.group(1)}′ nhưng cộng {len(buoi)} buổi "
                       f"chỉ ra {cong}′ — sai phép cộng, sửa cho khớp.")
    return out

