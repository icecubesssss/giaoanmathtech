#!/usr/bin/env python3
"""Sửa 6 đề CK1 Toán 9 (+ 6 ma trận) theo nhận xét duyệt 18/12/2026, từ kết quả Gemini
storage/gemini/xong/l9nx-<de>.json (việc sinh bởi scripts/gemini/viec_l9nx_ck1_1812.py).

Chỉ THAY Bài I, II, III (và Bài V của đề chính thức 1) trong seed đang có; Bài IV, V còn lại
giữ nguyên (seed đã sửa tay, KHÔNG chạy lại de_ck1_lop9_6950.py). Sau đó dựng lại bảng ma trận,
tổng hợp mức độ, bảng bẫy, bản đồ dạng, phiếu theo dõi; cuối cùng vá bố cục bằng
ck1_lop9_6950_lay_trang (idempotent).

Khung mới: I 2,0 (0,5/1,0/0,5) · II 3,0 (1a PT 0,5 · 1b BPT 0,5 · 2a lập PT 1,0 · 2b lập hệ 1,0)
· III 1,5 (1,0/0,5) · IV 3,0 · V 0,5.

    .venv/bin/python scripts/ck1_lop9_sua_nx_1812.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ck1_lop9_6950_lay_trang as lay  # noqa: E402
from de_ck1_lop9_6950 import QUAN, bang_bay, bang_muc, d, _ngan_nd  # noqa: E402

XONG = ROOT / "storage/gemini/xong"
SEED = ROOT / "inputs/seeds/lop-9/de-on-tap-cuoi-ki-1"
BR = " [[br]] "

QUAN = dict(QUAN)
QUAN.update({
    "Trường Marie Curie (25–26)": "Nam Từ Liêm",
    "THCS Nhật Tân (24–25)": "Tây Hồ",
    "THCS Ngô Gia Tự (25–26)": "Long Biên",
    "Trường Tạ Quang Bửu (25–26)": "Hai Bà Trưng",
    "Phòng GD Chương Mỹ (24–25)": "Chương Mỹ",
    "THCS Nguyễn Trường Tộ (25–26)": "Đống Đa",
    "Phòng GD Hà Đông (24–25)": "Hà Đông",
    "THCS Ngọc Thụy (25–26)": "Long Biên",
    "THCS Chu Văn An (24–25)": "Tây Hồ",
    "Phòng GD Đông Anh (24–25)": "Đông Anh",
    "Phòng GD Quốc Oai (24–25)": "Quốc Oai",
    "THCS Ái Mộ (25–26)": "Long Biên",
    "THCS Đức Giang (25–26)": "Long Biên",
    "Phòng GD Thanh Trì (24–25)": "Thanh Trì",
    "THCS Ngô Sĩ Liên (24–25)": "Hoàn Kiếm",
    "THCS Xuân La (24–25)": "Tây Hồ",
    "THCS Thái Thịnh (25–26)": "Đống Đa",
})

DE = {
    "ct1": ("de-kiem-tra-cuoi-ki-1-chinh-thuc-so-1", "ma-tran-va-dap-an-ck1-chinh-thuc-so-1", "ĐỀ CHÍNH THỨC 1"),
    "ct2": ("de-kiem-tra-cuoi-ki-1-chinh-thuc-so-2", "ma-tran-va-dap-an-ck1-chinh-thuc-so-2", "ĐỀ CHÍNH THỨC 2"),
    "ct3": ("de-kiem-tra-cuoi-ki-1-chinh-thuc-so-3", "ma-tran-va-dap-an-ck1-chinh-thuc-so-3", "ĐỀ CHÍNH THỨC 3"),
    "on1": ("de-on-tap-cuoi-ki-1-so-1", "ma-tran-va-dap-an-on-tap-ck1-so-1", "ĐỀ ÔN TẬP SỐ 1"),
    "on2": ("de-on-tap-cuoi-ki-1-so-2", "ma-tran-va-dap-an-on-tap-ck1-so-2", "ĐỀ ÔN TẬP SỐ 2"),
    "on3": ("de-on-tap-cuoi-ki-1-so-3", "ma-tran-va-dap-an-on-tap-ck1-so-3", "ĐỀ ÔN TẬP SỐ 3"),
}
MA = ["I1", "I2", "I3", "II1a", "II1b", "II2a", "II2b", "III1", "III2", "IV1", "IV2", "IV3", "V"]
DIEM = dict(I1=0.5, I2=1.0, I3=0.5, II1a=0.5, II1b=0.5, II2a=1.0, II2b=1.0, III1=1.0, III2=0.5, V=0.5)

# Hình Bài V đề chính thức 1 (nguyên văn Dịch Vọng): tấm tôn phẳng bề ngang 60 cm, hai đường
# gập (nét đứt) chạy dọc theo chiều dài ⇒ máng có mặt cắt ngang hình chữ nhật.
TIKZ_V_CT1 = r"""\begin{tikzpicture}[line width=0.8pt,scale=0.9]
  \fill[gray!12] (0,0)--(2.4,0)--(3.6,1.1)--(1.2,1.1)--cycle;
  \draw (0,0)--(2.4,0)--(3.6,1.1)--(1.2,1.1)--cycle;
  \draw[dashed,line width=0.6pt] (0.6,0)--(1.8,1.1);
  \draw[dashed,line width=0.6pt] (1.8,0)--(3.0,1.1);
  \draw[<->,line width=0.55pt] (0,-0.28)--(2.4,-0.28) node[midway,below=-1pt] {\scriptsize $60\text{ cm}$};
  \node[font=\scriptsize,align=center] at (1.8,1.55) {đường gập (nét đứt)};
  \draw[->,line width=0.9pt] (3.75,0.55)--(4.45,0.55);
  \fill[blue!10] (4.9,0)--(6.1,0)--(6.1,0.7)--(4.9,0.7)--cycle;
  \draw[line width=0.5pt,gray!80] (4.9,0)--(6.4,0.8);
  \draw[dashed,gray!70,line width=0.55pt] (6.4,0.8)--(7.6,0.8);
  \draw (4.9,0.7)--(4.9,0)--(6.1,0)--(6.1,0.7);
  \draw (4.9,0.7)--(6.4,1.5)--(6.4,0.8);
  \draw (6.1,0.7)--(7.6,1.5)--(7.6,0.8)--(6.1,0);
  \node[font=\scriptsize] at (5.5,-0.3) {mặt cắt ngang};
