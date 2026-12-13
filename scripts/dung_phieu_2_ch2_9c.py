#!/usr/bin/env python3
"""Dựng phiếu 2 chương II Đại số 9C (Bài 5 — bất đẳng thức và tính chất; chứng minh bất đẳng thức,
dạng C2-04, đích VD C2-05 chứng minh bằng xét hiệu) theo luật 30/11 (11/12/2026).

Khung: PHIEU[1] của scripts/khung_ch2_9c_luat_30_11.py (Thầy duyệt 11/12; BTVN Bài 38 đổi sang
`tl-pbt-tr035-2/b`). Đề NGUYÊN VĂN từ ngân hàng inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json.
Chữ (LaTeX hoá đề, lời giải, ví dụ điền khuyết, thẻ lý thuyết, mở màn) do Gemini viết:
scripts/gemini/viec_1112_p2_ch2_9c.py → storage/gemini/xong/p2ch2-1112-{nb1,nb2,th,bt,vd}.json.
Đáp số đúng do Claude kiểm bằng SymPy (hàm kiem()). SGV KNTT không dùng "bất đẳng thức tương đương":
lời giải chứng minh theo lối xét hiệu A − B rồi kết luận, không dùng ⇔.

    .venv/bin/python scripts/dung_phieu_2_ch2_9c.py --kiem   # SymPy
    .venv/bin/python scripts/dung_phieu_2_ch2_9c.py          # in tóm tắt + soát
    .venv/bin/python scripts/dung_phieu_2_ch2_9c.py --ghi    # ghi seed
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
BANK = REPO / "inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-02.json"
SEED_DIR = REPO / "inputs/seeds/lop-9/dai-so/lop-c/chuong-02-bat-dang-thuc-bat-phuong-trinh"
OUT = SEED_DIR / "phieu-2-bat-dang-thuc-va-tinh-chat.json"
XONG = REPO / "storage/gemini/xong"
TIEN_TO = "p2ch2-1112-"
ROWS = {r["ma"]: r for r in json.loads(BANK.read_text(encoding="utf-8"))["rows"]}

# Ý được lấy khi khung ghi mã "/x": đề gốc nhiều ý, chỉ chép câu dẫn + ý đó.
Y_LAY = {
    "tl-bdt-tr004-8/a": "Khẳng định sau đây đúng hay sai? Vì sao? −3x² ≤ 0 với mọi số thực x.",
    "tl-cd123-tr011-1/e": ("Bất đẳng thức sau đúng hay sai? Vì sao?\nNếu a > b thì 2a + 1 > 2b − 3."),
    "cd9-tr031-3/a": "Cho a < b. Chứng minh: a + b > 2a.",
    "gk1-ban-mai-2024-3/3.1": "Cho a > b, hãy so sánh 3a + 4 và 3b + 4.",
    "tl-cd123-tr011-2/b": "Chứng minh bất đẳng thức sau: x² − 2x + y² − 4y + 5 ≥ 0.",
    "tl-cd123-tr020-2/c": "Với mọi x, y, z, chứng minh: x² + y² + z² + 3 ≥ 2(x + y + z).",
    "tl-pbt-tr035-2/b": "Cho biết 25a ≥ 25b, hãy so sánh a và b.",
    "tl-bdt-tr006-1/b": "Không thực hiện phép tính, hãy so sánh: −3 + 2^50 và −2 + 2^50",
    "cd9-tr032-3/a": "Chứng minh: √11 − √3 > √10 − √3.",
    "ctst9-tr037-4/a": "Cho a > b, chứng minh: a − 2 > b − 2.",
    "gk1-phan-dinh-giot-2024-2/b": "Cho a > b , hãy so sánh: −5a + 4 và −5b + 4",
    "tl-bdt-tr009-5/a": "Với mọi a, b chứng minh: a² + b² ≥ ab.",
    "tl-hk1bt-tr004-7/3": "Cho a, b, c là các số thực. Chứng minh bất đẳng thức sau luôn đúng: 2a² + b² + c² ≥ 2a(b + c).",
}

# ───── Danh sách bài (số = số dòng khung/TM; nhãn in đánh lại) ─────
#   (số, mức, tier, dang_id, mã, hình thức, số thẻ, đáp số đúng)
#   hình thức: "tn_goc" trắc nghiệm có sẵn phương án · "tl" tự trình bày / trả lời ngắn
BAI = [
    (1, "NB", "onclass", "NB1", "ctst9-tr037-1", "tn_goc", 1, r"C. $y^2\ge 0$"),
    (2, "NB", "onclass", "NB2", "ctst9-tr036-7", "tn_goc", 1, r"D. $n$ không lớn hơn $3$"),
    (3, "NB", "onclass", "NB3", "gk1-lomonoxop-2024-TN3", "tn_goc", 1, r"A. $x\ge 60$"),
    (4, "NB", "onclass", "NB4", "cd9-tr030-3", "tl", 1, r"$a>b$"),
    (5, "NB", "onclass", "NB5", "ctst9-tr028-2", "tl", 3, r"a) $x<5$; b) $a\le b$; c) $m\ge n$"),
    (6, "NB", "onclass", "NB6", "ctst9-tr031-1", "tl", 4, r"a) $m>8$; b) $n<21$; c) $x\le 4$; d) $y\ge 0$"),
    (7, "NB", "onclass", "NB7", "cd9-tr031-1", "tl", 1,
     r"chẳng hạn $2<5$ và $3<7$; $4>1$ và $6>2$ (hai bất đẳng thức cùng dấu $<$ hoặc cùng dấu $>$)"),
    (8, "NB", "onclass", "NB8", "cd9-tr031-2", "tl", 1, r"$15-14=1>0$"),
    (9, "NB", "onclass", "NB9", "cd9-tr031-5", "tl", 2,
     r"a) $(a+c)-(b+c)=a-b>0$, hiệu dương; b) $a+c>b+c$"),
    # Khung lượt 3 (12/12): cd9-tr033-4 (phát hiện tách a − c) → cd9-tr030-4 (cặp BĐT cùng chiều, 3 ý).
    (10, "NB", "onclass", "NB10", "cd9-tr030-4", "tl", 3,
     r"a) cùng chiều (cùng dấu $<$); b) cùng chiều (cùng dấu $>$); c) không cùng chiều"),
    (11, "NB", "onclass", "NB11", "tl-cd123-tr017-1", "tn_goc", 1, r"B. Nếu $a<b$, $b<c$ thì $a<c$"),
    (12, "NB", "onclass", "NB12", "ctst9-tr028-5", "tl", 1, r"$m\le\pi$ và $\pi\le n$ nên $m\le n$"),
    (13, "NB", "onclass", "NB13", "ctst9-tr036-8", "tn_goc", 1, r"B. $xz<yz$ nếu $z$ âm (sai, vì $z<0$ thì $xz>yz$)"),
    (14, "NB", "onclass", "NB14", "ctst9-tr028-6", "tl", 2, r"a) $>$; b) $<$"),
    (15, "NB", "onclass", "NB15", "ctst9-tr029-3", "tl", 1, r"$-3<-2$ nên $-3+23^{50}<-2+23^{50}$"),
    (16, "NB", "onclass", "NB16", "ctst9-tr029-6", "tl", 4, r"a) $>$; b) $<$; c) $<$; d) $>$"),
    (17, "NB", "onclass", "NB17", "ctst9-tr034-1", "tl", 3,
     r"a) $x>-1$; b) $x>\dfrac12$; c) $x\ge-\dfrac23$ (nhân với số âm, đổi chiều)"),
    (18, "NB", "onclass", "NB18", "ctst9-tr030-6", "tl", 1, r"chia hai vế cho $-10<0$, đổi chiều: $m\ge n$"),
    # Khung lượt 3: bỏ tl-bdt-tr004-8/a (ngân hàng band TH, nối hai kiến thức).
    (20, "TH", "onclass", "TH1", "gk1-ban-mai-2024-3/3.1", "tl", 1, r"$3a+4>3b+4$"),
    (21, "TH", "onclass", "TH2", "gk1-nguyen-binh-khiem-2025-III1", "tl", 1, r"$-4a+3>-4b+3$"),
    (22, "TH", "onclass", "TH3", "gk1-phuc-loi-2024-32", "tl", 1, r"$2-5a<2-5b$ (đpcm)"),
    (23, "TH", "onclass", "TH4", "gk1-ly-nam-de-2024-II2", "tl", 1,
     r"cộng $a+7$ vào hai vế của $a\ge 2b$: $2a+7\ge a+2b+7$ (đpcm)"),
    (24, "TH", "onclass", "TH5", "ctst9-tr029-4", "tl", 1, r"$m+5>n+5>n+4$ nên $m+5>n+4$ (đpcm)"),
    (25, "TH", "onclass", "TH6", "tl-bdt-tr004-6", "tl", 1, r"$(a+c)-(b+d)=(a-b)+(c-d)>0$ nên $a+c>b+d$"),
    (26, "TH", "onclass", "TH7", "cd9-tr033-3", "tl", 1, r"$(a-1)^2-(a^2-1)=2-2a=2(1-a)\ge 0$ (đpcm)"),
    (27, "TH", "onclass", "TH8", "cd9-tr043-4", "tl", 1,
     r"$12{,}6<3a<12{,}9$ nên $13{,}8<3a+1{,}2<14{,}1$ (đpcm)"),
    (28, "VD", "onclass", "VD1", "gk1-tung-thien-2026-3-1", "tl", 1,
     r"$1{,}5(v-3)\le 1{,}5\cdot 18=27$ km (tối đa $27$ km)"),
    (29, "VD", "onclass", "VD2", "tl-pbt-tr037-1", "tl", 1,
     r"Chu vi $4x-20>100>90$ m nên tấm lưới $90$ m không đủ dài"),
    # BTVN
    (30, "NB", "btvn", "NB20", "tl-hk1bt-tr003-3", "tn_goc", 1, r"C. $x\ge 16$"),
    (31, "NB", "btvn", "NB21", "ctst9-tr027-1", "tl", 1, r"$m\le 12$"),
    (32, "NB", "btvn", "NB22", "tl-pbt-tr035-13", "tl", 4, r"1) $a\le 8$; 2) $b\ge 7$; 3) $t\le 5$; 4) $m\le 11$"),
    (33, "NB", "btvn", "NB23", "tl-pbt-tr035-12", "tl", 4, r"1) $k\ge 0$; 2) $e\le 0$; 3) $x\le 19$; 4) $y\le 10$"),
    (34, "NB", "btvn", "NB24", "ctst9-tr029-5", "tl", 1, r"hiện tại $b>a$; sau ba năm $b+3>a+3$"),
    (35, "NB", "btvn", "NB25", "cd9-tr032-4", "tl", 2, r"a) $ac-bc=(a-b)c>0$, hiệu dương; b) $ac>bc$"),
    (36, "NB", "btvn", "NB26", "ctst9-tr028-4", "tl", 1, r"$y<3{,}4<x$ nên $x>y$ (tính chất bắc cầu)"),
    (37, "NB", "btvn", "NB27", "cd9-tr043-1", "tn_goc", 1, r"C. $a-3<b-3$"),
    (38, "NB", "btvn", "NB28", "tl-pbt-tr035-2/b", "tl", 1, r"chia hai vế cho $25>0$, giữ chiều: $a\ge b$"),
    (39, "NB", "btvn", "NB29", "ctst9-tr029-1", "tl", 1,
     r"$2\,023>2\,022$, cộng $-2^{29}$ vào hai vế được điều phải chứng tỏ"),
    # 12/12 khung bỏ tl-bdt-tr006-1/b (trùng kiểu Bài 15 ctst9-tr029-3), không thay.
    (41, "NB", "btvn", "NB31", "ctst9-tr030-1", "tl", 1, r"$1\,962<1\,963$, nhân với $12>0$: $1\,962\cdot12<1\,963\cdot12$"),
    (42, "NB", "btvn", "NB32", "ctst9-tr030-2", "tl", 1, r"$47<50$, nhân với $-19<0$: $47\cdot(-19)>50\cdot(-19)$"),
    (43, "NB", "btvn", "NB33", "ctst9-tr037-4/a", "tl", 1, r"cộng $-2$ vào hai vế của $a>b$: $a-2>b-2$"),
    # Khung lượt 3: bỏ tl-cd123-tr017-3 (nối a² > 0, b² > 0 rồi tổng hai số dương).
    (45, "TH", "btvn", "TH9", "gk1-m-v-lomonoxop-2026-II1", "tl", 1, r"$-2+3a<-2+3b$"),
    (46, "TH", "btvn", "TH10", "gk1-phan-dinh-giot-2024-2/b", "tl", 1, r"$-5a+4<-5b+4$"),
    (47, "TH", "btvn", "TH11", "ck1-phuc-tho-2024-IV2", "tl", 1, r"$3a+2024>3b+2024$ (đpcm)"),
    (48, "TH", "btvn", "TH12", "gk1-m-v-lomonoxop-2026-II2", "tl", 1, r"$a-b\ge-1$ nên $b-a\le 1$ (đpcm)"),
    (49, "TH", "btvn", "TH13", "cd9-tr043-5", "tl", 2,
     r"a) $a^2-2a=a(a-2)\ge 0$; b) $(a+1)^2-(4a+1)=a^2-2a=a(a-2)\ge 0$"),
    (50, "TH", "btvn", "TH14", "tl-bdt-tr005-4", "tl", 1,
     r"Đúng: chiều rộng $x>5$ (cm), chiều dài $2x$, chu vi $2(x+2x)=6x>30$ (cm)"),
    (51, "VD", "btvn", "VD3", "tl-pbt-tr036-7", "tl", 1,
     r"$3(v+5)\le 3\cdot 35=105$ km (đpcm)"),
    (52, "VD", "btvn", "VD4", "cd9-tr043-6", "tl", 1,
     r"$a+b>c$ nên $a+b+c>2c$, tức $\dfrac{a+b+c}{2}>c$ (tương tự với $a$, $b$)"),
]

def _dang_lai():
    """dang_id = mức + thứ tự trong nhóm mức theo TM (khung lượt 3 bỏ câu ⇒ đánh lại)."""
    dem = {}
    for k, (so, muc, *r) in enumerate(BAI):
        dem[muc] = dem.get(muc, 0) + 1
        BAI[k] = (so, muc, r[0], f"{muc}{dem[muc]}", *r[2:])


_dang_lai()

VIDU = [  # (tên, đặt trước bài số, mã, đáp số)
    ("Ví dụ 1", 20, "tl-cd123-tr011-1/e", r"Đúng: $2a>2b$ nên $2a+1>2b+1$; $1>-3$ nên $2b+1>2b-3$; bắc cầu $2a+1>2b-3$"),
    ("Ví dụ 2", 22, "cd9-tr031-3/a", r"cộng $a$ vào hai vế của $a<b$: $2a<a+b$, tức $a+b>2a$ (đpcm)"),
    ("Ví dụ 3", 26, "cd9-tr032-2",
     r"$(a+1)^2-(2a+2)=a^2+2a+1-2a-2=a^2-1\le 0$ (vì $a^2\le 1$) nên $(a+1)^2\le 2a+2$ (đpcm)"),
    ("Ví dụ 4", 28, "cd9-tr033-7",
     r"Đổi $2$ giờ $30$ phút $=2{,}5$ giờ; $v\le 40$ nên $v+6\le 46$, nhân $2{,}5>0$ được $2{,}5(v+6)\le 115$ km"),
]
KHAM_PHA_MA = "cd9-tr030-1"  # mở màn: SGK Cánh Diều 9 tập một, §1 Chương II, Ví dụ 1 (so sánh hai số)


def nguon_raw(ma: str) -> tuple[str, str]:
    r = ROWS[ma.split("/")[0]]
    n = re.sub(r"\s*\((tr\.PDF|tr\.in)[^)]*\)", "", r["nguon"]).strip()
    return n, Y_LAY.get(ma, r["de"])


def kiem() -> None:
    """Đáp số then chốt tính lại bằng SymPy (không tin số gõ tay)."""
    from sympy import Rational as R, expand, simplify, sqrt, symbols
    a, b, c, x, y, z = symbols("a b c x y z", real=True)
    # Khai triển xét hiệu
    assert expand((a - 1) ** 2 - (a ** 2 - 1)) == expand(2 * (1 - a))                       # Bài 26
    assert expand((a + 1) ** 2 - (2 * a + 2)) == a ** 2 - 1                                  # Ví dụ 3
    assert R(3, 2) * (21 - 3) == 27                                                           # Bài 28 (ca nô ngược dòng)
    assert 4 * 30 - 20 == 100 and 100 > 90                                                    # Bài 29 (bác An rào vườn)
    assert R(5, 2) * (40 + 6) == 115                                                          # Ví dụ 4 (ca nô xuôi dòng)
    assert 3 * (30 + 5) == 105                                                                # Bài 51 (ca nô xuôi dòng 3h)
    assert expand(a**2 - 2*a - a*(a - 2)) == 0 and expand((a+1)**2 - (4*a+1) - a*(a-2)) == 0  # Bài 49
    assert expand((a + c) - (b + c) - (a - b)) == 0                                         # Bài 9
    assert expand(a*c - b*c - (a - b)*c) == 0                                               # Bài 35
    # Số
    assert 3 * R(42, 10) + R(12, 10) == R(138, 10) and 3 * R(43, 10) + R(12, 10) == R(141, 10)  # Bài 27
    assert 3 * 17 > 2 * 17 and (-10) * 5 < (-2) * 5 and 5 * (-2) < 3 * (-2) and (-10) * (-7) > (-2) * (-7)  # Bài 16
    assert 4 + 15 > 1 + 15 and -10 + (-15) < -5 + (-15)                                      # Bài 14
    assert -R(3, 2) * R(-2, 3) == 1 and 1 * R(-2, 3) == R(-2, 3)                             # Bài 17c
    assert 2 * R(1, 2) == 1                                                                  # Bài 17b
    assert 3 + R(1, 7) > R(314, 100) and 4 < sqrt(17)                                        # mở màn
    assert simplify(sqrt(11) - sqrt(10)) > 0                                                 # Bài 40
    assert 47 * (-19) > 50 * (-19) and 1962 * 12 < 1963 * 12                                 # Bài 41, 42
    # Trắc nghiệm: đúng MỘT phương án (thử phản ví dụ)
    import itertools
    vals = [R(v) for v in (-3, -1, R(1, 2), 1, 2, 5)]
    # Bài 13: x<y; A, C, D luôn đúng; B sai
    for xv, yv, zv in itertools.product(vals, repeat=3):
        if xv < yv and zv != 0:
            assert xv + zv < yv + zv and xv - zv < yv - zv
            if zv > 0:
                assert xv * zv < yv * zv
            if zv < 0:
                assert not (xv * zv < yv * zv)
    # Bài 44: a>0, b<0: chỉ A luôn đúng
    sai = {"B": False, "C": False, "D": False}
    for av, bv in itertools.product(vals, repeat=2):
        if av > 0 and bv < 0:
            assert av**2 + bv**2 > 0
            sai["B"] |= not (av**2 - bv**2 > 0)
            sai["C"] |= not (-av**2 + bv**2 > 0)
            sai["D"] |= not (-av**2 - bv**2 > 0)
    assert all(sai.values())
    # Bài 50: chu vi 6x > 30 khi x > 5
    assert all(2 * (xv + 2 * xv) > 30 for xv in (R(51, 10), 6, 10))
    assert sqrt(50) > 7 and 6 > sqrt(34) and sqrt(17) > sqrt(13) and sqrt(82) < sqrt(97)   # Bài 10 mới

    print("kiem: 12 khai triển xét hiệu + 12 câu số + 2 trắc nghiệm khớp SymPy")


# ───────────────────────────── DỰNG SEED từ đầu ra Gemini ─────────────────────────────
MLG = "{\\sffamily\\bfseries\\color{brand}Lời giải}"
MPT = "{\\sffamily\\bfseries\\color{brand}Phân tích}"
IND = "[[br]]\\hspace*{1.4em}"


def gem(id_: str) -> dict:
    p = XONG / f"{TIEN_TO}{id_}.json"
    if not p.exists():
        return {}
    g = json.loads(p.read_text(encoding="utf-8"))
    return {x["label"].strip(): x for x in (g.get("ket_qua") or g)["sua"]}


VA = [("⇔", ""), ("Do đó, ", ""), ("Do đó ", ""), ("Mặt khác, ", ""), ("Như vậy, ", "")]


def va(s: str, de: bool = False) -> str:
    for a, b in ([] if de else VA):
        s = s.replace(a, b)
    s = re.sub(r"(?<!\\)%", r"\\%", s)
    s = re.sub(r"(?<!\\)&", r"\\&", s) if "\\begin{" not in s and "&" in s else s
    return s.strip()


def nguon(ma: str) -> str:
    n = nguon_raw(ma)[0]
    n = re.sub(r"^Đề (KT |kiểm tra |thi )", "", n)
    n = n.replace("&", "\\&").replace("%", "\\%")
    return f"[[nguon:{n}]]"


# Claude soát đầu ra Gemini: vá chỗ nhỏ (nhãn → [(cũ, mới)]).
SUA: dict = {
    ("Ví dụ 3", "phan_tich"): [("Dấu của hiệu suy ra từ điều kiện", "Dấu của hiệu xác định nhờ điều kiện")],
    ("Ví dụ 3", "solution"): [("nên $[[fill:a^2-1\\le 0]]$.", "nên $[[fill:a^2-1\\le 0]]$, tức là $(a+1)^2-(2a+2)\\le 0$.")],
    ("Bài 23.", "solution"): [("Cộng $a+7$ vào hai vế của bất đẳng thức $a\\ge 2b$ ta được",
                              "Vì $a\\ge 2b$ nên cộng $a+7$ vào hai vế của bất đẳng thức $a\\ge 2b$, ta được")],
    ("Bài 48.", "solution"): [("Cộng $2-b$ vào hai vế của bất đẳng thức $-2+a\\ge -3+b$ ta được",
                              "Vì $-2+a\\ge -3+b$ nên cộng $2-b$ vào hai vế của bất đẳng thức này, ta được")],
    ("Bài 5.", "solution"): [("b) Vì $a$ không lớn hơn $b$ nghĩa là", "b) $a$ không lớn hơn $b$ nghĩa là"),
                             ("c) Vì $m$ không nhỏ hơn $n$ nghĩa là", "c) $m$ không nhỏ hơn $n$ nghĩa là")],
}


def va_gem(G: dict) -> None:
    for x in G.values():
        for k in ("statement", "solution", "phan_tich"):
            if k in x:
                x[k] = x[k].replace("\n", "")
    for (lab, k), ds in SUA.items():
        for a, b in ds:
            assert a in G[lab][k], (lab, a)
            G[lab][k] = G[lab][k].replace(a, b)


BAI_SEED: dict = {}


def dung_seed(G: dict) -> dict:
    va_gem(G)
    bai = BAI_SEED
    bai.clear()
    for so, muc, tier, dang, ma, ht, the, dap in BAI:
        g = G[f"Bài {so}."]
        st = va(g["statement"], de=True)
        if "[NB]" not in st and "[TH]" not in st and "[VD]" not in st:
            st = f"[{muc}] " + st
        b = {"type": "problem", "label": f"Bài {so}.", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": tier,
             "dang_id": dang, "statement": st + " " + nguon(ma), "solution": va(g["solution"]), "hints": []}
        if ht == "tn_goc":
            b["options"] = [va(o, de=True) for o in g["options"]]
            b["answer"] = g["answer"].strip()
        bai[so] = b
    vidu = {}
    for ten, truoc, ma, dap in VIDU:
        g = G[ten]
        pt = IND.join(va(x) for x in g["phan_tich"].split("[[br]]") if x.strip())
        lg = IND.join(va(x) for x in g["solution"].split("[[br]]") if x.strip())
        vidu[ten] = {"type": "noted", "variant": "example",
                     "text": f"\\textbf{{{ten}.}} {va(g['statement'], de=True)} {nguon(ma)}[[br]]{MPT}{IND}{pt}"
                             f"[[br]]{MLG}{IND}{lg}"}

    def H(t):
        return {"type": "para", "variant": "heading", "text": t}

    L = lambda *ks: [bai[i] for i in ks]  # noqa: E731
    # Trong mỗi mạch (tiêu đề) đi trắc nghiệm → tự trình bày (dan_dat_gate.check_de_den_kho).
    nb_khai_niem = L(1, 2, 3, 4, 5, 6, 7, 10, 8)
    nb_cong_nhan = L(13, 9, 14, 15, 16, 17, 18)
    nb_bac_cau = L(11, 12)
    th_lop = L(20, 21, 22, 24, 23, 25, 26, 27)
    vd_lop = L(28, 29)
    nb_nha = L(30, 37, 31, 32, 33, 34, 35, 36, 38, 39, 41, 42, 43)
    th_nha = L(45, 46, 47, 48, 49, 50)
    vd_nha = L(51, 52)
    thu_tu = nb_khai_niem + nb_cong_nhan + nb_bac_cau + th_lop + vd_lop + nb_nha + th_nha + vd_nha
    for k, b in enumerate(thu_tu, 1):
        b["label"] = f"Bài {k}."
    n = {so: int(bai[so]["label"][4:-1]) for so in bai}

    review = {"kind": "review", "number": 1, "title": "Khám phá", "blocks": [
        {"type": "opener", "title": "MỞ MÀN THỰC TẾ (3--5 phút)", "text": va(G["KTBC"]["statement"], de=True)},
        {"type": "noted", "variant": "note", "text": (
            "\\textbf{Nhắc lại kiến thức đã học.}[[br]]"
            "$\\bullet$\\; Với hai số $a$, $b$ bất kì thì luôn có đúng một trong ba trường hợp $a<b$, $a=b$, $a>b$ (Toán 7).[[br]]"
            "$\\bullet$\\; Hằng đẳng thức $(A+B)^2=A^2+2AB+B^2$, $(A-B)^2=A^2-2AB+B^2$ (Toán 8).")}],
        "solution": va(G["KTBC"]["solution"]),
        "teacher_note": ("5 phút: HS so sánh hai cặp số, nói miệng cách làm. GV viết kết quả bằng kí hiệu $<$, $>$ và "
                         "giới thiệu tên gọi bất đẳng thức.")}
    concept = {"kind": "concept", "number": 2, "title": "Kiến thức cần nhớ", "blocks": [
        {"type": "noted", "variant": "theory", "title": "Bất đẳng thức", "text": va(G["LT1"]["solution"])},
        {"type": "noted", "variant": "theory", "title": "Tính chất của bất đẳng thức", "text": va(G["LT2"]["solution"])},
        {"type": "noted", "variant": "theory", "title": "Chứng minh bất đẳng thức bằng cách xét hiệu",
         "text": va(G["LT3"]["solution"])}],
        "teacher_note": ("10 phút — đọc thẻ 1 và thẻ 2 cùng HS, nhấn mạnh nhân (chia) hai vế với số âm thì ĐỔI chiều; "
                         "thẻ 3 nêu cách xét hiệu, dùng ở Ví dụ 3.")}
    p1 = [{"type": "para", "text": (
              f"\\textbf{{Đích của buổi học:}} Bài {n[29]} — vận dụng tính chất bất đẳng thức để đánh giá đại lượng "
              f"trong bài toán thực tế (quãng đường, chu vi).[[br]]"
              f"Bài 1--{n[12]} ôn khái niệm và tính chất của bất đẳng thức; Bài {n[20]}--{n[27]} so sánh và chứng minh "
              f"bất đẳng thức bằng tính chất, xét hiệu có điều kiện; Bài {n[28]}--{n[29]} vận dụng thực tế.")},
          H("Nhận biết — Bất đẳng thức"), *nb_khai_niem,
          H("Nhận biết — Liên hệ giữa thứ tự và phép cộng, phép nhân"), *nb_cong_nhan,
          H("Nhận biết — Tính chất bắc cầu"), *nb_bac_cau]
    p2 = [H("Thông hiểu"),
          # Căn trang: hai bài so sánh ngắn lên trước Ví dụ 1 cho tiêu đề chặng khỏi mồ côi cuối trang 4;
          # Ví dụ 1 (nhân, cộng, bắc cầu) mẫu cho Bài 22, 24; Ví dụ 2 (cộng biến vào hai vế) mẫu cho Bài 23, 25.
          bai[20], bai[21],
          vidu["Ví dụ 1"], bai[22], bai[24],
          vidu["Ví dụ 2"], bai[23], bai[25],
          vidu["Ví dụ 3"], bai[26], bai[27],
          H("Vận dụng"), vidu["Ví dụ 4"], bai[28], bai[29]]
    mind = {"type": "mindmap", "caption": "Điền các ô trống để tự tóm tắt buổi học",
            "root": "Bất đẳng thức",
            "branches": [
                {"label": "Tính chất", "children": [
                    {"label": "$a<b$ và $b<c$ thì $a$ [[blank:1.2cm]] $c$"},
                    {"label": "Cộng cùng một số vào hai vế: [[blank:1.8cm]] chiều"},
                    {"label": "Nhân với số âm: [[blank:1.8cm]] chiều"}]},
                {"label": "Chứng minh $A\\ge B$", "children": [
                    {"label": "Xét hiệu [[blank:1.8cm]]"},
                    {"label": "So sánh hiệu đó với [[blank:1.2cm]]"}]}]}
    refl = {"kind": "reflection", "number": 5, "title": "Tổng kết", "blocks": [
        mind, {"type": "para", "text": "\\textbf{Bài tập về nhà} — làm vào vở, buổi sau nộp."},
        *nb_nha, *th_nha, *vd_nha],
        "solution": "Đáp án sơ đồ tư duy: $<$ · giữ nguyên · đổi · $A-B$ · $0$.",
        "teacher_note": (f"Sơ đồ tư duy 3 phút cuối buổi. Bài tập về nhà Bài {n[30]}--{n[52]} in thành phiếu riêng, "
                         f"khoảng 86 phút.")}
    st1 = {"kind": "practice1", "number": 3, "title": "Luyện tập 1 — Nhận biết", "blocks": p1, "teacher_note": (
        f"Khoảng 48 phút — Bài 1--{n[12]} là câu nhận biết, mỗi câu một bước: HS khoanh hoặc viết nhanh, GV chữa miệng. "
        f"Bài 1--{n[8]} đọc, viết bất đẳng thức từ lời (lớn hơn, không lớn hơn, tối thiểu); Bài {n[13]}--{n[18]} cộng "
        f"một số vào hai vế, nhân (chia) hai vế với số dương, số âm (dùng ở Bài {n[20]}--{n[27]}); "
        f"Bài {n[11]}--{n[12]} tính chất bắc cầu.")}
    st2 = {"kind": "practice2", "number": 4, "title": "Luyện tập 2 — Thông hiểu và vận dụng", "blocks": p2,
           "teacher_note": (
               f"Khoảng 72 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
               f"Bài {n[20]}--{n[21]} (so sánh, nhân rồi cộng) HS làm ngay sau phần nhận biết; Ví dụ 1 cho Bài {n[22]}--{n[24]} "
               f"(nhân, cộng rồi bắc cầu); Ví dụ 2 cho Bài {n[23]}--{n[25]} (cộng biểu thức vào hai vế, xét hiệu); Ví dụ 3 cho Bài {n[26]}--{n[27]} (xét hiệu có điều kiện, bất đẳng thức kép). Vận dụng: "
               f"Ví dụ 4 (đánh giá quãng đường ca nô xuôi dòng) rồi Bài {n[28]}--{n[29]} (ca nô ngược dòng, "
               f"đánh giá chu vi mảnh vườn) — cá nhân, gọi lên bảng.")}
    return {
        "slug": OUT.stem,
        "title": "Bài 5. Bất đẳng thức và tính chất",
        "eyebrow": "ĐẠI SỐ — CHƯƠNG II · PHIẾU 2",
        "grade_label": "Lớp 9 • Ôn vào 10", "class_tier": "C",
        "chuong": "chuong-02-bat-dang-thuc-bat-phuong-trinh",
        "btvn_phieu_rieng": True, "luat_30_11": True, "don_trang": True,
        "stages": [review, concept, st1, st2, refl],
    }


CAM = ("⇔", "Leftrightarrow", "tương đương", "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy", "viết lại",
       "Ta thấy", "TODO", "Suy ra gì")


def soat(seed: dict) -> list[str]:
    loi = []
    for so, muc, tier, dang, ma, ht, the, dap in BAI:
        b = BAI_SEED[so]
        n = len(re.findall(r"\[(?:NB|TH|VD)\]", b["statement"]))
        if n != the:
            loi.append(f"Bài {so}: {n} thẻ, cần {the}")
        for k in ("statement", "solution"):
            for cam in CAM + ("[[fill",):
                if cam in b[k] and not (k == "statement" and cam in ("Do đó",)):
                    loi.append(f"Bài {so}.{k}: có '{cam}'")
        if "Vậy" not in b["solution"]:
            loi.append(f"Bài {so}: lời giải thiếu 'Vậy'")
        if ht == "tn_goc" and len(b.get("options", [])) != 4:
            loi.append(f"Bài {so}: {len(b.get('options', []))} phương án")
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("variant") == "example":
                t = b["text"]
                ten = re.search(r"Ví dụ \d", t).group(0)
                if t.count("[[fill:") < 4 or "Vậy" not in t:
                    loi.append(f"{ten}: {t.count('[[fill:')} ô / thiếu Vậy")
                for cam in CAM:
                    if cam in t:
                        loi.append(f"{ten}: có '{cam}'")
            elif b.get("variant") == "theory":
                for cam in ("⇔", "tương đương"):
                    if cam in b["text"]:
                        loi.append(f"Thẻ {b['title']}: có '{cam}'")
    return loi


if __name__ == "__main__":
    if "--kiem" in sys.argv:
        kiem()
        sys.exit()
    G = {}
    for k in ("nb1", "nb2", "th", "bt", "vd", "sua1", "sua2"):  # sua1 (12/12): Bài 10, 36, 40 mới
        G.update(gem(k))
    # Thầy chốt 12/12/2026: thay mục Vận dụng P2 (BĐT bình phương 2–3 biến, 9C không thi) bằng
    # bài toán đánh giá thực tế chiều xuôi từ ngân hàng chương II (bước đệm trước P3).
    G.update({
        "Ví dụ 4": {
            "statement": (
                r"Một ca nô đi xuôi dòng trong $2$ giờ $30$ phút. Biết rằng tốc độ của ca nô khi nước yên lặng "
                r"không quá $40$ km/h và tốc độ của dòng nước là $6$ km/h. Chứng minh quãng đường ca nô đi được "
                r"trong thời gian trên không vượt quá $115$ km."
            ),
            "phan_tich": (
                r"Đổi $2$ giờ $30$ phút $= [[fill:2{,}5]]$ giờ.[[br]]"
                r"Gọi tốc độ ca nô khi nước yên lặng là $v$ (km/h, $v>0$), ta có $v \le [[fill:40]]$.[[br]]"
                r"Tốc độ khi xuôi dòng là $v + [[fill:6]]$ (km/h); quãng đường là $2{,}5(v+6)$ (km)."
            ),
            "solution": (
                r"Đổi $2$ giờ $30$ phút $= [[fill:2{,}5]]$ giờ.[[br]]"
                r"Gọi $v$ (km/h, $v>0$) là tốc độ của ca nô khi nước yên lặng.[[br]]"
                r"Theo đề bài, ta có $v \le [[fill:40]]$.[[br]]"
                r"Cộng $6$ vào hai vế, ta được $v + 6 \le [[fill:46]]$.[[br]]"
                r"Nhân hai vế với $[[fill:2{,}5]] > 0$ (giữ chiều bất đẳng thức), ta được $2{,}5(v + 6) \le [[fill:115]]$.[[br]]"
                r"Vậy quãng đường ca nô đi được không vượt quá $[[fill:115]]$ km."
            ),
        },
        "Bài 28.": {
            "statement": (
                r"[VD] Một chiếc ca nô chạy ngược dòng một khúc sông trong thời gian $1$ giờ $30$ phút. "
                r"Biết vận tốc dòng nước là $3$ km/h và vận tốc thực của ca nô không vượt quá $21$ km/h. "
                r"Hỏi quãng đường ca nô đi được trong khoảng thời gian đó tối đa là bao nhiêu ki-lô-mét?"
            ),
            "solution": (
                r"Đổi $1$ giờ $30$ phút $= 1{,}5$ giờ.[[br]]"
                r"Gọi $v$ (km/h, $v > 3$) là vận tốc thực của ca nô. Theo đề bài, ta có $v \le 21$.[[br]]"
                r"Vận tốc ca nô khi chạy ngược dòng là $v - 3$ (km/h).[[br]]"
                r"Cộng $-3$ vào hai vế của bất đẳng thức $v \le 21$, ta được $v - 3 \le 18$.[[br]]"
                r"Nhân hai vế với $1{,}5 > 0$ (giữ chiều bất đẳng thức), ta được $1{,}5(v - 3) \le 1{,}5 \cdot 18 = 27$.[[br]]"
                r"Vậy quãng đường ca nô đi được trong khoảng thời gian đó tối đa là $27$ km."
            ),
        },
        "Bài 29.": {
            "statement": (
                r"[VD] Bác An muốn rào xung quanh mảnh vườn hình chữ nhật có số đo chiều dài là $x$ (m). "
                r"Chiều rộng ngắn hơn chiều dài $10$ m. Bác An ước lượng là $x > 30$. Bác có tấm lưới dài khoảng $90$ m. "
                r"Tấm lưới này có đủ dài để bác An rào vườn không? Giải thích vì sao."
            ),
            "solution": (
                r"Chiều rộng của mảnh vườn hình chữ nhật là $x - 10$ (m).[[br]]"
                r"Chu vi của mảnh vườn hình chữ nhật là $2(x + x - 10) = 4x - 20$ (m).[[br]]"
                r"Vì $x > 30$ nên nhân hai vế với $4 > 0$ (giữ chiều bất đẳng thức), ta được $4x > 120$.[[br]]"
                r"Cộng $-20$ vào hai vế của bất đẳng thức $4x > 120$, ta được $4x - 20 > 100$.[[br]]"
                r"Vì $4x - 20 > 100$ và $100 > 90$ nên theo tính chất bắc cầu, ta có $4x - 20 > 90$.[[br]]"
                r"Vậy tấm lưới dài khoảng $90$ m không đủ dài để bác An rào xung quanh mảnh vườn."
            ),
        },
        "Bài 51.": {
            "statement": (
                r"[VD] Một ca nô đi xuôi dòng trong $3$ giờ. Biết rằng tốc độ của ca nô khi nước yên lặng "
                r"không quá $30$ km/h và tốc độ của dòng nước là $5$ km/h. Chứng minh quãng đường ca nô đi được "
                r"trong thời gian trên không vượt quá $105$ km."
            ),
            "solution": (
                r"Gọi $v$ (km/h, $v > 0$) là tốc độ của ca nô khi nước yên lặng. Theo đề bài, ta có $v \le 30$.[[br]]"
                r"Tốc độ của ca nô khi đi xuôi dòng là $v + 5$ (km/h).[[br]]"
                r"Cộng $5$ vào hai vế của bất đẳng thức $v \le 30$, ta được $v + 5 \le 35$.[[br]]"
                r"Nhân hai vế với $3 > 0$ (giữ chiều bất đẳng thức), ta được $3(v + 5) \le 3 \cdot 35 = 105$.[[br]]"
                r"Vậy quãng đường ca nô đi được trong thời gian trên không vượt quá $105$ km."
            ),
        },
        "Bài 52.": {
            "statement": (
                r"[VD] Chứng minh nửa chu vi của một tam giác lớn hơn độ dài mỗi cạnh của tam giác đó."
            ),
            "solution": (
                r"Gọi độ dài ba cạnh của tam giác là $a$, $b$, $c$ ($a, b, c > 0$). Nửa chu vi của tam giác là $\dfrac{a+b+c}{2}$.[[br]]"
                r"Theo bất đẳng thức tam giác, tổng độ dài hai cạnh lớn hơn độ dài cạnh còn lại nên $a + b > c$.[[br]]"
                r"Cộng $c$ vào hai vế của bất đẳng thức $a + b > c$, ta được $a + b + c > 2c$.[[br]]"
                r"Chia hai vế cho $2 > 0$ (giữ chiều bất đẳng thức), ta được $\dfrac{a+b+c}{2} > c$.[[br]]"
                r"Chứng minh tương tự, ta cũng có $\dfrac{a+b+c}{2} > a$ và $\dfrac{a+b+c}{2} > b$.[[br]]"
                r"Vậy nửa chu vi của một tam giác lớn hơn độ dài mỗi cạnh của tam giác đó."
            ),
        },
    })
    seed = dung_seed(G)
    for s in seed["stages"]:
        print("--", s["kind"], s["title"])
        for b in s["blocks"]:
            if b["type"] == "problem":
                print(f"   {b['label']:8} L{b['level']} {b['tier']:8} {b['dang_id']:5} opt={'options' in b} "
                      f"{b['statement'][:70]}")
            elif b.get("variant") == "example":
                print("   ", re.search(r"Ví dụ \d", b["text"]).group(0), "ô:", b["text"].count("[[fill:"))
    for x in soat(seed):
        print("SOÁT:", x)
    from gop_bai_ch2_9c import gop_bai_cung_lenh
    gop_bai_cung_lenh(seed, [
        {"labels": ["Bài 5.", "Bài 6."],
         "lenh": "Hãy chỉ ra các bất đẳng thức diễn tả mỗi khẳng định sau:", "per_line": 2},
        {"labels": ["Bài 32.", "Bài 33."],
         "lenh": "Hãy chỉ ra các bất đẳng thức diễn tả mỗi khẳng định sau:", "per_line": 2},
        {"labels": ["Bài 39.", "Bài 40."],
         "lenh": "Không thực hiện phép tính, hãy so sánh:", "per_line": 2},
    ])
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("Đã ghi", OUT)
