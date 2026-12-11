#!/usr/bin/env python3
"""Sinh việc Gemini: phần CHỮ CHUNG của thuyết minh chương II 9C (luật 30/11) — 11/12/2026.

Claude chốt khung (scripts/khung_ch2_9c_luat_30_11.py, Thầy duyệt 11/12) và số liệu; Gemini chỉ viết chữ cho các
khối thoiluong / kien_thuc_nen / lythuyet / vidu / dang_vd / loisai / kienthuc_nb. Mọi dữ liệu nhúng trong prompt
(Gemini không chạy lệnh, không mở file). Bảng mỗi bài một dòng do scripts/tm_ch2_9c_luat_30_11.py dựng thẳng từ khung.

    python3 scripts/gemini/viec_tm_ch2_9c.py            # sinh việc tm2-chung vào hàng đợi
    python3 scripts/gemini/tho.py --mot tm2-chung       # (Bash khai allowed_domains Google, chạy nền)
    python3 scripts/gemini/viec_tm_ch2_9c.py --gom      # → storage/preview/tm-ch2-9c/gemini.json (Claude soát rồi
                                                        #   ghi phan-chung.json)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from khung_ch2_9c_luat_30_11 import PHIEU, DE_KT, RATE, BANK  # noqa: E402

ROWS = {r["ma"]: r for r in json.loads(BANK.read_text())["rows"]}

HD = REPO / "storage/gemini/hang-doi"
D = REPO / "storage/preview/tm-ch2-9c"
SCHEMA = "scripts/gemini/schema/tm-ch2-9c-chung.json"
VID = "tm2-chung"
KHOI = ["thoiluong", "kien_thuc_nen", "lythuyet", "vidu", "dang_vd", "loisai", "kienthuc_nb"]

SGV = """SGV Toán 9 KNTT tr.48–49 (đã đọc ảnh trang):
- Chương II gồm 3 bài, 1 bài luyện tập chung và bài tập cuối chương, 12 tiết: Bài 4 Phương trình quy về phương trình bậc nhất một ẩn (3 tiết) · Bài 5 Bất đẳng thức và tính chất (2 tiết) · Luyện tập chung (2 tiết) · Bài 6 Bất phương trình bậc nhất một ẩn (3 tiết) · Bài tập cuối chương II (2 tiết).
- Mục tiêu: giải được phương trình tích dạng (ax + b)(cx + d) = 0; giải được phương trình chứa ẩn ở mẫu quy về phương trình bậc nhất; nhận biết khái niệm bất đẳng thức, hai bất đẳng thức cùng chiều và ngược chiều; vận dụng tính chất bắc cầu, tính chất của bất đẳng thức liên quan đến phép cộng và phép nhân; giải được bất phương trình bậc nhất một ẩn.
- Điểm mới so với SGK cũ: không đề cập khái niệm phương trình, bất phương trình tương đương, không dùng kí hiệu tương đương; bất đẳng thức chỉ khai thác ở mức độ đơn giản; bất đẳng thức Cô-si chỉ giới thiệu ở mục "Em có biết?".
- Kiểm tra đánh giá: trắc nghiệm 30% (viết đúng nghiệm của phương trình, bất phương trình; tính chất bất đẳng thức với phép cộng, phép nhân); tự luận 70% (giải phương trình chứa ẩn ở mẫu quy về bậc nhất; giải bất phương trình bậc nhất; vận dụng bất phương trình vào bài toán thực tiễn)."""

THONG_KE = """Số liệu dạng (tab "Dạng Ch.II lớp 9C"; % đề = số đề có ít nhất một ý thuộc dạng / số đề đã mở cùng kỳ; mẫu số: GK1 77 đề, CK1 48, GK2 35, CK2 32, Vào 10 48 (thi thử + đề Sở); dùng ĐÚNG các số này, không tự thêm số):
- C2-01 Phương trình tích và đưa về phương trình tích: GK1 92%, CK1 37%; gần như không ra ở GK2/CK2/Vào 10.
- C2-02 Phương trình chứa ẩn ở mẫu: GK1 96%, CK1 29%.
- C2-03 Giải bài toán bằng cách lập phương trình (dẫn tới phương trình bậc nhất hoặc chứa ẩn ở mẫu): GK1 20%, CK1 16%, Vào 10 10%; đề Sở Hà Nội 2025 và 2026 đều có câu lập phương trình. Dạng VD của Phiếu 1.
- C2-04 Bất đẳng thức, tính chất: GK1 9% (trắc nghiệm), đề tự luận gần như không hỏi riêng.
- C2-05 Chứng minh bất đẳng thức: GK1 7%, CK1 12%; phần lớn là chứng minh từ giả thiết bằng tính chất (TH); chứng minh bằng xét hiệu, đưa về bình phương (VD) ít gặp. Dạng VD của Phiếu 2.
- C2-08 Bất phương trình bậc nhất một ẩn: khái niệm, nghiệm: đề hầu như không hỏi riêng (≤ 2%).
- C2-09 Giải bất phương trình bậc nhất và quy về bậc nhất: GK1 64%, CK1 68%.
- C2-10 Giải bài toán bằng cách lập bất phương trình: GK1 41%, CK1 18%, Vào 10 18% (đề Sở 2026 có). Dạng VD của Phiếu 3; đa số bài ở mức TH, bài hai lớp quan hệ lên VD.
- Thầy bỏ (tick 11/12): C2-06 giá trị lớn nhất, nhỏ nhất của biểu thức (≤ 9% mọi kỳ, phần lớn VDC, Cô-si); C2-07 cực trị trong bài thực tế (câu cuối 0,5 điểm, VDC, lập hàm rồi hoàn phương hoặc Cô-si)."""

QUYET = """Quyết định đã chốt (Thầy duyệt khung 11/12/2026):
- 4 ca × 180 phút. Mỗi ca: luyện tập trên lớp 120 phút (Phiếu 4: 57 phút vì có kiểm tra chương 90 phút); ví dụ GV làm mẫu không quá 45 phút; BTVN khoảng 90 phút mỗi phiếu.
- Số phiếu theo số dạng VD Thầy tick: 3 dạng VD (lập phương trình; chứng minh bất đẳng thức bằng xét hiệu; lập bất phương trình) ⇒ 3 phiếu, cộng Phiếu 4 ôn tập + kiểm tra chương.
- Luật soạn (30/11, 01/12/2026): hết NB rồi hết TH rồi VD; mỗi bài một mức; bài TH, VD chỉ có đề; điền khuyết chỉ ở ví dụ; mỗi đề gốc một lần trong cả chương (máy kiểm).
- Câu NB: không lấy SGK KNTT, không tự soạn; nguồn là SGK Cánh Diều, Chân trời sáng tạo lớp 6–9, tài liệu MathTech, đề thi; câu ngoài ngân hàng ghi sách, trang, số bài (đã soi ảnh trang).
- NB lệch mốc 40 có chủ đích: lớp Phiếu 1 32%, Phiếu 3 35% (đã bù NB lớp 6–8: phân tích đa thức thành nhân tử, mẫu thức chung, quy đồng; bỏ dấu ngoặc, nhân đơn thức với đa thức, BCNN và quy đồng mẫu số, biểu thức tiền lãi; bớt TH trùng kiểu). Phiếu 2: 40-40-20, Phiếu 4: 38-41-21.
- Không dạy biểu diễn tập nghiệm của bất phương trình trên trục số (SGK lớp 9 KNTT, Cánh Diều, Chân trời sáng tạo đều không có).
- Bài KNTT 2.31, 2.32 và Vận dụng Bài 6 dùng ở mức VD (luật chỉ cấm KNTT ở NB).
- Đề kiểm tra chương 90 phút: 13 câu, 100% câu ngân hàng; điểm NB 4 · TH 4 · VD 2."""

MAU = r"""Mẫu văn phong (thuyết minh chương I đã được Thầy duyệt — bắt chước cách viết, KHÔNG chép nội dung):
thoiluong: "SGK KNTT chương I: 12 tiết (SGV tr.~29) --- Bài 1 (2 tiết), Bài 2 (4), Luyện tập chung (2), Bài 3 (2), Bài tập cuối chương (2)." · "Phiếu 1: Bài 1 $+$ Bài 2 --- nhận biết, thế, cộng đại số, hệ quy về bậc nhất; đích VD: hệ đặt ẩn phụ." · "\textbf{Luật soạn (30/11, 01/12/2026):} hết NB rồi hết TH rồi VD; …"
kien_thuc_nen: "Điều kiện xác định của phân thức (Toán 8) --- dùng khi đặt ẩn phụ ở mẫu."
lythuyet: "\textbf{Hệ đặt ẩn phụ:} nêu điều kiện xác định $\rightarrow$ đặt $u$, $v$ $\rightarrow$ giải hệ theo $u$, $v$ $\rightarrow$ thay ngược tìm $x$, $y$ $\rightarrow$ đối chiếu điều kiện."
vidu: "Phiếu 3: ca nô xuôi dòng, ngược dòng (CD §3 Bài 4); hai đội làm chung 8 giờ (tài liệu lập hệ) --- ví dụ cho dạng VD."
dang_vd: "\textbf{Lập hệ trực tiếp (C1-06)} --- có mặt trong 97\% đề GK1, 95\% đề CK1, khoảng 82\% đề thi thử vào 10 và cả 3 đề Sở Hà Nội; kỹ thuật hay gặp nhất là phần trăm …"
loisai: "Làm chung: lấy thời gian cộng thời gian thay vì cộng năng suất $\frac1x+\frac1y$."
kienthuc_nb: "Điều kiện xác định của phân thức; nhân đa thức với đa thức." """

PROMPT = r"""Bạn là giáo viên Toán 9 viết phần chữ chung của THUYẾT MINH chương II Đại số 9 (SGK Kết nối tri thức) cho lớp C (học lực trung bình – khá) ở trung tâm. KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt. Bảng chi tiết từng bài đã có sẵn; bạn CHỈ viết 7 khối chữ dưới đây.

