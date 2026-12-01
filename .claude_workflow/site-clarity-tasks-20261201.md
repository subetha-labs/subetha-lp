# 公式ページの整理 — タスク分解（2026-12-01）

状態: r2。Codex のレビュー: r1（`site-clarity-tasks-review-r1.txt`）は NOT LGTM（BLOCKER は Docs 側の 1 件）、r2（`-r2.txt`）は LGTM で、
この文書への追加の指摘はなし。オーナーの確認待ち。設計は `site-clarity-design-20261201.md`（r3、オーナー承認済み。確認点 P1〜P4、P9 は案どおり）。
ブランチ: `docs/site-clarity-20261201`（`mobile/` で始めない。worktree 1 つ、書き手 1 人）。
Docs 側のタスクは `subetha-labs/docs` の `.claude_workflow/site-clarity-docs-tasks-20261201.md`。

## 順番（2 つのリポジトリをまたぐ）

1. Docs のタスク D0〜D9（Docs の PR まで）。
2. 公式ページのタスク L0〜L5（公式ページの PR まで）。リンク先は Docs の PR の build（手元の `dist`）で確かめる。
3. オーナーが Docs の PR を merge し、本番に出す。
4. 本番の Docs で、公式ページのリンク先 11 個（URL とアンカー）を確かめる（L6）。
5. オーナーが公式ページの PR を merge する。

3 と 5 はオーナーの操作。4 が通るまで、5 を勧めない。公式ページの PR の本文の先頭にこの順番を書く。

## 進め方の決まり

- タスクは上から順に 1 つずつ。各タスクは、始める前の `git status --short --branch` と `git worktree list`、変更、
  確認（下のコマンド全部）、変更したファイルの読み返しと範囲の確認、書く手を止めてからの Codex（`gpt-6-astra`、
  読み取り専用）のタスク単位のレビューで LGTM、ステージした差分の確認、コミット、で終わる。
- 手元の確認と、リモートの CI は別。完了は、L5 で PR の CI の全ジョブが通ったことを見てから言う。
- 各コミットの時点で、CI と同じ検査が全部通ること:

  ```bash
  python3 -B scripts/check-private-source-links.py
  python3 -B scripts/check-private-source-links.py --fixtures
  python3 -B scripts/check-private-source-links.py --repo
  python3 -B scripts/check-claims.py --fixtures
  python3 -B scripts/check-claims.py
  python3 scripts/check-router.py
  python3 scripts/check-mobile-layout.py
  python3 -B scripts/check-mobile-scope.py
  ```

  と、`validate.yml` の最初の手順の inline の検査（手元で同じ Python を実行する）、最後の手順の資格情報の検査
  （`validate.yml` と同じ `grep`）。
- `router/` と `assets/brand/` は変えない。`assets/mobile.css` と `assets/mobile-nav.js` は、必要な行だけ。
- 本文は設計書の 3 節・4 節の文をそのまま使う。実装中に文を変える必要が出たら、設計書を先に直してレビューを受ける。
- ブラウザの確認は、アプリのブラウザで手元のページ（`python3 -m http.server` を `.claude/launch.json` から起動）を
  開いて行う。表示領域は道具で指定する（1280×800、1280×720、390×844）。Playwright は入っていないので、
  `check-mobile-layout.py --browser` は使わない（入れない）。そのぶん、同じ項目を L5 の一覧で確かめる。

## タスク

### L0. 変更前の記録

- いまの木で、上の検査が全部通ることを確かめる。
- いまのページを 1280×800 で開き、EN と JA のページの高さ、主ボタンの下端の位置（1280×720 と 390×844）を測って、
  設計書の 6a 節の表に書き足す。
- `#visibility` と `#visibility-ja` を直接開き、いまの動き（先頭へ戻る、言語が変わらない）を記録する。
- コミット: 設計書の 6a 節の更新だけ。

### L1. 分量の検査

- 追加: `scripts/check-budget.py`（設計 6 節。`--fixtures` つきで fixture を回す）、`tests/budget/`（fail は base64。
  節の上限を超える、ページ全体を超える、h1、説明文、ヘッダのリンク、FAQ の数、日付、JA の文字数。通る例は、
  ふつうのページを 1 つと、上限ちょうどのページを 1 つ）。
- `validate.yml` に `python3 -B scripts/check-budget.py --fixtures` を足す（実際のページに当てる行は L3 で足す。
  いまのページでは落ちるため）。
- 確認: fixture が通る。いまの `index.html` に手で当てると落ちること（語数 4,312 などが出ること）を記録する。
  数え方が要件 3 節のとおりで、いまのページの合計が 4,312 になること。

