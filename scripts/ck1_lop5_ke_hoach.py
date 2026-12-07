#!/usr/bin/env python3
"""KẾ HOẠCH Ô (chuẩn CV 6950/SGDĐT-GDTrH-GDTH ngày 04/12/2026) — 3 đề ÔN TẬP + 3 đề CHÍNH THỨC CK1 Toán 5 KNTT.

Khung chuẩn 40 phút, thang 10,0 điểm:
  PHẦN I (4,0đ = 8 câu × 0,5đ): ĐỦ 3 hình thức (5 TN 4 lựa chọn + 2 Điền khuyết + 1 Đúng-Sai 2 ý × 0,25đ)
    Mức Phần I: 6 câu M1 (3,0đ) + 2 câu M2 (1,0đ).
    C1 (M1, TN, D01): Đọc/viết/giá trị chữ số STP
    C2 (M1, TN, D02): So sánh / sắp xếp STP
    C3 (M1, Điền, D03): Làm tròn STP
    C4 (M1, TN, D13): Nhân/chia nhẩm STP với 10, 100, 0,1…
    C5 (M1, Điền, D05 [+ D04 ở đề ôn]): Đổi đơn vị đo diện tích (km², ha, m², dm², cm²)
    C6 (M2, Đ-S, D18/D19): 2 ý Đúng/Sai về hình tam giác / hình thang
    C7 (M2, TN, D20): Chu vi / diện tích đường tròn
    C8 (M1, TN, D06/D07): Phân số thập phân / hỗn số
  PHẦN II (6,0đ = ĐÚNG 4 bài tự luận — chuẩn 03–04 bài CV 6950):
    B1 (2,0đ, M1, TL): Đặt tính rồi tính (4 phép tính STP: +, −, ×, :)
    B2 (1,0đ, M2, TL): 2 ý × 0,5đ — a) Tính giá trị biểu thức STP (D14) / thuận tiện (D15), b) Phép tính phân số/hỗn số (D08) hoặc thuận tiện (D15)
    B3 (2,0đ, M2: 1,0đ + M3: 1,0đ, TL): Bài toán thực tế hình thang / hình tam giác (D22: 2 ý a, b)
    B4 (1,0đ, M3, TL): Bài toán tư duy số thập phân / tính nhanh (D25)

Tổng hợp mức độ (đúng chuẩn CV 6950): M1 = 5,0đ (50%) · M2 = 3,0đ (30%) · M3 = 2,0đ (20%).
Mỗi tham chiếu chỉ dùng MỘT lần trong cả 6 đề (đề chính thức không lặp câu đề ôn).
"""

