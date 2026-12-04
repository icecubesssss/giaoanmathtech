#!/usr/bin/env python3
"""Giao Gemini: (1) chữ thuyết minh ch.IX 9C bản 25/11, (2) chấm T1–T7 sáu câu mới. Claude chốt khung, Gemini viết."""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "scripts/gemini")]
from chon_cau_ch9_9c import dung  # noqa: E402
from viec_chon_cau_ch9_9c import PROMPT_CC, bang_dang  # noqa: E402

MODEL = "gemini-4-hydrogen-medium"
HD = REPO / "storage/gemini/hang-doi"
SCHEMA = REPO / "scripts/gemini/schema/chu-tm-2511.json"
rows, _ = dung()

KHUNG = {
 "P1|NB_A": "nhận dạng góc nội tiếp, cung bị chắn; góc nội tiếp bằng nửa số đo cung, nửa góc ở tâm cùng chắn cung (góc nhọn)",
 "P1|NB_B": "các góc nội tiếp cùng chắn một cung bằng nhau; góc nội tiếp chắn nửa đường tròn là góc vuông",
 "P1|NB_C": "tâm, bán kính đường tròn ngoại tiếp tam giác vuông, hình chữ nhật (một bước từ cạnh huyền, đường chéo)",
 "P1|NB_D": "câu dẫn: đổi góc ở tâm ∠BOC thành góc nội tiếp ∠BAC",
 "P1|NB_E": "kiến thức lớp 8: trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền; HS vẽ tiếp trung điểm và trung tuyến",
 "P1|TH_A": "tính góc của tam giác, góc giữa hai dây bằng góc nội tiếp, góc ở tâm, tổng ba góc, tam giác cân",
 "P1|TH_B": "ba đỉnh tam giác vuông cùng thuộc một đường tròn, tính bán kính; hình chữ nhật nội tiếp đường tròn",
 "P1|VD_A": "tìm góc ở tâm từ tỉ số cạnh trong tam giác vuông rồi suy ra góc nội tiếp",
 "P2|NB_A": "đọc hai tam giác vuông chung cạnh huyền, gọi đúng đường kính của đường tròn đi qua bốn điểm",
 "P2|NB_B": "kiến thức cũ: bán kính đường tròn ngoại tiếp hình vuông khi biết đường chéo",
 "P2|NB_C": "câu dẫn chỉ ra một góc vuông (đường trung tuyến của tam giác cân; tiếp tuyến vuông góc bán kính); HS vẽ tiếp lên hình nền",
 "P2|TH_A": "bốn điểm cùng thuộc một đường tròn: góc vuông từ đường cao, hình chiếu, trung điểm của dây",
 "P2|TH_B": "bốn điểm cùng thuộc một đường tròn: góc vuông từ tiếp tuyến, góc nội tiếp chắn nửa đường tròn, trung điểm của dây",
 "P2|VD_A": "tự vẽ tiếp hình, kết hợp góc nội tiếp chắn nửa đường tròn với một góc vuông khác để chứng minh bốn điểm cùng thuộc một đường tròn",
 "P3|NB_A": "kiến thức cũ: đường kính của đường tròn ngoại tiếp tam giác vuông",
 "P3|NB_B": "câu dẫn: chỉ ra MỘT cặp góc nội tiếp cùng chắn một cung",
 "P3|NB_C": "câu dẫn: viết tỉ lệ thức từ một hệ thức tích đã cho; HS vẽ tiếp đường cao và hai đường vuông góc",
 "P3|NB_D": "kiến thức cũ lớp 8: chọn tỉ lệ thức suy ra từ một hệ thức tích",
 "P3|TH_A": "chứng minh hai tam giác đồng dạng (g-g) nhờ góc nội tiếp cùng chắn một cung, góc chung, góc đối đỉnh, góc vuông",
 "P3|TH_B": "từ hệ thức tích suy ra tỉ lệ thức rồi chứng minh hai tam giác đồng dạng (c-g-c)",
 "P3|TH_C": "ý a của đề thi: bốn điểm cùng thuộc một đường tròn từ hai góc vuông",
 "P3|VD_A": "ý b của đề thi: hai tam giác vuông đồng dạng (g-g) có đường kính của đường tròn",
 "P3|VD_B": "dùng hai tiếp tuyến bằng nhau và hệ thức tích vừa chứng minh để có hai tam giác đồng dạng (c-g-c)",
 "P4|NB_A": "nhận biết tứ giác nội tiếp; tính góc đối diện khi biết một góc của tứ giác nội tiếp",
 "P4|NB_B": "câu dẫn: nhận hai góc đồng vị tạo bởi một cát tuyến; HS vẽ tiếp hình",
 "P4|NB_C": "kiến thức cũ: bốn đường trung trực các cạnh của tứ giác nội tiếp cùng đi qua tâm",
 "P4|TH_A": "chứng minh hai góc bằng nhau qua một góc trung gian (góc nội tiếp của hai đường tròn); hình thang nội tiếp là hình thang cân",
 "P4|TH_B": "chứng minh hai đường thẳng song song: hai góc đồng vị bằng nhau qua góc nội tiếp",
 "P4|TH_C": "ý a của đề thi: chứng minh tứ giác nội tiếp đường tròn có đường kính là cạnh huyền chung",
 "P4|TH_D": "tính góc trong hình có tứ giác nội tiếp và giao điểm hai cạnh đối kéo dài",
 "P4|VD_A": "ý b của đề thi: chứng minh tia phân giác hoặc hai góc bằng nhau nhờ hai đường tròn",
 "P5|NB_A": "kiến thức cũ: đổi một hệ thức tích thành tỉ lệ thức và gọi tên cặp tam giác cần chứng minh đồng dạng",
 "P5|NB_B": "câu dẫn: góc nội tiếp cùng chắn một cung; HS vẽ tiếp hình",
 "P5|TH_A": "chứng minh hệ thức tích bằng hai tam giác đồng dạng (g-g)",
 "P5|TH_B": "chứng minh hai đường thẳng vuông góc: tổng hai góc nhọn bằng 90° hoặc đường cao thứ ba của tam giác",
 "P5|TH_C": "ý a của đề thi: bốn điểm cùng thuộc một đường tròn từ tiếp tuyến và đường vuông góc",
 "P5|VD_A": "đề thi trọn ý a và ý b: tứ giác nội tiếp và tia phân giác sau khi có hệ thức tích",
 "P5|VD_B": "dùng hai tứ giác nội tiếp đổi góc, tổng hai góc bằng 90° nên tam giác vuông",
 "P6|NB_A": "đọc hai góc vuông và đường kính trong đề Sở 2026 (ở Ví dụ)",
 "P6|NB_B": "kiến thức cũ: góc nội tiếp bằng nửa góc ở tâm; đường kính của đường tròn đi qua bốn điểm",
 "P6|TH_A": "ý a hai đề Sở: bốn điểm cùng thuộc một đường tròn",
 "P6|TH_B": "hai góc bằng nhau nhờ trung tuyến ứng với cạnh huyền và hai góc cùng phụ một góc",
 "P6|VD_A": "ví dụ đề Sở 2026: bốn điểm cùng thuộc một đường tròn và hệ thức tích",
 "P6|VD_B": "ý b đề Sở: tia phân giác (2025, trên lớp), góc bằng nhau và hệ thức tích (minh hoạ, về nhà)",
}
KHOI = {
 "kien_thuc_nen": "5 mục: (1) Pythagore và định lí đảo, trung tuyến ứng với cạnh huyền và chiều ngược (lớp 8); (2) tam giác cân: trung tuyến ứng với cạnh đáy là đường cao (lớp 7), tổng ba góc, hai góc phụ nhau; (3) góc ở tâm, số đo cung, tiếp tuyến vuông góc bán kính, hai tiếp tuyến cắt nhau (chương V); (4) hai trường hợp đồng dạng g-g và c-g-c, tỉ lệ thức (lớp 8); (5) góc đồng vị, so le trong, đối đỉnh, kề bù; ba đường cao đồng quy (lớp 7).",
 "lythuyet": "4 mục, ĐÚNG lời SGK KNTT: (1) Bài 27 định nghĩa, định lí góc nội tiếp, 4 nhận xét (tr.68–69); (2) Bài 28 tâm đường tròn ngoại tiếp tam giác vuông là trung điểm cạnh huyền, bán kính bằng nửa cạnh huyền (tr.73); (3) Bài 29 định nghĩa tứ giác nội tiếp, định lí tổng hai góc đối nhau bằng 180° (tr.80–81), hình chữ nhật và hình vuông là tứ giác nội tiếp, tâm là giao điểm hai đường chéo (tr.82); (4) cách trình bày dùng cả chương: △ABC vuông tại A nên A, B, C cùng thuộc đường tròn đường kính BC. Ghi rõ: các phiếu P1–P3 chưa dùng tứ giác nội tiếp; góc ngoài của tứ giác nội tiếp và góc tạo bởi tiếp tuyến và dây cung không có trong SGK, không dạy.",
 "vidu": "3 mục: (1) P1: 2 ví dụ nhận biết 1,5 phút và 3 ví dụ thông hiểu 7 phút = 24 phút; P2: 2 câu nhận biết và 3 ví dụ thông hiểu = 24 phút; P3, P5: 3 ví dụ thông hiểu = 21 phút; P4: 1 nhận biết và 3 thông hiểu = 22,5 phút; cộng 1,5–3 phút lý thuyết, trong khoảng 22–28 phút. (2) P6: 1 ví dụ đề Sở 2026 (11,5 phút) cộng 1,5 phút lý thuyết. (3) Điền khuyết chỉ ở ví dụ, hình ví dụ cho sẵn đầy đủ; ví dụ đặt ngay trước bài cùng dạng và khác cấu hình.",
 "dang_vd": "6 mục, mỗi mục một phiếu: P1 tính góc nội tiếp qua góc ở tâm (C9-01) và C9-02 về nhà; P2 bốn điểm (C9-05); P3 tam giác đồng dạng g-g, c-g-c (C9-08, C9-10); P4 góc bằng nhau, tia phân giác (C9-07); P5 trọn ý a, b có hệ thức tích (C9-09, C9-07), tam giác vuông về nhà (C9-12); P6 đề Sở 2025 trên lớp, minh hoạ về nhà.",
 "loisai": "6 mục: quên đỉnh nằm trên đường tròn, nhầm góc ở tâm với góc nội tiếp; chứng minh bốn điểm mà không gọi tên đường kính (cạnh huyền chung); viết sai thứ tự đỉnh tương ứng khi ghi hai tam giác đồng dạng; nói 'đồng vị', 'so le trong' mà không chỉ ra cát tuyến; coi hai góc đối của tứ giác nội tiếp bằng nhau (đúng là tổng 180°); dùng tứ giác nội tiếp ở P1–P3 hoặc dùng góc tạo bởi tiếp tuyến và dây cung.",
 "kienthuc_nb": "5 mục tương ứng P1..P5: nhận dạng góc nội tiếp, góc 90° chắn nửa đường tròn, bán kính từ cạnh huyền; gọi đường kính từ hai góc vuông; một cặp góc cùng chắn cung và tỉ lệ thức từ hệ thức tích; góc đối diện 180° − α và góc đồng vị; đổi hệ thức tích thành tỉ lệ thức, gọi tên cặp tam giác.",
}
P = r'''Bạn viết chữ cho THUYẾT MINH chương IX Hình học lớp 9C (SGK Kết nối tri thức, Bài 27–29). KHÔNG chạy lệnh, KHÔNG mở file. Giáo viên đọc, không phải học sinh.

## Luật chữ
- Viết câu mô tả NỘI DUNG dạy, ngắn gọn, đúng ngữ pháp. CẤM: "khuôn", "kĩ thuật", "quy trình", "ăn chắc", "chặng", "bổ đề", "cực nhanh", "bắc cầu", "mảng", thang điểm, "Câu IV", "TGN", "ĐT", "đk", "HCN", "⇒", dấu chấm than, chữ IN HOA nhấn mạnh, xưng hô, nhãn kiểu "(P1 — C9-01)" chỉ được ở dang_vd.
- Kí hiệu LaTeX trong $…$: góc $\widehat{ABC}$, $90^\circ$, $\triangle ABC$, $\backsim$, $\perp$. JSON hợp lệ (gạch chéo nhân đôi). Escape \& ngoài $…$. Số thập phân trong $…$: $22{,}5$.
- d_text: mỗi khoá MỘT câu 12–32 từ, đủ ý trong "khung", bám đề các câu kèm theo; KHÔNG thêm ý ngoài khung, không ghi mã dạng, không ghi tên trường. KHÔNG bắt đầu bằng "Học sinh".
- Các khối danh sách: đúng số mục trong khung, mỗi mục 1–2 câu (tối đa 55 từ), được mở đầu bằng \textbf{…:}.

## Khung từng dòng (khoá → khung → các câu dùng)
{DONG}

## Khung các khối
{KHOI}

## Đầu ra: JSON đúng schema {"d_text": {khoá: câu}, "kien_thuc_nen": [...], "lythuyet": [...], "vidu": [...], "dang_vd": [...], "loisai": [...], "kienthuc_nb": [...], "ghi_chu": ""}. Đủ MỌI khoá.
'''


