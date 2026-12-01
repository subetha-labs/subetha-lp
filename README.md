# SubEtha LP

SubEtha の静的ランディングページ（subethalabs.com）。SubEtha v2 を、依存なしの HTML として x402 Provider 向けに説明します:
顧客は無改造の公式 x402 クライアントで zUSDC（wrap した USDC）を払い、注文ごとに異なる受取アドレスを使う。payer・金額・token・時刻は公開のまま。
テストネット、設計パートナー向け。

## Files

- `index.html` — 現行 LP（EN/JA、レスポンシブ、FAQ、言語切替、コピー CTA）
- `router/index.html`, `router/llms.txt` — SubEtha Router のページ（別製品）
- `404.html` — 存在しないパスの応答。これがあると Cloudflare Pages は未知のパスに LP 本体を 200 で返さず、このページを 404 で返す。どの深さのパスでも返るので、参照はすべて root 絶対パス（`/assets/...`）か https。script・ページ内アンカー・`mailto:` なし、`noindex`
- `robots.txt` — 全許可と `Sitemap:` 行
- `sitemap.xml` — 実在するページだけ（`/` と `/router/`）。ページを足したらここと `SITEMAP_URLS` を一緒に直す
- `.well-known/security.txt` — RFC 9116。脆弱性報告の宛先（`Contact`）、`Expires`、`Preferred-Languages`、`Canonical`。**`Expires` は未来かつ 366 日以内（この repository の上限。RFC 9116 の推奨は 1 年未満）で、期限が切れると CI が落ちる。切れる前に日付を更新する**
- （V1 時代の LP 保存版 `index-v3-previous.html` は 2026-11-14 に削除。旧 URL は `_redirects` で引き続き `/` へ 302）
- `assets/` — ブランド、モバイル CSS/JS
- `_redirects` — Cloudflare Pages の配信境界: 旧 archive URL と、`scripts/` `tests/` `.github/` `.claude_workflow/` `README.md` `DESIGN_NOTES.md` を `/` へ 302。redirect は asset の有無より先に効くので、`404.html` を置いてもこの 302 は変わらない
- 配信物は `index.html`、`router/`、`assets/` と、上の 4 ファイル（`scripts/check-private-source-links.py` の `SITE_ROOT_FILES` に 1 つずつ列挙）だけ（`_redirects` は Pages が設定として読むファイルで、配信はされない）。それ以外の tracked file が配信される状態になるとガードが落ちる
- `scripts/` — オフラインの検証スクリプト（下記）
- `tests/claims/`, `tests/output/` — ガードの fixture。fail 系は `*.b64`（base64）で格納し、public repo に禁止表現や D3 形状の平文を置かない。読むときは `base64 -d`、直すときは平文を編集して再エンコードする（合成値のみ。実際のホスト名・パス・アドレス・価格は使わない）
- `DESIGN_NOTES.md`, `.claude_workflow/` — 設計・検証ノート

## Start locally

```bash
python3 -m http.server 4173
```

Open `http://127.0.0.1:4173/`.

## Page structure

ページは要点と入口だけを持ち、詳しい説明・手順・日付つきの記録は Docs に 1 か所だけ置きます（2026-12-01 の整理。`DESIGN_NOTES.md` の「Revision of 2026-12-01」）。

1. Hero — 固定の見出しと説明文、「支払いそのものは公開のまま」の行（`#visibility` へのリンクつき）、主ボタン、状態の帯（`#status`。Docs `/v2/status/` へのリンク）、対比の図（固定の `payTo` と、注文ごとのアドレス）
2. Problem (`#problem`) — 公開チェーンから読み取れる 2 つのこと、SubEtha v2 で何が変わるか（Provider 側は仮説と明記）
3. How it works (`#how-it-works`) — 標準 x402 `exact` の 3 ステップ（hosted testnet 構成と明記）、Docs への入口（`#parts`、`#purchase`）
4. Who sees what (`#visibility`) — 限界の全文。公開チェーン / 買い手 / Provider / 運用者（hosted と self-run は別行）/ 直接結び付かないもの / 公開 withdraw、相関、信頼境界
5. Next steps (`#start`) — Provider（`#providers`。hosted の配信リスクの 1 文を含む）・買い手・評価者の入口、Router の囲み（`#router-relation`。実証用の route 1 本、限定の 4 文、日付）
6. FAQ (`#faq`) — 匿名か、既存 x402 との両立、顧客側の要件、本番利用、「配信済み」の意味
7. Contact (`#contact`) — コピー CTA、X、テストネット登録の相談、開発者の名前（1 文。フッターと Router のページのフッターにも名前。2026-12-01 追加: 連絡のメールの署名と、ページの持ち主が同じ人だと確かめられるようにするため。JA もローマ字表記）

JA ブロックの id は `-ja` 付き。`#id` つきの URL を開くと、その id がある言語に切り替わり、その場所が表示されます（保存された言語は変えません）。

ページを直すときの決まり:

