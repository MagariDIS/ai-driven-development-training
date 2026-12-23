# AI駆動開発講習 練習リポジトリ

社内講習「GitHubとAIエージェント（Claude Code／Codex）による並列開発の基礎」の持ち帰り課題で使うリポジトリです。
見積金額の計算と単位換算を行う小さな Python プログラムと、そのテストが入っています。

## 持ち帰り課題（講習後1週間以内）

完了条件：**Issue 2件、worktree 2つ、CI が通った PR 2本のマージ**

1. このリポジトリを自分用に複製する（GitHub の「Use this template」→ private で作成）
2. `docs/practice-issues/01-tax.md` と `02-units-bug.md` の内容で Issue を2件立てる
3. Issue ごとに worktree を作り、それぞれで AI のセッションを起動して作業させる（手順は下）
4. それぞれ PR を出す。本文に `closes #番号` を書く
5. CI（テスト）が3つとも緑になり、AI のレビューを読んでから Squash and merge する
6. 1本目をマージしたら、もう一方の worktree で `git fetch origin` と `git rebase origin/main` を行ってから2本目をマージする（rebase したブランチは `git push --force-with-lease` で push し直す。自分だけが触っているブランチに限る）

余裕があれば、`03-discount.md` と `04-rounding.md` を並列で進め、コンフリクトが起きる様子と解消の手順を確かめてください（この2件は同じ関数を触るので、本来は並列にしない作業です）。

## 準備

作業環境は2つから選べます。**会社PCにインストール制限がある場合は A を選んでください。**

### A. Codespaces（ブラウザだけ・インストール不要）

複製したリポジトリで、緑色の **Code** ボタン → **Codespaces** タブ → **Create codespace on main**。

ブラウザ上に VS Code が開き、Python・pytest・`gh`・Claude Code が入った状態で始められます。初回の作成は3〜5分ほどかかります（2回目以降は数十秒）。

- 開いたら、ターミナルで `pytest -v` が動くことを確認してください
- Claude Code は初回だけ `claude` を実行してブラウザで認証します
- Codex を使う場合は `bash .devcontainer/install-codex.sh` を実行します
- **使い終わったら必ず停止してください**（右下の Codespaces → Stop current codespace）。個人アカウントの無料枠は月120コア時間（2コアのマシンで60時間）で、停止しないと消費し続けます

### B. 手元のPC

- Git と GitHub CLI（`gh`）をインストールし、`gh auth login` でログインする
- Claude Code か Codex CLI のどちらかを使えるようにする
- 手元でテストを流すなら Python 3.11 以上と pytest（流さなくても、PR を出せば GitHub 側でテストが走ります）

```
gh repo clone <自分のアカウント>/<複製したリポジトリ名>
cd <複製したリポジトリ名>
```

## worktree を作って AI を起動する

### Claude Code の場合

```
# ターミナル1
claude --worktree tax
# ターミナル2
claude --worktree units-bug
```

- `.claude/worktrees/<名前>/` に、`worktree-<名前>` ブランチで作業フォルダが作られます
- `.env` は `.worktreeinclude` に書いてあるので、自動でコピーされます
- セッションを終える前に、必ず push してください（変更を残すか聞かれたときに削除を選ぶと、コミットごと消えます）

### Codex の場合

```
# ターミナル1
git worktree add -b feat/tax .worktrees/tax origin/main
cd .worktrees/tax
codex

# ターミナル2
git worktree add -b fix/units-bug .worktrees/units-bug origin/main
cd .worktrees/units-bug
codex
```

- `.env` を使う場合は、作った worktree に自分でコピーしてください
- 作業が終わってマージしたら `git worktree remove .worktrees/tax` で片付けます
- Codex アプリや、新しい版の Codex CLI には worktree を自動で作る機能があります。使える場合はそちらでも構いません

### AI への頼み方の例

```
Issue #1 を読んで実装して。触ってよいファイルは Issue に書いた範囲だけ。
テストを足して pytest が通ることを確かめたら、意味のある単位でコミットして push し、
closes #1 を本文に書いて PR を作って。
```

AI への共通の指示は `CLAUDE.md`（Claude Code 用）と `AGENTS.md`（Codex 用）に書いてあります。

## GitHub Actions のワークフロー

| ファイル | いつ動くか | 何をするか |
|---|---|---|
| `ci.yml` | PR の作成・更新（Draft と文書だけの変更を除く）、手動実行 | Python 3.11／3.12／3.13 の3つのランナーで同時に pytest を実行 |
| `claude-review.yml` | PR の作成・更新（Draft を除く） | Claude が変更をレビューして PR にコメント |
| `claude.yml` | Issue・PR のコメントに `@claude` と書いたとき | Claude が応答・実装 |
| `codex-review.yml` | PR の作成・更新（Draft を除く） | Codex が変更をレビューして PR にコメント |

テストはすべて GitHub 側の仮想マシン（ランナー）で動くので、手元の PC の性能に関係なく実行できます。

### AI のレビューを有効にする

リポジトリの Settings → Secrets and variables → Actions で、使う方のシークレットを登録します。登録していないワークフローは、何もせずに終わります。

| 使う AI | 登録するシークレット |
|---|---|
| Claude Code | `ANTHROPIC_API_KEY`（または `claude setup-token` で作る `CLAUDE_CODE_OAUTH_TOKEN`）。あわせて Claude GitHub App（https://github.com/apps/claude）をリポジトリに入れる。Claude Code で `/install-github-app` を実行すると案内される |
| Codex | `OPENAI_API_KEY`。Codex クラウドのコードレビューを使う場合は、Codex の設定でこのリポジトリのレビューを有効にし、PR に `@codex review` とコメントする |

API キーはシークレットにだけ登録し、ファイルに書いてコミットしないでください。

### 費用について

- Actions の実行時間（private リポジトリはプランの無料枠を超えると課金）と、AI の API 利用料の両方がかかります
- 各ワークフローにタイムアウト（`timeout-minutes`）と同時実行の制御（`concurrency`）、AI の実行回数の上限（`--max-turns`）を入れてあります
- Draft PR では CI と AI のレビューは動きません。作業途中は Draft で出すと節約できます

## よくある失敗と戻し方

| 失敗 | 戻し方 |
|---|---|
| main で直接作業してしまった | `git stash` → `git switch -c <新しいブランチ>` → `git stash pop` |
| 違うブランチにコミットした（push 前） | `git reset --soft HEAD~1` で取り消し、正しいブランチで commit し直す |
| push した後に戻したい | `git revert <コミットのハッシュ>`（履歴を書き換えずに打ち消す） |
| rebase した後に push できない | 自分だけのブランチなら `git push --force-with-lease`（共有ブランチでは使わない） |
| worktree のフォルダを手で消してしまった | `git worktree prune` で管理情報を整理する |
