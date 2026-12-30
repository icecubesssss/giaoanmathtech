#!/usr/bin/env python3
"""Thầy 29/12/2026: thay một số câu NB để HS luyện bước B1–B2 của phương pháp hệ thức tích:
nhìn tích hai cạnh ⇒ chọn được tam giác chứa hai cạnh đó, rồi ghép với hệ thức tích khác (bắc cầu).

Đồng thời gỡ NB dùng "hai cung bằng nhau / điểm chính giữa cung" (Thầy bỏ ý này).
- P2 Bài 2, Bài 3 (trên lớp), Bài 11 (BTVN) — bỏ hình, dồn số Hình 4→2, 5→3, 6→4.
- P3 Bài 3 — chiều xuôi (cho đồng dạng ⇒ hệ thức) đổi sang chiều ngược (hệ thức ⇒ tam giác còn lại).
Bẫy: a·b = c·d có HAI cách ghép tam giác đều đúng ⇒ câu cho sẵn MỘT tam giác, hỏi tam giác còn lại.
Sao lưu: storage/thung-rac/2026-12-29-ch9-tich/*.truoc-doi-nb-tich.json (chạy lại đọc từ đó).
"""
import json
import re
import shutil
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
SEED = GOC / "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep"
LUU = GOC / "storage/thung-rac/2026-12-29-ch9-tich"
P2 = "phieu-2-goc-noi-tiep-dong-dang-he-thuc-tich.json"
P3 = "phieu-3-duong-kinh-phu-goc-noi-tiep-he-thuc-tich.json"
TM = "thuyet-minh.json"

MOI_P2 = {
    "Bài 2.": dict(
        statement="[NB] Để chứng minh $KA \\cdot KB = KC \\cdot KD$ bằng tam giác đồng dạng, ta xét $\\triangle KAD$ "
                  "(chứa hai cạnh $KA$, $KD$). Tam giác còn lại cần xét là tam giác nào?",
        options=["$\\triangle KAB$", "$\\triangle KCD$", "$\\triangle KCB$", "$\\triangle KBD$"],
        answer="C",
        solution="$KA \\cdot KB = KC \\cdot KD \\Rightarrow \\dfrac{KA}{KC} = \\dfrac{KD}{KB}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                 "Hai đoạn ở tử $KA$, $KD$ thuộc $\\triangle KAD$; hai đoạn ở mẫu $KC$, $KB$ thuộc $\\triangle KCB$.[[br]]Vậy chọn C.",
        tm="[TỰ SOẠN] Từ hệ thức tích $KA \\cdot KB = KC \\cdot KD$ và một tam giác đã chọn ($\\triangle KAD$), "
           "xác định tam giác còn lại chứa hai cạnh kia ($\\triangle KCB$)."),
    "Bài 3.": dict(
        statement="[NB] Để chứng minh $SM^2 = SA \\cdot SB$ bằng tam giác đồng dạng, ta xét $\\triangle SAM$ "
                  "(chứa hai cạnh $SA$, $SM$). Tam giác còn lại phải chứa hai cạnh nào?",
        options=["$SA$ và $SB$", "$SM$ và $SB$", "$SM$ và $AB$", "$SA$ và $MB$"],
        answer="B",
        solution="$SM^2 = SA \\cdot SB \\Rightarrow \\dfrac{SM}{SA} = \\dfrac{SB}{SM}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                 "Hai đoạn ở mẫu $SA$, $SM$ thuộc $\\triangle SAM$; hai đoạn ở tử $SM$, $SB$ thuộc tam giác còn lại "
                 "($\\triangle SMB$).[[br]]Vậy chọn B.",
        tm="[TỰ SOẠN] Hệ thức bình phương $SM^2 = SA \\cdot SB$: biết một tam giác ($\\triangle SAM$), xác định hai cạnh "
           "của tam giác còn lại ($SM$, $SB$)."),
    "Bài 11.": dict(
        statement="[NB] Biết $MA^2 = MB \\cdot MC$ và $MB \\cdot MC = MD \\cdot ME$. Khẳng định nào sau đây \\textbf{đúng}?",
        options=["$MA = MD$", "$MA^2 = MD \\cdot ME$", "$MA \\cdot MB = MD \\cdot MC$", "$MA^2 = MB \\cdot ME$"],
        answer="B",
        solution="Hai tích $MA^2$ và $MD \\cdot ME$ cùng bằng tích trung gian $MB \\cdot MC$ nên $MA^2 = MD \\cdot ME$.[[br]]Vậy chọn B.",
        tm="BTVN [TỰ SOẠN]: Bắc cầu hai hệ thức tích qua tích trung gian $MB \\cdot MC$ để suy ra $MA^2 = MD \\cdot ME$."),
}