## Dữ liệu chương
{SGV}

{THONG_KE}

{QUYET}

## Khung bốn phiếu (Thầy đã duyệt; số liệu do máy tính, chép đúng)
{KHUNG}

{MAU}

## Việc: trả JSON đúng schema, mỗi khối là một danh sách câu
1. "thoiluong" (9–12 câu): dòng 1 đối chiếu SGK (12 tiết, chia theo bài như SGV, ghi "(SGV tr.~48)"); dòng 2 quỹ giờ trung tâm; dòng 3 vì sao 4 phiếu; mỗi phiếu một dòng "Phiếu N: Bài … --- nội dung; đích VD: …" (phút lớp, tỉ lệ phút NB-TH-VD lấy đúng số trong khung); một dòng "Bỏ khỏi 9C (Thầy tick 11/12): …"; dòng luật soạn; dòng câu NB; dòng "\textbf{Tỉ lệ NB lệch mốc 40 (có chủ đích):} …" giải thích ngắn.
2. "kien_thuc_nen" (5–7 câu): kiến thức lớp 6–8 mà chương dùng, mỗi câu ghi (Toán 6/7/8) và "--- dùng khi …".
3. "lythuyet" (7–9 câu): nội dung lý thuyết GV dạy trong chương, mỗi câu mở đầu \textbf{tên mục:}. Bám SGK KNTT: phương trình tích $(ax+b)(cx+d)=0$ (giải từng phương trình bậc nhất rồi kết luận); đưa về phương trình tích (chuyển vế, đặt nhân tử chung, hằng đẳng thức); phương trình chứa ẩn ở mẫu (4 bước: tìm điều kiện xác định, quy đồng mẫu hai vế rồi khử mẫu, giải phương trình vừa nhận được, kết luận — đối chiếu điều kiện); giải bài toán bằng cách lập phương trình (chọn ẩn và điều kiện, biểu diễn đại lượng, lập phương trình, giải, đối chiếu, trả lời); bất đẳng thức $a>b$, $a\ge b$, hai bất đẳng thức cùng chiều, ngược chiều; tính chất bắc cầu, cộng cùng một số vào hai vế, nhân hai vế với số dương (giữ chiều) và số âm (đổi chiều); chứng minh bằng xét hiệu $a-b$ và bình phương không âm; bất phương trình bậc nhất một ẩn $ax+b>0$ ($a\ne 0$), nghiệm; giải bằng quy tắc chuyển vế và quy tắc nhân (nhân, chia với số âm thì đổi chiều); quy về bậc nhất (phá ngoặc, khử mẫu dương); một câu: không dùng kí hiệu tương đương, không nhắc phương trình/bất phương trình tương đương (SGV tr.~48).
4. "vidu" (5 câu): mỗi phiếu một câu liệt kê ví dụ mẫu đúng như cột "Ví dụ" của khung (nội dung + nguồn rút gọn, ví dụ "CD 9 §1 Ví dụ 6", "CTST 9 Bài 1 Ví dụ 4", "tài liệu PT quy về, Dạng 3 Ví dụ 5", "tài liệu chủ đề 2, Dạng 2"), nói rõ ví dụ nào cho dạng VD; Phiếu 4 không có ví dụ (ôn tập); câu cuối: mọi ví dụ là bài giải mẫu trình bày như đi thi, có ô điền khuyết; bài tập không có ô điền.
5. "dang_vd" (4 câu): ba dạng VD (C2-03, C2-05, C2-10) mỗi dạng một câu dạng "\textbf{Tên (mã)} --- số liệu % đề …, kỹ thuật/kiểu bài hay gặp (theo khung)"; câu cuối ghi nguồn số liệu và mẫu số. CHỈ dùng số trong "Số liệu dạng".
6. "loisai" (8–10 câu): lỗi HS lớp C hay mắc ở chương này (quên điều kiện xác định / quên đối chiếu; chia hai vế cho biểu thức chứa ẩn làm mất nghiệm thay vì đưa về phương trình tích; khử mẫu sai dấu khi mẫu đổi dấu; nhân, chia với số âm quên đổi chiều; nhân chéo khi giải bất phương trình có mẫu; phá ngoặc sai dấu; dịch "ít nhất", "không quá", "tối đa" sai dấu; quên điều kiện của ẩn và làm tròn số nguyên trong bài lập bất phương trình; chứng minh bất đẳng thức bằng cách biến đổi từ điều phải chứng minh mà không lập luận ngược lại …). Mỗi câu nêu lỗi cụ thể, có ví dụ ngắn bằng công thức khi cần.
7. "kienthuc_nb" (5–6 câu): nhóm kiến thức mà các câu NB của chương ôn lại (theo cột NB của khung).

