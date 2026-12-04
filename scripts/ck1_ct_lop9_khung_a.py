r"""KHUNG A (Thầy duyệt 02/12/2026) cho 3 ĐỀ CHÍNH THỨC CK1 lớp 9 — chạy SAU ap_dung().

Vì sao: sau khi thêm 2 ý căn dạng số (11/11) đề có 14 ý, cộng phút ma trận 99–100′ > 90′.
Đề CK1 thật 2025–26 thường 11–14 ý, phần tính toán thuần 2–3 ý ⇒ rút còn 12 ý.

Khung mới (tổng 10,0đ, 12 ý):
  Bài I 2,5 = 1) câu căn dạng số (chuyển từ Bài III lên) 0,5
              + 2) Cho A, B …: a) 0,5 · b) 1,0 · c) 0,5   (nội dung Ia, Ib, Ic cũ giữ nguyên)
  Bài II 2,0 (trả về khung cũ: 2 dòng lập phương trình 0,25 → 0,5)
  Bài III 1,0 = "Giải phương trình và bất phương trình sau" 2 ý × 0,5
  Bài IV 4,0 = 1) lượng giác thực tế 0,5 → 1,0 · 2) a, b, c mỗi ý 1,0
  Bài V 0,5 (giữ)

| Đề  | Bỏ hẳn         | Lên Bài I.1 | Bài III còn |
| ct1 | IIIa, IIId     | IIIe        | IIIb, IIIc  |
| ct2 | IIIa, IIId     | IIIe        | IIIb, IIIc  |
| ct3 | IIIa, IIId     | IIIe        | IIIb, IIIc  |

Phần CHỮ (lời giải IV.1 chia 1,0đ, lưu ý chấm Bài I, Bài III) do thợ Gemini viết
(scripts/gemini/viec_ck1_ct_lop9_a.py), Claude soát rồi chép vào CHU bên dưới.
Phút ma trận: bài giữ nguyên ⇒ giữ phút (điểm KHÔNG suy ra giờ); Bài II giữ 12′ như bản 11/11.
"""
import re

_DIEM = re.compile(r"\\textit\{\((\d+(?:,\d+)?)đ\)\}")


def tong_diem(chuoi):
    return sum(float(m.replace(",", ".")) for m in _DIEM.findall(chuoi))


TIEU_DE_III = "Giải phương trình và bất phương trình sau:"

# Đổi nhãn câu trong bảng "bẫy tử huyệt" (nhãn cũ sau ap_dung → nhãn mới; None = bỏ dòng)
DOI_NHAN_BAY = {
    "Bài I.1": "Bài I.2a",
    "Bài I.2": "Bài I.2b",
    "Bài I.3": "Bài I.2c",
    "Bài III.1": None,  # hệ phương trình — bỏ khỏi đề
    "Bài III.2": "Bài III.1",
    "Bài III.3": "Bài III.2",
    "Bài III.4": None,  # IIId — bỏ khỏi đề
    "Bài III.5": "Bài I.1",
}

# Mã ý trong ma trận
DOI_MA = {
    "Ia": "I2a", "Ib": "I2b", "Ic": "I2c",
    "IIIb": "III1", "IIIc": "III2", "IIIe": "I1",
    "IVa": "IV1", "IVb1": "IV2a", "IVb2": "IV2b", "IVb3": "IV2c",
}

NHOM_BAN_DO_A = [
    ("Căn thức dạng số \\& biểu thức chứa căn (2,5đ)", ("I1", "I2a", "I2b", "I2c")),
    ("Toán thực tế lập hệ (2,0đ)", ("II",)),
    ("Giải PT, BPT (1,0đ)", ("III1", "III2")),
    ("Lượng giác thực tế (1,0đ)", ("IV1",)),
    ("Hình học đường tròn (3,0đ)", ("IV2a", "IV2b", "IV2c")),
    ("Câu cuối tối ưu / VDC (0,5đ)", ("V",)),
]

