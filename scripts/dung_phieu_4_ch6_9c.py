#!/usr/bin/env python3
"""Dựng lại phiếu 4 chương VI 9C (Bài 21 — giải bài toán bằng cách lập phương trình) theo luật 30/11.

Khung: thuyết minh chương VI (scripts/tm_ch6_9c_luat_30_11.py, phiếu "4": 27 dòng lớp + 17 dòng BTVN).
Nội dung tái dùng từ seed cũ (sao lưu storage/thung-rac/2026-12-04-chuong-06-9c/…): lý thuyết, 7 ví dụ,
lời giải đã kiểm. Câu NB mới chép NGUYÊN VĂN (Thầy 04/12: không tự soạn):
  S2 = inputs/refs/tailieuthamkhao/phuongtrinhbac2vaViete.pdf Chủ đề 5, trắc nghiệm Câu 11 (PDF tr. 16);
  SGK Toán 9 tập một, HĐ5 ý a (tr. 29) và Bài tập 2.5a (tr. 30).
Rà NB theo luật Thầy 04/12 (một bước, phục vụ bài sau, không lặp, không tự soạn):
  bỏ 3 dòng ⚠️ TỰ SOẠN (TM 1 ý 2, TM 9, TM 12); TM 2 (SGK8 2.25a, cần hình, không bài nào dùng) thay bằng
  câu hình chữ nhật tách từ HK2 Gia Lâm (chuyển từ BTVN dòng 33 c, d lên); TM 13 trùng ý TM 14 (2.5a) ⇒ bỏ;
  TM 16 năm ý đổi phút ⇒ giữ 2; TM 17 bỏ ý f, g (trùng TM 15, TM 14). Thiếu giờ ⇒ kéo 3 bài TH BTVN
  (TM 37, 39, 41) lên lớp, đặt sau ví dụ cùng dạng.
Đáp số TH/VD giữ từ seed cũ (đã kiểm); bài mới kiểm SymPy ở scripts/kiem_phieu_4_ch6_9c.py.

    .venv/bin/python scripts/dung_phieu_4_ch6_9c.py          # in tóm tắt
    .venv/bin/python scripts/dung_phieu_4_ch6_9c.py --ghi    # ghi seed
"""
import copy
import json
import re
import sys
from pathlib import Path

CU = Path("storage/thung-rac/2026-12-04-chuong-06-9c/seed-truoc-dung-lai-luat-30-11/"
          "phieu-4-giai-bai-toan-bang-cach-lap-phuong-trinh.json")
OUT = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/"
           "phieu-4-giai-bai-toan-bang-cach-lap-phuong-trinh.json")
H = r"[[br]]\hspace*{1.4em}"
S2 = "tài liệu tham khảo Chủ đề 5"
SGK9_1 = "SGK Toán 9 tập một"
QQ = r"\qquad "

cu = json.loads(CU.read_text(encoding="utf-8"))
BAI = {b["label"]: b for s in cu["stages"] for b in s["blocks"] if b.get("type") == "problem"}
VIDU = {}
for s in cu["stages"]:
    for b in s["blocks"]:
        m = re.search(r"\\textbf\{(Ví dụ \d+)\.\}", b.get("text", "")) if b.get("variant") == "example" else None
        if m:
            VIDU[m.group(1)] = b


def P(muc, dang, de, giai, options=None, answer=""):
    b = {"type": "problem", "label": "", "level": {"NB": 1, "TH": 2, "VD": 3}[muc], "tier": "onclass",
         "dang_id": dang, "statement": de, "solution": giai, "hints": []}
    if options:
        b["options"] = options
    if answer:
        b["answer"] = answer
    return b


def cu_bai(nhan_cu, dang, **sua):
    b = copy.deepcopy(BAI[nhan_cu])
    b.update(dang_id=dang, **sua)
    return b


def heading(t):
    return {"type": "para", "variant": "heading", "text": t}


def y_le(nhan_cu):
    """Tách đề nhiều ý 'Mở.[[br]]a) [NB] …[[br]]b) …' → (mở, {chữ: đề ý}); lời giải → {chữ: giải ý}."""
    de = BAI[nhan_cu]["statement"].split("[[br]]")
    giai = BAI[nhan_cu]["solution"].split("[[br]]")
    Y = {d[0]: d[3:] for d in de[1:]}
    G = {g[0]: g[3:] for g in giai}
    return de[0], Y, G


def ghep(mo, y, g, chon, sua=()):
    """Ghép lại các ý `chon` (theo thứ tự), đánh lại a), b), …; `sua` thay chữ sau khi ghép."""
    de, giai = [mo], []
    for i, c in enumerate(chon):
        moi = "abcdefghi"[i]
        de.append(f"{moi}) {y[c]}")
        giai.append(f"{moi}) {g[c]}")
    de, giai = "[[br]]".join(de), "[[br]]".join(giai)
    for a, b in sua:
        assert a in de or a in giai, a
        de, giai = de.replace(a, b), giai.replace(a, b)
    return de, giai


