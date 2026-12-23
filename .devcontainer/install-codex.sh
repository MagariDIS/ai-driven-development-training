#!/usr/bin/env bash
# Codex CLI を入れる（任意）。Claude Code は devcontainer.json の feature で
# 最初から入っているので、こちらは Codex を使う人だけ実行する。
set -uo pipefail

if command -v codex >/dev/null 2>&1; then
  echo "codex はすでに入っています: $(codex --version 2>/dev/null || echo '版の取得に失敗')"
  exit 0
fi

echo "▶ Codex CLI を入れています..."
if npm install -g @openai/codex; then
  echo
  echo "入りました。'codex' で起動します。"
  echo "初回は認証が要ります（OpenAI のアカウント、または OPENAI_API_KEY）。"
else
  echo
  echo "導入に失敗しました。npm が使えるか 'node --version' で確認してください。" >&2
  exit 1
fi
