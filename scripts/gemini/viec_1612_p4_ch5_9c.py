#!/usr/bin/env python3
"""Giao Gemini viết CHỮ phiếu 4 ch.V Hình 9C (đẳng thức tích, hai góc bằng nhau bằng đồng dạng) — 16/12/2026.

  p4ch5-1612-a : KTBC, nhắc lại, thẻ lý thuyết, bẫy, đích, ghi chú GV, sơ đồ tư duy, 3 ví dụ điền khuyết
  p4ch5-1612-b : lời giải Bài 1–12
  python3 scripts/gemini/viec_1612_p4_ch5_9c.py
  python3 scripts/gemini/tho.py --tien-to p4ch5-1612- --song-song 2
Sửa: --sua sua1 "Bài 5.,Ví dụ 2" "yêu cầu sửa"
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from scripts.dung_phieu_4_ch5_9c import BAI, VIDU  # noqa: E402

MODEL = "gemini-4-hydrogen-medium"
CHUNG = r'''Bạn viết CHỮ cho một phiếu Hình học lớp 9 (lớp học sinh yếu, tầng C), chương V Đường tròn, phiếu 4 "Chứng minh đẳng thức tích và hai góc bằng nhau bằng tam giác đồng dạng". KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (bắt buộc, HS chép lời giải mẫu đi thi)
- Mỗi bước MỘT dòng, các dòng nối bằng [[br]]; mỗi dòng tối đa một dấu $\Rightarrow$; dòng cuối bắt đầu bằng "Vậy …" và nêu đủ điều phải chứng minh.
- Nhịp một lần chứng minh đồng dạng, mỗi ý MỘT dòng, đúng thứ tự này:
  Xét $\triangle OHA$ và $\triangle OAM$ có:[[br]]$\widehat{OHA} = \widehat{OAM} = 90^\circ$ (chứng minh trên)[[br]]$\widehat{AOM}$ là góc chung[[br]]$\Rightarrow \triangle OHA \backsim \triangle OAM$ (g.g)[[br]]$\Rightarrow \dfrac{OH}{OA} = \dfrac{OA}{OM}$ (tỉ số các cạnh tương ứng)[[br]]$\Rightarrow OA^2 = OH \cdot OM$.
- Nêu căn cứ của góc vuông TRƯỚC khi xét tam giác: tiếp tuyến vuông góc với bán kính tại tiếp điểm; đường cao; giả thiết vuông góc.
- Góc vuông khi có đường kính: viết đủ "$\triangle ACD$ có $CO$ là đường trung tuyến ($O$ là trung điểm của $AD$) và $CO = \dfrac{AD}{2}$ (bán kính bằng nửa đường kính)" rồi dòng sau "$\Rightarrow \triangle ACD$ vuông tại $C$". 
- Đồng dạng c.g.c: nêu hai tỉ số bằng nhau trước, rồi góc xen giữa hai cạnh đó, rồi "(c.g.c)".
- CẤM dùng: góc nội tiếp, tứ giác nội tiếp, hệ thức lượng viết thẳng không chứng minh, dấu $\Leftrightarrow$, "Do đó", "Mặt khác", "Suy ra", "suy ra", "Như vậy", "Dễ thấy", "Ta thấy", văn nói, chữ IN HOA để nhấn.
- THỨ TỰ ĐỈNH của các cặp tam giác trong phần "Dàn ý đúng" đã kiểm bằng máy: GIỮ NGUYÊN thứ tự đỉnh và tỉ số, không tự đổi. Thấy sai thì ghi vào "ghi_chu".
- LaTeX: góc $\widehat{ABC}$, tam giác $\triangle ABC$, đồng dạng $\backsim$, nhân $\cdot$, phân số $\dfrac{a}{b}$. Mọi tên điểm nằm trong $…$. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi).
- Không ghi chữ "Lời giải" ở đầu, không bắt đầu bằng [[br]], không viết [[nguon:…]], không để dòng nháp. Viết xong tự đọc lại từng dòng: mỗi dấu $\Rightarrow$ có căn cứ ở dòng trên, tỉ số đúng thứ tự đỉnh.
'''
BAI_YC = r'''
## Việc: viết "solution" (in ở Sổ tay giáo viên) cho từng bài dưới đây, đủ mọi bước trong dàn ý
Bài 2: hai dòng đầu là "\textbf{Giả thiết:} …" và "\textbf{Kết luận:} …", dòng ba "\textbf{Chứng minh:}". Bài 9: mỗi ý một dòng, bắt đầu "a) ", "b) ", rồi dòng "Vậy …".

{DS}
## Đầu ra JSON
{"bai":[{"label":"Bài N.","solution":"…"}, … đủ mọi bài, đúng nhãn], "ghi_chu":"nghi ngờ nếu có"}
'''
VD_YC = r'''"vi_du": LỜI GIẢI MẪU ĐIỀN KHUYẾT cho ví dụ dưới đây (không viết lại đề).
- Lời giải đủ mọi bước trong dàn ý; KHOÉT bằng [[fill:đáp án]] ở chỗ phải suy ra: căn cứ (chữ), tên góc, tam giác thứ hai trong cặp, cạnh trong tỉ số, "g.g"/"c.g.c", tích trung gian, và điều kết luận trong dòng "Vậy …". Mỗi ví dụ 12–20 ô, mỗi dòng tối đa 2 ô.
- Ô trong công thức đặt TRONG $…$, đáp án không có dấu $: "$\triangle OHA \backsim [[fill:\triangle OAM]]$", "$\dfrac{OH}{[[fill:OA]]}$". Ô là chữ đặt NGOÀI $…$: "([[fill:tính chất hai tiếp tuyến cắt nhau]])". Đáp án ô không chứa dấu "]", "|" hay "$".
- Không khoét ô mà đáp án in trần ngay dòng dưới.
'''
A_YC = r'''
## Việc 1: "ktbc" — hộp KIỂM TRA BÀI CŨ ôn phiếu trước. Câu dẫn: "Từ điểm $A$ nằm ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB$, $AC$ ($B$, $C$ là hai tiếp điểm), $OA$ cắt $BC$ tại $H$ (xem hình bên)." rồi đúng 3 câu hỏi ngắn, mỗi câu một dòng nối bằng [[br]], bắt đầu "1) ", "2) ", "3) ": 1) vì sao $OA \perp BC$; 2) kể tên các góc vuông đỉnh $B$, $C$, $H$ trên hình; 3) trong tam giác vuông $ABO$, hai góc nhọn $\widehat{BAO}$ và $\widehat{BOA}$ có tổng bằng bao nhiêu. Không ghi đáp án, không xưng hô "em".

## Việc 2: "nhac_lai" — bắt đầu "\textbf{Nhắc lại kiến thức đã học:}" rồi 4 dòng "$\bullet$ …" nối bằng [[br]], mỗi dòng ≤ 110 ký tự: tiếp tuyến vuông góc với bán kính tại tiếp điểm; hai tiếp tuyến cắt nhau tại $M$, tiếp điểm $A$, $B$: $MA = MB$ và $OM \perp AB$ (chứng minh lại trong bài làm); tam giác có đường trung tuyến bằng nửa cạnh tương ứng thì vuông (Toán 8, hình bên); tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ thì $ad = bc$ (Toán 7).

## Việc 3: "the" — đúng 3 thẻ lý thuyết, các dòng nối bằng [[br]], mỗi dòng bắt đầu "$\bullet$ ", ngắn gọn:
1. title "1. Nhận biết hai tam giác đồng dạng": $\triangle ABC \backsim \triangle MNP$ (viết đúng thứ tự đỉnh) thì $\dfrac{AB}{MN} = \dfrac{AC}{MP} = \dfrac{BC}{NP}$ và các góc tương ứng bằng nhau; \textbf{g.g:} hai cặp góc bằng nhau; hai tam giác vuông chỉ cần thêm một cặp góc nhọn bằng nhau; \textbf{c.g.c:} hai cặp cạnh tỉ lệ và góc xen giữa bằng nhau. (4 dòng, cột chữ hẹp)
2. title "DẠNG 1. Chứng minh đẳng thức tích": \textbf{Bước 1 (nháp):} từ $OA^2 = OH \cdot OM$ viết $\dfrac{OH}{OA} = \dfrac{OA}{OM}$ để chọn $\triangle OHA$ và $\triangle OAM$; \textbf{Bước 2:} chỉ ra hai cặp góc bằng nhau, thường là một cặp góc vuông và một góc chung; \textbf{Bước 3:} viết đồng dạng đúng thứ tự đỉnh, lập tỉ số cạnh rồi nhân chéo; \textbf{Hai tích không cùng một cặp tam giác:} chứng minh hai tích cùng bằng một tích hoặc bình phương thứ ba.
3. title "DẠNG 2. Chứng minh hai góc bằng nhau": \textbf{Cách 1:} từ $AM \cdot AB = AN \cdot AC$ viết $\dfrac{AM}{AC} = \dfrac{AN}{AB}$, thêm góc $A$ chung thì $\triangle AMN \backsim \triangle ACB$ (c.g.c), hai góc tương ứng bằng nhau; \textbf{Cách 2:} chỉ ra hai góc cùng phụ với một góc thứ ba.

## Việc 4: "bay" — 3 dòng "$\bullet$ …" nối bằng [[br]], lỗi hay mất điểm: dùng ngay $OH \cdot OM = R^2$ mà không chứng minh hai tam giác đồng dạng; viết sai thứ tự đỉnh tương ứng nên lập sai tỉ số; chứng minh c.g.c mà góc bằng nhau không xen giữa hai cạnh tỉ lệ.

## Việc 5: "dich" — một câu: "\textbf{Đích của buổi học:} Bài 7 --- chứng minh đẳng thức tích $AH^2 = AM \cdot AB$ rồi chứng minh hai góc bằng nhau, dạng câu hình trong đề kiểm tra học kì."

## Việc 6: "gv" — ghi chú giáo viên, mỗi chặng 2–3 câu, có số phút, câu trọn vẹn, không văn nói:
- review (3–5 phút; đáp: $AB = AC$, $OB = OC$ nên $OA$ là trung trực của $BC$; các góc vuông $\widehat{ABO}$, $\widehat{ACO}$ và góc tại $H$; tổng $90^\circ$).
- concept (khoảng 5 phút; thẻ 1 ôn lớp 8, thẻ Dạng 1 và Dạng 2 là phương pháp; nhấn mạnh thứ tự đỉnh tương ứng).
- practice1 (khoảng 10 phút, Bài 1--4 nhận biết, chữa miệng; Bài 1 phục vụ lập tỉ số, Bài 2 cho góc cùng phụ, Bài 3 cho g.g, Bài 4 cho c.g.c).
- practice2 (Ví dụ 1 khoảng 7 phút trước Bài 5, 6; Ví dụ 2 và Ví dụ 3 mỗi ví dụ khoảng 10 phút trước Bài 7; Bài 5, 6 mỗi bài khoảng 15 phút gồm vẽ hình, Bài 7 khoảng 21 phút gồm vẽ hình; HS tự vẽ hình vào vở. Cách tìm tam giác ở Ví dụ 2: $MH$, $MO$ nằm trên $OM$, $MC$, $MD$ nằm trên $MD$ nên phải qua tích trung gian $MA^2$. Cả buổi khoảng 89 phút).
- reflection (sơ đồ tư duy 2 phút; BTVN Bài 8--12 khoảng 40 phút, in phiếu riêng; buổi sau chữa Bài 12 trước).

## Việc 7: "so_do" — "root": "Đẳng thức tích, hai góc bằng nhau"; "branches" đúng 3 nhánh: "Chọn hai tam giác", "Chứng minh đồng dạng", "Kết luận"; mỗi nhánh "children" đúng 2 chuỗi ngắn (≤ 45 ký tự không kể ô), mỗi chuỗi đúng một ô [[blank:1.8cm]]: đưa đẳng thức tích về [[blank:1.8cm]]; hai tích khác cặp tam giác thì qua tích [[blank:1.8cm]]; g.g cần hai cặp [[blank:1.8cm]] bằng nhau; c.g.c cần góc [[blank:1.8cm]] hai cạnh tỉ lệ; lập tỉ số rồi [[blank:1.8cm]]; hai góc [[blank:1.8cm]] thì bằng nhau. "dap_an": "Đáp án sơ đồ tư duy: tỉ số · trung gian · góc · xen giữa · nhân chéo · tương ứng."

## Việc 8: ''' + VD_YC + r'''
{VD}
## Đầu ra JSON
{"ktbc":"…","nhac_lai":"…","the":[{"title":"…","text":"…"}×3],"bay":"…","dich":"…","gv":{"review":"…","concept":"…","practice1":"…","practice2":"…","reflection":"…"},"so_do":{"root":"…","branches":[{"label":"…","children":["…","…"]}×3],"dap_an":"…"},"vi_du":[{"label":"Ví dụ 1","solution":"…"}×3],"ghi_chu":"…"}
'''
S = {"type": "string"}


def ob(**k):
    return {"type": "object", "required": list(k), "properties": k}


def ar(x):
    return {"type": "array", "items": x}


LG = ar(ob(label=S, solution=S))
SA = ob(ktbc=S, nhac_lai=S, the=ar(ob(title=S, text=S)), bay=S, dich=S,
        gv=ob(review=S, concept=S, practice1=S, practice2=S, reflection=S),
        so_do=ob(root=S, branches=ar(ob(label=S, children=ar(S))), dap_an=S), vi_du=LG, ghi_chu=S)


def mo_ta(k):
    n = k.get("nhan") or f"Bài {k['so']}."
    return f"### {n} (mức {k['muc']})\nĐề: {k['de']}\nDàn ý đúng (đã kiểm): {k['y']}\n"


def ghi(ten, prompt, schema):
    id_ = f"p4ch5-1612-{ten}"
    sf = REPO / "scripts/gemini/schema" / f"{id_}.json"
    sf.write_text(json.dumps(schema, ensure_ascii=False, indent=1), encoding="utf-8")
    (REPO / "storage/gemini/hang-doi" / f"{id_}.json").write_text(json.dumps(
        {"id": id_, "model": MODEL, "files": [], "timeout": "1500s", "schema": str(sf.relative_to(REPO)), "prompt": prompt},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print("Đã ghi việc", id_, len(prompt), "ký tự")


def main():
    if "--sua" in sys.argv:
        ten, nhan, yc = sys.argv[sys.argv.index("--sua") + 1:][:3]
        nhan = nhan.split(",")
        bs = [k for k in BAI if f"Bài {k['so']}." in nhan]
        vs = [v for v in VIDU if v["nhan"] in nhan]
        p = CHUNG + "\n## YÊU CẦU SỬA: " + yc + "\n"
        if vs:
            p += VD_YC + "\n".join(map(mo_ta, vs))
        if bs:
            p += "\nViết \"solution\" cho từng bài:\n" + "\n".join(map(mo_ta, bs))
        p += '\n## Đầu ra JSON\n{"bai":[{"label":"Bài N.","solution":"…"}],"vi_du":[{"label":"Ví dụ N","solution":"…"}],"ghi_chu":"…"} (mảng không dùng thì để rỗng)\n'
        ghi(ten, p, ob(bai=LG, vi_du=LG, ghi_chu=S))
        return
    ghi("a", CHUNG + A_YC.replace("{VD}", "\n".join(map(mo_ta, VIDU))), SA)
    ghi("b", CHUNG + BAI_YC.replace("{DS}", "\n".join(map(mo_ta, BAI))), ob(bai=LG, ghi_chu=S))


if __name__ == "__main__":
    main()