# ───────────────────────── NHẬN BIẾT (trên lớp), khoá = số dòng TM ─────────────────────────
NB = {}
NB[1] = P("NB", "NB1",
          r"[NB] Một xưởng có kế hoạch in xong $6\,000$ quyển sách giống nhau trong một thời gian quy định, biết số "
          r"quyển sách in được trong một ngày là bằng nhau. Để hoàn thành sớm kế hoạch, mỗi ngày xưởng đã in nhiều hơn "
          r"$300$ quyển sách so với số quyển sách phải in trong một ngày theo kế hoạch, nên xưởng đã in xong "
          r"$6\,000$ quyển sách nói trên sớm hơn kế hoạch $1$ ngày. Gọi $x$ (quyển sách) là số quyển sách xưởng in "
          r"được trong mỗi ngày theo kế hoạch ($x\in\mathbb N^*$). Khi đó phương trình thể hiện mối quan hệ giữa "
          rf"thời gian in thực tế so với kế hoạch là: [[nguon:{S2}, trắc nghiệm Câu 11]]",
          r"Số ngày in theo kế hoạch là $\dfrac{6\,000}{x}$ (ngày)."
          + H + r"Thực tế mỗi ngày xưởng in được $x+300$ (quyển sách) nên số ngày in thực tế là "
          r"$\dfrac{6\,000}{x+300}$ (ngày)."
          + H + r"Vì xưởng in xong sớm hơn kế hoạch $1$ ngày nên ta có phương trình "
          r"$\dfrac{6\,000}{x}-\dfrac{6\,000}{x+300}=1$."
          + H + "Vậy chọn A.",
          options=[r"$\dfrac{6\,000}{x}-\dfrac{6\,000}{x+300}=1$.", r"$\dfrac{6\,000}{x-300}-\dfrac{6\,000}{x}=1$.",
                   r"$\dfrac{x+300}{6\,000}-\dfrac{x}{6\,000}=1$.", r"$\dfrac{6\,000}{x+300}-1=\dfrac{6\,000}{x}$."],
          answer="A")

mo27, y27, g27 = y_le("Bài 27.")
NB[2] = P("NB", "NB2",
          r"Mảnh đất hình chữ nhật có chiều dài hơn chiều rộng $2$ m, gọi chiều rộng là $x$ (m, $x>0$). "
          r"[[nguon:tách từ HK2 Phòng GD\&ĐT Gia Lâm, 2024--2025]]"
          r"[[br]]a) [NB] Viết chiều dài của mảnh đất theo $x$."
          r"[[br]]b) [NB] Viết diện tích của mảnh đất theo $x$.",
          r"a) Chiều dài của mảnh đất là $x+2$ (m).[[br]]b) Diện tích của mảnh đất là $x(x+2)$ ($\text{m}^2$).")
NB[3] = cu_bai("Bài 2.", "NB3")
NB[4] = cu_bai("Bài 3.", "NB4")
NB[5] = cu_bai("Bài 4.", "NB5")
NB[6] = cu_bai("Bài 5.", "NB6")
NB[7] = P("NB", "NB7",
          r"[NB] Xét phương trình $\dfrac{x+3}{x}=\dfrac{x+9}{x-3}$. Tìm điều kiện xác định của phương trình. "
          rf"[[nguon:{SGK9_1}, tr.~29, HĐ5 ý a]]",
          r"Phương trình xác định khi các mẫu khác $0$, tức là $x\ne 0$ và $x-3\ne 0$."
          + H + r"Vậy điều kiện xác định của phương trình là $x\ne 0$ và $x\ne 3$.",
          answer=r"$x\ne 0$ và $x\ne 3$")
NB[8] = cu_bai("Bài 1.", "NB8")
NB[10] = cu_bai("Bài 9.", "NB10")
NB[11] = cu_bai("Bài 11.", "NB11")
NB[14] = P("NB", "NB14",
           r"[NB] Hai người cùng làm chung một công việc thì xong trong $8$ giờ. Hai người cùng làm được $4$ giờ thì "
           r"người thứ nhất bị điều đi làm công việc khác. Người thứ hai tiếp tục làm việc trong $12$ giờ nữa thì xong "
           r"công việc. Gọi $x$ là thời gian người thứ nhất làm một mình xong công việc (đơn vị tính là giờ, $x>0$). "
           rf"Hãy biểu thị theo $x$: [[nguon:{SGK9_1}, Bài tập 2{{.}}5a]]"
           r"[[br]]-- Khối lượng công việc mà người thứ nhất làm được trong $1$ giờ;"
           r"[[br]]-- Khối lượng công việc mà người thứ hai làm được trong $1$ giờ.",
           r"Người thứ nhất làm một mình xong công việc trong $x$ giờ nên trong $1$ giờ người thứ nhất làm được "
           r"$\dfrac{1}{x}$ (công việc)."
           + H + r"Hai người cùng làm thì xong trong $8$ giờ nên trong $1$ giờ cả hai người làm được $\dfrac18$ (công việc)."
           + H + r"Vậy trong $1$ giờ người thứ nhất làm được $\dfrac1x$ (công việc), người thứ hai làm được "
           r"$\dfrac18-\dfrac1x$ (công việc).")
