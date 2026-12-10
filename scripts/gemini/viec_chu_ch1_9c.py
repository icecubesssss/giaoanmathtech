#!/usr/bin/env python3
"""Sinh việc Gemini viết CHỮ cho 3 tab phân dạng chương I 9C (khuôn chương IX) — 10/12/2026.

Việc 1  ch1-chu-dang-kt : 8 dạng (ví dụ mẫu trong tài liệu Chủ đề 1, phương pháp giải) + 20 kỹ thuật (cách làm, dấu hiệu).
Việc 2…  ch1-tomtat-N    : tóm tắt từng ý (≤ 15 chữ, kiểu "Giải hệ … bằng phương pháp thế"), 150 ý/việc.

    python3 scripts/gemini/viec_chu_ch1_9c.py            # ghi storage/gemini/hang-doi/*.json
    python3 scripts/gemini/viec_chu_ch1_9c.py --gom      # gom storage/gemini/xong → storage/preview/pd-ch1-9c/chu.json
"""
import json
import os
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import phan_dang_ch1_9c as pd  # noqa: E402

HD = REPO / "storage/gemini/hang-doi"
XONG = REPO / "storage/gemini/xong"
SCH = REPO / "scripts/gemini/schema"
CHU = REPO / "storage/preview/pd-ch1-9c/chu.json"
TL = "inputs/refs/tailieuthamkhao/chude1-2-3-hept-bdt-bpt-canthuc.pdf"
MODEL = "gemini-4-hydrogen-medium"
N = 150

LUAT = """
LUẬT CHUNG:
- Viết tiếng Việt chuẩn, câu ngắn, không văn nói, không viết tắt kiểu "pt", "hpt" (được dùng PT, hệ, MTCT).
- Công thức viết chữ thường (x + y = 5, u = 1/x), KHÔNG dùng LaTeX, không dấu $.
- KHÔNG bịa: chỉ dựa vào dữ liệu được đưa. Chỗ nào không chắc thì ghi đúng chữ "CẦN SOÁT" ở đầu ô.
"""


def ys_txt():
    P = json.loads(pd.OUT.read_text())
    rec = {r["id"]: r for f in sorted(pd.BG.glob("*.json")) for r in json.load(open(f))}
    out = []
    for y in P["y"]:
        r = rec[y["id"]]
        part = pd.tach_y(r["de"], [n for n, _ in r["y"]])
        dan = os.path.commonprefix(list(part.values())) if len(part) > 1 else ""
        t = part.get(y["y"], r["de"])
        t = t[len(dan):] if dan and len(t) > len(dan) + 5 else t
        out.append((y, re.sub(r"\s+", " ", t).strip(), r))
    return out