- 見出しと説明文は固定です（`scripts/check-private-source-links.py` の `HEADLINE`、`LEDE_QUALIFIERS`）。変えるときは検査と `tests/contract/mutations.json` を一緒に直します。
- 注文の支払いと提供者の資金の結び付きについて述べる節は、同じ節の中に「支払いは公開のまま」の一言と `#visibility` へのリンクを持ちます。限界の全文は Who sees what だけに置きます。
- 節ごとの分量に上限があります（`scripts/check-budget.py`）。超えたら、細部を Docs の該当ページへ移します。日付つきの記録は書きません（残す日付は、構成の見出しの 2026-11-09 と Router の囲みの 2026-11-21 の 2 つだけ）。SubEtha のパッケージの配布・版・provenance についての記述と、npm という語も書きません（Docs にあります）。文書化された統合の要件（公式 `@x402/express` 2.28.0、Node 22.12 以上）は FAQ に残します。
- ページの木の中に `hidden` 属性、インラインの `display` の指定、`template` や `noscript` などの表示されない要素を置きません（検査が読む文字と、見えている文字を同じにするため）。スタイルシートのクラスで隠した場合は検査では分からないので、しないでください。

## Verification

CI（`.github/workflows/validate.yml`）と同じ手順:

```bash
python3 -B scripts/check-private-source-links.py            # 配信インベントリ、_redirects、v2 ページ契約、公開ファイル契約（404/robots/sitemap/security.txt）、D3 形状、D4 リンク
python3 -B scripts/check-private-source-links.py --fixtures # 配信境界と公開ファイル契約の自己テスト、ページ契約の fixture（tests/contract/）、出力ガードの fixture
python3 -B scripts/check-private-source-links.py --repo     # public repo 全体に D3/D4
python3 -B scripts/check-claims.py --fixtures               # claims ガードの fixture
python3 -B scripts/check-claims.py                          # 配信インベントリの主張レベル検査
python3 scripts/check-router.py
python3 scripts/check-mobile-layout.py
python3 -B scripts/check-mobile-scope.py
python3 -B scripts/check-budget.py --fixtures               # 分量の検査の fixture（tests/budget/。作り直しは python3 -B tests/budget/generate.py）
python3 -B scripts/check-budget.py                          # index.html の節ごとの分量、見出し、ヘッダのリンク、FAQ の数、日付
python3 -B scripts/check-private-source-links.py --list     # URL・コマンド・金額・NAME=・トークン様値の棚卸し（目視レビュー用）
```

モバイル作業の境界ゲート（`python3 -B scripts/check-router.py --scope mobile --base <base>`）は、head ブランチ名が `mobile/` で始まる PR にだけ CI が適用します（2026-11-14 以降）。それ以外のブランチでモバイル系ファイル（`assets/mobile.css`、`assets/mobile-nav.js`、`scripts/check-mobile-layout.py`、`scripts/check-mobile-scope.py`）を変更した場合は通常の変更として扱い、CI は差分の stat を記録するだけです。モバイル契約（`check-mobile-layout.py`）とスコープ fixture（`check-mobile-scope.py`）は全 PR と `main` への push で実行されます。

HTML マーカー（CI）: `exact`, `EIP-3009`, `mined receipt`, `zUSDC`, `testnet`, `public`, `independently quantified`, `correlation`。
構造（`index.html`）: doctype、`lang="en"`、`data-lang` EN/JA、`aria-pressed`、`prefers-reduced-motion`、`mailto:` なし、コピー CTA。
`mailto:` 禁止はページ（`index.html` と `404.html`）の話で、メールクライアントを起動するリンクを置かないという意味です。`.well-known/security.txt` の `Contact:` は RFC 9116 が URI を要求するので `mailto:` で書きます（リンクではなく機械可読の宛先）。

公開ファイル契約（`PUBLIC_FILES_OK`）: `robots.txt` は全許可と `Sitemap:` 行だけ、`sitemap.xml` は `/` と `/router/` だけ、`security.txt` は 4 フィールドだけで `Expires` が未来かつ 366 日以内、`404.html` は上記の形。4 ファイルは必須で、欠けても、untracked でも、redirect に隠れても落ちます。

配信後の確認（オフラインのガードは配信の挙動を見ません）: preview か本番で `curl -sI` し、4 ファイルの `content-type`、未知のパスが 404、`_redirects` の 302 が残ること、`/router/` と `/router/llms.txt` が 200 のままであることを確かめます。

ページ契約の fixture（`tests/contract/mutations.json`）は、実際の `index.html` を 1 か所だけ書き換えた場合に検査が落ちることを確かめます（メモリの中だけで、ファイルには書きません）。項目の `find` はページにちょうど 1 回あることが必要で、ページの文を変えたら fixture も直します。

claims ガードの例外は 1 文・1 出現ごとに `<!-- claims-ok rule=<rule> text="<文全体>" reason=denial|limitation|plan|technical -->` で付けます。
行・段落・ページ単位の免除はありません。

ブラウザで EN/JA 切替、FAQ、コピー CTA、390px / 1280px、console error、reduced-motion を確認してください。あわせて、主ボタンが最初の画面に入ること（1280×720、390×844、EN と JA）、ページの高さ（1280×800 で 5,600px 以下）、`#id` つきの URL が正しい言語でその場所を開くことを確かめます。

## Publication gates

- 文言の根拠は内部の主張マトリクスに固定（主張 ID で参照。マトリクス自体は repo に置かない）
- 非公開のホスト名・パス・テンプレート・アドレス・価格・資格情報・private repo リンクを公開物に載せない
- hosted testnet（Coordinator と facilitator）と self-run の standalone facilitator の構成を 1 文・1 行・1 図に混ぜない
- 画像ファイルを足さない（対比の図は HTML で組む）。Router との関係は「その route では」と日付つきの記録として書き、限界を必ず添える
- Docs の構成を変える PR が本番に出る前に、その URL を指すこのページの変更を公開しない
- merge は公開（Cloudflare Pages）。オーナー承認が必要
