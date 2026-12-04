#!/usr/bin/env python3
"""Workflow script cho tool `run_workflow`: chia cụm subagent đọc ẢNH trang đề Vào 10 Hà Nội song song,
bóc tách nguyên văn từng bài/ý theo chuẩn 43 dạng D01–D43 + chấm T1–T8, rồi đẩy lên tab 47 cột của Sheet
'Phân dạng lớp 9' (1OuzuBOhfWQu5RQJ7BxRRpP98bs6aOin2xvN0udz8yqg).

Cách chạy trong chat mới (hoặc sau khi /compact):
  run_workflow(
      ScriptPath="/Users/admin/Documents/thaitd/Code/giaoanMathtech/scripts/workflow_boc_vao_10.py",
      Description="Bóc 161 đề Vào 10 Hà Nội và dựng tab Ngân hàng Vào 10 HN (47 cột)",
      Args={"wave_size": 6, "model": "flash", "push_sheet": True}
  )

Tham số Args (đều tuỳ chọn):
  • wave_size (int, mặc định 6): số subagent chạy đồng thời mỗi đợt (tránh nghẽn quota, xong đợt nào lưu đĩa đợt đó).
  • model (str, mặc định "flash"): "flash" | "inherit" | "pro".
  • only_lo (list[str], tuỳ chọn): chỉ chạy các lô chỉ định, vd ["lo-01", "lo-02"] để test nhanh.
  • push_sheet (bool, mặc định True): tự động gộp, kiểm định và đẩy lên Google Sheet sau khi bóc xong.
"""
import json
from pathlib import Path

_wf_args = globals().get("args") or {}
WAVE_SIZE = int(_wf_args.get("wave_size", 6))
MODEL_TIER = _wf_args.get("model", "flash")
ONLY_LO = set(_wf_args.get("only_lo") or [])
PUSH_SHEET = bool(_wf_args.get("push_sheet", True))

ROOT = Path(WORKSPACES[0])
WORK_DIR = ROOT / "storage" / "gemini" / "vao10-hn"
DS_LO_PATH = WORK_DIR / "ds_lo.json"

if not DS_LO_PATH.exists():
    raise RuntimeError(
        f"Chưa thấy {DS_LO_PATH} — hãy chạy `.venv/bin/python scripts/chuan_bi_boc_vao_10.py` trước."
    )

batches = json.loads(DS_LO_PATH.read_text(encoding="utf-8"))
if ONLY_LO:
    batches = [b for b in batches if b["lo_id"] in ONLY_LO]

