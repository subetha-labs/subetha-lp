# 公式ページの整理 — 設計（2026-12-01）

状態: r3 と、実行で決めた変更（6a 節のあと、7 節）。実行後のブランチ全体の Codex の最終レビューは 2 回目で LGTM
（`site-clarity-final-review.txt`）。設計の Codex のレビュー: r1（`site-clarity-design-review-r1.txt`）は NOT LGTM（BLOCKER 4 件）、r2（`-r2.txt`）は LGTM。
r3 は r2 の数の誤り 1 件を直した版で、r3 そのものの再レビューは受けていない。オーナーが 2026-12-01 に承認（確認点 P1〜P9 はすべて案どおり）。要件定義は `site-clarity-requirements-20261201.md`（r3、オーナー承認済み）。
対象: `index.html`（EN と JA）、検査のスクリプト、`README.md`、`DESIGN_NOTES.md`。`router/` は変えない。
Docs 側の設計は `subetha-labs/docs` の `.claude_workflow/site-clarity-docs-design-20261201.md`。

## 1. 新しい構成

| # | 節 | id（EN。JA は `-ja`） | 役割 |
|---|---|---|---|
| — | 上の帯（今のまま） | — | `#status` へのリンクを持つ |
| 0 | ヒーロー | `top`（main）、`status`（状態の帯） | 何が変わるか、主ボタン、対比の図 |
| 1 | 問題 | `problem` | いま何が読み取れるか、SubEtha v2 で何が変わるか |
| 2 | 仕組み | `how-it-works`、`parts`、`purchase` | 3 ステップ、詳しい説明への入口 |
| 3 | 誰に何が見えるか | `visibility` | 限界の全文（表） |
| 4 | 次の一歩 | `start`、`providers`、`router-relation` | Provider・買い手・評価者の入口、Router との関係 |
| 5 | FAQ | `faq` | 5 問 |
| 6 | 連絡 | `contact` | 今のまま |

- いまの必須の id（`top`、`problem`、`how-it-works`、`parts`、`purchase`、`visibility`、`providers`、`status`、
  `router-relation`、`faq`、`contact` と `-ja`）はすべて残る。置き場所が変わるのは 5 つ:

  | id | いま | これから |
  |---|---|---|
  | `parts` | 部品の図の行 | 仕組みの節の「部品」へのリンクの行 |
  | `purchase` | 購入 1 件の図の行 | 仕組みの節の「購入 1 件」へのリンクの行 |
  | `providers` | For Providers の節 | 次の一歩の Provider のカード |
  | `status` | Status の節 | ヒーローの状態の帯（`p.hero-note`） |
  | `router-relation` | Router との関係の節 | 次の一歩の中の Router の囲み |

  新しい id は `start`（と `start-ja`）だけ。
- 上の帯（`.topbar`、EN と JA の木の外）は変えない。リンク先の `#status` が状態の帯になる。
  `assets/mobile-nav.js` の `updateScopeLink`（JA のとき `#status-ja` に書き換える）もそのまま働く。
- `#id` つきの URL を直接開いたとき: いまの script は、読み込み時に保存された言語を当て、必ずページの先頭へ
  スクロールする（`setLang` の中の `window.scrollTo({top:0})`）。そのため、いまは `#id` つきの URL を開いても
  その場所は表示されず、`-ja` の id でも言語は切り替わらない。要件 L10 のために script を 1 か所直す:
  読み込み時に hash があれば、(1) `-ja` で終わる id なら JA、EN の木にある id なら EN にする（保存された言語より
  優先。保存はしない）、(2) 先頭へ戻さず、その要素を表示する。hash がなければ今のまま。言語のボタンを押したときの
  動き（先頭へ戻る）は変えない。script の変更はこれと、題（`titleEn`、`titleJa`）だけ。
- 節の番号（eyebrow）は 01 問題、02 仕組み、03 誰に何が見えるか、04 次の一歩、05 FAQ、06 連絡。

### ナビゲーション

広い画面も、狭い画面のメニューも、同じ 5 つ: How it works（`#how-it-works`）、Who sees what（`#visibility`）、
Get started（`#start`）、Docs ↗、Contact →（`#contact`）。
JA: 仕組み、誰に何が見えるか、次の一歩、Docs ↗、相談する →。

なくなるリンク: Problem、For Providers、Status、FAQ、Router →。行き先はページ内に残る（FAQ はフッタからも
行けるようにする。Router は次の一歩の囲みとフッタ）。フッタのリンク: Back to top、FAQ、Router、Docs。

## 2. 対比の図（ヒーローの右）

いまの `.ledger`（公開台帳の読み方）を、同じ見た目の部品で 2 段に置き換える。画像も SVG も script も足さない。
文字は HTML なので、語数に数える。アドレスの 16 進表記、金額、ホスト名は出さない（検査の D3）。

```text id=figure-en
PUBLIC CHAIN · X402 WITH ONE FIXED PAYTO
payer A → your payTo
payer B → your payTo
payer A → your payTo
With a fixed payTo, one address collects every payment.

PUBLIC CHAIN · SUBETHA V2
payer A → order address 1
payer B → order address 2
payer A → order address 3
A different address each order. By the zERC20 v2 SDK design, they are not directly linked on chain to your shielded funds.
```

```text id=figure-ja
PUBLIC CHAIN · 固定の payTo の x402
payer A → あなたの payTo
payer B → あなたの payTo
payer A → あなたの payTo
payTo が固定だと、すべての支払いが 1 つのアドレスに集まる。

PUBLIC CHAIN · SUBETHA V2
payer A → 注文アドレス 1
payer B → 注文アドレス 2
payer A → 注文アドレス 3
注文ごとに違うアドレス。zERC20 v2 SDK の設計により、あなたの shielded funds とはチェーン上で直接結び付かない。
```

狭い画面では図は主ボタンの下に回る（今の `.hero-grid` と同じ並び）。

要件からの変更（オーナーの確認点、8 節の P1）:

- 要件 L4 は図を「仕組み」の節に置くと書いている。設計ではヒーローに置く。理由: 最初の画面で違いが見えること。
  図は 1 枚のまま。
- 要件 L9 は図を inline SVG と書いている。設計では HTML（いまの `.ledger` の部品）で作る。理由: 狭い画面で
  折り返せること、文字が検査と語数の対象になること。画像ファイルも SVG も足さない点は同じ。
- 要件 L4 は節を 6 つと書いている（「FAQ と連絡」が 1 つ）。設計では、いまと同じく FAQ と連絡を別の
  `<section>` にする（id とモバイルの検査を保つため）。`<section>` は 7 つ。

## 3. 本文（EN）

`→` はページ内、`↗` は Docs へのリンク。`[…]` はリンクかボタン。