def sinh():
    HD.mkdir(parents=True, exist_ok=True)
    SCH.mkdir(parents=True, exist_ok=True)
    items = ys_txt()
    # --- việc 1 ---
    mau = {}
    for y, t, r in items:
        mau.setdefault(y["kt"], [])
        if len(mau[y["kt"]]) < 4 and r["uu"] == 1:
            mau[y["kt"]].append(t[:300])
    for y, t, r in items:
        if len(mau[y["kt"]]) < 2:
            mau[y["kt"]].append(t[:300])
    ds_dang = "\n".join(f"- {d}: {ten} (mức gốc {m})" for d, (ten, m) in pd.DANG.items())
    ds_kt = "\n".join(f"- {k} (thuộc {d}): {ten}\n    Ví dụ ý thật trong ngân hàng:\n" +
                      "\n".join(f"      • {s}" for s in mau.get(k, [])) for k, (d, ten) in pd.KT.items())
    prompt1 = f"""Bạn là giáo viên Toán 9 viết bảng phân dạng chương I (hệ hai phương trình bậc nhất hai ẩn, SGK Kết nối tri thức) cho lớp 9 trình độ C.

Tài liệu tham khảo: ảnh các trang của file tài liệu chủ đề (trang-N.png) và bản chữ .txt. Chủ đề 1 nằm ở số trang in 3–11 (file ảnh trang-1 đến khoảng trang-10; trang 5 chụp lặp). Trong đó: Dạng 1 PT tích, Dạng 2 đưa về PT tích, Dạng 3 PT chứa ẩn ở mẫu (thuộc chương II, KHÔNG dùng), Dạng 4 hệ thế, Dạng 5 hệ cộng, Dạng 6 hệ đặt ẩn phụ, Dạng 7 lập hệ; có ví dụ mẫu và bài tập.

DANH MỤC DẠNG (8):
{ds_dang}

DANH MỤC KỸ THUẬT (20):
{ds_kt}

YÊU CẦU:
1. Với mỗi DẠNG:
   - vi_du: chỉ ra ví dụ mẫu trong tài liệu Chủ đề 1 ứng với dạng, dạng "Dạng 4, Ví dụ 1 (tr.5)". Đọc ảnh để lấy đúng số ví dụ và số trang in. Dạng không có trong tài liệu thì ghi "— (tài liệu không có)".
   - phuong_phap: phương pháp giải 1–2 câu, các bước nối bằng "→" hoặc ";" (ví dụ chương IX: "góc nội tiếp = ½ góc ở tâm cùng chắn cung; góc của tứ giác nội tiếp = 180° − góc đối").
2. Với mỗi KỸ THUẬT:
   - cach_lam: chuỗi bước làm, nối bằng "→", tối đa 40 chữ.
   - dau_hieu: dấu hiệu nhận diện trong đề (đề cho gì, hỏi gì), tối đa 30 chữ.
   Dựa vào ví dụ ý thật đã đưa.
{LUAT}
Trả JSON đúng schema: {{"dang":[{{"ma","vi_du","phuong_phap"}}], "ky_thuat":[{{"ma","cach_lam","dau_hieu"}}]}}, đủ 8 dạng và 20 kỹ thuật."""
    json.dump({"type": "object", "required": ["dang", "ky_thuat"], "properties": {
        "dang": {"type": "array", "items": {"type": "object", "required": ["ma", "vi_du", "phuong_phap"],
                 "properties": {"ma": {"type": "string"}, "vi_du": {"type": "string"}, "phuong_phap": {"type": "string"}}}},
        "ky_thuat": {"type": "array", "items": {"type": "object", "required": ["ma", "cach_lam", "dau_hieu"],
                     "properties": {"ma": {"type": "string"}, "cach_lam": {"type": "string"}, "dau_hieu": {"type": "string"}}}}}},
              open(SCH / "chu-dang-kt.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"id": "ch1-chu-dang-kt", "model": MODEL, "prompt": prompt1, "files": [TL], "render": True, "dpi": 110,
               "schema": "scripts/gemini/schema/chu-dang-kt.json", "timeout": "1200s"},
              open(HD / "ch1-chu-dang-kt.json", "w"), ensure_ascii=False, indent=1)
    # --- việc tóm tắt ---
    json.dump({"type": "object", "required": ["y"], "properties": {"y": {"type": "array", "items": {
        "type": "object", "required": ["k", "tom_tat"],
        "properties": {"k": {"type": "string"}, "tom_tat": {"type": "string"}}}}}},
              open(SCH / "tom-tat-y.json", "w"), ensure_ascii=False, indent=1)
    for i in range(0, len(items), N):
        lo = items[i:i + N]
        ds = "\n".join(f'{y["id"]}|{y["y"]} :: [{pd.KT[y["kt"]][1]}] {t[:400]}' for y, t, _ in lo)
        p = f"""Viết TÓM TẮT cho từng ý bài toán chương I Toán 9 (hệ hai phương trình bậc nhất hai ẩn) để giáo viên lướt bảng.

Mỗi dòng dưới đây có dạng: KHÓA :: [kỹ thuật] nội dung ý.
Viết tom_tat: một câu mệnh lệnh ≤ 15 chữ nói ý đó yêu cầu làm gì, có chi tiết riêng của bài, ví dụ:
- "Giải hệ {{3x − y = 5; 5x + 2y = 23}} bằng phương pháp thế"
- "Lập hệ tìm giá niêm yết hai mặt hàng khi giảm 20% và 10%"
- "Tìm a, b để đồ thị y = ax + b đi qua A(1; 2), B(3; 4)"
- "Chọn phương trình không phải PT bậc nhất hai ẩn (trắc nghiệm)"
Giữ nguyên KHÓA (k) đúng từng ký tự, đủ {len(lo)} dòng, đúng thứ tự.
{LUAT}
DỮ LIỆU:
{ds}

Trả JSON: {{"y":[{{"k","tom_tat"}}]}}."""
        json.dump({"id": f"ch1-tomtat-{i // N}", "model": MODEL, "prompt": p,
                   "schema": "scripts/gemini/schema/tom-tat-y.json", "timeout": "900s"},
                  open(HD / f"ch1-tomtat-{i // N}.json", "w"), ensure_ascii=False, indent=1)
    print(f"Đã sinh 1 + {(len(items) + N - 1) // N} việc vào {HD.relative_to(REPO)}")


