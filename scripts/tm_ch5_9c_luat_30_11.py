#!/usr/bin/env python3
"""Thuyết minh chương V Hình 9C (Đường tròn) theo luật 30/11 — Thầy duyệt khung 5 phiếu 16/12/2026.

Khung: scripts/khung_ch5_9c_luat_30_11.py (PHIEU) — script này đọc thẳng PHIEU, không gõ lại.
Mỗi bài một dòng, đúng thứ tự khung; ví dụ đi chung dòng với bài đứng sau nó. Bài HS tự vẽ hình khai
`ve_hinh` (+5′). Số liệu đề thi lấy từ tab "Dạng" và "Ý" chương V (sheet 9053, 9052).
Bản cũ sao lưu: storage/thung-rac/2026-12-16-chuong-05-9c/.

  .venv/bin/python scripts/tm_ch5_9c_luat_30_11.py [-v] [--ghi]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from khung_ch5_9c_luat_30_11 import GOC, PHIEU, ROOT  # noqa: E402

OUT = ROOT / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-05-duong-tron-ban-2/thuyet-minh.json"
ROWS = {r["ma"]: r for r in json.loads((GOC / "chuong-05.json").read_text())["rows"]}
LOAI = {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}
KHUON = {1: "khong_vd", 2: "khong_vd", 3: "chung_minh", 4: "chung_minh"}
# bài có mục lý thuyết đi kèm (phiếu, số bài)
LT = {(1, 1), (1, 3), (2, 1), (2, 3), (3, 3), (4, 1)}

_KY = {"√": r"$\surd$", "→": r"$\to$", "⇒": r"$\Rightarrow$", "≠": r"$\ne$", "≤": r"$\le$", "≥": r"$\ge$",
       "≈": r"$\approx$", "·": r"$\cdot$", "±": r"$\pm$", "∈": r"$\in$", "π": r"$\pi$", "△": r"$\triangle$",
       "Δ": r"$\triangle$", "∠": r"$\angle$", "⊥": r"$\perp$", "∥": r"$\parallel$", "∽": r"$\backsim$",
       "×": r"$\times$", "²": "$^2$", "³": "$^3$", "°": r"$^\circ$", "½": r"$\frac12$", "−": "$-$", "′": "$'$"}


def tex(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("{", r"\{"), ("}", r"\}"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("_", r"\_"),
                 ("^", r"\^{}"), ("$", r"\$"), ("~", r"\~{}")):
        s = s.replace(a, b)
    s = re.sub(r"\bO\s+\)", "O)", s)
    for a, b in _KY.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def de_goc(ma: str) -> str:
    """Giả thiết chung + đúng ý được dùng; câu không chỉ ý thì lấy cả đề."""
    g, _, y = ma.partition("/")
    de = ROWS[g]["de"].strip()
    if y:
        dong = de.split("\n")
        la_y = lambda d: re.match(r"\s*([a-f])\)\s" if y.isalpha() else r"\s*([1-9])\)\s", d)
        dau = []
        for d in dong:
            if la_y(d):
                break
            dau.append(d)
        dung = [d for d in dong if la_y(d) and la_y(d).group(1) == y]
        assert dung, f"{ma}: không tách được ý"
        de = " ".join(dau + dung)
    if y.isalpha():
        de = re.sub(r"^[1-9][.)]\s+", "", de)   # số thứ tự câu trong đề gốc
    de = re.sub(r"Trả lời:.*$", "", de, flags=re.S).strip()
    return de if len(de) <= 520 else de[:520].rsplit(" ", 1)[0] + " …"


def nguon(ma: str) -> str:
    g, _, y = ma.partition("/")
    n = re.sub(r"\s*\((tr\.\s*PDF|tr\.in|seeds)[^)]*\)", "", ROWS[g]["nguon"])
    n = n.replace(" – Tự luận và trắc nghiệm 4 phần mới", "").replace(" – Tự luận và trắc nghiệm 4 phần", "")
    n = n if len(n) <= 120 else n[:120].rsplit(" ", 1)[0] + " …"
    return tex(n) + (f", ý {y}" if y else "")


def mo_ta(ma: str, hoi: str) -> str:
    if ma.startswith("ngoai:"):
        return f"{tex(hoi)} \\textit{{(nguyên văn {tex(ma[6:])})}}"
    return f"{tex(hoi)}. \\textbf{{Đề:}} {tex(de_goc(ma))} \\textit{{({nguon(ma)})}}"


def refs(ma: str) -> list[str]:
    if ma.startswith("ngoai:"):
        return []
    g, _, y = ma.partition("/")
    return [f"{g}.{y}" if y.isalpha() else g]   # cổng chỉ hiểu hậu tố chữ (.a, .b); ý 1), 2) đã ghi trong `dang`


def dung_phieu(p: dict) -> list[dict]:
    rows, cho, stt = [], [], 0
    for doan in ("lop", "btvn"):
        seg = "onclass" if doan == "lop" else "btvn"
        for loai, ma, muc, ve, hoi in p[doan]:
            if loai == "vd":
                cho.append((ma, muc, hoi))
                continue
            stt += 1
            r = {"dang": f"\\textbf{{Bài {stt}{' (BTVN)' if doan == 'btvn' else ''}.}} " + mo_ta(ma, hoi),
                 "band": muc, "loai": LOAI[muc], "decompose": "none", "vidu": 0, "onclass": 0, "btvn": 0,
                 "lythuyet": int((p["so"], stt) in LT), "source_refs": refs(ma), "gian_giao": ""}
            r[seg] = 1
            if ve:
                r["ve_hinh"] = {seg: 1}
            if cho:
                assert all(m == muc for _, m, _ in cho), f"P{p['so']} Bài {stt}: ví dụ khác mức"
                vds = "; ".join(f"{tex(h)} \\textit{{({nguon(m)})}}" for m, _, h in cho)
                r["dang"] = f"\\textit{{Ví dụ mẫu trước bài:}} {vds}. \\newline " + r["dang"]
                r["vidu"] = len(cho)
                r["gian_giao"] = "dien-khuyet"
                r["source_refs"] = [x for m, _, _ in cho for x in refs(m)] + r["source_refs"]
                cho = []
            rows.append(r)
    assert not cho, f"P{p['so']}: ví dụ cuối không có bài đi sau"
    return rows


TEN = {
    1: "Phiếu 1 — Đường tròn. Độ dài cung tròn, diện tích hình quạt tròn và hình vành khuyên (Bài 13, 14, 15)",
    2: "Phiếu 2 — Bốn điểm cùng thuộc một đường tròn. Tiếp tuyến: góc vuông (Bài 13, 16)",
    3: "Phiếu 3 — Tiếp tuyến: chứng minh vuông góc, song song, chứng minh tiếp tuyến (Bài 16)",
    4: "Phiếu 4 — Chứng minh đẳng thức tích và hai góc bằng nhau bằng tam giác đồng dạng (Bài 16, luyện tập)",
    5: "Phiếu 5 — Ôn tập chương V ($45$ phút) $+$ kiểm tra chương V ($45$ phút)",
}

THOILUONG = [
    "Mỗi phiếu một buổi $90$ phút: ví dụ GV làm mẫu $25$ phút $+$ HS luyện trên lớp $55$ phút $+$ nghỉ $10$ phút; BTVN khoảng $40$ phút. "
    "Bài HS tự vẽ hình được cộng $5$ phút.",
    "Buổi 1: độ dài cung, hình quạt, hình vành khuyên --- chỉ NB, TH (1 ca). Vị trí của điểm, dây, số đo cung chỉ nhắc ở lý thuyết.",
    "Buổi 2: bốn điểm cùng thuộc một đường tròn; góc vuông khi có tiếp tuyến, đường kính --- chỉ NB và TH (1 ca).",
    "\\quad Không luyện tính độ dài, số đo góc với tiếp tuyến: chỉ $4/48$ đề cuối kì I hỏi và các bài VD sau không cần.",
    "Buổi 3: ý b Câu IV.2 --- vuông góc, song song (TH), đích VD là chứng minh tiếp tuyến (1 ca).",
    "Buổi 4: ý b Câu IV.2 --- đẳng thức tích (TH), đích VD là tích qua hai cặp tam giác và suy ra hai góc bằng nhau (1 ca).",
    "Buổi 5: ôn tập $45$ phút $+$ \\textbf{kiểm tra chương V $45$ phút} (1 ca).",
    "\\textbf{Tổng 5 ca $=$ 450 phút $=$ 10 tiết} (SGK chương V: 15 tiết).",
    "\\textbf{BTVN chỉ luyện lại kiến thức và cách làm đã dạy trên lớp.}",
    "Không dạy ở 9C (Thầy chọn 16/12/2026): vị trí tương đối của hai đường tròn, tiếp tuyến chung, dây chung; thẳng hàng, đồng quy, "
    "điểm cố định, cực trị. Diện tích hình ghép mức VD chỉ có ở $4$ đề cuối kì I nên cũng bỏ.",
]

KIEN_THUC_NEN = [
    "\\textbf{Trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền} (Lớp 8) $\\Rightarrow$ đỉnh góc vuông nằm trên đường tròn đường kính cạnh huyền. "
    "Chiều ngược: tam giác có trung tuyến bằng nửa cạnh tương ứng thì vuông --- dùng khi đề cho đường kính.",
    "\\textbf{Đường trung trực} (Lớp 7): hai điểm phân biệt cùng cách đều $B$ và $C$ thì đường thẳng qua hai điểm đó là đường trung trực của $BC$.",
    "\\textbf{Hai đường thẳng phân biệt cùng vuông góc với đường thẳng thứ ba thì song song} (Lớp 7).",
    "\\textbf{Hai góc cùng phụ với một góc thứ ba thì bằng nhau} (Lớp 7).",
    "\\textbf{Hai tam giác bằng nhau} (Lớp 7: c.c.c, c.g.c) --- chuyển góc $90^\\circ$ từ tiếp tuyến đã có sang tiếp tuyến cần chứng minh.",
    "\\textbf{Tam giác đồng dạng} (Lớp 8): g.g để ra đẳng thức tích; c.g.c để từ đẳng thức tích ra hai góc bằng nhau.",
    "\\textbf{Đường trung bình của tam giác} (Lớp 8) --- chứng minh song song khi có tâm $O$ là trung điểm đường kính.",
]

LYTHUYET = [
    "\\textbf{Đề thi hỏi gì ở chương này.} Trong $48$ đề cuối kì I đã mở: bốn điểm cùng thuộc một đường tròn có ở $94\\%$ số đề (ý a Câu IV.2). "
    "Ở ý b: đẳng thức tích $33/48$ đề, vuông góc hoặc song song $29/48$, chứng minh tiếp tuyến $10/48$, hai góc bằng nhau $5/48$. "
    "Cung, hình quạt, vành khuyên (Câu IV.1): $27\\%$ đề cuối kì I, $49\\%$ đề giữa kì II.",
    "\\textbf{Thứ tự dạy:} $22$ trong $29$ đề có vuông góc, song song hỏi luôn đẳng thức tích trong cùng ý b, nên Phiếu 3 đứng trước Phiếu 4: "
    "HS chứng minh được $OA \\perp BC$ tại $H$ rồi mới dùng góc vuông đó để xét hai tam giác đồng dạng.",
    "\\textbf{Cung và hình quạt:} $C = 2\\pi R$, $S = \\pi R^2$, $l = \\dfrac{n}{180}\\pi R$, $S_q = \\dfrac{n}{360}\\pi R^2$, "
    "$S_{vk} = \\pi(R^2 - r^2)$. Xác định $R$, $n$ rồi mới thay số; chỉ làm tròn ở bước cuối.",
    "\\textbf{Bốn điểm cùng thuộc một đường tròn:} $\\triangle ABC$ vuông tại $A$ $\\Rightarrow$ $A$, $B$, $C$ cùng thuộc đường tròn đường kính $BC$. "
    "Hai tam giác vuông chung cạnh huyền $\\Rightarrow$ bốn điểm cùng thuộc đường tròn đường kính là cạnh huyền đó.",
    "\\textbf{Tiếp tuyến:} tiếp tuyến vuông góc với bán kính tại tiếp điểm. Hai tiếp tuyến cắt nhau tại $A$ thì $AB = AC$, $AO$ là tia phân giác của "
    "$\\widehat{BAC}$, $OA$ là tia phân giác của $\\widehat{BOC}$.",
    "\\textbf{Góc vuông khi có đường kính:} $C$ thuộc đường tròn đường kính $AB$ thì $CO$ là trung tuyến của $\\triangle ABC$ và "
    "$CO = \\dfrac12 AB$ $\\Rightarrow$ $\\triangle ABC$ vuông tại $C$. Lần nào dùng cũng viết lại lí do này; "
    "không viết ``góc nội tiếp chắn nửa đường tròn'' (chương IX).",
    "\\textbf{Hai góc ở tâm bằng nhau:} tam giác $OAC$ cân tại $O$ ($OA = OC$), đường cao hoặc trung tuyến kẻ từ $O$ cũng là tia phân giác của "
    "$\\widehat{AOC}$ --- bước mở đầu của nhiều bài chứng minh tiếp tuyến.",
    "\\textbf{Vuông góc, song song:} $AB = AC$ và $OB = OC$ $\\Rightarrow$ $OA$ là đường trung trực của $BC$ $\\Rightarrow$ $OA \\perp BC$. "
    "Muốn chứng minh song song thì dùng đường trung bình của tam giác, hoặc hai đường cùng vuông góc với đường thứ ba.",
    "\\textbf{Chứng minh $DB$ là tiếp tuyến khi đã có tiếp tuyến $DA$:} $OD$ là trung trực của $AB$ (hoặc $\\widehat{AOD} = \\widehat{BOD}$) "
    "$\\Rightarrow$ $\\triangle OAD = \\triangle OBD$ $\\Rightarrow$ $\\widehat{OBD} = \\widehat{OAD} = 90^\\circ$, mà $B \\in (O)$ $\\Rightarrow$ kết luận.",
    "\\textbf{Đẳng thức tích:} (1) từ tích chọn hai tam giác; (2) \\textbf{chỉ ra hai cặp góc bằng nhau}, thường là một cặp góc vuông và một góc chung; "
    "(3) viết tỉ số cạnh rồi nhân chéo. Hai tích không cùng một cặp tam giác thì chứng minh cùng bằng một tích hoặc bình phương thứ ba.",
    "\\textbf{Hai góc bằng nhau:} cách 1, từ $AM \\cdot AB = AN \\cdot AC$ viết $\\dfrac{AM}{AC} = \\dfrac{AN}{AB}$, thêm góc $A$ chung "
    "$\\Rightarrow$ đồng dạng c.g.c $\\Rightarrow$ hai góc tương ứng bằng nhau. Cách 2, chỉ ra hai góc cùng phụ với một góc thứ ba.",
    "Góc nội tiếp và tứ giác nội tiếp học ở chương IX, \\textbf{không dùng trong lời giải chương này}.",
]

VIDU = [
    "Phiếu 1: hình quạt $150^\\circ$ (NB); bồn cây có phần quạt trồng hoa --- hàng rào gồm cung và hai bán kính; long đen cho hai đường kính; "
    "khăn trải bàn --- tự tìm bán kính ngoài.",
    "Phiếu 2: bốn điểm từ hai đường cao; bốn điểm từ hai tiếp tuyến; đường kính $AB$, $I$ là trung điểm dây $AC$ --- chứng minh $\\widehat{ACB} = 90^\\circ$ và $OM$ là tia phân giác của $\\widehat{COA}$ (hai bước đầu của bài chứng minh tiếp tuyến ở Phiếu 3).",
    "Phiếu 3: $SO \\perp AB$ và $AD \\parallel SO$; hai ví dụ chứng minh tiếp tuyến --- một bài cho trung điểm của dây, một bài cho đường thẳng song song.",
    "Phiếu 4: $OA^2 = OH \\cdot OM$ (một cặp tam giác); $MH \\cdot MO = MC \\cdot MD$ (cùng bằng $MA^2$); "
    "$AE \\cdot AB = AD \\cdot AC$ rồi suy ra $\\widehat{ADE} = \\widehat{ABC}$.",
    "Phiếu 5: một ví dụ chứng minh tiếp tuyến trên hình nửa đường tròn.",
]

DANG_VD = [
    "Phiếu 1 và Phiếu 2 không có bài VD: đề thi hỏi hai phần này chủ yếu ở mức NB, TH.",
    "Phiếu 3 --- \\textbf{chứng minh tiếp tuyến}: $25\\%$ đề cuối kì I, $13\\%$ đề vào 10.",
    "Phiếu 4 --- \\textbf{đẳng thức tích}: $77\\%$ đề cuối kì I, $38\\%$ đề cuối kì II, $31\\%$ đề giữa kì II, $29\\%$ đề vào 10. "
    "Bài VD là tích phải qua hai cặp tam giác, hoặc tích kèm hai góc bằng nhau.",
    "Chứng minh góc: trong $30$ ý VD của đề thi có $16$ ý hỏi liền với đẳng thức tích, nên dạy chung ở Phiếu 4; BTVN Phiếu 5 luyện lại một bài cùng kiểu.",
]

LOISAI = [
    "Đề cho đường kính nhưng thay thẳng vào chỗ bán kính; tính vành khuyên bằng $\\pi(R - r)^2$.",
    "Tính hàng rào quanh hình quạt mà quên hai bán kính; làm tròn ở bước trung gian; thiếu đơn vị.",
    "Kết luận bốn điểm cùng thuộc một đường tròn mà không nói đường tròn đường kính nào.",
    "Viết $AB \\perp OB$ mà không nêu lí do: $AB$ là tiếp tuyến tại $B$.",
    "Dùng ngay $OA \\perp BC$ mà không chứng minh $OA$ là đường trung trực của $BC$.",
    "Chứng minh tiếp tuyến: có góc $90^\\circ$ rồi nhưng quên nêu điểm đó thuộc đường tròn.",
    "Dùng ngay $OH \\cdot OA = R^2$ mà không chứng minh hai tam giác đồng dạng; viết sai thứ tự đỉnh tương ứng.",
    "Nói tam giác có một cạnh là đường kính thì vuông mà không giải thích bằng trung tuyến bằng nửa cạnh.",
    "Dùng góc nội tiếp, tứ giác nội tiếp khi chưa học.",
]

KIENTHUC_NB = [
    "$OM = R$ thì $M$ thuộc đường tròn $(O; R)$. Đường kính bằng hai lần bán kính.",
    "Số đo cung nhỏ bằng số đo góc ở tâm chắn cung, là số $n$ trong công thức.",
    "Công thức độ dài cung, diện tích hình quạt tròn, diện tích hình vành khuyên.",
    "Tam giác vuông thì đỉnh góc vuông thuộc đường tròn đường kính cạnh huyền.",
    "Tiếp tuyến vuông góc với bán kính tại tiếp điểm; dấu hiệu nhận biết tiếp tuyến; tính chất hai tiếp tuyến cắt nhau.",
    "Đường trung trực; hai đường thẳng cùng vuông góc với đường thứ ba; hai góc cùng phụ với một góc.",
    "Hai tam giác vuông có một góc nhọn bằng nhau thì đồng dạng (g.g); hai cạnh tỉ lệ và góc xen giữa bằng nhau thì đồng dạng (c.g.c); từ $\\dfrac{a}{b} = \\dfrac{c}{d}$ suy ra $ad = bc$.",
]


def dung() -> dict:
    cu = json.loads(OUT.read_text(encoding="utf-8"))
    phieu = []
    for p in PHIEU:
        ph = {"code": str(p["so"]), "title": TEN[p["so"]], "so_ca": 1, "rows": dung_phieu(p)}
        if p["so"] in KHUON:
            ph["khuon"] = KHUON[p["so"]]
        if p["so"] == 5:
            ph["kiem_tra_phut"] = 45
        phieu.append(ph)
    return {"slug": cu["slug"], "title": "Chương V. Đường tròn (Bài 13 – Bài 16 SGK) — 5 phiếu, bản luật 30/11",
            "grade": "lop-9", "subject": "hinh-hoc", "tier": "C", "tuan": cu["tuan"], "chuong": "chuong-05",
            "luat_16_11": True, "luat_30_11": True, "thoiluong": THOILUONG, "kien_thuc_nen": KIEN_THUC_NEN,
            "lythuyet": LYTHUYET, "vidu": VIDU, "dang_vd": DANG_VD, "loisai": LOISAI,
            "kienthuc_nb": KIENTHUC_NB, "phieu": phieu}


if __name__ == "__main__":
    spec = dung()
    for p in spec["phieu"]:
        t = {k: sum(r[k] for r in p["rows"]) for k in ("vidu", "onclass", "btvn")}
        print(p["code"], len(p["rows"]), "dòng", t)
        if "-v" in sys.argv:
            for r in p["rows"]:
                print("  ", r["band"], r["dang"][:400])
    if "--ghi" in sys.argv:
        OUT.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", OUT.relative_to(ROOT))
