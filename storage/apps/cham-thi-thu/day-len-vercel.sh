#!/bin/sh
# Đưa biến từ .env.local lên Vercel (bản chính thức) rồi deploy. Chạy: sh day-len-vercel.sh
set -e
cd "$(dirname "$0")"
V="npx -y vercel@latest"
# Token Vercel (vercel.com/account/tokens) trong .env.local: khỏi phải đăng nhập lại mỗi lần
T=$(grep "^VERCEL_TOKEN=" .env.local | head -1 | cut -d= -f2- | tr -d '[:space:]')
[ -n "$T" ] && V="$V --token $T"
# Token giới hạn theo nhóm thì phải chỉ rõ nhóm (lấy từ .vercel/project.json)
ORG=$(sed -n 's/.*"orgId": *"\([^"]*\)".*/\1/p' .vercel/project.json 2>/dev/null)
[ -n "$ORG" ] && V="$V --scope $ORG"
[ -f .vercel/project.json ] || $V link --yes --project cham-thi-thu-vao-10
lay() { grep "^$1=" .env.local | head -1 | cut -d= -f2- | sed -e "s/^[[:space:]]*//" -e "s/[[:space:]]*$//"; }
# Bắt buộc
for k in SESSION_SECRET; do
  [ -n "$(lay $k)" ] || { echo "Thiếu $k trong .env.local"; exit 1; }
done
[ -n "$(lay SHEETS_WEBAPP_URL)" ] || echo "Chú ý: chưa có SHEETS_WEBAPP_URL — chấm được nhưng nút Lưu sẽ báo chưa nối Google Sheets." 
[ -n "$(lay MO_CUA)$(lay TVTS_CODES)" ] || { echo "Thiếu TVTS_CODES (hoặc đặt MO_CUA=1 để bỏ mã)"; exit 1; }
[ -n "$(lay ANTHROPIC_API_KEY)$(lay GEMINI_API_KEY)$(lay OPENROUTER_API_KEY_1)$(lay OPENROUTER_API_KEY_2)" ] || { echo "Chưa có khoá AI nào trong .env.local"; exit 1; }
# Đẩy biến có giá trị; biến trống thì xoá khỏi Vercel (khỏi sót khoá cũ)
for k in ANTHROPIC_API_KEY CLAUDE_MODEL GEMINI_API_KEY GEMINI_API_KEY_2 GEMINI_API_KEY_3 GEMINI_API_KEY_4 GEMINI_MODEL MO_CUA OPENROUTER_API_KEY_1 OPENROUTER_API_KEY_2 OPENROUTER_MODEL TVTS_CODES SESSION_SECRET SHEETS_WEBAPP_URL SHEETS_SECRET; do
  v=$(lay $k)
  if [ -n "$v" ]; then
    printf %s "$v" | $V env add "$k" --environment production --force --confirm-name "$k" >/dev/null 2>&1 || { echo "Lỗi khi đặt $k trên Vercel"; exit 1; }
    echo "Đã đặt $k"
  else
    $V env rm "$k" --environment production --yes >/dev/null 2>&1 || true
  fi
done
$V deploy --prod --yes
