#!/usr/bin/env python3
"""Sinh việc Gemini: ĐÁP ÁN + BAREM đề kiểm tra chương II Đại số 9C (90′) — 11/12/2026.

Claude chốt đề (nguyên văn ngân hàng, scripts/dung_kt_ch2_9c.py) và đáp số (SymPy); Gemini viết chữ
lời giải từng bước có điểm. Tờ đề + ma trận do dung_kt_ch2_9c.py sinh.

    .venv/bin/python scripts/gemini/viec_1112_kt_ch2_9c.py
    python3 scripts/gemini/tho.py --tien-to kt-9c-ch2-
    .venv/bin/python scripts/dung_kt_ch2_9c.py --dap-an
    # lượt sửa (nếu soát ra lỗi): --sua "Câu 7,Câu 12" "<chỉ dẫn sửa>"  → kt-9c-ch2-sua
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from dung_kt_ch2_9c import DE  # noqa: E402

VID = "kt-9c-ch2-dap-an"
MAU = REPO / "storage/gemini/xong/kt-9c-ch1-dap-an.json"


def dong_de(c: str) -> str:
    _m, _lv, _d, st, op, da = DE[c]
    s = f"- {c}. {st}"
    if op:
        s += " Phương án: " + " ; ".join(f"{k}. {o}" for k, o in zip("ABCD", op)) + f". ĐÚNG: {da}."
    return s


DE_TXT = "\n".join(dong_de(c) for c in DE)

DAP_SO = r'''
## Đáp số ĐÚNG (giáo viên đã giải bằng máy — dùng đúng các số này)
- Câu 1: $x+1=0$ hoặc $2x-3=0$; $x=-1$ hoặc $x=\dfrac{3}{2}$.
- Câu 2: điều kiện xác định $2x\ne 0$ và $x-3\ne 0$, tức $x\ne 0$ và $x\ne 3$.
- Câu 3: 1) $n<36$; 2) $x\le 3$; 3) $y\ge 0$; 4) $a\le 13$.
- Câu 4: a) $2x-5>0$ là bất phương trình bậc nhất một ẩn ($a=2\ne 0$); b) $3y+1\ge 0$ là (ẩn $y$, $a=3\ne 0$); c) $0x-3<0$ không là vì hệ số $a=0$; d) $x^2>0$ không là vì $x^2$ không bậc nhất.
- Câu 5: thay $x=-7$ vào vế trái: $2\cdot(-7)+15=1$; $1\ge 0$ là khẳng định đúng. Vậy $x=-7$ là nghiệm.
- Câu 6: D. Từ $a<b$, nhân hai vế với $-2<0$ thì bất đẳng thức đổi chiều: $-2a>-2b$, nên D sai. (A, B: cộng $2$, cộng $-2$ hai vế giữ chiều; C: nhân với $2>0$ giữ chiều.)
- Câu 7: $(x-2)^2-5x(2-x)=0$; $(x-2)^2+5x(x-2)=0$; $(x-2)(x-2+5x)=0$; $(x-2)(6x-2)=0$; $x-2=0$ hoặc $6x-2=0$; $x=2$ hoặc $x=\dfrac{1}{3}$.
- Câu 8: điều kiện xác định $x\ne 1$ và $x\ne -1$ (vì $x^2-1=(x-1)(x+1)$). Quy đồng mẫu $(x-1)(x+1)$ rồi khử mẫu: $(x+1)-4x=(x-1)^2$; $-3x+1=x^2-2x+1$; $x^2+x=0$; $x(x+1)=0$; $x=0$ hoặc $x=-1$. Đối chiếu điều kiện: $x=0$ thoả mãn, $x=-1$ không thoả mãn (loại). Vậy phương trình có nghiệm $x=0$.
- Câu 9: Từ $m^2<n^2$, nhân hai vế với $\dfrac{3}{2}>0$: $\dfrac{3}{2}m^2<\dfrac{3}{2}n^2$ (1). Vì $n^2>0$ nên từ $\dfrac{3}{2}<2$, nhân hai vế với $n^2$: $\dfrac{3}{2}n^2<2n^2$ (2). Từ (1) và (2), theo tính chất bắc cầu: $\dfrac{3}{2}m^2<2n^2$.
- Câu 10: nhân hai vế với $12>0$: $4(4x-2)+12x\le 3(1+5x)$; $16x-8+12x\le 3+15x$; $28x-8\le 3+15x$; $28x-15x\le 3+8$; $13x\le 11$; $x\le\dfrac{11}{13}$. Vậy nghiệm của bất phương trình là $x\le\dfrac{11}{13}$.
- Câu 11: gọi $x$ là số tuần công ty cần duy trì kể từ tuần thứ hai ($x\in\mathbb{N}^*$). Số lượt tương tác kể từ tuần thứ hai: $4500x$; tổng: $12\,500+4500x$. Bất phương trình $12\,500+4500x\ge 50\,000$; $4500x\ge 37\,500$; $x\ge\dfrac{25}{3}$ (khoảng $8{,}33$). Vì $x$ là số tự nhiên nên $x\ge 9$. Vậy công ty cần duy trì ít nhất $9$ tuần nữa.
- Câu 12: vận tốc riêng của ca nô: $30-3=27$ (km/h); vận tốc ngược dòng: $27-3=24$ (km/h). Gọi chiều dài khúc sông $AB$ là $x$ (km), $x>0$. Thời gian xuôi $\dfrac{x}{30}$ (giờ), thời gian ngược $\dfrac{x}{24}$ (giờ); $30$ phút $=\dfrac{1}{2}$ giờ. Phương trình $\dfrac{x}{24}-\dfrac{x}{30}=\dfrac{1}{2}$; nhân hai vế với $120$: $5x-4x=60$; $x=60$ (thoả mãn). Vậy khúc sông $AB$ dài $60$ km.
- Câu 13: xét hiệu $\dfrac{a^2+b^2+c^2}{3}-\left(\dfrac{a+b+c}{3}\right)^2=\dfrac{3(a^2+b^2+c^2)-(a+b+c)^2}{9}=\dfrac{2a^2+2b^2+2c^2-2ab-2bc-2ca}{9}=\dfrac{(a-b)^2+(b-c)^2+(c-a)^2}{9}$. Vì $(a-b)^2\ge 0$, $(b-c)^2\ge 0$, $(c-a)^2\ge 0$ với mọi $a$, $b$, $c$ nên hiệu $\ge 0$. Vậy bất đẳng thức được chứng minh; dấu "=" xảy ra khi $a=b=c$.
'''

BAREM = r'''
## Chia điểm (TỔNG các bước của mỗi câu PHẢI đúng bằng điểm câu)
- Câu 1 (0,5): đưa về hai phương trình $x+1=0$ hoặc $2x-3=0$ $0{,}25$; tìm hai nghiệm + Vậy $0{,}25$.
- Câu 2 (0,5): mỗi điều kiện ($x\ne 0$; $x\ne 3$) $0{,}25$, có câu "Vậy điều kiện xác định …".
- Câu 3 (1,0): mỗi ý 1), 2), 3), 4) $0{,}25$.
- Câu 4 (1,0): mỗi ý a), b), c), d) $0{,}25$ (khẳng định là/không là + lí do ngắn).
- Câu 5 (0,5): thay $x=-7$ tính vế trái $0{,}25$; so sánh với $0$ + Vậy $0{,}25$.
- Câu 6 (0,5): chọn D + lí do $0{,}5$ (một dòng).
- Câu 7 (0,75): đổi dấu đưa về nhân tử chung $(x-2)$ $0{,}25$; phương trình tích $(x-2)(6x-2)=0$ $0{,}25$; hai nghiệm + Vậy $0{,}25$.
- Câu 8 (1,0): điều kiện xác định $0{,}25$; quy đồng + khử mẫu $0{,}25$; giải ra $x=0$ hoặc $x=-1$ $0{,}25$; đối chiếu điều kiện, loại $x=-1$ + Vậy $0{,}25$.
- Câu 9 (0,5): bất đẳng thức (1) $0{,}25$; bất đẳng thức (2) + bắc cầu + Vậy $0{,}25$.
- Câu 10 (0,75): nhân hai vế với $12$ khử mẫu $0{,}25$; thu gọn về $13x\le 11$ $0{,}25$; $x\le\dfrac{11}{13}$ + Vậy $0{,}25$.
- Câu 11 (1,0): gọi ẩn + điều kiện $0{,}25$; lập bất phương trình $0{,}25$; giải ra $x\ge\dfrac{25}{3}$ $0{,}25$; chọn $x=9$ nhỏ nhất + Vậy $0{,}25$.
- Câu 12 (1,0): gọi ẩn + điều kiện + vận tốc riêng, vận tốc ngược $0{,}25$; biểu diễn hai thời gian + lập phương trình $0{,}25$; giải ra $x=60$ $0{,}25$; đối chiếu điều kiện + Vậy $0{,}25$.
- Câu 13 (1,0): xét hiệu, quy đồng $0{,}25$; biến đổi tử thành $(a-b)^2+(b-c)^2+(c-a)^2$ $0{,}5$; lập luận không âm + Vậy $0{,}25$.
'''

LUAT = r'''
## Luật trình bày (giáo viên đã chốt — vi phạm là bị trả lại)
1. Lời giải như bài thi, MỖI BƯỚC MỘT DÒNG, các dòng ngăn bằng [[br]]. Mỗi bước được điểm kết thúc bằng " \\hfill \\textit{(0,25đ)}" (bước $0{,}5$ điểm thì "(0,5đ)"). Bước trung gian không có điểm thì không ghi điểm.
2. KHÔNG dùng dấu ⇔, \Leftrightarrow, \iff, \Rightarrow để nối phép biến đổi; KHÔNG viết chữ "tương đương". Mỗi phép biến đổi xuống một dòng. Bất phương trình biến đổi TỪNG DÒNG; khi nhân hoặc chia hai vế với số âm phải nói rõ "bất đẳng thức đổi chiều"; với số dương nói "giữ nguyên chiều". Kết luận bất phương trình đúng dạng "Vậy nghiệm của bất phương trình là $x\le\dfrac{11}{13}$." Không vẽ trục số.
3. Phương trình chứa ẩn ở mẫu: ghi điều kiện xác định đầu bài, cuối bài đối chiếu điều kiện (giá trị nào thoả mãn, giá trị nào loại) rồi mới "Vậy".
4. Cấm các cụm nối: "Do đó", "Suy ra", "suy ra", "Mặt khác", "Như vậy". Thay bằng căn cứ ngắn đầu dòng ("Nhân hai vế với $12$, ta được", "Thay $x=-7$ vào vế trái, ta có", "Theo tính chất bắc cầu,") hoặc chỉ xuống dòng. Không văn nói, không xưng hô: cấm "em", "các em", "Theo em", "hôm nay", "Kiểm" đứng một mình (phải "Xét"/"Kiểm tra"), "Soi". Không viết tắt ("PT", "BPT", "BĐT", "ĐK", "ĐKXĐ", "TM" là cấm — viết đầy đủ "phương trình", "bất phương trình", "bất đẳng thức", "điều kiện xác định", "thoả mãn"). Không \times (dùng \cdot), không \smallskip.
5. Mọi số, biểu thức trong $…$; số thập phân viết $8{,}33$; phân số dùng \dfrac; ký hiệu dùng \le, \ge, \ne. Không dùng dấu chấm phẩy ";" nối hai công thức (dùng "hoặc", "và" hoặc xuống dòng). Số lớn viết $12\,500$, $50\,000$.
6. Bài lập phương trình/bất phương trình (Câu 11, Câu 12) đủ 3 bước: gọi ẩn, đơn vị, điều kiện, biểu diễn đại lượng, lập phương trình/bất phương trình → giải → đối chiếu điều kiện và trả lời. Kết thúc mỗi câu bằng MỘT câu "Vậy …" duy nhất (Câu 6 trắc nghiệm không cần "Vậy").
7. Căn cứ ngắn cho từng bước, không giảng giải định nghĩa, không chép lại đề. Không để dòng nháp, không tự sửa giữa chừng ("viết lại", "à không").
8. Chuỗi JSON hợp lệ: gạch chéo ngược LaTeX nhân đôi trong JSON. TỰ TÍNH LẠI mọi số; thấy đáp số trên sai thì ghi vào "ghi_chu" (KHÔNG tự đổi số).
'''

VIEC = r'''
## Việc của bạn — trả về JSON đúng schema
- "cau": 13 phần tử theo thứ tự, "ma" là "Câu 1", "Câu 2", …, "Câu 13"; "text" bắt đầu "\\textbf{Câu 1 (0,5 điểm).}[[br]]…" (điểm đúng như đề: Câu 7, Câu 10 là "0,75 điểm"; Câu 3, 4, 8, 11, 12, 13 là "1,0 điểm"). Câu có ý: mỗi ý một dòng bắt đầu "1) ", "2) " (Câu 3) hoặc "a) ", "b) " (Câu 4). Câu 6: "\\textbf{Câu 6 (0,5 điểm).} Chọn \\textbf{D}. (lí do một dòng) \\hfill \\textit{(0,5đ)}".
- "bieu_diem": tóm tắt điểm từng câu, dạng "\\textbf{Phần I (4,0đ):} Câu 1 $0{,}5$đ $-$ Câu 2 $0{,}5$đ $-$ Câu 3 $1{,}0$đ (mỗi ý $0{,}25$đ) …[[br]]\\textbf{Phần II (6,0đ):} …".
- "tru_diem": "\\textbf{Tổng: 10,0 điểm.} Học sinh giải cách khác đúng vẫn cho điểm tối đa từng phần." + lỗi trừ điểm đặc thù: Câu 8 không ghi điều kiện xác định hoặc không loại $x=-1$ trừ $0{,}25$đ; Câu 10 nhân với số mà quên/sai chiều bất đẳng thức thì không cho điểm từ bước đó; Câu 11 kết luận $8$ tuần hoặc $8{,}33$ tuần không cho điểm bước cuối; bài lập phương trình/bất phương trình thiếu điều kiện của ẩn trừ $0{,}25$đ; thiếu câu "Vậy" trừ $0{,}25$đ mỗi bài; Câu 9 thiếu căn cứ $n^2>0$ khi nhân trừ $0{,}25$đ.
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.

## Mẫu khuôn chữ (đáp án đề kiểm tra chương I lớp 9C đã duyệt — CHỈ xem cách trình bày, KHÔNG chép nội dung; lưu ý mẫu có chữ "suy ra" — ở đề này CẤM)
'''

PROMPT = (r'''Bạn là thợ soạn ĐÁP ÁN – HƯỚNG DẪN CHẤM đề kiểm tra Toán 9 (Đại số — chương II "Phương trình và bất phương trình bậc nhất một ẩn": phương trình tích, phương trình chứa ẩn ở mẫu, giải bài toán bằng cách lập phương trình, bất đẳng thức, bất phương trình bậc nhất một ẩn) cho học sinh lớp 9 TẦNG C (học lực trung bình, ôn thi vào 10 Hà Nội). Đề 90 phút, thang 10 điểm. Đề đã chốt (giáo viên lấy nguyên văn từ đề thi, SGK) — KHÔNG đổi đề, KHÔNG đổi số.

KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## ĐỀ (LaTeX, đúng như in cho học sinh). Phần I: Câu 1–6 (4,0 điểm); Phần II: Câu 7–13 (6,0 điểm).
''' + DE_TXT + "\n" + DAP_SO + BAREM + LUAT + VIEC)


def mau() -> str:
    raw = json.loads(MAU.read_text())
    kq = raw.get("ket_qua") or raw
    return "\n\n".join(c["text"] for c in kq["cau"] if c["ma"] in ("Câu 7", "Câu 8"))


def ghi(vid: str, prompt: str, schema: str, timeout: str) -> None:
    viec = {"id": vid, "model": "gemini-4-hydrogen-medium", "prompt": prompt, "files": [],
            "schema": schema, "timeout": timeout,
            "meta": {"loai": "de-kiem-tra", "seed_dich": "chuong-02 9C kiem-tra-chuong/"}}
    out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
    out.write_text(json.dumps(viec, ensure_ascii=False, indent=1))
    print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự)")


def main_sua(cau: list[str], chi_dan: str) -> None:
    raw = json.loads((REPO / "storage/gemini/xong/kt-9c-ch2-dap-an.json").read_text())
    kq = raw.get("ket_qua") or raw
    cu = "\n\n".join(f"[{c['ma']}]\n{c['text']}" for c in kq["cau"] if c["ma"] in cau)
    prompt = (r'''Bạn là thợ SỬA đáp án đề kiểm tra Toán 9 chương II (lớp 9 tầng C). KHÔNG chạy lệnh, KHÔNG mở file. Đề đã chốt — KHÔNG đổi đề, KHÔNG đổi số.

## ĐỀ các câu cần sửa
''' + "\n".join(dong_de(c) for c in cau) + "\n" + DAP_SO + BAREM + LUAT + r'''
## Bản cũ cần sửa
''' + cu + r'''

## Chỉ dẫn sửa của giáo viên
''' + chi_dan + r'''

## Việc của bạn — JSON đúng schema
- "cau": các câu đã sửa (chỉ các câu trên), mỗi phần tử {"ma": "Câu N", "text": "…"} cùng khuôn bản cũ (bắt đầu "\\textbf{Câu N (… điểm).}[[br]]", bước có điểm kết thúc " \\hfill \\textit{(0,25đ)}", tổng đúng điểm câu).
- "ghi_chu": chỗ nghi ngờ hoặc chuỗi rỗng.
''')
    ghi("kt-9c-ch2-sua", prompt, "scripts/gemini/schema/dap-an-kt-ch2-9c-sua.json", "900s")


def main():
    if "--sua" in sys.argv:
        i = sys.argv.index("--sua")
        return main_sua([c.strip() for c in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    ghi(VID, PROMPT + mau(), "scripts/gemini/schema/dap-an-kt-ch2-9c.json", "1200s")


if __name__ == "__main__":
    main()
