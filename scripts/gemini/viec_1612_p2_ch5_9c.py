#!/usr/bin/env python3
"""Giao Gemini viết CHỮ phiếu 2 ch.V Hình 9C (bốn điểm cùng thuộc một đường tròn, tiếp tuyến, góc vuông) — 16/12/2026.

  python3 scripts/gemini/viec_1612_p2_ch5_9c.py
  python3 scripts/gemini/tho.py --tien-to p2ch5-1612- --song-song 2
  python3 scripts/dung_phieu_2_ch5_9c.py --ghi

Sửa: --sua <id> "Bài 7.,Ví dụ 1" "yêu cầu sửa"
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_phieu_2_ch5_9c import BAI, VIDU  # noqa: E402

SCHEMA = REPO / "scripts/gemini/schema"
MODEL = "gemini-4-hydrogen-medium"

CHUNG = r'''Bạn viết CHỮ cho một phiếu Hình học lớp 9 (lớp HỌC SINH YẾU, tầng C), chương V Đường tròn, phiếu 2 "Bốn điểm cùng thuộc một đường tròn. Tiếp tuyến: góc vuông". Phiếu chỉ có mức nhận biết và thông hiểu. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (bắt buộc — HS chép lời giải mẫu đi thi)
- Nhịp: nêu căn cứ/cấu hình ngắn → $\Rightarrow$ → kết quả. MỖI bước MỘT dòng, các dòng nối bằng [[br]]; mỗi dòng tối đa hai dấu $\Rightarrow$; dòng cuối bắt đầu bằng "Vậy …" và là dòng riêng.
- Không dùng $\Leftrightarrow$, "Do đó", "Mặt khác", "Như vậy", "Suy ra", "suy ra", "Từ đó", "tương tự", dấu ";" nối hai bước. Không văn nói, không chữ IN HOA để nhấn. Được dùng "nên", "Xét", "Mà", "Vì", $\Rightarrow$.
- Mỗi $\Rightarrow$ phải truy được về giả thiết hoặc định lí đã học; không bỏ bước.
- KHUÔN bốn điểm cùng thuộc một đường tròn (dùng y như sau, đủ ba phần):
  "$BD \perp AC$ tại $D$ ($BD$ là đường cao) $\Rightarrow \triangle BDC$ vuông tại $D$"[[br]]"$\Rightarrow$ $B$, $D$, $C$ cùng thuộc đường tròn đường kính $BC$."[[br]] (viết đủ như thế cho tam giác vuông thứ hai) [[br]]"Vậy bốn điểm … cùng thuộc đường tròn đường kính $BC$, có tâm $I$ là trung điểm của $BC$ và bán kính $\dfrac{BC}{2}$."
  Trong bài chứng minh bốn điểm hoặc ba điểm KHÔNG viết "Gọi $I$ là trung điểm…", KHÔNG viết lại "trung tuyến ứng với cạnh huyền", "nửa cạnh huyền", "cách đều bốn điểm": điều đó đã chứng minh một lần ở Bài 1 và thẻ lý thuyết.
- Góc vuông từ tiếp tuyến: luôn ghi lí do "(tiếp tuyến vuông góc với bán kính tại tiếp điểm)".
- Góc vuông khi có đường kính: chứng minh bằng trung tuyến bằng nửa cạnh (lớp 8), lần nào dùng cũng viết đủ: "$O$ là trung điểm của $AB$ nên $CO$ là đường trung tuyến của $\triangle ABC$." / "Mà $CO = \dfrac{AB}{2}$ (bán kính bằng nửa đường kính) $\Rightarrow \triangle ABC$ vuông tại $C$."
- CẤM: "góc nội tiếp", "nội tiếp", "tứ giác nội tiếp", "góc nội tiếp chắn nửa đường tròn", "cùng nhìn đoạn … dưới góc" (chương IX chưa học). Không tổng hai góc đối bằng $180^\circ$.
- LaTeX: $\triangle ABC$, $\widehat{ACB}$, $\dfrac{a}{b}$, $90^\circ$, $\perp$. Mọi tên điểm đặt trong $…$. Escape \% \& \#. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi).
- Đáp số trong khung ĐÃ kiểm bằng máy, GIỮ ĐÚNG. Tự soát lại từng bước trước khi trả; thấy khung sai thì ghi vào "ghi_chu", không tự đổi.
- Không ghi chữ "Lời giải" ở đầu, không bắt đầu bằng [[br]], không viết [[nguon:…]], không để dòng nháp.
'''

BAI_YC = r'''
## Việc: viết "solution" (in ở Sổ tay giáo viên) cho từng bài
- Trắc nghiệm: 1–3 dòng giải thích, dòng cuối "Vậy chọn X."
- Nhận biết khác: 2–4 dòng, dòng cuối "Vậy …".
- Thông hiểu: lời giải đầy đủ như bài thi, đúng khuôn ở trên. Không viết "Vẽ hình".
- Theo dòng "Yêu cầu" riêng của bài nếu có.

{DS}

## Đầu ra JSON
{"bai":[{"label":"Bài N.","solution":"…"}, … đủ mọi bài ở trên], "ghi_chu":"nghi ngờ nếu có, không thì rỗng"}
'''

VD_YC = r'''"vi_du" — LỜI GIẢI MẪU ĐIỀN KHUYẾT cho các ví dụ dưới đây (đề đã có, KHÔNG viết lại đề).
- Lời giải đầy đủ đúng khuôn ở trên, KHOÉT bằng [[fill:đáp án]] ở chỗ HS phải nghĩ: tên tam giác vuông, đỉnh góc vuông, căn cứ (đường cao, tiếp tuyến, bán kính, trung tuyến, cân), đường kính, số đo góc, và phần chính của câu "Vậy …". Chỉ để lại khung câu.
- Mỗi dòng 1–3 ô; mỗi ví dụ 10–16 ô; câu "Vậy" có ô. Ô trong công thức đặt TRONG $…$: "$[[fill:\triangle BDC]]$ vuông tại $[[fill:D]]$"; ô là chữ đặt NGOÀI $…$: "là [[fill:đường cao]]". Không lồng $ trong [[fill:…]]; đáp án ô không chứa "]" hay "|".
- Ví dụ có ý a), b): mỗi ý bắt đầu bằng "a) ", "b) " ở đầu dòng, mỗi ý có dòng "Vậy …" riêng.

{VD}
'''

A_YC = r'''
## Việc 1: "ktbc" — chữ của hộp KIỂM TRA BÀI CŨ. Hình bên cạnh (đã vẽ): tam giác $ABC$ vuông tại $A$, $O$ là trung điểm của $BC$, có đoạn $AO$, $BC = 10$ cm. Dòng đầu: "Tam giác $ABC$ vuông tại $A$, $O$ là trung điểm của $BC$, $BC = 10$ cm (xem hình bên)." rồi 3 câu ngắn, mỗi câu một dòng, đánh số "1) ", "2) ", "3) ": đoạn $AO$ là đường gì của tam giác $ABC$ và dài bao nhiêu xăng-ti-mét; so sánh $OA$, $OB$, $OC$; điểm $A$ có thuộc đường tròn $(O; 5\text{ cm})$ không, vì sao. Không xưng hô, không ghi đáp án.
"ktbc_dap" — một đoạn đáp án cho GV, bắt đầu "Đáp án: 1) …": trung tuyến ứng với cạnh huyền, $AO = 5$ cm; $OA = OB = OC = 5$ cm; có, vì $OA = 5$ cm bằng bán kính.

## Việc 2: "the" — đúng 4 thẻ lý thuyết, theo thứ tự; chữ đứng cột trái cạnh hình nên NGẮN: mỗi thẻ 3–5 gạch đầu dòng "$\bullet$\; ", nối bằng [[br]], mỗi gạch tối đa 2 dòng in (khoảng 90 ký tự).
1. title "1. Kiến thức đã học dùng trong phiếu" (hình: $\triangle OAC$ cân tại $O$, trung tuyến $OI$): (Toán 8) trong tam giác vuông, trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền; (Toán 8) tam giác có một đường trung tuyến bằng nửa cạnh tương ứng thì tam giác đó vuông; (Toán 7) trong tam giác cân, trung tuyến kẻ từ đỉnh cũng là đường cao và tia phân giác (hình bên: $OA = OC$, $I$ là trung điểm của $AC$ $\Rightarrow$ $OI$ là tia phân giác của $\widehat{AOC}$); (Toán 7) tam giác đều có ba góc bằng $60^\circ$. Ghi "(Toán 8)", "(Toán 7)" ở cuối mỗi gạch.
2. title "2. Tiếp tuyến của đường tròn" (hình: tiếp tuyến $AB$, $AC$ của $(O)$, tiếp điểm $B$, $C$): tiếp tuyến vuông góc với bán kính tại tiếp điểm: $AB$ là tiếp tuyến của $(O)$ tại $B$ $\Rightarrow AB \perp OB$; hai tiếp tuyến $AB$, $AC$ cắt nhau tại $A$ thì $AB = AC$, $AO$ là tia phân giác của $\widehat{BAC}$ (góc tạo bởi hai tiếp tuyến), $OA$ là tia phân giác của $\widehat{BOC}$ (góc tạo bởi hai bán kính).
3. title "Dạng 1. Chứng minh bốn điểm cùng thuộc một đường tròn" (hình: $\triangle BDC$ vuông tại $D$, $\triangle BEC$ vuông tại $E$ chung cạnh huyền $BC$, $I$ là trung điểm của $BC$): mở bằng "\nhanly{Phương pháp giải.}"; $\triangle BDC$ vuông tại $D$ $\Rightarrow$ $D$ thuộc đường tròn đường kính $BC$ (vì $ID = IB = IC = \dfrac{BC}{2}$); Bước 1: tìm hai tam giác vuông có chung cạnh huyền (góc vuông lấy từ đường cao, đường vuông góc, tiếp tuyến); Bước 2: mỗi đỉnh góc vuông thuộc đường tròn đường kính là cạnh huyền đó; Bước 3: kết luận, nêu rõ đường kính, tâm là trung điểm cạnh huyền, bán kính bằng nửa cạnh huyền.
4. title "Dạng 2. Góc vuông khi có đường kính" (hình: $(O)$ đường kính $AB$, $C \in (O)$, đoạn $CO$): mở bằng "\nhanly{Phương pháp giải.}"; $O$ là trung điểm của $AB$ nên $CO$ là trung tuyến của $\triangle ABC$; $CO = \dfrac{AB}{2}$ (bán kính bằng nửa đường kính); $\Rightarrow \triangle ABC$ vuông tại $C$; lưu ý: lần nào dùng cũng viết lại đủ lí do này.

## Việc 3: "gv" — ghi chú GV cho từng chặng, mỗi chặng 2–4 câu ngắn, có số phút, không văn nói:
- "review" (≈4 phút kiểm tra bài cũ, dẫn vào: điểm $A$ của tam giác vuông thuộc đường tròn đường kính $BC$).
- "concept" (≈8 phút: thẻ 1 nhắc nhanh, thẻ 2 nhấn căn cứ vuông góc tại tiếp điểm, Dạng 1 chốt ba bước và đường kính, Dạng 2 chốt lí do trung tuyến bằng nửa cạnh; không nói góc nội tiếp, tứ giác nội tiếp vì học ở chương IX).
- "practice1" (≈15 phút: Bài 1–6 làm nhanh, chữa miệng; Bài 1, 2 dùng cho Bài 7, 8; Bài 3 dùng cho Bài 8; Bài 4–6 ôn tính chất hai tiếp tuyến cắt nhau; lỗi hay gặp: nhầm tia phân giác ở Bài 5).
- "practice2" (Ví dụ 1 → Bài 7, Ví dụ 2 → Bài 8, Ví dụ 3 → Bài 9; GV làm ví dụ ≈21 phút, HS tự vẽ hình và tự làm ≈45 phút, không gợi ý; lỗi hay gặp: không nêu đường tròn đường kính nào, viết $AB \perp OB$ mà không nêu lí do tiếp tuyến, nói tam giác có một cạnh là đường kính thì vuông mà không giải thích bằng trung tuyến).
- "reflection" (sơ đồ tư duy 2 phút; BTVN Bài 10–13 in phiếu riêng, khoảng 43 phút, Bài 11–13 HS tự vẽ hình vào vở; buổi sau chữa Bài 13 trước).

## Việc 4: "so_do" — sơ đồ tư duy điền khuyết: "root" = "Bốn điểm, tiếp tuyến, góc vuông"; "branches" đúng 3 nhánh: "Bốn điểm cùng thuộc đường tròn", "Tiếp tuyến", "Có đường kính"; mỗi nhánh "children" 2 chuỗi ngắn (≤ 42 ký tự chữ), mỗi chuỗi có đúng một ô [[blank:1.8cm]] (ví dụ "Hai tam giác vuông chung [[blank:1.8cm]]", "Tâm là trung điểm của [[blank:1.8cm]]", "Vuông góc với [[blank:1.8cm]] tại tiếp điểm", "$AB$, $AC$ cắt nhau tại $A$: $AB =$ [[blank:1.8cm]]", "Trung tuyến bằng [[blank:1.8cm]] cạnh thì vuông"). "dap_an" = "Đáp án sơ đồ tư duy: … · … · …" theo thứ tự 6 ô.

## Việc 5: ''' + VD_YC + r'''
## Đầu ra JSON
{"ktbc":"…","ktbc_dap":"…","the":[{"title":"…","text":"…"}×4],"gv":{"review":"…","concept":"…","practice1":"…","practice2":"…","reflection":"…"},"so_do":{"root":"…","branches":[{"label":"…","children":["…","…"]}×3],"dap_an":"…"},"vi_du":[{"label":"Ví dụ 1","solution":"…"}×3],"ghi_chu":"số ô từng ví dụ; nghi ngờ nếu có"}
'''


def mo_ta(k):
    t = f"### {k['nhan']} — {k.get('muc', 'ví dụ mức TH')}\nĐề: {k['de']}\n"
    if k.get("options"):
        t += "Phương án: " + " | ".join(f"{c}. {o}" for c, o in zip("ABCD", k["options"])) + "\n"
    t += f"Đáp số đúng (đã kiểm): {k['dap']}\n"
    return t + (f"Yêu cầu: {k['yc']}\n" if k["yc"] else "")


S = {"type": "string"}


def obj(**p):
    return {"type": "object", "required": list(p), "properties": p}


DS = {"type": "array", "items": obj(label=S, solution=S)}


def ghi(id_, prompt, schema):
    f = SCHEMA / f"{id_}.json"
    f.write_text(json.dumps(schema, ensure_ascii=False, indent=1), encoding="utf-8")
    (REPO / "storage/gemini/hang-doi" / f"{id_}.json").write_text(json.dumps(
        {"id": id_, "model": MODEL, "files": [], "timeout": "900s", "schema": str(f.relative_to(REPO)), "prompt": prompt},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print("Đã ghi việc", id_, len(prompt))


def main():
    if "--sua" in sys.argv:
        i = sys.argv.index("--sua")
        id_, nhan, yc = sys.argv[i + 1], sys.argv[i + 2].split(","), sys.argv[i + 3]
        assert id_.startswith("p2ch5-1612-sua")
        bs, vs = [k for k in BAI if k["nhan"] in nhan], [v for v in VIDU if v["nhan"] in nhan]
        p = CHUNG + "\n## SỬA theo nhận xét của người soát: " + yc + "\n"
        if vs:
            ghi(id_, p + VD_YC.replace("{VD}", "\n".join(map(mo_ta, vs))) + '\n## Đầu ra JSON: {"vi_du":[{"label","solution"}],"ghi_chu":""}', obj(vi_du=DS, ghi_chu=S))
        else:
            ghi(id_, p + BAI_YC.replace("{DS}", "\n".join(map(mo_ta, bs))), obj(bai=DS, ghi_chu=S))
        return
    ghi("p2ch5-1612-a", CHUNG + A_YC.replace("{VD}", "\n".join(map(mo_ta, VIDU))),
        obj(ktbc=S, ktbc_dap=S, the={"type": "array", "items": obj(title=S, text=S)},
            gv=obj(review=S, concept=S, practice1=S, practice2=S, reflection=S),
            so_do=obj(root=S, branches={"type": "array", "items": obj(label=S, children={"type": "array", "items": S})}, dap_an=S),
            vi_du=DS, ghi_chu=S))
    ghi("p2ch5-1612-b", CHUNG + BAI_YC.replace("{DS}", "\n".join(map(mo_ta, BAI))), obj(bai=DS, ghi_chu=S))


if __name__ == "__main__":
    main()