```text id=hero-en
SubEtha v2 · for x402 Providers

# Same x402. A new receiving address for every order.

(lede) Customers keep the unmodified official x402 client and pay in zUSDC (wrapped USDC). Each order pays its own receiving address. With zERC20's zero-knowledge proof system, that breaks the direct on-chain link between order payments and your shielded funds.

(public) The payments themselves stay public: payer, amount, token and time. [Who sees what →]

[Ask about testnet registration →] [How it works]

(status) Testnet only, working with design partners. [Status and records in the Docs ↗]
```

```text id=problem-en
01 / The problem

## A payment log is a service log.

When every API call is an ordinary on-chain transfer, two things can be read off the public chain.

Buyer side
### Which services a customer keeps paying for.
Repeated transfers from one wallet show which Providers were paid, when, how much and in what order.

Provider side
### A fixed address is a public revenue chart.
A stream of payments into one payTo lets anyone chart inflows, usage trends and dependence on key customers.

With SubEtha v2
### Harder to read. Not impossible.
SubEtha v2 makes it harder to tell, from public payments, which service a customer uses. It does not make it impossible. Our hypothesis for Providers, not a measured result: customers who care about this may prefer or keep using you, and your revenue stream and customer mix are less exposed on the public chain. Each payment stays public; see [Who sees what →].
```

```text id=how-en
02 / How it works

## Same x402 flow. A different receiving address every order.

The wire is standard x402 v2 exact. What changes is where each payment lands and when your response is released.

Configuration: hosted testnet (since 2026-11-09)

01 · 402
### A per-order payTo
Your Provider answers 402 with scheme exact, zUSDC, the amount and a payTo that is a fresh per-order address, issued for this order by the SubEtha Coordinator.

02 · SIGN
### The official client signs
The buyer signs one standard EIP-3009 authorization with the unmodified official x402 client and retries the request. No SubEtha client is needed to pay.

03 · RELEASE
### Released on the mined receipt
A facilitator broadcasts the authorization: a public zUSDC transfer from the payer to the per-order address. The Coordinator re-validates the mined receipt, and your held response is released with status 200.

Delivery, chain finality and the merchant side are separate, and a 202 is not delivery.

(#parts) [The five parts, and which two are SubEtha's ↗]
(#purchase) [One purchase in nine steps ↗]
[Delivery, recovery and settlement for Providers ↗]
```

```text id=visibility-en
03 / Who sees what

## The payment is public. The target is narrower.

What SubEtha v2 aims at is the direct public link between a per-order payTo and the merchant's shielded funds. Everything else in the table stays visible to someone.

Public chain | Everyone sees the payment | Payer address, amount, token, the per-order address and the time of the settle transaction.
The buyer | Its own purchases | Which API it bought and with which wallet, for its own purchases.
The Provider | Its own orders | Its own orders, including the authorization identity of the payer.
Operator · hosted | Coordinator operator, hosted testnet | Per order: the payer address, amount, transaction, digest and Provider. It holds only each Provider's POS key, which derives addresses, writes that Provider's lane and tells which addresses are the Provider's. It sends no transaction and cannot spend; it holds no seed and no view key.
Operator · self-run | Standalone facilitator operator, self-run | Holds the merchant and broadcaster keys, funds the broadcaster, and sees the merchant wallet's whole activity.
Not direct | Not directly linked on the public chain | Which merchant's shielded funds a per-order address feeds. This is a property of the zERC20 v2 SDK design; it has not been independently quantified, and correlation remains possible.
Withdrawals | Public withdrawals are public | Withdraw outputs from the merchant's shielded funds are visible to everyone.
Correlation remains | Amounts are not hidden here, and links can still be guessed. | Timing, amounts, the merchant's other activity and the size of the anonymity set can suggest a link; the evidence does not quantify identification accuracy. zERC20's private-send amount privacy does not carry over to the burn-sale path used here.
Trust boundary · hosted testnet | You trust the payTo at 402 time and audit afterwards. | Your Provider trusts the payTo the SubEtha Coordinator hands out and checks it later with its own view key. The operator could still withhold orders, attribute an order to another Provider, or hand out an address that is not yours; the audit finds this after the fact.
```

```text id=start-en
04 / Next steps

## Pick where to go next.

(#providers) Providers
### Adopt it alongside the x402 you already run.
The documented integration is Express on Node: the official @x402/express middleware with the SubEtha extension around your existing handler. Registration on the hosted testnet is by application, reviewed by the operator, and the source repository is not public: access is provided to design partners on request. On the hosted testnet, delivery follows the mined receipt and there is no finality gate, so delivering the body does not guarantee merchant credit or spendability. Keep paid handlers idempotent or read-only.
[Read the Provider guide ↗] [Registration, step by step ↗] [Ask for testnet registration →]

Buyers
### Pay with the client you already have.
A SubEtha v2 Provider is paid with the unmodified official x402 client. You need an EOA, a little Base Sepolia ETH and test zUSDC, obtained by wrapping test USDC.
[What buyers do ↗]

Evaluators
### Read the records and their limits.
The Docs list the dated runs behind this page, what they did not verify, and what the hosted testnet does not promise.
[Status and verification ↗] [How it works, in full ↗]

(#router-relation) SubEtha and the Router
### Two separate products. One demonstration route uses both.
One capped demonstration route, as the deployment records describe it. Testnet only.
The SubEtha Router is a separate product with its own page. Router deployment records document one capped SubEtha v2 demonstration route on the hosted testnet, enabled on 2026-11-21. On that route the Router is a registered Provider at the SubEtha Coordinator, and its inbound leg is a SubEtha v2 payment. It is one capped demonstration route on a testnet, not a general integration. Nothing on this page establishes privacy properties for purchases made through the Router, and no further integration or roadmap promise is made.
[The Router page →] [SubEtha and the Router in the Docs ↗]
```

```text id=faq-en
05 / FAQ

## The short answers.

Is it anonymous?
No. The payer address, the amount, the token, the per-order address and the time of the settle transaction are public on chain, and amounts are not hidden on this burn-sale path. What is not directly linked on the public chain is which merchant's shielded funds a per-order address feeds. Each payment stays public; the limits are listed under [Who sees what →].

Does it work with the x402 I already run?
The documented integration is the official @x402/express middleware 2.28.0 with the SubEtha extension around an existing Express handler, on Node 22.12 or later. Your customers keep the unmodified official client. The records do not establish other server frameworks.

What do my customers need?
An EOA (smart-contract wallets cannot pay), a little Base Sepolia ETH, test zUSDC, and the unmodified official client. They should keep the orderId from the 402 and never sign again for the same order. More in [What buyers do ↗].

Can I use it in production?
No. The current offering is testnet work with design partners. Production-use permission is not established by the evidence presented here. Licence terms are in the [Provider guide ↗].

What does “delivered” mean?
Your response is released only after the SubEtha Coordinator re-validates the mined receipt. Chain finality is later and separate, and delivery does not establish merchant-side private mint or spendability. A 202 is not delivery; only status 200 is sold, one order per 402.
```

```text id=contact-en
06 / Contact

## Talk to us. Ask for testnet registration.

Tell us about your x402 setup and your customers. Testnet registration requests go to the same address. No demo, delivery date or SLA is promised.

[contact@subethalabs.com · copy] [Docs ↗] [X / @subethalabs ↗]
```

