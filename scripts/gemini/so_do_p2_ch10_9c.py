#!/usr/bin/env python3
"""Sơ đồ Phiếu 2 ch.X 9C (20/11/2026) — "Luyện tập chung chương X" (t33, 45′ luyện tập + 45′ kiểm tra chương).

Mã câu = chon-cau.json (Thầy duyệt tab 9104 ngày 19/11: "Hay"; tl-dongda-54 "Nhớ vẽ đầy đủ hình nhé").
TM phiếu 2: ví dụ 15,5′ (Hoài Đức, SGK LTC VD1) · trên lớp 5 NB + 1 VD (28,5′) · BTVN 2 NB + 4 TH.
Đích = Bài 4 = Câu IV.1 đề tuyển sinh 10 Hà Nội 2026 (xô 17 lần, làm tròn LÊN); 2 NB tách = S_xq + V xô.
dang_id ↔ dòng TM (đánh số theo band, stt 1–9): NB1 ôn hộp chữ nhật lớp 7 · NB2 C10-08 lật chai · NB3 C10-09 tách
khối ghép · NB4 tách TH/VD C10-06 · NB5 tách TH C10-08 · TH1 C10-06 · TH2 C10-09 · TH3 C10-08 · VD1 C10-06.

Claude CHỐT ĐỀ (nguyên văn đề gốc, tách ý theo luật 16/11 + 17/11), thẻ, hình (TikZ máy vẽ), đáp số (kiem()).
Gemini viết lời giải, ví dụ điền khuyết, mở đầu, ghi chú GV. Thẻ lý thuyết chép nguyên Phiếu 1.

    .venv/bin/python scripts/gemini/so_do_p2_ch10_9c.py      # kiểm đáp số + đếm thẻ theo dang_id
"""
from __future__ import annotations

import collections
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from so_do_p1_ch10_9c import (BR, PI, PI_, _dau, _do_doc, _n, _nuoc, _than_tru, hinh, sgk,  # noqa: E402,F401
                              tru, y)
from so_do_p1_ch10_9c import tn as _tn  # noqa: E402


# ── HÌNH MỚI (TikZ) ───────────────────────────────────────────────────────────
def hop(a="", b="", c=""):
    """Hình hộp chữ nhật: a = chiều dài đáy (mặt trước, ngang), b = chiều rộng (sâu), c = chiều cao."""
    W, H, dx, dy = 1.5, 2.2, 0.55, 0.4
    return _dau(rf"\draw[ink] (0,0) rectangle ({W},{H});",
                rf"\draw[ink] (0,{H}) -- ({dx},{_n(H + dy)}) -- ({_n(W + dx)},{_n(H + dy)}) -- ({W},{H});",
                rf"\draw[ink] ({W},0) -- ({_n(W + dx)},{dy}) -- ({_n(W + dx)},{_n(H + dy)});",
                rf"\draw[ink, dashed] (0,0) -- ({dx},{dy}) -- ({_n(W + dx)},{dy});",
                rf"\draw[ink, dashed] ({dx},{dy}) -- ({dx},{_n(H + dy)});",
                rf"\node[below, font=\scriptsize] at ({_n(W / 2)},0) {{{a}}};",
                rf"\node[below right, font=\scriptsize] at ({_n(W + dx / 2 - 0.05)},{_n(dy / 2)}) {{{b}}};",
                rf"\node[left, font=\scriptsize] at (0,{_n(H / 2)}) {{{c}}};")


def tru_khoan_non():
    """SGK H.10.28: hình trụ, khoan hình nón đáy là đáy trên, đỉnh tại tâm đáy dưới."""
    rx, H = 1.0, 2.0
    return _dau(*_than_tru(rx, 0.32 * rx, H),
                rf"\draw[ink, dashed] (-{rx},{H}) -- (0,0) -- ({rx},{H});",
                r"\fill[ink] (0,0) circle (1.2pt);",
                rf"\draw[ink, dashed] (0,0) -- ({rx},0);",
                rf"\node[below, font=\scriptsize] at ({_n(rx / 2)},-0.33) {{$1$ cm}};",
                *_do_doc(rx + 0.28, 0, H, "$2$ cm"))


def ly_vang():
    """Ly: thành trụ cao 3 cm trên nửa khối cầu đường kính 6 cm (phần đựng rượu cao 6 cm), có chân ly."""
    rx, ry, hc = 1.0, 0.3, 1.0
    return _dau(rf"\draw[ink] (-{rx},0) arc (180:360:{rx});",
                rf"\draw[ink] (-{rx},0) -- (-{rx},{hc});", rf"\draw[ink] ({rx},0) -- ({rx},{hc});",
                rf"\draw[ink] (0,{hc}) ellipse ({rx} and {ry});",
                rf"\draw[ink, dashed] (-{rx},0) arc (180:0:{rx} and {ry});",
                rf"\draw[ink] (-{rx},0) arc (180:360:{rx} and {ry});",
                rf"\draw[ink] (-0.06,-{rx}) -- (-0.06,-{_n(rx + 0.85)});",
                rf"\draw[ink] (0.06,-{rx}) -- (0.06,-{_n(rx + 0.85)});",
                rf"\draw[ink] (0,-{_n(rx + 0.9)}) ellipse (0.55 and 0.12);",
                rf"\draw[ink, <->, line width=0.6pt] (-{rx},{_n(hc + ry + 0.15)}) -- ({rx},{_n(hc + ry + 0.15)});",
                rf"\node[above, font=\scriptsize] at (0,{_n(hc + ry + 0.15)}) {{$6$ cm}};",
                *_do_doc(rx + 0.25, 0, hc, "$3$ cm"),
                *_do_doc(-rx - 0.3, -rx, hc, "$6$ cm", ben="left"))


