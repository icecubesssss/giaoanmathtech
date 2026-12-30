#!/usr/bin/env python3
"""Thầy 30/12/2026: khối lý thuyết/phương pháp/nhắc lại không nối nhiều ý bằng ";" — xuống dòng.

    .venv/bin/python scripts/viec_xuong_dong_cd_vao10_3012.py tao <N> [<N> ...]   # sinh việc Gemini
    python3 scripts/gemini/tho.py --mot cd<N>-xuongdong-3012
    .venv/bin/python scripts/viec_xuong_dong_cd_vao10_3012.py ap <N> [--ghi]     # soát + áp

Chỉ giao các chuỗi text (noted/para/opener) và teacher_note của chặng có dấu ";" nối ý.
Khi áp, máy kiểm: bỏ [[br]], ";", "$\\bullet$\\;", "\\;" và khoảng trắng thì chữ cũ = chữ mới
(Gemini chỉ được đổi dấu ngăn cách, không được đổi nội dung).
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LOPC = REPO / "inputs/seeds/lop-9/on-thi-vao-10/lop-c"
HD = REPO / "storage/gemini/hang-doi"
XONG = REPO / "storage/gemini/xong"
WD = REPO / "storage/preview/soat-cd-vao10-3012/xuong-dong"
RAC = REPO / "storage/thung-rac/2026-12-30-soat-cd-vao10/truoc-xuong-dong"
SCHEMA = REPO / "scripts/gemini/schema/xuong-dong-3012.json"
DAU = re.compile(r"\$\s*;\s|\)\s*;\s*\(?\d+\)|;\s*\$|\$;\s*[^\s$]")

P = r'''Bạn là giáo viên Toán THCS biên tập phiếu học tập. KHÔNG chạy lệnh. Đọc file viec.json trong thư mục làm việc (read_file).

viec.json là danh sách {"id", "loai", "text"}: mỗi "text" là một đoạn của phiếu (thẻ lý thuyết, phương pháp, nhắc lại kiến thức, lời dặn GV). Trong text: [[br]] = xuống dòng; $...$ = công thức LaTeX; [[fill:...]] = ô học sinh điền.

Thầy dặn: "Mấy chỗ nhồi nhiều công thức/ý trên một dòng nối bằng dấu ; thì đừng dùng ; khó đọc lắm, cứ xuống dòng cho rõ ý".

Việc của bạn: với từng đoạn, chỗ nào dấu ";" đang NỐI CÁC Ý/CÔNG THỨC/KHUÔN khác nhau (vd "(1) … ; (2) …", "1) … ; 2) …", "$a = b$; $c = d$; …") thì thay dấu ";" đó bằng [[br]] để mỗi ý một dòng. Có thể thêm "$\bullet$\; " ở đầu dòng mới khi các dòng là danh sách công thức con. Dấu ";" phía trước có khoảng trắng thì bỏ luôn khoảng trắng thừa.
GIỮ NGUYÊN: dấu ";" trong tập hợp/khoảng/toạ độ ($\{1; 4\}$, $[0; 5)$, $(x; y)$), dấu ";" trong câu văn bình thường chỉ ngăn hai vế ngắn, mọi chữ, mọi công thức, mọi [[fill:...]].
TUYỆT ĐỐI không đổi, thêm, bớt chữ hay công thức nào khác: chỉ được đổi ";" → [[br]] và thêm "$\bullet$\; ". Một đoạn không cần đổi thì KHÔNG đưa vào kết quả.
Đầu ra JSON: {"sua": [{"id": "...", "moi": "<toàn bộ text mới của đoạn>"}], "ghi_chu": "..."}. Nhớ gạch chéo ngược trong JSON phải nhân đôi.
'''


def seed_cua(n: int) -> Path:
    return next(LOPC.glob(f"phieu-{n}-cd{n}-*.json"))


def cac_doan(seed: dict):
    """(id, loai, dict chứa, khoá) cho mọi chuỗi ứng viên."""
    for i, st in enumerate(seed["stages"]):
        if isinstance(st.get("teacher_note"), str):
            yield f"s{i}-tn", "lời dặn GV", st, "teacher_note"
        for j, b in enumerate(st.get("blocks", [])):
            if b.get("type") in ("noted", "para", "opener") and isinstance(b.get("text"), str):
                yield f"s{i}-b{j}", b["type"], b, "text"


def ung_vien(t: str) -> bool:
    """Có ";" nối ý: sát công thức, hoặc ngoài công thức trong đoạn không phải Ví dụ."""
    if DAU.search(t):
        return True
    ngoai = re.sub(r"\$[^$]*\$", "M", t)
    return ";" in ngoai and not t.lstrip().startswith(r"\textbf{Ví dụ")


def tach_khuon(t: str) -> str:
    """Lượt máy sau Gemini: xuống dòng trước "(k) \\textit{" và trước " k) " liệt kê (k ≥ 1),
    nếu chưa đứng đầu dòng."""
    t = re.sub(r"(?<!\[\[br\]\])\s+(\(\d\)\s*\\textit\{)", r"[[br]]\1", t)
    t = re.sub(r"(?<!\[\[br\]\])(?<=[.:])\s+(\d\)\s)", r"[[br]]\1", t)
    return t


def chuan(s: str) -> str:
    s = s.replace("[[br]]", "").replace(r"$\bullet$\;", "").replace(r"$\bullet$", "").replace(r"\;", "")
    return re.sub(r"[;\s]", "", s)


def tao(n: int) -> None:
    seed = json.loads(seed_cua(n).read_text())
    ds = [{"id": i, "loai": l, "text": d[k]} for i, l, d, k in cac_doan(seed) if ung_vien(d[k])]
    wd = WD / f"p{n}"
    wd.mkdir(parents=True, exist_ok=True)
    (wd / "viec.json").write_text(json.dumps(ds, ensure_ascii=False, indent=1))
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["sua", "ghi_chu"], "properties": {
        "sua": {"type": "array", "items": {"type": "object", "required": ["id", "moi"],
                "properties": {"id": {"type": "string"}, "moi": {"type": "string"}}}},
        "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    vid = f"cd{n}-xuongdong-3012"
    HD.mkdir(parents=True, exist_ok=True)
    (HD / f"{vid}.json").write_text(json.dumps({
        "id": vid, "files": [str((wd / "viec.json").relative_to(REPO))], "timeout": "900s",
        "schema": str(SCHEMA.relative_to(REPO)), "prompt": P}, ensure_ascii=False, indent=1))
    print(f"{vid}: {len(ds)} đoạn")


def ap(n: int, ghi: bool) -> int:
    sp = seed_cua(n)
    seed = json.loads(sp.read_text())
    kq = json.loads((XONG / f"cd{n}-xuongdong-3012.json").read_text())
    data = kq.get("ket_qua") or kq.get("json") or kq
    doan = {i: (d, k) for i, _, d, k in cac_doan(seed)}
    loi = 0
    for s in data.get("sua", []):
        d, k = doan[s["id"]]
        cu, moi = d[k], tach_khuon(s["moi"])
        if chuan(cu) != chuan(moi):
            print(f"✗ P{n} {s['id']}: Gemini đổi nội dung ⇒ BỎ QUA\n   cũ: {cu[:200]}\n   mới: {moi[:200]}")
            loi += 1
            continue
        print(f"✓ P{n} {s['id']}: {cu.count(';')}→{moi.count(';')} dấu ;, +{moi.count('[[br]]') - cu.count('[[br]]')} dòng")
        d[k] = moi
    if ghi:
        RAC.mkdir(parents=True, exist_ok=True)
        dich = RAC / sp.name
        if not dich.exists():
            shutil.copy2(sp, dich)
        sp.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
        print("đã ghi", sp.relative_to(REPO))
    return loi


if __name__ == "__main__":
    lenh, so = sys.argv[1], [int(x) for x in sys.argv[2:] if x.isdigit()]
    if lenh == "tao":
        for n in so:
            tao(n)
    else:
        sys.exit(1 if sum(ap(n, "--ghi" in sys.argv) for n in so) else 0)