NB[15] = cu_bai("Bài 12.", "NB15")
mo13, y13, g13 = y_le("Bài 13.")
de16, giai16 = ghep(mo13, y13, g13, "ae")
NB[16] = cu_bai("Bài 13.", "NB16", statement=de16.replace(r"[[br]]b) ", ";" + QQ + "b) ") + ".",
               solution=giai16)
mo14, y14, g14 = y_le("Bài 14.")
de17, giai17 = ghep(mo14, y14, g14, "abcde")
NB[17] = cu_bai("Bài 14.", "NB17", statement=de17, solution=giai17)

# ───────────────────────── THÔNG HIỂU, VẬN DỤNG (trên lớp) ─────────────────────────


def nguon(nhan_cu):
    m = re.search(r" ?\[\[nguon:[^\]]*\]\]", BAI[nhan_cu]["statement"])
    return m.group(0)


def chi_de(nhan_cu):
    """Đề gốc, bỏ các ý a) b) c) [NB]/[TH] đã chia."""
    de = BAI[nhan_cu]["statement"].split("[[br]]")[0]
    return "[TH] " + de


def sau(nhan_cu, y, moc):
    """Phần lời giải ý `y` cũ từ ngay sau `moc` (bỏ câu 'Theo câu …')."""
    g = {s[0]: s[3:] for s in BAI[nhan_cu]["solution"].split("[[br]]") if re.match(r"^[a-c]\) ", s)}
    full = BAI[nhan_cu]["solution"]
    i = full.index(f"{y}) ")
    phan = full[i + 3:]
    assert moc in phan, (nhan_cu, moc)
    return phan[phan.index(moc) + len(moc):]


TH = {}
TH[18] = cu_bai("Bài 6.", "TH1", statement=chi_de("Bài 6."), solution=(
    r"Gọi chiều rộng của mảnh vườn là $x$ (m). Điều kiện: $x>0$."
    + H + r"Khi đó, chiều dài của mảnh vườn là $x+6$ (m) và diện tích của mảnh vườn là $x(x+6)$ ($\text{m}^2$)."
    + H + r"Theo đề bài, ta có phương trình $x(x+6)=280$" + sau("Bài 6.", "c", r"$x(x+6)=280$")))
TH[19] = cu_bai("Bài 7.", "TH2", statement=chi_de("Bài 7."), solution=(
    r"Gọi số sản phẩm tổ phải làm mỗi ngày theo kế hoạch là $x$ (sản phẩm). Điều kiện: $x\in\mathbb N^*$."
    + H + r"Số ngày tổ làm xong $300$ sản phẩm theo kế hoạch là $\dfrac{300}{x}$ (ngày)."
    + H + r"Thực tế mỗi ngày tổ làm được $x+10$ (sản phẩm) nên số ngày tổ làm xong $300$ sản phẩm trong thực tế là "
    r"$\dfrac{300}{x+10}$ (ngày)."
    + H + r"Vì tổ hoàn thành sớm hơn kế hoạch $1$ ngày nên ta có phương trình $\dfrac{300}{x}-\dfrac{300}{x+10}=1$"
    + sau("Bài 7.", "c", r"$\dfrac{300}{x}-\dfrac{300}{x+10}=1$")))
TH[20] = cu_bai("Bài 8.", "TH3")
TH[21] = cu_bai("Bài 15.", "TH4", statement=chi_de("Bài 15."), solution=(
    r"Gọi vận tốc của ca nô khi nước yên lặng là $x$ (km/h). Điều kiện: $x>4$."
    + H + r"Vận tốc xuôi dòng là $x+4$ (km/h), vận tốc ngược dòng là $x-4$ (km/h)."
    + H + r"Thời gian xuôi dòng là $\dfrac{30}{x+4}$ (giờ), thời gian ngược dòng là $\dfrac{30}{x-4}$ (giờ)."
    + H + r"Vì tổng thời gian là $4$ giờ nên ta có phương trình $\dfrac{30}{x+4}+\dfrac{30}{x-4}=4$"
    + sau("Bài 15.", "c", r"$\dfrac{30}{x+4}+\dfrac{30}{x-4}=4$")))
