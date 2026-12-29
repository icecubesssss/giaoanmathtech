#!/usr/bin/env python3
"""29/12/2026 — ch.IX 9C: (1) ghi lại dòng thuyết minh phiếu 2, 3, 4 khớp seed đã sửa (8 NB + 2 TH + 1 VD trên lớp,
2 NB + 1 TH + 1 VD BTVN), (2) thay bài BTVN Bài 9 phiếu 6 (GK2 Ngọc Lâm 2025–2026 T901 trùng đề gốc P3 Bài 9 T902)
bằng GK2 THCS Nhật Tân 2024–2025 Bài IV.2b (MF·ME = MB·MC) + dòng TM phiếu 6.
Số câu, mã, nguồn: Claude ghi tay ở đây. Chữ mô tả + lời giải: Gemini (storage/gemini/xong/tm-p6-2912-ch9-9c.json)."""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = REPO / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
TM, P6 = D / "thuyet-minh.json", D / "phieu-6-on-tap-chung-va-kiem-tra-chuong-ix.json"
G = json.loads((REPO / "storage/gemini/xong/tm-p6-2912-ch9-9c.json").read_text(encoding="utf-8"))
G = G.get("json") or G.get("ket_qua") or G

# Claude soát bản Gemini (29/12): sửa căn cứ sai ở vài ô "Dạng", trả lại số ý ngân hàng ở mien_sgk P3/P4,
# đổi $71'$ → 71′ và ngoặc kép thẳng → ``…'' cho đúng kiểu cả file.
import re
G["rows_p2"][10] = (r"Ví dụ (TH — góc chắn nửa đường tròn $+$ góc chung): đường kính $IK \perp AB$ tại $N$, $M$ trên cung "
                    r"lớn $AB$, chứng minh $IM \cdot IC = IN \cdot IK$ (GK2 Ban Mai 2024--2025, Bài 4b). Bài (TH — góc chắn "
                    r"nửa đường tròn $+$ góc chung): nửa đường tròn đường kính $AB$, $M \in AD$, $MH \perp AB$, chứng minh "
                    r"$AD \cdot AM = AH \cdot AB$ (Thi thử vào 10 lần 2 Quốc Oai 2024--2025, Câu 4a).")
G["rows_p2"][13] = (r"Ví dụ (VD — hai cung bằng nhau suy bình phương): dây $AB \perp$ đường kính $PQ$ tại trung điểm $D$ "
                    r"của $OQ$, chứng minh $QI \cdot QM = QB^2$ (Thi thử vào 10 lần 4 Chương Mỹ 2025--2026, Bài IV.2b). "
                    r"Bài (VD — điểm chính giữa cung suy bình phương): đường thẳng qua $O$ vuông góc $BC$ cắt cung nhỏ "
                    r"$BC$ tại $K$, chứng minh $KB^2 = KD \cdot KA$ (CK2 THCS Trưng Vương 2025--2026, Bài IV.2b).")
G["mien_sgk_p3"] = G["mien_sgk_p3"].replace("100\\% đề GK2, CK2 \\& Vào 10:", "100\\% đề GK2, CK2 \\& Vào 10 (19 ý / 90 ý HK2+V10):", 1)
G["mien_sgk_p4"] = G["mien_sgk_p4"].replace("100\\% đề GK2, CK2 \\& Vào 10:",
                                            "100\\% đề GK2, CK2 \\& Vào 10 (32 ý / 90 ý HK2+V10 — lõi Câu IV.2b đề Sở):", 1)

# trinh_bay_gate: bản Gemini dồn nhiều bước một dòng, "Vậy" dính dòng trên ⇒ Claude tách mỗi bước một dòng.
G["p6_loigiai"] = "[[br]]".join([
    r"Vì bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một đường tròn nên tứ giác $BFEC$ nội tiếp.",
    r"$\Rightarrow \widehat{BFE} + \widehat{BCE} = 180^\circ$ (tổng hai góc đối của tứ giác nội tiếp).",
    r"Mà $\widehat{MFB} + \widehat{BFE} = 180^\circ$ (hai góc kề bù, $F$ nằm giữa $M$ và $E$).",
    r"$\Rightarrow \widehat{MFB} = \widehat{BCE}$, hay $\widehat{MFB} = \widehat{MCE}$ (vì $B$ nằm giữa $M$ và $C$).",
    r"Xét $\triangle MFB$ và $\triangle MCE$ có:",
    r"$\widehat{FMB}$ là góc chung",
    r"$\widehat{MFB} = \widehat{MCE}$ (chứng minh trên)",
    r"$\Rightarrow \triangle MFB \backsim \triangle MCE$ (g.g).",
    r"$\Rightarrow \dfrac{MF}{MC} = \dfrac{MB}{ME}$ (tỉ số đồng dạng) $\Rightarrow MF \cdot ME = MB \cdot MC$.\rule[-1.2ex]{0pt}{3.7ex}",
    r"Vậy $MF \cdot ME = MB \cdot MC$.",
])