`<title>`、meta description、og の文言、script の `titleEn` / `titleJa` は新しい見出しに合わせる。
meta description（EN）: 「SubEtha v2 for x402 Providers: customers keep the unmodified official x402 client and pay
zUSDC, and each order pays its own receiving address. Payer, amount, token and time stay public. Testnet, with
design partners.」

## 4. 本文（JA）

```text id=hero-ja
SubEtha v2 · x402 Provider 向け

# x402 はそのまま。受取アドレスは注文ごとに新しく。

(lede) 顧客は、無改造の公式 x402 クライアントのまま、zUSDC（wrap した USDC）で払います。注文ごとに、別の受取アドレスへ払います。zERC20 のゼロ知識証明の仕組みと組み合わせて、注文の支払いと、あなたのシールドされた資金との、直接のオンチェーン上の結び付きを断ちます。

(public) 支払いそのものは公開のままです（payer、金額、token、時刻）。[誰に何が見えるか →]

[テストネット登録を相談する →] [仕組みを見る]

(status) テストネット限定で、設計パートナーと進めています。[状態と記録（Docs、英語）↗]
```

```text id=problem-ja
01 / 課題

## 支払いログは、利用ログになる。

API 呼び出しのたびに通常のオンチェーン送金が起きると、公開チェーンから 2 つのことが読み取れます。

買い手側
### 顧客がどのサービスに払い続けているか。
1 つのウォレットからの繰り返しの送金は、どの Provider に、いつ、いくら、どの順で払ったかを示します。

Provider 側
### 固定アドレスは、公開の売上グラフになる。
1 つの payTo への入金の列からは、誰でも入金・利用トレンド・大口顧客への依存を描けます。

SubEtha v2 では
### 読み取りにくくなる。不可能にはならない。
SubEtha v2 は、公開決済からどのサービスを使ったかを辿りにくくします。不可能にするものではありません。Provider についての仮説であり、測定結果ではありません: これを気にする顧客はあなたを選び続けるかもしれず、売上の流れと顧客構成が公開チェーン上で晒されにくくなります。支払いそのものは公開のままです。[誰に何が見えるか →]
```

```text id=how-ja
02 / 仕組み

## 同じ x402 フロー。注文ごとに違う受取アドレス。

ワイヤは標準の x402 v2 exact です。変わるのは、各支払いの着地点と、応答が解放されるタイミングです。

構成: hosted testnet（2026-11-09 以降）

01 · 402
### 注文ごとの payTo
あなたの Provider は 402 で、scheme exact、zUSDC、金額、そして payTo を返します。payTo は、SubEtha Coordinator がこの注文のために出した、新しい注文ごとのアドレスです。

02 · SIGN
### 公式クライアントが署名
買い手は、無改造の公式 x402 クライアントで標準の EIP-3009 の authorization に 1 件署名し、再リクエストします。支払いに SubEtha のクライアントは要りません。

03 · RELEASE
### mined receipt で解放
facilitator が authorization を放送します。payer から注文ごとのアドレスへの、公開の zUSDC 送金です。Coordinator が mined receipt を再検証し、保持していた応答が status 200 で解放されます。

配信、チェーンの finality、merchant 側は別のものです。202 は配信ではありません。

(#parts-ja) [部品は 5 つ。SubEtha のものは 2 つ（Docs、英語）↗]
(#purchase-ja) [購入 1 件の 9 手順（Docs、英語）↗]
[Provider 向け: 配信、復旧、settle（Docs、英語）↗]
```

```text id=visibility-ja
03 / 誰に何が見えるか

## 支払いは公開。狙いはもっと狭い。

SubEtha v2 が狙うのは、注文ごとの payTo と merchant の shielded funds の間の、公開チェーン上の直接のリンクです。表のそれ以外は、誰かには見えています。

公開チェーン | 支払いは全員に見える | payer のアドレス、金額、token、注文ごとのアドレス、settle トランザクションの時刻。
買い手 | 自分の購入 | 自分の購入について、どの API をどのウォレットで買ったか。
Provider | 自分の注文 | 自分の注文。payer の authorization の identity を含みます。
運用者 · hosted | Coordinator 運用者、hosted testnet | 注文ごとに、payer のアドレス、金額、トランザクション、digest、Provider。保持するのは各 Provider の POS key だけで、それでアドレスを導出し、その Provider のレーンに書き、どのアドレスがその Provider のものかを知ります。トランザクションを送らず、使うこともできません。seed も view key も持ちません。
運用者 · self-run | standalone facilitator 運用者、self-run | merchant と broadcaster の鍵を持ち、broadcaster に資金を入れ、merchant ウォレットの活動全体を見ます。
直接ではない | 公開チェーン上で直接結び付かないもの | 注文ごとのアドレスがどの merchant の shielded funds に流れるか。zERC20 v2 SDK の設計上の性質です。この性質は独立に定量評価されておらず、相関による推測は可能です。
Withdraw | 公開 withdraw は公開 | merchant の shielded funds からの withdraw 出力は全員に見えます。
相関は残る | ここでは金額は公開のままで、リンクは推測され得ます。 | タイミング、金額、merchant の他の活動、匿名性セットの大きさは関連を示唆し得ます。根拠は識別精度を定量化していません。burn-sale パスでは、zERC20 の private-send パスにある金額の秘匿性は引き継がれません。
信頼境界 · hosted testnet | 402 時点の payTo を信頼し、あとで監査する。 | あなたの Provider は SubEtha Coordinator が渡す payTo を信頼し、あとから自分の view key で確認します。運用者は注文を握りつぶす、別の Provider の注文として扱う、あなたのものではないアドレスを渡す、ということがなおできます。監査はそれを事後に見つけます。
```

```text id=start-ja
04 / 次の一歩

## 行き先を選ぶ。

(#providers-ja) Provider
### いま動かしている x402 と並べて導入する。
文書化された統合は Node 上の Express です。既存の handler を、公式の @x402/express middleware と SubEtha 拡張で包みます。hosted testnet への登録は申し込み制で、運用者が審査します。ソースの repository は公開していません。アクセスは、設計パートナーへ依頼ベースで提供します。hosted testnet では、配信は mined receipt に従い、finality のゲートはありません。そのため、本文を配信しても merchant への入金や spendability は保証されません。有料 handler は冪等か読み取り専用にしてください。
[Provider ガイドを読む（英語）↗] [登録の手順（英語）↗] [テストネット登録を相談する →]

買い手
### いまのクライアントのまま払う。
SubEtha v2 の Provider には、無改造の公式 x402 クライアントで払います。必要なのは、EOA、少量の Base Sepolia ETH、テスト用 USDC を wrap して得るテスト用 zUSDC です。
[買い手がすること（英語）↗]

評価者
### 記録と、その限界を読む。
Docs に、このページの根拠となる日付つきの実行、そこで確かめていないこと、hosted testnet が約束しないことを載せています。
[状態と検証（英語）↗] [仕組みの全体（英語）↗]

(#router-relation-ja) SubEtha と Router
### 別々の 2 つの製品。実証用の route 1 本が両方を使う。
配備記録にある、上限つきの実証用 route 1 本です。testnet のみ。
SubEtha Router は専用ページを持つ別の製品です。Router の配備記録には、hosted testnet 上の、上限つきの SubEtha v2 実証用 route が 1 本あります。2026-11-21 に有効化されたものです。この route では、Router は SubEtha Coordinator に登録した Provider で、Router の受け取り側が SubEtha v2 の支払いです。testnet 上の、上限つきの実証用 route 1 本です。一般的な統合ではありません。Router 経由の購入の秘匿性について、このページは何も示しません。これ以上の統合や予定の約束はしません。
[Router のページ →] [SubEtha and the Router（Docs、英語）↗]
```