TH[22] = cu_bai("Bài 16.", "TH5", statement=chi_de("Bài 16."), solution=(
    r"Gọi vận tốc của máy bay lúc đi là $x$ (km/h). Điều kiện: $x>0$."
    + H + r"Đổi $96$ phút $=\dfrac{8}{5}$ giờ."
    + H + r"Thời gian bay lúc đi là $\dfrac{1\,200}{x}$ (giờ), thời gian bay lúc về là $\dfrac{1\,200}{x+100}$ (giờ)."
    + H + r"Theo đề bài, ta có phương trình"
    + sau("Bài 16.", "b", r"Theo câu a), ta có phương trình")))
TH[23] = cu_bai("Bài 17.", "TH6", statement=chi_de("Bài 17."), solution=(
    r"Gọi vận tốc của xe máy là $x$ (km/h). Điều kiện: $x>0$."
    + H + r"Đổi $30\ \text{phút}=\dfrac{1}{2}\ \text{giờ}$."
    + H + r"Vận tốc của ô tô là $x+20$ (km/h)."
    + H + r"Thời gian xe máy đi hết quãng đường AB là $\dfrac{120}{x}$ (giờ), thời gian ô tô đi hết quãng đường AB là "
    r"$\dfrac{120}{x+20}$ (giờ)."
    + H + r"Vì ô tô đến B sớm hơn xe máy $\dfrac{1}{2}$ giờ nên ta có phương trình"
    + sau("Bài 17.", "b", r"nên theo câu a), ta có phương trình")))
TH[24] = cu_bai("Bài 18.", "TH7")
TH[25] = cu_bai("Bài 19.", "TH8", statement=chi_de("Bài 19."), solution=(
    r"Gọi thời gian người thứ nhất làm một mình xong công việc là $x$ (giờ). Điều kiện: $x>\dfrac{18}{5}$."
    + H + r"Thời gian người thứ hai làm một mình xong công việc là $x+3$ (giờ)."
    + H + r"Đổi $3\ \text{giờ}\ 36\ \text{phút}=\dfrac{18}{5}\ \text{giờ}$ nên trong $1$ giờ, cả hai người cùng làm được "
    r"$1:\dfrac{18}{5}=\dfrac{5}{18}$ (công việc)."
    + H + r"Trong $1$ giờ, người thứ nhất làm được $\dfrac{1}{x}$ (công việc), người thứ hai làm được "
    r"$\dfrac{1}{x+3}$ (công việc)."
    + H + r"Theo đề bài, ta có phương trình" + sau("Bài 19.", "c", r"Theo câu b), ta có phương trình")))
VD = {26: cu_bai("Bài 20.", "VD1"), 27: cu_bai("Bài 21.", "VD2")}

# ───────────────────────── BTVN ─────────────────────────
BT_NB = {28: cu_bai("Bài 22.", "NB18"), 29: cu_bai("Bài 23.", "NB19"), 30: cu_bai("Bài 24.", "NB20"),
         31: cu_bai("Bài 25.", "NB21"), 32: cu_bai("Bài 26.", "NB22")}
de33, giai33 = ghep(mo27, y27, g27, "abefghi",
                    sua=[("Với mảnh đất ở câu e)", "Với mảnh đất ở câu c)"),
                         ("Với tổ công nhân ở câu g)", "Với tổ công nhân ở câu e)")])
BT_NB[33] = cu_bai("Bài 27.", "NB23", statement=de33, solution=giai33)
BT_NB[34] = cu_bai("Bài 28.", "NB24")
BT_TH = {35 + i: cu_bai(f"Bài {29 + i}.", f"TH{9 + i}") for i in range(8)}
BT_VD = {43: cu_bai("Bài 37.", "VD3"), 44: cu_bai("Bài 38.", "VD4")}
# Kéo 3 bài TH lên lớp (thiếu giờ sau khi rà NB), đặt sau ví dụ cùng dạng.
LEN = {k: BT_TH.pop(k) for k in (37, 39, 41)}
for b in LEN.values():
    b["tier"] = "onclass"