def _chuan(x):
    if isinstance(x, list):
        return [_chuan(v) for v in x]
    if not isinstance(x, str):
        return x
    x = re.sub(r"\$\\le (\d+)'\$", r"$\\le$ \1′", x)
    x = re.sub(r"\$(\d+)'\$", r"\1′", x)
    x = re.sub(r"\$\\approx (\d+)′?'?\$", r"$\\approx$ \1′", x)
    x = re.sub(r'"([^"]+)"', r"``\1''", x)
    return x


G = {k: _chuan(v) for k, v in G.items()}
for k, v in G.items():
    for x in (v if isinstance(v, list) else [v]):
        if k != "p6_loigiai" and isinstance(x, str):
            assert "'" not in re.sub(r"''", "", x), (k, x)

# (band, onclass, btvn) theo thứ tự NB1..NB10, TH1..TH3, VD1, VD2 — giống hệt seed P2, P3, P4.
KHUON = [("NB", 1, 0)] * 8 + [("NB", 0, 1)] * 2 + [("TH", 1, 0), ("TH", 1, 0), ("TH", 0, 1), ("VD", 1, 0), ("VD", 0, 1)]
VIDU = {2: [1, 1, 0, 1, 0], 3: [1, 0, 0, 1, 0], 4: [1, 0, 0, 1, 0]}          # TH1, TH2, TH3, VD1, VD2
NGUON = {
    2: [["gk2-ban-mai-2024-4", "v10-quoc-oai-l2-2024-C4"], ["gk2-trung-vuong-2024-IV2", "v10-chuong-my-l5-2025-IV2"],
        ["gk2-duc-giang-2025-IV"], ["v10-chuong-my-l4-2025-IV2", "ck2-trung-vuong-2025-IV2"], ["ck2-hai-ba-trung-2024-IV2"]],
    3: [["gk2-ba-dinh-2024-IV2", "gk2-ngoc-lam-2025-T902-IV2"], ["v10-quoc-oai-l1-2024-C4"], ["ck2-thang-long-2025-IV2"],
        ["gk2-chuong-duong-2024-IV2", "v10-my-dinh-2-2026-IV2"], ["v10-cum-thcs-cong-lap-2026-IV2"]],
    4: [["ck2-gia-lam-2024-IV2", "v10-tho-loc-l3-2026-IV2"], ["gk2-mai-dich-2025-4-2"], ["gk2-nguyen-du-2024-4"],
        ["ck2-thai-thinh-2025-IV2", "gk2-phuc-dong-2024-IV2-901"], ["gk2-nam-tu-liem-2025-IV2"]],
}
TIEN_TO = {2: "p2t1", 3: "p3t2", 4: "p4t3"}


def dong(n: int) -> list[dict]:
    chu = G[f"rows_p{n}"]
    assert len(chu) == 15
    out = []
    for i, ((band, onc, bt), dang) in enumerate(zip(KHUON, chu)):
        r = {"dang": dang.strip(), "band": band, "loai": {"NB": "NB lẻ LT", "TH": "TH lẻ LT", "VD": "VD lẻ"}[band],
             "decompose": "none", "vidu": 0, "onclass": onc, "btvn": bt, "lythuyet": 2 if i == 0 else 0}
        if band == "NB":
            r["source_refs"] = [f"tu-soan-{TIEN_TO[n]}-nb{i + 1}" if onc else f"tu-soan-{TIEN_TO[n]}-btvn{i - 7}"]
            r["gian_giao"] = ""
        else:
            k = i - 10
            r["vidu"] = VIDU[n][k]
            r["source_refs"] = NGUON[n][k]
            r["gian_giao"] = "dien-khuyet" if r["vidu"] else ""
            r["ve_hinh"] = {"onclass": 1} if onc else {"btvn": 1}
        r["stt"] = i + 1
        out.append(r)
    return out