DANH_MUC_43_DANG = """
[I] D01: Khái niệm PT & hệ hai PT bậc nhất hai ẩn | D02: Giải hệ hai PT bậc nhất hai ẩn (thế, cộng, phá ngoặc) | D03: Giải hệ quy về bậc nhất (đặt ẩn phụ căn, phân thức, |.|) | D04: Giải bài toán bằng cách lập hệ PT (chuyển động, năng suất, mua bán, % lãi suất, hình học) | D05: Hệ PT và đường thẳng chứa tham số m.
[II] D06: Giải PT bậc nhất một ẩn | D07: Giải PT tích | D08: Giải PT chứa ẩn ở mẫu | D09: Bất đẳng thức & cực trị/tối ưu đại số (Câu V đề Sở) | D10: Giải BPT bậc nhất một ẩn & toán thực tế lập BPT.
[III] D11: Khái niệm căn bậc hai, căn bậc ba, ĐKXĐ, √(A²)=|A| | D12: Biến đổi & tính biểu thức SỐ chứa căn | D13: Rút gọn biểu thức chứa căn có ẩn x (Câu II.2 đề Sở) | D14: Câu hỏi phụ sau rút gọn căn: tính giá trị tại x₀ (II.1), so sánh, BPT căn, tìm x để P nguyên, GTLN/GTNN của P (II.3) | D15: Giải PT chứa căn thức bậc hai.
[IV] D16: Hệ thức lượng cạnh & đường cao tam giác vuông | D17: Tỉ số lượng giác góc nhọn | D18: Hệ thức cạnh và góc - Giải tam giác vuông | D19: Ứng dụng thực tế TSLG (chiều cao, góc nâng/hạ).
[V] D20: Đường tròn, đối xứng, đường kính - dây cung | D21: Vị trí tương đối đường thẳng & đường tròn - Chứng minh tiếp tuyến | D22: Tính chất hai tiếp tuyến cắt nhau | D23: Vị trí tương đối hai đường tròn | D24: Bài toán hình học tổng hợp về đường tròn (hệ thức tích đồng dạng, song song, vuông góc, thẳng hàng, đồng quy, cố định, cực trị hình, quạt/vành khuyên).
[VI] D25: Hàm số y = ax² và đồ thị Parabol | D26: Tương giao Parabol (P) và đường thẳng (d) [chương trình cũ → gắn loai_ngay="L2" nếu yêu cầu tương giao (P)&(d)] | D27: Giải PT bậc hai một ẩn (Δ, nhẩm nghiệm) | D28: Định lí Viète và ứng dụng (biểu thức đối xứng / không đối xứng, tìm m — Câu III.3 đề Sở) | D29: Giải bài toán bằng cách lập PT bậc hai (chuyển động, năng suất, thực tế — Câu III.1 đề Sở).
[VII] D30: Bảng tần số & tần số tương đối (dữ liệu rời) | D31: Đọc/vẽ biểu đồ tần số & tần số tương đối | D32: Bảng tần số & biểu đồ tần số tương đối GHÉP NHÓM [a; b) (Câu I.1 đề Sở) | D33: Phân tích, so sánh mẫu số liệu thống kê.
[VIII] D34: Không gian mẫu Ω và biến cố | D35: Tính xác suất cổ điển P(A)=n(A)/n(Ω) (1 hoặc 2 hành động — Câu I.2 đề Sở) | D36: Xác suất thực nghiệm.
[IX] D37: Đường tròn ngoại tiếp & nội tiếp tam giác | D38: Tứ giác nội tiếp đường tròn (chứng minh 4 điểm cùng thuộc đường tròn, góc nội tiếp bắc cầu — Câu IV.2a/b đề Sở) | D39: Đa giác đều & phép quay [ngoài trọng tâm thi → lưu ý].
[X] D40: Hình trụ (Sxq, Stp, V, thực tế — Câu IV.1 đề Sở) | D41: Hình nón (Sxq, V, thực tế) | D42: Hình cầu (S mặt cầu, V, thực tế) | D43: Khối ghép (trụ+nón, trụ+bán cầu, vật chìm mực nước) & tối ưu hình không gian.
""".strip()

BATCH_RESULT_SCHEMA = {
    "type": "object",
    "properties": {
        "lo_id": {"type": "string"},
        "so_de_da_boc": {"type": "integer"},
        "so_ban_ghi": {"type": "integer"},
        "ghi_chu": {"type": "string"},
    },
    "required": ["lo_id", "so_de_da_boc", "so_ban_ghi", "ghi_chu"],
}


def _is_batch_done(b: dict) -> bool:
    p = ROOT / b["out_json"]
    if not p.exists() or p.stat().st_size < 50:
        return False
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return isinstance(data, list) and len(data) >= b["so_de"] * 3
    except Exception:
        return False