# ───────────────────────── RÀ LẠI NB (Thầy 05/12) ─────────────────────────
# Thầy: "Câu 3 chắc hẳn không phải nhận biết? Nó hỏi câu riêng biệt về kiến thức bình thường thôi ấy."
# ⇒ NB chỉ là câu hỏi riêng về kiến thức chung (công thức, đổi đơn vị, ĐKXĐ, khử mẫu, giải PT bậc hai).
# Bỏ mọi câu gắn vào tình huống một đề (chọn PT xưởng in, Đ/S điều kiện số xe/ca nô/vòi nước, viết đại lượng
# theo x trong đề, SGK 2.5a), cả trên lớp lẫn BTVN. Thêm: TM 9 = SGK 6.19b (giải PT bằng công thức nghiệm),
# TM 13 (1 giờ làm được 1/t) trả lại, vận tốc ngược dòng (BTVN dòng 29) lên lớp. Bù giờ: kéo thêm 2 TH BTVN
# (TM 38, 40) lên lớp; BTVN thêm 6 bài TH nguyên đề trong ngân hàng (chưa dùng ở chương VI).
NB[9] = P("NB", "NB9",
          r"[NB] Sử dụng công thức nghiệm, giải phương trình $3x^2-9x+3=0$. "
          r"[[nguon:SGK Toán 9 tập hai, Bài tập 6{.}19b]]",
          r"Ta có $a=3$, $b=-9$, $c=3$, $\Delta=(-9)^2-4\cdot 3\cdot 3=81-36=45>0$, $\sqrt\Delta=3\sqrt5$."
          + H + r"Phương trình có hai nghiệm phân biệt $x_1=\dfrac{9+3\sqrt5}{6}=\dfrac{3+\sqrt5}{2}$, "
          r"$x_2=\dfrac{9-3\sqrt5}{6}=\dfrac{3-\sqrt5}{2}$."
          + H + r"Vậy phương trình có hai nghiệm $x_1=\dfrac{3+\sqrt5}{2}$ và $x_2=\dfrac{3-\sqrt5}{2}$.",
          answer=r"$\dfrac{3\pm\sqrt5}{2}$")
NB[13] = cu_bai("Bài 10.", "NB13")
NB_NGUOC = BT_NB.pop(29)
NB_NGUOC["tier"] = "onclass"
de16, giai16 = ghep(mo13, y13, g13, "ace")
NB[16] = cu_bai("Bài 13.", "NB16", statement=de16.replace(r"[[br]]b) ", ";" + QQ + "b) ").replace(
    r"[[br]]c) ", ";" + QQ + "c) ") + ".", solution=giai16)
for k in (30, 31, 33, 34):  # câu gắn tình huống
    BT_NB.pop(k)
LEN.update({k: BT_TH.pop(k) for k in (38, 40)})
for b in LEN.values():
    b["tier"] = "onclass"