## Quy tắc viết (bắt buộc)
- LaTeX: công thức trong $…$; viết \% \& thay cho % &; in đậm bằng \textbf{…}; gạch dài viết "---"; mũi tên $\rightarrow$, $\Rightarrow$. Không dùng Markdown (**, #, `).
- Văn viết, câu ngắn gọn, đúng kiến thức SGK KNTT 9 chương II. KHÔNG văn nói, KHÔNG "em", "các em", "hãy", "khuôn", "bộ ba", không chữ IN HOA để nhấn, không dấu "!", không kí hiệu §  ngoài tên mục sách Cánh Diều.
- KHÔNG bịa số liệu, số trang, tên sách; chỉ dùng số có trong prompt. Không hứa điểm số.
- Không nhắc "Gemini", "máy", "AI", "prompt", "JSON".
- "ghi_chu": chỗ bạn phân vân hoặc thấy dữ liệu mâu thuẫn (để trống nếu không có).
"""


def khung_txt() -> str:
    out = []
    for p in PHIEU:
        tt = {}
        for doan in ("lop", "btvn"):
            the = {"NB": 0, "TH": 0, "VD": 0}
            for loai, ma, muc, n, ghi in p[doan]:
                if loai == "bai":
                    the[muc] += n
            ph = {k: the[k] * RATE[doan][k] for k in the}
            tp = sum(ph.values())
            tt[doan] = (the, tp, {k: round(100 * ph[k] / tp) for k in ph})
        (tl, pl, rl), (tb, pb, _) = tt["lop"], tt["btvn"]
        out.append(f"### Phiếu {p['so']} — {p['ten']}\nDạng: {p['dang']}.\n"
                   f"Lớp {pl:.1f}′ (NB {tl['NB']} thẻ, TH {tl['TH']}, VD {tl['VD']}; tỉ lệ phút {rl['NB']}-{rl['TH']}-{rl['VD']})"
                   + (" + kiểm tra chương 90′" if p.get("kt") else "") + f" · BTVN {pb:.1f}′.")
        for doan, ten in (("lop", "Trên lớp"), ("btvn", "BTVN")):
            out.append(f"{ten}:")
            for loai, ma, muc, n, ghi in p[doan]:
                nguon = (ma[6:] if ma.startswith("ngoai:") else ma)
                if loai == "vd":
                    nguon += " — " + ROWS[ma.split("/")[0]]["nguon"][:110]
                vi = "Ví dụ" if loai == "vd" else "Bài"
                out.append(f"- {vi} {muc} ({n} thẻ) [{nguon}]: {ghi}")
        out.append("")
    out.append("### Đề kiểm tra chương (90′)")
    for cau, ma, muc, d, ph, ghi in DE_KT:
        out.append(f"- {cau} {muc} {d} điểm {ph}′ [{ma}]: {ghi}")
    return "\n".join(out)


def sinh():
    s = {"type": "object", "required": KHOI + ["ghi_chu"],
         "properties": {**{k: {"type": "array", "items": {"type": "string"}} for k in KHOI}, "ghi_chu": {"type": "string"}}}
    (REPO / SCHEMA).write_text(json.dumps(s, ensure_ascii=False, indent=1))
    prompt = (PROMPT.replace("{SGV}", SGV).replace("{THONG_KE}", THONG_KE).replace("{QUYET}", QUYET)
              .replace("{KHUNG}", khung_txt()).replace("{MAU}", MAU))
    HD.mkdir(parents=True, exist_ok=True)
    for x in HD.glob(f"{VID}.json*"):
        x.unlink()
    (HD / f"{VID}.json").write_text(json.dumps({"id": VID, "model": "gemini-4-hydrogen-high", "prompt": prompt, "files": [],
                                               "schema": SCHEMA, "timeout": "1800s"}, ensure_ascii=False, indent=1))
    print(VID, len(prompt), "kí tự")


def gom():
    r = json.loads((REPO / "storage/gemini/xong" / f"{VID}.json").read_text())
    kq = r["ket_qua"]
    D.mkdir(parents=True, exist_ok=True)
    (D / "gemini.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1))
    for k in KHOI:
        print(f"== {k} ({len(kq[k])})")
        for x in kq[k]:
            print("  -", x)
    print("ghi_chu:", kq.get("ghi_chu"))


if __name__ == "__main__":
    gom() if "--gom" in sys.argv else sinh()
