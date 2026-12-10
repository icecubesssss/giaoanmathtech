#!/bin/bash
# OCR tiếng Việt cho SGK scan (không có lớp chữ) để tìm câu nguyên văn bằng grep.
# Dùng: scripts/ocr_sgk_vie.sh <file.pdf>...   → storage/preview/ocr-sgk/<tên>/p-NNN.txt
# Cần tessdata vie (tessdata_fast) ở storage/preview/khung-ch1-9c/tessdata.
ROOT=$(cd "$(dirname "$0")/.." && pwd)
export TESSDATA_PREFIX=$ROOT/storage/preview/khung-ch1-9c/tessdata
if [ "$1" = "--trang" ]; then           # nội bộ: --trang <pdf> <out> <số trang>
  p=$(printf "%03d" "$4"); [ -s "$3/p-$p.txt" ] && exit 0
  pdftoppm -r 150 -f "$4" -l "$4" -png "$2" "$3/img-$p" 2>/dev/null
  img=$(ls "$3"/img-$p*.png 2>/dev/null | head -1); [ -n "$img" ] || exit 0
  tesseract "$img" "$3/p-$p" -l vie >/dev/null 2>&1; rm -f "$3"/img-$p*.png; exit 0
fi
for f in "$@"; do
  ten=$(basename "$f" .pdf); out=$ROOT/storage/preview/ocr-sgk/$ten; mkdir -p "$out"
  n=$(pdfinfo "$f" 2>/dev/null | awk '/Pages/{print $2}')
  seq 1 "$n" | xargs -P 8 -n 1 "$0" --trang "$f" "$out"
  echo "xong $ten ($n trang, $(ls "$out"/*.txt | wc -l) txt)"
done