```text id=faq-ja
05 / FAQ

## 短い回答。

匿名ですか？
いいえ。payer のアドレス、金額、token、注文ごとのアドレス、settle トランザクションの時刻はチェーン上で公開で、この burn-sale パスでは金額は隠れません。公開チェーン上で直接結び付かないのは、注文ごとのアドレスがどの merchant の shielded funds に流れるかです。支払いそのものは公開のままです。限界は [誰に何が見えるか →] にまとめています。

いま動かしている x402 と両立しますか？
文書化された統合は、既存の Express handler を公式 @x402/express middleware 2.28.0 と SubEtha 拡張で包むもので、Node 22.12 以上で動きます。顧客は無改造の公式クライアントのままです。他のサーバーフレームワークは記録上確立していません。

顧客側で何が必要ですか？
EOA（スマートコントラクトウォレットは支払えません）、少量の Base Sepolia ETH、テスト用 zUSDC、無改造の公式クライアントです。402 の orderId を控え、同じ注文へ再署名してはいけません。詳しくは [買い手がすること（英語）↗]。

本番で使えますか？
いいえ。現在の提供は、設計パートナーとのテストネット段階です。本番利用の許可は、ここで提示した根拠からは確認できません。ライセンスの条件は [Provider ガイド（英語）↗] にあります。

「配信済み」とは何を意味しますか？
応答は、SubEtha Coordinator が mined receipt を再検証した後にだけ解放されます。チェーンの finality は後で別のものであり、配信は merchant 側の private mint や spendability を立証しません。202 は配信ではなく、売られるのは status 200 だけで、402 ごとに 1 注文です。
```

```text id=contact-ja
06 / Contact

## 相談する。テストネット登録を依頼する。

あなたの x402 の構成と顧客について教えてください。テストネット登録の相談も同じ宛先です。デモ、納期、SLA は約束しません。

[contact@subethalabs.com · コピー] [Docs ↗] [X / @subethalabs ↗]
```

### 主張の根拠（新しく書いた文だけ）

ほかの文は、いまのページの文をそのまま使うか、短くしたもの。新しく書いた文は次のとおり。

| 文 | 根拠 |
|---|---|
| 見出し「Same x402. A new receiving address for every order.」 | 内部の主張シート S2・S3。いまのページ 02 の見出しと同じ内容 |
| 説明文の 3 文目「With zERC20's zero-knowledge proof system, that breaks the direct on-chain link between order payments and your shielded funds.」 | 主張シート S8 の言い方（オーナーが 2026-11-30 に選んだ文言）。同じかたまりに「公開のまま」の一言とリンクがある（要件 L3） |
| 図の下の文 | いまのヒーローの `.ledger` の 2 行目と同じ内容 |
| 「issued for this order by the SubEtha Coordinator」 | いまのページの部品の説明（「It issues the per-order receiving address」）と購入の手順 2 |
| 「Not directly linked」の行の「it has not been independently quantified, and correlation remains possible」 | いまのヒーローの説明文の末尾を、この行に移したもの |
| 買い手のカード、評価者のカード | いまの FAQ「What do my customers need?」と Status の節の見出しの要約 |

## 5. 見た目

配色、書体、余白の体系は今のまま。変える点だけ。

- ヒーロー: 左に見出し・説明文・「公開のまま」の行・ボタン・状態の帯、右に対比の図。見出しが 9 語になるので、
  ヒーローの高さは表示領域に収まる（基準: 1280×720 と 390×844 で主ボタンが全部見える）。
- 「公開のまま」の行は `p.hero-public`（新しいクラス）。説明文より小さく、状態の帯より上。
- 仕組み: いまの `.flow` を 3 枚にする。その下に 1 行の注意と、リンクの行（`.deeper`、新しいクラス）。
- 誰に何が見えるか: いまの `.timeline` の 9 行を、3 列の詰めた表（`.vis`、新しいクラス。狭い画面では 1 列）にする。
  高さを今の約 1,560px から 900px 前後に下げる。
- 次の一歩: 3 枚のカード（`.use-grid` を使う）と、その下に Router の囲み。
- 使わなくなる CSS（`.dg*`、`.codebox` など）は `<style>` から消す。`assets/mobile.css` は必要な行だけ直す。
- 高さの見込み（1280×800）: ヒーロー 800、問題 750、仕組み 800、誰に何が見えるか 900、次の一歩 900、FAQ 600、
  連絡 450、フッタ 100。合計 5,300 前後（上限 5,600）。実行で実測し、超えたら余白と表の詰め方で合わせる。

## 6. 分量

`scripts/check-budget.py` を新しく足し、CI で動かす。表示されているかどうかは解釈しない（`hidden` 属性や CSS で隠した要素の文字も数える。数えすぎる方向にしか外れない）。
数え方は要件 3 節のとおり（EN の木の表示テキスト。
script・style・SVG・コメント・meta・`<title>` を除く。文の途中のタグは空白を足さずに外す）。JA は文字数
（空白を除く）。

「この設計の本文」は 3 節・4 節の文を数えた値（見出しとリンクの文字を含む概算。実装後に検査で数え直す）。

| 節 | この設計の本文（EN、語） | EN の上限（語） | この設計の本文（JA、字） | JA の上限（字） | 備考 |
|---|---:|---:|---:|---:|---|
| ヘッダとフッタ | 約 40 | 60 | — | 150 | |
| ヒーロー（図を含む） | 158 | 170 | 505 | 600 | |
| 問題 | 155 | 170 | 415 | 500 | |
| 仕組み | 179 | 200 | 615 | 750 | |
| 誰に何が見えるか | 331 | 350 | 1,089 | 1,300 | 例外。限界の全文を 1 か所に置くため（要件 L3 (b)） |
| 次の一歩 | 309 | 340 | 1,006 | 1,200 | 例外。3 つの入口と、L6・L7 が求める限定を持つため |
| FAQ | 245 | 250 | 約 770 | 900 | |
| 連絡 | 44 | 60 | 138 | 200 | |
| ページ全体 | 約 1,460 | 1,500 | 約 4,540 | 5,400 | |