MOI_P3 = {
    "Bài 3.": dict(
        statement="[NB] Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, đường cao $AD$, đường kính $AK$. Để chứng minh "
                  "$AB \\cdot AC = AD \\cdot AK$, ta xét $\\triangle ABD$ (chứa hai cạnh $AB$, $AD$). Tam giác còn lại cần xét là tam giác nào?",
        options=["$\\triangle ABC$", "$\\triangle ADK$", "$\\triangle AKB$", "$\\triangle AKC$"],
        answer="D",
        solution="$AB \\cdot AC = AD \\cdot AK \\Rightarrow \\dfrac{AB}{AK} = \\dfrac{AD}{AC}$.\\rule[-1.2ex]{0pt}{3.7ex}[[br]]"
                 "Hai đoạn ở tử $AB$, $AD$ thuộc $\\triangle ABD$; hai đoạn ở mẫu $AK$, $AC$ thuộc $\\triangle AKC$.[[br]]Vậy chọn D.",
        tm="[TỰ SOẠN] Chiều ngược của mô hình đường kính phụ: từ hệ thức $AB \\cdot AC = AD \\cdot AK$ và $\\triangle ABD$, "
           "xác định tam giác còn lại ($\\triangle AKC$)."),
}

DOI_HINH = {"Hình 4": "Hình 2", "Hình 5": "Hình 3", "Hình 6": "Hình 4"}


def doi_hinh(s):
    return re.sub(r"Hình [456]\b", lambda m: DOI_HINH[m.group(0)], s)


def ap(ten, moi, dong_hinh):
    luu = LUU / ten.replace(".json", ".truoc-doi-nb-tich.json")
    if not luu.exists():
        shutil.copy(SEED / ten, luu)
    d = json.loads(luu.read_text())
    tm_cu = {}
    for st in d["stages"]:
        for b in st["blocks"]:
            lab = b.get("label")
            if b.get("type") == "problem" and lab in moi:
                m = moi[lab]
                tm_cu[lab] = b.get("dang_id")
                for k in ("statement", "options", "answer", "solution"):
                    b[k] = m[k]
                b.pop("figure", None)
                b.pop("figure_given", None)
                b.pop("dung_sai", None)
            if dong_hinh:
                for k in ("statement", "text", "solution", "teacher_note"):
                    if isinstance(b.get(k), str):
                        b[k] = doi_hinh(b[k])
                if isinstance(b.get("figure"), dict) and "caption" in b["figure"]:
                    b["figure"]["caption"] = doi_hinh(b["figure"]["caption"])
    (SEED / ten).write_text(json.dumps(d, ensure_ascii=False, indent=2))
    return tm_cu


def sua_tm(chi_so, tm_cu, moi):
    t = json.loads((SEED / TM).read_text())
    rows = t["phieu"][chi_so]["rows"]
    # dòng NB khớp theo thứ tự xuất hiện của dang_id NBk trong seed ↔ stt dòng TM
    for lab, dang in tm_cu.items():
        k = int(re.sub(r"\D", "", dang))
        hit = [r for r in rows if r.get("band") == "NB"]
        r = hit[k - 1]
        r["dang"] = moi[lab]["tm"]
        r["source_refs"] = [f"tu-soan-2912-{lab.strip('.').replace(' ', '').lower()}"]
    (SEED / TM).write_text(json.dumps(t, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    luu_tm = LUU / "thuyet-minh.truoc-doi-nb-tich.json"
    if not luu_tm.exists():
        shutil.copy(SEED / TM, luu_tm)
    else:
        shutil.copy(luu_tm, SEED / TM)
    a = ap(P2, MOI_P2, True)
    b = ap(P3, MOI_P3, False)
    print("P2 dang_id:", a, "| P3:", b)
    sua_tm(1, a, MOI_P2)
    sua_tm(2, b, MOI_P3)
    print("xong")