def _chai_vien(rx, L, nw, sh, nk, nguoc, y0=0.0, x0=0.0):
    """Đường viền chai: thân trụ dài L, vai cao sh, cổ rộng 2·nw cao nk. nguoc = cổ ở dưới."""
    ry, sgn = 0.3 * rx, (-1 if nguoc else 1)
    yb = y0 + (nk + sh + L if nguoc else 0)        # đáy chai (đầu thân trụ xa cổ)
    yv = yb + sgn * L                               # chỗ thân nối vai
    yc = yv + sgn * sh                              # chỗ vai nối cổ
    ym = yc + sgn * nk                              # miệng chai
    X = lambda v: _n(x0 + v)  # noqa: E731
    out = [rf"\draw[ink] ({X(-rx)},{_n(yb)}) -- ({X(-rx)},{_n(yv)}) .. controls ({X(-rx)},{_n(yv + sgn * sh * 0.7)}) "
           rf"and ({X(-nw)},{_n(yc - sgn * sh * 0.4)}) .. ({X(-nw)},{_n(yc)}) -- ({X(-nw)},{_n(ym)});",
           rf"\draw[ink] ({X(rx)},{_n(yb)}) -- ({X(rx)},{_n(yv)}) .. controls ({X(rx)},{_n(yv + sgn * sh * 0.7)}) "
           rf"and ({X(nw)},{_n(yc - sgn * sh * 0.4)}) .. ({X(nw)},{_n(yc)}) -- ({X(nw)},{_n(ym)});",
           rf"\draw[ink] ({X(0)},{_n(ym)}) ellipse ({_n(nw)} and {_n(0.3 * nw)});"]
    if nguoc:
        out.append(rf"\draw[ink] ({X(0)},{_n(yb)}) ellipse ({_n(rx)} and {_n(ry)});")
    else:
        out += [rf"\draw[ink] ({X(-rx)},{_n(yb)}) arc (180:360:{_n(rx)} and {_n(ry)});",
                rf"\draw[ink, dashed] ({X(-rx)},{_n(yb)}) arc (180:0:{_n(rx)} and {_n(ry)});"]
    return out, yb, yv, yc, ym


def chai_ab(d, h_nuoc, h_trong, cap_a, cap_b, s=0.11):
    """Hình a: chai đứng, nước cao h_nuoc trong thân trụ. Hình b: lật ngược, phần trụ không chứa nước cao h_trong.
    Thân trụ dài L = h_nuoc + 3 (cm) ⇒ phần cổ + vai tương đương (h_nuoc + h_trong − L) cm trụ — hình hợp lí."""
    rx, nw, sh, nk = 0.75, 0.24, 0.45, 0.4
    L = (h_nuoc + 3) * s
    a, yb, *_ = _chai_vien(rx, L, nw, sh, nk, False)
    ry = 0.3 * rx
    w = h_nuoc * s
    a = [rf"\fill[info!25] (-{rx},{_n(w)}) -- (-{rx},0) arc (180:360:{rx} and {_n(ry)}) -- ({rx},{_n(w)}) "
         rf"arc (0:180:{rx} and {_n(ry)}) -- cycle;", *a,
         rf"\draw[ink, line width=0.6pt] (0,{_n(w)}) ellipse ({rx} and {_n(ry)});",
         *_do_doc(-rx - 0.25, 0, w, f"${h_nuoc}$ cm", ben="left"),
         rf"\draw[ink, <->, line width=0.6pt] (-{rx},-{_n(ry + 0.18)}) -- ({rx},-{_n(ry + 0.18)});",
         rf"\node[below, font=\scriptsize] at (0,-{_n(ry + 0.18)}) {{${d}$ cm}};"]
    x0 = 3.2
    b, yb2, yv2, yc2, ym2 = _chai_vien(rx, L, nw, sh, nk, True, x0=x0)
    wl = yb2 - h_trong * s                          # mực nước khi lật ngược
    X = lambda v: _n(x0 + v)  # noqa: E731
    b = [rf"\fill[info!25] ({X(-nw)},0) -- ({X(-nw)},{_n(yc2)}) .. controls ({X(-nw)},{_n(yc2 + sh * 0.4)}) and "
         rf"({X(-rx)},{_n(yv2 - sh * 0.7)}) .. ({X(-rx)},{_n(yv2)}) -- ({X(-rx)},{_n(wl)}) arc (180:360:{rx} and "
         rf"{_n(ry)}) -- ({X(rx)},{_n(yv2)}) .. controls ({X(rx)},{_n(yv2 - sh * 0.7)}) and ({X(nw)},"
         rf"{_n(yc2 + sh * 0.4)}) .. ({X(nw)},{_n(yc2)}) -- ({X(nw)},0) -- cycle;", *b,
         rf"\draw[ink, line width=0.6pt] ({X(0)},{_n(wl)}) ellipse ({rx} and {_n(ry)});",
         *_do_doc(x0 + rx + 0.25, wl, yb2, f"${h_trong}$ cm")]
    return _dau(*a, *b, rf"\node[font=\scriptsize\itshape] at (0,-1.15) {{{cap_a}}};",
                rf"\node[font=\scriptsize\itshape] at ({x0},-1.15) {{{cap_b}}};")