def lai():
    """Chạy lại tóm tắt cho ý CẦN SOÁT / thiếu, đưa ĐỦ đề (lần 1 cắt 400 ký tự làm mất số liệu)."""
    chu = json.loads(CHU.read_text())
    tt = chu["tom_tat"]
    can = [(y, t) for y, t, _ in ys_txt() if not tt.get(f'{y["id"]}|{y["y"]}', "CẦN SOÁT").strip() or
           tt.get(f'{y["id"]}|{y["y"]}', "CẦN SOÁT").startswith("CẦN SOÁT")]
    for f in XONG.glob("ch1-tomtat-[0-9]*.json"):
        if not f.name.endswith(".lan1.json"):
            f.rename(f.with_suffix(".lan1.json"))
    lan = len(list(XONG.glob("ch1-tomtat-lai*-*.json")))
    rec = {r["id"]: r for f in sorted(pd.BG.glob("*.json")) for r in json.load(open(f))}
    if lan:   # lượt 3+: đưa NGUYÊN đề + nhãn ý (câu dẫn chung bị mất / tách ý sai)
        can = [(y, re.sub(r"\s+", " ", rec[y["id"]]["de"]) + f'  ⟶ CHỈ TÓM TẮT Ý "{y["y"]}"') for y, _ in can]
    m = 60
    for i in range(0, len(can), m):
        lo = can[i:i + m]
        ds = "\n".join(f'{y["id"]}|{y["y"]} :: [{pd.KT[y["kt"]][1]}] {t}' for y, t in lo)
        p = f"""Viết TÓM TẮT cho từng ý bài toán chương I Toán 9 (hệ hai phương trình bậc nhất hai ẩn) để giáo viên lướt bảng.

Mỗi dòng dưới đây có dạng: KHÓA :: [kỹ thuật] nội dung ý (đã ĐẦY ĐỦ đề; ý nhiều phần thì phần dẫn chung có thể nằm ở ý trước).
Viết tom_tat: một câu mệnh lệnh ≤ 15 chữ nói ý đó yêu cầu làm gì, có chi tiết riêng của bài, ví dụ:
- "Giải hệ {{3x − y = 5; 5x + 2y = 23}} bằng phương pháp thế"
- "Lập hệ tìm giá niêm yết hai mặt hàng khi giảm 20% và 10%"
- "Tìm số xe 35 và 50 chỗ để chi phí thuê ít nhất (nghiệm nguyên)"
Chỉ ghi "CẦN SOÁT" khi nội dung ý thật sự mâu thuẫn hoặc không đọc được; KHÔNG ghi vì đề dài hay khó.
Giữ nguyên KHÓA (k) đúng từng ký tự, đủ {len(lo)} dòng, đúng thứ tự.
{LUAT}
DỮ LIỆU:
{ds}

Trả JSON: {{"y":[{{"k","tom_tat"}}]}}."""
        json.dump({"id": f"ch1-tomtat-lai{lan or ''}-{i // m}", "model": MODEL, "prompt": p,
                   "schema": "scripts/gemini/schema/tom-tat-y.json", "timeout": "900s"},
                  open(HD / f"ch1-tomtat-lai{lan or ''}-{i // m}.json", "w"), ensure_ascii=False, indent=1)
    print(f"{len(can)} ý chạy lại, {(len(can) + m - 1) // m} việc")


def gom():
    chu = {"dang": {}, "ky_thuat": {}, "tom_tat": {}}
    keys = {f'{y["id"]}|{y["y"]}' for y, _, _ in ys_txt()}
    f = XONG / "ch1-chu-dang-kt.json"
    if f.exists():
        kq = json.loads(f.read_text())["ket_qua"]
        chu["dang"] = {d["ma"]: d for d in kq["dang"] if d["ma"] in pd.DANG}
        chu["ky_thuat"] = {k["ma"]: k for k in kq["ky_thuat"] if k["ma"] in pd.KT}
    la = 0
    for f in sorted(XONG.glob("ch1-tomtat-*.lan1.json")) + sorted(XONG.glob("ch1-tomtat-lai-*.json")) + sorted(XONG.glob("ch1-tomtat-lai3-*.json")) + \
            [g for g in sorted(XONG.glob("ch1-tomtat-[0-9]*.json")) if not g.name.endswith(".lan1.json")]:
        for y in json.loads(f.read_text())["ket_qua"]["y"]:
            if y["k"] in keys and (not y["tom_tat"].startswith("CẦN SOÁT") or y["k"] not in chu["tom_tat"]):
                chu["tom_tat"][y["k"]] = y["tom_tat"].strip()
            else:
                la += 1
    CHU.parent.mkdir(parents=True, exist_ok=True)
    CHU.write_text(json.dumps(chu, ensure_ascii=False, indent=1))
    soat = [k for k, v in chu["tom_tat"].items() if v.startswith("CẦN SOÁT")]
    print(f"dạng {len(chu['dang'])}/8 · kỹ thuật {len(chu['ky_thuat'])}/20 · tóm tắt {len(chu['tom_tat'])}/{len(keys)}"
          f" · khoá lạ {la} · CẦN SOÁT {len(soat)}")


if __name__ == "__main__":
    gom() if "--gom" in sys.argv else lai() if "--lai" in sys.argv else sinh()
