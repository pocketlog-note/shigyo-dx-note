# shigyo-dx-note（士業DXノート）

## 目的
社労士・税理士・行政書士などの小さな事務所に向けて、IT・AIに関わる制度・調査・公的機関の資料を、公式の発表をもとに伝えるニュースサイト。キュレーションにしない（他サイトの記事の要約は載せない）。企画とモックアップは `play\niche-news-sites`（案5）。

## ゴール／期限
- 公開して、週1〜2本のペースで記事を足す。収益化（導入支援の相談受付など）はアクセスを見てから判断。

## 技術スタック
- Python 3.10（標準ライブラリのみ）。`build.py`: `content/*.md` ＋ `pages/*.md` ＋ `style.css` → `docs/`（git 管理外）。アイキャッチは `tools/make_eyecatch.py` で SVG を自動生成、X 投稿文は `x-drafts/`。
- 生成一式は `play\niche-news-sites\site`（入札ウォッチ）からコピーして、サイト名・色・キャラクター・出典表記を変えたもの。
- 公開: GitHub Actions（`.github/workflows/pages.yml`）で GitHub Pages。main に push すると公開される（毎朝6時JSTにも再ビルド）。
  - 公開URL: https://pocketlog-note.github.io/shigyo-dx-note/ （2026-11-25 公開）
  - リポジトリ: `pocketlog-note/shigyo-dx-note`（Public。匿名アカウント。作成とPagesの設定は別セッションがユーザーの指示で実施）

## よく使うコマンド（このフォルダで実行。`python -X utf8` を付けると表示が文字化けしない）
- 点検: `python check.py`（`--all` で下書きも）。本文3,000字未満・【要確認】残り・出典なしのファクトはエラー
- ビルド: `python build.py`／下書き込み: `$env:INCLUDE_DRAFTS=1; python build.py`
- プレビュー: `.claude/launch.json` の `shigyo-preview`（http://localhost:8126）

## 記事の書き方
- 先頭のメタ情報と本文のブロック（`:::facts`／`:::opinion 見出し`／`:::todo`／`:::method`）は `build.py` の冒頭を参照。
- **本文は3,000〜8,000字**（ユーザー指定 2026-11-24。SEO記事の目安）。
- 事実は公式の発表・資料（省庁、公的機関、e-Gov法令検索、事務局サイト）で確かめたものだけ。民間サイトのまとめは裏付けに使わない。確かめられなかったことは「確認できなかった」と書く。
- 意見は「ペン子の見解」欄だけ。ブロガー調（「正直、」「〜なんですよね」「個人的には」）でよい。最後に `:::todo` で「明日からできること」を1つ。
- 書いたら yomiyasu で推敲（推敲前を `_text/<slug>-src.md` に置き、`yomiyasu_check.py run` と `verify`）。

## 定期運用（2026-11-25 開始）
- 定期タスク `shigyo-dx-note-weekly`（毎週木曜11時ごろ。Claude アプリが起動中のとき。閉じていれば次回起動時）。Auto モードで保存。
- 1回に新しい記事を1本、公式資料で裏付けて書き、推敲・点検が通れば公開して push（ユーザー指示「週1本で定期化」）。締切の過ぎた記事の見直しも行う。
- 手順は `plan/operations.md`、ネタと見直しリストは `plan/topics.md`、履歴は `plan/log.md`。タスクの中身を変えるときはアプリの「Scheduled」から（`~\.claude\scheduled-tasks\` を直接編集しない）。

## ルール・注意点
- 個別の法的判断や特定製品のおすすめはしない。
- 個人のメールアドレス・本名を出さない。コミットの作者は `pocketlog-note` と noreply アドレス（ローカル設定）。
- アカウント作成、push 以外の外部への投稿（X など）はユーザーの指示があるときだけ。

## メモ・決定事項
- 2026-11-24 作成。初回3本: デジタル化・AI導入補助金2026（12/1締切）、個人情報保護委員会の生成AI注意喚起と士業法の守秘義務、IPA「AI利用者のためのセキュリティ豆知識」。
- 確認済みの出典メモ: 補助金は事務局サイト https://it-shien.smrj.go.jp/ （中小企業庁の告知ページは2026-11-24に403で読めず）。守秘義務は税理士法38条・54条、社労士法21条・27条の2、行政書士法12条・19条の3（e-Gov法令データで確認）。日税連「税理士事務所のためのAI・クラウド活用ガイドライン（Ver1.0）」は2026-09-30付だが本文は会員専用。全国社労士会連合会の生成AIガイドブックは公式の公開ページでは確認できず。
- 2026-12-12 文章生成は Gemini を標準にした（`tools/gemini_draft.py`、指示文 `plan/gemini-prompt.md`、環境変数 `GEMINI_API_KEY`／`GEMINI_MODEL`=gemini-4-neon）。事実の照合・推敲・点検・公開判断は Claude 側で続ける。評価は `plan/log.md`。