def hai_lo():
    """Bài 5: lọ thứ nhất r 7, h 8 đầy nước · lọ thứ hai r 8, h 6 rỗng."""
    s = 0.15
    a = tru(r="$7$ cm", h="$8$ cm", nuoc=1.0, H=8 * s, rx=7 * s, x0=0)
    b = tru(r="$8$ cm", h="$6$ cm", H=6 * s, rx=8 * s, x0=3.6)
    return _dau(*a, *b, r"\node[font=\scriptsize\itshape] at (0,-0.65) {Lọ thứ nhất};",
                r"\node[font=\scriptsize\itshape] at (3.6,-0.65) {Lọ thứ hai};")


def vong_bi():
    """SGK H.10.30: hai hình trụ cùng trục cao 10 cm, bán kính 7 cm và 5 cm."""
    R, r, H = 1.2, 0.86, 1.5
    return _dau(rf"\fill[gold!30] (-{R},0) arc (180:360:{R} and {_n(0.3 * R)}) -- ({R},{H}) arc (0:180:{R} and "
                rf"{_n(0.3 * R)}) -- cycle;",
                rf"\fill[gold!30, even odd rule] (0,{H}) ellipse ({R} and {_n(0.3 * R)}) (0,{H}) ellipse ({r} and "
                rf"{_n(0.3 * r)});",
                *_than_tru(R, 0.3 * R, H),
                rf"\draw[ink] (0,{H}) ellipse ({r} and {_n(0.3 * r)});",
                rf"\draw[ink, dashed] (-{r},0) -- (-{r},{H});", rf"\draw[ink, dashed] ({r},0) -- ({r},{H});",
                rf"\draw[ink, dashed] (0,0) ellipse ({r} and {_n(0.3 * r)});",
                rf"\draw[ink, dashed] (0,0) -- (0,{H});",
                rf"\draw[ink, line width=0.4pt] (0,{H}) -- (0,{_n(H + 0.95)});",
                rf"\draw[ink, line width=0.4pt] ({R},{H}) -- ({R},{_n(H + 0.95)});",
                rf"\draw[ink, line width=0.4pt] ({r},{_n(H + 0.05)}) -- ({r},{_n(H + 0.55)});",
                rf"\draw[ink, <->, line width=0.6pt] (0,{_n(H + 0.85)}) -- ({R},{_n(H + 0.85)});",
                rf"\node[above, font=\scriptsize] at ({_n(R / 2)},{_n(H + 0.85)}) {{$7$ cm}};",
                rf"\draw[ink, <->, line width=0.6pt] (0,{_n(H + 0.45)}) -- ({r},{_n(H + 0.45)});",
                rf"\node[left, font=\scriptsize] at (0,{_n(H + 0.45)}) {{$5$ cm}};",
                *_do_doc(-R - 0.28, 0, H, "$10$ cm", ben="left"))


def qua_doi():
    """Quả dọi: thân trụ đường kính 3,6 cm cao 4 cm, đầu nhọn hình nón cao 3,5 cm (đỉnh ở dưới), dây treo."""
    rx, ry, Ht, Hn = 0.75, 0.22, 1.6, 1.4
    return _dau(rf"\draw[ink] (0,{_n(Hn + Ht)}) ellipse ({rx} and {ry});",
                rf"\draw[ink] (-{rx},{_n(Hn + Ht)}) -- (-{rx},{Hn});", rf"\draw[ink] ({rx},{_n(Hn + Ht)}) -- ({rx},{Hn});",
                rf"\draw[ink] (-{rx},{Hn}) arc (180:360:{rx} and {ry});",
                rf"\draw[ink, dashed] (-{rx},{Hn}) arc (180:0:{rx} and {ry});",
                rf"\draw[ink] (-{rx},{Hn}) -- (0,0) -- ({rx},{Hn});",
                rf"\draw[ink, dashed] (0,0) -- (0,{Hn});",
                rf"\draw[ink] (0,{_n(Hn + Ht)}) -- (0,{_n(Hn + Ht + 0.7)});",
                rf"\draw[ink, <->, line width=0.6pt] (-{rx},{_n(Hn + Ht + ry + 0.12)}) -- ({rx},{_n(Hn + Ht + ry + 0.12)});",
                rf"\node[above left, font=\scriptsize] at (-0.05,{_n(Hn + Ht + ry + 0.12)}) {{$3{{,}}6$ cm}};",
                *_do_doc(rx + 0.25, Hn, Hn + Ht, "$4$ cm"),
                *_do_doc(rx + 0.25, 0, Hn, "$3{,}5$ cm"))


