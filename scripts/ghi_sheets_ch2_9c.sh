#!/bin/sh
# Ghi ngân hàng ch.II 9C (quét lại 11/12/2026 bằng Gemini) lên tab ẩn "Phân dạng Ch.II lớp 9C" bằng CLI gsheets.
# Lô dựng sẵn ở storage/preview/ghi-sheets-ch2/; tab cũ sao lưu ở storage/thung-rac/2026-12-11-chuong-02-9c/.
set -eu
export ANTIGRAVITY_APP_DATA_DIR="${ANTIGRAVITY_APP_DATA_DIR:-$HOME/.gemini/antigravity-cli}"
G="$ANTIGRAVITY_APP_DATA_DIR/bin/gsheets"
ID=1OuzuBOhfWQu5RQJ7BxRRpP98bs6aOin2xvN0udz8yqg
D="$(cd "$(dirname "$0")/.." && pwd)/storage/preview/ghi-sheets-ch2"
echo "0/3 thêm dòng + gỡ bộ lọc…";        "$G" mutate raw-batch "$ID" -f "$D/0-them-dong-go-loc.json" > "$D/kq-0.txt"
echo "1/3 xoá dữ liệu cũ + ghi khối…";    "$G" mutate batch "$ID" -f "$D/1-ghi-tab-chinh.json" > "$D/kq-1.txt"
echo "2/3 thay mã + sắp xếp + đặt lọc…";  "$G" mutate raw-batch "$ID" -f "$D/2-thay-ma-sap-xep.json" > "$D/kq-2.txt"
echo "3/3 đọc ngược…";                    "$G" readonly read "$ID" "'Phân dạng Ch.II lớp 9C'!A1:M1300" --json > "$D/doc-nguoc.json"
echo "Xong. Kết quả ở $D"
