#!/usr/bin/env python3
"""Giao Gemini dựng Phiếu 2 ch.X 9C (20/11/2026) — 3 việc: mở đầu + ghi chú GV, trên lớp, BTVN.

Sơ đồ (ĐỀ chốt, hình máy vẽ, thẻ, dang_id, hints, đáp số máy kiểm) do Claude chốt ở so_do_p2_ch10_9c.py.
Thẻ lý thuyết chép nguyên Phiếu 1 (người lắp làm). Gemini viết: lời giải, ví dụ điền khuyết, mở đầu, nhắc lại,
ghi chú GV.

    .venv/bin/python scripts/gemini/viec_dung_p2_ch10_9c.py
    python3 scripts/gemini/tho.py --song-song 3     (dung-p2-ch10-9c-lt / -lop / -btvn)
    .venv/bin/python scripts/gemini/lap_p2_ch10_9c.py [--ghi]
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from so_do_p2_ch10_9c import cho_tho, danh_so_hinh, khoi_bai, KHOI  # noqa: E402
from viec_dung_p1_ch10_9c import CHUNG, LUAT_LOI_GIAI, LUAT_VI_DU  # noqa: E402

SEED = ("inputs/seeds/lop-9/hinh-hoc/lop-c/chuong-10-hinh-khoi-trong-thuc-tien/"
        "phieu-2-luyen-tap-chung-chuong-x.json")
VID_LT, VID_LOP, VID_BTVN = "dung-p2-ch10-9c-lt", "dung-p2-ch10-9c-lop", "dung-p2-ch10-9c-btvn"
TEP = "storage/gemini/tep/p2-ch10-9c"
TRANG_LOP = [96, 99, 104, 106]
TRANG_BTVN = [96, 99, 106, 107]
MODEL = "gemini-4-hydrogen-medium"

SO = danh_so_hinh()
DE_DICH = cho_tho(next(k for k in khoi_bai() if k["nhan"] == "Bài 4."), SO)

CHUNG2 = CHUNG.replace(
    'một buổi 90 phút gồm Bài 31 Hình trụ và hình nón, Bài 32 Hình cầu',
    'PHIẾU 2 — Luyện tập chung chương X: 45 phút luyện tập rồi 45 phút kiểm tra chương; học sinh đã học đủ sáu '
    'công thức trụ, nón, cầu ở Phiếu 1')
assert CHUNG2 != CHUNG


def so_do(chang):
    dong = []
    for k in KHOI:
        if k.get("chang") not in chang:
            continue
        if "tieu_de" in k:
            dong.append(f"- [TIÊU ĐỀ MẠCH — người lắp tự chèn] {k['tieu_de']}")
            continue
        dau = f"- {k['nhan']} " + ("(VÍ DỤ)" if k["ht"] == "vi_du" else
                                   f"tier={k['tier']} dang_id={k['dang']} level={k['level']} hình thức={k['ht']}")
        dong.append(f"{dau} mã={k['ma']}\n    ĐỀ: {cho_tho(k, SO)}\n    GHI CHÚ: {k['ghi']}")
    return "\n".join(dong)


def anh(ds):
    return [f"{TEP}/sgk9t2-tr{p}.png" for p in ds]


PROMPT_LT = CHUNG2 + r'''
## Việc A: mở đầu, nhắc lại, ghi chú giáo viên (KHÔNG viết thẻ lý thuyết — người lắp chép từ Phiếu 1)
Đầu ra JSON: {"opener_text","review_note","concept_blocks":[],"mindmap":{},"teacher_notes":{"review","concept","practice1","practice2","reflection"},"ghi_chu"}.

1. "opener_text" (chặng Khám phá, 4–6 dòng nối [[br]]): chép phần đầu đề đích (Bài 4 cuối Luyện tập 2, đề tuyển sinh lớp 10 Hà Nội 2026--2027: xô hình trụ, múc mỗi lần $80\%$ thể tích xô để đổ đầy bể $150$ lít) trong \emph{\textquotedblleft…\textquotedblright} (rút gọn, không chép mô tả hình), rồi nêu: để làm bài cần tính được diện tích xung quanh và thể tích của xô, đổi lít ra centimét khối, và biết vì sao số xô phải lấy số tự nhiên đủ để đổ đầy bể (làm tròn lên). Thêm một dòng: buổi luyện tập còn ôn thể tích khối ghép, khối bị khoét và bài lật ngược chai. Kết: đề này là Bài 4. Không xưng hô, không điểm số.
   Đề đích: ''' + DE_DICH + r'''
2. "review_note" (Nhắc lại), mỗi mục một dòng "$\bullet$\; …" nối [[br]]: bán kính bằng nửa đường kính $r=\frac{d}{2}$ · thể tích hình hộp chữ nhật $V=a\cdot b\cdot c$ (lớp 7) · đổi đơn vị: $1$ lít $=1$ dm$^3=1000$ cm$^3$, $1$ m$^3=1000$ lít · tìm $m\%$ của một số: $a\cdot\frac{m}{100}$ · làm tròn số đến hàng đơn vị, hàng phần mười (lớp 7).
3. "teacher_notes" (ngắn, cách tổ chức dạy, không điểm số; tổng 45 phút rồi kiểm tra chương 45 phút):
   review: 3 phút — đọc đề đích Bài 4, chỉ ra các việc cần làm, chưa giải. Gọi học sinh đọc lại sáu công thức ở mục Kiến thức cần nhớ.
   concept: 2 phút — chỉ hỏi nhanh: công thức nào dùng bán kính, công thức nào có hệ số $\frac{1}{3}$, $\frac{4}{3}$.
   practice1: khoảng 13 phút — Bài 1 trả lời miệng. Ví dụ 1 giáo viên làm cùng lớp, học sinh điền ô, nhấn: phần còn lại bằng khối lớn trừ khối bị khoét. Bài 2, Bài 3 trắc nghiệm, gọi học sinh giải thích vì sao loại các phương án còn lại (quên chia đôi khối cầu, lấy đường kính làm bán kính).
   practice2: khoảng 27 phút — Ví dụ 2 giáo viên làm cùng lớp (chia thể tích bồn cho thể tích thùng). Bài 4 (đề đích): ý a), b) trả lời miệng, ý c) học sinh làm cá nhân như đi thi khoảng 15 phút rồi gọi lên bảng, nhấn số xô phải làm tròn lên và thử lại với $16$ xô.
   reflection: bài tập về nhà Bài 5--8 in thành phiếu riêng, khoảng 40 phút. Buổi sau trả kiểm tra chương và chữa Bài 8 (lật ngược chai) trước.
4. "ghi_chu": điều bạn nghi ngờ (nếu có).
'''

PROMPT_LOP = CHUNG2 + LUAT_LOI_GIAI + LUAT_VI_DU + r'''
## Việc B: lời giải các bài và ví dụ của 2 chặng LUYỆN TẬP trên lớp (Bài 1–4, Ví dụ 1–2)
Được giao ảnh SGK ''' + ", ".join(f"sgk9t2-tr{p}.png" for p in TRANG_LOP) + r''' để theo đúng nhịp và kí hiệu lời giải SGK (Ví dụ 1 chép theo lời giải SGK trang 106).
Bài 4 c) là bài vận dụng học sinh tự làm: lời giải đủ các bước như bài thi (thể tích mỗi lần múc, đổi lít, chia, lý do lấy $17$ xô và thử lại $16$ xô chưa đủ). Ý a), b) đã có kết quả thì ý c) mở bằng "Theo câu b), …".
Đầu ra {"sua":[…mọi Ví dụ và Bài theo đúng thứ tự sơ đồ…],"ghi_chu":"…"}. Không trả tiêu đề mạch.

## Sơ đồ (đúng thứ tự)
''' + so_do({"practice1", "practice2"}) + "\n"

PROMPT_BTVN = CHUNG2 + LUAT_LOI_GIAI + r'''
## Việc C: lời giải BÀI TẬP VỀ NHÀ (Bài 5–8)
Được giao ảnh SGK ''' + ", ".join(f"sgk9t2-tr{p}.png" for p in TRANG_BTVN) + r''' để theo đúng nhịp lời giải SGK (Bài 6 là Bài tập 10.12 trang 107).
Đầu ra {"sua":[4 bài theo đúng thứ tự],"ghi_chu":"…"}. Lời giải đầy đủ như trên lớp. Học sinh làm vào vở.

## Sơ đồ (đúng thứ tự)
''' + so_do({"reflection"}) + "\n"


def main():
    viec = [(VID_LT, PROMPT_LT, "scripts/gemini/schema/ly-thuyet-phieu.json", []),
            (VID_LOP, PROMPT_LOP, "scripts/gemini/schema/sua-bai-phieu.json", anh(TRANG_LOP)),
            (VID_BTVN, PROMPT_BTVN, "scripts/gemini/schema/sua-bai-phieu.json", anh(TRANG_BTVN))]
    for vid, prompt, schema, files in viec:
        v = {"id": vid, "model": MODEL, "prompt": prompt, "files": files, "schema": schema,
             "timeout": "1800s", "meta": {"loai": "dung-p2-ch10-9c", "seed": SEED}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
        print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự, {len(files)} ảnh)")


if __name__ == "__main__":
    main()
