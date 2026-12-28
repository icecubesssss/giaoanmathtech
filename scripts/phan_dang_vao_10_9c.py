#!/usr/bin/env python3
"""Phân dạng ngân hàng VÀO 10 HÀ NỘI (2025, 2026) theo PHƯƠNG PHÁP, đúng quy trình phân dạng chương (17/12/2026).

Dạng (V10-xx) ⊃ kỹ thuật (T-xx), xếp theo câu của đề Sở. Gán từng Ý giao Gemini, schema ép mã ∈ danh mục.
Ba đề Sở (minh hoạ, 2025, 2026) không có trong ngân hàng: gán tay ở DE_SO sau khi đọc PDF gốc trong
inputs/seeds/lop-9/de-thi-vao-10/.

    python3 scripts/phan_dang_vao_10_9c.py --viec            # sinh việc pd-v10-9c-NN vào hàng đợi
    python3 scripts/gemini/tho.py --tien-to pd-v10-9c- --song-song 6
    python3 scripts/phan_dang_vao_10_9c.py [--ghi]           # gom + kiểm + in % đề; --ghi: on-thi-vao-10/phan-dang-y.json
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KHO = ROOT / "inputs/refs/ngan-hang-sheet/lop-9"
BANK = KHO / "ngan-hang-vao-10-hn-2025-2026.json"
OUT = KHO / "on-thi-vao-10/phan-dang-y.json"
GEM = ROOT / "storage/gemini"
SCHEMA = ROOT / "scripts/gemini/schema/phan-dang-y-vao-10.json"
TIEN_TO = "pd-v10-9c-"
CO_LO = 40

DANG = {  # mã → (tên, nhóm = câu của đề Sở)
    "V10-01": ("Tần số, tần số tương đối từ bảng hoặc biểu đồ", "Câu I.1"),
    "V10-02": ("Tính xác suất của biến cố", "Câu I.2"),
    "V10-03": ("Tính giá trị biểu thức chứa căn khi biết x", "Câu II.1"),
    "V10-04": ("Rút gọn biểu thức chứa căn", "Câu II.2"),
    "V10-05": ("So sánh, giải bất phương trình với biểu thức đã rút gọn", "Câu II.3"),
    "V10-06": ("Tìm x để biểu thức nhận giá trị nguyên", "Câu II.3"),
    "V10-07": ("Tìm giá trị lớn nhất, nhỏ nhất của biểu thức chứa căn", "Câu II.3"),
    "V10-08": ("Tìm x để biểu thức bằng một giá trị cho trước", "Câu II.3"),
    "V10-09": ("Giải bài toán bằng cách lập hệ phương trình", "Câu III.1, III.2"),
    "V10-10": ("Giải bài toán bằng cách lập phương trình", "Câu III.1, III.2"),
    "V10-11": ("Giải bài toán bằng cách lập bất phương trình", "Câu III.1, III.2"),
    "V10-12": ("Viète: tính giá trị biểu thức của hai nghiệm", "Câu III.3"),
    "V10-13": ("Viète: tìm tham số m để hai nghiệm thoả mãn hệ thức", "Câu III.3"),
    "V10-14": ("Giải phương trình, hệ phương trình, bất phương trình; hàm số", "Ngoài cấu trúc đề Sở"),
    "V10-15": ("Hình trụ, hình nón, hình cầu: tính một khối", "Câu IV.1"),
    "V10-16": ("Khối ghép, thả vật vào nước, đóng hộp", "Câu IV.1"),
    "V10-17": ("Độ dài cung, diện tích hình quạt, hình vành khuyên", "Câu IV.1"),
    "V10-18": ("Ứng dụng thực tế của tỉ số lượng giác", "Câu IV.1"),
    "V10-19": ("Chứng minh bốn điểm cùng thuộc một đường tròn", "Câu IV.2a"),
    "V10-20": ("Chứng minh đẳng thức tích, tỉ số đoạn thẳng", "Câu IV.2b"),
    "V10-21": ("Chứng minh hai góc bằng nhau, tia phân giác", "Câu IV.2b"),
    "V10-22": ("Chứng minh vuông góc, song song", "Câu IV.2b, c"),
    "V10-23": ("Chứng minh tiếp tuyến của đường tròn", "Câu IV.2b, c"),
    "V10-24": ("Chứng minh trung điểm, đoạn thẳng bằng nhau, tam giác cân, tứ giác đặc biệt", "Câu IV.2b, c"),
    "V10-25": ("Thẳng hàng, đồng quy, điểm cố định, cực trị hình học", "Câu IV.2c"),
    "V10-26": ("Tính độ dài, góc, diện tích trong hình có đường tròn", "Câu IV.2"),
    "V10-27": ("Tối ưu đưa về biểu thức bậc hai", "Câu V"),
    "V10-28": ("Tối ưu bằng bất đẳng thức Cô-si hai số", "Câu V"),
    "V10-29": ("Tối ưu bằng bất đẳng thức Cô-si ba số", "Câu V"),
    "V10-30": ("Tối ưu có ràng buộc số nguyên, hệ bất phương trình", "Câu V"),
    "V10-31": ("Bất đẳng thức, cực trị đại số nhiều biến", "Câu V (kiểu đề cũ)"),
}

# kỹ thuật: mã → (dạng, tên, mức gốc, cách làm, dấu hiệu)
KT = {
    "T-01": ("V10-01", "Đọc bảng cho sẵn, tính tần số tương đối", "NB",
             "Đọc tần số m của nhóm, lấy cỡ mẫu N, tính f = m/N · 100%", "Bảng tần số (ghép nhóm hoặc không) cho sẵn; hỏi tần số, tần số tương đối, tỉ lệ phần trăm một hay nhiều nhóm"),
    "T-02": ("V10-01", "Đọc biểu đồ, tính tần số tương đối", "NB",
             "Đọc giá trị cột, điểm hoặc phần quạt trên biểu đồ, cộng ra cỡ mẫu, tính f = m/N · 100%", "Biểu đồ cột, đoạn thẳng, hình quạt, biểu đồ tần số ghép nhóm; kể cả kiểm tra một nhận định về tỉ lệ"),
    "T-03": ("V10-01", "Đếm dữ liệu thô, ghép nhóm, lập bảng", "TH",
             "Đếm số liệu rơi vào từng nửa khoảng [a; b), lập bảng tần số rồi tần số tương đối", "Cho dãy số liệu chưa xếp, yêu cầu ghép nhóm hoặc lập bảng"),
    "T-04": ("V10-01", "Tính ngược cỡ mẫu hoặc tần số còn thiếu", "TH",
             "Từ tần số tương đối và cỡ mẫu tìm tần số thiếu; hoặc lập đẳng thức tìm x, N", "Bảng có ô trống, ẩn x; cho phần trăm, hỏi số lượng"),
    "T-05": ("V10-01", "Vẽ biểu đồ; tính số trung bình, trung vị", "TH",
             "Vẽ cột theo bảng; hoặc lấy giá trị đại diện nhân tần số, chia cỡ mẫu", "Yêu cầu vẽ biểu đồ, tính số trung bình (kể cả mẫu ghép nhóm), mốt, trung vị"),
    "T-06": ("V10-02", "Xác suất khi phép thử có một hành động", "NB",
             "Đếm số kết quả đồng khả năng n, đếm kết quả thuận lợi m, P = m/n", "Rút một thẻ, lấy một bóng, quay đĩa một lần, chọn một người"),
    "T-07": ("V10-02", "Xác suất khi phép thử có hai hành động", "TH",
             "Liệt kê hoặc lập bảng các cặp kết quả, đếm cặp thuận lợi, P = m/n", "Gieo hai xúc xắc, tung hai đồng xu, lấy hai thẻ, chọn hai bạn, quay rồi gieo"),
    "T-08": ("V10-02", "Biết xác suất, tìm số lượng; xác suất thực nghiệm", "TH",
             "Gọi số lượng cần tìm là x, viết P theo x, giải phương trình", "Thêm bao nhiêu bi để xác suất bằng…; ước lượng theo số lần thử"),
    "T-09": ("V10-03", "Thay x là số chính phương", "NB", "Kiểm tra điều kiện, tính căn x, thay vào biểu thức", "x = 9, 16, 25, 1/4…"),
    "T-10": ("V10-03", "Phải biến đổi x trước khi thay", "TH", "Đưa x về dạng bình phương hoặc tìm x từ điều kiện, loại giá trị không hợp lệ, rồi thay",
             "x = 6 + 2√5, x = căn của…, x thoả mãn một phương trình, |x − 1| = 3"),
    "T-11": ("V10-04", "Rút gọn khi mẫu chung thấy ngay", "TH", "Mẫu chung là tích hai nhân tử liên hợp hoặc √x(√x ± a); quy đồng, thu gọn tử, phân tích tử rồi rút gọn",
             "Mẫu x − 4, x − 9, x − 2√x đứng cùng √x ± a; không phải đổi dấu"),
    "T-12": ("V10-04", "Rút gọn khi phải đổi dấu một mẫu", "TH", "Đổi dấu phân thức có mẫu 4 − x hoặc 2 − √x trước, rồi quy đồng như thường", "Có mẫu 4 − x, 9 − x, 3 − √x đứng cạnh √x − 3"),
    "T-13": ("V10-04", "Rút gọn khi phải phân tích mẫu ba hạng tử hoặc mẫu bậc ba", "VD", "Tách x ± b√x ± c (hoặc x√x ± 1) thành nhân tử, quy đồng, rút gọn", "Mẫu x − √x − 6, x − 5√x + 6, x√x − 1"),
    "T-14": ("V10-05", "Giải bất phương trình P < k", "VD", "Chuyển vế, quy đồng, xét dấu tử và mẫu, kết hợp điều kiện xác định", "Tìm x để P < k, P > 0, A/B ≤ …; kèm “x nguyên lớn nhất, nhỏ nhất” cũng thuộc mã này"),
    "T-15": ("V10-05", "So sánh P với một số, chứng minh bất đẳng thức của P", "VD", "Xét hiệu P − k hoặc P² − P = P(P − 1), kết luận dấu với mọi x thuộc điều kiện", "So sánh P với 1; chứng minh P < P²; so sánh P và √P"),
    "T-16": ("V10-05", "Bất phương trình chứa √P, |P| hoặc P²", "VD", "Đưa về điều kiện của P: |P| > P khi P < 0; √P < k khi 0 ≤ P < k²; P² < P khi 0 < P < 1; rồi giải theo x", "√P < 1/2, |P| = −P, |P| > P, P² < P hỏi tìm x"),
    "T-17": ("V10-06", "x nguyên: xét ước", "VD", "Viết P = a + b/(√x + c), lập luận √x + c là ước của b, lập bảng, đối chiếu điều kiện", "Tìm x nguyên (số tự nhiên) để P nguyên"),
    "T-18": ("V10-06", "x thực: chặn khoảng giá trị của P", "VD", "Chỉ ra P nằm giữa hai số, chọn các giá trị nguyên của P trong khoảng đó, giải tìm x", "Tìm tất cả x (hoặc x thực) để P nguyên"),
    "T-19": ("V10-07", "Đánh giá từ √x ≥ 0 hoặc từ x nguyên", "VD", "Viết P = a + b/(√x + c), dùng √x ≥ 0 (hoặc giá trị nguyên nhỏ nhất, lớn nhất của x) để đánh giá", "Giá trị lớn nhất, nhỏ nhất của P dạng một phân thức"),
    "T-20": ("V10-07", "Dùng bất đẳng thức Cô-si hoặc bình phương", "VD", "Thêm bớt để được tổng hai số có tích không đổi rồi dùng Cô-si; hoặc viết thành bình phương cộng hằng số", "P = (x + a)/(√x + b), P = x − 2√x + …"),
    "T-21": ("V10-08", "Giải phương trình P = k", "TH", "Cho P bằng k, quy đồng khử mẫu, giải theo √x, đối chiếu điều kiện", "Tìm x để P = 2, A = B, P·√x = …"),
    "T-22": ("V10-08", "Tìm m để phương trình P = m có nghiệm", "VD", "Rút √x theo m, dùng điều kiện √x ≥ 0 và các giá trị bị loại để tìm m", "Tìm m để có x thoả mãn P = m"),
    "T-23": ("V10-09", "Lập hệ từ hai tổng (số lượng, số tiền), không có phần trăm", "TH", "Đặt hai ẩn, mỗi câu dữ kiện viết một phương trình bậc nhất, giải hệ, đối chiếu điều kiện", "Mua hai loại hàng, tổng số và tổng tiền; tuổi, số học sinh, dụng cụ"),
    "T-24": ("V10-09", "Lập hệ có phần trăm: giảm giá, vượt mức, lãi suất, VAT, nồng độ", "TH", "Đặt ẩn là lượng ban đầu, viết lượng sau khi tăng giảm p% theo ẩn, lập hệ", "Giảm 20%, vượt mức 15%, lãi suất 6%/năm, thuế VAT, dung dịch"),
    "T-25": ("V10-09", "Lập hệ bài toán làm chung, làm riêng", "VD", "Đặt x, y là thời gian làm riêng, viết phần việc mỗi giờ 1/x, 1/y, lập hệ theo 1/x và 1/y", "Hai đội, hai vòi nước cùng làm xong trong…"),
    "T-26": ("V10-09", "Lập hệ chuyển động, hình chữ nhật, số có hai chữ số, kế hoạch", "TH", "Biểu diễn quãng đường, diện tích, sản lượng theo hai ẩn, thu gọn về hệ bậc nhất", "Đi sớm hay muộn so với dự định; tăng chiều dài giảm chiều rộng; đổi chữ số"),
    "T-27": ("V10-10", "Lập phương trình bậc nhất", "TH", "Chọn một ẩn, biểu diễn các đại lượng, lập và giải phương trình bậc nhất", "Biết hai vận tốc, hỏi quãng đường; mỗi ngày làm thêm, biết tổng sản phẩm"),
    "T-28": ("V10-10", "Phương trình bậc hai từ hiệu hai thời gian (ẩn ở mẫu)", "TH", "Lập a/x − b/(x + c) = d, quy đồng về phương trình bậc hai, loại nghiệm", "Chuyển động đến sớm hơn, xuôi ngược dòng; năng suất xong trước hạn; chia đều hàng lên xe"),
    "T-29": ("V10-10", "Phương trình bậc hai từ tích hai đại lượng", "TH", "Lập x(x + a) = S, hoặc Pythagore, hoặc a(1 + x)² = b; giải, loại nghiệm", "Kích thước hình chữ nhật, lối đi quanh vườn; tăng trưởng hai năm liền; số bàn và số ghế"),
    "T-30": ("V10-10", "Làm chung, làm riêng đưa về phương trình bậc hai", "VD", "Đặt x là thời gian làm riêng, lập 1/x + 1/(x + a) = 1/b", "Hai đội làm chung xong trong b giờ, làm riêng đội này nhanh hơn đội kia a giờ"),
    "T-31": ("V10-11", "Lập bất phương trình bậc nhất một ẩn", "TH", "Chọn ẩn, đổi “ít nhất, nhiều nhất, không quá” thành dấu bất đẳng thức, giải, làm tròn theo thực tế", "Hỏi ít nhất, nhiều nhất bao nhiêu; chọn phương án rẻ hơn"),
    "T-32": ("V10-12", "Biểu thức đối xứng của hai nghiệm", "TH", "Kiểm tra có hai nghiệm, viết tổng và tích, biến đổi biểu thức theo tổng và tích, thay số", "x₁² + x₂², 1/x₁ + 1/x₂, x₁³ + x₂³, (x₁ − x₂)²"),
    "T-33": ("V10-12", "Biểu thức không đối xứng: thay nghiệm vào phương trình để hạ bậc", "VD", "Dùng x₁² = … từ phương trình, hoặc thay b, c bằng tổng và tích, đưa về biểu thức đối xứng", "x₁² + 3x₂ − …, (3x₂ − 1)/x₁ + 3x₁/x₂ − x₁"),
    "T-34": ("V10-12", "Biểu thức chứa căn hoặc trị tuyệt đối của nghiệm", "VD", "Xét dấu hai nghiệm, bình phương biểu thức hoặc bỏ dấu trị tuyệt đối rồi dùng Viète", "√x₁ + √x₂, |x₁| + |x₂|, |x₁ − x₂|"),
    "T-35": ("V10-12", "Biết một nghiệm, tìm nghiệm còn lại, tham số rồi tính", "VD", "Dùng tổng (hoặc tích) tìm nghiệm còn lại, suy ra tham số, tính giá trị được hỏi", "Phương trình có tham số và cho sẵn một nghiệm"),
    "T-36": ("V10-13", "Phương trình đã cho bằng số, tham số nằm trong hệ thức", "VD", "Tính tổng và tích bằng số, biến đổi hệ thức, giải phương trình ẩn m", "x² + 8x − 6 = 0, tìm m để (70 − mx₁²)/x₂ = x₁ + mx₂"),
    "T-37": ("V10-13", "Phương trình có tham số: hệ thức đối xứng", "VD", "Tìm điều kiện Δ, viết tổng và tích theo m, thay vào hệ thức, giải m, đối chiếu điều kiện", "x₁² + x₂² = 10, 1/x₁ + 1/x₂ = 2 với phương trình chứa m"),
    "T-38": ("V10-13", "Phương trình có tham số: hệ thức không đối xứng, căn, trị tuyệt đối", "VD", "Kết hợp hệ thức với tổng để tìm từng nghiệm, hoặc hạ bậc, hoặc bình phương, rồi thay vào tích", "x₁ = 2x₂, √x₁ + √x₂ = 3, |x₁ − x₂| = 4, x₁ < 1 < x₂"),
    "T-39": ("V10-14", "Giải phương trình, hệ phương trình, bất phương trình cho sẵn", "TH", "Giải theo công thức nghiệm, thế, cộng đại số, quy đồng; kể cả giải khi thay m cụ thể", "Giải phương trình (1) khi m = 1; giải hệ; chứng minh luôn có nghiệm"),
    "T-40": ("V10-14", "Hàm số bậc nhất, y = ax², tương giao", "TH", "Thay toạ độ, vẽ đồ thị, xét phương trình hoành độ giao điểm", "Parabol, đường thẳng, đồ thị, hệ số góc"),
    "T-41": ("V10-15", "Thay thẳng công thức một khối", "NB", "Xác định r, h, l, thay vào công thức diện tích hoặc thể tích, làm tròn", "Tính diện tích xung quanh, thể tích hình trụ, nón, cầu, hình hộp, hình chóp khi đã đủ số đo"),
    "T-42": ("V10-15", "Một khối, tính thêm một bước", "TH", "Tính thể tích hoặc diện tích của một khối rồi đổi đơn vị, chia, nhân, so sánh, tính phần trăm hoặc tính ngược r, h", "Múc bao nhiêu xô; chi phí sơn; còn lại bao nhiêu lít; mực nước thấp hơn; tìm chiều cao khi biết thể tích"),
    "T-43": ("V10-16", "Cộng, trừ thể tích hay diện tích nhiều khối", "TH", "Tách vật thành các khối quen thuộc, tính từng khối, cộng hoặc trừ", "Trụ ghép nửa cầu, nón trên trụ, khoét lỗ, phần trống trong hộp, quả bóng đặt khít trong hộp"),
    "T-44": ("V10-16", "Thả vật vào nước, rót nước sang bình khác", "TH", "Thể tích nước dâng bằng thể tích vật chìm; lập đẳng thức tìm chiều cao dâng hay thể tích vật", "Thả viên bi, nước dâng lên, có tràn không; đổ nước từ phễu sang cốc"),
    "T-45": ("V10-17", "Cung tròn, hình quạt, hình vành khuyên", "TH", "Xác định R, n, thay l = πRn/180, S = πR²n/360, S = π(R² − r²); cộng trừ khi cần", "Miếng bánh, quạt giấy, cần gạt nước, bánh xe, vòng trang trí"),
    "T-46": ("V10-18", "Một tam giác vuông", "TH", "Vẽ tam giác vuông, chọn đúng sin, cos, tan theo cạnh đã biết và cạnh cần tìm, làm tròn", "Chiều cao cây, bóng nắng, thang dựa tường, máy bay, dốc"),
    "T-47": ("V10-18", "Hai tam giác vuông chung cạnh", "VD", "Biểu diễn hai đoạn theo cạnh chung bằng tan hoặc cot, lập phương trình theo tổng hoặc hiệu hai đoạn", "Hai vị trí quan sát, hai góc nâng"),
    "T-48": ("V10-19", "Hai góc vuông có sẵn từ đường cao, hình chiếu, vuông góc", "TH", "Chỉ ra hai tam giác vuông chung cạnh huyền, bốn điểm cùng thuộc đường tròn đường kính là cạnh huyền đó", "Đường cao, chân đường vuông góc, hai đường kính vuông góc"),
    "T-49": ("V10-19", "Góc vuông lấy từ tiếp tuyến", "TH", "Tiếp tuyến vuông góc với bán kính tại tiếp điểm, được hai tam giác vuông chung cạnh huyền", "Hai tiếp tuyến MA, MB; tiếp tuyến và một đường vuông góc, trung điểm dây"),
    "T-50": ("V10-19", "Góc vuông phải chứng minh trước (góc nội tiếp chắn nửa đường tròn)", "TH", "Góc nội tiếp chắn nửa đường tròn bằng 90°, suy ra góc kề bù 90°, rồi dùng hai tam giác vuông chung cạnh huyền", "Có đường kính AB và điểm C trên đường tròn; điểm là giao của hai dây"),
    "T-51": ("V10-19", "Không có hai góc vuông: dùng tính chất góc", "VD", "Chứng minh tổng hai góc đối bằng 180° hoặc hai góc cùng nhìn một đoạn bằng nhau", "Bốn điểm cùng thuộc đường tròn ở ý b, c; không có cạnh huyền chung"),
    "T-52": ("V10-20", "Một cặp tam giác đồng dạng", "VD", "Đọc ngược từ tích ra hai tam giác, chứng minh đồng dạng bằng hai góc, suy ra tích", "AB·AC = AE·AS; MA² = MC·MD; chứng minh hai tam giác đồng dạng"),
    "T-53": ("V10-20", "Hai cặp tam giác đồng dạng rồi bắc cầu", "VD", "Chứng minh mỗi tích cùng bằng một tích thứ ba, suy ra hai tích bằng nhau", "MH·MO = MC·MD; hai vế không nằm trong cùng một cặp tam giác"),
    "T-54": ("V10-20", "Tỉ số: Thalès, tính chất phân giác, cộng hai tích", "VDC", "Dùng đường song song, phân giác hoặc tách một đoạn thành tổng để ghép hai hệ thức", "AB/AC = …; a·b + c·d = e²; tổng hai tỉ số bằng 1"),
    "T-55": ("V10-21", "Góc nội tiếp, góc của tứ giác nội tiếp", "VD", "Đổi góc qua các góc nội tiếp cùng chắn một cung hoặc góc phụ, góc kề bù trong tứ giác nội tiếp", "Chứng minh hai góc bằng nhau; EA là tia phân giác của góc CEK"),
    "T-56": ("V10-22", "Chứng minh hai đường thẳng vuông góc", "VD", "Cộng góc ra 90°, dùng trực tâm, đường trung trực, hoặc góc nội tiếp chắn nửa đường tròn", "Chứng minh OA ⊥ BC, SI ⊥ HK, góc EMH = 90°"),
    "T-57": ("V10-22", "Chứng minh hai đường thẳng song song", "VD", "Chỉ ra cặp góc đồng vị, so le bằng nhau hoặc cùng vuông góc, đường trung bình, Thalès đảo", "Chứng minh DE ∥ BC"),
    "T-58": ("V10-23", "Chứng minh tiếp tuyến", "VD", "Chứng minh góc giữa đường thẳng và bán kính bằng 90° nhờ hai tam giác bằng nhau hoặc cộng góc", "Chứng minh … là tiếp tuyến của đường tròn"),
    "T-59": ("V10-24", "Trung điểm, hai đoạn bằng nhau, tam giác cân, tứ giác đặc biệt", "VD", "Đưa về tam giác cân, tam giác bằng nhau, hai tỉ số bằng nhau hoặc tính chất hình bình hành", "Chứng minh I là trung điểm; DE = DF; tam giác HKM cân; tứ giác là hình thoi"),
    "T-60": ("V10-25", "Chứng minh thẳng hàng, đồng quy", "VDC", "Chứng minh góc bẹt, hai đường cùng vuông góc, hoặc dùng trực tâm, giao điểm trung trực", "Ba điểm C, P, E thẳng hàng; ba đường đồng quy"),
    "T-61": ("V10-25", "Điểm cố định, quỹ tích, cực trị hình học", "VDC", "Chỉ ra đại lượng không đổi; hoặc đánh giá độ dài, diện tích bằng bất đẳng thức", "Khi M di động; tìm vị trí để diện tích lớn nhất"),
    "T-62": ("V10-26", "Tính độ dài, số đo góc, diện tích", "TH", "Dùng Pythagore, tỉ số lượng giác, góc ở tâm, đồng dạng với số đo cho trước", "Cho R = 6 cm, tính độ dài, tính diện tích phần giới hạn"),
    "T-63": ("V10-27", "Lập hàm bậc hai một biến, đưa về bình phương", "VDC", "Đặt ẩn x, lập biểu thức bậc hai, viết −a(x − x₀)² + M; hoặc dùng tích lớn nhất khi tổng không đổi", "Tăng giá bớt khách, rào vườn biết chu vi, hình chữ nhật trong tam giác"),
    "T-64": ("V10-28", "Đưa về ax + b/x rồi dùng Cô-si hai số", "VDC", "Lập tổng hai số dương có tích không đổi, dùng a + b ≥ 2√(ab), tìm dấu bằng", "Diện tích hoặc tổng công cố định, hỏi chi phí nhỏ nhất; số máy và số ngày"),
    "T-65": ("V10-29", "Tách thành ba số rồi dùng Cô-si ba số", "VDC", "Tách ax² + b/x thành ba số có tích không đổi; hoặc tích ba thừa số có tổng không đổi", "Hộp, thùng, bể có thể tích cố định, tìm diện tích nhỏ nhất; cắt góc tấm bìa gấp hộp"),
    "T-66": ("V10-30", "Hệ bất phương trình, chọn phương án, nghiệm nguyên", "VDC", "Lập các bất phương trình ràng buộc, rút một ẩn, đánh giá rồi thử các giá trị nguyên", "Hai loại xe, hai loại sản phẩm; cắt thanh thép; mua ba loại cây đúng số tiền"),
    "T-67": ("V10-31", "Bất đẳng thức, giá trị lớn nhất, nhỏ nhất của biểu thức đại số", "VDC", "Biến đổi về bình phương, Cô-si, Bunyakovsky dưới điều kiện cho trước", "Cho x, y, z dương thoả mãn…, tìm giá trị nhỏ nhất của P"),
}

PROMPT = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm, làm việc PHÂN DẠNG ngân hàng đề ôn thi vào lớp 10 Hà Nội (chương trình 2018, đề khảo sát và thi thử). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Luật phân dạng (bắt buộc)
- MỘT MÃ = MỘT PHƯƠNG PHÁP GIẢI (một chuỗi bước). Hai ý cùng mã khi học sinh giải bằng cùng các bước, chỉ khác số liệu, bối cảnh, hình thức. Khác biệt ghi vào "bien_the" (tối đa 12 chữ, vd "đĩa quay", "x nguyên lớn nhất", "xuôi ngược dòng"), KHÔNG tạo mã mới.
- Chỉ dùng mã trong Danh mục, hoặc "NGOAI" (không thuộc mã nào: số học, phương trình vô tỉ, tổ hợp…). Mã chọn theo NỘI DUNG của ý, không theo số câu trong đề.
- Tự nháp cách giải rồi mới chọn mã. Phân biệt kỹ:
  · Xác suất: một hành động ⇒ T-06; hai hành động hoặc lấy hai vật ⇒ T-07.
  · Tính giá trị: x có căn đúng ngay ⇒ T-09; phải biến đổi x hoặc giải điều kiện để có x ⇒ T-10.
  · Rút gọn: có mẫu ba hạng tử phải tách hoặc mẫu bậc ba ⇒ T-13; chỉ phải đổi dấu mẫu ⇒ T-12; còn lại ⇒ T-11.
  · Câu phụ sau rút gọn: giải P < k (kể cả hỏi x nguyên lớn nhất) ⇒ T-14; so sánh hoặc chứng minh đúng với mọi x ⇒ T-15; có √P, |P|, P² mà hỏi TÌM x ⇒ T-16; P nguyên với x nguyên ⇒ T-17, với x thực hay "tất cả giá trị của x" ⇒ T-18; giá trị lớn nhất, nhỏ nhất CỦA P ⇒ T-19 hoặc T-20; P bằng số ⇒ T-21.
  · Toán lời văn: hai ẩn bậc nhất ⇒ lập hệ (T-23 … T-26); một ẩn ⇒ xem phương trình cuối là bậc nhất (T-27), ẩn ở mẫu dạng hiệu hai thương (T-28), tích hai đại lượng (T-29), làm chung ra bậc hai (T-30). "Ít nhất, nhiều nhất, không quá" mà lập bất phương trình bậc nhất ⇒ T-31.
  · Viète: hỏi GIÁ TRỊ biểu thức ⇒ T-32 … T-35; hỏi TÌM m (hoặc tham số khác) ⇒ T-36 (phương trình hệ số bằng số), T-37, T-38. Chỉ giải phương trình hoặc chứng minh có nghiệm ⇒ T-39.
  · Hình khối: đủ số đo thay thẳng ⇒ T-41; một khối nhưng thêm bước ⇒ T-42; từ hai khối trở lên ⇒ T-43; vật chìm, rót nước ⇒ T-44.
  · Bốn điểm cùng thuộc đường tròn / tứ giác nội tiếp: hai góc vuông có sẵn ⇒ T-48; có góc vuông từ tiếp tuyến ⇒ T-49; có góc phải suy từ góc nội tiếp chắn nửa đường tròn ⇒ T-50; không có hai góc vuông ⇒ T-51.
  · Đẳng thức tích: đúng một cặp tam giác đồng dạng ⇒ T-52; hai cặp rồi bắc cầu ⇒ T-53; Thalès, phân giác, cộng tích, tổng tỉ số ⇒ T-54.
  · Câu tối ưu: hàm bậc hai hoặc tổng không đổi ⇒ T-63; tổng hai số có tích không đổi ⇒ T-64; phải ba số ⇒ T-65; ràng buộc nhiều bất phương trình, số nguyên ⇒ T-66; biểu thức đại số thuần x, y, z ⇒ T-67.
- Một ý có NHIỀU yêu cầu: có đẳng thức tích thì mã chính là mã đẳng thức tích (T-52, T-53, T-54); không có thì lấy yêu cầu khó hơn. Mọi yêu cầu còn lại ghi vào "bien_the" theo đúng mẫu "kèm T-55" (nhiều thì "kèm T-55, T-57"). KHÔNG bỏ sót yêu cầu nào.

## Mức (cho học sinh học lực trung bình, lớp C)
- Mặc định lấy MỨC GỐC của mã. Chỉ đổi khi ý thật sự dễ hoặc khó hơn chuỗi bước chuẩn, và PHẢI ghi "ly_do_muc" (tối đa 15 chữ). Bằng mức gốc ⇒ ly_do_muc = "".
- Mức chỉ là NB, TH, VD, VDC. NB = một bước nhớ lại. TH = làm theo mẫu. VD = phải tự chọn cách, hai lớp suy luận trở lên. VDC = câu phân loại cuối đề.
- Lập hệ có phần trăm một lần ⇒ TH; hai lớp phần trăm (giảm rồi VAT, vốn cộng lãi nhiều kì) ⇒ VD.
- Ý c (ý cuối) của bài hình đường tròn phải kẻ thêm đường phụ hoặc dùng kết quả nhiều ý trước ⇒ VDC.

## Tách ý
- Dùng ĐÚNG các nhãn ý cho sẵn ở trường "y" của mỗi câu (cùng thứ tự, cùng chữ). Không thêm, không bớt, không đổi nhãn.
- "tom_tat": tối đa 15 chữ, nói ý đó hỏi gì (vd "Chứng minh AB·AC = AE·AS").

## Danh mục (mã | dạng | mức gốc | tên | cách làm | dấu hiệu)
{DANH_MUC}

## Kiểm lại trước khi nộp
- Đủ MỌI câu (đúng "ma"), đủ mọi nhãn ý; mọi ý có mã thuộc danh mục hoặc "NGOAI".
- Phân vân giữa hai mã thì chọn một và ghi vào "ghi_chu" của câu.

## Đầu ra
JSON đúng schema: {"cau": [{"ma": …, "y": [{"nhan","tom_tat","ma_kt","muc","bien_the","ly_do_muc"}], "ghi_chu": ""}], "ghi_chu": ""}.
Trường "cach_giai_cu" là ghi chú CŨ của người quét — chỉ tham khảo.

## Dữ liệu ({SO} câu, JSON)
'''

# Đề chuyên hoặc đề trắc nghiệm, khác cấu trúc đề Sở đại trà: giữ câu nhưng không tính vào % đề
KHAC_CAU_TRUC = {f"v10-{n}" for n in ("001", "002", "011", "012", "013", "036", "082", "092", "142", "148", "149", "152", "153", "154", "161")}

# Ba đề Sở, đọc từ PDF gốc: (câu, ý, tóm tắt, mã, mức, biến thể)
DE_SO = {
    "Sở 2024 — đề minh hoạ": [
        ("I1", "", "Tìm tần số và tần số tương đối nhóm [40; 42) từ biểu đồ", "T-02", "NB", "biểu đồ tần số ghép nhóm"),
        ("I2", "", "Xác suất kim chỉ vào số chia hết cho 4", "T-06", "NB", "đĩa quay 12 phần"),
        ("II", "1", "Tính A khi x = 9", "T-09", "NB", ""),
        ("II", "2", "Chứng minh B = (√x + 3)/(x − 4)", "T-12", "TH", "mẫu 4 − x"),
        ("II", "3", "Chứng minh P < P²", "T-15", "VD", ""),
        ("III1", "", "Tính tiền hai khoản đầu tư 6% và 8%", "T-24", "TH", "lãi suất"),
        ("III2", "", "Tính số sản phẩm mỗi ngày theo kế hoạch", "T-28", "TH", "năng suất, sớm 1 ngày"),
        ("III3", "", "Biết một nghiệm, tìm tổng bình phương hai nghiệm", "T-35", "VD", "tham số a"),
        ("IV1", "a", "Tính thể tích nước trong ly", "T-41", "NB", "hình trụ"),
        ("IV1", "b", "Tính thể tích mỗi viên bi khi nước dâng đầy ly", "T-44", "TH", "5 viên bi"),
        ("IV2", "a", "Chứng minh O, M, H, B cùng thuộc một đường tròn", "T-48", "TH", ""),
        ("IV2", "b", "Chứng minh ME·MH = BE·HC và ∠MHO = ∠MNA", "T-52", "VD", "kèm T-55"),
        ("IV2", "c", "Chứng minh C, P, E thẳng hàng", "T-60", "VDC", ""),
        ("V", "", "Tìm x để thể tích lều lớn nhất", "T-63", "VDC", "lều lăng trụ, tổng bình phương không đổi"),
    ],
    "Sở 2025 — đề chính thức": [
        ("I1", "", "Xác định tần số, tần số tương đối nhóm [12; 16)", "T-01", "NB", "bảng ghép nhóm"),
        ("I2", "", "Xác suất rút thẻ ghi số chia hết cho 3", "T-06", "NB", "8 thẻ"),
        ("II", "1", "Tính A khi x = 9", "T-09", "NB", ""),
        ("II", "2", "Chứng minh B = (√x + 2)/√x", "T-11", "TH", "mẫu x − 2√x"),
        ("II", "3", "Tìm số nguyên dương x lớn nhất để A/B < 1/2", "T-14", "VD", "x nguyên lớn nhất"),
        ("III1", "", "Tính quãng đường Hà Nội – Hải Phòng", "T-27", "TH", "chuyển động"),
        ("III2", "", "Tính giá niêm yết ba lô và máy tính", "T-24", "TH", "giảm giá"),
        ("III3", "", "Tìm m để (70 − mx₁²)/x₂ = x₁ + mx₂", "T-36", "VD", ""),
        ("IV1", "a", "Tính diện tích xung quanh thùng nước", "T-41", "NB", "hình trụ"),
        ("IV1", "b", "Tính thể tích nước đã dùng khi mực nước thấp hơn 40 cm", "T-41", "NB", "mực nước hạ 40 cm"),
        ("IV2", "a", "Chứng minh E, D, B, K cùng thuộc một đường tròn", "T-48", "TH", ""),
        ("IV2", "b", "Chứng minh AB·AC = AE·AS và EA là phân giác góc CEK", "T-52", "VD", "kèm T-55"),
        ("IV2", "c", "Chứng minh SI ⊥ HK", "T-56", "VDC", ""),
        ("V", "", "Bổ sung bao nhiêu xe để lợi nhuận lớn nhất", "T-63", "VDC", "thêm xe, giảm lợi nhuận mỗi xe"),
    ],
    "Sở 2026 — đề chính thức": [
        ("I1", "", "Xác định tần số, tần số tương đối nhóm [150; 155)", "T-01", "NB", "bảng ghép nhóm"),
        ("I2", "", "Xác suất lấy được bóng ghi số chẵn", "T-06", "NB", "6 bóng"),
        ("II", "1", "Tính A khi x = 25", "T-09", "NB", ""),
        ("II", "2", "Chứng minh B = √x/(√x + 3)", "T-11", "TH", "mẫu x − 9"),
        ("II", "3", "Tìm tất cả x để P = A·B nguyên", "T-18", "VD", ""),
        ("III1", "", "Tính số áo mỗi ngày theo kế hoạch", "T-27", "TH", "năng suất"),
        ("III2", "", "Tính số hoa hồng, hoa cúc", "T-23", "TH", "mua hai loại hoa"),
        ("III3", "", "Tính Q = (3x₂ − 1)/x₁ + 3x₁/x₂ − x₁", "T-33", "VD", ""),
        ("IV1", "a", "Tính diện tích xung quanh xô nước", "T-41", "NB", "hình trụ"),
        ("IV1", "b", "Cần múc ít nhất bao nhiêu xô để đầy bể 150 lít", "T-42", "TH", "80% thể tích xô"),
        ("IV2", "a", "Chứng minh A, H, D, C cùng thuộc một đường tròn", "T-48", "TH", "góc A vuông cho sẵn"),
        ("IV2", "b", "Chứng minh AE·BC = EH·AB và ∠EMH = 90°", "T-52", "VD", "kèm T-56"),
        ("IV2", "c", "Chứng minh tam giác HKM cân", "T-59", "VDC", ""),
        ("V", "", "Số công nhân, số ngày để tổng chi phí nhỏ nhất", "T-64", "VDC", "tích không đổi"),
    ],
}

SUA_TAY = {  # (id, ý) → sửa sau khi soát (17/12)
    ("v10-018-III3", ""): {"kt": "T-38", "bien_the": "hai nghiệm nguyên, xét ước của tích"},
    ("v10-007-III3", ""): {"kt": "T-39", "bien_the": "phương trình chứa căn", "ly_do_muc": "bình phương, phân tích nhân tử"},
    ("v10-088-III3", ""): {"kt": "T-39", "bien_the": "phương trình chứa căn"},
    ("v10-107-III3", ""): {"kt": "T-39", "bien_the": "phương trình chứa căn"},
    ("v10-023-III3", ""): {"kt": "T-33", "bien_the": "tìm a từ hệ thức rồi tính T"},
    ("v10-084-III3", ""): {"kt": "T-33", "bien_the": "tìm a từ hệ thức rồi tính T"},
    ("v10-041-IV2", "b"): {"kt": "T-52", "bien_the": "kèm T-55"},
}


def kho() -> list[dict]:
    return json.loads(BANK.read_text())["ban_ghi"]


def ky(r: dict) -> str:
    """Nhãn kỳ thi: loại đề + năm thi (năm sau trong niên khoá)."""
    if r["ma_de"] in KHAC_CAU_TRUC:
        return "Khác cấu trúc"
    m = re.search(r"\((20\d\d)\D(20\d\d)\)", r["nguon"])
    nam = max(2025, min(2026, int(m[2])))  # hai đề ghi "2026–2027" là đề khảo sát đầu năm mới, gộp 2026
    return ("Thi thử" if "thi thử" in r["loai_nguon"] else f"KSCL {nam}")


def sinh_viec() -> None:
    mas = list(KT) + ["NGOAI"]
    s = {"type": "string"}
    y = {"type": "object", "required": ["nhan", "tom_tat", "ma_kt", "muc", "bien_the", "ly_do_muc"],
         "properties": {"nhan": s, "tom_tat": s, "ma_kt": {"type": "string", "enum": mas},
                        "muc": {"type": "string", "enum": ["NB", "TH", "VD", "VDC"]}, "bien_the": s, "ly_do_muc": s}}
    SCHEMA.write_text(json.dumps({"type": "object", "required": ["cau", "ghi_chu"], "properties": {
        "cau": {"type": "array", "items": {"type": "object", "required": ["ma", "y", "ghi_chu"], "properties": {
            "ma": s, "y": {"type": "array", "minItems": 1, "items": y}, "ghi_chu": s}}}, "ghi_chu": s}}, ensure_ascii=False, indent=1))
    dm = "\n".join(f"{k} | {d} | {m} | {t} | {c} | {h}" for k, (d, t, m, c, h) in KT.items())
    tom = PROMPT.replace("{DANH_MUC}", dm)
    xong = {c["ma"] for c in da_gan().values()}
    rs = [r for r in kho() if r["id"] not in xong]
    hd = GEM / "hang-doi"
    for p in hd.glob(f"{TIEN_TO}*.json"):
        p.unlink()
    dot = 1 + max([int(p.stem[len(TIEN_TO):].split("-")[0]) for p in (GEM / "xong").glob(f"{TIEN_TO}*.json")] or [0])
    for i, k in enumerate(range(0, len(rs), CO_LO)):
        chunk = rs[k:k + CO_LO]
        data = [{"ma": r["id"], "de": r["de"], "y": [x["nhan"] for x in r["y"]], "cach_giai_cu": r["ky_thuat"]} for r in chunk]
        vid = f"{TIEN_TO}{dot + i:03d}"
        (hd / f"{vid}.json").write_text(json.dumps({
            "id": vid, "model": "gemini-4-neon-medium",
            "prompt": tom.replace("{SO}", str(len(data))) + json.dumps(data, ensure_ascii=False, indent=1) + "\n",
            "files": [], "schema": str(SCHEMA.relative_to(ROOT)), "timeout": "1200s",
            "meta": {"ma": [r["id"] for r in chunk]}}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{(len(rs) + CO_LO - 1) // CO_LO} việc {TIEN_TO}* ({len(rs)} câu)")


def da_gan() -> dict:
    kq = {}
    for p in sorted((GEM / "xong").glob(f"{TIEN_TO}*.json")):
        for c in (json.loads(p.read_text())["ket_qua"] or {}).get("cau", []):
            kq[c["ma"]] = c
    return kq


def gom() -> tuple[list[dict], list[str]]:
    kq, loi, ys = da_gan(), [], []
    for ten, cac_y in DE_SO.items():
        ma = "so-hn-" + {"4": "minh-hoa", "5": "2025", "6": "2026"}[ten[6]]
        for cau, n, tom, k, m, bt in cac_y:
            ys.append({"id": f"{ma}-{cau}", "y": n, "de_thi": ma, "cau_so": cau, "muc": m, "kt": k, "dang": KT[k][0], "ky": "Đề Sở",
                       "nguon": ten, "tom_tat": tom, "bien_the": bt, "ly_do_muc": "" if m == KT[k][2] else "ý c phân loại", "ghi_chu": ""})
    for r in kho():
        c = kq.get(r["id"])
        if not c:
            loi.append(f"{r['id']}: Gemini chưa gán")
            continue
        chuan = lambda t: re.sub(r"[^\w]", "", t).lower()  # noqa: E731
        gy = {chuan(y["nhan"]): y for y in c["y"]}
        for i, x in enumerate(r["y"]):
            g = gy.get(chuan(x["nhan"])) or (c["y"][i] if len(c["y"]) == len(r["y"]) else None)
            if not g:
                loi.append(f"{r['id']}: thiếu ý '{x['nhan']}'")
                continue
            k = g["ma_kt"]
            rec = {"id": r["id"], "y": x["nhan"], "de_thi": r["ma_de"], "cau_so": x["cau_so"], "muc": g["muc"], "muc_quet": x["muc"],
                   "kt": k, "ky": ky(r), "nguon": r["nguon"], "tom_tat": g["tom_tat"], "bien_the": g["bien_the"],
                   "ly_do_muc": g["ly_do_muc"], "ghi_chu": c.get("ghi_chu", ""), "ma_cu": x["ma_dang"]}
            rec.update(SUA_TAY.get((r["id"], x["nhan"]), {}))
            rec["dang"] = KT[rec["kt"]][0] if rec["kt"] in KT else "NGOAI"
            ys.append(rec)
    return ys, loi


def mau_so(ys: list[dict]) -> dict:
    d = collections.defaultdict(set)
    for y in ys:
        if y["ky"] != "Khác cấu trúc":
            d[y["ky"]].add(y["de_thi"])
            d["Tất cả"].add(y["de_thi"])
    return {k: len(v) for k, v in d.items()}


def co_dang(y: dict, d: str) -> bool:
    return y["dang"] == d or any(KT.get(k, ("",))[0] == d for k in re.findall(r"T-\d\d", y["bien_the"]))


def main() -> None:
    if "--viec" in sys.argv:
        sinh_viec()
        return
    ys, loi = gom()
    tong = mau_so(ys)
    print(f"{len(ys)} ý · lỗi {len(loi)} · mẫu số {tong}")
    for m in loi[:20]:
        print("  ✗", m)
    for d, (ten, nhom) in list(DANG.items()) + [("NGOAI", ("Ngoài danh mục", ""))]:
        yd = [y for y in ys if y["dang"] == d]
        c = collections.Counter(y["muc"] for y in yd)
        pct = [f"{k} {100 * len({y['de_thi'] for y in ys if co_dang(y, d) and (k == 'Tất cả' and y['ky'] != 'Khác cấu trúc' or y['ky'] == k)}) / n:3.0f}%"
               for k, n in tong.items()]
        print(f"{d:6s} {ten[:52]:52s} {len(yd):4d} {c['NB']}/{c['TH']}/{c['VD']}/{c['VDC']} | " + " ".join(pct))
        for k in [k for k in KT if KT[k][0] == d]:
            print(f"     {k} {KT[k][1][:60]:60s} {sum(y['kt'] == k for y in yd)}")
    print("Đổi mức không lý do:", sum(y["kt"] in KT and y["muc"] != KT[y["kt"]][2] and not y["ly_do_muc"] for y in ys))
    if "--ghi" in sys.argv and not loi:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps({"dang": DANG, "kt_chi_tiet": KT, "mau_so": tong, "y": ys}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Đã ghi {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
