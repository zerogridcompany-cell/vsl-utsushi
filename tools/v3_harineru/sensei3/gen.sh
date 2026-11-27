#!/bin/bash
# gen.sh <出す先.png> <指示文>
OUT="$1"; BODY="$2"; D="$HOME/work/harineru_vsl_sleep/sensei3"
LOG="$D/log/$(basename "$OUT" .png).log"
MSG="画像を1枚だけ作る仕事。画像生成の道具（image_gen）で次の指示の絵を1枚作り、できた PNG を必ず ${OUT} に保存する（cp で写す。ほかのファイルは作らない・消さない）。縦横は portrait（縦長）。保存したら、保存先のパスだけを返事にする。

--- 指示 ---
${BODY}"
rm -f "$OUT"
cd "$D" && codex exec --skip-git-repo-check --sandbox workspace-write -c 'sandbox_workspace_write.writable_roots=["'"$D"'"]' "$MSG" > "$LOG" 2>&1 < /dev/null
if [ -s "$OUT" ]; then echo "OK $OUT"; else echo "NG $OUT"; fi