def _build_batch_prompt(b: dict) -> str:
    out_abs = (ROOT / b["out_json"]).as_posix()
    lines = []
    for d in b["de"]:
        imgs = ", ".join((ROOT / img).as_posix() for img in d["anh_trang_de"])
        lines.append(
            f"- Mã đề `{d['ma_de']}` | Nguồn: \"{d['nguon_ten']}\" | Loại nguồn: \"{d['loai_nguon']}\" | "
            f"File PDF gốc: `{d['file']}` (tổng {d['tong_trang_pdf']} trang) | Ảnh trang đề cần mở: {imgs}"
        )
    ds_de_str = "\n".join(lines)

    return f"""Nhiệm vụ: Bóc tách NGUYÊN VĂN toàn bộ câu hỏi của **{b['so_de']} đề thi Hà Nội** thuộc lô `{b['lo_id']}` từ ảnh chụp trang đề và ghi ra file JSON `{out_abs}`.

### 1. Danh sách đề & đường dẫn tuyệt đối ảnh PNG phải mở bằng `read_file`
{ds_de_str}

### 2. Quy tắc đọc ảnh & tách bài (BẮT BUỘC TUÂN THỦ)
- Mở ĐỦ tất cả ảnh PNG của từng đề bằng `read_file` (có thể gọi song song nhiều `read_file` trong 1 lượt). Tuyệt đối KHÔNG dùng `pdftotext`/OCR để chép đề, KHÔNG bịa hoặc sửa số liệu đề.
- Nếu trang ảnh cuối của một đề chưa thấy hết đề (chưa đủ 5 bài / chưa tới chữ HẾT và `tong_trang_pdf` còn trang tiếp theo), hãy chạy `pdftoppm -png -r 130 -f <trang_tiếp> -l <trang_tiếp> -singlefile <PDF> <out>` để xem thêm trang đề còn thiếu; bỏ qua hoàn toàn phần Đáp án / Hướng dẫn chấm.
- **Cách tách đơn vị bản ghi (khớp chuẩn tab `Ngân hàng câu` 47 cột):**
  1. Mỗi **bài độc lập** tách riêng thành 1 bản ghi: ví dụ Bài I có `1)` Thống kê và `2)` Xác suất độc lập nhau ⇒ tách làm 2 bản ghi riêng (`bai_nhan`: `"Bài I.1"`, `"Bài I.2"`). Tương tự Bài III có `1)` Lập PT, `2)` Lập hệ, `3)` Viète/PT bậc hai độc lập ⇒ tách 3 bản ghi riêng (`"Bài III.1"`, `"Bài III.2"`, `"Bài III.3"`). Bài IV có `1)` Hình khối thực tế và `2)` Hình đường tròn độc lập ⇒ tách `"Bài IV.1"` và `"Bài IV.2"`. Bài V tối ưu ⇒ `"Bài V"`. Nếu đề có câu Trắc nghiệm rời ⇒ mỗi câu trắc nghiệm là 1 bản ghi (chép đủ A, B, C, D).
  2. Với **bài nhiều ý dùng chung giả thiết** (như `Bài II` rút gọn căn có ý `1, 2, 3` hoặc `Bài IV.2` hình phẳng có ý `a, b, c`): giữ chung trong **1 bản ghi**, chép đầy đủ lời dẫn chung + xuống dòng từng ý `1) ...\\n2) ...\\n3) ...` (hoặc `a) ...\\nb) ...\\nc) ...`), đồng thời khai mảng `y` chi tiết cho từng ý!
  3. Ký hiệu toán học viết sạch sẽ, rõ ràng kiểu Unicode/text dễ đọc trên Google Sheets (như `√x`, `x²`, `△ABC`, `∠AOB = 90°`, `⊥`, `∥`, `π`, `(x + 2)/(√x - 1)`), KHÔNG để mã LaTeX thô kiểu `\\frac`, `\\sqrt`, `\\widehat`. Nếu đề có bảng số liệu hoặc biểu đồ/hình vẽ: mô tả/kẻ gọn bảng số liệu dạng text rõ ràng ngay trong `de` và đặt `"co_hinh": true`.

### 3. Bảng 43 Mã dạng chuẩn hóa `D01`–`D43`
{DANH_MUC_43_DANG}

### 4. Cấu trúc mỗi phần tử JSON trong mảng ghi ra `{out_abs}`
Mỗi bản ghi trong mảng JSON có đúng các trường sau:
```json
{{
  "id": "v10-001-I1",
  "ma_de": "v10-001",
  "bai_nhan": "Bài I.1",
  "nguon": "<chép từ Nguồn của đề>, Bài I.1",
  "loai_nguon": "<chép từ Loại nguồn của đề>",
  "nam_dau": 2025,
  "file": "<đường dẫn tương đối file PDF>",
  "anh": "<đường dẫn tương đối ảnh trang chứa câu này>",
  "de": "<đề bài nguyên văn, rõ ràng>",
  "fmt": "Tự luận",
  "thuc_te": true,
  "co_hinh": false,
  "muc": "NB",
  "ma_dang_chinh": "D32",
  "cau_so": "I.1",
  "y": [
    {{"nhan": "", "muc": "NB", "ma_dang": "D32", "cau_so": "I.1"}}
  ],
  "ky_thuat": "Đọc biểu đồ cột ghép nhóm, tính tần số tương đối f = m/N · 100%",
  "loai_ngay": "",
  "can_soat": "",
  "t": [2, 2, 2, 1, 1, 2, 2, 1],
  "ly_do_cham": "Câu I.1 chuẩn cấu trúc đề Sở Hà Nội, số liệu thực tế gọn đẹp.",
  "ghi_chu": ""
}}
```
Lưu ý trường:
- `"id"`: `<ma_de>-<ký hiệu bài viết liền không dấu chấm>`, đảm bảo DUY NHẤT trong toàn lô (vd `v10-001-I1`, `v10-001-II`, `v10-001-IV2`).
- `"fmt"`: một trong `"Tự luận"`, `"Trắc nghiệm chọn đáp án"`, `"Trắc nghiệm đúng sai"`, `"Trả lời ngắn"`, `"Điền khuyết"`.
- `"muc"`: mức cao nhất của bản ghi (`"NB"`, `"TH"`, `"VD"`, `"VDC"`).
- `"cau_so"`: vị trí tương ứng trong đề Sở Hà Nội (`"I.1"`, `"I.2"`, `"II"`, `"II.1"`, `"II.2"`, `"II.3"`, `"III.1"`, `"III.2"`, `"III.3"`, `"IV.1"`, `"IV.2"`, `"V"`, hoặc `"Khác"`).
- `"loai_ngay"`: để `""` nếu hợp lệ; ghi `"L2"` nếu câu thuộc dạng tương giao Parabol–đường thẳng cũ (`D26`) hoặc ngoài chuẩn SGK KNTT; `"L3"` nếu số liệu lỗi/xấu bất thường.
- `"t"`: mảng đúng **8 số nguyên từ 0 đến 2** tương ứng `[T1 Trọng tâm SGK, T2 Ý toán, T3 Bối cảnh/cấu hình, T4 Phân hoá ý con, T5 Bẫy lỗi sai kinh điển, T6 Vừa sức & nghiệm đẹp, T7 Sát khuôn đề thi HN, T8 Khả năng mở rộng]`. Chấm khách quan, thực chất (không cho 2 tràn lan; câu 1 ý không phân hoá thì T4=0 hoặc 1).

### 5. Kiểm tra trước khi kết thúc
1. Dùng `write_file` (Overwrite=true) ghi mảng JSON ra `{out_abs}`.
2. Chạy lệnh kiểm định nhanh bằng `run_command`:
   `.venv/bin/python -c "import json; d=json.load(open('{out_abs}')); assert isinstance(d, list) and len(d)>={b['so_de']*3}; print('OK:', len(d))"`
3. Gọi tool `finish` trả kết quả tóm tắt theo schema.
"""


