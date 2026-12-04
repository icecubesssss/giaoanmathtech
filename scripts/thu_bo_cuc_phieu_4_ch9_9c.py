"""Thử phương án bố cục phiếu 4 ch.IX 9C trên BẢN SAO seed (ghi vào storage/preview/) rồi đo trang.
  .venv/bin/python scripts/thu_bo_cuc_phieu_4_ch9_9c.py A B ...
A: Bài 2 hình bên phải (pos ben)
B: hộp Nhắc lại chuyển sang đầu Luyện tập 2 (ngay trước Mạch 2 dùng nó)
C: rút đoạn Đích còn 1 câu (bỏ dòng Mạch 1/Mạch 2 vì đã có tiêu đề mạch)
D: Bài 1 lên trước Ví dụ 1
"""
import json, subprocess, sys
from pathlib import Path

G = Path(__file__).resolve().parent
TAM = G.parent / "storage" / "preview" / "do-trang"
J = "inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-09-duong-tron-ngoai-tiep-va-noi-tiep/phieu-4-tu-giac-noi-tiep.json"
d = json.load(open(J))
st = d["stages"]
pa = set(sys.argv[1:])
if "A" in pa:
    b2 = st[2]["blocks"][5]; assert b2["label"] == "Bài 2."
    b2["figure"]["pos"] = "ben"; b2["figure"].pop("width", None)
if "C" in pa:
    p = st[2]["blocks"][0]; assert p["text"].startswith("\\textbf{Đích của buổi học:}")
    p["text"] = p["text"].split("[[br]]")[0]
if "D" in pa:
    bl = st[2]["blocks"]; assert bl[3]["label"] == "Bài 1."
    bl.insert(2, bl.pop(3))
if "B" in pa:
    nl = st[0]["blocks"].pop(1); assert "Nhắc lại" in nl["text"]
    st[3]["blocks"].insert(1, nl)          # sau tiêu đề Mạch 2, trước Bài 3
for k, w in (("E", (0.60, 0.38, "3.8cm")), ("F", (0.62, 0.36, "3.4cm"))):
    if k in pa:
        v = st[3]["blocks"][2]; assert "Ví dụ 3" in v["text"]
        v["text"] = (v["text"].replace("\\begin{minipage}[t]{0.55\\linewidth}", "\\begin{minipage}[t]{%.2f\\linewidth}" % w[0])
                     .replace("\\begin{minipage}[t]{0.42\\linewidth}", "\\begin{minipage}[t]{%.2f\\linewidth}" % w[1])
                     .replace("max totalheight=4.6cm", "max totalheight=" + w[2]))
if "G" in pa:   # Ví dụ 3 (trang 5 dư chỗ): phóng hình theo bề ngang cột, trần 5,2cm
    v = st[3]["blocks"][2]; assert v["text"].count("max width=\\linewidth,max totalheight=4.6cm") == 1
    v["text"] = v["text"].replace("max width=\\linewidth,max totalheight=4.6cm", "width=\\linewidth,max totalheight=5.2cm")
if "H" in pa:   # Bài 2 (trang 4 dư chỗ): hình 0,55 bề ngang
    st[2]["blocks"][5]["figure"]["width"] = "0.55"
for k in [x for x in pa if x.startswith("g")]:   # gN: Ví dụ 3 phóng hình, trần N/10 cm
    v = st[3]["blocks"][2]
    v["text"] = v["text"].replace("max width=\\linewidth,max totalheight=4.6cm", "width=\\linewidth,max totalheight=%.1fcm" % (int(k[1:]) / 10))
if "M" in pa:   # Ví dụ 3: gộp dòng lời giải
    v = st[3]["blocks"][2]
    for x in ("$.[[br]]$\\Rightarrow \\widehat{BEF}", "(cát tuyến $BP$).[[br]]Vậy"):
        assert v["text"].count(x) == 1, x
    v["text"] = (v["text"].replace("$.[[br]]$\\Rightarrow \\widehat{BEF}", "$, suy ra $\\widehat{BEF}")
                 .replace("(cát tuyến $BP$).[[br]]Vậy", "(cát tuyến $BP$), vậy"))
if "N" in pa:   # Ví dụ 3: bỏ dòng trắng thừa — lời giải sát hình, bỏ \\smallskip
    v = st[3]["blocks"][2]
    assert v["text"].count("\\end{minipage}\\par\\smallskip") == 1
    v["text"] = v["text"].replace("\\end{minipage}\\par\\smallskip", "\\end{minipage}\\par")
for k in [x for x in pa if x.startswith("b3w")]:   # b3wNN: Bài 3 cột hình 0,NN
    st[3]["blocks"][1]["figure"]["width"] = "0." + k[3:]
for k in [x for x in pa if x.startswith("b2w")]:   # b2wNN: Bài 2 hình bên, cột 0,NN
    f = st[2]["blocks"][5]["figure"]; f["pos"] = "ben"; f["width"] = "0." + k[3:]
for k in [x for x in pa if x.startswith("v3c")]:   # v3cNN: Ví dụ 3 trần hình NN/10 cm
    v = st[3]["blocks"][2]
    v["text"] = v["text"].replace("width=\\linewidth,max totalheight=5.2cm", "width=\\linewidth,max totalheight=%.1fcm" % (int(k[3:]) / 10))
out = TAM / "thu.json"
out.parent.mkdir(exist_ok=True)
json.dump(d, open(out, "w"), ensure_ascii=False, indent=1)
r = subprocess.run([sys.executable, str(G / "do_trang_phieu.py"), str(out)], capture_output=True, text=True)
print("PA", "".join(sorted(pa)) or "-", "\n" + "\n".join(l for l in r.stdout.splitlines() if "trang" in l))
if r.returncode:
    print(r.stderr[-1500:])