DD = r"đề minh họa tuyển sinh lớp 10, Phòng GD\&ĐT Đống Đa, "
NH = [  # (dang, đề, nguồn, lời giải) — bài TH mới cho BTVN, nguyên đề ngân hàng
    ("TH17", r"Một mảnh đất hình chữ nhật có chiều dài hơn chiều rộng $2$ m và diện tích bằng $24\ \text{m}^2$. "
             r"Tính chiều dài, chiều rộng và chu vi của mảnh đất đó.",
     r"HK2 Phòng GD\&ĐT Gia Lâm, 2024--2025",
     r"Gọi chiều rộng của mảnh đất là $x$ (m). Điều kiện: $x>0$."
     + H + r"Chiều dài của mảnh đất là $x+2$ (m)."
     + H + r"Theo đề bài, ta có phương trình $x(x+2)=24$, hay $x^2+2x-24=0$."
     + H + r"Ta có $\Delta=2^2-4\cdot 1\cdot(-24)=100$, $\sqrt\Delta=10$."
     + H + r"Phương trình có hai nghiệm $x_1=\dfrac{-2+10}{2}=4$, $x_2=\dfrac{-2-10}{2}=-6$."
     + H + r"Giá trị $x_1=4$ thỏa mãn điều kiện, $x_2=-6$ không thỏa mãn điều kiện."
     + H + r"Khi đó, chiều dài của mảnh đất là $4+2=6$ (m), chu vi của mảnh đất là $2\cdot(6+4)=20$ (m)."
     + H + r"Vậy mảnh đất có chiều dài $6$ m, chiều rộng $4$ m và chu vi $20$ m."),
    ("TH18", r"Một mảnh đất hình chữ nhật có diện tích là $600\ \text{m}^2$. Nếu tăng chiều rộng thêm $4$ m và giảm "
             r"chiều dài đi $5$ m thì diện tích mảnh đất không đổi. Tính chu vi mảnh đất đó.",
     DD + r"đề 10 (THCS Nguyễn Trường Tộ), 2025--2026",
     r"Gọi chiều rộng của mảnh đất là $x$ (m). Điều kiện: $x>0$."
     + H + r"Chiều dài của mảnh đất là $\dfrac{600}{x}$ (m)."
     + H + r"Sau khi thay đổi, chiều rộng là $x+4$ (m), chiều dài là $\dfrac{600}{x}-5$ (m)."
     + H + r"Theo đề bài, ta có phương trình $(x+4)\left(\dfrac{600}{x}-5\right)=600$."
     + H + r"Nhân hai vế với $x$, ta được $(x+4)(600-5x)=600x$, hay $-5x^2-20x+2\,400=0$, tức là $x^2+4x-480=0$."
     + H + r"Ta có $\Delta=4^2-4\cdot 1\cdot(-480)=1\,936$, $\sqrt\Delta=44$."
     + H + r"Phương trình có hai nghiệm $x_1=\dfrac{-4+44}{2}=20$, $x_2=\dfrac{-4-44}{2}=-24$."
     + H + r"Giá trị $x_1=20$ thỏa mãn điều kiện, $x_2=-24$ không thỏa mãn điều kiện."
     + H + r"Khi đó, chiều dài của mảnh đất là $\dfrac{600}{20}=30$ (m), chu vi là $2\cdot(30+20)=100$ (m)."
     + H + r"Vậy chu vi mảnh đất là $100$ m."),
    ("TH19", r"Một công nhân phải làm $480$ sản phẩm trong một số ngày quy định. Thực tế, mỗi ngày công nhân đó đã làm "
             r"nhiều hơn $4$ sản phẩm so với số sản phẩm phải làm trong một ngày theo kế hoạch. Vì thế $6$ ngày trước khi "
             r"hết thời hạn, công nhân đó đã làm xong $480$ sản phẩm. Hỏi theo kế hoạch, mỗi ngày người công nhân phải "
             r"làm bao nhiêu sản phẩm? (Giả định rằng số sản phẩm mà công nhân đó làm xong trong mỗi ngày là bằng nhau).",
     r"đề luyện thi vào 10 số 14, Mathtech, 2025--2026",
     r"Gọi số sản phẩm công nhân phải làm mỗi ngày theo kế hoạch là $x$ (sản phẩm). Điều kiện: $x\in\mathbb N^*$."
     + H + r"Số ngày làm xong theo kế hoạch là $\dfrac{480}{x}$ (ngày)."
     + H + r"Thực tế mỗi ngày công nhân làm được $x+4$ (sản phẩm) nên số ngày làm xong thực tế là "
     r"$\dfrac{480}{x+4}$ (ngày)."
     + H + r"Theo đề bài, ta có phương trình $\dfrac{480}{x}-\dfrac{480}{x+4}=6$."
     + H + r"Quy đồng mẫu hai vế rồi khử mẫu, ta được $480(x+4)-480x=6x(x+4)$, hay $x^2+4x-320=0$."
     + H + r"Ta có $\Delta=4^2-4\cdot 1\cdot(-320)=1\,296$, $\sqrt\Delta=36$."
     + H + r"Phương trình có hai nghiệm $x_1=\dfrac{-4+36}{2}=16$, $x_2=\dfrac{-4-36}{2}=-20$."
     + H + r"Giá trị $x_1=16$ thỏa mãn điều kiện, $x_2=-20$ không thỏa mãn điều kiện."
     + H + r"Vậy theo kế hoạch, mỗi ngày người công nhân phải làm $16$ sản phẩm."),
    ("TH20", r"Để tham dự giải Bóng rổ, bạn Minh đi xe đạp từ nhà đến sân thi đấu trên quãng đường dài $6$ km. Khi từ "
             r"sân thi đấu trở về nhà, bạn vẫn đi theo con đường cũ nhưng đã tăng vận tốc thêm $3$ km/h. Biết rằng tổng "
             r"thời gian đạp xe cả khi đi và khi về của bạn là $54$ phút. Tính vận tốc của bạn Minh khi đi từ nhà đến "
             r"sân thi đấu.",
     r"đề luyện thi vào 10 số 5, Mathtech, 2025--2026",
     r"Gọi vận tốc của bạn Minh khi đi từ nhà đến sân thi đấu là $x$ (km/h). Điều kiện: $x>0$."
     + H + r"Đổi $54$ phút $=\dfrac{9}{10}$ giờ."
     + H + r"Thời gian lúc đi là $\dfrac{6}{x}$ (giờ), thời gian lúc về là $\dfrac{6}{x+3}$ (giờ)."
     + H + r"Theo đề bài, ta có phương trình $\dfrac{6}{x}+\dfrac{6}{x+3}=\dfrac{9}{10}$."
     + H + r"Quy đồng mẫu hai vế với mẫu chung $10x(x+3)$ rồi khử mẫu, ta được $60(x+3)+60x=9x(x+3)$, "
     r"hay $3x^2-31x-60=0$."
     + H + r"Ta có $\Delta=(-31)^2-4\cdot 3\cdot(-60)=1\,681$, $\sqrt\Delta=41$."
     + H + r"Phương trình có hai nghiệm $x_1=\dfrac{31+41}{6}=12$, $x_2=\dfrac{31-41}{6}=-\dfrac{5}{3}$."
     + H + r"Giá trị $x_1=12$ thỏa mãn điều kiện, $x_2=-\dfrac53$ không thỏa mãn điều kiện."
     + H + r"Vậy vận tốc của bạn Minh khi đi từ nhà đến sân thi đấu là $12$ km/h."),
    ("TH21", r"Bác Tâm đi ca nô xuôi dòng sông từ bến A đến bến B dài $48$ km. Khi đến bến B, ca nô nghỉ $30$ phút sau "
             r"đó lại ngược dòng từ bến B về bến A. Tổng thời gian kể từ lúc bác Tâm đi ca nô từ bến A đến khi ca nô quay "
             r"trở về bến A là $4$ giờ $6$ phút. Tìm vận tốc riêng của ca nô, biết vận tốc dòng nước là $3$ km/h.",
     DD + r"đề 08 (THCS Láng Thượng), 2025--2026",
     r"Gọi vận tốc riêng của ca nô là $x$ (km/h). Điều kiện: $x>3$."
     + H + r"Đổi $30$ phút $=\dfrac12$ giờ, $4$ giờ $6$ phút $=\dfrac{41}{10}$ giờ."
     + H + r"Vận tốc xuôi dòng là $x+3$ (km/h), vận tốc ngược dòng là $x-3$ (km/h)."
     + H + r"Thời gian xuôi dòng là $\dfrac{48}{x+3}$ (giờ), thời gian ngược dòng là $\dfrac{48}{x-3}$ (giờ)."
     + H + r"Theo đề bài, ta có phương trình $\dfrac{48}{x+3}+\dfrac12+\dfrac{48}{x-3}=\dfrac{41}{10}$, "
     r"hay $\dfrac{48}{x+3}+\dfrac{48}{x-3}=\dfrac{18}{5}$."
     + H + r"Quy đồng mẫu hai vế với mẫu chung $5(x+3)(x-3)$ rồi khử mẫu, ta được $240(x-3)+240(x+3)=18(x^2-9)$, "
     r"hay $3x^2-80x-27=0$."
     + H + r"Ta có $\Delta=(-80)^2-4\cdot 3\cdot(-27)=6\,724$, $\sqrt\Delta=82$."
     + H + r"Phương trình có hai nghiệm $x_1=\dfrac{80+82}{6}=27$, $x_2=\dfrac{80-82}{6}=-\dfrac13$."
     + H + r"Giá trị $x_1=27$ thỏa mãn điều kiện, $x_2=-\dfrac13$ không thỏa mãn điều kiện."
     + H + r"Vậy vận tốc riêng của ca nô là $27$ km/h."),
    ("TH22", r"Một chiếc ca nô chuyển động xuôi dòng từ A đến B sau đó ngược dòng từ B về A hết tổng cộng $6$ giờ. "
             r"Biết quãng đường sông từ A đến B dài $144$ km và vận tốc của dòng nước là $7$ km/h. Tính vận tốc của ca nô "
             r"khi nước yên lặng.",
     DD + r"đề 17 (THCS Tô Vĩnh Diện), 2025--2026",
     r"Gọi vận tốc của ca nô khi nước yên lặng là $x$ (km/h). Điều kiện: $x>7$."
     + H + r"Thời gian xuôi dòng là $\dfrac{144}{x+7}$ (giờ), thời gian ngược dòng là $\dfrac{144}{x-7}$ (giờ)."
     + H + r"Theo đề bài, ta có phương trình $\dfrac{144}{x+7}+\dfrac{144}{x-7}=6$."
     + H + r"Quy đồng mẫu hai vế rồi khử mẫu, ta được $144(x-7)+144(x+7)=6(x^2-49)$, hay $x^2-48x-49=0$."
     + H + r"Ta có $a-b+c=1+48-49=0$ nên phương trình có hai nghiệm $x_1=-1$, $x_2=49$."
     + H + r"Giá trị $x_2=49$ thỏa mãn điều kiện, $x_1=-1$ không thỏa mãn điều kiện."
     + H + r"Vậy vận tốc của ca nô khi nước yên lặng là $49$ km/h."),
]
BT_MOI = []
for dang, de, ng, giai in NH:
    b = P("TH", dang, rf"[TH] {de} [[nguon:{ng}]]", giai)
    b["tier"] = "btvn"
    BT_MOI.append(b)