# ── NGUỒN ─────────────────────────────────────────────────────────────────────
N = {
    "hn26": r"đề tuyển sinh lớp 10 Hà Nội, 2026--2027",
    "hd24": r"kiểm tra học kì II Phòng GD\&ĐT Hoài Đức, 2024--2025",
    "dd08": r"đề minh hoạ vào 10 Phòng GD\&ĐT Đống Đa 2025--2026, Đề 08",
    "dd11": r"đề minh hoạ vào 10 Phòng GD\&ĐT Đống Đa 2025--2026, Đề 11",
    "md2": r"đề khảo sát vào 10 THCS Mỹ Đình 2, 2026--2027",
    "tcnc": r"tài liệu Mathtech \textquotedblleft Hình trụ. Hình nón. Hình cầu\textquotedblright{}",
    "btl": r"đề khảo sát lớp 9 quận Bắc Từ Liêm, 04/2025",
    "lb": r"đề khảo sát lớp 9 quận Long Biên, 04/2025",
}


def ng(k):
    return r" \textit{(" + N[k] + ")}"


# ── SƠ ĐỒ KHỐI ────────────────────────────────────────────────────────────────
# hinh có "hai": True ⇒ một hình gồm 2 hình con, chiếm 2 số hình ({H0}, {H1}); tikz là hàm (cap0, cap1) → tikz.
def hinh2(fn, mota, width="0.45", pos="below"):
    return {"tikz": fn, "mota": mota, "pos": pos, "width": width, "hai": True}


def tn(*o, bon=False):
    return tn4(*o) if bon else _tn(*o)


def tn4(*o):
    """Bốn phương án ngắn trên MỘT hàng (tn() của P1 chia 2 cột khi > 9 ký tự)."""
    return "[[br]]\\hspace*{1.4em}" + "".join(rf"\makebox[0.24\linewidth][l]{{{c}. {x}}}" for c, x in zip("ABCD", o))


