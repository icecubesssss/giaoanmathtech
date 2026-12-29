#!/bin/sh
# Đưa biến từ .env.local lên Vercel (bản chính thức) rồi deploy. Chạy: sh day-len-vercel.sh
set -e
cd "$(dirname "$0")"
V="npx -y vercel@latest"
[ -f .vercel/project.json ] || $V link --yes --project cham-thi-thu-vao-10
for k in GEMINI_API_KEY GEMINI_MODEL TVTS_CODES SESSION_SECRET SHEETS_WEBAPP_URL SHEETS_SECRET; do
  v=$(grep "^$k=" .env.local | head -1 | cut -d= -f2-)
  [ -n "$v" ] || { echo "Thiếu $k trong .env.local"; exit 1; }
  printf %s "$v" | $V env add "$k" production --force >/dev/null
  echo "Đã đặt $k"
done
$V deploy --prod --yes