THEO_DOI_A = [
    "Bài I -- Căn thức dạng số và biểu thức chứa căn (2,5đ)",
    "Bài II -- Toán thực tế lập hệ PT (2,0đ)",
    "Bài III -- Phương trình, bất phương trình (1,0đ)",
    "Bài IV -- Lượng giác \\& Hình đường tròn (4,0đ)",
    "Bài V -- Cực trị / Bất đẳng thức VDC (0,5đ)",
    "\\textbf{Tổng điểm (10,0đ)}",
]

# Câu I.1 của ct3 vốn tên $B$ — trùng tên biểu thức $B$ ở I.2 ⇒ đổi thành $M$.
DOI_TEN_I1 = {"ct3": ("B", "M")}

# CHỮ do Gemini viết (việc ck1ct-a-ct1..3, gemini-4-hydrogen-medium, 02/12/2026) — Claude đã soát:
# tổng IV.1 = 1,0; đáp số giữ nguyên; không dòng nháp/văn nói.
CHU = {
    'ct1': {
        "iv1": [
            {"text": 'Gọi $AB$ là chiều cao cây cau ($AB \\perp BC$), $BC$ là bóng trên mặt đất ($BC = 6$ m).', "diem": 0},
            {"text": 'Góc tạo bởi tia nắng mặt trời với mặt đất là $\\widehat{ACB} = 55^\\circ$.', "diem": 0.25},
            {"text": 'Xét tam giác $ABC$ vuông tại $B$, ta có $AB = BC \\cdot \\tan \\widehat{ACB}$.', "diem": 0.25},
            {"text": 'Suy ra $AB = 6 \\cdot \\tan 55^\\circ \\approx 6 \\cdot 1{,}4281 \\approx 8{,}6$ (m).', "diem": 0.25},
            {"text": 'Vậy cây cau cao khoảng $8{,}6$ mét.', "diem": 0.25},
        ],
        "note_I": 'Ý 1: luôn viết $\\sqrt{A^2} = |A|$ rồi xét dấu $A$ trước khi bỏ dấu giá trị tuyệt đối. Ý 2c (bẫy loại nghiệm): khi giải ra $x = 9$ phải đối chiếu ĐKXĐ ($x \\ne 9$) để loại nghiệm và kết luận không có $x$ thoả mãn.',
        "note_III": 'Ý 1: phương trình chứa ẩn ở mẫu luôn phải có bước tìm và đối chiếu ĐKXĐ trước khi kết luận nghiệm. Ý 2: khi giải bất phương trình cần chú ý quy đồng đúng các hạng tử và giữ đúng chiều bất đẳng thức.',
    },
    'ct2': {
        "iv1": [
            {"text": 'Gọi $AC$ là quãng đường máy bay đã bay ($AC = 12$ km), $BC$ là độ cao so với mặt đất ($BC \\perp AB$).', "diem": 0},
            {"text": 'Góc cất cánh là $\\widehat{CAB} = 24^\\circ$.', "diem": 0.25},
            {"text": 'Xét tam giác $ABC$ vuông tại $B$, ta có: $BC = AC \\cdot \\sin \\widehat{CAB}$.', "diem": 0.25},
            {"text": 'Suy ra $BC = 12 \\cdot \\sin 24^\\circ$.', "diem": 0},
            {"text": 'Ta có $BC \\approx 12 \\cdot 0{,}4067 \\approx 4{,}88$ (km).', "diem": 0.25},
            {"text": 'Vậy máy bay đạt độ cao khoảng $4{,}88$ km.', "diem": 0.25},
        ],
        "note_I": 'Ý 1: luôn viết $\\sqrt{A^2} = |A|$ rồi xét dấu $A$; phương trình chứa căn phải có điều kiện vế phải. Ý 2c: học sinh nhớ lấy nghiệm $x = 0$ (thoả mãn điều kiện không âm).',
        "note_III": 'Ý 1: giải phương trình tích bằng cách cho từng nhân tử bằng $0$. Ý 2 (bất phương trình): lưu ý chia cho số âm phải đổi chiều.',
    },
    'ct3': {
        "iv1": [
            {"text": 'Gọi $AB$ là chiều cao ngọn hải đăng, $C$ là vị trí con thuyền ($AB \\perp BC$ tại $B$, $AB = 45$ m).', "diem": 0},
            {"text": 'Ta có $\\widehat{ACB} = 28^\\circ$ (hai góc so le trong).', "diem": 0.25},
            {"text": 'Xét tam giác $ABC$ vuông tại $B$, ta có $\\tan \\widehat{ACB} = \\dfrac{AB}{BC}$.', "diem": 0},
            {"text": 'Suy ra $BC = \\dfrac{AB}{\\tan \\widehat{ACB}}$.', "diem": 0.25},
            {"text": 'Thay số, ta có $BC = \\dfrac{45}{\\tan 28^\\circ}$.', "diem": 0},
            {"text": 'Suy ra $BC \\approx \\dfrac{45}{0{,}5317} \\approx 85$ (m).', "diem": 0.25},
            {"text": 'Vậy khoảng cách từ chân ngọn hải đăng đến con thuyền khoảng $85$ mét.', "diem": 0.25},
        ],
        "note_I": 'Ý 1: luôn viết $\\sqrt{A^2} = |A|$ rồi xét dấu $A$ trước khi bỏ dấu giá trị tuyệt đối. Ý 2b: chú ý bẫy đổi dấu $3 - \\sqrt{x} = -(\\sqrt{x} - 3)$, kết hợp dấu trừ phía trước thành dấu $+$. Ý 2c: chú ý bẫy so sánh, vì $0 < P < 1$ nên $\\sqrt{P} > P$.',
        "note_III": 'Ý 1: $x = 0$ vi phạm ĐKXĐ nên phải loại, không kết luận phương trình có 2 nghiệm.',
    },
}