tm = json.loads(TM.read_text(encoding="utf-8"))
for n in (2, 3, 4):
    p = tm["phieu"][n - 1]
    assert p["code"] == str(n)
    p["rows"] = dong(n)
    p["mien_sgk"] = G[f"mien_sgk_p{n}"].strip()
    p["dich"] = G[f"dich_p{n}"].strip()
    for khoa in ("dang_vd", "loisai", "kienthuc_nb"):
        ds = tm[khoa]
        vt = [i for i, s in enumerate(ds) if s.startswith(f"\\textbf{{Phiếu {n}")]
        assert len(vt) == 1, (khoa, n)
        ds[vt[0]] = G[f"{khoa}_p{n}"].strip()
vt = [i for i, s in enumerate(tm["lythuyet"]) if s.startswith("\\textbf{Trục P2--P4")]
assert len(vt) == 1
tm["lythuyet"][vt[0]] = G["lythuyet_truc"].strip()
vt = [i for i, s in enumerate(tm["thoiluong"]) if s.startswith("Cắt gọn NB")]
assert len(vt) == 1
# Bản Gemini (G["thoiluong_tong"]) là một đoạn 382 ký tự — cổng bảng đầu chặn > 220 ký tự liền ⇒ Claude tách 4 mục.
tm["thoiluong"][vt[0]:vt[0] + 1] = [
    "Cụm P2--P4: mỗi buổi 8 NB $+$ 2 TH $+$ 1 VD trên lớp $=$ 71′ (Thầy chốt ``$\\le$ 71′ thì nâng quỹ'').",
    "Tỉ lệ NB 28\\% (thấp hơn mốc 40\\%) vì phiếu hình VD cần giữ đủ 2 TH $+$ 1 VD HS tự vẽ hình trong 71′; "
    "thêm NB thì phải bớt bài tự luận ra hệ thức tích.",
    "BTVN mỗi buổi 2 NB $+$ 1 TH $+$ 1 VD ($\\approx$ 37′) vì quỹ 40′; cả 3 phiếu có 9 bài tự luận thi thật trên lớp "
    "$+$ 6 bài tự luận BTVN.",
    "Giờ trên lớp theo định mức: ví dụ GV giảng 27′ (P2), 20′ (P3, P4) $+$ luyện tập 71′ — vượt buổi 80′, "
    "cần Thầy chốt nâng quỹ (PDF thuyết minh build bằng \\texttt{--force}).",
]
vt = [i for i, s in enumerate(tm["vidu"]) if s.startswith("\\textbf{Phân bổ:}")]
assert len(vt) == 1
tm["vidu"][vt[0]] = G["vidu_phanbo"].strip()

# Phiếu 6: dòng VD2 BTVN
p6 = tm["phieu"][5]
r = [r for r in p6["rows"] if r["source_refs"] == ["gk2-ngoc-lam-2025-T901-IV2"]]
assert len(r) == 1
r[0]["dang"] = G["p6_dang"].strip()
r[0]["source_refs"] = ["gk2-nhat-tan-2024-IV2"]
TM.write_text(json.dumps(tm, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Phiếu 6 seed: Bài 9
DE = (r"[VD] Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), nội tiếp đường tròn $(O; R)$, các đường cao $AD$, $BE$, "
      r"$CF$. Đường thẳng $EF$ cắt đường thẳng $BC$ tại điểm $M$. Biết bốn điểm $B$, $F$, $E$, $C$ cùng thuộc một "
      r"đường tròn. Chứng minh $MF \cdot ME = MB \cdot MC$. "
      r"[[nguon:Đề giữa kì II THCS Nhật Tân 2024--2025, Bài IV.2b]]")
s6 = json.loads(P6.read_text(encoding="utf-8"))
bai = [b for st in s6["stages"] for b in st["blocks"] if b.get("type") == "problem" and b.get("label") == "Bài 9."]
assert len(bai) == 1 and "Ngọc Lâm 2025--2026 (mã đề T901)" in bai[0]["statement"]
bai[0]["statement"] = DE
bai[0]["solution"] = G["p6_loigiai"].strip()
P6.write_text(json.dumps(s6, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Đã ghi TM (P2–P4, P6) và Bài 9 phiếu 6")