# (ô, [ref …], ghi chú cho thợ Hydrogen)
DE = {}
DE["on1"] = [
    ("C1", ["ck1-2526-vinhbao#1a"], "TN 4 phương án"),
    ("C2", ["ck1-2425-khanhthuy#2b"], "TN 4 phương án"),
    ("C3", ["ck1-2425-chiengen#3"], "đổi thành Điền khuyết (2 chỗ hoặc 1 chỗ viết số làm tròn)"),
    ("C4", ["ck1-2425-lienhiep#I.2"], "TN 4 phương án"),
    ("C5", ["gk1-2425-hongquang#I.3", "ck1-2425-lienhiep#II.1a"], "Điền khuyết 2 ý × 0,25đ (a: đổi km² -> ha D05, b: đổi độ dài dạng STP D04)"),
    ("C6", ["ck1-2425-khanhthuy#3a"], "đổi thành Đúng–Sai 2 ý × 0,25đ xoay quanh tam giác đáy 13,2 cm, cao 4,5 cm (a: diện tích là 29,7 cm², b: phát biểu sai để HS phân biệt quên chia 2)"),
    ("C7", ["ck1-2526-vinhbao#5"], "TN 4 phương án, có hình tròn bán kính 6 cm (TikZ)"),
    ("C8", ["ck1-2526-donghoa#1a"], "TN 4 phương án (hỗn số -> STP)"),
    ("B1", ["ck1-2425-chiengen#7a", "ck1-2425-chiengen#7b", "ck1-2425-chiengen#7c", "ck1-2425-chiengen#7d"], "4 phép tính × 0,5đ = 2,0đ"),
    ("B2", ["ck1-2425-chiengen#8a", "gk1-2425-longbien#II.4a"], "2 ý × 0,5đ = 1,0đ: a) biểu thức STP, b) cộng hai phân số khác mẫu số"),
    ("B3", ["ck1-2526-vinhbao#10a", "ck1-2526-vinhbao#10b"], "2,0đ (a: 1,0đ M2 tính diện tích hình thang ABCD có TikZ; b: 1,0đ M3 sản lượng thóc)"),
    ("B4", ["ck1-2425-khanhthuy#8"], "1,0đ M3 tính bằng cách thuận tiện nhất (nguyên gốc 1đ)"),
]
DE["on2"] = [
    ("C1", ["ck1-2425-tanhoa#2"], "TN 4 phương án"),
    ("C2", ["ck1-2526-donghoa#2b"], "TN 4 phương án"),
    ("C3", ["ck1-2526-vinhbao#4a"], "giữ nguyên Điền khuyết"),
    ("C4", ["ck1-2526-vinhbao#2"], "TN 4 phương án"),
    ("C5", ["gk1-2425-minhkhai#5b", "ck1-2526-myanhung#7a"], "Điền khuyết 2 ý × 0,25đ (a: đổi km² ha -> km² D05, b: đổi khối lượng dạng STP D04)"),
    ("C6", ["ck1-2526-myanhung#4a", "ck1-2526-myanhung#4b"], "giữ nguyên Đúng–Sai 2 ý × 0,25đ; vẽ tam giác ABC trên lưới ô vuông, đường cao AH"),
    ("C7", ["ck1-2425-lienhiep#I.4"], "TN 4 phương án (thêm phương án D cho đủ 4, đáp án 27,632 dm)"),
    ("C8", ["gk1-2526-chuvanan#3"], "TN 4 phương án (đổi hỗn số thành phân số)"),
    ("B1", ["ck1-2425-khanhthuy#5a", "ck1-2425-khanhthuy#5b", "ck1-2425-khanhthuy#5c", "ck1-2425-tanhoa#8b"], "4 phép tính × 0,5đ = 2,0đ"),
    ("B2", ["ck1-2526-nguyenvantroi#7a", "ck1-2526-donghoa#8a"], "2 ý × 0,5đ = 1,0đ: a) biểu thức STP, b) tính bằng cách thuận tiện"),
    ("B3", ["ck1-2526-myanhung#8"], "2,0đ (a: 1,0đ M2 diện tích mảnh vườn hình thang; b: 1,0đ M3 diện tích trồng hoa hồng)"),
    ("B4", ["ck1-2425-lienhiep#II.6"], "1,0đ M3 tính nhanh dãy số thập phân 0,1 + 0,2 + ... + 10"),
]
DE["on3"] = [
    ("C1", ["ck1-2526-donghoa#1b"], "TN 4 phương án"),
    ("C2", ["ck1-2526-nguyenvantroi#2a"], "TN 4 phương án"),
    ("C3", ["ck1-2526-donghoa#2a"], "giữ Điền khuyết 2 chỗ (hàng phần trăm, hàng phần mười), mỗi chỗ 0,25đ"),
    ("C4", ["ck1-2526-myanhung#1"], "TN 4 phương án"),
    ("C5", ["gk1-2526-ngoclam#4a", "ck1-2526-nguyenvantroi#9b"], "Điền khuyết 2 ý × 0,25đ (a: đổi km² ha -> ha D05, b: đổi khối lượng tạ kg dạng STP D04)"),
    ("C6", ["ck1-2526-myanhung#2"], "đổi thành Đúng–Sai 2 ý × 0,25đ về công thức & tính diện tích hình tam giác (có hình nhỏ minh hoạ)"),
    ("C7", ["ck1-2526-vinhbao#6"], "đổi thành TN 4 phương án (diện tích hình tròn d = 16 dm)"),
    ("C8", ["ck1-2425-chiengen#2"], "TN 4 phương án (phần nguyên của hỗn số)"),
    ("B1", ["ck1-2425-lienhiep#II.2a", "ck1-2425-lienhiep#II.2b", "ck1-2425-lienhiep#II.2c", "ck1-2425-lienhiep#II.2d"], "4 phép tính × 0,5đ = 2,0đ"),
    ("B2", ["ck1-2526-vinhbao#9", "gk1-2526-ngoclam#9a"], "2 ý × 0,5đ = 1,0đ: a) biểu thức STP, b) trừ hai hỗn số"),
    ("B3", ["ck1-2425-khanhthuy#6"], "2,0đ (tách 2 ý: a: 1,0đ M2 tính diện tích thửa ruộng hình thang; b: 1,0đ M3 tính số kg rau thu được)"),
    ("B4", ["gk1-2425-hongquang#II.4"], "1,0đ M3 tìm số thập phân ban đầu khi dịch dấu phẩy"),
]
DE["ct1"] = [
    ("C1", ["ck1-2526-nguyenvantroi#1a"], "TN 4 phương án"),
    ("C2", ["ck1-2425-lienhiep#I.3a"], "đổi thành TN 4 phương án (xếp theo thứ tự từ lớn đến bé)"),
    ("C3", ["gk1-2526-nguyenvantroi#2b"], "đổi thành Điền khuyết (viết số thập phân làm tròn đến số tự nhiên gần nhất)"),
    ("C4", ["ck1-2425-tanhoa#5"], "TN 4 phương án"),
    ("C5", ["gk1-2526-nguyenvantroi#5b", "gk1-2526-nguyenvantroi#5d"], "Điền khuyết 2 ý × 0,25đ đổi đơn vị diện tích (ha -> km² và ha m² -> m²)"),
    ("C6", ["ck1-2526-donghoa#7"], "chuyển sang Đúng–Sai 2 ý × 0,25đ M2 trên lưới ô vuông 8×5: a) diện tích hình thang AECD = 27,5 cm² (Đ), b) diện tích hình tam giác EBC = 25 cm² (S)"),
    ("C7", ["ck1-2425-khanhthuy#3b"], "đổi thành TN 4 phương án, có hình nửa hình tròn đường kính 6 cm"),
    ("C8", ["gk1-2526-nguyenvantroi#2a"], "TN 4 phương án (hỗn số -> STP)"),
    ("B1", ["ck1-2526-donghoa#5a", "ck1-2526-donghoa#5b", "ck1-2526-donghoa#5c", "ck1-2526-donghoa#5d"], "4 phép tính × 0,5đ = 2,0đ"),
    ("B2", ["ck1-2425-chiengen#8b", "gk1-2526-ngoclam#9b"], "2 ý × 0,5đ = 1,0đ: a) biểu thức STP, b) chia hai hỗn số"),
    ("B3", ["ck1-2526-donghoa#6"], "2,0đ (tách 2 ý: a: 1,0đ M2 tính diện tích thửa ruộng hình thang; b: 1,0đ M3 tính số tạ rau thu được)"),
    ("B4", ["ck1-2526-vinhbao#11b"], "1,0đ M3 quãng đường 4 nửa đường tròn nối tiếp AB = 24 m (có TikZ)"),
]
DE["ct2"] = [
    ("C1", ["ck1-2526-vinhbao#1b"], "TN 4 phương án"),
    ("C2", ["gk1-2425-longbien#I.1c"], "TN 4 phương án"),
    ("C3", ["gk1-2526-donghoa#2b"], "giữ nguyên Điền khuyết (làm tròn 125,451 đến hàng phần mười)"),
    ("C4", ["ck1-2526-nguyenvantroi#5b"], "đổi thành TN 4 phương án chọn dấu >, <, ="),
    ("C5", ["gk1-2526-nguyenvantroi#5a", "gk1-2526-nguyenvantroi#5c"], "Điền khuyết 2 ý × 0,25đ đổi đơn vị diện tích (km² -> m² và m² -> ha m²)"),
    ("C6", ["tt-2526-kntt#d3b4a", "tt-2526-kntt#d3b4d"], "Đúng–Sai 2 ý × 0,25đ: a) diện tích hình tam giác (Đ), b) chiều cao hình thang (S)"),
    ("C7", ["tt-2526-kntt#d4c3"], "TN 4 phương án M2: diện tích hình tròn đường kính 3,4 dm"),
    ("C8", ["gk1-2425-hongquang#I.4"], "TN 4 phương án (chuyển hỗn số thành phân số thập phân)"),
    ("B1", ["ck1-2526-myanhung#6a", "ck1-2526-myanhung#6b", "ck1-2526-nguyenvantroi#6a", "ck1-2526-myanhung#6c"], "4 phép tính × 0,5đ = 2,0đ"),
    ("B2", ["ck1-2526-nguyenvantroi#7b", "gk1-2526-donghoa#8a"], "2 ý × 0,5đ = 1,0đ: a) biểu thức STP, b) tính thuận tiện biểu thức phân số"),
    ("B3", ["tt-2526-kntt#ca1b4"], "2,0đ (a: 1,0đ M2 tính diện tích thửa ruộng hình thang; b: 1,0đ M3 sản lượng thóc)"),
    ("B4", ["tt-2526-kntt#d1b5"], "1,0đ M3 tìm số thập phân A dịch dấu phẩy sang phải 2 hàng (tổng 360,5498)"),
]
DE["ct3"] = [
    ("C1", ["ck1-2425-tanhoa#1"], "TN 4 phương án"),
    ("C2", ["ck1-2526-vinhbao#4b"], "đổi thành TN 4 phương án"),
    ("C3", ["gk1-2526-ngoclam#3a"], "đổi thành Điền khuyết (làm tròn số Pi 3,141592... đến hàng phần trăm)"),
    ("C4", ["ck1-2526-nguyenvantroi#5a"], "đổi thành TN 4 phương án chọn dấu >, <, ="),
    ("C5", ["gk1-2526-donghoa#3c", "gk1-2425-longbien#II.3c"], "Điền khuyết 2 ý × 0,25đ đổi đơn vị diện tích (ha m² -> m² và km² ha -> ha)"),
    ("C6", ["ck1-2425-lienhiep#I.5"], "Đúng–Sai 2 ý × 0,25đ: a) diện tích hình thang (ck1-2425-lienhiep#I.5), b) diện tích hình tam giác (củng cố không quên chia 2)"),
    ("C7", ["tt-2526-kntt#d1c3"], "TN 4 phương án: chu vi hình tròn đường kính 23 cm"),
    ("C8", ["gk1-2425-minhkhai#2b"], "TN 4 phương án (chuyển hỗn số thành STP)"),
    ("B1", ["ck1-2526-vinhbao#7a", "ck1-2526-vinhbao#7b", "ck1-2526-vinhbao#7c", "ck1-2526-vinhbao#7d"], "4 phép tính × 0,5đ = 2,0đ"),
    ("B2", ["ck1-2526-vinhbao#11a", "gk1-2526-nguyenvantroi#6a"], "2 ý × 0,5đ = 1,0đ: a) tính bằng cách thuận tiện STP, b) cộng hai phân số khác mẫu"),
    ("B3", ["ck1-2425-lienhiep#II.5"], "2,0đ (a: 1,0đ M2 tính diện tích mảnh vườn hình thang; b: 1,0đ M3 tính phần đất còn lại sau khi xây ao hình tròn)"),
    ("B4", ["gk1-2425-hongquang#II.5"], "1,0đ M3 tìm 5 số thập phân x biết 0,4 < x < 0,5"),
]