todo_batches = [b for b in batches if not _is_batch_done(b)]
done_before = len(batches) - len(todo_batches)
log(f"Tổng số lô: {len(batches)} | Đã có sẵn trên đĩa: {done_before} | Cần bóc: {len(todo_batches)}")

for w_idx in range(0, len(todo_batches), WAVE_SIZE):
    wave = todo_batches[w_idx : w_idx + WAVE_SIZE]
    wave_no = (w_idx // WAVE_SIZE) + 1
    total_waves = (len(todo_batches) + WAVE_SIZE - 1) // WAVE_SIZE
    phase(f"Đợt {wave_no}/{total_waves}: Bóc song song {len(wave)} lô ({wave[0]['lo_id']}..{wave[-1]['lo_id']})")
    results = await parallel(
        wave,
        lambda b: agent(
            prompt=_build_batch_prompt(b),
            schema=BATCH_RESULT_SCHEMA,
            role=f"Bóc đề {b['lo_id']} ({b['so_de']} đề)",
            model=MODEL_TIER,
        ),
    )
    for r in results:
        log(f"  ✓ {r['lo_id']}: {r['so_de_da_boc']} đề → {r['so_ban_ghi']} bản ghi ({r['ghi_chu']})")

if PUSH_SHEET:
    phase("Gộp, kiểm định cổng & Đẩy lên tab 'Ngân hàng Vào 10 HN' (47 cột)")
    push_summary = await agent(
        prompt=(
            f"Chạy lệnh sau tại `{ROOT.as_posix()}` bằng `run_command` để kiểm định toàn bộ các lô đã bóc, "
            f"sinh snapshot repo và đẩy lên tab 47 cột `Ngân hàng Vào 10 HN` của Sheet Phân dạng lớp 9:\n"
            f"`.venv/bin/python scripts/day_ngan_hang_vao_10_sheet.py --push`\n"
            f"Nếu có bất kỳ bản ghi lỗi định dạng nào được báo ra, hãy sửa đúng file `lo-XX.json` tương ứng rồi chạy lại "
            f"cho tới khi lệnh in thành công 0 lỗi, sau đó trả tóm tắt qua `finish`."
        ),
        schema={"type": "string"},
        role="Gác cổng & Đẩy Google Sheet 47 cột",
        model="inherit",
    )
    log(push_summary)