JA の上限は「この設計の本文の 1.15 倍を 50 字単位に切り上げ」。実装後の実測で 1 回だけ見直し、その値を設計書に書く。

ほかの上限: h1 は 14 語（この設計は 9）、`p.hero-lede` は 40 語（この設計は 38）、ヘッダのリンク（ロゴを除く。
広い画面の分とメニューの分をそれぞれ）は 5 つ、FAQ の `details` は言語ごとに 5 つ、日付（`20\d\d-\d\d-\d\d`）は
言語ごとに `2026-11-09` と `2026-11-21` だけ。

fixture: 上限を超える合成ページで落ちること、上限ちょうどで通ることを `tests/budget/` に置く。

## 6a. 受け入れの確認項目と、いまの値

設計の段階で確かめられたのは語数だけ。画面の高さ、ボタンの見え方、`#id` の動きは、実装してからしか
確かめられない。下の表の「確かめ方」が実行の完了条件になる。

| 項目（要件 7 節） | いまの値 | 目標 | 確かめ方 |
|---|---|---|---|
| EN の語数 | 4,250（`check-budget.py` の数え方。要件定義の 4,312 は文字の節ごとに数えた値で、文の途中のタグで語が分かれる分だけ多い。以後の比較は 4,250 を使う） | 1,500 以下 | `check-budget.py`（CI） |
| JA の文字数 | 14,818（`check-budget.py` の数え方。図の中の文字は含まない） | 5,400 以下 | `check-budget.py`（CI） |
| ページの高さ | 1280×800 で EN 15,755px（19.7 画面）、JA 15,613px（19.5 画面）。390×844 で EN 24,092px、JA 23,587px（タスク L0、2026-12-01、手元のページをアプリのブラウザで表示領域を指定して測った） | 1280×800 で 7 画面（5,600px）以下 | 実装後に同じ方法で測る。EN と JA |
| 主ボタンが最初の画面に入る | ボタンの下端（タスク L0）: 1280×720 で EN 978px、JA 888px。390×844 で EN 971px、JA 856px。4 つとも入らない | 1280×720 と 390×844 で、EN と JA とも、ボタンの下端が表示領域の中 | 同じ方法でボタンの `getBoundingClientRect().bottom` を測る。見出しが短いことからは推定しない |
| h1、説明文、ナビゲーション、FAQ の数、日付 | 20 語、61 語、7 と 9、7 問、23 個 | 14 語、40 語、5 と 5、5 問、2 種類 | `check-budget.py`（CI） |
| 限界の扱い（L3） | — | G3・G4・G5 | `check-private-source-links.py` と fixture（CI） |
| `#id` を直接開く（L10） | タスク L0 で確かめた: `#visibility` を開くと、目的の節は表示領域より約 4,500px 下のまま（1280×800）。`#visibility-ja` を開くと、英語のまま先頭に留まる | 24 個の id（いまの必須の 22 個と `start`、`start-ja`）で、その要素が表示され、言語が合う | ヘッドレスブラウザで id ごとに開き、言語と、要素が表示領域にあることを見る |
| Docs へのリンク | — | すべて 200 で、アンカーがある | Docs の preview に対して、次に本番に対して、リンクごとに取得して id を探す |
| いまの検査 | 全部通る | 全部通る | 要件 7 節の一覧のコマンド |
| ブラウザの確認 | — | 要件 7 節の項目 | `check-mobile-layout.py --browser`（幅 320〜1440、EN と JA）と目視 |
| `/router/` | — | 変わらない | `check-router.py`、ブラウザで表示 |

### 実装後の実測（タスク L3、2026-12-01）

手元のページをアプリのブラウザで、表示領域を指定して測った値。

| 項目 | 変更前 | 実装後 | 目標 |
|---|---|---|---|
| EN の語数 | 4,250 | 1,455 | 1,500 以下 |
| JA の文字数 | 14,818 | 4,706 | 5,400 以下 |
| ファイルの大きさ | 138,640 バイト | 約 48,000 バイト | — |
| ページの高さ（1280×800、FAQ は閉じた状態） | EN 15,755px、JA 15,613px | EN 5,510px（6.9 画面）、JA 5,484px（6.9 画面） | 5,600px 以下 |
| ページの高さ（390×844） | EN 24,092px、JA 23,587px | EN 8,812px、JA 8,792px | — |
| 主ボタンの下端（1280×720） | EN 978px、JA 888px | EN 692px、JA 676px | 720px 以内 |
| 主ボタンの下端（390×844） | EN 971px、JA 856px | EN 661px、JA 690px | 844px 以内 |
| h1、説明文 | 20 語、61 語 | 9 語、38 語 | 14 語、40 語 |
| ヘッダのリンク（広い画面、メニュー） | 9、9 | 5、5 | 5 以下 |
| FAQ、日付の種類 | 7 問、12 種類 | 5 問、2 種類 | 5 問、2 種類 |
| `#id` を直接開く | 目的の場所が表示されない | 24 個の id を 1280×800 と 390×844 で開き、48 回とも言語が合い、要素がヘッダのすぐ下に表示された。保存された言語は変わらない | 表示される |
| 横スクロール | — | 幅 320、360、390、430、768、900、1024、1280、1440 で、EN と JA とも、なし（FAQ を全部開いた状態） | なし |

節ごとの値（`check-budget.py --report`）: EN は chrome 34、hero 158、problem 154、how-it-works 179、visibility 335、
start 308、faq 244、contact 43。JA は chrome 119、hero 522、problem 415、how-it-works 615、visibility 1,104、start 1,014、
faq 779、contact 138。JA の上限は、6 節の表の値のままで足りたので見直していない。

**実行で決めた変更（タスク L3）。**

- 余白を詰めた（1280×800 で最初は 5,606px で、上限を 6px 超えた）: 節の上下 96px → 68px、連絡の節 90px → 64px、
  ヒーローの上 88px → 56px。
- 「誰に何が見えるか」の表は `.vis-row`（3 列。900px 以下で 1 列）、次の一歩は `.cards`、Router の囲みは `.aside`、
  仕組みの下のリンクは `.deeper`。`<style>` から、使わなくなった図・コード枠・記録の行の規則を消した。
- script: `#id` を開いたときは、その場所へすぐ移る（なめらかに動かさない）。途中で `#id` が変わったときも、
  もう一方の言語の id なら言語を切り替える。
- 検査が読む文字が見えている文字と同じになるように、ページの木の中に `hidden` 属性と、インラインの `display` の
  指定を置かないことを契約に足した（G3〜G5 の前提）。同じ理由で、木の中に `template`、`script`、`style`、
  `noscript`、`head`、`title`、`datalist`、`dialog` を置けない（中の文字は表示されないか、script が無いときだけ表示される）。
  スタイルシートのクラスで隠す場合は検出できない。この契約は、限界の説明がうっかり落ちることを防ぐためのもので、
  意図して隠す書き手までは防がない。
