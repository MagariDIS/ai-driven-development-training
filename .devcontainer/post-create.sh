#!/usr/bin/env bash
# Codespace を作ったあとに一度だけ走る。
# 失敗しても Codespace 自体は使えるようにしたいので、set -e は使わない。
set -uo pipefail

echo "▶ pytest を準備しています..."
pip install --quiet --upgrade pip 2>/dev/null
if pip install --quiet pytest; then
  echo "  pytest を入れました"
else
  echo "  pytest の導入に失敗しました。手で 'pip install pytest' を実行してください"
fi

echo
echo "▶ テストが通るか確認します..."
if pytest -q; then
  TEST_RESULT="緑（全部通りました。この状態から始めます）"
else
  TEST_RESULT="赤。環境の問題かもしれないので、講師に声をかけてください"
fi

cat <<MSG

────────────────────────────────────────────────
 AI駆動開発講習 の練習環境ができました
────────────────────────────────────────────────

 テストの結果: ${TEST_RESULT}

 よく使うコマンド
   pytest -v                      テストを実行する
   gh issue list                  Issue の一覧を見る
   gh pr create --fill            PR を作る
   claude --worktree tax          Claude Code を worktree で起動する

 Claude Code を使う場合
   初回だけ 'claude' を実行してブラウザで認証します。
   Pro / Max / Team / Enterprise いずれかのアカウントが必要です。

 Codex CLI を使う場合（任意）
   bash .devcontainer/install-codex.sh

 使い終わったら
   画面右下の Codespaces → Stop current codespace で止めてください。
   止めないと無料枠を消費し続けます。

 手順の全体は README.md にあります。
────────────────────────────────────────────────

MSG