\end{tikzpicture}"""

LEFT = "\\begin{minipage}[t]{0.70\\linewidth}\\vspace{0pt}"
RIGHT = "\\end{minipage}\\hfill\\begin{minipage}[t]{0.27\\linewidth}\\vspace{0pt}\\centering\\adjustbox{max width=\\linewidth, max height=3.6cm}{"


def canh_hinh(chu, tikz):
    """Chữ 70% bên trái, hình 27% bên phải."""
    return "\\noindent" + LEFT + chu + RIGHT + tikz + "}\\end{minipage}"


def stmt_bai3(R):
    b = R["bai3"]
    head = "\\textbf{(1,5 điểm)}"
    dan, y1, y2 = b["dan"].strip(), b["y1"].strip(), b["y2"].strip()
    dan = re.sub(r"^\\textbf\{\(1,5 điểm\)\}\s*", "", dan)
    t1, t2 = b["tikz_1"].strip(), b["tikz_2"].strip()
    s = head
    if dan and len(dan) > 150:  # câu dẫn dài chảy ngoài, chỉ ý 1) đứng cạnh hình
        s += " " + dan + " \\par\\nopagebreak"
        trai1 = y1
    else:
        s += " \\par\\nopagebreak"
        trai1 = (dan + BR + y1) if dan else y1
    s += canh_hinh(trai1, t1) if t1 else "\\noindent " + trai1
    s += "\\par "
    s += canh_hinh(y2, t2) if t2 else y2
    return s


def kiem(R, k):
    assert len(R["mt"]) == 13, (k, len(R["mt"]))
    ma = [r["ma"] for r in R["mt"]]
    assert ma == MA, (k, ma)
    tong = sum(float(r["diem"]) for r in R["mt"])
    assert abs(tong - 10) < 1e-9, (k, tong)
    for r in R["mt"]:
        if r["ma"] in DIEM:
            assert abs(float(r["diem"]) - DIEM[r["ma"]]) < 1e-9, (k, r["ma"], r["diem"])
    phut = sum(float(r["phut"]) for r in R["mt"])
    assert phut <= 90, (k, phut)
    for txt in [R["bai1"]["statement"], *R["bai1"]["dap_an"], R["bai2"]["statement"], *R["bai2"]["dap_an"],
                R["bai3"]["y1"], R["bai3"]["y2"], *R["bai3"]["dap_an"]]:
        assert "\\Leftrightarrow" not in txt and "⇔" not in txt, (k, txt[:80])
    # tổng mốc từng ý
    for nhom, diems in (("bai1", [0.5, 1.0, 0.5]), ("bai2", [0.5, 0.5, 1.0, 1.0]), ("bai3", [1.0, 0.5])):
        for s, dm in zip(R[nhom]["dap_an"], diems):
            moc = sum(float(x.replace(",", ".")) for x in re.findall(r"\\textit\{\(([0-9,]+)đ\)\}", s))
            assert abs(moc - dm) < 1e-9, (k, nhom, dm, moc, s[:60])


def quan_cua(ng):
    ng = ng.strip()
    if ng in QUAN:
        return QUAN[ng]
    s2 = re.sub(r"\s*\((mở rộng|phát triển).*?\)", "", ng).strip()
    if s2 in QUAN:
        return QUAN[s2]
    raise KeyError(f"chưa map quận: {ng!r}")


def bang_mt(rows):
    s = ("\\vspace{-4pt}\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{0.96}\\setlength{\\tabcolsep}{3.5pt}\n"
         "\\begin{tabular}{|c|p{5.4cm}|c|c|c|c|p{3.4cm}|}\n\\hline\n"
         "\\textbf{Câu} & \\textbf{Nội dung kiến thức, kĩ năng} & \\textbf{Chương} & \\textbf{Mức} & \\textbf{Điểm} & \\textbf{Phút} & \\textbf{Nguồn đề} \\\\ \\hline\n")
    td = tp = 0.0
    for r in rows:
        ng = r["nguon"].replace("&", "\\&")
        nd = r["nd"].replace("\\&", "&").replace("&", "\\&")
        s += f"{r['ma']} & {nd} & {r['chu_de']} & {r['muc']} & {d(r['diem'])} & {int(round(float(r['phut'])))} & {ng} \\\\ \\hline\n"
        td += float(r["diem"])
        tp += float(r["phut"])
    s += f"\\multicolumn{{4}}{{|c|}}{{\\textbf{{TỔNG CỘNG}}}} & \\textbf{{{d(td)}}} & \\textbf{{{int(round(tp))}}} & \\\\ \\hline\n"
    return s + "\\end{tabular}\\end{center}", tp


def ban_do(la_on, grp):
    tieu = "BẢN ĐỒ DẠNG BÀI QUA 3 ĐỀ ÔN TẬP" if la_on else "BẢN ĐỒ DẠNG BÀI QUA 3 ĐỀ KIỂM TRA CHÍNH THỨC"
    cols = ["Đề ôn tập số 1", "Đề ôn tập số 2", "Đề ôn tập số 3"] if la_on else ["Đề chính thức 1", "Đề chính thức 2", "Đề chính thức 3"]
    s = ("\\begin{center}\\scriptsize\\renewcommand{\\arraystretch}{1.02}\\setlength{\\tabcolsep}{3pt}\n"
         "\\begin{tabular}{|p{2.5cm}|p{4.0cm}|p{4.0cm}|p{4.0cm}|}\n\\hline\n"
         f"\\multicolumn{{4}}{{|l|}}{{\\textbf{{{tieu}}}}} \\\\ \\hline\n"
         "\\textbf{Mạch kiến thức} & " + " & ".join(f"\\textbf{{{c}}}" for c in cols) + " \\\\ \\hline\n")
    nhoms = [("Căn thức \\& câu phụ (2,0đ)", ("I1", "I2", "I3")),
             ("PT, BPT; lập PT, lập hệ (3,0đ)", ("II1a", "II1b", "II2a", "II2b")),
             ("Hình học thực tiễn (1,5đ)", ("III1", "III2")),
             ("Hình học phẳng (3,0đ)", ("IV1", "IV2", "IV3")),
             ("BĐT / GTLN--GTNN (0,5đ)", ("V",))]
    for ten, mas in nhoms:
        cells = []
        for rows in grp:
            by = {r["ma"]: r["nd"].replace("\\&", "&").replace("&", "\\&") for r in rows}
            lim = 40 if len(mas) == 4 else 62
            cells.append("; ".join(f"{m}: {_ngan_nd(by[m], lim)}" for m in mas))
        s += ten + " & " + " & ".join(cells) + " \\\\ \\hline\n"
    return s + "\\end{tabular}\\end{center}"


THEO_DOI = ["Bài I -- Căn thức và câu hỏi phụ (2,0đ)", "Bài II -- PT, BPT; lập PT và lập hệ (3,0đ)",
            "Bài III -- Hình học thực tiễn (1,5đ)", "Bài IV -- Hình học phẳng đường tròn (3,0đ)",
            "Bài V -- Bất đẳng thức / GTLN--GTNN (0,5đ)", "\\textbf{Tổng điểm (10,0đ)}"]


def theo_doi(la_on):
    cols = ["Đề ôn 1", "Đề ôn 2", "Đề ôn 3"] if la_on else ["Đề CT 1", "Đề CT 2", "Đề CT 3"]
    s = ("\\begin{center}\\footnotesize\\renewcommand{\\arraystretch}{1.3}\n\\begin{tabular}{|p{7.2cm}|c|c|c|c|}\n\\hline\n"
         "\\multicolumn{5}{|p{13.2cm}|}{\\textbf{PHIẾU THEO DÕI ĐÁNH GIÁ NĂNG LỰC HỌC SINH} \\newline "
         "\\textit{Ghi điểm từng bài để theo dõi tiến bộ qua 3 đề chuẩn Công văn 6950.}} \\\\ \\hline\n"
         "\\textbf{Bài (điểm tối đa)} & " + " & ".join(f"\\textbf{{{c}}}" for c in cols) + " & \\textbf{Đạt chuẩn?} \\\\ \\hline\n")
    for b in THEO_DOI:
        s += b + " & & & & \\\\ \\hline\n"
    return s + "\\end{tabular}\\end{center}"


def para(t):
    return dict(type="para", text=t)


def note(t):
    return para("\\textit{\\footnotesize Lưu ý chấm: " + re.sub(r"^Lưu ý chấm:\s*", "", t.strip()) + "}")


def sua_de(k, R):
    f = SEED / f"{DE[k][0]}.json"
    D = json.loads(f.read_text(encoding="utf-8"))
    for st in D["stages"]:
        for b in st["blocks"]:
            lb = b.get("label")
            if lb == "Bài I.":
                b["statement"], b["solution"] = R["bai1"]["statement"], BR.join(R["bai1"]["dap_an"])
            elif lb == "Bài II.":
                b["statement"], b["solution"] = R["bai2"]["statement"], BR.join(R["bai2"]["dap_an"])
            elif lb == "Bài III.":
                b["statement"], b["solution"] = stmt_bai3(R), BR.join(R["bai3"]["dap_an"])
            elif lb == "Bài V." and k == "ct1":
                chu = re.sub(r"^\\textbf\{\(0,5 điểm\)\}\s*", "", R["bai5"]["statement"].strip())
                b["statement"] = ("\\textbf{(0,5 điểm)} " + chu + " \\par\\nopagebreak\\vspace{2pt}{\\centering"
                                  "\\adjustbox{max width=0.5\\linewidth}{" + TIKZ_V_CT1 + "}\\par}")
                b["solution"] = R["bai5"]["dap_an"]
    f.write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")


def sua_mt(k, R, grp):
    f = SEED / f"{DE[k][1]}.json"
    M = json.loads(f.read_text(encoding="utf-8"))
    ten = DE[k][2]
    rows = R["mt"]
    s_mt, phut = bang_mt(rows)
    q = Counter()
    for r in rows:
        q[quan_cua(r["nguon"])] += float(r["diem"])
    str_ng = ", ".join(f"{a} ({d(v)}đ - {round(v * 10)}\\%)" for a, v in sorted(q.items(), key=lambda t: -t[1]))
    st0 = M["stages"][0]
    bl = st0["blocks"]
    bl[0] = para(f"\\textbf{{MA TRẬN {ten} -- CUỐI HỌC KÌ I TOÁN 9 (90 PHÚT)}}" + BR
                 + "Chuẩn cấu trúc Công văn 6950/SGDĐT-GDTrH-GDTH (04/12/2026): $5$ câu, Tự luận $100\\%$, thời gian $90$ phút; "
                 "Câu II gồm $2$ ý (ý 1: giải phương trình, bất phương trình; ý 2: giải bài toán bằng cách lập phương trình và lập hệ phương trình)." + BR
                 + f"\\textbf{{Cơ cấu nguồn đề ({len(q)} quận/huyện):}} {str_ng} (đạt chuẩn $\\le 40\\%$ điểm/quận)." + BR + s_mt)
    for i, b in enumerate(bl):
        t = b.get("text", "")
        if "TỔNG HỢP THEO MẠCH" in t:
            bl[i] = para(bang_muc(rows)[0])
        elif "CẨM NANG" in t:
            bl[i] = para(bang_bay(R["bay"]))
    for st in M["stages"][1:]:
        ti = st["title"]
        if ti == "Đáp án Bài I":
            st["blocks"] = [para("\\textbf{BÀI I (2,0 điểm).}"), *[para(a) for a in R["bai1"]["dap_an"]], note(R["bai1"]["note"])]
        elif ti == "Đáp án Bài II":
            st["blocks"] = [para("\\textbf{BÀI II (3,0 điểm).}"), *[para(a) for a in R["bai2"]["dap_an"]], note(R["bai2"]["note"])]
        elif ti == "Đáp án Bài III và Bài IV":
            iv = next(i for i, b in enumerate(st["blocks"]) if b.get("text", "").startswith("\\textbf{BÀI IV"))
            b3 = R["bai3"]
            moi = [para("\\textbf{BÀI III (1,5 điểm).}")]
            if b3["tikz_1"].strip():
                moi.append(dict(type="figure", tikz=b3["tikz_1"], width="0.38\\linewidth", caption="Minh hoạ Bài III" + (" ý 1)" if b3["tikz_2"].strip() else "")))
            moi.append(para(b3["dap_an"][0]))
            if b3["tikz_2"].strip():
                moi.append(dict(type="figure", tikz=b3["tikz_2"], width="0.38\\linewidth", caption="Minh hoạ Bài III ý 2)"))
            moi += [para(b3["dap_an"][1]), note(b3["note"])]
            st["blocks"] = moi + st["blocks"][iv:]
        elif ti.startswith("Đáp án Bài V"):
            nb = []
            for b in st["blocks"]:
                t = b.get("text", "")
                if k == "ct1" and t.startswith("\\vspace{-6pt}\\textbf{BÀI V"):
                    body = re.sub(r"^\\textbf\{\(0,5đ\)\}\s*(\[\[br\]\]\s*)?", "", R["bai5"]["dap_an"].strip())
                    nb.append(dict(type="figure", tikz=TIKZ_V_CT1, width="0.5\\linewidth", caption="Minh hoạ Bài V"))
                    nb.append(para("\\textbf{BÀI V (0,5 điểm).} [[br]] " + body))
                    continue
                if k == "ct1" and b["type"] == "figure":
                    continue  # hình cũ (nếu chạy lại)
                if k == "ct1" and "Tổng: 10,0 điểm" in t:
                    nb.append(para("\\textit{\\footnotesize Lưu ý chấm: " + re.sub(r"^Lưu ý chấm:\s*", "", R["bai5"]["note"].strip())
                                   + "} [[br]] \\textbf{Tổng: 10,0 điểm.}"))
                    continue
                if "Tổng: 10,0 điểm" in t:
                    t = t.replace(" Đề bám sát 100\\% cấu trúc 5 câu -- 11 ý của Công văn 6950.", "")
                    b = para(t)
                if "BẢN ĐỒ DẠNG" in t:
                    b = para(ban_do(k.startswith("on"), grp))
                if "PHIẾU THEO DÕI" in t:
                    b = para(theo_doi(k.startswith("on")))
                nb.append(b)
            st["blocks"] = nb
    f.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
    return phut, dict(q)


def kiem_bo(qs, ten):
    tq, tt = Counter(), Counter()
    for k, (rows, q) in qs.items():
        assert len(q) >= 4, (k, q)
        assert max(q.values()) <= 4.0 + 1e-9, (k, q)
        for r in rows:
            tq[quan_cua(r["nguon"])] += float(r["diem"])
            tt[re.sub(r"\s*\((mở rộng|phát triển).*?\)", "", r["nguon"]).strip()] += float(r["diem"])
    print(f"  bộ {ten}: quận nhiều nhất {tq.most_common(2)}, trường nhiều nhất {tt.most_common(2)}")
    assert max(tq.values()) <= 7.5 + 1e-9, (ten, tq)
    assert max(tt.values()) <= 4.5 + 1e-9, (ten, tt)


def main():
    R = {}
    for k in DE:
        R[k] = json.loads((XONG / f"l9nx-{k}.json").read_text(encoding="utf-8"))["ket_qua"]
        kiem(R[k], k)
    qs = {}
    for nhom in (("ct1", "ct2", "ct3"), ("on1", "on2", "on3")):
        grp = [R[k]["mt"] for k in nhom]
        for k in nhom:
            sua_de(k, R[k])
            phut, q = sua_mt(k, R[k], grp)
            qs[k] = (R[k]["mt"], q)
            print(f"✓ {k}: {int(round(phut))}′, quận {q}")
    kiem_bo({k: qs[k] for k in ("ct1", "ct2", "ct3")}, "chính thức")
    kiem_bo({k: qs[k] for k in ("on1", "on2", "on3")}, "ôn tập")
    for k in DE:
        for slug in DE[k][:2]:
            lay.vá(SEED / f"{slug}.json")
    print("✓ vá bố cục 12 seed")


if __name__ == "__main__":
    main()