### L2. ページ契約の検査を関数に分ける（動きは変えない）

- `scripts/check-private-source-links.py` の `check_root` を、合成ページにも当てられる小さな関数に分ける。
  `--fixtures` で `tests/contract/` を回す仕組みを足す。この時点の fixture は、いまの契約のままのもの
  （h1 が違うと落ちる、説明文の限定が欠けると落ちる、など 4 つ程度）と、通る例。
- 確認: いまの `index.html` が変更なしで通る。検査の結果の行（`ROOT_CONTRACT_OK …`）が出る。
  分ける前と後で、いまのページと既存の fixture に対する結果が同じ。

### L3. ページの書き換えと、契約の変更（1 つのコミット）

検査が見出しを固定しているので、ページと検査は同じコミットで変える。

- `index.html`: EN と JA の木（設計 1〜5 節）。`<title>`、meta description、og の文言。`<style>` の整理
  （使わなくなった規則を消す、`.hero-public`、`.deeper`、`.vis` を足す）。script（題と、`#id` を直接開いたときの動き）。
  `claims-ok` の 6 つのコメントは文と一緒に残す。
- `assets/mobile.css`: 新しい部品（図の 2 段、表、カード）が狭い画面で 1 列になる行だけ。
- `scripts/check-private-source-links.py`: G1〜G14。`tests/contract/`: 設計 7 節の fixture（EN と JA）。
- `validate.yml`: `python3 -B scripts/check-budget.py`（実際のページ）を足す。
- 確認: 上の検査が全部通る。`check-budget.py` の出力（節ごとの語数と文字数）を記録し、設計書の 6 節の表に実測を
  書き足す（JA の上限の見直しはこの 1 回だけ）。`check-claims.py` が 6 つのコメントをすべて結び付けている。
  いまある必須の id 22 個と `start`、`start-ja` がある（合わせて 24 個）。
- このタスクの Codex レビューには、(1) 設計書の本文と `index.html` の表示テキストが一致すること、(2) 照合表で
  「残る」とした文が実際に残っていること、を確かめる項目を入れる。

### L4. 決まりの文書

- `DESIGN_NOTES.md`（Content rules の 3 点、Guards、「Revision of 2026-12-01」）、`README.md`（Page structure、
  検査の手順、CI の語、fixture の置き場所）。
- 確認: `--repo` の検査が通る。

### L5. 全体の確認、最終レビュー、PR

- 上の検査を全部。
- ブラウザ（EN と JA のそれぞれ）:
  - 1280×800: ページの高さが 5,600px 以下。1280×720 と 390×844: 主ボタンの下端が表示領域の中。
  - 幅 320、390、768、1280、1440: 横スクロールなし、はみ出す要素なし。
  - メニュー（開く、閉じる、Escape、リンクを押すと閉じて移動する）、言語の切替（メニューが閉じる、題が変わる）、
    FAQ を全部開いた状態、コピーのボタン、キーボードでの移動とフォーカスの見え方、押す所の大きさ（44px 以上）、
    reduced-motion、console のエラーなし。
  - `#id` を直接開く: 24 個の id（`top`、`problem`、`how-it-works`、`parts`、`purchase`、`visibility`、`start`、
    `providers`、`status`、`router-relation`、`faq`、`contact` と、それぞれの `-ja`）で、要素が表示され、言語が合う。
    言語の木の id（`en`、`ja`）は対象にしない。
  - `/router/`: 表示が変更前と同じ（変更前と変更後の画面を見比べる）。`/router/llms.txt` が開く。
- Docs へのリンク 11 個: Docs の PR の build の `dist` に、URL とアンカーがある。
- Codex の最終レビュー（ブランチ全体の差分）。LGTM のあと push、`gh pr create`。
- PR の本文: 先頭に公開の順番（Docs が先）。変更前と変更後の数（語数、高さ、ナビゲーション）、検査の変更
  （G1〜G14）、照合表へのリンク、確かめたことと確かめていないこと。
- 完了条件: PR ができ、CI が通っている（CI の結果は ccd_pr の道具で読む）。

### L6. 本番の Docs での確認（Docs の本番反映のあと）

- 本番の Docs で、リンク 11 個が 200 で、アンカーがあることを確かめ、PR にコメントで結果を書く
  （コメントはオーナーに確認してから）。
- 公式ページの PR の merge のあと（オーナーの操作）: 本番で `curl -sI` による確認（README の「配信後の確認」）。

## 範囲外（やらないこと）

- `/router/` の本文、配色・書体・ロゴ、`_redirects`、`robots.txt`、`sitemap.xml`、`security.txt`、`404.html`。
- merge、デプロイ。