DIEM = {"C1": 0.5, "C2": 0.5, "C3": 0.5, "C4": 0.5, "C5": 0.5, "C6": 0.5, "C7": 0.5, "C8": 0.5,
        "B1": 2.0, "B2": 1.0, "B3": 2.0, "B4": 1.0}
# Phân bổ điểm theo mức Thông tư 27 / CV 6950: B3 chia M2 (1,0đ) + M3 (1,0đ)
MUC_DIEM = {
    "C1": {1: 0.5}, "C2": {1: 0.5}, "C3": {1: 0.5}, "C4": {1: 0.5}, "C5": {1: 0.5},
    "C6": {2: 0.5}, "C7": {2: 0.5}, "C8": {1: 0.5},
    "B1": {1: 2.0}, "B2": {2: 1.0}, "B3": {2: 1.0, 3: 1.0}, "B4": {3: 1.0},
}
MUC = {o: max(d_map, key=d_map.get) for o, d_map in MUC_DIEM.items()}
PHUT = {"C1": 1.5, "C2": 1.5, "C3": 1.5, "C4": 1.5, "C5": 2.0, "C6": 2.0, "C7": 2.0, "C8": 1.5,
        "B1": 7.0, "B2": 5.0, "B3": 9.0, "B4": 5.5}

if __name__ == "__main__":
    dung = {}
    for k, ds in DE.items():
        assert [o for o, _, _ in ds] == list(DIEM), k
        for o, refs, _ in ds:
            for r in refs:
                assert r not in dung, f"{r} dùng lại ở {k} và {dung[r]}"
                dung[r] = k
        m_sum = {1: 0.0, 2: 0.0, 3: 0.0}
        for o in DIEM:
            for m, v in MUC_DIEM[o].items():
                m_sum[m] += v
        assert m_sum == {1: 5.0, 2: 3.0, 3: 2.0}, (k, m_sum)
        assert sum(PHUT.values()) <= 40.0, (k, sum(PHUT.values()))
    print(f"OK: {len(DE)} đề, {len(dung)} tham chiếu, không trùng; tổng điểm {sum(DIEM.values())}; mức 50-30-20; {sum(PHUT.values())} phút")
