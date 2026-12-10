#!/bin/sh
# Ghi ngân hàng ch.I 9C + tab Ý lên file Sheets "Phân dạng lớp 9" bằng CLI gsheets (không qua AI) — 10/12/2026.
# Lô dựng sẵn ở storage/preview/ghi-sheets-ch1/ (1 ghi tab chính, 2 thay mã + sắp xếp, 3 ghi tab Ý),
# rồi đọc ngược tab chính về storage/preview/ghi-sheets-ch1/doc-nguoc.json để bank-doi-chieu.
# Cần đăng nhập một lần: gsheets auth login
set -eu
export ANTIGRAVITY_APP_DATA_DIR="${ANTIGRAVITY_APP_DATA_DIR:-$HOME/.gemini/antigravity-cli}"
G="$ANTIGRAVITY_APP_DATA_DIR/bin/gsheets"
ID=1OuzuBOhfWQu5RQJ7BxRRpP98bs6aOin2xvN0udz8yqg
D="$(cd "$(dirname "$0")/.." && pwd)/storage/preview/ghi-sheets-ch1"

echo "1/4 ghi 18 khối tab chính…";  "$G" mutate batch "$ID" -f "$D/1-ghi-tab-chinh.json" > "$D/kq-1.txt"
echo "2/4 thay mã viết tắt + sắp xếp…"; "$G" mutate raw-batch "$ID" -f "$D/2-thay-ma-sap-xep.json" > "$D/kq-2.txt"
echo "3/4 ghi tab Ý (899 ý)…";     "$G" mutate batch "$ID" -f "$D/3-ghi-tab-y.json" > "$D/kq-3.txt"
echo "4/4 đọc ngược tab chính…";   "$G" readonly read "$ID" "'Phân dạng Ch.I lớp 9C'!A1:M672" --json > "$D/doc-nguoc.json"
echo "Xong. Kết quả ở $D"
