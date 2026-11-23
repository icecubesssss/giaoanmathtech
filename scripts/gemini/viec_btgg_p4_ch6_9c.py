#!/usr/bin/env python3
"""Việc Gemini — Phiếu 4 ch.VI 9C: LUẬT BỚT GIÀN GIÁO DẦN (Thầy duyệt 23/11/2026).

Người duyệt: "bài TH và VD đều tách câu từng bước a, b, c ⇒ phần trình bày theo yêu cầu a, b, c chưa đạt, nhiều gợi ý
quá, đến cuối phiếu vẫn còn gợi ý". Hướng sửa Thầy duyệt:
  - bài đầu mạch giữ tối đa 2 câu dẫn, bài thứ hai tối đa 1, bài cuối mạch / bài đích / bài VD / BTVN = đề nguyên;
  - số thẻ NB bỏ ra bù bằng câu NB ĐỨNG RIÊNG một bước (trắc nghiệm công thức, Đúng–Sai, trả lời ngắn) cùng dang_id NB2,
    đặt ở đầu chặng (đầu Luyện tập 1, đầu Luyện tập 2, đầu BTVN — đầu chặng vì dan_dat_gate cấm tụt mức trong chặng).
Không đổi bài, lý thuyết, ví dụ. Seed hiện tại là nguồn sự thật (KHÔNG chạy lại lap_p4_ch6_9c.py).

Sơ đồ Claude chốt ở KHUNG dưới (thứ tự khối mới, nhãn mới, câu dẫn giữ lại, câu NB mới: mục tiêu → output, nguồn, đáp án).
Gemini viết: chữ câu NB mới + lời giải mọi bài đụng tới + ghi chú giáo viên. Lắp: lap_btgg_p4_ch6_9c.py.

    .venv/bin/python scripts/gemini/viec_btgg_p4_ch6_9c.py
    python3 scripts/gemini/tho.py --song-song 2      (btgg-p4-ch6-9c-lop, btgg-p4-ch6-9c-btvn)
    .venv/bin/python scripts/gemini/lap_btgg_p4_ch6_9c.py [--ghi]
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from viec_sua_p4_ch6_9c import CHUNG2  # noqa: E402
from viec_dung_p4_ch6_9c import MODEL, SEED  # noqa: E402

VID_LOP, VID_BTVN = "btgg-p4-ch6-9c-lop", "btgg-p4-ch6-9c-btvn"
SCHEMA = "scripts/gemini/schema/bot-gian-giao-phieu.json"

# ── Bài cũ: câu dẫn giữ lại (chữ cái ý cũ) hoặc câu dẫn gộp (chuỗi), thẻ ý cuối ───────────────────────────────
# None = đề nguyên, không ý (thẻ đặt đầu đề).
GIU = {
    "Bài 2.": ["b", "c"],            # Mạch 1 (bài duy nhất của mạch, bài tự luận đầu tiên của phiếu) — giữ 2 câu dẫn
    "Bài 3.": ["b", "c"],            # đầu Mạch 2
    "Bài 4.": None,                  # cuối Mạch 2
    "Bài 5.": ["b", "c"],            # đầu Mạch 3
    "Bài 6.": [r"Gọi vận tốc của máy bay lúc đi là $x$ (km/h, $x>0$). Viết thời gian bay lúc về theo $x$."],  # bài 2 của mạch
    "Bài 7.": [r"Gọi vận tốc của xe máy là $x$ (km/h, $x>0$). Viết thời gian ô tô đi hết quãng đường AB theo $x$."],
    "Bài 8.": None,                  # cuối Mạch 3
    "Bài 9.": ["c", "d"],            # đầu Mạch 4
    "Bài 10.": None,                 # VD, cuối Mạch 4
    "Bài 11.": None,                 # VD, BÀI ĐÍCH
    **{f"Bài {n}.": None for n in range(12, 22)},   # BTVN: đề nguyên
}

# ── Câu NB mới đứng riêng (Claude chốt mục tiêu → output, nguồn, đáp án; Gemini viết chữ) ─────────────────────
# (nhãn mới, tier, hình thức, [ (mục tiêu → output, đáp án, nguồn) ... ])
NGUON = {
    "van-dien": ("HK2 THCS Văn Điển, 2024--2025", "Để chở hết 120 tấn hàng ủng hộ đồng bào miền Trung khắc phục hậu quả của cơn bão Yagi, một đội tình nguyện dự định dùng một số xe cùng loại. Lúc sắp khởi hành thì đội được bổ sung thêm 5 xe cùng loại nên mỗi xe chở ít hơn 2 tấn hàng so với dự định. Hỏi lúc đầu đội có bao nhiêu xe?"),
    "trung-vuong": ("GK2 THCS Trưng Vương, 2025--2026", "Để kịp giao 60 tấn bánh kẹo cho dịp tết Bính Ngọ, một công ty vận tải dự định điều động một số xe tải cùng loại, mỗi xe chở khối lượng hàng như nhau. Tuy nhiên, trước ngày xuất phát, có 5 xe tải được điều động đi làm việc khác. Để kịp tiến độ giao hàng, mỗi xe tải còn lại phải chở nhiều hơn dự định ban đầu 2 tấn hàng (mà vẫn đảm bảo quy định về tải trọng). Hỏi theo kế hoạch ban đầu, công ty dự định sử dụng bao nhiêu xe tải để vận chuyển hết 60 tấn bánh kẹo này?"),
    "cau-giay": ("HK2 Phòng GD\\&ĐT Cầu Giấy, 2024--2025", "Một tổ sản xuất có kế hoạch làm 360 sản phẩm theo năng suất dự kiến. Nếu mỗi ngày tổ làm thêm 15 sản phẩm so với dự định, thì sẽ hoàn thành sớm hơn 2 ngày. Hỏi theo kế hoạch, tổ sản xuất dự định làm bao nhiêu sản phẩm mỗi ngày?"),
    "lang-thuong": ("đề minh họa tuyển sinh lớp 10, Phòng GD\\&ĐT Đống Đa, đề 08 (THCS Láng Thượng), 2025--2026", "Bác Tâm đi ca nô xuôi dòng sông từ bến A đến bến B dài 48km. Khi đến bến B, ca nô nghỉ 30 phút sau đó lại ngược dòng từ bến B về bến A. Tổng thời gian kể từ lúc bác Tâm đi ca nô từ bến A đến khi ca nô quay trở về bến A là 4 giờ 6 phút. Tìm vận tốc riêng của ca nô, biết vận tốc dòng nước là 3km/h."),
    "tl53": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "Hai vòi nước cùng chảy vào một bể cạn thì 1 giờ 20 phút đầy bể. Nếu để chảy một mình thì vòi thứ nhất chảy đầy bể nhanh hơn vòi thứ hai là 2 giờ. Hãy tính thời gian mỗi vòi chảy một mình đầy bể."),
    "phan-dinh-phung": ("HK2 THCS Phan Đình Phùng, Đà Nẵng, 2025--2026", "Một bạn học sinh dự định chạy bộ từ công viên A đến công viên B với vận tốc không đổi. Sau khi chạy được 15 phút thì bạn dừng lại nghỉ 6 phút. …"),
    "phuc-dong": ("HK2 THCS Phúc Đồng, mã đề 902, 2024--2025", "Một người đi xe đạp từ địa điểm A đến địa điểm B với vận tốc không đổi, hai địa điểm cách nhau 30km. Khi đi từ B về A, người đó chọn đường khác dễ hơn nhưng dài hơn con đường cũ 6km. Vì lúc về, người đó đi với vận tốc lớn hơn vận tốc lúc đi là 3km/h nên thời gian về vẫn ít hơn thời gian đi là 20 phút. Tính vận tốc lúc đi của người đó."),
    "tl18": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "… Tính vận tốc lúc đi, biết thời gian về nhiều hơn thời gian đi là 1h30’?"),
    "to-vinh-dien": ("đề minh họa tuyển sinh lớp 10, Phòng GD\\&ĐT Đống Đa, đề 17 (THCS Tô Vĩnh Diện), 2025--2026", "Một chiếc ca nô chuyển động xuôi dòng từ A đến B sau đó ngược dòng từ B về A hết tổng cộng 6 giờ. Biết quãng đường sông từ A đến B dài 144 km và vận tốc của dòng nước là 7 km/h. Tính vận tốc của ca nô khi nước yên lặng."),
    "lomonoxop-24": ("HK2 THCS\\&THPT M.V. Lômônôxốp, 2024--2025", "Một ô tô và một xe máy khởi hành cùng một lúc từ A để đi đến B. Vận tốc của ô tô lớn hơn vận tốc của xe máy là 10 km/h nên ô tô đến B sớm hơn xe máy 30 phút. Biết quãng đường AB dài 100 km. Tính vận tốc của xe máy."),
    "tl52": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "Hai vòi nước cùng chảy vào một bể thì sẽ đầy bể trong 12 giờ. Nếu từng vòi chảy riêng thì thời gian vòi thứ nhất chảy đầy bể ít hơn vòi thứ hai là 10 giờ. Hỏi nếu để vòi thứ nhất chảy một mình thì bao lâu đầy bể?"),
    "tl43": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "Một công ty điều một số xe tải để chở 67,5 tấn hàng. Khi đến kho hàng thì có 3 xe bị hỏng nên để chở hết số hàng thì mỗi xe còn lại phải chở thêm 0,25 tấn so với dự định ban đầu. Hỏi số xe được điều đến chở hàng là bao nhiêu? Biết rằng khối lượng hàng mỗi xe chở là như nhau."),
    "my-dinh-2": ("GK2 THCS Mỹ Đình 2, 2025--2026", "Một người đi xe đạp từ A đến B với vận tốc không đổi. Khi đi từ B về A người đó giảm vận tốc 3 km/h so với lúc đi nên thời gian đi ít hơn thời gian về là 6 phút. Tính vận tốc người đi xe đạp lúc đi và về, biết quãng đường AB dài 6 km."),
    "ha-dong": ("KSCL lớp 9, Phòng GD\\&ĐT Hà Đông, 2025--2026", "… thời gian hoàn thành công việc vẫn chậm so với dự định là 12 phút …"),
    "tl20": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "… Sau khi đi được nửa quãng đường người đó dừng lại nghỉ 18 phút …"),
    "tam-khuong": ("đề minh họa tuyển sinh lớp 10, Phòng GD\\&ĐT Đống Đa, đề 13 (THCS Tam Khương), 2025--2026", "… Tổng thời gian đạp xe cả đi và về của Khôi là 44 phút …"),
    "luyen-de-5": ("đề luyện thi vào 10 Mathtech, đề 5, 2025--2026", "… tổng thời gian đạp xe cả khi đi và khi về của bạn là 54 phút …"),
    "tl55": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "Một quả bóng được ném lên theo phương thẳng đứng từ mặt đất với vận tốc ban đầu là 14,7 m/s. Khi bỏ qua sức cản của không khí, độ cao h (m) của quả bóng so với mặt đất được tính theo thời gian t (giây) bởi công thức: h(t) = −4,9t² + 14,7t (t ≥ 0). … Sau bao lâu thì quả bóng đó rơi tiếp đất?"),
    "gia-lam": ("HK2 Phòng GD\\&ĐT Gia Lâm, 2024--2025", "Một mảnh đất hình chữ nhật có chiều dài hơn chiều rộng 2 m và diện tích bằng 24 m². Tính chiều dài, chiều rộng và chu vi của mảnh đất đó."),
    "nguyen-truong-to": ("đề minh họa tuyển sinh lớp 10, Phòng GD\\&ĐT Đống Đa, đề 10 (THCS Nguyễn Trường Tộ), 2025--2026", "Một mảnh đất hình chữ nhật có diện tích là 600m². Nếu tăng chiều rộng thêm 4m và giảm chiều dài đi 5m thì diện tích mảnh đất không đổi. Tính chu vi mảnh đất đó."),
    "kim-son": ("GK1 THCS Kim Sơn, 2024--2025", "Một tổ công nhân dự định làm xong 240 sản phẩm trong một thời gian nhất định. Nhưng khi thực hiện, nhờ cải tiến kĩ thuật nên mỗi ngày tổ đã làm tăng thêm 10 sản phẩm so với dự định. Do đó tổ đã hoàn thành công việc sớm hơn dự định 2 ngày. Hỏi theo kế hoạch, mỗi ngày tổ phải làm được bao nhiêu sản phẩm?"),
    "tl42": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "Một công ty vận tải điều một số xe tải để chở 90 tấn hàng. Khi đến kho hàng có 2 xe bị hỏng nên để chở hết số hàng thì mỗi xe còn lại phải chở thêm 0,5 tấn so với dự định ban đầu. Hỏi số xe được điều đến chở hàng là bao nhiêu? Biết rằng khối lượng chở ở mỗi xe là như nhau."),
    "co-dong": ("GK2 THCS Cổ Đông, 2024--2025", "Bạn Hoa đi xe đạp từ nhà đến địa điểm A với vận tốc không đổi. Khi từ địa điểm A trở về nhà vẫn trên con đường đó, bạn Hoa tăng vận tốc thêm 4 km/h so với vận tốc dự định, do đó thời gian về ít hơn thời gian đi là 15 phút. Tính vận tốc của bạn Hoa lúc đi biết rằng quãng đường từ nhà bạn Hoa đến địa điểm A dài 12 km."),
    "sgk-6.32": ("SGK Toán 9 tập hai, Bài tập 6{.}32", "Một ô tô khách khởi hành từ Hà Nội đi Hải Phòng. Sau đó 30 phút, một ô tô con xuất phát từ cùng địa điểm ở Hà Nội và cũng đi về Hải Phòng trên cùng tuyến đường, với vận tốc lớn hơn vận tốc của ô tô khách là 20 km/h. Hai xe đến cùng một địa điểm ở Hải Phòng tại cùng một thời điểm. Hãy tính vận tốc của mỗi ô tô, biết rằng quãng đường Hà Nội – Hải Phòng dài khoảng 120 km."),
    "thai-thinh-26": ("thi thử vào 10, THCS Thái Thịnh, 2026--2027", "Khoảng cách giữa hai bến sông A và B là 48 km. Một ca nô đi từ bến A đến bến B, rồi quay ngay lại bến A trên cùng dòng sông đó. Thời gian cả đi và về là 5 giờ. Tính vận tốc của ca nô khi nước yên lặng, biết rằng vận tốc của dòng nước là 4 km/h."),
    "tl50": ("tài liệu Mathtech \\textquotedblleft Giải bài toán bằng cách lập phương trình\\textquotedblright", "Hai người thợ cùng làm chung một công việc trong 6 giờ thì xong. Nếu họ làm riêng thì người thứ nhất hoàn thành công việc nhanh hơn người thứ hai là 5 giờ. Hỏi nếu làm riêng thì mỗi người cần bao nhiêu giờ để xong công việc đó?"),
    "so-hn": ("đề minh họa tuyển sinh lớp 10, Sở GD\\&ĐT Hà Nội", "(công thức dùng ở bài năng suất của phiếu)"),
    "ba-dinh": ("GK2 THCS Ba Đình, 2024--2025", "(công thức chia đều dùng ở bài đội xe của phiếu)"),
    "dong-da-18": ("đề minh họa tuyển sinh lớp 10, Phòng GD\\&ĐT Đống Đa, đề 18, 2025--2026", "(công thức $t=\\dfrac{s}{v}$ dùng ở bài ca nô của phiếu)"),
    "ung-hoa": ("thi thử vào 10 lần 3, Phòng GD\\&ĐT Ứng Hòa, 2024--2025", "(công thức phần việc trong 1 giờ dùng ở bài làm chung của phiếu)"),
    "son-dong": ("GK1 THCS Sơn Đồng, 2024--2025", "(công thức năng suất dùng ở bài BTVN của phiếu)"),
    "sgk-vd2": ("SGK Toán 9 tập hai, Bài 21, Ví dụ 2", "(vận tốc xuôi dòng, ngược dòng của tàu du lịch)"),
}

MOI = [
    # ---------------- Luyện tập 1 (sau Bài 1, trước Mạch 1) ----------------
    ("Bài 2.", "onclass", "tn", [("Nhớ công thức thời gian hoàn thành công việc theo khối lượng công việc và năng suất → PHƯƠNG ÁN theo thứ tự (viết bằng chữ trong \\text{}, dạng \\dfrac): A. khối lượng công việc $\\times$ năng suất · B. năng suất chia khối lượng công việc · C. khối lượng công việc chia năng suất · D. khối lượng công việc $+$ năng suất.", "C", "so-hn")]),
    ("Bài 3.", "onclass", "tn", [("Có $A$ tấn hàng chia đều cho $k$ xe ($k\\in\\mathbb N^*$) → mỗi xe chở bao nhiêu tấn. PHƯƠNG ÁN theo thứ tự: A. $A\\cdot k$ · B. $\\dfrac{k}{A}$ · C. $A-k$ · D. $\\dfrac{A}{k}$.", "D", "ba-dinh")]),
    ("Bài 4.", "onclass", "ds", [("Một khẳng định Đúng/Sai về ĐIỀU KIỆN của ẩn: tóm tắt đủ dữ kiện cần (60 tấn hàng, dự định dùng một số xe, trước ngày xuất phát có 5 xe điều đi làm việc khác); khẳng định: \"Gọi số xe tải công ty dự định sử dụng là $x$ (xe) thì điều kiện của $x$ là $x\\in\\mathbb N^*$.\"", "Sai: số xe còn lại $x-5$ phải dương nên điều kiện là $x\\in\\mathbb N$, $x>5$", "trung-vuong")]),
    ("Bài 5.", "onclass", "tl", [
        ("a) Tóm tắt dữ kiện (120 tấn hàng, đội dự định dùng $x$ xe cùng loại, lúc sắp khởi hành được bổ sung thêm 5 xe cùng loại) → viết số tấn hàng mỗi xe thực tế phải chở theo $x$.", "$\\dfrac{120}{x+5}$ (tấn)", "van-dien"),
        ("b) Tóm tắt dữ kiện (kế hoạch làm 360 sản phẩm, mỗi ngày dự định làm $x$ sản phẩm, thực tế mỗi ngày làm thêm 15 sản phẩm) → viết số ngày tổ làm xong 360 sản phẩm trong thực tế theo $x$.", "$\\dfrac{360}{x+15}$ (ngày)", "cau-giay")]),
    # ---------------- Luyện tập 2 (đầu chặng, trước Mạch 3) ----------------
    ("Bài 9.", "onclass", "tn", [("Công thức thời gian $t$ khi biết quãng đường $s$ và vận tốc $v$ (chuyển động đều) PHƯƠNG ÁN theo thứ tự: A. $t=s\\cdot v$ · B. $t=\\dfrac{s}{v}$ · C. $t=\\dfrac{v}{s}$ · D. $t=s+v$.", "B", "dong-da-18")]),
    ("Bài 10.", "onclass", "tn", [("Một người làm một mình xong một công việc trong $t$ giờ ($t>0$) → trong $1$ giờ làm được bao nhiêu phần công việc. PHƯƠNG ÁN theo thứ tự: A. $\\dfrac{1}{t}$ · B. $t$ · C. $1-t$ · D. $\\dfrac{t}{2}$.", "A", "ung-hoa")]),
    ("Bài 11.", "onclass", "ds", [("Đúng/Sai về điều kiện của ẩn bài ca nô: tóm tắt (ca nô xuôi dòng từ A đến B dài 48 km rồi ngược dòng về A, vận tốc dòng nước 3 km/h); khẳng định: \"Gọi vận tốc riêng của ca nô (khi nước yên lặng) là $x$ (km/h) thì điều kiện của $x$ là $x>0$.\"", "Sai: vận tốc ngược dòng $x-3$ phải dương nên điều kiện là $x>3$", "lang-thuong")]),
    ("Bài 12.", "onclass", "ds", [("Đúng/Sai về biểu diễn đại lượng bài làm chung: tóm tắt (hai vòi cùng chảy vào một bể cạn, chảy một mình thì vòi thứ nhất đầy bể nhanh hơn vòi thứ hai 2 giờ); khẳng định: \"Gọi thời gian vòi thứ nhất chảy một mình đầy bể là $x$ (giờ) thì thời gian vòi thứ hai chảy một mình đầy bể là $x-2$ (giờ).\"", "Sai: vòi thứ hai chảy chậm hơn nên cần $x+2$ (giờ)", "tl53")]),
    ("Bài 13.", "onclass", "tl", [
        ("Câu dẫn chung: \"Đổi các khoảng thời gian sau ra giờ.\" rồi 5 ý, mỗi ý chỉ một khoảng thời gian. a) $15$ phút", "$\\dfrac14$ giờ", "phan-dinh-phung"),
        ("b) $6$ phút", "$\\dfrac{1}{10}$ giờ", "phan-dinh-phung"),
        ("c) $20$ phút", "$\\dfrac13$ giờ", "phuc-dong"),
        ("d) $1$ giờ $30$ phút", "$\\dfrac32$ giờ", "tl18"),
        ("e) $4$ giờ $6$ phút", "$\\dfrac{41}{10}$ giờ", "lang-thuong")]),
    ("Bài 14.", "onclass", "tl", [
        ("Câu dẫn chung: \"Viết các đại lượng sau theo $x$.\" a) Người đi xe đạp từ A đến B cách nhau 30 km với vận tốc lúc đi $x$ (km/h) → thời gian đi từ A đến B.", "$\\dfrac{30}{x}$ (giờ)", "phuc-dong"),
        ("b) Cùng người đó: lúc về đi đường khác dài hơn đường cũ 6 km, vận tốc lớn hơn lúc đi 3 km/h → thời gian về.", "$\\dfrac{36}{x+3}$ (giờ)", "phuc-dong"),
        ("c) Ca nô trên đoạn sông AB dài 144 km, vận tốc dòng nước 7 km/h, vận tốc ca nô khi nước yên lặng $x$ (km/h) → thời gian xuôi dòng từ A đến B.", "$\\dfrac{144}{x+7}$ (giờ)", "to-vinh-dien"),
        ("d) Cùng ca nô đó → thời gian ngược dòng từ B về A.", "$\\dfrac{144}{x-7}$ (giờ)", "to-vinh-dien"),
        ("e) Ô tô và xe máy cùng đi quãng đường AB dài 100 km, vận tốc ô tô lớn hơn vận tốc xe máy 10 km/h, vận tốc xe máy là $x$ (km/h) → thời gian ô tô đi hết quãng đường AB.", "$\\dfrac{100}{x+10}$ (giờ)", "lomonoxop-24"),
        ("f) Chảy riêng thì vòi thứ nhất đầy bể ít hơn vòi thứ hai 10 giờ, vòi thứ nhất chảy riêng đầy bể trong $x$ (giờ) → thời gian vòi thứ hai chảy riêng đầy bể.", "$x+10$ (giờ)", "tl52"),
        ("g) Hai vòi cùng chảy vào một bể thì 12 giờ đầy bể → trong 1 giờ cả hai vòi chảy được bao nhiêu phần bể (ý này không có $x$).", "$\\dfrac{1}{12}$ (bể)", "tl52")]),
    # ---------------- BTVN (đầu BTVN) ----------------
    ("Bài 22.", "btvn", "tn", [("Công thức năng suất theo khối lượng công việc và thời gian hoàn thành → PHƯƠNG ÁN theo thứ tự (chữ trong \\text{}, dạng \\dfrac): A. khối lượng công việc $\\times$ thời gian · B. thời gian chia khối lượng công việc · C. khối lượng công việc $-$ thời gian · D. khối lượng công việc chia thời gian.", "D", "son-dong")]),
    ("Bài 23.", "btvn", "tn", [("Ca nô có vận tốc khi nước yên lặng $x$ (km/h), vận tốc dòng nước $y$ (km/h) với $x>y>0$ → vận tốc ngược dòng. PHƯƠNG ÁN theo thứ tự: A. $x+y$ · B. $x-y$ · C. $y-x$ · D. $x\\cdot y$.", "B", "sgk-vd2")]),
    ("Bài 24.", "btvn", "ds", [("Đúng/Sai về điều kiện của ẩn: tóm tắt (công ty điều một số xe tải chở 67,5 tấn hàng, đến kho có 3 xe bị hỏng); khẳng định \"Gọi số xe được điều đến là $x$ (xe) thì điều kiện của $x$ là $x\\in\\mathbb N^*$.\"", "Sai: số xe còn lại $x-3$ phải dương nên điều kiện là $x\\in\\mathbb N$, $x>3$", "tl43")]),
    ("Bài 25.", "btvn", "ds", [("Đúng/Sai về đơn vị khi lập phương trình: tóm tắt (người đi xe đạp từ A đến B rồi từ B về A, thời gian đi ít hơn thời gian về 6 phút); khẳng định \"Gọi thời gian đi và thời gian về lần lượt là $t_1$ và $t_2$ (giờ) thì $t_2-t_1=6$.\"", "Sai: $6$ phút $=\\dfrac{1}{10}$ giờ nên $t_2-t_1=\\dfrac{1}{10}$", "my-dinh-2")]),
    ("Bài 26.", "btvn", "tl", [
        ("Câu dẫn chung: \"Đổi các khoảng thời gian sau ra giờ.\" a) $12$ phút", "$\\dfrac15$ giờ", "ha-dong"),
        ("b) $18$ phút", "$\\dfrac{3}{10}$ giờ", "tl20"),
        ("c) $44$ phút", "$\\dfrac{11}{15}$ giờ", "tam-khuong"),
        ("d) $54$ phút", "$\\dfrac{9}{10}$ giờ", "luyen-de-5")]),
    ("Bài 27.", "btvn", "tl", [
        ("Câu dẫn chung: \"Trả lời các câu hỏi sau.\" a) Quả bóng ném lên thẳng đứng từ mặt đất, độ cao $h=-4{,}9t^2+14{,}7t$ (m) sau $t$ giây → khi quả bóng rơi tiếp đất thì $h$ bằng bao nhiêu.", "$h=0$", "tl55"),
        ("b) Cùng quả bóng → viết phương trình ẩn $t$ ứng với lúc quả bóng rơi tiếp đất.", "$-4{,}9t^2+14{,}7t=0$", "tl55"),
        ("c) Mảnh đất hình chữ nhật có chiều dài hơn chiều rộng 2 m, chiều rộng $x$ (m) → viết chiều dài theo $x$.", "$x+2$ (m)", "gia-lam"),
        ("d) Cùng mảnh đất → viết diện tích theo $x$.", "$x(x+2)$ (m$^2$)", "gia-lam"),
        ("e) Mảnh đất hình chữ nhật có diện tích $600\\ \\text{m}^2$, chiều rộng $x$ (m) → viết chiều dài theo $x$.", "$\\dfrac{600}{x}$ (m)", "nguyen-truong-to"),
        ("f) Cùng mảnh đất, tăng chiều rộng thêm 4 m và giảm chiều dài đi 5 m → viết chiều rộng và chiều dài lúc sau theo $x$.", "$x+4$ (m) và $\\dfrac{600}{x}-5$ (m)", "nguyen-truong-to"),
        ("g) Tổ công nhân dự định làm 240 sản phẩm, mỗi ngày dự định làm $x$ sản phẩm → viết số ngày dự định theo $x$.", "$\\dfrac{240}{x}$ (ngày)", "kim-son"),
        ("h) Cùng tổ, thực tế mỗi ngày làm tăng thêm 10 sản phẩm → viết số ngày thực tế theo $x$.", "$\\dfrac{240}{x+10}$ (ngày)", "kim-son"),
        ("i) Công ty điều $x$ xe tải chở 90 tấn hàng, đến kho có 2 xe bị hỏng → viết số tấn hàng mỗi xe còn lại phải chở theo $x$.", "$\\dfrac{90}{x-2}$ (tấn)", "tl42")]),
    ("Bài 28.", "btvn", "tl", [
        ("Câu dẫn chung: \"Viết các đại lượng sau theo $x$.\" a) Bạn Hoa đi xe đạp từ nhà đến địa điểm A dài 12 km với vận tốc lúc đi $x$ (km/h) → thời gian đi.", "$\\dfrac{12}{x}$ (giờ)", "co-dong"),
        ("b) Lúc về vẫn đường đó, tăng vận tốc thêm 4 km/h → thời gian về.", "$\\dfrac{12}{x+4}$ (giờ)", "co-dong"),
        ("c) Ô tô khách đi từ Hà Nội đến Hải Phòng dài 120 km với vận tốc $x$ (km/h) → thời gian ô tô khách đi.", "$\\dfrac{120}{x}$ (giờ)", "sgk-6.32"),
        ("d) Ô tô con đi cùng tuyến đường đó với vận tốc lớn hơn ô tô khách 20 km/h → thời gian ô tô con đi.", "$\\dfrac{120}{x+20}$ (giờ)", "sgk-6.32"),
        ("e) Ca nô có vận tốc khi nước yên lặng $x$ (km/h), vận tốc dòng nước 4 km/h → vận tốc xuôi dòng và vận tốc ngược dòng.", "$x+4$ (km/h) và $x-4$ (km/h)", "thai-thinh-26"),
        ("f) Cùng ca nô, khoảng cách hai bến A và B là 48 km → thời gian ca nô xuôi dòng từ A đến B.", "$\\dfrac{48}{x+4}$ (giờ)", "thai-thinh-26"),
        ("g) Hai người thợ cùng làm chung một công việc thì 6 giờ xong → trong 1 giờ cả hai người làm được bao nhiêu phần công việc (ý không có $x$).", "$\\dfrac16$ (công việc)", "tl50"),
        ("h) Làm riêng thì người thứ nhất xong nhanh hơn người thứ hai 5 giờ, người thứ nhất làm riêng xong trong $x$ (giờ) → thời gian người thứ hai làm riêng xong.", "$x+5$ (giờ)", "tl50"),
        ("i) Cùng hai người đó → trong 1 giờ người thứ hai làm được bao nhiêu phần công việc.", "$\\dfrac{1}{x+5}$ (công việc)", "tl50")]),
]

# Thứ tự khối mới: (nhãn mới, nguồn) — "cu:Bài N." = bài cũ đổi nhãn, "moi:Bài N." = câu NB mới; ("H", chữ) = tiêu đề/khối giữ nguyên.
DOI_NHAN = {**{"Bài 1.": "Bài 1."},
            **{f"Bài {o}.": f"Bài {o + 4}." for o in range(2, 5)},     # 2,3,4 → 6,7,8
            **{f"Bài {o}.": f"Bài {o + 10}." for o in range(5, 12)},   # 5..11 → 15..21
            **{f"Bài {o}.": f"Bài {o + 17}." for o in range(12, 22)}}  # 12..21 → 29..38


def de_moi(seed_blocks: dict[str, dict], nhan_cu: str) -> str:
    """Statement mới của bài cũ (máy lắp, không viết chữ mới): đề gốc + câu dẫn giữ lại + ý cuối."""
    st = seed_blocks[nhan_cu]["statement"]
    phan = st.split("[[br]]")
    de = phan[0]
    y = {m.group(1): m.group(2) for p in phan[1:] if (m := re.match(r"([a-e])\) \[(?:NB|TH|VD)\] (.*)", p))}
    the_cuoi = re.search(r"\[(TH|VD)\]", phan[-1]).group(1)
    giu = GIU[nhan_cu]
    if giu is None:
        return f"[{the_cuoi}] {de}"
    out = [de]
    for i, g in enumerate(giu):
        chu = y[g] if len(g) == 1 else g
        out.append(f"{'abc'[i]}) [NB] {chu}")
    cuoi = re.sub(r"^[a-e]\) ", "", phan[-1])
    out.append(f"{'abc'[len(giu)]}) {cuoi}")
    return "[[br]]".join(out)


def bai_cu(seed: dict) -> dict[str, dict]:
    return {b["label"]: b for s in seed["stages"] for b in s["blocks"] if b.get("type") == "problem"}


def mo_ta_cu(seed_blocks, nhan_cu):
    b = seed_blocks[nhan_cu]
    moi = DOI_NHAN[nhan_cu]
    return (f"### {moi} (bài cũ {nhan_cu} đổi nhãn) tier={b['tier']} level={b['level']}\n"
            f"ĐỀ MỚI (chép NGUYÊN vào \"statement\"): {de_moi(seed_blocks, nhan_cu)}\n"
            f"ĐỀ CŨ: {b['statement']}\n"
            f"LỜI GIẢI CŨ (số liệu đúng, đã kiểm): {b['solution']}\n")


def mo_ta_moi(m):
    nhan, tier, ht, y = m
    ten = {"tn": "TRẮC NGHIỆM 4 phương án (trường \"options\" 4 chuỗi, \"answer\" = \"A\"/\"B\"/\"C\"/\"D\")",
           "ds": "ĐÚNG/SAI một khẳng định (statement = \"[NB] Khẳng định sau đúng hay sai? Vì sao?\", trường \"dung_sai\" = [khẳng định], \"answer\" = \"Đúng\"/\"Sai\")",
           "tl": "TRẢ LỜI NGẮN nhiều ý (statement = câu dẫn chung rồi các ý \"[[br]]a) [NB] …\", không \"options\"/\"dung_sai\"; \"answer\" = \"a) … · b) …\")"}[ht]
    dong = [f"### {nhan} CÂU NB MỚI tier={tier} level=1 dang_id=NB2 — {ten}"]
    for muc, dap, ng in y:
        tn, de = NGUON[ng]
        dong.append(f"- {muc}\n    ĐÁP ÁN: {dap}\n    NGUỒN: \\textit{{(tách từ {tn})}} — đề gốc: {de}")
    return "\n".join(dong)


LUAT = r'''
## Bối cảnh việc sửa (Thầy duyệt 23/11/2026 — LUẬT BỚT GIÀN GIÁO DẦN)
Người duyệt chê: bài tự luận nào cũng tách a), b), c) dẫn từng bước, đến cuối phiếu vẫn còn gợi ý. Sửa:
- Bài đầu mỗi mạch giữ tối đa 2 câu dẫn, bài thứ hai tối đa 1, bài cuối mạch / bài đích / bài VD / mọi bài BTVN để ĐỀ NGUYÊN như đề thi (không ý a, b).
- Các câu dẫn bị bỏ được bù bằng CÂU NB ĐỨNG RIÊNG, mỗi câu ĐÚNG MỘT BƯỚC, đặt ở đầu chặng, số liệu tách từ đề thi khác (có ghi nguồn).
ĐỀ của các bài cũ Claude đã lắp sẵn ("ĐỀ MỚI") — chép NGUYÊN, không đổi một chữ.

## Việc 1 — lời giải bài cũ
- Bài còn câu dẫn: ý dẫn trả lời một dòng như lời giải cũ; ý cuối mở đầu "Theo câu a) và b), …" (đúng chữ cái MỚI) rồi làm nốt như lời giải cũ. Nếu ý cuối cần một đại lượng mà câu dẫn cũ đã bị bỏ (đổi phút ra giờ, thời gian lúc đi…), viết đại lượng đó thành một dòng trong ý cuối.
- Bài ĐỀ NGUYÊN (statement mở đầu "[TH]" hoặc "[VD]", không ý): lời giải KHÔNG có nhãn a), b). Trình bày trọn như bài thi theo 3 bước SGK: "Gọi $x$ (…) là … Điều kiện: …" → mỗi đại lượng biểu diễn theo $x$ một dòng (có đơn vị; đổi phút ra giờ một dòng nếu cần) → "Theo đề bài, ta có phương trình …" → "Quy đồng mẫu hai vế rồi khử mẫu, ta được …" → thu gọn $ax^2+bx+c=0$ → "$\Delta=…$, $\sqrt\Delta=…$" → hai nghiệm → đối chiếu điều kiện → "Vậy …". Dòng đầu KHÔNG thụt, các dòng sau mở đầu "[[br]]\hspace*{1.4em}". Giữ ĐÚNG ẩn, phương trình, $\Delta$, nghiệm, kết luận của lời giải cũ (đã kiểm bằng máy) — chỉ đổi cách trình bày.
- Bài 6.13 (vật phóng, không có ẩn $x$): "Vật rơi trở lại mặt đất khi $h=0$, ta có phương trình …" rồi giải như lời giải cũ.

## Việc 2 — câu NB mới (viết chữ đề + lời giải)
- MỖI câu ĐÚNG MỘT BƯỚC: đề cho sẵn đủ dữ kiện cần cho bước đó (tóm tắt ngắn từ đề gốc, giữ đúng số liệu), hỏi đúng một output. KHÔNG chép cả đề gốc, KHÔNG hỏi lập hay giải phương trình. Không văn nói, không xưng hô.
- Nguồn ghi cuối đề (trắc nghiệm, Đúng/Sai) hoặc cuối TỪNG ý (trả lời ngắn) đúng dạng \textit{(tách từ …)} như sơ đồ. Riêng câu "Đổi … ra giờ": KHÔNG ghi nguồn từng ý, ghi một lần cuối câu dẫn chung \textit{(số liệu tách từ các đề thi trong ngân hàng đề)}.
- Trắc nghiệm: statement = "[NB] <đề>" (thẻ ở đầu), "options" = đúng 4 phương án theo ĐÚNG thứ tự sơ đồ (không chữ A./B. trong chuỗi — template tự đánh nhãn), phương án là CÔNG THỨC chữ, không phải đáp số cần tính. "answer" = chữ cái ở dòng ĐÁP ÁN. solution 1 dòng giải thích rồi "Chọn <chữ cái>.".
- Đúng/Sai: statement đúng chuỗi "[NB] Khẳng định sau đúng hay sai? Vì sao?"; "dung_sai": [một khẳng định có tóm tắt dữ kiện]. solution: "Sai. <lí do một dòng>." "answer": "Sai".
- Trả lời ngắn: statement = câu dẫn chung + "[[br]]a) [NB] …[[br]]b) [NB] …" (mỗi ý một thẻ [NB]). solution: "a) …[[br]]b) …" mỗi ý một dòng biểu thức kèm đơn vị. "answer": "a) … · b) …".
- Dùng ĐÚNG đáp án trong sơ đồ (đã kiểm); tự kiểm lại, thấy lệch ghi vào "ghi_chu".

## Đầu ra
{"bai":[{"label","statement","solution","answer","options"(chỉ trắc nghiệm),"dung_sai"(chỉ Đúng/Sai)} … theo ĐÚNG thứ tự sơ đồ],"ghi_chu_gv":{…},"ghi_chu":"…"}
'''


def main():
    seed = json.loads((REPO / SEED).read_text())
    sb = bai_cu(seed)
    lop_cu = [f"Bài {n}." for n in range(2, 12)]
    btvn_cu = [f"Bài {n}." for n in range(12, 22)]
    moi_lop = [m for m in MOI if m[1] == "onclass"]
    moi_btvn = [m for m in MOI if m[1] == "btvn"]

    gv_lop = r'''
## Việc 3 — "ghi_chu_gv" (ghi chú giáo viên, ngắn, cách tổ chức dạy, không điểm số, không xưng hô): {"practice1","practice2","reflection"}
Cấu trúc mới: Luyện tập 1 = Bài 1 (ôn bước khử mẫu) + Bài 2–5 (câu hỏi nhanh: công thức thời gian theo năng suất, chia đều, điều kiện của ẩn, biểu diễn đại lượng) + Mạch 1 hình chữ nhật (Ví dụ 1, Bài 6) + Mạch 2 năng suất (Ví dụ 2, Bài 7, Ví dụ 3, Bài 8). Luyện tập 2 = Bài 9–14 (câu hỏi nhanh: công thức $t=\dfrac{s}{v}$, phần việc trong 1 giờ, điều kiện, đổi phút ra giờ, biểu diễn đại lượng) + Mạch 3 chuyển động (Ví dụ 4, Bài 15, Bài 16, Ví dụ 5, Bài 17, Bài 18) + Mạch 4 làm chung (Ví dụ 6, Bài 19, Bài 20) + Mạch 5 hai giai đoạn (Ví dụ 7, Bài 21 = đề đích). BTVN = Bài 22–38 (Bài 22–28 câu hỏi nhanh, Bài 29–38 đề thi để nguyên).
Câu dẫn chỉ còn ở Bài 6, 7, 15, 19 (2 câu) và Bài 16, 17 (1 câu). Bài 8, 18, 20, 21 để đề nguyên: học sinh tự trình bày trọn ba bước như đi thi, giáo viên không gợi ý thêm.
- practice1 (khoảng 45 phút): Bài 1–5 hỏi nhanh cả lớp; Ví dụ 1 làm chậm, đủ đoạn phân tích; mỗi mạch giáo viên làm ví dụ cùng lớp rồi học sinh làm bài ngay sau; Bài 8 học sinh tự trình bày; kẻ bảng đại lượng (dự định, thực tế) trên bảng cho bài năng suất.
- practice2 (khoảng 90 phút): Bài 9–14 hỏi nhanh; kẻ bảng quãng đường, vận tốc, thời gian cho bài chuyển động; Bài 18, Bài 20, Bài 21 học sinh tự làm như đi thi; Bài 21 (đề đích) làm cá nhân rồi gọi lên bảng.
- reflection: sơ đồ tư duy 5 phút cuối buổi; Bài tập về nhà Bài 22--38 in thành phiếu riêng; buổi sau chữa Bài 37, Bài 38 trước.
'''
    viec = [
        (VID_LOP, CHUNG2 + LUAT + gv_lop + "\n## Sơ đồ — CÂU NB MỚI trên lớp\n" + "\n".join(mo_ta_moi(m) for m in moi_lop)
         + "\n\n## Sơ đồ — BÀI CŨ trên lớp\n" + "\n".join(mo_ta_cu(sb, n) for n in lop_cu)
         + "\nThứ tự mảng \"bai\": Bài 2, 3, 4, 5, 6, 7, 8, 9, …, 21 (tăng dần theo nhãn MỚI)."),
        (VID_BTVN, CHUNG2 + LUAT + "\n\"ghi_chu_gv\" để {} (việc này không viết ghi chú giáo viên).\n"
         + "\n## Sơ đồ — CÂU NB MỚI ở BTVN\n" + "\n".join(mo_ta_moi(m) for m in moi_btvn)
         + "\n\n## Sơ đồ — BÀI CŨ ở BTVN\n" + "\n".join(mo_ta_cu(sb, n) for n in btvn_cu)
         + "\nThứ tự mảng \"bai\": Bài 22, 23, …, 38 (tăng dần theo nhãn MỚI)."),
    ]
    for vid, prompt, in viec:
        v = {"id": vid, "model": MODEL, "prompt": prompt, "files": [], "schema": SCHEMA,
             "timeout": "1800s", "meta": {"loai": "btgg-p4-ch6-9c", "seed": SEED}}
        out = REPO / "storage/gemini/hang-doi" / f"{vid}.json"
        out.write_text(json.dumps(v, ensure_ascii=False, indent=1))
        print("Đã ghi", out.relative_to(REPO), f"({len(prompt) // 1000}k ký tự)")


if __name__ == "__main__":
    main()