- フッタのリンクの狭い画面用の調整は、`/router/` に影響しないように、共有の `assets/mobile.css` ではなく
  `index.html` の `<style>` に置いた。`assets/mobile.css` に足したのは、公式ページだけが使うクラスの規則。
- 表示のアニメーション（`data-reveal`）は、変更前と同じく EN の木だけに付ける。組み立ての途中で JA にも付けていたが、
  JA で開いた直後に内容が薄いまま残る場合があったので外した（最終レビューの前のブラウザの確認で見つけた）。
- 狭い画面用の図の余白（`.ledger-foot`）は、`/router/` も同じクラスを使うので、`index.html` の `<style>` に
  `.ledgers .ledger-foot` として置いた（最終レビューの指摘）。
- 確かめていないもの: コピーのボタン（処理は変えていない）、reduced-motion（CSS は変えていない）、
  実機の Safari と Firefox（アプリのブラウザだけで確かめた）。

## 7. 検査と決まりの変更（要件 C7）

### `scripts/check-private-source-links.py` の `check_root`

| # | いまの検査 | これから | 同じ保証の置き場所 |
|---|---|---|---|
| G1 | h1 が固定の 2 文（EN・JA） | 新しい見出しに固定（EN・JA） | 同じ検査 |
| G2 | `hero-lede` に 6 つの限定（EN・JA） | `hero-lede` に 4 つ: `unmodified official x402 client`、`zUSDC (wrapped USDC)`、`its own receiving address`、`direct on-chain link between order payments and your shielded funds`（JA: `無改造の公式 x402 クライアント`、`zUSDC（wrap した USDC）`、`別の受取アドレス`、`直接のオンチェーン上の結び付き`）。「公開のまま」は G3、「定量評価なし」と「相関」は G4 | G3、G4 |
| G3 | （なし） | **新規。** ヒーローの中に `p.hero-public` があり、その文字が `The payments themselves stay public: payer, amount, token and time.` を含み、その要素の中に `href="#visibility"` のリンクがある（JA: `支払いそのものは公開のままです（payer、金額、token、時刻）。` と `#visibility-ja`） | 要件 L3 (a) |
| G4 | 木全体の部分一致で 2 つ（運用者の見出し 2 つ） | **新規。** `section#visibility`（JA は `#visibility-ja`）の中の文字に、次の文がすべてある（下の「G4 の必須の文」） | 要件 L3 (b) |
| G5 | （なし） | **新規。** 下の「G5 の決まり」 | 要件 L3 (c) |
| G6 | 必須の id 11 個と `-ja` | 同じ 11 個に `start` を足す | 同じ検査 |
| G7 | 必須のリンク 7 つ（うち `ROUTER_DOCS` は `/v2/#subetha-and-the-router`） | 同じ 7 つ。`ROUTER_DOCS` は Docs の新しいページ `/v2/router/` に変える。`/v2/how-it-works/`、`/v2/purchase/`、`/v2/buyers/`、`/v2/providers/register/` を足す | 同じ検査 |
| G8 | 文の部分一致: `Configuration: hosted testnet (since 2026-11-09)`、`Hosted testnet (since 2026-11-09)`、`SubEtha Coordinator (holds your POS key only; sends no transaction)` | `Configuration: …` は残す。あとの 2 つは図（codebox）と一緒になくなる | 構成の名前は `Configuration: …` と G4 の運用者の 2 行。「POS key だけを持つ」「トランザクションを送らない」は、G4 の Coordinator の行の必須の文（`It holds only each Provider's POS key`、`It sends no transaction and cannot spend`）に移る |
| G9 | 文の部分一致: `that relay was removed`、`delegated x402 facilitator` | 消す | 日付つきの記録は Docs の状態のページへ移る。公式ページに記録を増やさない保証は `check-budget.py` の日付の上限 |
| G10 | 文の部分一致: Router の 4 文（木全体） | 4 つとも残し、`#router-relation`（JA は `-ja`）の要素の中にあることを見る | 同じ検査を強める |
| G11 | 文の部分一致: npm の版の文、provenance の文 | 消す。**新規:** `index.html` の表示テキストに `npm` が出ないことを見る | 「版と限定なしに npm での入手を述べない」という決まりを、述べないことで守る。版と integrity は Docs にある |
| G12 | FAQ の質問 5 つ（匿名、本番、Router との違い、ソース公開、顧客側の要件） | 3 つを残す（匿名、本番、顧客側の要件）。「Router との違い」の保証は G10。「ソース公開」の保証は G13 | G10、G13 |
| G13 | `the source repository is not`（木全体。いまは FAQ にある） | 変えない。同じ文字が Provider のカードの文（「…and the source repository is not public: access is provided to design partners on request.」）にある。JA の `ソースの repository は公開していません` も同じ | 同じ検査 |
| G14 | 変えないもの | V1 の id（`history`、`protocol` と `-ja`）がないこと、言語ごとのコピーのボタン（`data-copy`）、必須のリンクが言語ごとにあること、Docs のルート（`docs.subethalabs.com/"`）へのリンクがないこと、禁止の語の一覧、画像は `assets/brand/` だけ、`design partners` と連絡の文、ページ内リンクの行き先があること | — |

#### G4 の必須の文

EN（`section#visibility` の中）:

- `Payer address, amount, token, the per-order address and the time of the settle transaction.`
- `Coordinator operator, hosted testnet`
- `It holds only each Provider's POS key`
- `It sends no transaction and cannot spend; it holds no seed and no view key.`
- `Standalone facilitator operator, self-run`
- `Holds the merchant and broadcaster keys`
- `This is a property of the zERC20 v2 SDK design; it has not been independently quantified, and correlation remains possible.`
- `Public withdrawals are public`
- `can suggest a link; the evidence does not quantify identification accuracy`
- `does not carry over to the burn-sale path used here`
- `The operator could still withhold orders, attribute an order to another Provider, or hand out an address that is not yours`

JA（`section#visibility-ja` の中）: 4 節の `visibility-ja` の、上と同じ 11 か所の文（実装で文字列を固定する）。
2 つの運用者の行は別々の行であること（1 つの行に `hosted testnet` と `self-run` が両方あると落ちる。要件 C4）。

#### G5 の決まり

- 「節」は、言語の木（`#en`、`#ja`）の直下の `main` の中の各 `<section>` 要素。`visibility` の節は対象外。
  ヘッダとフッタには、下の「主張の語」を書かない（あれば落ちる）。
- 「主張の語」（その節の表示テキストにあれば、決まりがかかる）:
  - EN: `direct on-chain link`、`directly linked`、`shielded funds`、`harder to tell`、`less exposed`
  - JA: `結び付`、`shielded funds`、`シールドされた資金`、`辿りにくく`、`晒されにくく`
- 主張の語がある節は、同じ節の中に次の両方を持つ:
  - 「公開の一言」: EN は `The payments themselves stay public` か `Each payment stays public` のどちらか。
    JA は `支払いそのものは公開のまま`。ほかの「public」「公開」の文では満たさない。
  - リンク: 同じ節の中の、同じ言語の `<a href="#visibility">`（JA は `#visibility-ja`）で、文字が空でないもの。
