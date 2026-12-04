#!/usr/bin/env python3
"""Sửa Phiếu 6.3 lượt 2 ngày 30/11/2026 — chạy SAU sua_3011_p3_ch6_9c.py.

Thầy chốt: cách chính là THAY NGƯỢC tổng, tích vào biểu thức; hạ bậc chỉ còn ở bài mở rộng;
bài bậc ba (Bài 17 trên lớp, Bài 29, 33 BTVN) chuyển sang mở rộng.

    .venv/bin/python scripts/gemini/sua_3011b_p3_ch6_9c.py viec
    python3 scripts/gemini/tho.py --mot sua3011b-p3-ch6-9c
    .venv/bin/python scripts/gemini/sua_3011b_p3_ch6_9c.py lap [--ghi]
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sua_3011_p3_ch6_9c import SEED, TM, bai, don, soat, vi_du  # noqa: E402
from viec_dung_p3_ch6_9c import CHUNG, MODEL  # noqa: E402

sys.path.insert(0, str(REPO))

VID = "sua3011b-p3-ch6-9c"
BAC_BA = ["Bài 17.", "Bài 29.", "Bài 33."]
NGUON = r" [[nguon:số liệu lấy từ tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright, Dạng 1"

NB10 = dict(
    statement=r"[NB] Phương trình $x^2-4x-7=0$ có hai nghiệm $x_1$, $x_2$. Thay $4=x_1+x_2$ vào biểu thức $4x_1$, ta được" + NGUON + ", Bài 6]]",
    options=["$x_1^2+x_1x_2$", "$x_1+x_2+x_1$", "$x_1x_2+x_2^2$", "$x_1^2+x_2^2$"], answer="A")

DE = {  # nhãn hiện tại -> (đề, ghi chú cho thợ)
    "Bài 10.": (NB10["statement"], "Trắc nghiệm, đáp án A. Lời giải một dòng bắt đầu 'Chọn A.'."),
    "Bài 13.": (r"Dùng định lí Viète:" + NGUON + r"]][[br]]a) [NB] Phương trình $x^2-6x+8=0$ có hai nghiệm $x_1$, $x_2$. Viết các số $6$ và $8$ theo $x_1$, $x_2$.[[br]]b) [NB] Phương trình $2x^2-4x-3=0$ có hai nghiệm $x_1$, $x_2$. Số $2$ bằng tổng hay tích của hai nghiệm?[[br]]c) [NB] Phương trình $x^2-2x+m+2=0$ có hai nghiệm $x_1$, $x_2$. Viết $2$ và $m+2$ theo $x_1$, $x_2$.[[br]]d) [NB] Phương trình $x^2-3x-40=0$ có hai nghiệm $x_1$, $x_2$. Thay $3=x_1+x_2$ vào $3x_2$ rồi khai triển.",
                "a) $6=x_1+x_2$, $8=x_1x_2$. b) $2=x_1+x_2$ (tích là $-\\dfrac32$). c) $2=x_1+x_2$, $m+2=x_1x_2$. d) $3x_2=x_1x_2+x_2^2$."),
    "Bài 15.b": (r"b) [NB] Với phương trình ở câu a), thay $m-1=x_1x_2$ vào biểu thức $(m-1)x_2$ rồi thu gọn.",
                 "Chỉ ý b). $(m-1)x_2=x_1x_2\\cdot x_2=x_1x_2^2$. Trả về trong solution đúng một dòng bắt đầu 'b) '."),
    "Bài 16.": (None, "Ý b) làm bằng THAY NGƯỢC: phương trình có $x_1+x_2=\\dfrac12$ nên thay $\\dfrac12=x_1+x_2$ vào $x_1\\left(x_1-\\dfrac12\\right)=x_1(x_1-x_1-x_2)=-x_1x_2$; $A=(x_1-x_2)^2+x_1x_2=(x_1+x_2)^2-3x_1x_2=\\dfrac14+\\dfrac34=1$."),
    "Bài 19.": (None, "Ý b) THAY NGƯỢC: Viète $x_1+x_2=2m$, $x_1x_2=m-1$; $mx_2-x_2=(m-1)x_2=x_1x_2\\cdot x_2=x_1x_2^2$; hệ thức thành $x_1^2x_2+x_1x_2^2=4$, $x_1x_2(x_1+x_2)=4$, $2m(m-1)=4$; $m^2-m-2=0$; $a-b+c=0$; $m=-1$ hoặc $m=2$."),
    "Bài 21.": (None, "Cách làm: $\\Delta=5>0$; $x_1+x_2=3$, $x_1x_2=1$. Vì $x_1x_2=1$ nên $x_1$, $x_2$ khác $0$, $\\dfrac1{x_1}=x_2$, $\\dfrac1{x_2}=x_1$. Khi đó $Q=(3x_2-1)x_2+3x_1\\cdot x_1-x_1=3x_2^2-x_2+3x_1^2-x_1=3(x_1^2+x_2^2)-(x_1+x_2)$; $x_1^2+x_2^2=7$; $Q=18$. KHÔNG dùng lập phương, KHÔNG hạ bậc."),
}

VD_GHI_CHU = {
    "Ví dụ 3.": "Chỉ viết lại ý b). THAY NGƯỢC: $x_1+x_2=3$, $x_1x_2=-5$. Số $3$ trong $3x_2$ chính là $x_1+x_2$ nên $3x_2=(x_1+x_2)x_2=x_1x_2+x_2^2$. $A=x_1^2+x_2^2+x_1x_2=(x_1+x_2)^2-x_1x_2=9+5=14$. Khoét 4-5 ô.",
    "Ví dụ 5.": "Chỉ viết lại ý b). Viète: $x_1+x_2=2m$, $x_1x_2=-4m-5$. THAY NGƯỢC $2m=x_1+x_2$ vào vế trái $x_1^2-2(m-1)x_1+2x_2-4m = x_1^2-2mx_1+2x_1+2x_2-2\\cdot 2m = x_1^2-(x_1+x_2)x_1+2(x_1+x_2)-2(x_1+x_2) = -x_1x_2$. Khi đó $-x_1x_2=5+2x_1x_2$, $x_1x_2=-\\dfrac53$; $-4m-5=-\\dfrac53$; $m=-\\dfrac56$. Khoét 5-6 ô.",
}


def dau_b(text):
    """Cắt ví dụ tại dòng mở đầu ý b) của LỜI GIẢI: (phần giữ nguyên, ý b cũ)."""
    de, giai = text.split("Lời giải}")
    giu, cu = giai.split("[[br]]b) ")
    return de + "Lời giải}" + giu + "[[br]]", "b) " + cu


def kiem():
    x, m = sp.symbols("x m")

    def nghiem(p):
        u, v = sp.solve(p, x)
        return [(u, v), (v, u)]

    for u, v in nghiem(x**2-3*x-5):
        assert sp.simplify(u**2+3*v-14) == 0
    for u, v in nghiem(4*x**2-2*x-1):
        assert sp.simplify((u-v)**2-u*(u-sp.Rational(1, 2))-1) == 0
    for u, v in nghiem(x**2-3*x+1):
        assert sp.simplify((3*v-1)/u+3*u/v-u-18) == 0
    for gt in (-1, 2):
        for u, v in nghiem(x**2-2*gt*x+gt-1):
            assert sp.simplify(u**2*v+gt*v-v-4) == 0
    gt = -sp.Rational(5, 6)
    for u, v in nghiem(x**2-2*gt*x-4*gt-5):
        assert sp.simplify(u**2-2*(gt-1)*u+2*v-4*gt-5-2*u*v) == 0


def viec():
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    dong = []
    for n, (de, ghi_chu) in DE.items():
        b = B[n.replace(".b", ".")]
        dong.append(f"- {n}\n    ĐỀ: {de or b['statement']}\n    LỜI GIẢI CŨ: {b['solution']}\n    GHI CHÚ: {ghi_chu}")
    for n, ghi_chu in VD_GHI_CHU.items():
        giu, cu = dau_b(vi_du(seed, n)["text"])
        dong.append(f"- {n}\n    Ý b) CŨ: {cu}\n    GHI CHÚ: {ghi_chu}")
    prompt = CHUNG + r'''
## Việc: đổi cách giải từ "hạ bậc" sang "THAY NGƯỢC tổng, tích hai nghiệm vào biểu thức"
Thay ngược = nhận ra một số hoặc biểu thức chứa $m$ trong đề đúng bằng $x_1+x_2$ hoặc $x_1x_2$ (theo định lí Viète), thay vào để biểu thức chỉ còn $x_1$, $x_2$ rồi đưa về tổng, tích. TUYỆT ĐỐI KHÔNG viết "$x_1^2=…x_1+…$" và không dùng chữ "hạ bậc".
- Đề giáo viên đã chốt — chép NGUYÊN vào "statement" (với bài ghi ĐỀ).
- Lời giải trình bày như bài thi. Trước khi thay, viết rõ định lí Viète, rồi một dòng nói số nào bằng tổng hay tích ("Vì $x_1+x_2=3$ nên thay $3=x_1+x_2$ vào …"). Mỗi mắt xích một dòng.
- Bài có a), b): "solution" gồm cả hai ý (ý a giữ nguyên chữ cũ). Ý bắt đầu "a) …", "b) …" cách nhau [[br]]; dòng con mở đầu [[br]]\hspace*{1.4em} (đúng MỘT lần mỗi dòng). Bài không chia ý: mỗi dòng sau dòng đầu mở đầu \hspace*{1.4em}. Kết bằng dòng "Vậy …".
- KHÔNG dùng "suy ra", "do đó", "chứng tỏ". Không dấu ba chấm, không nháp, không dấu chấm phẩy.
- VÍ DỤ: "statement" = CHỈ ý b) mới của lời giải, bắt đầu "b) ", dòng con "[[br]]\hspace*{1.4em}…", có [[fill:đáp án]] ở chỗ then chốt. Ô trong $…$ thì đáp án KHÔNG bọc $. Giá trị đã khoét không in sẵn ở dòng phía dưới (dòng "Vậy" cũng khoét). Không để ba dấu "]" liền nhau. "solution" để chuỗi rỗng.
Đầu ra {"sua":[{"label","statement","solution"}…],"ghi_chu":"…"} — đủ mọi mục, đúng nhãn.

## Sơ đồ
''' + "\n".join(dong) + "\n"
    v = {"id": VID, "model": MODEL, "prompt": prompt, "files": [], "schema": "scripts/gemini/schema/sua-bai-phieu.json",
         "timeout": "900s", "meta": {"loai": VID, "seed": SEED, "labels": list(DE) + list(VD_GHI_CHU)}}
    (REPO / f"storage/gemini/hang-doi/{VID}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
    print(VID, len(prompt) // 1000, "k ký tự")


def lap(ghi):
    seed = json.loads((REPO / SEED).read_text())
    B = bai(seed)
    assert len(B) == 43 and "x_1^3" in B["Bài 17."]["statement"], "seed không đúng trạng thái đầu vào"
    kq = json.loads((REPO / f"storage/gemini/xong/{VID}.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    tra = {r["label"].rstrip("."): r for r in data["sua"]}
    assert set(tra) == {n.rstrip(".") for n in [*DE, *VD_GHI_CHU]}, set(tra)
    print("## ghi chú thợ:", data["ghi_chu"])

    def in_ra(n, s):
        print(f"--- {n}\n   " + s.replace("[[br]]", "\n   ").replace(r"\hspace*{1.4em}", "  "))

    for n, (de, _) in DE.items():
        s = don(SUA.get(n, tra[n.rstrip(".")]["solution"]))
        soat(s, n)
        assert "hạ bậc" not in s.lower(), n
        if n == "Bài 15.b":
            b = B["Bài 15."]
            for khoa, moi in (("statement", de), ("solution", s)):
                dong = b[khoa].split("[[br]]")
                (i,) = [i for i, d in enumerate(dong) if d.startswith("b) ")]
                assert dong[i + 1].startswith("c) "), khoa
                dong[i] = moi
                b[khoa] = "[[br]]".join(dong)
            in_ra("Bài 15.", b["statement"] + "[[br]]" + b["solution"])
            continue
        if de:
            B[n]["statement"] = de
        B[n]["solution"] = s
        in_ra(n, s)
    B["Bài 10."].update(NB10)

    for n in VD_GHI_CHU:
        moi = don(SUA.get(n, tra[n.rstrip(".")]["statement"]))
        soat(moi, n)
        assert moi.startswith("b) ") and moi.count("[[fill:") >= 4, n
        b = vi_du(seed, n)
        b["text"] = dau_b(b["text"])[0] + moi
        in_ra(n, b["text"])

    # chuyển ba bài bậc ba sang cuối phần mở rộng
    chuyen = [B[n] for n in BAC_BA]
    for s in seed["stages"]:
        s["blocks"] = [b for b in s["blocks"] if b.get("label") not in BAC_BA or b.get("type") != "problem"]
    for b in chuyen:
        b["tier"] = "extend"
    cuoi = seed["stages"][-1]
    assert cuoi["kind"] == "reflection"
    cuoi["blocks"].extend(chuyen)

    # khung lí thuyết "Nghiệm của phương trình" chỉ phục vụ hạ bậc
    (kn,) = [s for s in seed["stages"] if s["kind"] == "concept"]
    assert kn["blocks"][0]["title"] == "1. Nghiệm của phương trình bậc hai"
    del kn["blocks"][0]
    for k, b in enumerate(kn["blocks"], 1):
        b["title"] = f"{k}." + b["title"].split(".", 1)[1]

    def thay(o, khoa, cu, moi):
        assert o[khoa].count(cu) == 1, (cu, o[khoa])
        o[khoa] = o[khoa].replace(cu, moi)

    lt1 = next(s for s in seed["stages"] if s["kind"] == "practice1")
    lt2 = next(s for s in seed["stages"] if s["kind"] == "practice2")
    thay(lt1["blocks"][0], "text", "Bài 21 —", "Bài 20 —")
    thay(lt1["blocks"][0], "text", "Mạch 3--5: hạ bậc, giá trị tuyệt đối.", "Mạch 3--5: thay ngược tổng, tích; giá trị tuyệt đối.")
    thay(lt2, "title", "Hạ bậc,", "Thay ngược,")
    for cu, moi in [("Nhận biết hạ bậc", "Nhận biết thay ngược"),
                    ("Mạch 3. Hạ bậc nhờ nghiệm của phương trình", "Mạch 3. Thay ngược tổng, tích vào biểu thức"),
                    ("bằng cách hạ bậc", "bằng cách thay ngược")]:
        (b,) = [b for b in lt2["blocks"] if cu in b.get("text", "")]
        thay(b, "text", cu, moi)
    mm = cuoi["blocks"][0]
    assert mm["type"] == "mindmap" and mm["branches"][1]["label"] == "$x_1$ là nghiệm"
    mm["branches"][1] = {"label": "Thay ngược", "children": [
        {"label": r"$x_1+x_2=3$ thì $3x_2=(x_1+[[blank:1.0cm]])x_2$"},
        {"label": r"$x_1x_2=1$ thì $\dfrac{1}{x_1}=[[blank:1.0cm]]$"}]}

    ghi_chu = {
        "concept": "Trình bày ngắn gọn 3 khung lí thuyết: định lí Viète, hai nghiệm trái dấu, bỏ dấu giá trị tuyệt đối.",
        "practice2": "Bài 9--15 hỏi nhanh cả lớp. Cách chính của Mạch 3 và Mạch 5 là thay ngược: tìm trong biểu thức số hoặc biểu thức chứa $m$ bằng $x_1+x_2$ hoặc $x_1x_2$. Bài 16--18 chỉ còn ý điều kiện và yêu cầu chính, Bài 19--20 để đề nguyên cho học sinh tự giải như đi thi.",
        "reflection": "Sơ đồ tư duy 5 phút cuối buổi; Bài tập về nhà in thành phiếu riêng (Bài 21--35). Bài 36--43 là bài làm thêm, không tính vào quỹ giờ chính khóa. Bài 41--43 (bậc ba) giải được bằng cách hạ bậc hoặc hằng đẳng thức, chỉ giao cho học sinh khá.",
    }
    for s in seed["stages"]:
        if s["kind"] in ghi_chu:
            s["teacher_note"] = ghi_chu[s["kind"]]
    i = 0
    for s in seed["stages"]:
        for b in s["blocks"]:
            if b.get("type") == "problem":
                i += 1
                b["label"] = f"Bài {i}."
    assert i == 43

    tm = json.loads((REPO / TM).read_text())
    p = tm["phieu"][2]
    R = {r["stt"]: r for r in p["rows"]}
    for stt, cu in [(3, "đề hạ bậc"), (5, "bằng hạ bậc"), (11, "Hạ bậc:"), (13, "bằng hạ bậc"), (18, "Ví dụ mẫu hạ bậc")]:
        assert cu in R[stt]["dang"], (stt, R[stt]["dang"])
    R[3]["dang"] = r"Câu nhỏ tách từ đề thay ngược: nhận ra số, biểu thức chứa $m$ bằng tổng hoặc tích hai nghiệm; thay vào biểu thức rồi thu gọn \textit{(C6-13)}"
    R[5]["dang"] = r"Câu nhỏ tách từ đề tìm $m$ bằng thay ngược: viết tổng, tích theo $m$; thay $x_1x_2$ cho biểu thức chứa $m$; điều kiện có nghiệm \textit{(C6-16)}"
    R[11]["dang"] = r"Thay ngược tổng, tích: tính biểu thức không đối xứng bậc hai (bài bậc ba chuyển sang bài làm thêm) \textit{(C6-13)}"
    R[13]["dang"] = r"Tìm $m$ theo hệ thức không đối xứng bằng thay ngược \textit{(C6-16)}"
    R[18]["dang"] = r"Ví dụ mẫu thay ngược $A=x_1^2+3x_2$ (thay $3=x_1+x_2$); dùng $x_1x_2=1$ để đưa về biểu thức đối xứng (đề chính thức Hà Nội 2026) — chỉ đề \textit{(C6-13)}"
    thay(R[16], "dang", "tính tổng lập phương, bình phương hiệu", "tính bình phương hiệu (bài tổng lập phương chuyển sang bài làm thêm)")
    R[4 + 7]["onclass"] -= 1   # TH2: Bài 17 cũ
    R[3]["onclass"] -= 1       # NB3: ý a) Bài 17 cũ
    R[14]["btvn"] -= 1         # TH5: Bài 33 cũ
    R[16]["btvn"] -= 1         # TH7: Bài 29 cũ
    thay(tm["vidu"], 2, r"hạ bậc $x_1^2=3x_1+5$ để tính $x_1^2+3x_2$", r"thay ngược $3=x_1+x_2$ để tính $x_1^2+3x_2$")
    thay(tm["vidu"], 2, r"thay $x_1^2=2mx_1+4m+5$ để tìm $m$", r"thay ngược $2m=x_1+x_2$ để tìm $m$")
    thay(tm["dang_vd"], 1, "hạ bậc, biểu thức không đối xứng", "biểu thức không đối xứng")
    thay(tm["dang_vd"], 1, "Phiếu 3; ôn", "Phiếu 3 (cách chính: thay ngược tổng, tích, chốt 30/11/2026); ôn")
    tm["loisai"][6] = r"Thay ngược sai: nhầm $x_1+x_2$ với $x_1x_2$ hoặc sai dấu (phương trình $x^2-3x-5=0$ có $x_1+x_2=3$, $x_1x_2=-5$)."
    if ghi:
        (REPO / SEED).write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        (REPO / TM).write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n")
        print("ĐÃ GHI", SEED, TM)


# Claude sửa tay sau khi soát (ví dụ: chỉ phần ý b)
H = "[[br]]\\hspace*{1.4em}"
SUA = {
    "Ví dụ 3.": H.join([
        r"b) Theo định lí Viète, ta có $x_1+x_2=3$ và $x_1x_2=[[fill:-5]]$.",
        r"Số $3$ trong $3x_2$ bằng $x_1+x_2$ nên $3x_2=(x_1+x_2)x_2=[[fill:x_1x_2+x_2^2]]$.",
        r"Khi đó $A=x_1^2+x_2^2+x_1x_2=([[fill:x_1+x_2]])^2-[[fill:x_1x_2]]$.",
        r"Vậy $A=[[fill:14]]$."]),
    "Ví dụ 5.": H.join([
        r"b) Theo định lí Viète, ta có $x_1+x_2=[[fill:2m]]$ và $x_1x_2=[[fill:-4m-5]]$.",
        r"Vế trái của hệ thức bằng $x_1^2-2mx_1+2x_1+2x_2-4m$.",
        r"Thay $2m=[[fill:x_1+x_2]]$ vào, vế trái bằng $x_1^2-(x_1+x_2)x_1+2(x_1+x_2)-2(x_1+x_2)=[[fill:-x_1x_2]]$.",
        r"Khi đó $-x_1x_2=5+2x_1x_2$, nên $x_1x_2=[[fill:-\dfrac{5}{3}]]$.",
        r"Ta có $-4m-5=[[fill:-\dfrac{5}{3}]]$, nên $-4m=\dfrac{10}{3}$.",
        r"Vậy $m=[[fill:-\dfrac{5}{6}]]$."]),
}

if __name__ == "__main__":
    kiem()
    viec() if sys.argv[1] == "viec" else lap("--ghi" in sys.argv)
