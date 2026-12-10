#!/usr/bin/env python3
"""Tích hợp 6 đề CK1 Toán 9 chuẩn Công văn 6950 (5 câu — 11 ý, 10,0đ, <= 90 phút)
từ kết quả Gemini Hydrogen (storage/gemini/xong/de9-6950-*.json) thành 12 seed JSON
tại inputs/seeds/lop-9/de-on-tap-cuoi-ki-1/.

    .venv/bin/python scripts/de_ck1_lop9_6950.py
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XONG = ROOT / "storage/gemini/xong"
OUT = ROOT / "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1"
BR = " [[br]] "
KIND = ["review", "concept", "practice1", "practice2", "reflection"]

QUAN = {
    "Quận Hai Bà Trưng (24–25)": "Hai Bà Trưng",
    "Quận Cầu Giấy (24–25)": "Cầu Giấy",
    "Quận Ba Đình (24–25)": "Ba Đình",
    "THCS Chu Văn An (25–26)": "Tây Hồ",
    "TH&THCS Ngôi Sao (24–25)": "Nam Từ Liêm",
    "THCS Đống Đa (25–26)": "Đống Đa",
    "Huyện Hoài Đức (24–25)": "Hoài Đức",
    "THCS Hoàng Liệt (25–26)": "Hoàng Mai",
    "THCS Nhật Tân (25–26)": "Tây Hồ",
    "THCS Trưng Vương (25–26)": "Hoàn Kiếm",
    "THCS Trưng Vương (25–26) (mở rộng ý 2)": "Hoàn Kiếm",
    "THCS Nguyễn Du (25–26)": "Hoàn Kiếm",
    "Phường Giảng Võ (25–26)": "Ba Đình",
    "THCS Dịch Vọng (25–26)": "Cầu Giấy",
    "THCS Thái Thịnh (25–26)": "Đống Đa",
    "Phường Hà Đông (25–26)": "Hà Đông",
    "THCS Phương Hà Đông (25–26)": "Hà Đông",
    "THCS Cầu Diễn (25–26)": "Nam Từ Liêm",
    "THCS Giang Biên (25–26)": "Long Biên",
    "THCS Phúc Đồng (25–26)": "Long Biên",
    "THCS Nguyễn Bỉnh Khiêm (25–26)": "Cầu Giấy",
    "THCS Ngọc Lâm (25–26)": "Long Biên",
    "THCS Tân Triều (25–26)": "Thanh Trì",
    "Huyện Quốc Oai (24–25)": "Quốc Oai",
}

META = {
    "on1": ("Đề ôn tập cuối học kì I — Số 1 (90 phút)", "LỚP 9 • ĐỀ ÔN TẬP SỐ 1", "ĐỀ ÔN TẬP SỐ 1", "de-on-tap-cuoi-ki-1-so-1", "ma-tran-va-dap-an-on-tap-ck1-so-1"),
    "on2": ("Đề ôn tập cuối học kì I — Số 2 (90 phút)", "LỚP 9 • ĐỀ ÔN TẬP SỐ 2", "ĐỀ ÔN TẬP SỐ 2", "de-on-tap-cuoi-ki-1-so-2", "ma-tran-va-dap-an-on-tap-ck1-so-2"),
    "on3": ("Đề ôn tập cuối học kì I — Số 3 (90 phút)", "LỚP 9 • ĐỀ ÔN TẬP SỐ 3", "ĐỀ ÔN TẬP SỐ 3", "de-on-tap-cuoi-ki-1-so-3", "ma-tran-va-dap-an-on-tap-ck1-so-3"),
    "ct1": ("Đề kiểm tra cuối học kì I — Đề chính thức 1 (90 phút)", "LỚP 9 • ĐỀ CHÍNH THỨC 1", "ĐỀ CHÍNH THỨC 1", "de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1", "ma-tran-va-dap-an-ck1-chinh-thuc-so-1"),
    "ct2": ("Đề kiểm tra cuối học kì I — Đề chính thức 2 (90 phút)", "LỚP 9 • ĐỀ CHÍNH THỨC 2", "ĐỀ CHÍNH THỨC 2", "de-kiem-tra-cuoi-ki-1-chinh-thuc-so-2", "ma-tran-va-dap-an-ck1-chinh-thuc-so-2"),
    "ct3": ("Đề kiểm tra cuối học kì I — Đề chính thức 3 (90 phút)", "LỚP 9 • ĐỀ CHÍNH THỨC 3", "ĐỀ CHÍNH THỨC 3", "de-kiem-tra-cuoi-ki-1-chinh-thuc-so-3", "ma-tran-va-dap-an-ck1-chinh-thuc-so-3"),
}

THEO_DOI = [
    "Bài I -- Căn thức và câu hỏi phụ (2,0đ)",
    "Bài II -- PT/BPT và Lập hệ/PT (3,0đ)",
    "Bài III -- Hình học thực tiễn (1,5đ)",
    "Bài IV -- Hình học phẳng đường tròn (3,0đ)",
    "Bài V -- Bất đẳng thức / GTLN--GTNN (0,5đ)",
    "\\textbf{Tổng điểm (10,0đ)}",
]


def d(x):
    s = f"{float(x):g}".replace(".", ",")
    return s if "," in s else s + ",0"


def norm_nguon(s):
    s = s.strip()
    if s in QUAN:
        return s
    # Fallback match ignoring (mở rộng...) or year format
    s2 = re.sub(r"\s*\(mở rộng.*?\)", "", s).replace("2025–2026", "25–26").replace("2024–2025", "24–25").strip()
    if s2 in QUAN:
        return s2
    for qk in QUAN:
        if qk.split(" (")[0] in s2:
            return qk
    raise KeyError(f"Chưa map quận cho nguồn: {s!r}")


def bang_mt(rows):
    s = (
        "\\vspace{-4pt}\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{0.96}\\setlength{\\tabcolsep}{3.5pt}\n"
        "\\begin{tabular}{|c|p{5.4cm}|c|c|c|c|p{3.4cm}|}\n\\hline\n"
        "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Chương} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} & \\textbf{Nguồn đề} \\\\ \\hline\n"
    )
    tong_d = tong_p = 0.0
    for r in rows:
        ng = r["nguon"].replace("(2025–2026)", "(25–26)").replace("(2024–2025)", "(24–25)").replace("&", "\\&")
        nd_safe = r["nd"].replace("&", "\\&")
        s += f"{r['ma']} & {nd_safe} & {r['chu_de']} & {r['muc']} & {d(r['diem'])} & {r['phut']} & {ng} \\\\ \\hline\n"
        tong_d += float(r["diem"])
        tong_p += float(r["phut"])
    s += f"\\multicolumn{{4}}{{|c|}}{{\\textbf{{TỔNG CỘNG}}}} & \\textbf{{{d(tong_d)}}} & \\textbf{{{int(round(tong_p))}}} & \\\\ \\hline\n"
    s += "\\end{tabular}\\end{center}"
    return s, tong_d, tong_p


def bang_muc(rows):
    muc = {"NB": 0.0, "TH": 0.0, "VD": 0.0, "VDC": 0.0}
    ds = {"Đại số (Chương I, II, III)": dict(muc), "Hình học (Chương IV, V)": dict(muc)}
    for r in rows:
        mach = "Hình học (Chương IV, V)" if r["chu_de"].startswith("HH") else "Đại số (Chương I, II, III)"
        ds[mach][r["muc"]] += float(r["diem"])
    s = (
        "\\noindent\\textbf{TỔNG HỢP THEO MẠCH KIẾN THỨC VÀ CẤP ĐỘ (điểm)} [[br]]\n"
        "\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.05}\n\\begin{tabular}{|l|c|c|c|c|c|}\n\\hline\n"
        "\\textbf{Mạch kiến thức} & \\textbf{NB} & \\textbf{TH} & \\textbf{VD} & \\textbf{VDC} & \\textbf{Tổng} \\\\ \\hline\n"
    )
    tot = dict(muc)
    for k, v in ds.items():
        s += f"{k} & " + " & ".join(d(v[m]) if v[m] else "0" for m in muc) + f" & \\textbf{{{d(sum(v.values()))}}} \\\\ \\hline\n"
        for m in muc:
            tot[m] += v[m]
    s += "\\textbf{Tổng điểm} & " + " & ".join(f"\\textbf{{{d(tot[m]) if tot[m] else '0'}}}" for m in muc) + " & \\textbf{10,0} \\\\ \\hline\n"
    s += "\\textbf{Tỉ lệ} & " + " & ".join(f"{round(tot[m]*10)}\\%" for m in muc) + " & 100\\% \\\\ \\hline\n"
    s += "\\end{tabular}\\end{center}"
    return s, tot


def bang_bay(rows):
    s = (
        "\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{1.05}\n"
        "\\begin{tabular}{|c|p{3.6cm}|p{4.5cm}|p{5.0cm}|}\n\\hline\n"
        "\\multicolumn{4}{|l|}{\\textbf{CẨM NANG CHUYÊN ĐỀ: CÁC BẪY TỬ HUYỆT \\& LỖI SAI THƯỜNG GẶP}} \\\\ \\hline\n"
        "\\textbf{Câu} & \\textbf{Bẫy đánh lừa} & \\textbf{Lỗi sai hay gặp (Mất điểm)} & \\textbf{Cách xử lý an toàn (Ăn trọn điểm)} \\\\ \\hline\n"
    )
    for r in rows:
        s += f"{r['vi_tri']} & {r['noi_dung']} & {r['loi']} & {r['cach']} \\\\ \\hline\n"
    s += "\\end{tabular}\\end{center}"
    return s


def _ngan_nd(txt, lim=62):
    txt = txt.replace("mở rộng", "phát triển").replace("Mở rộng", "Phát triển").strip()
    if len(txt) <= lim:
        return txt
    cut = txt[:lim].rsplit(" ", 1)[0]
    # Tránh cắt đôi công thức $...$
    if cut.count("$") % 2 == 1:
        last_d = cut.rfind("$")
        if last_d > 10:
            cut = cut[:last_d].rstrip(" ,;:")
    return cut.rstrip(" ,;:") + "…"


def bang_tien_bo(nhom_ten, grp):
    la_on = nhom_ten.startswith("ÔN")
    tieu_de = "BẢN ĐỒ DẠNG BÀI QUA 3 ĐỀ ÔN TẬP" if la_on else "BẢN ĐỒ DẠNG BÀI QUA 3 ĐỀ KIỂM TRA CHÍNH THỨC"
    cols = ["Đề ôn tập số 1", "Đề ôn tập số 2", "Đề ôn tập số 3"] if la_on else ["Đề chính thức 1", "Đề chính thức 2", "Đề chính thức 3"]
    s = (
        "\\newpage\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{1.02}\\setlength{\\tabcolsep}{3pt}\n"
        "\\begin{tabular}{|p{2.5cm}|p{4.0cm}|p{4.0cm}|p{4.0cm}|}\n\\hline\n"
        f"\\multicolumn{{4}}{{|l|}}{{\\textbf{{{tieu_de}}}}} \\\\ \\hline\n"
        "\\textbf{Mạch kiến thức} & " + " & ".join(f"\\textbf{{{c}}}" for c in cols) + " \\\\ \\hline\n"
    )
    nhoms = [
        ("Căn thức \\& câu phụ (2,0đ)", ("I1", "I2", "I3")),
        ("PT/BPT \\& Lập hệ (3,0đ)", ("II1", "II2")),
        ("Hình học thực tiễn (1,5đ)", ("III1", "III2")),
        ("Hình học phẳng (3,0đ)", ("IV1", "IV2", "IV3")),
        ("BĐT / GTLN--GTNN (0,5đ)", ("V",)),
    ]
    for ten_m, mas in nhoms:
        cells = []
        for D in grp:
            by_ma = {r["ma"]: r["nd"] for r in D["mt"]}
            cells.append("; ".join(f"{m}: {_ngan_nd(by_ma[m])}" for m in mas if m in by_ma))
        s += ten_m + " & " + " & ".join(cells) + " \\\\ \\hline\n"
    s += "\\end{tabular}\\end{center}"
    return s


def bang_theo_doi(la_on):
    cols = ["Đề ôn 1", "Đề ôn 2", "Đề ôn 3"] if la_on else ["Đề CT 1", "Đề CT 2", "Đề CT 3"]
    s = (
        "\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.3}\n"
        "\\begin{tabular}{|p{7.2cm}|c|c|c|c|}\n\\hline\n"
        "\\multicolumn{5}{|p{13.2cm}|}{\\textbf{PHIẾU THEO DÕI ĐÁNH GIÁ NĂNG LỰC HỌC SINH} \\newline "
        "\\textit{Ghi điểm từng bài để theo dõi tiến bộ qua 3 đề chuẩn Công văn 6950.}} \\\\ \\hline\n"
        "\\textbf{Bài (điểm tối đa)} & " + " & ".join(f"\\textbf{{{c}}}" for c in cols) + " & \\textbf{Đạt chuẩn?} \\\\ \\hline\n"
    )
    for b in THEO_DOI:
        s += b + " & & & & \\\\ \\hline\n"
    s += "\\end{tabular}\\end{center}"
    return s


def kiem_nguon(nhom):
    tq, tt = Counter(), Counter()
    for k, D in nhom.items():
        q = Counter()
        for r in D["mt"]:
            src = norm_nguon(r["nguon"])
            q[QUAN[src]] += float(r["diem"])
            tq[QUAN[src]] += float(r["diem"])
            tt[src] += float(r["diem"])
        assert len(q) >= 4, f"{k} chỉ có {len(q)} quận: {dict(q)}"
        assert max(q.values()) <= 4.0 + 1e-9, f"{k} quận > 40%: {dict(q)}"
    assert max(tq.values()) <= 7.5 + 1e-9, f"Cả bộ quận > 25%: {dict(tq)}"
    assert max(tt.values()) <= 4.5 + 1e-9, f"Cả bộ trường > 15%: {dict(tt)}"


def de_json(k, D):
    tit, eyebrow, _, slug_de, _ = META[k]
    labels = ["Bài I.", "Bài II.", "Bài III.", "Bài IV.", "Bài V."]
    levels = [2, 2, 2, 3, 4]
    bais = [D["bai1"], D["bai2"], D["bai3"], D["bai4"], D["bai5"]]
    stages = []
    for i, (lbl, lv, b) in enumerate(zip(labels, levels, bais)):
        sol = BR.join(b["dap_an"])
        stmt = b["statement"]
        if i == 2 and b.get("tikz_de", "").strip() and "\\begin{tikzpicture}" not in stmt:
            # Đặt hình Bài III cạnh chữ như khuôn chuẩn đề lớp 9 để gọn trang 1
            parts = stmt.split(" [[br]] ", 1)
            if len(parts) == 2:
                stmt = (
                    parts[0] + " \\par\\nopagebreak\\noindent"
                    "\\begin{minipage}[t]{0.64\\linewidth}\\vspace{0pt}" + parts[1] + "\\end{minipage}\\hfill"
                    "\\begin{minipage}[t]{0.33\\linewidth}\\vspace{0pt}\\centering"
                    "\\adjustbox{max width=\\linewidth}{" + b["tikz_de"] + "}\\par{\\scriptsize " + b.get("caption", "Minh hoạ Bài III") + "}"
                    "\\end{minipage}"
                )
            else:
                stmt = stmt + "\\par\\centering " + b["tikz_de"]
        if i == 3:
            hinh_circle = "\\begin{center}\\adjustbox{max width=0.62\\linewidth}{" + b["tikz_da"] + "}\\end{center}"
            sol = b["dap_an"][0] + BR + hinh_circle + "\n" + BR.join(b["dap_an"][1:])
        blk = dict(type="problem", label=lbl, level=lv, statement=stmt, tier="onclass", solution=sol)
        blocks = [blk]
        if i == 2 and k == "on2":
            blocks.insert(0, dict(type="para", text="\\stageneedspace{6.0cm}"))
        if i == 3:
            blocks.insert(0, dict(type="para", text="\\stageneedspace{5.5cm}"))
        if i == 4:
            blocks.append(dict(type="para", text="\\begin{center}\\textit{$-$ HẾT $-$}\\end{center}"))
        stages.append(dict(kind=KIND[i], number=i + 1, title="", blocks=blocks))
    return dict(slug=slug_de, title=tit, eyebrow=eyebrow, grade_label="Lớp 9", class_tier="", theme="de_thi", trinh_bay="thoang", stages=stages)


def mt_json(k, D, nhom_ten, grp):
    _, _, ten_ngan, _, slug_mt = META[k]
    la_on = k.startswith("on")
    rows = D["mt"]
    s_mt, tong_d, tong_p = bang_mt(rows)
    assert abs(tong_d - 10.0) < 1e-9, (k, tong_d)
    assert tong_p <= 90.0 + 1e-9, (k, tong_p)
    s_muc, tot = bang_muc(rows)
    q_dict = {}
    for r in rows:
        qn = QUAN[norm_nguon(r["nguon"])]
        q_dict[qn] = q_dict.get(qn, 0.0) + float(r["diem"])
    str_nguon = ", ".join(f"{q} ({d(v)}đ - {round(v*10)}\\%)" for q, v in sorted(q_dict.items(), key=lambda t: -t[1]))

    b1 = [
        dict(
            type="para",
            text=f"\\textbf{{MA TRẬN {ten_ngan} -- CUỐI HỌC KÌ I TOÁN 9 (90 PHÚT)}}"
            + BR
            + "Chuẩn cấu trúc Công văn 6950/SGDĐT-GDTrH-GDTH (04/12/2026): $5$ câu -- $11$ ý, Tự luận $100\\%$, thời gian $90$ phút."
            + BR
            + f"\\textbf{{Cơ cấu nguồn đề ({len(q_dict)} quận/huyện):}} {str_nguon} (đạt chuẩn $\\le 40\\%$ điểm/quận)."
            + BR
            + s_mt,
        ),
        dict(type="para", text="\\stageneedspace{4.5cm}"),
        dict(type="para", text=s_muc),
        dict(
            type="para",
            text="\\textbf{QUY TẮC CHẤM THI CHUẨN:} Điểm toàn bài làm tròn đến $0{,}25$ điểm; mỗi phép biến đổi viết một dòng (không viết dấu tương đương); chứng minh hệ thức hình học qua tam giác đồng dạng; sai hình hoặc thiếu hình minh hoạ Câu IV không chấm điểm.",
        ),
        dict(type="para", text=bang_bay(D["bay"])),
    ]
    stages = [dict(kind="review", number=1, title=f"Ma trận {ten_ngan}", blocks=b1)]

    labels = ["Bài I.", "Bài II.", "Bài III.", "Bài IV.", "Bài V."]
    bais = [D["bai1"], D["bai2"], D["bai3"], D["bai4"], D["bai5"]]
    diems = [2.0, 3.0, 1.5, 3.0, 0.5]
    grp_stages = [("Đáp án Bài I", [0]), ("Đáp án Bài II", [1]), ("Đáp án Bài III và Bài IV", [2, 3]), ("Đáp án Bài V và biểu điểm", [4])]
    for j, (ti, idxs) in enumerate(grp_stages, 2):
        blocks = []
        for idx in idxs:
            b = bais[idx]
            if idx == 3:
                blocks.append(dict(type="para", text="\\stageneedspace{5.5cm}"))
            if idx == 4:
                body0 = re.sub(r"^\\textbf\{\(0,5đ\)\}\s*(?:\[\[br\]\]\s*)?", "", b["dap_an"][0].strip())
                blocks.append(dict(type="para", text=f"\\vspace{{-6pt}}\\textbf{{{labels[idx].upper().replace('.', '')} ({d(diems[idx])} điểm).}} [[br]] {body0}"))
                for a in b["dap_an"][1:]:
                    blocks.append(dict(type="para", text=a))
            else:
                blocks.append(dict(type="para", text=f"\\textbf{{{labels[idx].upper().replace('.', '')} ({d(diems[idx])} điểm).}}"))
                if idx == 2 and b.get("tikz_de", "").strip():
                    blocks.append(dict(type="figure", tikz=b["tikz_de"], width="0.5\\linewidth", caption=b.get("caption", "Minh hoạ Bài III")))
                if idx == 3 and b.get("tikz_da", "").strip():
                    blocks.append(dict(type="figure", tikz=b["tikz_da"], width="0.66\\linewidth"))
                for a in b["dap_an"]:
                    if idx == 2 and a.lstrip().startswith("\\textbf{2)"):
                        blocks.append(dict(type="para", text="\\stageneedspace{3.5cm}"))
                    blocks.append(dict(type="para", text=a))
            note_clean = re.sub(r"^Lưu ý chấm:\s*", "", b["note"].strip())
            if j == 5:
                blocks.append(dict(type="para", text="\\textit{\\footnotesize Lưu ý chấm: " + note_clean + "} [[br]] \\textbf{Tổng: 10,0 điểm.} Đề bám sát 100\\% cấu trúc 5 câu -- 11 ý của Công văn 6950."))
            else:
                blocks.append(dict(type="para", text="\\textit{\\footnotesize Lưu ý chấm: " + note_clean + "}"))
        if j == 5:
            blocks.append(dict(type="para", text=bang_tien_bo(nhom_ten, grp)))
            blocks.append(dict(type="para", text=bang_theo_doi(la_on)))
        stages.append(dict(kind=KIND[j - 1], number=j, title=ti, blocks=blocks))

    tit = f"Ma trận đề và đáp án chi tiết — {ten_ngan.title()}"
    return dict(slug=slug_mt, title=tit, eyebrow="TÀI LIỆU GIÁO VIÊN • LỚP 9 • " + ten_ngan, grade_label="Lớp 9", class_tier="", theme="de_thi", trinh_bay="thoang", stages=stages)


def main():
    data = {}
    for k in META:
        f = XONG / f"de9-6950-{k}.json"
        assert f.exists(), f"Thiếu {f}"
        data[k] = json.loads(f.read_text(encoding="utf-8"))["ket_qua"]

    on_grp = {k: data[k] for k in ("on1", "on2", "on3")}
    ct_grp = {k: data[k] for k in ("ct1", "ct2", "ct3")}
    kiem_nguon(on_grp)
    kiem_nguon(ct_grp)
    print("✓ Kiểm tra rải nguồn 6 đề Lớp 9 (CV 6950) đạt chuẩn!")

    OUT.mkdir(parents=True, exist_ok=True)
    for k, D in data.items():
        nhom_ten = "ÔN" if k.startswith("on") else "CT"
        grp = list((on_grp if k.startswith("on") else ct_grp).values())
        de = de_json(k, D)
        mt = mt_json(k, D, nhom_ten, grp)
        (OUT / f"{de['slug']}.json").write_text(json.dumps(de, ensure_ascii=False, indent=1), encoding="utf-8")
        (OUT / f"{mt['slug']}.json").write_text(json.dumps(mt, ensure_ascii=False, indent=1), encoding="utf-8")
        phut = sum(float(r["phut"]) for r in D["mt"])
        print(f"✓ {k}: 11 ý, {int(round(phut))}′ → {de['slug']}.json")

    # Vá bố cục cho hết khoảng trắng giữa trang (Thầy 08/12/2026)
    import ck1_lop9_6950_lay_trang
    ck1_lop9_6950_lay_trang.main()


if __name__ == "__main__":
    main()