- 数えない場所: コメント、属性の値、`hidden` 属性か `style="display:none"` を持つ要素の中、`<template>`。
- この設計の本文でかかる節: ヒーロー（図の文と説明文）、問題（「SubEtha v2 では」）、FAQ（「匿名ですか」の答え）。
  どれも一言とリンクを持つ。仕組み、次の一歩、連絡には主張の語がない。

fixture（`tests/contract/`、新規。fail は base64、EN と JA のそれぞれ）:

- G2: 4 つの限定のどれか 1 つが欠ける（4 種類）。
- G3: 一言がない、リンクがない、リンクが別の言語の id を指す。
- G4: 11 の文のどれか 1 つが欠ける（11 種類）、運用者の 2 行が 1 行にまとまっている、文が `visibility` の外にだけある。
- G5: 主張の語があって一言がない、一言があってリンクがない、一言が別の節にある、一言が `hidden` の要素の中にある、
  関係のない「public」の文（例: 「Our documentation is public.」）しかない、ヘッダに主張の語がある。
- G8・G10: Coordinator の文が欠ける、Router の 4 文のどれかが囲みの外にある。
- G11: `npm` を書いた。G13: ソースの文が欠ける。
- 通る例: この設計の本文と同じ形の最小のページ（EN、JA）。

**実行で決めた変更（タスク L2、2026-12-01）。** fixture は、合成ページを base64 で置く形ではなく、実際の
`index.html` を 1 か所だけ書き換えて確かめる形にした（`tests/contract/mutations.json`。項目ごとに、探す文字、
置き換える文字、検査が出すはずのメッセージ）。理由: 契約を満たす合成ページは必須の文をすべて持つ必要があり、
ページと二重に保つことになる。書き換えの形なら、いまのページに対して「この文が欠けたら落ちる」ことをそのまま
確かめられ、探す文字がページから消えたら fixture が古いことも分かる。書き換えた内容はメモリの中だけで、
ファイルには書かない。上の fixture の一覧は、同じ内容を書き換えの項目として L3 で入れる。

`check_root` を、ページのソースの文字列に当てられる入口（`check_page_source`）から呼ぶ。実行は
`python3 -B scripts/check-private-source-links.py --fixtures`（いまの CI の手順。この中で `tests/contract/` も回す）。
`tests/` は `_redirects` で配信から外れているので、配信物は増えない。

### ほかの検査

- `scripts/check-claims.py`: 規則は変えない。`claims-ok` の 6 つは、文が残るので全部残る（どれも
  「誰に何が見えるか」と FAQ にある）。JA の FAQ の 2 文目は文言を変えないので、例外の文もそのまま合う。
- `.github/workflows/validate.yml`: 必須の語（`exact`、`EIP-3009`、`mined receipt`、`zUSDC`、`testnet`、`public`、
  `independently quantified`、`correlation`）は新しい本文にすべて残るので変えない。`check-budget.py` と
  その fixture の実行を足す。
- `scripts/check-mobile-layout.py`、`scripts/check-mobile-scope.py`、`scripts/check-router.py`: 変えない。
  ヘッダとメニューの構造、`<main id="top">`、`<footer>`、`<nav class="nav">`、`<style>`、`<script>`、`<summary>`、
  `.hero`、`.hero-lede`、h1 を保つ。ブランチ名は `mobile/` で始めない。

### 決まりの文書

- `DESIGN_NOTES.md`: 「Content rules」の 3 つを書き直す。(1) 見出しと説明文は固定（新しい文に）。説明文の限定は
  3 つで、公開の一言とリンクが同じかたまりにあること、限界の全文は「Who sees what」にあること。(2) 順番は
  「何が変わるか → 問題 → 仕組み → 誰に何が見えるか → 次の一歩」。(3) Router は節ではなく囲みで、限定の 4 文を
  持つこと。「Revision of 2026-12-01」を足す。
- `README.md`: 「Page structure」、検査の手順（`check-budget.py`）、CI の語の説明を合わせる。

## 7a. リンク先と対応表（要件 C5）

### Docs へのリンク（新しい本文）

Docs の新しい URL は Docs 側の設計の 2 節のとおり。

| リンクの文字（EN） | 行き先 |
|---|---|
| Status and records in the Docs | `/v2/status/` |
| The five parts, and which two are SubEtha's | `/v2/how-it-works/#how-the-parts-fit-together` |
| One purchase in nine steps | `/v2/purchase/` |
| Delivery, recovery and settlement for Providers | `/v2/providers/#delivery-on-the-hosted-testnet` |
| Read the Provider guide / Provider guide（FAQ） | `/v2/providers/`、FAQ は `/v2/providers/#source-access-and-licence` |
| Registration, step by step | `/v2/providers/register/` |
| What buyers do | `/v2/buyers/` |
| Status and verification | `/v2/status/` |
| How it works, in full | `/v2/how-it-works/` |
| SubEtha and the Router in the Docs | `/v2/router/` |
| Docs（ヘッダ、連絡、フッタ） | `/v2/` |

### 公式ページから消える内容と、その行き先

1 文ごとの照合は `site-clarity-ledger-20261201.md`（英語。公式ページから消える 287 の文を、Docs の 7 ページと
突き合わせた表）。結果: Docs に同じ内容がある 274、言い方や限定が違う 10、Docs にない 3。
下の表は節ごとのまとめ、その次の表は 13 件の扱い（3 件は同じ 1 文で、Docs に足す候補。1 件は公式ページに残る。
9 件は足さない）。