# ───────────────────────── GHÉP PHIẾU ─────────────────────────
st = {s["kind"]: copy.deepcopy(s) for s in cu["stages"]}
# Trong mỗi mạch: trắc nghiệm, Đúng/Sai trước, tự trình bày sau (dan_dat_gate). dang_id vẫn trỏ đúng dòng TM.
mach1 = [NB[3], NB[4], NB[10], NB_NGUOC, NB[13], NB[16]]
mach2 = [NB[8], NB[7], NB[9]]
th_lop = [TH[18], LEN[37], TH[19], LEN[38], TH[20], LEN[39], TH[21], TH[22], TH[23], TH[24], LEN[40], LEN[41],
          TH[25]]
vd_lop = [VD[26], VD[27]]
lop = mach1 + mach2 + th_lop + vd_lop
bm = {b["dang_id"]: b for b in BT_MOI}
nha = (list(BT_NB.values()) + [BT_TH[35], BT_TH[36], bm["TH17"], bm["TH18"], bm["TH19"], BT_TH[42], bm["TH20"],
                               bm["TH21"], bm["TH22"]] + list(BT_VD.values()))
for so_bai, b in enumerate(lop + nha, 1):
    b["label"] = f"Bài {so_bai}."


def so(b):
    return int(b["label"][4:-1])