def main():
    arr = {"type": "array", "items": {"type": "string"}}
    khoi = ["kien_thuc_nen", "lythuyet", "vidu", "dang_vd", "loisai", "kienthuc_nb"]
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["d_text", *khoi, "ghi_chu"], "properties": {
        "d_text": {"type": "object", "required": list(KHUNG), "properties": {k: {"type": "string"} for k in KHUNG}},
        **{k: arr for k in khoi}, "ghi_chu": {"type": "string"}}}, ensure_ascii=False, indent=1))
    ks = {f"{r['phieu']}|{r['dong_tm']}" for r in rows}
    assert ks == set(KHUNG), ks ^ set(KHUNG)
    dong = []
    for k, v in KHUNG.items():
        cau = [f"   · {r['vai']} {r['bai']} [{r['muc']}] ({r['y']}): {r['de'][:260]}" for r in rows if f"{r['phieu']}|{r['dong_tm']}" == k]
        dong.append(f"- {k} → {v}\n" + "\n".join(cau))
    viec = {"id": "tm-2511-ch9-9c", "model": MODEL, "files": [], "timeout": "900s", "schema": str(SCHEMA.relative_to(REPO)),
            "prompt": P.replace("{DONG}", "\n".join(dong)).replace("{KHOI}", "\n".join(f"- {k}: {v}" for k, v in KHOI.items()))}
    (HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    moi = [r for r in rows if r["ket_luan"] == "Chưa chấm"]
    data = [{"ma": r["ma"], "phieu": r["phieu"], "vai": r["vai"], "dang": r["dang"], "muc": r["muc"], "y_boc": r["y"], "loai": r["loai"],
             "hinh_thuc": r["hinh_thuc"], "de": r["de"], "nguon": r["nguon"]} for r in moi]
    viec = {"id": "cc-2511-ch9-9c", "model": MODEL, "files": [], "timeout": "900s", "schema": "scripts/gemini/schema/cham-chon-cau.json",
            "prompt": PROMPT_CC.replace("{DANG}", bang_dang()).replace("{SO}", str(len(data))) + json.dumps(data, ensure_ascii=False, indent=1)}
    (HD / f"{viec['id']}.json").write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("2 việc,", len(data), "câu mới:", [x["ma"] for x in data])


main()