| いまの場所 | 内容 | 行き先 |
|---|---|---|
| ヒーロー | 日付つきの記録の文（2026-10-31、2026-11-01、2026-11-09、mainnet は計画） | Docs `/v2/status/`（Records、Plan, not status） |
| ヒーロー | 図の下の文（定量評価なし、推測が残る、公開 withdraw） | 公式ページの「誰に何が見えるか」に同じ内容がある（残る） |
| 問題 | 全文 | 残る |
| 仕組み | ステップ 01（要求）、04（handler が動き出力を保持、副作用は巻き戻らない） | Docs `/v2/purchase/`、`/v2/providers/` |
| 仕組み | ステップ 05 の細部（既定の facilitator、拡張 0.4.0 以降、再検証の中身） | Docs `/v2/providers/settlement/`、`/v2/purchase/` |
| 仕組み | 「配信のあと」（finality は別、merchant 側は未観測、復旧に再支払いは不要、202） | 1 文を残す。全文は Docs `/v2/providers/#delivery-on-the-hosted-testnet`、`/v2/purchase/`、`/v2/buyers/` |
| 仕組み | 構成の図（codebox） | Docs `/v2/how-it-works/` の図 |
| 仕組み（`#parts`） | 部品の図、5 つの部品の説明、名前の変更の注記、standalone facilitator の注記 | Docs `/v2/how-it-works/#how-the-parts-fit-together`、`/start-here/#names` |
| 仕組み（`#purchase`） | 購入 1 件の図と 9 手順 | Docs `/v2/purchase/` |
| 誰に何が見えるか | 全文 | 残る |
| For Providers | 変わらないもの、変わるもの | Docs `/v2/providers/#what-stays-what-changes` |
| For Providers | 配信のリスク | 1 文を残す（要件 L7）。全文は Docs `/v2/providers/#delivery-on-the-hosted-testnet`、`#limits` |
| For Providers | 必要なもの | Docs `/v2/providers/#requirements`、`/v2/buyers/` |
| For Providers | 登録の概要 | Docs `/v2/providers/#registering-on-the-hosted-testnet`、`/v2/providers/register/` |
| For Providers | ソースとライセンス（版、provenance、integrity） | Docs `/v2/providers/#source-access-and-licence`、`/v2/status/#packages-and-licence` |
| Status | 記録の 4 行、記録が覆っていないもの、計画、hosted が約束しないもの、パッケージとライセンス | Docs `/v2/status/` の各節 |
| Router との関係 | 関係の説明、図 2 枚、10 手順、言っていないこと | 要約と限定の 4 文を残す。全文は Docs `/v2/router/` |
| FAQ | 「Router と何が違いますか？」 | 次の一歩の Router の囲み、Docs `/v2/router/` |
| FAQ | 「ソースは公開ですか？」 | Provider のカードの 1 文、Docs `/v2/providers/#source-access-and-licence` |
| FAQ | 削った部分（ブラウザ組み込み、ECDSA、`validBefore`、ライセンスの条件） | Docs `/v2/providers/#limits`、`/v2/buyers/`（Do not sign twice）、`/v2/providers/#source-access-and-licence` |

### 照合で一致しなかった 13 件の扱い

番号は照合表のもの。「足さない」は、Docs の文のほうが新しいか正確で、公式ページの文を足すと古い言い方を
持ち込むことになるもの。

| 番号 | 公式ページの文 | Docs の状況 | 扱い |
|---|---|---|---|
| H4 | 「Not production.」（ヒーローの注記） | Docs は「Production-use permission is not established by the evidence」と書く | 公式ページに残る（FAQ「Can I use it in production? No. …」）。Docs には足さない |
| O1 | 購入の図の見出し「Hosted testnet configuration: …」 | Docs は同じ図を「2026-11-22 以降の SubEtha Coordinator」と説明する | 足さない。Docs の説明が正 |
| F64・S64・Q17 | 「the repository grants no commercial-use rights, public-hosting rights or official status for any zERC20 component」（3 か所） | Docs は「official status」だけを否定し、権利は「それぞれのライセンスと zERC20 の規約による」と書く。「商用利用権」「公開サービス運用権」を付与しない、という文はない | **オーナーの確認点 P9。** 案: この 1 文を Docs の `/v2/providers/#source-access-and-licence` に足す |
| S8・S9 | T9 の記録の「official client」「re-validated mined receipt」 | Docs の記録の行は「the unmodified client」「delivery on the mined receipt」。公式クライアントと再検証は別の場所で一般に述べている | 足さない。日付つきの記録は Docs の行が正 |
| S44 | 「Merchant-side private mint and spendability were not observed in the documented runs.」 | Docs は「Sepolia の T9 と T10-H では観測されていない」「hosted の記録は立証しない」と分けて書く | 足さない。Docs のほうが正確 |
| S47 | 「The prerequisites for mainnet remain open.」 | Docs は開いている条件を名前で挙げ、1 つは 2026-11-22 に解決したと書く | 足さない。Docs のほうが新しい |
| Q1 | 「the Provider and facilitator processes are not designed for browser embedding」 | Docs は「Provider and Coordinator processes」 | 足さない。名前の変更（2026-11-27）のあとの言い方が Docs |
| S2・S3 | 公式ページ自身の確認日（2026-11-13、2026-11-28） | Docs は自分の確認日を持つ | 足さない。そのページの記録で、内容ではない |
| S27 | 「…and the quickstart describe new-order creation as serialized…」 | Docs は同じ数値を 2026-11-08 の測定として書く。quickstart への言及はない | 足さない。数値と日付は Docs にある |

## 8. オーナーの確認点

| # | 確認すること | 設計の案 |
|---|---|---|
| P1 | 対比の図をヒーローに置き、SVG ではなく HTML で作る（要件 L4・L9 からの変更）。FAQ と連絡は別の節のまま | この案 |
| P2 | 見出しと説明文（3 節・4 節の `hero-en`、`hero-ja`） | この文言で固定する |
| P3 | ナビゲーションから FAQ と Router を外す（フッタと本文には残る） | 外す |
| P4 | FAQ から「Router との違い」「ソースは公開か」を外す（Router は囲み、ソースは Provider のカードと Docs） | 外す |
| P9 | zERC20 の権利についての 1 文（商用利用権・公開サービス運用権を付与しない）を Docs に足すか。公式ページからは消える | 足す（いま公開している文をそのまま） |

## 8a. 要件との対応

| 要件 | 設計での扱い |
|---|---|
| L1 | 3 節・4 節の `hero`。状態の帯は `p.hero-note#status` |
| L2 | 見出しと説明文。根拠は 4 節の末尾の表 |
| L3 | (a) `p.hero-public`、(b) `visibility` の表、(c)(d) 検査 G3・G4・G5 と fixture |
| L4 | 変更あり（P1）。節は 7 つ（FAQ と連絡は別）、図はヒーロー |
| L5 | 7a 節の対応表と照合表 |
| L6 | 次の一歩の Router の囲み。限定の 4 文と日付。検査 G10 |
| L7 | Provider のカードの文（配信は mined receipt に従う…） |
| L8 | 3 節と 4 節が同じ節・同じ順番・同じ行き先 |
| L9 | 変更あり（P1）。図は HTML。依存・画像・script は増やさない |
| L10 | 1 節の id の表と script の変更。確かめ方は 6a 節 |
| L11 | 変えない。確かめ方は 6a 節 |
| C1・C5 | 4 節の末尾の表、7a 節、照合表 |
| C2・C3 | `check-claims.py` と D3 の検査を変えずに通す |
| C4 | 構成の名前の行（`Configuration: …`）、運用者の 2 行を分けること（G4） |
| C6 | 6 節 |
| C7 | 7 節 |

## 9. 実行の分け方（タスク化の下書き）

1. `check-budget.py` と fixture（いまのページでは落ちることを確かめる）。
2. `check_root` を関数に分け、G1〜G14 と `tests/contract/` の fixture。
3. `index.html` の EN、次に JA。`<style>` の整理、meta、script の題。
4. `README.md` と `DESIGN_NOTES.md`。
5. 検査を全部通し、ブラウザで確かめる（要件 7 節の項目）。Docs の preview でリンク先とアンカーを確かめる。
6. Codex の最終レビュー、コミット、PR。公開（merge）は Docs の本番のあと、オーナーの指示で。
