#!/usr/bin/env python3
"""Phân dạng chương V Hình học 9 (Đường tròn) theo PHƯƠNG PHÁP — 16/12/2026.

Danh mục 2 cấp bám SGK KNTT Bài 13–17, Chủ đề 7 sách HD thi vào 10 và đề CK1/GK2/CK2/Vào 10 Hà Nội.
DẠNG (C5-xx) ⊃ KỸ THUẬT (V-xx). Ý phải dùng góc nội tiếp / tứ giác nội tiếp (chương IX) ⇒ NGOAI,
vì lúc học chương V học sinh chưa có công cụ đó. Dùng lại máy của scripts/phan_dang_ch4_9c.py.

    python3 scripts/phan_dang_ch5_9c.py --viec            # sinh việc pd-ch5-9c-NN vào hàng đợi
    python3 scripts/gemini/tho.py --tien-to pd-ch5-9c- --song-song 6
    python3 scripts/phan_dang_ch5_9c.py [--ghi]           # gom + kiểm + in % đề; --ghi: chuong-05/phan-dang-y.json
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import phan_dang_ch4_9c as may  # noqa: E402
from phan_dang_ch1_9c import tach_y  # noqa: E402,F401

ROOT = may.ROOT
BG = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-05/ban-ghi"
OUT = ROOT / "inputs/refs/ngan-hang-sheet/lop-9/hinh-hoc/chuong-05/phan-dang-y.json"
SCHEMA = ROOT / "scripts/gemini/schema/phan-dang-y-ch5.json"
TIEN_TO = "pd-ch5-9c-"
CO_LO = 40

DANG = {
    "C5-01": ("Điểm và đường tròn, tâm – trục đối xứng, đường kính và dây", "NB"),
    "C5-02": ("Góc ở tâm, số đo cung", "NB"),
    "C5-03": ("Độ dài cung, diện tích hình quạt, hình vành khuyên (thay công thức)", "TH"),
    "C5-04": ("Chu vi, diện tích hình ghép (cộng, trừ các phần hình tròn)", "VD"),
    "C5-05": ("Vị trí tương đối của đường thẳng, của hai đường tròn", "NB"),
    "C5-06": ("Chứng minh bốn điểm cùng thuộc một đường tròn", "TH"),
    "C5-07": ("Chứng minh một đường thẳng là tiếp tuyến", "VD"),
    "C5-08": ("Chứng minh vuông góc, trung trực, song song, tổng đoạn từ tiếp tuyến và đường kính", "TH"),
    "C5-09": ("Chứng minh đẳng thức tích bằng tam giác đồng dạng", "VD"),
    "C5-10": ("Tính độ dài, số đo góc khi có tiếp tuyến", "TH"),
    "C5-11": ("Chứng minh góc bằng nhau, tia phân giác, trung điểm (không dùng góc nội tiếp)", "VD"),
    "C5-12": ("Hai đường tròn tiếp xúc, cắt nhau: tiếp tuyến chung, dây chung", "VD"),
    "C5-13": ("Ý phân loại: thẳng hàng, đồng quy, điểm cố định, cực trị", "VDC"),
}

# kỹ thuật: mã → (dạng, tên, mức gốc, cách làm, dấu hiệu)
KT = {
    "V-01": ("C5-01", "Vị trí của điểm với đường tròn; tâm, bán kính; tâm và trục đối xứng", "NB",
             "So sánh khoảng cách từ điểm đến tâm với R (bằng, nhỏ hơn, lớn hơn); tâm đối xứng là tâm, trục đối xứng là đường thẳng qua tâm",
             "Hỏi điểm nằm trên/trong/ngoài (O; R); điểm đối xứng qua tâm; hỏi tâm, bán kính đường tròn qua đỉnh hình chữ nhật, tam giác vuông"),
    "V-02": ("C5-01", "Đường kính và dây: so sánh, tính độ dài dây, khoảng cách từ tâm đến dây", "TH",
             "Kẻ từ tâm đường vuông góc với dây → tam giác hai bán kính cân nên chân đường vuông góc là trung điểm của dây → Pythagore; đường kính là dây lớn nhất",
             "Cho R và khoảng cách tính dây (hoặc ngược lại); chứng minh một dây nhỏ hơn đường kính"),
    "V-03": ("C5-02", "Nhận biết góc ở tâm, cung bị chắn; đổi góc ở tâm ↔ số đo cung nhỏ, cung lớn", "NB",
             "Số đo cung nhỏ bằng số đo góc ở tâm chắn nó; cung lớn bằng 360° trừ cung nhỏ; nửa đường tròn 180°",
             "Cho góc ở tâm hỏi số đo cung, hoặc ngược lại; kim đồng hồ"),
    "V-04": ("C5-02", "Tính góc ở tâm, số đo cung qua tam giác (cân, đều, vuông, tỉ số lượng giác) hoặc cộng cung", "TH",
             "Xét tam giác tạo bởi hai bán kính và dây (cân, đều, vuông) hoặc tam giác vuông có tiếp tuyến → tìm góc ở tâm → suy ra số đo cung",
             "Cho dây bằng R, R√2, R√3; cho OM = 2R; chia đường tròn thành các cung theo tỉ lệ"),
    "V-05": ("C5-03", "Thay thẳng công thức độ dài đường tròn, cung, diện tích hình tròn, quạt, vành khuyên", "NB",
             "Xác định R, n (hoặc R, r) đã cho sẵn → thay vào một công thức → tính, làm tròn",
             "Cho sẵn bán kính và số đo cung, hỏi một đại lượng; vòng đệm cho hai bán kính"),
    "V-06": ("C5-03", "Bài thực tế hoặc tính ngược: phải tìm R, n rồi mới dùng một công thức", "TH",
             "Đổi đường kính ra bán kính, đổi đơn vị, đọc hình tìm góc ở tâm; hoặc lập công thức rồi suy ra R, n; nhân thêm số vòng, giá tiền, thời gian",
             "Bánh xe lăn, con lắc, quạt giấy, bồn hoa, kim đồng hồ, pizza; biết độ dài cung tìm n hoặc R"),
    "V-07": ("C5-04", "Chu vi, diện tích hình ghép bằng cách cộng, trừ quạt, tam giác, hình vuông, nửa hình tròn", "VD",
             "Tách hình tô màu thành tổng hoặc hiệu của hình quạt, hình tròn, tam giác, tứ giác → tính từng phần → cộng, trừ",
             "Hình viên phân, hoa thị, cánh cửa vòm, phần tô đậm giới hạn bởi nhiều cung, cửa sổ, sân vận động"),
    "V-08": ("C5-05", "Xác định vị trí tương đối của đường thẳng và đường tròn (so sánh d với R)", "NB",
             "Tính hoặc đọc khoảng cách d từ tâm đến đường thẳng → so sánh với R → cắt nhau, tiếp xúc, không giao nhau, số điểm chung",
             "Cho d và R hỏi vị trí, số điểm chung; điều kiện của R để đường thẳng tiếp xúc"),
    "V-09": ("C5-05", "Xác định vị trí tương đối của hai đường tròn (so sánh OO′ với R + r, R − r)", "NB",
             "Tính OO′ → so sánh với R + r và |R − r| → kết luận vị trí, số điểm chung",
             "Cho R, r, OO′ hỏi vị trí tương đối; tìm R hoặc OO′ để hai đường tròn tiếp xúc"),
    "V-10": ("C5-06", "Bốn điểm: hai tam giác vuông chung cạnh huyền, chung đường cao hoặc hình chiếu", "TH",
             "Chỉ ra hai góc vuông từ đường cao, hình chiếu → trung điểm cạnh huyền chung cách đều bốn điểm → kết luận đường tròn và đường kính",
             "Tam giác có hai đường cao; kẻ vuông góc, hình chiếu; hình chữ nhật, hình vuông"),
    "V-11": ("C5-06", "Bốn điểm: góc vuông lấy từ tiếp tuyến (bán kính vuông góc tiếp tuyến)", "TH",
             "Tiếp tuyến vuông góc với bán kính tại tiếp điểm cho góc 90° → hai tam giác vuông chung cạnh huyền → bốn điểm thuộc đường tròn đường kính là cạnh huyền chung",
             "Điểm A ngoài đường tròn, hai tiếp tuyến AB, AC: chứng minh A, B, O, C cùng thuộc một đường tròn"),
    "V-12": ("C5-06", "Bốn điểm: phải chứng minh góc vuông trước (điểm nằm trên nửa đường tròn, trung điểm của dây)", "TH",
             "Chứng minh góc vuông (tam giác có trung tuyến bằng nửa cạnh đối diện; tam giác cân có trung tuyến là đường cao) → hai tam giác vuông chung cạnh huyền",
             "Đường kính AB, C trên đường tròn, kẻ thêm vuông góc; I là trung điểm của dây rồi chứng minh A, B, O, I cùng thuộc một đường tròn"),
    "V-13": ("C5-07", "Tiếp tuyến: hai tam giác bằng nhau (c.c.c hoặc c.g.c) để chuyển góc vuông", "VD",
             "Có sẵn một tiếp tuyến → chứng minh hai tam giác bằng nhau (nhờ trung trực, phân giác, hai bán kính) → góc tương ứng bằng 90° → vuông góc với bán kính tại điểm thuộc đường tròn",
             "MA là tiếp tuyến, dây AB vuông góc với OM, chứng minh MB là tiếp tuyến"),
    "V-14": ("C5-07", "Tiếp tuyến: cộng góc qua tam giác cân, trung tuyến tam giác vuông", "VD",
             "Trung tuyến ứng với cạnh huyền tạo tam giác cân → đổi góc, cộng góc phụ nhau thành 90° → vuông góc với bán kính",
             "I là trung điểm của đoạn nối hai điểm, chứng minh IC là tiếp tuyến; tiếp tuyến của đường tròn đường kính AH"),
    "V-15": ("C5-07", "Tiếp tuyến: Pythagore đảo, khoảng cách từ tâm bằng R, hoặc song song với đường vuông góc có sẵn", "TH",
             "Kiểm tra góc vuông bằng Pythagore đảo hoặc chứng minh d = R, hoặc dùng quan hệ song song – vuông góc → kết luận tiếp tuyến",
             "Tam giác cho đủ ba cạnh; đường tròn tâm A bán kính AH với BC; tia phân giác cách đều hai cạnh"),
    "V-16": ("C5-08", "Hai tiếp tuyến cắt nhau: đường trung trực, vuông góc với dây nối hai tiếp điểm, tia phân giác", "TH",
             "AB = AC (hai tiếp tuyến cắt nhau) và OB = OC (bán kính) → AO là đường trung trực của BC → AO ⊥ BC",
             "Chứng minh OA ⊥ BC, OA là đường trung trực của BC, H là trung điểm của BC"),
    "V-17": ("C5-08", "Song song: cùng vuông góc với một đường thẳng hoặc đường trung bình", "TH",
             "Điểm trên đường tròn đường kính cho góc vuông → hai đường thẳng cùng vuông góc với một đường thẳng; hoặc đường trung bình của tam giác",
             "Vẽ đường kính CD, chứng minh BD ∥ AO, OM ∥ BC"),
    "V-18": ("C5-08", "Chứng minh tam giác vuông, vuông góc khác (đường kính, hai tia phân giác kề bù, trực tâm)", "TH",
             "Trung tuyến bằng nửa cạnh; hai tia phân giác của hai góc kề bù; trực tâm của tam giác; hình chữ nhật",
             "Chứng minh góc COD bằng 90°, tam giác ABC vuông, AB ⊥ …"),
    "V-19": ("C5-08", "Tiếp tuyến thứ ba: cộng đoạn (CD = AC + BD), chu vi tam giác không đổi", "TH",
             "Hai tiếp tuyến cắt nhau cho các cặp đoạn bằng nhau → thay vào tổng",
             "Tiếp tuyến tại M cắt hai tiếp tuyến tại A, B ở C, D; chu vi tam giác AMN bằng 2AB"),
    "V-20": ("C5-09", "Đẳng thức tích: MỘT cặp tam giác đồng dạng (kể cả = R², 4R² sau khi thay bán kính)", "TH",
             "Đổi tích thành tỉ lệ thức để chọn hai tam giác → chứng minh đồng dạng góc – góc (góc vuông và góc nhọn chung) → suy ra đẳng thức tích, thay OB = R",
             "OH·OA = R²; BC² = …; AB² = AD·AC; MA² = MC·MB; AC·BD = R²"),
    "V-21": ("C5-09", "Đẳng thức tích: BẮC CẦU hai cặp tam giác đồng dạng (cùng bằng một tích hoặc bình phương thứ ba)", "VD",
             "Chứng minh mỗi tích bằng cùng một bình phương (AB²) hoặc tích thứ ba bằng hai cặp tam giác đồng dạng → suy ra hai tích bằng nhau",
             "AE·AD = AH·AO; IB·IK = IH·IE; KA·KB = KH·KD với hai tam giác khác nhau"),
    "V-22": ("C5-09", "Đẳng thức tích, tỉ số khó hơn: Thalès, phân giác, cộng hai tích, biến đổi thêm", "VD",
             "Kết hợp đồng dạng với Thalès hoặc tính chất phân giác, cộng hai đẳng thức tích, hoặc biến đổi tỉ số rồi thay đoạn bằng nhau",
             "BH·BD + CH·CE = BC²; OA·IH = OB·IA; AF·BH = BF·AH"),
    "V-23": ("C5-10", "Tính độ dài, góc: tam giác vuông có tiếp tuyến (Pythagore, tỉ số lượng giác)", "TH",
             "Bán kính vuông góc tiếp tuyến → tam giác vuông → Pythagore hoặc tỉ số lượng giác",
             "Cho R và OA tính AB; cho OA = 2R tính góc; tầm nhìn xa từ ngọn hải đăng; dây đai"),
    "V-24": ("C5-10", "Tính độ dài, góc, diện tích nhiều bước trong hình hai tiếp tuyến hoặc đường kính", "VD",
             "Tính lần lượt qua hai tam giác trở lên: tiếp tuyến → đường cao, dây nối tiếp điểm → diện tích, chu vi",
             "Tính BC, AH, diện tích tứ giác ABOC, chu vi tam giác"),
    "V-25": ("C5-11", "Chứng minh hai góc bằng nhau, tia phân giác, tam giác đồng dạng c.g.c", "VD",
             "Cùng phụ với một góc, tam giác cân, hoặc đồng dạng c.g.c suy từ một đẳng thức tích đã có → hai góc bằng nhau",
             "Chứng minh ∠OEH = ∠ODA; BI là tia phân giác của góc ABC; tam giác AEH đồng dạng tam giác AOD"),
    "V-26": ("C5-11", "Chứng minh trung điểm, hai đoạn bằng nhau, hình đặc biệt", "VD",
             "Thalès hai lần, đường trung bình, tam giác cân, hình bình hành, hình thoi để suy ra hai đoạn bằng nhau",
             "KN đi qua trung điểm của IH; chứng minh K là trung điểm HC; tứ giác là hình thoi, hình chữ nhật"),
    "V-27": ("C5-12", "Hai đường tròn cắt nhau, tiếp xúc: tính toán, chứng minh với dây chung, tiếp tuyến chung", "VD",
             "Dùng đường nối tâm là trung trực của dây chung, tiếp điểm nằm trên đường nối tâm, tiếp tuyến chung trong tại tiếp điểm tạo các đoạn bằng nhau",
             "Hai đường tròn tiếp xúc ngoài tại A, tiếp tuyến chung ngoài BC; chứng minh góc BAC vuông; tính BC"),
    "V-28": ("C5-13", "Thẳng hàng, đồng quy", "VDC",
             "Trực tâm, hai góc bằng nhau hoặc bù nhau, hai đường cùng song song, cùng vuông góc, Thalès đảo",
             "Chứng minh ba điểm thẳng hàng, ba đường đồng quy"),
    "V-29": ("C5-13", "Điểm cố định, quỹ tích, vị trí điểm để lớn nhất, nhỏ nhất", "VDC",
             "Đưa về đại lượng không đổi hoặc bất đẳng thức (đường kính là dây lớn nhất, đường vuông góc ngắn nhất, Cô-si)",
             "Chứng minh đường thẳng luôn đi qua điểm cố định; tìm vị trí để diện tích, chu vi lớn nhất, nhỏ nhất"),
}

PROMPT = r'''Bạn là giáo viên Toán 9 giàu kinh nghiệm, làm việc PHÂN DẠNG ngân hàng câu hỏi chương V Hình học 9 (KNTT tập 1: Bài 13 Mở đầu về đường tròn; Bài 14 Cung và dây; Bài 15 Độ dài cung, diện tích hình quạt, hình vành khuyên; Bài 16 Vị trí tương đối của đường thẳng và đường tròn; Bài 17 Vị trí tương đối của hai đường tròn). KHÔNG chạy lệnh, KHÔNG mở file: mọi dữ liệu nằm trong prompt.

## Luật phân dạng (bắt buộc)
- MỘT MÃ = MỘT PHƯƠNG PHÁP GIẢI (một chuỗi bước). Hai ý cùng mã khi học sinh giải bằng cùng các bước, chỉ khác số liệu, bối cảnh, hình thức. Khác biệt ghi vào "bien_the", KHÔNG tạo mã mới.
- Chỉ dùng mã trong Danh mục, hoặc "NGOAI".
- HỌC SINH ĐANG HỌC KÌ I: có Pythagore, tam giác bằng nhau, tam giác đồng dạng, Thalès, tứ giác đặc biệt, tỉ số lượng giác, tính chất tiếp tuyến, hai tiếp tuyến cắt nhau, góc ở tâm. CHƯA có góc nội tiếp, góc tạo bởi tiếp tuyến và dây, tứ giác nội tiếp, tổng hai góc đối 180°.
  Hãy tự nháp cách giải của ý. Nếu BẮT BUỘC phải dùng kiến thức chưa có ⇒ mã "NGOAI", bien_the ghi "cần góc nội tiếp". Nếu giải được chỉ bằng kiến thức kì I (kể cả góc vuông từ đường kính, chứng minh bằng trung tuyến bằng nửa cạnh) ⇒ gán mã V-xx.
- Chọn mã theo CHUỖI BƯỚC của lời giải, không theo từ khoá. Phân biệt kỹ:
  · "Chứng minh tứ giác … nội tiếp" hoặc "bốn điểm cùng thuộc đường tròn" mà làm được bằng hai tam giác vuông chung cạnh huyền ⇒ V-10 / V-11 / V-12 (góc vuông có sẵn từ đường cao, hình chiếu / từ tiếp tuyến / phải chứng minh trước). Có cả góc vuông từ tiếp tuyến lẫn góc phải chứng minh trước ⇒ V-12. Không có hai góc vuông ⇒ NGOAI.
  · Chứng minh tiếp tuyến: bằng hai tam giác bằng nhau ⇒ V-13; bằng cộng góc, tam giác cân ⇒ V-14; bằng Pythagore đảo, d = R, quan hệ song song ⇒ V-15.
  · Đẳng thức tích: đúng một cặp tam giác đồng dạng ⇒ V-20; cần hai cặp rồi bắc cầu ⇒ V-21; Thalès, phân giác, cộng hai tích ⇒ V-22.
  · Một ý có NHIỀU yêu cầu (vd "chứng minh OA ⊥ BC và OH·OA = R²"): lấy mã của yêu cầu KHÓ HƠN, ghi yêu cầu kia vào "bien_the" theo mẫu "kèm V-16".
  · Tính diện tích, độ dài cung: cho sẵn R, n thay thẳng ⇒ V-05; phải tìm R, n, đổi đơn vị, tính ngược, thực tế nhiều bước nhưng một hình ⇒ V-06; phải cộng, trừ nhiều hình ⇒ V-07.
  · Thẳng hàng, đồng quy ⇒ V-28; cố định, cực trị ⇒ V-29.
- Ý thuộc chương khác (đại số, hình trụ – nón – cầu, giải tam giác không có đường tròn) ⇒ "NGOAI", bien_the ghi "chương khác".

## Mức (cho học sinh học lực trung bình – yếu, lớp C)
- Mặc định lấy MỨC GỐC của mã. Chỉ đổi khi ý thật sự dễ hoặc khó hơn chuỗi bước chuẩn, và PHẢI ghi "ly_do_muc" (tối đa 15 chữ). Bằng mức gốc ⇒ ly_do_muc = "".
- Mức chỉ là NB, TH, VD, VDC. NB = một bước nhớ lại. TH = làm theo mẫu. VD = phải tự chọn cách, hai lớp suy luận trở lên. VDC = câu phân loại cuối đề.
- Ý c cuối bài hình thi phải kẻ thêm đường phụ hoặc dùng kết quả nhiều ý trước ⇒ VDC.

## Tách ý
- Dùng ĐÚNG các nhãn ý cho sẵn ở trường "y" của mỗi câu (cùng thứ tự, cùng chữ). Không thêm, không bớt, không đổi nhãn.
- "tom_tat": tối đa 15 chữ, nói ý đó hỏi gì (vd "Chứng minh OH·OA = R²").

## Danh mục (mã | dạng | mức gốc | tên | cách làm | dấu hiệu)
{DANH_MUC}

## Kiểm lại trước khi nộp
- Đủ MỌI câu (đúng "ma"), đủ mọi nhãn ý; mọi ý có mã thuộc danh mục hoặc "NGOAI".
- Phân vân giữa hai mã thì chọn một và ghi vào "ghi_chu" của câu.

## Đầu ra
JSON đúng schema: {"cau": [{"ma": …, "y": [{"nhan","tom_tat","ma_kt","muc","bien_the","ly_do_muc"}], "ghi_chu": ""}], "ghi_chu": ""}.
Trường "dang_cu", "muc_y_cu" là nhãn CŨ của người quét (chữ tự do) — chỉ tham khảo, KHÔNG chép.

## Dữ liệu ({SO} câu, JSON)
'''

for _ten in ("BG", "OUT", "SCHEMA", "TIEN_TO", "CO_LO", "DANG", "KT", "PROMPT"):
    setattr(may, _ten, globals()[_ten])
ky, ban_ghi = may.ky, may.ban_ghi

# Sửa tay sau khi soát: đề này giống hệt ck1-ngoc-thuy-III2 (V-21) nhưng Gemini gán hai mã khác nhau
SUA_TAY = {("ck1-dong-anh-2024-IV2", "b"): "V-21"}
_gom_goc = may.gom


def gom():
    ys, loi = _gom_goc()
    for y in ys:
        k = SUA_TAY.get((y["id"], y["y"]))
        if k:
            y["kt"], y["dang"] = k, KT[k][0]
    return ys, loi


may.gom = gom

if __name__ == "__main__":
    may.main()
