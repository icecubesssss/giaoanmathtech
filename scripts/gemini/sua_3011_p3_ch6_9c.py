#!/usr/bin/env python3
"""Sửa Phiếu 6.3 ch.VI 9C (30/11/2026) theo lượt duyệt 2 trên checklist.

- "VD2 phương pháp giải không phù hợp (nhẩm nghiệm)": đề giữ, lời giải đổi sang a+b+c=0 (Bài 7 cũ cùng cách).
- "Cách dẫn dắt, chia ý làm HS bị động, bám câu hỏi thì làm thiếu": theo khuôn 6.2, a) điều kiện / chứng minh
  có nghiệm, b) yêu cầu chính; bỏ ý giàn giáo. Bài đề tuyển sinh HN giữ nguyên. Bỏ gợi ý bài làm thêm.
- "Thiếu nhận biết giải hệ hai phương trình bậc nhất hai ẩn": thêm bài giải hệ (Bài 4 mới), bỏ ý trùng 4b cũ.
Đề do Claude chốt (bảng DE), Gemini viết lời giải; kiem() tính lại bằng SymPy.

    .venv/bin/python scripts/gemini/sua_3011_p3_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua3011-p3-ch6-9c
    .venv/bin/python scripts/gemini/sua_3011_p3_ch6_9c.py lap [--ghi]
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_dung_p3_ch6_9c import CHUNG, MODEL, SEED  # noqa: E402

VID = "sua3011-p3-ch6-9c"
SEED = str(SEED)
TM = str(Path(SEED).parent / "thuyet-minh.json")


def hai_y(dau, a, b, nguon="", muc="TH"):
    return dau + nguon + r"[[br]]a) [NB] " + a + r"[[br]]b) [" + muc + "] " + b


N = lambda s: f" [[nguon:{s}]]"  # noqa: E731
CM2 = r"Chứng minh phương trình có hai nghiệm phân biệt $x_1$, $x_2$."

BAI_MOI = "Bài 0."
DE = {  # nhãn CŨ -> (đề mới, ghi chú đáp số cho thợ)
    BAI_MOI: (r"Giải các hệ phương trình sau: [[nguon:số liệu lấy từ đề luyện thi vào 10 số 5, Mathtech, 2025--2026]][[br]]a) [NB] $\begin{cases}x_1+x_2=7\\x_1-x_2=3\end{cases}$[[br]]b) [NB] $\begin{cases}x_1+x_2=2\\3x_1+2x_2=7\end{cases}$",
              "a) phương pháp cộng đại số, (5; 2). b) phương pháp thế $x_1=2-x_2$, (3; -1). Kết mỗi ý bằng nghiệm của hệ."),
    "Bài 5.": (hai_y(r"Cho phương trình $x^2-3x+m=0$ ($m$ là tham số).",
                     r"Tìm $m$ để phương trình có hai nghiệm phân biệt.",
                     r"Tìm $m$ để hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1-2x_2=6$.", N("GK2 THCS Ba Đình, 2024--2025")),
               "a) $m<9/4$. b) $m=-4$."),
    "Bài 6.": (hai_y(r"Cho phương trình $x^2-3x+m-1=0$ ($m$ là tham số).",
                     r"Tìm $m$ để phương trình có nghiệm.",
                     r"Tìm $m$ để phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $2x_1-5x_2=-8$.", N("GK2 THCS Mai Dịch, 2025--2026")),
               "a) $m\\le 13/4$. b) $m=3$."),
    "Bài 7.": (hai_y(r"Cho phương trình $x^2-2(m-1)x+2m-3=0$ ($m$ là tham số).",
                     r"Chứng minh phương trình luôn có hai nghiệm với mọi giá trị của $m$.",
                     r"Tìm $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1=3x_2$.", N("thi thử vào 10 lần 1, Phòng GD\&ĐT Quốc Oai, 2024--2025")),
               "a) $\\Delta=4(m-2)^2\\ge0$. b) giải GIỐNG Ví dụ 2: phân biệt khi $m\\ne2$; $a+b+c=0$ nên hai nghiệm là $1$ và $2m-3$; $x_1=3x_2$ chưa biết nghiệm nào là $x_1$ nên xét hai trường hợp: $2m-3=3$ ($m=3$), $1=3(2m-3)$ ($m=5/3$). KHÔNG lập phương trình bậc hai ẩn $m$."),
    "Bài 15.": (hai_y(r"Cho phương trình $4x^2-2x-1=0$.", CM2,
                      r"Không giải phương trình, hãy tính giá trị của biểu thức $A=(x_1-x_2)^2-x_1\left(x_1-\dfrac12\right)$.", N("HK2 THCS Phúc Đồng, 2025--2026")),
                "$A=1$. b) khai triển, rút gọn, hạ bậc $x_2^2$ ngay trong lời giải ý b)."),
    "Bài 16.": (hai_y(r"Cho phương trình $x^2-3x-1=0$.", CM2,
                      r"Không giải phương trình, hãy tính giá trị của biểu thức $A=x_1^3+10x_2-30$.", N("thi thử vào 10, THCS Mỹ Đình 2, 2026--2027")),
                "$A=3$."),
    "Bài 17.": (hai_y(r"Cho phương trình $x^2-8x-5=0$.", CM2,
                      r"Với $x_1>x_2$, không giải phương trình, tính giá trị biểu thức $T=\dfrac{|x_1|-|x_2|}{x_1^2+x_2^2}$.", N("thi thử vào 10, Cụm trường THCS công lập, 2026--2027")),
                "$T=4/37$. Xét dấu hai nghiệm trong ý b)."),
    "Bài 18.": (hai_y(r"Cho phương trình $x^2-2mx+m-1=0$ ($m$ là tham số).",
                      r"Chứng minh phương trình luôn có hai nghiệm phân biệt với mọi giá trị của $m$.",
                      r"Tìm $m$ để hai nghiệm phân biệt $x_1$, $x_2$ thỏa mãn $x_1^2x_2+mx_2-x_2=4$.", N("đề luyện thi vào 10 số 8, Mathtech, 2025--2026")),
                "a) $\\Delta=(2m-1)^2+3>0$. b) $m=-1$ hoặc $m=2$."),
}

VD2_DE = (r"\textbf{Ví dụ 2.} Cho phương trình $x^2-(2m+3)x+2(m+1)=0$ (ẩn $x$, tham số $m$).[[br]]a) Tìm $m$ để phương trình có hai nghiệm phân biệt.[[br]]b) Tìm $m$ để phương trình có hai nghiệm phân biệt mà nghiệm này gấp $4$ lần nghiệm kia. [[nguon:tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright, Dạng 2, Bài 2]][[br]]{\sffamily\bfseries\color{brand}Lời giải}[[br]]")

# Ví dụ 4, 5: đề tách đúng hai ý như bài tập (khuôn Ví dụ 7 phiếu 6.2)
VD_TACH = {
    "Ví dụ 4.": [
        (r"Tìm các giá trị của $m$ để phương trình có hai nghiệm phân biệt $x_1$, $x_2$ sao cho $x_1<x_2$ và $|x_1|-|x_2|=-6$. [[nguon",
         r"[[br]]a) Chứng minh phương trình luôn có hai nghiệm phân biệt với mọi $m$.[[br]]b) Tìm $m$ để hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1<x_2$ và $|x_1|-|x_2|=-6$. [[nguon"),
        (r"Lời giải}[[br]]Phương trình có", r"Lời giải}[[br]]a) Phương trình có"),
        (r"[[br]]Vì $x_1<x_2$ và hai nghiệm trái dấu", r"[[br]]b) Vì $x_1<x_2$ và hai nghiệm trái dấu"),
    ],
    "Ví dụ 5.": [
        (r"Tìm các giá trị của tham số $m$ sao cho phương trình $x^2-2mx-4m-5=0$ có hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1^2-2(m-1)x_1+2x_2-4m=5+2x_1x_2$. [[nguon",
         r"Cho phương trình $x^2-2mx-4m-5=0$ ($m$ là tham số).[[br]]a) Chứng minh phương trình luôn có hai nghiệm phân biệt với mọi $m$.[[br]]b) Tìm $m$ để hai nghiệm $x_1$, $x_2$ thỏa mãn $x_1^2-2(m-1)x_1+2x_2-4m=5+2x_1x_2$. [[nguon"),
        (r"Lời giải}[[br]]Ta có $\Delta", r"Lời giải}[[br]]a) Ta có $\Delta"),
        (r"nên phương trình luôn có hai nghiệm $x_1$, $x_2$.[[br]]Theo định lí Viète",
         r"nên phương trình luôn có hai nghiệm phân biệt $x_1$, $x_2$.[[br]]b) Theo định lí Viète"),
    ],
}

NHAM = (r"[[br]]$\bullet$\; Nhẩm nghiệm (Bài 20): nếu $a+b+c=0$ thì phương trình $ax^2+bx+c=0$ ($a\ne0$) có một nghiệm là $x=1$, nghiệm còn lại là $x=\dfrac{c}{a}$.")

GHI_CHU = {
    "practice1": "Bài 1--5 hỏi nhanh cả lớp để nắm nhịp giải hệ, lập hệ theo tổng hai nghiệm rồi thay vào tích. Làm Ví dụ 1, 2 cùng lớp; ở Ví dụ 2 cho học sinh tính $a+b+c$ trước khi giải. Bài 6--8 chỉ còn ý điều kiện và yêu cầu chính, học sinh tự trình bày vào vở.",
    "practice2": "Bài 9--15 hỏi nhanh cả lớp. Mỗi mạch làm ví dụ mẫu trước khi học sinh làm bài; Bài 16--19 chỉ còn ý điều kiện và yêu cầu chính, Bài 20--21 để đề nguyên cho học sinh tự giải như đi thi.",
    "reflection": "Sơ đồ tư duy 5 phút cuối buổi; Bài tập về nhà in thành phiếu riêng (Bài 22--38); Bài 39--43 là bài làm thêm (không tính vào quỹ giờ chính khóa).",
}

# thuyết minh Phiếu 3: stt -> onclass mới; thêm dòng NB9 sau stt 8
TM_SO = {2: 8, 3: 10, 5: 7, 9: 3}
TM_MOI = {"dang": "Ôn Chương I: giải hệ hai phương trình bậc nhất hai ẩn $x_1$, $x_2$ bằng phương pháp cộng đại số và phương pháp thế — bước giải hệ trong dạng hệ thức bậc nhất",
          "band": "NB", "loai": "NB kiến thức cũ", "decompose": "none", "vidu": 0, "onclass": 2, "btvn": 0,
          "lythuyet": 0, "source_refs": ["v10-luyen-de-5-2025-III3"], "gian_giao": ""}


def kiem():
    x, m, y = sp.symbols("x m y")
    assert sp.solve([x+y-7, x-y-3]) == {x: 5, y: 2}
    assert sp.solve([x+y-2, 3*x+2*y-7]) == {x: 3, y: -1}
    for p, r2 in [(x**2-(2*m+3)*x+2*(m+1), 2*m+2), (x**2-2*(m-1)*x+2*m-3, 2*m-3)]:
        assert sp.expand((x-1)*(x-r2) - p) == 0
    assert sorted(sp.solve((2*m+2-4)*(4*(2*m+2)-1), m)) == [-sp.Rational(7, 8), 1]
    assert sorted(sp.solve((2*m-3-3)*(3*(2*m-3)-1), m)) == [sp.Rational(5, 3), 3]

    def nghiem(p):
        return sorted(sp.solve(p, x), key=float, reverse=True)

    for p, bt in [(4*x**2-2*x-1, lambda u, v: (u-v)**2-u*(u-sp.Rational(1, 2))),
                  (x**2-3*x-1, lambda u, v: u**3+10*v-30)]:
        r = nghiem(p)
        val = {sp.simplify(sp.expand(bt(a, b))) for a, b in (r, r[::-1])}
        assert val == ({1} if p.coeff(x, 2) == 4 else {3}), val
    u, v = nghiem(x**2-8*x-5)
    assert sp.simplify((abs(u)-abs(v))/(u**2+v**2) - sp.Rational(4, 37)) == 0


def bai(seed):
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def vi_du(seed, ten):
    (b,) = [b for s in seed["stages"] for b in s["blocks"]
            if b.get("text", "").startswith(r"\textbf{" + ten + "}")]
    return b


def viec():
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    dong = []
    for n, (de, ghi_chu) in DE.items():
        cu = B[n]["solution"] if n in B else "(bài mới)"
        dong.append(f"- {n}\n    ĐỀ: {de}\n    LỜI GIẢI CŨ: {cu}\n    GHI CHÚ: {ghi_chu}")
    prompt = CHUNG + r'''
## Việc 1: viết lại LỜI GIẢI (sổ tay giáo viên) cho các bài dưới đây (buổi này: định lí Viète, biểu thức không đối xứng). Đề giáo viên đã chốt — chép NGUYÊN vào "statement" (giữ cả [[nguon:…]], [[br]], thẻ [NB]/[TH]).
- Lời giải trình bày như bài thi. Mỗi ý bắt đầu "a) …", cách nhau [[br]]; dòng con mở đầu [[br]]\hspace*{1.4em} (đúng MỘT \hspace*{1.4em} mỗi dòng). Mỗi mắt xích biến đổi một dòng.
- Chỉ trả lời đúng cái từng ý hỏi, không làm thêm việc của ý sau. Ý sau được dùng kết quả ý trước ("Theo câu a), …"). KHÔNG dẫn câu c).
- Trước khi dùng Viète ở ý b) phải nêu phương trình có nghiệm (dẫn câu a) hoặc điều kiện). Ý cuối kết bằng dòng "Vậy …".
- KHÔNG dùng "suy ra", "do đó", "chứng tỏ" (viết "nên"). Không dấu ba chấm, không câu cụt, không nháp, không dấu chấm phẩy (nghiệm của hệ viết "$x_1=5$ và $x_2=2$").

## Việc 2: VÍ DỤ 2 đổi cách giải sang NHẨM NGHIỆM (label "Ví dụ 2.")
- "statement" = đúng chuỗi đầu dưới đây, viết nối tiếp lời giải vào cuối (không sửa chữ nào của phần đã cho). "solution" để chuỗi rỗng.
- Cách giải: a) $a+b+c=1-(2m+3)+2(m+1)=0$ nên phương trình có hai nghiệm $x=1$ và $x=2m+2$; hai nghiệm phân biệt khi $2m+2\ne1$. b) đề không nói nghiệm nào gấp nghiệm nào nên xét hai trường hợp $2m+2=4\cdot1$ và $1=4(2m+2)$; đối chiếu điều kiện câu a); Vậy $m=1$ hoặc $m=-\dfrac78$.
- KHÔNG tính $\Delta$, KHÔNG dùng hệ hai phương trình, KHÔNG phương trình bậc hai ẩn $m$.
- Định dạng: lời giải bắt đầu "a) …", dòng con "[[br]]\hspace*{1.4em}…", ý b bắt đầu "[[br]]b) …".
- Điền khuyết 6–8 ô [[fill:đáp án]] ở chỗ then chốt (giá trị $a+b+c$, nghiệm thứ hai, điều kiện của $m$, hai phương trình của hai trường hợp, kết quả). Ô trong $…$ thì đáp án KHÔNG bọc $. Giá trị đã khoét không được in sẵn ở dòng khác phía dưới; dòng "Vậy" cũng khoét. Không để ba dấu "]" liền nhau.
Chuỗi đầu của Ví dụ 2:
''' + VD2_DE + r'''

Đầu ra {"sua":[{"label","statement","solution"}…],"ghi_chu":"…"} — đủ mọi bài và "Ví dụ 2.", đúng nhãn.

## Sơ đồ
''' + "\n".join(dong) + "\n"
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": SEED, "labels": list(DE) + ["Ví dụ 2."]}}
    (REPO / f"storage/gemini/hang-doi/{VID}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print(VID, len(DE), "bài + VD2", len(prompt) // 1000, "k ký tự")


def don(s):
    return re.sub(r"(\\hspace\*\{1\.4em\}){2,}", lambda _: r"\hspace*{1.4em}", s)


def soat(s, n):
    assert "⇒" not in s and "]]]" not in s and ";" not in s.replace(r"\;", ""), (n, s)
    assert not re.search(r"[Dd]o đó|[Ss]uy ra|[Cc]hứng tỏ|nháp|…|câu c\)|Leftrightarrow", s), (n, s)


def lap(ghi):
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    assert len(B) == 42, "seed đã sửa rồi"
    kq = json.loads((REPO / f"storage/gemini/xong/{VID}.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    tra = {r["label"].rstrip(".") + ".": r for r in data["sua"]}
    assert set(tra) == set(DE) | {"Ví dụ 2."}, set(tra) ^ set(DE)
    print("## ghi chú thợ:", data["ghi_chu"])

    def in_ra(n, s):
        print(f"--- {n}\n   " + s.replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))

    moi = {"type": "problem", "label": BAI_MOI, "level": 1, "tier": "onclass", "dang_id": "NB9", "hints": []}
    for n, (de, _) in DE.items():
        s = don(SUA.get(n, tra[n]["solution"]))
        soat(s, n)
        b = moi if n == BAI_MOI else B[n]
        b["statement"], b["solution"] = de, s
        in_ra(n, s)

    vd2 = don(SUA.get("Ví dụ 2.", tra["Ví dụ 2."]["statement"]))
    assert vd2.startswith(VD2_DE) and vd2.count("[[fill:") >= 5
    soat(vd2.split("Lời giải}")[1], "Ví dụ 2.")
    in_ra("Ví dụ 2.", vd2)
    vi_du(seed, "Ví dụ 2.")["text"] = vd2
    for ten, cap in VD_TACH.items():
        b = vi_du(seed, ten)
        for cu, thay in cap:
            assert b["text"].count(cu) == 1, cu
            b["text"] = b["text"].replace(cu, thay)
        dau, than = b["text"].split("Lời giải}[[br]]")
        dong = than.split("[[br]]")
        dong = [d if d.startswith(("a) ", "b) ")) else r"\hspace*{1.4em}" + d for d in dong]
        b["text"] = dau + "Lời giải}[[br]]" + "[[br]]".join(dong)
        in_ra(ten, b["text"])

    # Bài 4 cũ: bỏ ý b) (giải hệ — đã có bài giải hệ riêng)
    b4 = B["Bài 4."]
    de4 = b4["statement"].split("[[br]]")
    sol4 = b4["solution"].split("[[br]]")
    assert len(de4) == 4 and len(sol4) == 3
    b4["statement"] = "[[br]]".join([de4[0], de4[1], "b)" + de4[3][2:]])
    b4["solution"] = "[[br]]".join([sol4[0], "b)" + sol4[2][2:]])

    # bỏ gợi ý còn lại ở cuối phiếu
    for b in B.values():
        if b.get("tier") == "extend":
            b["hints"] = []

    for s in seed["stages"]:
        if s["kind"] in GHI_CHU:
            s["teacher_note"] = GHI_CHU[s["kind"]]
        if s["kind"] == "practice1":
            i = s["blocks"].index(b4)  # sau 3 câu trắc nghiệm, Đúng/Sai (dan_dat_gate)
            s["blocks"].insert(i, moi)
            dich = s["blocks"][0]
            assert "Bài 20 —" in dich["text"]
            dich["text"] = dich["text"].replace("Bài 20 —", "Bài 21 —")
    note = [b for b in seed["stages"][0]["blocks"] if b.get("type") == "noted"]
    assert len(note) == 1 and "Nhẩm nghiệm" not in note[0]["text"]
    note[0]["text"] += NHAM
    i = 0
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                i += 1
                b["label"] = f"Bài {i}."
    assert i == 43

    tm = json.loads((REPO / TM).read_text())
    rows = tm["phieu"][2]["rows"]
    assert len(rows) == 25 and rows[7]["stt"] == 8
    for r in rows:
        if r["stt"] in TM_SO:
            r["onclass"] = TM_SO[r["stt"]]
    rows.insert(8, dict(TM_MOI))
    for k, r in enumerate(rows, 1):
        r["stt"] = k
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        (REPO / TM).write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED, TM)


# Claude sửa tay sau khi soát (nhãn -> lời giải; "Ví dụ 2." -> cả khối ví dụ)
SUA = {"Ví dụ 2.": VD2_DE + "[[br]]".join([
    r"a) Ta có $a+b+c=1-(2m+3)+2(m+1)=[[fill:0]]$ nên phương trình có hai nghiệm là $x=1$ và $x=[[fill:2m+2]]$.",
    r"\hspace*{1.4em}Phương trình có hai nghiệm phân biệt khi $2m+2\ne 1$, hay $m\ne[[fill:-\dfrac12]]$.",
    r"b) Đề bài không cho biết nghiệm nào gấp $4$ lần nghiệm kia nên xét hai trường hợp.",
    r"\hspace*{1.4em}Trường hợp 1: $[[fill:2m+2=4\cdot 1]]$, nên $m=[[fill:1]]$ (thỏa mãn điều kiện ở câu a).",
    r"\hspace*{1.4em}Trường hợp 2: $[[fill:1=4(2m+2)]]$, nên $m=[[fill:-\dfrac78]]$ (thỏa mãn điều kiện ở câu a).",
    r"\hspace*{1.4em}Vậy $m=[[fill:1]]$ hoặc $m=[[fill:-\dfrac78]]$."])}

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