def _tach_y(statement):
    """Tách đề Bài III thành [mở đầu, ý 1, ý 2, …] theo mốc 'N) \\textbf{(… điểm)}'."""
    parts = re.split(r"\s*(?:\[\[br\]\]|\\qquad)\s*(?=\d\) \\textbf\{\()", statement)
    dau, y = parts[0], parts[1:]
    return dau, [re.sub(r"^\d\) \\textbf\{\([\d,]+ điểm\)\}\s*", "", s).strip() for s in y]


def _doi_nhan_loi_giai(a, cu, moi):
    pat = f"\\textbf{{{cu} ("
    assert a.startswith(pat), (a[:40], cu)
    return f"\\textbf{{{moi} (" + a[len(pat):]


def ap_khung_a(DE, y, BR):
    for k, D in DE.items():
        b1, b2, b3, b4, b5 = D["bai"]
        chu = CHU[k]

        # ── Bài III: tách ý, bỏ ý 1 (hệ) + ý 4 (IIId); ý 5 lên Bài I ──
        dau3, y3 = _tach_y(b3["statement"])
        assert len(y3) == 5 and len(b3["dap_an"]) == 5 and len(b3["mt"]) == 5, k
        assert [r[0] for r in b3["mt"]] == ["IIIa", "IIIb", "IIIc", "IIId", "IIIe"], k
        cau_i1, loi_i1, mt_i1 = y3[4], b3["dap_an"][4], b3["mt"][4]
        b3["statement"] = (
            f"\\textbf{{(1,0 điểm)}} {TIEU_DE_III}"
            + BR + "1) \\textbf{(0,5 điểm)} " + y3[1]
            + BR + "2) \\textbf{(0,5 điểm)} " + y3[2]
        )
        b3["dap_an"] = [
            _doi_nhan_loi_giai(b3["dap_an"][1], "2)", "1)"),
            _doi_nhan_loi_giai(b3["dap_an"][2], "3)", "2)"),
        ]
        b3["mt"] = [b3["mt"][1], b3["mt"][2]]
        b3["note"] = chu["note_III"]

        # ── Bài I: 1) căn dạng số · 2) Cho A, B … a) b) c) ──
        if k in DOI_TEN_I1:
            cu, moi = DOI_TEN_I1[k]
            cau_i1 = cau_i1.replace(f"${cu} = ", f"${moi} = ")
            loi_i1 = loi_i1.replace(f"${cu} = ", f"${moi} = ").replace(f"Vậy ${cu} = ", f"Vậy ${moi} = ")
        m = re.match(
            r"\\textbf\{\(2,0 điểm\)\} (Cho hai biểu thức:)\s*\[\[br\]\] (.*?) \[\[br\]\] 1\) (.*?) \[\[br\]\] 2\) (.*?) \[\[br\]\] 3\) (.*)$",
            b1["statement"],
        )
        assert m, (k, b1["statement"][:80])
        cho, ab, c1, c2, c3 = m.groups()
        b1["statement"] = (
            "\\textbf{(2,5 điểm)}"
            + BR + "1) \\textbf{(0,5 điểm)} " + cau_i1
            + BR + "2) \\textbf{(2,0 điểm)} " + cho
            + BR + ab
            + BR + "a) " + c1
            + BR + "b) " + c2
            + BR + "c) " + c3
        )
        b1["dap_an"] = [_doi_nhan_loi_giai(loi_i1, "5)", "1)")] + [
            _doi_nhan_loi_giai(a, cu, moi) for a, cu, moi in zip(b1["dap_an"], ("1)", "2)", "3)"), ("2a)", "2b)", "2c)"))
        ]
        b1["mt"] = [mt_i1] + b1["mt"]
        b1["note"] = chu["note_I"]

        # ── Bài II: 1,5 → 2,0 (2 dòng lập phương trình 0,25 → 0,5) ──
        assert "\\textbf{(1,5 điểm)}" in b2["statement"], k
        b2["statement"] = b2["statement"].replace("\\textbf{(1,5 điểm)}", "\\textbf{(2,0 điểm)}", 1)
        (a,) = b2["dap_an"]
        a, n = re.subn(r"(\((?:1|2)\)\s*\\hfill \\textit\{)\(0,25đ\)\}", r"\1(0,5đ)}", a)
        assert n == 2, (k, n)
        b2["dap_an"] = [a]
        (r,) = b2["mt"]
        b2["mt"] = [(r[0], r[1], r[2], r[3], 2.0, r[5], r[6])]

        # ── Bài IV: 3,5 → 4,0 (ý 1: 0,5 → 1,0, lời giải Gemini chia 4 mốc) ──
        st4 = b4["statement"]
        assert st4.startswith("\\textbf{(3,5 điểm)}") and st4.count("1) \\textbf{(0,5 điểm)}") == 1, k
        b4["statement"] = st4.replace("\\textbf{(3,5 điểm)}", "\\textbf{(4,0 điểm)}", 1).replace(
            "1) \\textbf{(0,5 điểm)}", "1) \\textbf{(1,0 điểm)}", 1)
        b4["dap_an"][0] = y("1)", 1.0, [(s["text"], s["diem"]) if s["diem"] else s["text"] for s in chu["iv1"]])
        r = b4["mt"][0]
        b4["mt"][0] = (r[0], r[1], r[2], r[3], 1.0, r[5], r[6])

        # ── Mã ý ma trận + bảng bẫy ──
        for b in D["bai"]:
            b["mt"] = [(DOI_MA.get(r[0], r[0]), *r[1:]) for r in b["mt"]]
        bay = []
        for r in D["bay"]:
            nhan = DOI_NHAN_BAY.get(r[0], r[0])
            if nhan is not None:
                bay.append((nhan, *r[1:]))
        thu_tu = ["Bài I.1", "Bài I.2a", "Bài I.2b", "Bài I.2c", "Bài II", "Bài III.1", "Bài III.2",
                  "Bài IV.1", "Bài IV.2a", "Bài IV.2b", "Bài IV.2c", "Bài V"]
        D["bay"] = sorted(bay, key=lambda r: thu_tu.index(r[0]))

        # ── Kiểm điểm ──
        for b, tong in zip(D["bai"], (2.5, 2.0, 1.0, 4.0, 0.5)):
            assert abs(sum(r[4] for r in b["mt"]) - tong) < 1e-9, (k, b["label"])
            assert f"\\textbf{{({tong:.1f} điểm)}}".replace(".", ",") in b["statement"], (k, b["label"])
            assert abs(sum(tong_diem(a) for a in b["dap_an"]) - tong) < 1e-9, (k, b["label"], sum(tong_diem(a) for a in b["dap_an"]))
        assert sum(len(b["mt"]) for b in D["bai"]) == 12, k