KHOI = [
    # ───────────── LUYỆN TẬP 1 — Nhận biết (3 thẻ NB) ─────────────
    dict(tieu_de="Mạch 1. Thể tích hình hộp chữ nhật", chang="practice1"),
    dict(nhan="Bài 1.", chang="practice1", tier="onclass", dang="NB1", level=1, ma="tl-dongda-39-tr17 (ý a)",
         ht="tra_loi_ngan",
         de=r"Một bình nước hình hộp chữ nhật có chiều rộng, chiều dài đáy bình và chiều cao lần lượt là $8$ cm, "
            r"$12$ cm, $20$ cm ({H0})." + ng("dd08")
            + BR + r"[NB] Tính thể tích nước tối đa mà bình chứa được.",
         hinh=[hinh(hop(a="$12$ cm", b="$8$ cm", c="$20$ cm"),
                    "bình hình hộp chữ nhật: chiều dài đáy 12 cm, chiều rộng 8 cm, chiều cao 20 cm")],
         ghi="Thể tích hình hộp chữ nhật (lớp 7) V = chiều dài · chiều rộng · chiều cao = 12·8·20 = 1920 (cm³). Bình "
             "đầy nước nên thể tích nước tối đa bằng thể tích bình. 1–2 dòng + Vậy."),
    dict(tieu_de="Mạch 2. Khối ghép, khối bị khoét", chang="practice1"),
    dict(nhan="Ví dụ 1.", chang="practice1", ma="sgk-ltc-vd1", ht="vi_du",
         de=r"Một hình trụ có bán kính đáy bằng $1$ cm và chiều cao bằng $2$ cm. Người ta khoan đi một phần có dạng "
            r"hình nón như {H0} thì thể tích phần còn lại của hình trụ bằng bao nhiêu?" + sgk("Luyện tập chung, Ví dụ 1"),
         hinh=[hinh(tru_khoan_non(), "hình trụ bán kính đáy 1 cm, cao 2 cm; phần khoan là hình nón có đáy là đáy trên "
                                     "của hình trụ, đỉnh là tâm đáy dưới")],
         ghi="ĐỌC ẢNH sgk9t2-tr106 (Ví dụ 1, Giải) theo đúng SGK: thể tích hình trụ V₁ = πR²h = π·1²·2 = 2π (cm³) · "
             "thể tích phần bị khoan có dạng hình nón V₂ = (1/3)πR²h = (1/3)π·1²·2 = 2π/3 (cm³) (dòng riêng, \\dfrac) · "
             "thể tích phần còn lại V = V₁ − V₂ = 2π − 2π/3 = 4π/3 (cm³). Ô: công thức trụ, 2π, công thức nón, 2π/3, "
             "V₁ − V₂, 4π/3 (ít nhất 5 ô)."),
    dict(nhan="Bài 2.", chang="practice1", tier="onclass", dang="NB3", level=1, ma="v10-my-dinh-2-2026-IV1 (ý a)",
         ht="trac_nghiem",
         de=r"Một kiểu ly có phần đựng rượu cao $6$ cm, đường kính miệng ly là $6$ cm. Phần đựng rượu gồm thành ly là "
            r"một hình trụ cao $3$ cm và phần đáy ly là một nửa khối cầu có đường kính bằng đường kính miệng ly "
            r"({H0})." + ng("md2")
            # 21/11 Thầy "TH hay VD r mà trắc nghiệm vẫn là NB" ⇒ rồi "cho bài 2, bài 3 có 2 câu trắc nghiệm … để
            # thành được NB": a) đổi đường kính ra bán kính · b) chọn biểu thức (đã có r) — mỗi câu MỘT bước
            + BR + r"a) [NB] Bán kính đáy của thành ly hình trụ và bán kính của nửa khối cầu đều bằng"
            + tn(r"$6$ cm.", r"$3$ cm.", r"$12$ cm.", r"$1{,}5$ cm.")
            + BR + r"b) [NB] Thể tích rượu được chứa tối đa trong ly bằng"
            + tn(r"$\pi\cdot 3^2\cdot 3+\frac{4}{3}\pi\cdot 3^3$.",
                 r"$\pi\cdot 3^2\cdot 3-\frac{1}{2}\cdot\frac{4}{3}\pi\cdot 3^3$.",
                 r"$\pi\cdot 3^2\cdot 3+\frac{1}{2}\cdot\frac{4}{3}\pi\cdot 3^3$.",
                 r"$\frac{1}{2}\cdot\pi\cdot 3^2\cdot 3+\frac{4}{3}\pi\cdot 3^3$."),
         hinh=[hinh(ly_vang(), "ly: phần trên là hình trụ cao 3 cm, đường kính miệng 6 cm, phần dưới là nửa khối cầu "
                               "cùng đường kính, phần đựng rượu cao 6 cm, có chân ly")],
         ghi="a) Chọn B: bán kính miệng ly r = 6 : 2 = 3 cm, nửa khối cầu có đường kính bằng đường kính miệng ly nên "
             "R = 3 cm. b) Chọn C: phần đựng rượu = thành ly hình trụ (r = 3, h = 3) ghép với nửa khối cầu (R = 3) nên "
             "V = π·3²·3 + (1/2)·(4/3)π·3³ (= 45π cm³, chỉ ghi thêm nếu cần). (A quên chia đôi khối cầu, B nhầm ghép "
             "thành khoét, D chia đôi nhầm hình trụ.) Mỗi ý 1 dòng, kết \"Chọn …\"."),
    dict(tieu_de="Mạch 3. Lật ngược chai", chang="practice1"),
    dict(nhan="Bài 3.", chang="practice1", tier="onclass", dang="NB2", level=1, ma="tl-tcnc-20-tr8", ht="trac_nghiem",
         de=r"Một chai có phía dưới là hình trụ chứa một lượng nước có chiều cao $10$ cm ({H0}). Người ta lật ngược "
            r"chai lại thì phần chai không chứa nước là một hình trụ có chiều cao $8$ cm ({H1}). Đường kính của đáy "
            r"chai bằng $10$ cm." + ng("tcnc")
            # 21/11 Thầy: 2 câu trắc nghiệm một bước — a) đọc r, h phần trống · b) cộng hai phần (đã có r)
            + BR + r"a) [NB] Phần chai không chứa nước ở {H1} là một hình trụ có bán kính đáy và chiều cao lần lượt là"
            + tn(r"$10$ cm và $8$ cm.", r"$5$ cm và $10$ cm.", r"$5$ cm và $8$ cm.", r"$10$ cm và $10$ cm.")
            + BR + r"b) [NB] Thể tích của chai bằng"
            + tn(r"$\pi\cdot 5^2\cdot(10+8)$.", r"$\pi\cdot 5^2\cdot 10$.", r"$\pi\cdot 5^2\cdot 8$.",
                 r"$\pi\cdot 10^2\cdot(10+8)$."),
         hinh=[hinh2(lambda a, b: chai_ab(10, 10, 8, a, b),
                     "Hình thứ nhất: chai đứng, đáy đường kính 10 cm, nước trong phần hình trụ cao 10 cm. Hình thứ hai: "
                     "chai lật ngược, phần hình trụ không chứa nước cao 8 cm", width="0.34", pos="right")],
         ghi="a) Chọn C: bán kính đáy chai r = 10 : 2 = 5 cm, phần không chứa nước cao 8 cm. b) Chọn A: lượng nước "
             "không đổi khi lật ngược nên thể tích chai = phần chứa nước (trụ r = 5, h = 10) + phần không chứa nước "
             "(trụ r = 5, h = 8) = π·5²·(10 + 8) (= 450π cm³, chỉ ghi thêm nếu cần). (D lấy nhầm đường kính.) Mỗi ý "
             "1 dòng, kết \"Chọn …\"."),
    # ───────────── LUYỆN TẬP 2 — Vận dụng (đích) ─────────────
    dict(tieu_de="Mạch 4. Múc nước đổ đầy bể", chang="practice2"),
    dict(nhan="Ví dụ 2.", chang="practice2", ma="ck2-hoai-duc-2024-IV1", ht="vi_du",
         de=y(r"Một thùng đựng nước có dạng hình trụ với chiều cao là $40$ cm và bán kính đáy là $15$ cm ({H0})."
              + ng("hd24"),
              r"a) Tính thể tích của thùng đựng nước (lấy " + PI_ + ").",
              r"b) Bạn Minh Trí sử dụng thùng trên để múc nước đổ vào một bồn chứa có dạng hình trụ với chiều cao là "
              r"$150$ cm và bán kính đáy là $60$ cm. Tính số thùng nước bạn Minh Trí cần phải múc để đổ đầy bồn chứa "
              r"(giả thiết rằng lúc đầu bồn không có nước và trong mỗi lần múc, thùng đều được múc đầy nước và đều "
              r"được đổ hết vào bồn)."),
         hinh=[hinh(tru(r="$15$ cm", h="$40$ cm"), "thùng hình trụ bán kính đáy 15 cm, chiều cao 40 cm")],
         ghi="a) V_thùng = πr²h ≈ 3,14·15²·40 = 28260 (cm³). b) Thể tích bồn chứa V_bồn ≈ 3,14·60²·150 = 1695600 (cm³) "
             "· số thùng nước cần múc = V_bồn : V_thùng = 1695600 : 28260 = 60 (thùng). Vậy 60 thùng. Ô: πr²h, 28260, "
             "1695600, phép chia V_bồn : V_thùng, 60 (ít nhất 5 ô)."),
    dict(nhan="Bài 4.", chang="practice2", tier="onclass", dang="NB4+VD1", level=3, ma="so-hn-2026-IV1", ht="vd",
         de=y(r"Một xô đựng nước dạng hình trụ có chiều cao bằng $25$ cm và bán kính đáy bằng $12$ cm ({H0}). (Lấy "
              + PI_ + r" và coi độ dày của xô đựng nước không đáng kể.)" + ng("hn26"),
              r"a) [NB] Tính diện tích xung quanh của xô đựng nước đó.",
              r"b) [NB] Tính thể tích của xô đựng nước đó.",
              r"c) [VD] Người ta dùng xô đựng nước ở trên để múc nước đổ vào một bể có thể tích $150$ lít. Mỗi lần "
              r"người ta chỉ múc lượng nước bằng $80\%$ thể tích của xô. Lúc đầu bể không có nước, hỏi cần múc ít nhất "
              r"bao nhiêu xô để đổ đầy bể? (Biết $1$ lít $=1000$ cm$^3$.)"),
         hinh=[hinh(tru(r="$12$ cm", h="$25$ cm"), "xô hình trụ bán kính đáy 12 cm, chiều cao 25 cm")],
         ghi="a) S_xq = 2πrh ≈ 2·3,14·12·25 = 1884 (cm²). b) V_xô = πr²h ≈ 3,14·12²·25 = 11304 (cm³). c) Mỗi lần múc "
             "80% · 11304 = 9043,2 (cm³) · đổi 150 lít = 150000 cm³ · 150000 : 9043,2 ≈ 16,59 · số lần múc là số tự "
             "nhiên và 16 lần chưa đủ (16·9043,2 = 144691,2 < 150000) nên cần ít nhất 17 xô. Lời giải đầy đủ theo nhịp "
             "bài thi (bài học sinh tự làm, lời giải chỉ in ở sổ tay giáo viên)."),
    # ───────────── BÀI TẬP VỀ NHÀ (2 NB + 4 TH) ─────────────
    dict(nhan="Bài 5.", chang="reflection", tier="btvn", dang="NB4+TH1", level=2, ma="tl-hkgvao10-14-tr4", ht="th_dan",
         de=y(r"Có hai lọ thủy tinh hình trụ, lọ thứ nhất có bán kính đáy là $7$ cm, chiều cao $8$ cm đựng đầy nước. "
              r"Lọ thứ hai có bán kính đáy là $8$ cm, chiều cao $6$ cm ({H0}). (Lấy " + PI_
              + r", bỏ qua độ dày của thành lọ.)" + ng("btl"),
              r"a) [NB] Tính thể tích nước trong lọ thứ nhất.",
              r"b) [TH] Nếu đổ hết nước từ lọ thứ nhất sang lọ thứ hai thì nước có bị tràn ra ngoài không? Vì sao?"),
         hinh=[hinh(hai_lo(), "lọ thứ nhất hình trụ bán kính đáy 7 cm, cao 8 cm, đựng đầy nước; lọ thứ hai hình trụ "
                              "bán kính đáy 8 cm, cao 6 cm, rỗng", width="0.42")],
         hints=["Lọ thứ hai chứa được nhiều nhất bao nhiêu centimét khối nước?",
                "So sánh lượng nước ở lọ thứ nhất với lượng nước nhiều nhất mà lọ thứ hai chứa được."],
         ghi="a) V₁ = πr²h ≈ 3,14·7²·8 = 1230,88 (cm³). b) Thể tích lọ thứ hai V₂ ≈ 3,14·8²·6 = 1205,76 (cm³) · "
             "1230,88 > 1205,76 nên nước bị tràn ra ngoài. Vậy mỗi ý."),
    dict(nhan="Bài 6.", chang="reflection", tier="btvn", dang="TH2", level=2, ma="sgk-10.12", ht="th_dan",
         de=r"Một vòng bi bằng thép (phần thép giữa hai hình trụ) có hình dạng và kích thước như {H0}."
            + sgk("Bài tập 10{.}12") + BR + r"[TH] Tính thể tích của vòng bi đó.",
         hinh=[hinh(vong_bi(), "vòng bi: hai hình trụ cùng trục, cùng chiều cao 10 cm, bán kính đáy hình trụ ngoài "
                               "7 cm, hình trụ trong 5 cm; phần thép là phần giữa hai hình trụ")],
         hints=["Vòng bi là phần còn lại khi lấy hình trụ nào bỏ đi hình trụ nào?",
                "Bán kính đáy và chiều cao của mỗi hình trụ bằng bao nhiêu?"],
         ghi="ĐỌC ẢNH sgk9t2-tr107 (Hình 10.30). Thể tích hình trụ ngoài V₁ = π·7²·10 = 490π (cm³) · hình trụ trong "
             "V₂ = π·5²·10 = 250π (cm³) · thể tích vòng bi V = V₁ − V₂ = 240π (cm³). Đề KHÔNG cho π ≈ 3,14 ⇒ giữ π "
             "(có thể ghi thêm ≈ 753,98 cm³). Vậy."),
    dict(nhan="Bài 7.", chang="reflection", tier="btvn", dang="TH2", level=2, ma="tl-hkgvao10-12-tr4", ht="th_dan",
         de=r"Quả dọi là một công cụ dùng để xác định phương thẳng đứng, được sử dụng phổ biến trong nghề xây dựng và "
            r"nghề mộc. Một quả dọi được làm bằng kim loại có phần thân dạng hình trụ ghép với phần đầu nhọn dạng hình "
            r"nón ({H0}). Phần thân có đường kính đáy là $3{,}6$ cm và chiều cao là $4$ cm. Phần đầu nhọn có chiều "
            r"cao là $3{,}5$ cm." + ng("lb")
            + BR + r"[TH] Tính thể tích của quả dọi (kết quả làm tròn đến hàng phần mười).",
         hinh=[hinh(qua_doi(), "quả dọi: thân hình trụ đường kính đáy 3,6 cm, cao 4 cm; đầu nhọn hình nón chung đáy "
                               "với thân, cao 3,5 cm, đỉnh ở dưới; dây treo ở đáy trên")],
         hints=["Quả dọi gồm những khối nào? Bán kính đáy của mỗi khối bằng bao nhiêu?",
                "Thể tích quả dọi bằng tổng thể tích của những phần nào?"],
         ghi="r = 3,6 : 2 = 1,8 cm (thân và đầu nhọn chung đáy) · V_trụ = π·1,8²·4 = 12,96π (cm³) · V_nón = "
             "(1/3)π·1,8²·3,5 = 3,78π (cm³) · V = 16,74π ≈ 52,6 (cm³). Đề KHÔNG cho π ≈ 3,14 ⇒ giữ π rồi mới làm "
             "tròn (16,74π ≈ 52,59). Vậy."),
    dict(nhan="Bài 8.", chang="reflection", tier="btvn", dang="NB5+TH3", level=2, ma="tl-dongda-54-tr23", ht="th_dan",
         de=y(r"Có một chai đựng nước. Bạn Bình đo được đường kính của đáy chai bằng $6$ cm, đo chiều cao của phần "
              r"nước trong chai được $12$ cm ({H0})." + ng("dd11"),
              r"a) [NB] Tính thể tích nước được chứa trong chai.",
              r"b) [TH] Lật ngược chai và đo chiều cao của phần hình trụ không chứa nước được $9$ cm ({H1}). Tính thể "
              r"tích $V$ của chai, làm tròn đến hàng đơn vị (giả thiết phần thể tích vỏ chai không đáng kể)."),
         hinh=[hinh2(lambda a, b: chai_ab(6, 12, 9, a, b),
                     "Hình thứ nhất: chai đứng, đáy đường kính 6 cm, nước trong phần hình trụ cao 12 cm. Hình thứ hai: "
                     "chai lật ngược, phần hình trụ không chứa nước cao 9 cm")],
         hints=["Khi lật ngược chai, phần không chứa nước có dạng hình gì? Bán kính đáy và chiều cao của phần đó bằng "
                "bao nhiêu?",
                "Thể tích của chai bằng tổng thể tích của những phần nào?"],
         ghi="a) r = 6 : 2 = 3 cm · V_nước = πr²h = π·3²·12 = 108π (cm³) (≈ 339,29, đề không yêu cầu làm tròn ý a ⇒ "
             "để 108π). b) Phần không chứa nước khi lật ngược là hình trụ r = 3 cm, h = 9 cm · V_trống = π·3²·9 = 81π "
             "(cm³) · thể tích chai V = 108π + 81π = 189π ≈ 594 (cm³). Đề KHÔNG cho π ≈ 3,14 ⇒ giữ π rồi mới làm tròn "
             "(189π ≈ 593,76). Vậy mỗi ý."),
]

