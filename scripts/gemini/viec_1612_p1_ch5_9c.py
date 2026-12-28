#!/usr/bin/env python3
"""Giao Gemini viết CHỮ Phiếu 1 chương V Hình 9C (cung, hình quạt, vành khuyên) — 16/12/2026.

  python3 scripts/gemini/viec_1612_p1_ch5_9c.py
  python3 scripts/gemini/tho.py --tien-to p1ch5-1612- --song-song 2
  python3 scripts/dung_phieu_1_ch5_9c.py --ghi
Việc: a = lý thuyết, mở màn, ghi chú GV, sơ đồ, 4 ví dụ điền khuyết · b = lời giải Bài 1–11 · c = lời giải Bài 12–19.
Sửa: --sua <N> "Bài 5.,Ví dụ 1" "yêu cầu" ⇒ p1ch5-1612-suaN.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_phieu_1_ch5_9c import BAI, VIDU, doc  # noqa: E402

CHUNG = r'''Bạn viết CHỮ cho một phiếu Hình học lớp 9 (lớp HỌC SINH YẾU, tầng C), chương V "Đường tròn", phiếu 1: độ dài cung tròn, diện tích hình quạt tròn, diện tích hình vành khuyên. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (bắt buộc, HS chép lời giải mẫu đi thi)
- Nhịp bài thi: căn cứ ngắn trước, kết quả sau; MỖI bước MỘT dòng, các dòng nối bằng [[br]]; dòng cuối "Vậy …" trả lời đúng câu hỏi, có đơn vị.
- Dòng căn cứ gọi tên đại lượng cần tính: "Độ dài cung $AB$ là:" rồi xuống dòng viết công thức, thay số, kết quả: "$l = \dfrac{n}{180}\pi R = \dfrac{60}{180} \cdot \pi \cdot 1{,}2 = 0{,}4\pi \approx 1{,}256$ (m)."
- Công thức đúng của SGK Kết nối tri thức: $C = \pi d = 2\pi R$; $S = \pi R^2$; $l = \dfrac{n}{180}\pi R$; $S_q = \dfrac{n}{360}\pi R^2$; $S_v = \pi(R^2 - r^2)$.
- Giữ $\pi$ ở các bước trung gian, dùng dấu "="; chỉ làm tròn MỘT lần ở kết quả cuối và chỉ ở đó dùng $\approx$. Không viết $3{,}14$ vào phép tính.
- Đơn vị để ngoài công thức, trong ngoặc: "(cm)", "(cm$^2$)"; ở câu "Vậy" viết "khoảng $31{,}4$ cm".
- Không dùng dấu $\Leftrightarrow$; không văn nói; không chữ IN HOA để nhấn; không dùng "Do đó", "Mặt khác", "Như vậy", "Suy ra", "suy ra"; không giải thích dài dòng.
- LaTeX: phân số $\dfrac{a}{b}$, số thập phân $0{,}5$, góc $\widehat{AOB}$, phần trăm $30\%$ viết \% (escape \% \& \#), nhân là \cdot. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi).
- Đáp số trong khung ĐÃ kiểm bằng máy, GIỮ ĐÚNG. Tự tính lại từng bước; thấy khung sai thì ghi vào "ghi_chu", không tự đổi.
- Không ghi chữ "Lời giải" ở đầu, không bắt đầu bằng [[br]], không viết [[nguon:…]], không để dòng nháp, không nhắc tới hình vẽ.
- TRƯỚC KHI TRẢ: đọc lại từng lời giải, tính lại từng số, soát chính tả tiếng Việt có dấu.
'''

BAI_YC = r'''
## Việc: viết "solution" (lời giải in ở đáp án giáo viên) cho từng bài dưới đây
- Bài trắc nghiệm (có A, B, C, D): 1 đến 2 dòng giải thích ngắn, dòng cuối "Vậy chọn X."
- Bài nhận biết: 2 đến 4 dòng. Bài thông hiểu: lời giải đủ như bài thi; bài có ý a), b) thì mỗi ý bắt đầu bằng "a) ", "b) " ở đầu dòng và có câu "Vậy …" riêng.
- Theo đúng hướng làm ghi ở "Cách làm và đáp số".

## Các bài
{DS}

## Đầu ra JSON
{"bai":[{"label":"Bài N.","solution":"…"}, … đủ mọi bài ở trên, đúng nhãn], "ghi_chu":"nghi ngờ nếu có, không thì rỗng"}
'''

A_YC = r'''
## Việc 1: "the" — đúng 5 thẻ lý thuyết, mỗi thẻ 3 đến 5 dòng ngắn, các dòng nối bằng [[br]], mỗi dòng mở bằng "$\bullet$\; ". Mỗi thẻ đứng bên trái một hình có sẵn (ghi dưới đây), chữ khớp tên điểm của hình. Bám SGK Toán 9 KNTT tập 1 (Bài 13, 14, 15).
1. title "1. Đường tròn" (hình: đường tròn tâm $O$ bán kính $R$, bán kính $OM$, đường kính $AB$, dây $CD$ không qua tâm). Nội dung: đường tròn $(O; R)$ gồm tất cả các điểm cách $O$ một khoảng bằng $R$; điểm $M$ nằm trên đường tròn nếu $OM = R$, nằm trong nếu $OM < R$, nằm ngoài nếu $OM > R$; dây là đoạn thẳng nối hai điểm của đường tròn, ví dụ $CD$; đường kính là dây đi qua tâm, $AB = 2R$, đường kính là dây lớn nhất.
2. title "2. Góc ở tâm. Số đo cung" (hình: góc ở tâm $\widehat{AOB} = n^\circ$, cung nhỏ $AmB$ tô đậm, cung lớn $AnB$). Nội dung: góc ở tâm là góc có đỉnh trùng với tâm của đường tròn; số đo cung nhỏ bằng số đo góc ở tâm chắn cung đó: sđ $\wideparen{AmB} = \widehat{AOB}$; số đo cung lớn bằng $360^\circ$ trừ số đo cung nhỏ có chung hai mút; nửa đường tròn có số đo $180^\circ$, cả đường tròn $360^\circ$. (viết "sđ" ngoài $…$)
3. title "3. Độ dài đường tròn. Độ dài cung tròn" (hình: cung $AB$ có số đo $n^\circ$, độ dài $l$, bán kính $R$). Nội dung: độ dài đường tròn (chu vi hình tròn) $C = 2\pi R = \pi d$, $d$ là đường kính; độ dài cung $n^\circ$: $l = \dfrac{n}{180}\pi R$; nhận xét: cung $n^\circ$ dài bằng $\dfrac{n}{360}$ độ dài cả đường tròn, $l = \dfrac{n}{360} \cdot C$.
4. title "4. Diện tích hình quạt tròn" (hình: hình quạt $OAB$ tô màu). Nội dung: diện tích hình tròn $S = \pi R^2$; hình quạt tròn là phần hình tròn giới hạn bởi một cung tròn và hai bán kính đi qua hai đầu mút của cung đó; diện tích hình quạt ứng với cung $n^\circ$: $S_q = \dfrac{n}{360}\pi R^2$.
5. title "5. Diện tích hình vành khuyên" (hình: hai đường tròn đồng tâm bán kính $R$, $r$, phần giữa tô màu). Nội dung: hình vành khuyên (còn gọi là hình vành khăn) là phần nằm giữa hai đường tròn có cùng tâm và bán kính khác nhau; diện tích $S_v = \pi(R^2 - r^2)$ với $R > r$; phần giữa rộng $a$ thì $R = r + a$, $r = R - a$.

## Việc 2: "meo" — hộp "Bẫy mất điểm cần tránh", đúng 4 dòng ngắn nối bằng [[br]], mở bằng "$\bullet$\; ": đề cho đường kính thì chia đôi để có bán kính trước khi thay số; $\pi(R^2 - r^2)$ khác $\pi(R - r)^2$; hàng rào quanh hình quạt gồm cung và hai bán kính; giữ $\pi$ ở bước trung gian, làm tròn một lần ở kết quả cuối, ghi đủ đơn vị.

## Việc 3: "mo_man" — hộp MỞ MÀN THỰC TẾ (3–5 phút). Câu gốc SGK Toán 9 Chân trời sáng tạo tập 1 trang 99, GIỮ NGUYÊN Ý: "Ta có thể tính diện tích của miếng bánh pizza theo góc ở tâm và bán kính của ổ bánh hay không?" Hình bên: ổ bánh tròn cắt thành $8$ miếng bằng nhau qua tâm, một miếng tô màu. Viết: một câu dẫn (Một ổ bánh pizza hình tròn được cắt thành $8$ miếng bằng nhau như hình bên.), hai câu hỏi ngắn 1), 2) mỗi câu một dòng: mỗi miếng bánh bằng mấy phần của cả ổ bánh? góc ở đỉnh của mỗi miếng bánh bằng bao nhiêu độ?; dòng 3) là câu gốc SGK. Không ghi đáp số, không nêu tên "hình quạt tròn".

## Việc 4: "so_do" — sơ đồ tư duy điền khuyết cuối buổi: root "ĐƯỜNG TRÒN $(O; R)$", đúng 3 branches, label "Độ dài", "Diện tích", "Khi làm bài"; mỗi nhánh 2 đến 3 children ngắn (dưới 45 ký tự), mỗi nhánh có 1 đến 2 ô trống viết [[blank:1.6cm]] đặt NGOÀI dấu $…$. Ví dụ children: "Cả đường tròn: $C =$ [[blank:1.6cm]]", "Cung $n^\circ$: $l =$ [[blank:1.6cm]]", "Hình quạt: $S_q =$ [[blank:1.6cm]]", "Vành khuyên: $S_v =$ [[blank:1.6cm]]", "Đề cho đường kính: [[blank:1.6cm]] để có $R$", "Làm tròn ở [[blank:1.6cm]]". "dap_an": một dòng liệt kê đáp án các ô theo đúng thứ tự, mở bằng "Đáp án sơ đồ tư duy: ", các đáp án cách nhau bằng " · ".

## Việc 5: "gv" — ghi chú giáo viên, mỗi chặng 2 đến 4 câu, không văn nói, không chữ IN HOA để nhấn:
- "review": khoảng 4 phút; đáp số 1) $\dfrac{1}{8}$; 2) $360^\circ : 8 = 45^\circ$; 3) có, diện tích miếng bánh bằng $\dfrac{45}{360}$ diện tích cả ổ bánh; từ đó dẫn vào công thức.
- "concept": khoảng 8 phút; thẻ 1 và 2 nhắc nhanh (vị trí của điểm, dây, góc ở tâm, số đo cung chỉ học ở đây); thẻ 3, 4, 5 cho HS ghi công thức; nhấn cung và hình quạt đều bằng $\dfrac{n}{360}$ của cả đường tròn, cả hình tròn.
- "practice1": khoảng 20 phút; HS làm nhanh Bài 1 đến Bài 8, mỗi bài nêu $R$, $n$ rồi thay công thức; Ví dụ 1 làm mẫu trước Bài 5; Bài 7 học công thức để dùng ở Bài 8, Bài 10, Bài 11; Bài 2 đề không cho $\pi$ nên kết quả $700\pi$ mm là đủ.
- "practice2": khoảng 30 phút HS tự làm và 21 phút ba ví dụ; Ví dụ 2 trước Bài 9 (hàng rào gồm cung và hai bán kính), Ví dụ 3 trước Bài 10 (đổi đường kính ra bán kính rồi tính vành khuyên), Ví dụ 4 trước Bài 11 (tìm bán kính ngoài); Bài 10 đề không cho $\pi \approx 3{,}14$, bấm $\pi$ trên máy tính ra $7{,}04$, còn lấy $3{,}14$ thì ra $7{,}03$.
- "reflection": khoảng 2 phút cho sơ đồ; Bài 12 đến Bài 19 in thành phiếu bài tập về nhà riêng, khoảng 37 phút; buổi sau chữa Bài 17 và Bài 19.

## Việc 6: "vi_du" — lời giải 4 ví dụ mẫu, dạng ĐIỀN KHUYẾT cho GV làm cùng HS: chỗ cần điền viết [[fill:đáp án]]. Cùng văn phong lời giải ở trên.
- Mỗi ví dụ 5 đến 12 ô; khoét công thức, số thay vào, kết quả, đơn vị không khoét. Câu "Vậy …" PHẢI có ít nhất một ô. Một dòng không quá 3 ô.
- Ô nằm TRONG $…$ thì đáp án KHÔNG bọc $ (đúng: $R = [[fill:75]]$); ô nằm ngoài $…$ là chữ thường. Đáp án không chứa ký tự ] hoặc |. KHÔNG đặt ô trong \dfrac{…}{…}; muốn khoét phân số thì khoét cả: $[[fill:\dfrac{150}{360}]]$.
- Đáp án của một ô đã khoét thì không in trần ở dòng ngay dưới.
{VD}

## Đầu ra JSON
{"the":[{"title","text"}×5], "meo":"…", "mo_man":"…", "so_do":{"root","branches":[{"label","children":["…"]}],"dap_an"}, "gv":{"review","concept","practice1","practice2","reflection"}, "vi_du":[{"label":"Ví dụ 1","solution":"…"}×4], "ghi_chu":"…"}
'''
S = {"type": "string"}


def ob(**k):
    return {"type": "object", "properties": k, "required": list(k)}


def ar(x):
    return {"type": "array", "items": x}


BAI_S = ar(ob(label=S, solution=S))
SC_A = ob(the=ar(ob(title=S, text=S)), meo=S, mo_man=S,
          so_do=ob(root=S, branches=ar(ob(label=S, children=ar(S))), dap_an=S),
          gv=ob(review=S, concept=S, practice1=S, practice2=S, reflection=S), vi_du=BAI_S, ghi_chu=S)
SC_B = ob(bai=BAI_S, ghi_chu=S)


def mo_ta(k):
    pa = "\n  Phương án: " + " | ".join(f"{c}. {o}" for c, o in zip("ABCD", k["opt"])) if k["opt"] else ""
    return f"### {k['nhan']} ({'nhận biết' if k['muc'] == 'NB' else 'thông hiểu'})\n  Đề: {k['de']}{pa}\n  Cách làm và đáp số: {k['yc']}. Đáp số: {k['dap']}"


def mo_ta_vd(v):
    return f"### Ví dụ {v['so']}\n  Đề: {v['de']}\n  Cách làm và đáp số: {v['yc']}. Đáp số: {v['dap']}"


def ghi(id_, prompt, schema):
    sf = REPO / "scripts/gemini/schema" / f"{id_}.json"
    sf.write_text(json.dumps(schema, ensure_ascii=False, indent=1), encoding="utf-8")
    hd = REPO / "storage/gemini/hang-doi"
    hd.mkdir(parents=True, exist_ok=True)
    (hd / f"{id_}.json").write_text(json.dumps({"id": id_, "model": "gemini-4-hydrogen-medium", "timeout": "900s",
        "schema": str(sf.relative_to(REPO)), "prompt": prompt}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("→", id_, len(prompt), "ký tự")


def main():
    if "--sua" in sys.argv:
        i = sys.argv.index("--sua")
        n, nhan, yc = sys.argv[i + 1], [x.strip() for x in sys.argv[i + 2].split(",")], sys.argv[i + 3]
        cu = {x["label"].strip(): x["solution"] for c in "bc" for x in doc(f"p1ch5-1612-{c}")["bai"]}
        cu.update({x["label"].strip().rstrip("."): x["solution"] for x in doc("p1ch5-1612-a")["vi_du"]})
        bai = [k for k in BAI if k["nhan"] in nhan]
        vd = [v for v in VIDU if f"Ví dụ {v['so']}" in nhan]
        ds = "\n".join([mo_ta(k) + "\n  Bản cũ: " + cu[k["nhan"]] for k in bai] + [mo_ta_vd(v) + "\n  Bản cũ: " + cu[f"Ví dụ {v['so']}"] for v in vd])
        ghi(f"p1ch5-1612-sua{n}", CHUNG + "\n## Việc: sửa lời giải cũ dưới đây theo yêu cầu, giữ nguyên những gì không bị nhắc tới "
            "(ô [[fill:…]] của ví dụ: ô trong $…$ không bọc $, không đặt trong \\dfrac, câu Vậy phải có ô).\nYÊU CẦU: " + yc + "\n\n" + ds
            + '\n\n## Đầu ra JSON\n{"bai":[{"label","solution"}] (mảng rỗng nếu không có bài), "vi_du":[{"label","solution"}] (mảng rỗng nếu không có), "ghi_chu":""}',
            ob(bai=BAI_S, vi_du=BAI_S, ghi_chu=S))
        return
    ghi("p1ch5-1612-a", CHUNG + A_YC.replace("{VD}", "\n".join(map(mo_ta_vd, VIDU))), SC_A)
    ghi("p1ch5-1612-b", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in BAI if k["so"] <= 11)), SC_B)
    ghi("p1ch5-1612-c", CHUNG + BAI_YC.replace("{DS}", "\n".join(mo_ta(k) for k in BAI if k["so"] > 11)), SC_B)


if __name__ == "__main__":
    main()
