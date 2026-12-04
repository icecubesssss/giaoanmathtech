"""Nối mỗi dòng khung ch.VI 9C (luật 30/11) với bài cũ trong seed và mã câu trong chon-cau.json.

Khung ghi "cũ Bn" (số bài seed trước dựng lại) + tên đề gốc. Script này:
- lấy đề bài cũ (statement) theo nhãn "Bài n." trong seed phiếu;
- tìm mã câu trong chon-cau.json cùng phiếu: so phương trình đầu tiên của đề (chuẩn hoá) và tên trường.
In bảng để Claude soát tay; kết quả dùng trong scripts/tm_ch6_9c_luat_30_11.py.

  .venv/bin/python scripts/noi_ma_khung_ch6_9c.py [P]
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from khung_ch6_9c_luat_30_11 import PHIEU, V  # noqa: E402

SEED = Path("inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai")
FILES = {1: "phieu-1-phuong-trinh-bac-hai-bien-luan-so-nghiem.json",
         2: "phieu-2-dinh-li-viete-bieu-thuc-doi-xung.json",
         3: "phieu-3-viete-bieu-thuc-khong-doi-xung.json",
         4: "phieu-4-giai-bai-toan-bang-cach-lap-phuong-trinh.json",
         5: "phieu-5-luyen-tap-chung-bai-tap-cuoi-chuong-vi.json"}
CC = json.loads(Path("inputs/refs/ngan-hang-sheet/lop-9/dai-so/chuong-06/chon-cau.json").read_text(encoding="utf-8"))
NGUON = re.compile(r"\[\[nguon:(.*?)\]\]")


def bai_cu(n):
    d = json.loads((SEED / FILES[n]).read_text(encoding="utf-8"))
    out = {}
    for st in d["stages"]:
        for b in st["blocks"]:
            if b["type"] == "problem":
                m = re.match(r"Bài (\d+)", b.get("label", ""))
                if m:
                    out[int(m.group(1))] = b
    return out


def khong_dau(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def pt_latex(s):
    """Các phương trình '...=0' trong đề LaTeX, chuẩn hoá."""
    s = NGUON.sub("", s)
    s = re.sub(r"\\dfrac|\\frac", "frac", s)
    s = s.replace("\\,", "").replace(" ", "").replace("$", "").replace("{", "").replace("}", "")
    s = s.replace("\\sqrt", "sqrt").replace("\\cdot", "*")
    return set(re.findall(r"[-+\w^()*]{3,}=0", s))


SUP = str.maketrans({"²": "^2", "³": "^3", "−": "-", "√": "sqrt", "–": "-"})


def pt_unicode(s):
    s = s.translate(SUP).replace(" ", "").replace("·", "*")
    return set(re.findall(r"[-+\w^()*]{3,}=0", s))


def so_trong(s):
    """Các số có ≥ 2 chữ số (bỏ năm học) — để so đề lời văn."""
    s = s.replace("{,}", ",")
    return {x for x in re.findall(r"\d+(?:,\d+)?", s) if len(x) >= 2 and not re.fullmatch(r"20\d\d", x)}


def ten_truong(nguon):
    """'CK2 Hát Môn 25–26 (cũ B16)' → 'hat-mon'."""
    t = re.sub(r"\(.*?\)", "", nguon)
    t = re.sub(r"\b(CK2|HK2|GK1|GK2|HK1|CK1|minh hoạ|thi thử|tuyển sinh 10|đề luyện số|tài liệu)\b", "", t)
    t = re.sub(r"\d{2}–\d{2}|\bl\d\b|\b\d+\b", "", t)
    t = khong_dau(t).strip()
    return re.sub(r"\s+", "-", t)


def ung_vien(n, vai, muc):
    return [r for r in CC if r["phieu"] == f"P{n}" and r["vai"] == vai and (muc is None or r["muc"] == muc)]


def noi(n):
    cu = bai_cu(n)
    p = PHIEU[n - 1]
    rows = []
    for seg, vai in (("lop", "Trên lớp"), ("btvn", "BTVN")):
        for muc, the, nguon, xl in p[seg]:
            m = re.search(r"cũ (?:lớp |BTVN )?B(\d+)", nguon)
            b = cu.get(int(m.group(1))) if m else None
            truong = ten_truong(nguon)
            if muc == V:
                cands = ung_vien(n, "Ví dụ", None)
            else:
                cands = [r for r in CC if r["phieu"] == f"P{n}" and r["vai"] in ("Trên lớp", "BTVN", "Làm thêm")]
            pts = pt_latex(b["statement"]) if b else set()
            so = so_trong(NGUON.sub("", b["statement"])) if b else set()
            sgk = re.search(r"SGK (\d+\.\d+)", nguon)
            de = re.search(r"đề (\d+)", nguon)
            hit = []
            for r in cands:
                sc = 0
                if sgk and r["ma"] == f"sgk-{sgk.group(1)}":
                    sc += 10
                if pts & pt_unicode(r["de"]):
                    sc += 3
                if truong and truong in khong_dau(r["ma"]).replace("lan", "l"):
                    sc += 1
                if de and f"de{int(de.group(1)):02d}" not in r["ma"] and f"de{int(de.group(1))}" not in r["ma"]:
                    sc -= 2
                sc += min(3, len(so & so_trong(r["de"])))
                if sc > 1:
                    hit.append((sc, r["ma"]))
            hit.sort(reverse=True)
            rows.append((seg, muc, the, nguon, xl, b, [h[1] for h in hit if h[0] == hit[0][0]] if hit else []))
    return rows


if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5]
    for n in ns:
        print(f"===== Phiếu {n}")
        for seg, muc, the, nguon, xl, b, ma in noi(n):
            st = NGUON.sub("", b["statement"])[:70].replace("\n", " ") if b else ""
            print(f"{seg:4} {muc:5} {the} | {nguon[:40]:40} | {','.join(ma) or '-':40} | {st}")