DAP_TN = {"Bài 2.": "B C", "Bài 3.": "C A"}

TM_DANG = {  # dang_id → (onclass, btvn) chốt trong thuyết minh phiếu 2 (19/11)
    "NB1": (1, 0), "NB2": (2, 0), "NB3": (2, 0), "NB4": (2, 1), "NB5": (0, 1),
    "TH1": (0, 1), "TH2": (0, 2), "TH3": (0, 1), "VD1": (1, 0),
}


def khoi_bai():
    return [k for k in KHOI if "nhan" in k]


def danh_so_hinh():
    so, out = 0, {}
    for k in khoi_bai():
        ds = []
        for h in k.get("hinh", []):
            so += 1
            ds.append(so)
            if h.get("hai"):
                so += 1
                ds.append(so)
        out[k["nhan"]] = ds
    return out


def de_in(k, so):
    s = k["de"]
    for i, n in enumerate(so[k["nhan"]]):
        s = s.replace("{H%d}" % i, f"Hình {n}")
    return s


def hinh_in(k, so):
    if not k.get("hinh"):
        return None
    h, ds = k["hinh"][0], so[k["nhan"]]
    if h.get("hai"):
        return {"type": "tikz", "tikz": h["tikz"](f"Hình {ds[0]}", f"Hình {ds[1]}"), "caption": "", "pos": h["pos"],
                "width": h["width"]}
    return {"type": "tikz", "tikz": h["tikz"], "caption": f"Hình {ds[0]}", "pos": h["pos"], "width": h["width"]}


