#!/usr/bin/env python3
"""Danh mục dạng ĐÓNG chương IX Hình học 9 (Đường tròn ngoại tiếp và đường tròn nội tiếp) — phân dạng theo PHƯƠNG PHÁP.

Cùng luật với chương VI, VII, VIII, X (Thầy 16/11/2026): một dạng = một phương pháp (một chuỗi bước);
bối cảnh, số liệu, hình thức = biến thể. Hai cấp: KỸ THUẬT (IX-xx) ⊂ DẠNG (C9-xx).
Danh mục giữ cả dạng VD nâng cao / VDC / Bài 30 đa giác đều (cho lớp B, A); lớp C không dạy VDC.

Chạy:  .venv/bin/python scripts/danh_muc_dang_ch9_9.py [--ghi]
       ghi khoá `danh_muc_dang` vào config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
KHUNG = REPO / "config/khung-phan-dang/lop-9-hinh-hoc-chuong-09.json"

NHOM = {
    "N01": "Góc nội tiếp và cung bị chắn (Bài 27)",
    "N02": "Đường tròn ngoại tiếp, nội tiếp tam giác (Bài 28)",
    "N03": "Tứ giác nội tiếp & bốn điểm cùng thuộc đường tròn — Khuôn Câu IV.2a (Bài 29)",
    "N04": "Góc bằng nhau, đồng dạng & hệ thức tích — Khuôn Câu IV.2b",
    "N05": "Song song, vuông góc, trung điểm, tiếp tuyến & hệ thức tổng hợp",
    "N06": "Ý c phân loại (VDC): thẳng hàng, đồng quy, cố định, quỹ tích, cực trị",
    "N07": "Đa giác đều và phép quay (Bài 30)",
}

# (mã, nhóm, cấp 1 ở tab "Danh mục dạng chuẩn", phiếu 9C, mức gốc, tên, cách làm, dấu hiệu)
DANG = [
    # --- N01: Bài 27 ---
    ("IX-01", "N01", "D37", "P1", "NB",
     "Nhận dạng góc nội tiếp, cung bị chắn; tính số đo góc nội tiếp / góc ở tâm / số đo cung trực tiếp",
     "kiểm tra đỉnh nằm trên đường tròn và hai cạnh chứa hai dây cung → áp dụng góc nội tiếp bằng nửa số đo cung bị chắn và bằng nửa góc ở tâm cùng chắn cung đó",
     "hỏi góc nào là góc nội tiếp, cung bị chắn là cung nào; cho số đo cung hoặc góc ở tâm tính góc nội tiếp và ngược lại"),
    ("IX-02", "N01", "D37", "P1", "NB",
     "Góc nội tiếp chắn nửa đường tròn bằng 90° và hai góc nội tiếp cùng chắn một cung (hoặc hai cung bằng nhau) thì bằng nhau",
     "nhận ra đường kính ⇒ góc nội tiếp chắn nửa đường tròn = 90°; xác định hai góc nội tiếp cùng chắn một cung của (O) ⇒ hai góc bằng nhau",
     "có đường kính, điểm nằm trên đường tròn suy ra góc 90° hoặc tam giác vuông; chỉ ra hai góc nội tiếp bằng nhau trên hình"),
    ("IX-03", "N01", "D37", "P1", "TH",
     "Tính góc trong hình nội tiếp đường tròn qua góc nội tiếp kết hợp tổng góc tam giác, tam giác cân, góc ngoài (kể cả thực tế góc sút)",
     "đổi giữa góc nội tiếp, góc ở tâm và số đo cung → kết hợp tam giác cân (hai bán kính bằng nhau) / tổng ba góc 180° / góc ngoài để tính góc được hỏi",
     "tính góc của tam giác/tứ giác có đỉnh trên (O) khi biết 1–2 góc hoặc quan hệ dây/cung; bài toán thực tế góc sút bóng, góc quan sát"),

    # --- N02: Bài 28 ---
    ("IX-04", "N02", "D37", "P1", "NB",
     "Đường tròn ngoại tiếp tam giác vuông: tâm là trung điểm cạnh huyền, bán kính R = 1/2 cạnh huyền",
     "chỉ ra tam giác vuông → tâm đường tròn ngoại tiếp là trung điểm cạnh huyền, R = cạnh huyền / 2 (dùng Pythagore tìm cạnh huyền nếu biết hai cạnh góc vuông)",
     "xác định tâm và tính bán kính đường tròn ngoại tiếp tam giác vuông (hoặc hình chữ nhật, hình vuông); phân biệt đường tròn ngoại tiếp / nội tiếp"),
    ("IX-05", "N02", "D37", "ngoài 9C", "TH",
     "Đường tròn ngoại tiếp và nội tiếp tam giác đều, tam giác cân, tam giác thường (R, r, S = pr)",
     "với tam giác đều cạnh a: R = a√3/3, r = a√3/6 (R = 2r); với tam giác vuông: r = (a+b−c)/2; tam giác thường dùng giao ba trung trực / ba phân giác và S = pr",
     "tính R, r hoặc cạnh, diện tích tam giác đều; bài toán thực tế miếng gỗ/bồn hoa tam giác đều; bán kính đường tròn nội tiếp tam giác vuông/thường"),

    # --- N03: Bài 29 & Câu IV.2a ---
    ("IX-06", "N03", "D38", "P2", "NB",
     "Nhận biết tứ giác nội tiếp; tính góc bằng tổng hai góc đối 180° hoặc góc ngoài bằng góc trong đối diện",
     "từ tứ giác nội tiếp ⇒ tổng hai góc đối = 180° (hoặc góc ngoài tại một đỉnh bằng góc trong tại đỉnh đối diện) → tính số đo các góc còn lại",
     "cho tứ giác nội tiếp biết 1–2 góc (hoặc hiệu/tỉ số hai góc đối) tính góc còn lại; hỏi hình nào luôn nội tiếp (HCN, hình vuông, hình thang cân)"),
    ("IX-07", "N03", "D38", "P3", "TH",
     "Chứng minh 4 điểm cùng thuộc đường tròn / tứ giác nội tiếp: hai tam giác vuông chung cạnh huyền (hai đỉnh kề nhìn một cạnh dưới góc 90°)",
     "chỉ ra hai góc vuông (từ đường cao, hình chiếu, góc chắn nửa đường tròn) → hai tam giác vuông chung cạnh huyền ⇒ bốn điểm cùng thuộc đường tròn đường kính là cạnh huyền chung",
     "Câu IV.2a chuẩn đề thi: hai đường cao cắt nhau (B,E,D,C), đường kính + hình chiếu, hai đỉnh kề cùng tạo góc 90° nhìn cùng một đoạn thẳng"),
    ("IX-08", "N03", "D38", "P3", "TH",
     "Chứng minh 4 điểm cùng thuộc đường tròn / tứ giác nội tiếp: tổng hai góc đối bằng 180° (90° + 90° = 180° hoặc hai góc đối bù nhau)",
     "chỉ ra hai góc ở vị trí đối nhau đều bằng 90° (hai tiếp tuyến, hai đường cao cùng đỉnh A, tiếp tuyến + đường kính vuông góc dây) hoặc có tổng 180° ⇒ tứ giác nội tiếp",
     "hai tiếp tuyến cắt nhau (A,B,O,C), tứ giác có hai góc đối 90° (AEHF, BHEK, CHDE, AMON), hoặc chứng minh tổng hai góc đối bằng 180°"),
    ("IX-09", "N03", "D38", "ngoài 9C", "VD",
     "Chứng minh 4 điểm hoặc 5 điểm cùng thuộc một đường tròn (góc không vuông hoặc nối thêm điểm thứ 5)",
     "chứng minh hai góc bằng nhau không phải 90° cùng nhìn một cạnh, hoặc chứng minh điểm thứ 5 cũng tạo tam giác vuông chung cạnh huyền với đường tròn 4 điểm đã có",
     "chứng minh 5 điểm cùng thuộc một đường tròn (vd A, B, O, I, C), hoặc chứng minh tứ giác nội tiếp không có sẵn cặp góc 90°"),

    # --- N04: Khuôn Câu IV.2b ---
    ("IX-10", "N04", "D38", "P4", "TH",
     "Bắc cầu góc từ góc nội tiếp và tứ giác nội tiếp để chứng minh hai góc bằng nhau hoặc tia phân giác",
     "chọn góc trung gian (góc nội tiếp cùng chắn cung trong (O), góc cùng chắn cung trong đường tròn ngoại tiếp tứ giác nội tiếp, hoặc cùng phụ/cùng bù một góc) → bắc cầu suy hai góc bằng nhau → chỉ ra tia nằm giữa để kết luận tia phân giác",
     "chứng minh ∠X = ∠Y không cùng nằm trên một đường tròn, hoặc chứng minh một đường/tia là tia phân giác của một góc (Câu IV.2b đề Sở 2025)"),
    ("IX-11", "N04", "D38", "P5", "TH",
     "Chứng minh hai tam giác đồng dạng (g-g) bằng góc nội tiếp / tứ giác nội tiếp (kể cả suy tỉ lệ thức cơ bản, AB·AC = 2AD·R)",
     "tìm 2 cặp góc bằng nhau từ 4 nguồn: góc chung/đối đỉnh, góc 90° (đường cao / chắn nửa ĐT), góc nội tiếp cùng chắn cung (O), góc từ tứ giác nội tiếp → kết luận Δ ∽ Δ (g-g)",
     "đề yêu cầu trực tiếp chứng minh ΔABC ∽ ΔDEF, hoặc chứng minh hệ thức kèm gợi ý đường kính AK = 2R"),
    ("IX-12", "N04", "D38", "P5", "VD",
     "Chứng minh hệ thức tích (AB·AC = AE·AS, IA·IB = IC·ID, AH·AD = AE·AC…) bằng tam giác đồng dạng (g-g) — hình KHÔNG dựa vào tiếp tuyến",
     "sơ đồ ngược: đổi tích → tỉ lệ thức → ghép đúng thứ tự đỉnh hai tam giác → chứng minh hai cặp góc bằng nhau (có thể ghép tích trung gian hoặc thay hệ thức lượng) → suy tích",
     "chứng minh đẳng thức tích hai đoạn thẳng bằng tích hai đoạn thẳng khác, tích bằng 2R·đoạn (đường kính phụ), hình hai đường cao / dây / đường kính (Câu IV.2b đề Sở 2025, 2026)"),
    ("IX-25", "N04", "D38", "P6", "VD",
     "Hệ thức có tiếp tuyến: MA² = MB·MC (tiếp tuyến – cát tuyến), OH·OM = R², MH·MO = MA², ME·MF = MH·MO, AM·AN = AH·AO…",
     "từ tiếp tuyến ⊥ bán kính: dùng hệ thức lượng trong tam giác vuông MAO có đường cao AH (MA² = MH·MO, OH·OM = R²), hoặc đồng dạng g-g giữa góc tạo bởi tiếp tuyến và góc nội tiếp / góc chung ⇒ MA² = MB·MC, rồi bắc cầu hai tích qua tích trung gian",
     "có tiếp tuyến MA (hoặc hai tiếp tuyến MA, MB) và cát tuyến MBC / đường nối tâm MO; yêu cầu chứng minh tích hoặc bình phương có MA, MO, OH, R (Câu IV.2b khuôn hai tiếp tuyến)"),
    ("IX-13", "N04", "D38", "P5", "VD",
     "Đổi trung tỉ từ hệ thức tích để chứng minh tam giác đồng dạng (c-g-c) và suy ra cặp góc bằng nhau",
     "từ hệ thức tích AB·AE = AC·AF đã có → lập tỉ lệ thức AB/AC = AF/AE kết hợp góc xen giữa chung → ΔAEF ∽ ΔACB (c-g-c) → suy cặp góc bằng nhau",
     "chứng minh hai tam giác không có sẵn 2 cặp góc bằng nhau đồng dạng (như ΔADE ∽ ΔACB trong bài hai đường cao) rồi suy góc"),

    # --- N05: Song song, vuông góc, trung điểm, hệ thức tổng hợp ---
    ("IX-14", "N05", "D38", "P2", "VD",
     "Chứng minh hai đường thẳng song song bằng bắc cầu góc nội tiếp / tứ giác nội tiếp",
     "dùng tứ giác nội tiếp và góc nội tiếp (O) bắc cầu chứng minh hai góc ở vị trí đồng vị hoặc so le trong bằng nhau → kết luận hai đường thẳng song song",
     "chứng minh DE ∥ xy, HM ∥ BK, MN ∥ EF (nhất là chứng minh dây nối hai chân đường cao song song tiếp tuyến hoặc cạnh thứ ba)"),
    ("IX-15", "N05", "D38", "P4", "VD",
     "Chứng minh hai đường thẳng vuông góc, trực tâm, hoặc chứng minh tiếp tuyến đường tròn bằng góc nội tiếp / tứ giác nội tiếp",
     "chứng minh tổng hai góc = 90° qua tứ giác nội tiếp / góc nội tiếp cùng chắn cung (vd OA ⊥ EF, bổ đề ∠BAD = ∠OAC), hoặc dùng giao hai đường cao là trực tâm, hoặc chứng minh vuông góc bán kính tại điểm trên đường tròn",
     "chứng minh OA ⊥ EF, MH ⊥ AB, H là trực tâm, chứng minh đường thẳng là tiếp tuyến của đường tròn ngoại tiếp/đường tròn (O)"),
    ("IX-16", "N05", "D38", "ngoài 9C", "VD",
     "Chứng minh đoạn thẳng bằng nhau, trung điểm, tam giác cân, đường trung trực, hoặc tứ giác đặc biệt (HBH, hình thoi, HCN)",
     "dùng góc nội tiếp / tứ giác nội tiếp suy tam giác cân (hai góc đáy bằng nhau), hoặc cặp góc song song suy hình bình hành có hai đường chéo cắt nhau tại trung điểm, hoặc tỉ số đồng dạng",
     "chứng minh I là trung điểm, Δ cân, đối xứng qua đường thẳng, BHCD là hình bình hành, tứ giác là hình thoi / hình chữ nhật"),
    ("IX-17", "N05", "D38", "ngoài 9C", "VDC",
     "Chứng minh hệ thức tổng, hiệu, tỉ số đặc biệt, hệ thức Ptoleme hoặc tính diện tích/chu vi theo R",
     "tách đoạn / cộng nhiều hệ thức tích (vd AB·AE + AC·AF = BC²), lập tỉ số diện tích hoặc đồng dạng cộng vế theo vế",
     "chứng minh tổng hai tích bằng hằng số/bình phương cạnh, AH/AD + BH/BE + CH/CF = 1, EA = EB + EC, tính diện tích tam giác/tứ giác theo R"),

    # --- N06: Ý c phân loại (VDC) ---
    ("IX-18", "N06", "D38", "ngoài 9C", "VDC",
     "Chứng minh ba điểm thẳng hàng",
     "chứng minh tổng hai góc kề = 180°, hoặc cùng song song/vuông góc một đường thẳng qua một điểm (tiên đề Euclid), hoặc tính chất đường chéo hình bình hành (H, M, K thẳng hàng)",
     "chứng minh 3 điểm thẳng hàng (vd H, M, K thẳng hàng; 3 chân đường vuông góc thẳng hàng; đường thẳng đi qua trung điểm)"),
    ("IX-19", "N06", "D38", "ngoài 9C", "VDC",
     "Chứng minh ba đường thẳng đồng quy",
     "gọi giao điểm hai đường rồi chứng minh đường thứ ba cũng đi qua điểm đó (qua trực tâm, trọng tâm, hoặc chứng minh thẳng hàng với giao điểm)",
     "chứng minh 3 đường thẳng cùng đi qua một điểm / đồng quy"),
    ("IX-20", "N06", "D38", "ngoài 9C", "VDC",
     "Chứng minh điểm cố định, đường thẳng/đường tròn đi qua điểm cố định, đại lượng không đổi, hoặc quỹ tích",
     "dự đoán điểm/đường cố định từ trường hợp đặc biệt → chứng minh vị trí điểm không phụ thuộc vị trí điểm di động (qua hệ thức tích không đổi hoặc góc không đổi)",
     "khi điểm M/A di động trên đường tròn thì đường thẳng luôn đi qua điểm cố định, tâm đường tròn chạy trên đường cố định, tổng/tích không đổi"),
    ("IX-21", "N06", "D38", "ngoài 9C", "VDC",
     "Cực trị hình học (tìm vị trí điểm để độ dài, chu vi, diện tích đạt giá trị lớn nhất / nhỏ nhất)",
     "biểu diễn đại lượng cần tối ưu theo một đoạn biến thiên hoặc góc → đánh giá bằng quan hệ dây ≤ đường kính, đường vuông góc ≤ đường xiên, hoặc bất đẳng thức Cô-si → chỉ rõ dấu '=' xảy ra",
     "tìm vị trí điểm M/A/C trên đường tròn để diện tích, chu vi, tổng/tích đoạn thẳng đạt lớn nhất hoặc nhỏ nhất"),

    # --- N07: Bài 30 ---
    ("IX-22", "N07", "D39", "ngoài 9C", "NB",
     "Nhận dạng đa giác đều; tính số đo góc, tâm/bán kính đường tròn ngoại tiếp, độ dài cạnh và diện tích đa giác đều cơ bản",
     "áp dụng công thức mỗi góc (n−2)·180°/n, góc ở tâm 360°/n; liên hệ cạnh và R với tam giác đều, hình vuông, lục giác đều",
     "hỏi hình nào là đa giác đều, tính số đo góc đa giác đều n cạnh, tính cạnh/chu vi/diện tích lục giác đều hoặc hình vuông nội tiếp (O; R)"),
    ("IX-23", "N07", "D39", "ngoài 9C", "NB",
     "Phép quay: xác định ảnh của điểm/đỉnh và tìm các phép quay giữ nguyên đa giác đều",
     "xác định tâm quay, chiều quay (thuận/ngược chiều kim đồng hồ) và góc quay k·(360°/n) để đọc ảnh của đỉnh hoặc liệt kê các phép quay giữ nguyên hình",
     "tìm ảnh của đỉnh qua phép quay tâm O góc α; liệt kê các phép quay biến tam giác đều / hình vuông / ngũ giác đều / lục giác đều thành chính nó"),
    ("IX-24", "N07", "D39", "ngoài 9C", "TH",
     "Chứng minh đa giác đều và bài toán thực tế về đa giác đều / phép quay",
     "chứng minh tất cả các cạnh bằng nhau và các góc bằng nhau (hoặc các đỉnh chia đều đường tròn thành n cung bằng nhau); vận dụng góc quay vào bánh xe, đồng hồ, vòng quay",
     "chứng minh một hình là lục giác đều / ngũ giác đều; bài toán thực tế vòng đu quay, kim đồng hồ, lát gạch đa giác đều"),
]

# (mã dạng, tên dạng, phiếu 9C, [kỹ thuật])
DANG_GOP = [
    ("C9-01", "Góc nội tiếp, số đo cung, góc chắn nửa đường tròn & góc cùng chắn cung", "P1",
     ["IX-01", "IX-02", "IX-03"]),
    ("C9-02", "Đường tròn ngoại tiếp tam giác vuông (tâm trung điểm cạnh huyền, R = 1/2 cạnh huyền)", "P1",
     ["IX-04"]),
    ("C9-03", "Đường tròn ngoại tiếp & nội tiếp tam giác đều, tam giác thường (R, r)", "ngoài 9C",
     ["IX-05"]),
    ("C9-04", "Nhận biết & tính góc trong tứ giác nội tiếp (tổng hai góc đối 180°)", "P2",
     ["IX-06"]),
    ("C9-05", "Chứng minh 4 điểm cùng thuộc đường tròn / tứ giác nội tiếp từ góc vuông (Khuôn Câu IV.2a)", "P3",
     ["IX-07", "IX-08"]),
    ("C9-06", "Chứng minh 4 điểm / 5 điểm cùng thuộc đường tròn (góc không vuông hoặc mở rộng)", "ngoài 9C",
     ["IX-09"]),
    ("C9-07", "Bắc cầu góc nội tiếp & tứ giác nội tiếp: chứng minh góc bằng nhau / tia phân giác", "P4",
     ["IX-10"]),
    ("C9-08", "Chứng minh tam giác đồng dạng (g-g) từ góc chắn nửa đường tròn & góc nội tiếp", "P5",
     ["IX-11"]),
    ("C9-09", "Chứng minh hệ thức tích / bình phương bằng tam giác đồng dạng (g-g) (Khuôn Câu IV.2b)", "P5",
     ["IX-12"]),
    ("C9-10", "Đổi trung tỉ chứng minh tam giác đồng dạng (c-g-c) & suy cặp góc bằng nhau", "P5",
     ["IX-13"]),
    ("C9-11", "Chứng minh hai đường thẳng song song bằng bắc cầu góc nội tiếp / tứ giác nội tiếp", "P2",
     ["IX-14"]),
    ("C9-12", "Chứng minh vuông góc, trực tâm, tiếp tuyến bằng góc nội tiếp / tứ giác nội tiếp", "P4",
     ["IX-15"]),
    ("C9-13", "Chứng minh trung điểm, đoạn bằng nhau, tam giác cân, hình đặc biệt & hệ thức tổng/tỉ số", "ngoài 9C",
     ["IX-16", "IX-17"]),
    ("C9-14", "Ý c phân loại (VDC): thẳng hàng, đồng quy, điểm cố định, quỹ tích, cực trị", "ngoài 9C",
     ["IX-18", "IX-19", "IX-20", "IX-21"]),
    ("C9-15", "Bài 30: Đa giác đều và phép quay", "ngoài 9C",
     ["IX-22", "IX-23", "IX-24"]),
    ("C9-16", "Hệ thức có tiếp tuyến (MA² = MB·MC, OH·OM = R², bắc cầu hai tích)", "P6",
     ["IX-25"]),
]


def danh_muc():
    out = []
    for ma, nhom, cap1, phieu, muc, ten, cach, dau_hieu in DANG:
        assert nhom in NHOM, ma
        out.append({"ma": ma, "nhom": nhom, "ten_nhom": NHOM[nhom], "cap1": cap1, "phieu_9c": phieu,
                    "muc_goc": muc, "ten": ten, "cach_lam": cach, "dau_hieu": dau_hieu})
    mas = [d["ma"] for d in out]
    assert len(mas) == len(set(mas))
    ve = {kt: g[0] for g in DANG_GOP for kt in g[3]}
    assert sorted(ve) == sorted(mas), set(mas) ^ set(ve)
    phieu_dang = {g[0]: g[2] for g in DANG_GOP}
    for d in out:
        d["dang"] = ve[d["ma"]]
        assert (d["phieu_9c"] == "ngoài 9C") == (phieu_dang[d["dang"]] == "ngoài 9C"), d["ma"]
    return out


def main():
    dm = danh_muc()
    khung = json.loads(KHUNG.read_text(encoding="utf-8"))
    khung["danh_muc_dang"] = {
        "_mo_ta": "Phân dạng theo PHƯƠNG PHÁP (luật Thầy 16/11/2026); mỗi ý một mã; sinh bởi scripts/danh_muc_dang_ch9_9.py",
        "nhom": NHOM, "dang": dm,
        "dang_gop": [{"ma": m, "ten": t, "phieu_9c": p, "ky_thuat": k} for m, t, p, k in DANG_GOP],
    }
    n9 = sum(g[2] != "ngoài 9C" for g in DANG_GOP)
    print(f"{len(dm)} kỹ thuật / {len(DANG_GOP)} dạng ({n9} dạng 9C) / {len(NHOM)} nhóm")
    if "--ghi" in sys.argv:
        KHUNG.write_text(json.dumps(khung, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Đã ghi", KHUNG.relative_to(REPO))


if __name__ == "__main__":
    main()