def doan(ds):
    return f"Bài {so(ds[0])}--{so(ds[-1])}" if len(ds) > 1 else f"Bài {so(ds[0])}"


nb_lop = mach1 + mach2
dich = {"type": "para", "text": rf"\textbf{{Đích của buổi học:}} Bài {so(VD[27])} — bài toán chuyển động hai giai đoạn, "
                                r"phương trình lập được đưa về phương trình bậc hai."
                                rf"[[br]]{doan(nb_lop)} ôn công thức năng suất, chuyển động, làm chung, đổi phút ra "
                                rf"giờ, điều kiện xác định, khử mẫu và công thức nghiệm; {doan(th_lop)} giải trọn bài "
                                rf"toán hình chữ nhật, năng suất, chuyển động, làm chung; {doan(vd_lop)} vận dụng."}
luyen1 = [dich, heading("Nhận biết — công thức thường dùng, đổi đơn vị"), *mach1,
          heading("Nhận biết — phương trình chứa ẩn ở mẫu, công thức nghiệm"), *mach2]
luyen2 = [heading("Thông hiểu"),
          VIDU["Ví dụ 1"], TH[18], LEN[37],
          VIDU["Ví dụ 2"], TH[19], LEN[38],
          VIDU["Ví dụ 3"], TH[20], LEN[39],
          VIDU["Ví dụ 4"], TH[21], TH[22],
          VIDU["Ví dụ 5"], TH[23], TH[24], LEN[40], LEN[41],
          VIDU["Ví dụ 6"], TH[25],
          heading("Vận dụng"), VD[26], VIDU["Ví dụ 7"], VD[27]]
st["practice1"].update(title="Luyện tập 1 — Nhận biết", blocks=luyen1, teacher_note=(
    f"Khoảng 17 phút — {doan(nb_lop)} là câu nhận biết, hỏi riêng từng kiến thức: HS trả lời miệng hoặc viết "
    f"nhanh, chữa nhanh. {doan(mach1)} ôn các công thức năng suất, chia đều, chuyển động, xuôi ngược dòng, "
    f"làm chung và đổi phút ra giờ; {doan(mach2)} ôn điều kiện xác định, khử mẫu, công thức nghiệm — dùng ở mọi "
    f"bài {doan(th_lop + vd_lop)}."))
st["practice2"].update(title="Luyện tập 2 — Thông hiểu và vận dụng", blocks=luyen2, teacher_note=(
    "Khoảng 100 phút — GV làm ví dụ cùng lớp (HS điền ô), rồi HS TỰ làm các bài ngay sau, không gợi ý: "
    f"Ví dụ 1 cho {doan([TH[18], LEN[37]])}; Ví dụ 2 cho {doan([TH[19], LEN[38]])}; "
    f"Ví dụ 3 cho {doan([TH[20], LEN[39]])}; "
    f"Ví dụ 4 cho {doan([TH[21], TH[22]])}; Ví dụ 5 cho {doan([TH[23], LEN[41]])}; "
    f"Ví dụ 6 cho {doan([TH[25]])} và {doan([VD[26]])}; Ví dụ 7 cho {doan([VD[27]])}. "
    f"HS tự chọn ẩn, đặt điều kiện và đối chiếu nghiệm. Bài {so(VD[27])} (đề đích) làm cá nhân rồi gọi lên bảng."))
refl = st["reflection"]
mind = [b for b in refl["blocks"] if b.get("type") != "problem"]
refl.update(blocks=mind + nha,
            teacher_note=(f"Sơ đồ tư duy 5 phút cuối buổi. Bài tập về nhà {doan(nha)} in thành phiếu riêng. "
                          "Buổi sau chữa các bài vận dụng trước."))

out = {k: v for k, v in cu.items() if k not in ("stages", "luat_16_11")}
out.update(luat_30_11=True, don_trang=True)
out["stages"] = [st[k] for k in ("review", "concept", "practice1", "practice2", "reflection")]

probs = [b for s in out["stages"] for b in s["blocks"] if b.get("type") == "problem"]
for b in probs:
    print(f'{b["label"]:9} {b["tier"]:8} {b["dang_id"]:5} L{b["level"]} {b["statement"][:95]}')
assert [int(b["label"][4:-1]) for b in probs] == list(range(1, len(probs) + 1)), "đánh số lệch"
assert not any(len(set(re.findall(r"\[(NB|TH|VD)\]", b["statement"]))) > 1 for b in probs), "bài lẫn mức"
assert not any("+" in b["dang_id"] for b in probs), "dang_id gộp"
assert not any(re.search(r"[Tt]heo câu [a-i]\)", b["solution"]) for b in probs if b["level"] > 1), "còn 'theo câu'"
if "--ghi" in sys.argv:
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("Đã ghi", OUT)