def cho_tho(k, so):
    s = de_in(k, so)
    for h in k.get("hinh", []):
        s += f" [HÌNH ĐÃ VẼ SẴN: {h['mota']}]"
    return s


def kiem():
    loi = []

    def bang(ten, that, mong, tol=1e-6):
        if abs(that - mong) > tol:
            loi.append(f"{ten}: máy {that} ≠ sơ đồ {mong}")

    p = math.pi
    bang("B1", 8 * 12 * 20, 1920)
    bang("VD1 V1/π", 1 ** 2 * 2, 2)
    bang("VD1 V/π", 2 - 2 / 3, 4 / 3)
    bang("B2 V/π", 3 ** 2 * 3 + 0.5 * 4 / 3 * 3 ** 3, 45)
    bang("B2 sai A", 3 ** 2 * 3 + 4 / 3 * 3 ** 3 - 45, 18)   # A khác B (không trùng đáp án)
    bang("B3 V/π", 5 ** 2 * 18, 450)
    bang("VD2a", PI * 15 ** 2 * 40, 28260)
    bang("VD2b bồn", PI * 60 ** 2 * 150, 1695600)
    bang("VD2b", PI * 60 ** 2 * 150 / (PI * 15 ** 2 * 40), 60)
    bang("B4a", 2 * PI * 12 * 25, 1884)
    bang("B4b", PI * 12 ** 2 * 25, 11304)
    moi = 0.8 * PI * 12 ** 2 * 25
    bang("B4c mỗi lần", moi, 9043.2)
    bang("B4c", math.ceil(150000 / moi), 17)
    bang("B4c 16 chưa đủ", float(16 * moi < 150000), 1)
    bang("B5a", PI * 7 ** 2 * 8, 1230.88)
    bang("B5b", PI * 8 ** 2 * 6, 1205.76)
    bang("B6 V/π", (7 ** 2 - 5 ** 2) * 10, 240)
    bang("B7 V/π", 1.8 ** 2 * 4 + 1.8 ** 2 * 3.5 / 3, 16.74)
    bang("B7", round(16.74 * p, 1), 52.6)
    bang("B8a V/π", 3 ** 2 * 12, 108)
    bang("B8b V/π", 3 ** 2 * 12 + 3 ** 2 * 9, 189)
    bang("B8b", round(189 * p), 594)
    return loi


def dem_the():
    dem_ = collections.Counter()
    for k in khoi_bai():
        if k["ht"] == "vi_du":
            continue
        ma = k["dang"].split("+")
        for t in re.findall(r"\[(NB|TH|VD)\]", k["de"]):
            dem_[(next(mm for mm in ma if re.match(rf"{t}\d", mm)), k["tier"])] += 1
    loi = []
    for d, (lop, btvn) in TM_DANG.items():
        for tier, want in (("onclass", lop), ("btvn", btvn)):
            if dem_[(d, tier)] != want:
                loi.append(f"{d} {tier}: sơ đồ {dem_[(d, tier)]} thẻ, TM {want}")
    tong = collections.Counter()
    for (d, tier), n in dem_.items():
        tong[(re.match(r"[A-Z]+", d)[0], tier)] += n
    return loi, dict(tong)


if __name__ == "__main__":
    l1 = kiem()
    l2, tong = dem_the()
    so = danh_so_hinh()
    print("thẻ:", tong, "· hình:", sum(len(v) for v in so.values()), so)
    for l in l1 + l2:
        print("✗", l)
    print("SẠCH" if not (l1 + l2) else f"{len(l1 + l2)} lỗi")
    sys.exit(1 if (l1 + l2) else 0)
