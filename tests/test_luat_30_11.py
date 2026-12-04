"""Luật dựng phiếu 30/11/2026 (docs/luat-dung-phieu.md)."""
from src.schema.lesson_package import LessonPackage
from src.validators.dan_dat_gate import check_nb_th_vd_30_11
from src.validators.vi_du_gate import check_goi_y_thong_hieu


def _bai(nhan, de, level, tier="onclass"):
    return {"type": "problem", "label": f"Bài {nhan}.", "statement": de, "level": level, "tier": tier}


def _phieu(*chang, **them):
    stages = [{"number": i, "kind": k, "title": k, "blocks": list(bs)} for i, (k, bs) in enumerate(chang, 1)]
    return LessonPackage.model_validate(
        {"slug": "x", "title": "X", "luat_30_11": True, "stages": stages, **them})


def test_co_moi_keo_theo_luat_16_11():
    assert _phieu().luat_16_11 is True


def test_dung_thu_tu_thi_sach():
    p = _phieu(("practice1", [_bai(1, "[NB] a", 1)]),
               ("practice2", [_bai(2, "[TH] b", 2), _bai(3, "a) [VD] c[[br]]b) [VD] d", 3)]),
               ("reflection", [_bai(4, "[NB] e", 1, "btvn"), _bai(5, "[TH] f", 2, "btvn")]))
    assert check_nb_th_vd_30_11(p) == []


def test_quay_lai_NB_o_chang_sau_bi_chan():
    p = _phieu(("practice1", [_bai(1, "[TH] a", 2)]), ("practice2", [_bai(2, "[NB] b", 1)]))
    assert any("Bài 2" in m for m in check_nb_th_vd_30_11(p))


def test_y_NB_trong_bai_VD_bi_chan():
    p = _phieu(("practice2", [_bai(1, "a) [NB] a[[br]]b) [VD] b", 3)]))
    assert any("lẫn nhiều mức" in m for m in check_nb_th_vd_30_11(p))


def test_TH_khong_bat_buoc_goi_y():
    p = _phieu(("practice2", [_bai(1, "[TH] a", 2)]))
    assert check_goi_y_thong_hieu(p) == []


def test_phieu_cu_khong_bi_soi():
    p = LessonPackage.model_validate({"slug": "x", "title": "X", "stages": [
        {"number": 1, "kind": "practice2", "title": "p", "blocks": [_bai(1, "a) [NB] a[[br]]b) [VD] b", 3)]}]})
    assert check_nb_th_vd_30_11(p) == []


def test_khung_thuyet_minh_moi_bat_co_va_khong_doi_nhan_4b():
    from src.main import _thuyetminh_skeleton
    from src.schema.thuyetminh_spec import ThuyetMinhSpec
    from src.validators.thuyetminh_gate import check_thuyetminh
    khung = _thuyetminh_skeleton("tm", "T", "lop-9", "dai-so", "C", "x")
    assert khung["luat_30_11"] is True
    errors, warns = check_thuyetminh(ThuyetMinhSpec.model_validate(khung))
    assert not any("§4b" in m or "giàn giáo" in m or "NB tách TH" in m or "tỉ lệ" in m
                   for m in errors + warns), errors + warns


def test_moi_lop_moi_tang_deu_bat_co():
    from src.main import _thuyetminh_skeleton
    for grade, subject, tier in (("lop-9", "hinh-hoc", "C"), ("lop-9", "dai-so", "B"),
                                 ("lop-8", "dai-so", "C")):
        khung = _thuyetminh_skeleton("tm", "T", grade, subject, tier, "x")
        assert khung["luat_30_11"] is True
        assert all("loai" not in r for r in khung["phieu"][0]["rows"])


# ── Luật 01/12/2026: một bài một mức, TH/VD chỉ đề ───────────────────────────
def test_bai_TH_lan_VD_bi_chan():
    p = _phieu(("practice2", [_bai(5, "a) [TH] a[[br]]b) [VD] b", 3)]))
    assert any("lẫn nhiều mức" in m for m in check_nb_th_vd_30_11(p))


def test_bai_NB_lan_TH_bi_chan():
    p = _phieu(("practice2", [_bai(4, "a) [NB] a[[br]]b) [TH] b", 2)]))
    assert any("lẫn nhiều mức" in m for m in check_nb_th_vd_30_11(p))


def test_the_lech_level_bi_chan():
    p = _phieu(("practice2", [_bai(1, "[TH] a", 3)]))
    assert any("lệch `level" in m for m in check_nb_th_vd_30_11(p))


def test_dang_id_gop_khac_muc_bi_chan():
    b = _bai(1, "[VD] a", 3)
    b["dang_id"] = "TH2+VD1"
    assert any("gộp mã khác mức" in m for m in check_nb_th_vd_30_11(_phieu(("practice2", [b]))))


def test_TH_co_goi_y_bi_chan():
    from src.validators.dan_dat_gate import check_vd_chi_de
    b = _bai(1, "[TH] a", 2)
    b["hints"] = ["Xét tam giác …"]
    assert any("CHỈ CÓ ĐỀ" in m for m in check_vd_chi_de(_phieu(("practice2", [b]))))


def test_TH_tach_tu_de_VD_duoc_chung_de_goc():
    from src.validators.dan_dat_gate import check_khong_trung_de
    gt = ("Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$, các đường cao $BE$, $CF$ cắt nhau tại $H$. ")
    p = _phieu(("practice2", [_bai(4, "[TH] " + gt + "Chứng minh tứ giác $BFEC$ nội tiếp.", 2),
                              _bai(7, "[VD] " + gt + "Chứng minh $AE \\cdot AC = AF \\cdot AB$.", 3)]))
    assert check_khong_trung_de(p) == []


def test_VD_tach_thanh_nhieu_bai_TH_theo_buoc():
    from src.validators.dan_dat_gate import check_khong_trung_de
    gt = ("Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$, các đường cao $BE$, $CF$ cắt nhau tại $H$. ")
    p = _phieu(("practice2", [_bai(4, "[TH] " + gt + "Chứng minh tứ giác $BFEC$ nội tiếp.", 2),
                              _bai(5, "[TH] " + gt + "Chứng minh $\\triangle AEF \\backsim \\triangle ABC$.", 2),
                              _bai(7, "[VD] " + gt + "Chứng minh $AE \\cdot AC = AF \\cdot AB$.", 3)]))
    assert check_khong_trung_de(p) == []
    # Cùng yêu cầu thì vẫn là trùng
    p2 = _phieu(("practice2", [_bai(4, "[TH] " + gt + "Chứng minh tứ giác $BFEC$ nội tiếp.", 2),
                               _bai(5, "[TH] " + gt + "Chứng minh tứ giác $BFEC$ nội tiếp.", 2)]))
    assert check_khong_trung_de(p2)

