# このリポジトリでの作業ルール（Codex 用）

並列開発講習の練習用リポジトリ。見積金額の計算（`src/estimate/quote.py`）、単位換算（`src/estimate/units.py`）と、そのテスト（`tests/`）がある。

## テスト
- テストは `pytest` で実行する（`uv run --with pytest pytest` でも可）
- 変更したら、コミットする前に必ずテストを流して全部通ることを確かめる
- 機能を足したり不具合を直したりしたら、それを確かめるテストも足す

## 作業の範囲
- 作業は1つの Issue に対応する。Issue の「触ってよいファイル範囲」の外のファイルは変更しない
- 範囲外の変更が必要だと分かったら、変更せずにその旨を報告する
- main ブランチに直接コミット・push しない。作業は今いるブランチ（worktree）で行う

## コミットと PR
- コミットメッセージは Conventional Commits（`feat:` `fix:` `test:` `docs:` `refactor:` `chore:`）で、日本語で書く
- PR の本文には、対応する Issue を `closes #番号` で書く
- 1つの PR は 300 行以内を目安にする

## 書き方
- コメント・docstring は日本語で書く
- 金額は円の整数で扱い、端数処理は関数の docstring に書いたとおりにする

（Claude Code 用の `CLAUDE.md` と同じ内容。片方を変えたら、もう片方も同じように直す）
