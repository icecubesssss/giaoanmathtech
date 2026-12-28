#!/usr/bin/env python3
"""Giao Gemini viết CHỮ phiếu 3 ch.V Hình 9C — 16/12/2026. Đề, hình, mạch chứng minh ở scripts/dung_phieu_3_ch5_9c.py.

  p3ch5-1612-a : thẻ lý thuyết, mở đầu, nhắc lại, ghi chú GV, sơ đồ tư duy, 3 ví dụ
  p3ch5-1612-b : lời giải Bài 1–10
Việc sửa:  --sua suaN "Bài 5,Ví dụ 2" "yêu cầu"
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_phieu_3_ch5_9c import BAI, VIDU  # noqa: E402

MODEL = "gemini-4-hydrogen-medium"
CHUNG = r'''Bạn viết CHỮ cho một phiếu Hình học lớp 9 (lớp học sinh YẾU, tầng C), chương V "Đường tròn", phiếu 3 "Tiếp tuyến: vuông góc, song song, chứng minh tiếp tuyến". KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu ở ngay đây. Trả về đúng một JSON theo schema.

## Văn phong lời giải (học sinh chép lời giải mẫu để đi thi)
- MỖI bước MỘT dòng, các dòng nối bằng [[br]]. Nêu cấu hình và căn cứ ngắn trong ngoặc, rồi kết quả. Dòng cuối là "Vậy …" nhắc lại đúng điều phải chứng minh.
- Đi ĐÚNG mạch chứng minh cho sẵn, đủ từng mắt xích, không nhảy bước, không thêm điều đề không cho. Mỗi dòng tối đa một dấu $\Rightarrow$.
- Xét hai tam giác bằng nhau viết thành các dòng: "Xét $\triangle OAD$ và $\triangle OBD$ có:" [[br]] "$OA = OB$ (bán kính của $(O)$)" [[br]] "$DA = DB$ (chứng minh trên)" [[br]] "$OD$ là cạnh chung" [[br]] "$\Rightarrow \triangle OAD = \triangle OBD$ (c.c.c)" [[br]] "$\Rightarrow \widehat{OBD} = \widehat{OAD}$ (hai góc tương ứng)." Thứ tự đỉnh phải tương ứng.
- Kết thúc bài chứng minh tiếp tuyến phải có đủ ba dòng: góc bằng $90^\circ$ nên vuông góc với bán kính tại điểm đó; "Mà $B \in (O)$."; "Vậy …".
- Đường trung trực viết: "$AB = AC$ (tính chất hai tiếp tuyến cắt nhau)" [[br]] "$OB = OC$ (bán kính của $(O)$)" [[br]] "$\Rightarrow OA$ là đường trung trực của $BC$".
- CẤM: "góc nội tiếp", "tứ giác nội tiếp", "chắn nửa đường tròn" (chưa học); dấu $\Leftrightarrow$; các từ "Do đó", "Mặt khác", "Như vậy", "Từ đó suy ra", "Ta thấy", "dễ thấy", "tương tự"; văn nói; chữ IN HOA để nhấn; lời xưng hô "em". Được dùng "nên", "Mà", "Ta có", "có", "Vậy".
- LaTeX: góc $\widehat{OBD}$, tam giác $\triangle OBD$, $\perp$, $\parallel$, $90^\circ$, $\dfrac{BD}{2}$. Mọi tên điểm, đoạn đặt trong $…$. Chuỗi JSON hợp lệ (gạch chéo ngược nhân đôi).
- Không ghi chữ "Lời giải" hay nhãn bài ở đầu, không bắt đầu bằng [[br]], không để dòng nháp, không viết [[nguon:…]].
- Viết xong tự soát lại từng dòng: căn cứ đã có ở giả thiết hoặc dòng trên chưa, tên điểm đúng chưa. Nghi ngờ thì ghi vào "ghi_chu", không tự đổi đề.
'''
A = r'''
## Việc 1: "the" — đúng 4 thẻ lý thuyết theo thứ tự, mỗi thẻ 4–6 dòng ngắn nối bằng [[br]], gạch đầu dòng "$\bullet$\; ". Hình đứng sẵn bên phải từng thẻ, không nhắc "Hình N".
1. title "1. Tiếp tuyến của đường tròn": tính chất (đường thẳng là tiếp tuyến của $(O)$ tại $B$ thì vuông góc với bán kính $OB$); dấu hiệu nhận biết (đường thẳng đi qua một điểm thuộc đường tròn và vuông góc với bán kính đi qua điểm đó thì là tiếp tuyến của đường tròn); hai tiếp tuyến cắt nhau: $AB$, $AC$ là hai tiếp tuyến của $(O)$ ($B$, $C$ là tiếp điểm) thì $AB = AC$, $AO$ là tia phân giác của $\widehat{BAC}$, $OA$ là tia phân giác của $\widehat{BOC}$.
2. title "DẠNG 1. Chứng minh vuông góc": "\nhanly{Phương pháp giải.}" rồi: tìm hai điểm cùng cách đều $B$ và $C$: $AB = AC$ (tính chất hai tiếp tuyến cắt nhau), $OB = OC$ (bán kính); nên $OA$ là đường trung trực của $BC$; nên $OA \perp BC$ tại $H$ và $H$ là trung điểm của $BC$. Lưu ý: phải chứng minh đường trung trực trước, rồi mới viết $OA \perp BC$.
3. title "DẠNG 2. Chứng minh song song": "\nhanly{Phương pháp giải.}" hình có $\triangle BCD$, $O$ là trung điểm của $BD$ ($BD$ là đường kính), $H$ là trung điểm của $BC$. "\textbf{Cách 1. Đường trung bình:}" $O$, $H$ là trung điểm của $BD$, $BC$ nên $OH$ là đường trung bình của $\triangle BCD$, nên $OH \parallel CD$. "\textbf{Cách 2. Cùng vuông góc với một đường thẳng:}" $OH \perp BC$ và $CD \perp BC$ nên $OH \parallel CD$. Dòng nêu cách có $CD \perp BC$: $\triangle BCD$ có $CO$ là đường trung tuyến và $CO = \dfrac{BD}{2}$ nên $\triangle BCD$ vuông tại $C$.
4. title "DẠNG 3. Chứng minh tiếp tuyến": "\nhanly{Phương pháp giải.}" chứng minh $DB$ là tiếp tuyến của $(O)$ khi đã có tiếp tuyến $DA$: Bước 1: chỉ ra $DA = DB$ (vì $D$ thuộc đường trung trực của $AB$) hoặc $\widehat{AOD} = \widehat{BOD}$. Bước 2: $\triangle OAD = \triangle OBD$ (c.c.c hoặc c.g.c) nên $\widehat{OBD} = \widehat{OAD} = 90^\circ$. Bước 3: $DB \perp OB$ tại $B$, mà $B \in (O)$, nên $DB$ là tiếp tuyến của $(O)$.

## Việc 2: "bay" — hộp lỗi hay mất điểm, đúng 3 gạch đầu dòng "$\bullet$\; " nối bằng [[br]], mỗi gạch một câu: (1) dùng ngay $OA \perp BC$ mà không chứng minh $OA$ là đường trung trực của $BC$; (2) có góc $90^\circ$ rồi nhưng quên nêu điểm $B$ thuộc đường tròn; (3) nói $\triangle BCD$ vuông tại $C$ mà không nêu lí do trung tuyến $CO$ bằng nửa cạnh $BD$.

## Việc 3: "mo_man" — kiểm tra bài cũ: "Cho $AB$, $AC$ là hai tiếp tuyến của đường tròn $(O)$ ($B$, $C$ là hai tiếp điểm) như hình bên." rồi [[br]] 3 câu hỏi "1) …", "2) …", "3) …", mỗi câu một dòng ngắn: $\widehat{ABO}$ bằng bao nhiêu độ? So sánh $AB$ và $AC$. Tam giác $OBC$ là tam giác gì, vì sao? KHÔNG ghi đáp số.

## Việc 4: "nhac_lai" — hộp nhắc lại, dòng đầu "\textbf{Nhắc lại kiến thức đã học}", rồi 4 gạch đầu dòng "$\bullet$\; ", mỗi gạch một câu, cuối câu ghi lớp: điểm cách đều hai đầu mút của một đoạn thẳng thì thuộc đường trung trực của đoạn thẳng đó, điểm thuộc đường trung trực thì cách đều hai đầu mút (Lớp 7); trong tam giác cân, đường cao, đường trung tuyến kẻ từ đỉnh cân đồng thời là đường trung trực của cạnh đáy (Lớp 7); hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì song song với nhau (Lớp 7); đường trung bình của tam giác song song với cạnh thứ ba, tam giác có đường trung tuyến bằng nửa cạnh tương ứng là tam giác vuông (Lớp 8).

## Việc 5: "gv" — ghi chú giáo viên, mỗi chặng 2–3 câu, không văn nói:
- "review": 3–5 phút, đáp án miệng: 1) $90^\circ$ (tính chất tiếp tuyến); 2) $AB = AC$; 3) cân tại $O$ vì $OB = OC$ là bán kính; dẫn vào: từ hai cặp đoạn bằng nhau này chứng minh được $OA$ là đường trung trực của $BC$.
- "concept": khoảng 8 phút; thẻ Dạng 2 có hai cách, chọn cách theo giả thiết; không dùng góc nội tiếp vì chương IX mới học.
- "practice1": khoảng 8 phút, Bài 1–3 làm nhanh; Bài 1 dùng cho Ví dụ 1, Bài 4, Bài 5; Bài 2 là bước chuyển góc vuông dùng ở Ví dụ 2, Bài 6; Bài 3 là dấu hiệu nhận biết tiếp tuyến.
- "practice2": ví dụ khoảng 27 phút (7, 10, 10), HS tự vẽ hình vào vở và tự làm Bài 4, 5, 6 khoảng 50 phút; Ví dụ 1 làm mẫu cho Bài 4, 5 (Bài 4 dùng đường trung bình, Bài 5 trong đáp án dùng cách cùng vuông góc, HS làm cách đường trung bình vẫn đúng); Ví dụ 2 (c.c.c) làm mẫu cho Bài 6, Ví dụ 3 (c.g.c) dùng khi đề cho đường thẳng song song.
- "reflection": 2 phút điền sơ đồ; BTVN Bài 7–10 in phiếu riêng, khoảng 37 phút, Bài 9, 10 HS tự vẽ hình.

## Việc 6: "so_do" — "root" = "Tiếp tuyến"; "branches" đúng 3 nhánh "Vuông góc", "Song song", "Chứng minh tiếp tuyến"; mỗi nhánh 2 chuỗi "children" ngắn (≤ 42 ký tự kể cả chữ, không tính ô), mỗi chuỗi đúng một ô [[blank:1.8cm]], chữ trong ô ngắn; "dap_an" = "Đáp án sơ đồ tư duy: … · … · …" đủ 6 ô đúng thứ tự. Ví dụ: "Chứng minh đường [[blank:1.8cm]]" (trung trực), "Dùng đường [[blank:1.8cm]] của tam giác" (trung bình), "Cùng [[blank:1.8cm]] với một đường" (vuông góc), "Hai tam giác [[blank:1.8cm]]" (bằng nhau), "Nêu điểm thuộc [[blank:1.8cm]]" (đường tròn).

## Việc 7: "vi_du" — 3 ví dụ dưới đây (đề đã có, KHÔNG viết lại đề).
- "phan_tich": 2–3 dòng nối bằng [[br]], đi NGƯỢC từ điều cần chứng minh về giả thiết, câu ngắn. Mẫu: "Muốn chứng minh $DB$ là tiếp tuyến, cần $\widehat{OBD} = 90^\circ$ và $B \in (O)$." [[br]] "Đã có $\widehat{OAD} = 90^\circ$ nên cần $\triangle OAD = \triangle OBD$." [[br]] "Còn thiếu $DA = DB$, có được vì $D$ thuộc đường trung trực của $AB$." Không có ô khoét.
- "solution": lời giải đủ theo mạch, đúng văn phong trên, khoét 8–12 ô [[fill:đáp án]] ở chỗ phải suy ra hoặc từ khoá (tính chất hai tiếp tuyến cắt nhau, đường trung trực, đường trung bình, c.c.c, góc cần chọn, $90^\circ$, điểm thuộc đường tròn). Ô trong công thức đặt TRONG $…$: "$\widehat{OBD} = [[fill:\widehat{OAD}]]$"; ô là chữ đặt NGOÀI $…$: "[[fill:đường trung trực]]". Trong ô KHÔNG có dấu $, "]" hay "|". Dòng "Vậy …" viết đủ, không khoét.

{VD}

## Đầu ra JSON: khoá the, bay, mo_man, nhac_lai, gv, so_do, vi_du, ghi_chu.
'''
B = r'''
## Việc: viết "solution" cho từng bài dưới đây, nhãn "Bài N.". Không khoét ô, không [[fill]]. Bài trắc nghiệm, đúng sai: 1–4 dòng, dòng cuối như mạch đã cho.

{DS}

## Đầu ra JSON
{"bai":[{"label":"Bài N.","solution":"…"}, …đủ 10 bài], "ghi_chu":"nghi ngờ nếu có, không thì rỗng"}
'''
S = {"type": "string"}


def ds(props, req=None):
    return {"type": "object", "required": req or list(props), "properties": props}


def mang(x):
    return {"type": "array", "items": x}


S_BAI = mang(ds({"label": S, "solution": S}))
S_VD = mang(ds({"label": S, "phan_tich": S, "solution": S}))
SCH = {
    "a": ds({"the": mang(ds({"title": S, "text": S})), "bay": S, "mo_man": S, "nhac_lai": S,
             "gv": ds({k: S for k in ("review", "concept", "practice1", "practice2", "reflection")}),
             "so_do": ds({"root": S, "branches": mang(ds({"label": S, "children": mang(S)})), "dap_an": S}),
             "vi_du": S_VD, "ghi_chu": S}),
    "b": ds({"bai": S_BAI, "ghi_chu": S}),
    "sua": ds({"bai": S_BAI, "vi_du": S_VD, "ghi_chu": S}),
}


def ghi(ten, prompt, sch):
    p = REPO / f"scripts/gemini/schema/p3ch5-1612-{sch}.json"
    p.write_text(json.dumps(SCH[sch], ensure_ascii=False, indent=1))
    viec = {"id": f"p3ch5-1612-{ten}", "model": MODEL, "prompt": prompt, "files": [],
            "schema": str(p.relative_to(REPO)), "timeout": "900s"}
    (REPO / "storage/gemini/hang-doi" / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi việc", viec["id"], len(prompt))


def mo_ta(k):
    s = f"### {k.get('nhan') or 'Bài %d.' % k['so']} — mức {k['muc']}\nĐề: {k['de']}\n"
    if "options" in k:
        s += "Phương án: " + " | ".join(f"{c}. {o}" for c, o in zip("ABCD", k["options"])) + "\n"
    if "dung_sai" in k:
        s += "Khẳng định: " + k["dung_sai"][0] + "\n"
    return s + f"Mạch chứng minh phải theo: {k['mach']}\n"


if __name__ == "__main__":
    if "--sua" in sys.argv:
        ten, nhan, yc = sys.argv[sys.argv.index("--sua") + 1:][:3]
        chon = [x.strip() for x in nhan.split(",")]
        xong = REPO / "storage/gemini/xong"
        cu = {x["label"].rstrip("."): x for f in ("a", "b")
              for kq in [json.loads((xong / f"p3ch5-1612-{f}.json").read_text())["ket_qua"]]
              for x in kq.get("bai", []) + kq.get("vi_du", [])}
        khoi = [k for k in VIDU + BAI if (k.get("nhan") or f"Bài {k['so']}") in chon]
        than = "\n".join(mo_ta(k) + "Bản cũ: " + json.dumps(cu[k.get("nhan") or f"Bài {k['so']}"], ensure_ascii=False) + "\n" for k in khoi)
        ghi(ten, CHUNG + "\n## Việc: viết lại các bài dưới đây, chỉ sửa theo yêu cầu, phần còn lại giữ nguyên.\nYÊU CẦU: " + yc
            + "\n\n" + than + '\nĐầu ra JSON: {"bai":[…bài], "vi_du":[…ví dụ, có phan_tich và solution, vẫn giữ các ô [[fill:…]]], "ghi_chu":""}', "sua")
    else:
        ghi("a", CHUNG + A.replace("{VD}", "\n".join(map(mo_ta, VIDU))), "a")
        ghi("b", CHUNG + B.replace("{DS}", "\n".join(map(mo_ta, BAI))), "b")
