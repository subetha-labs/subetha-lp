# Site clarity: sentence-level reconciliation ledger (2026-12-01)

## What this is

The landing page is being shortened and its detail moves to the Docs site (docs.subethalabs.com).
This ledger takes every statement that is removed from the landing page and records whether the
Docs already state the same fact, with the same numbers, dates, versions and qualifiers.

- **FOUND**: a Docs passage states the same fact with its qualifiers intact.
- **PARTIAL**: a related Docs passage exists, but something differs or is missing. The last column says exactly what.
- **MISSING**: no Docs passage states it.

## Inputs

- Landing page: the English visible-text extract `lp-en.txt` (one block per line). "LP line" numbers refer to it.
  Spaces lost around inline code terms in the extract are restored in the quotations below.
- Docs sources, relative to `src/content/docs`: `index.md`, `start-here/index.md`, `v2/index.md`,
  `v2/providers.md`, `v2/providers/register.md`, `v2/buyers.md`, `v2/status.md`. No other page was used
  (the remaining pages are legacy V1).
- Removed landing-page text reconciled here: line 13; lines 33-35 and 42-44; line 47 from "On the hosted
  testnet that is SubEtha's settle facilitator" to its end; lines 48-54; lines 56-66; lines 68-79; lines
  121-146; lines 150-183; lines 187-212 except the sentences that stay; the listed parts of the FAQ answers
  at lines 219, 221, 223, 225 and 227.

## Counts

| Status | Count |
|---|---|
| FOUND | 274 |
| PARTIAL | 10 |
| MISSING | 3 |
| Total statements | 287 |

## Conventions

- One row is one factual claim. Long sentences are split at semicolons and at "and" where the halves carry
  separate facts.
- Step labels and card tags that only name a block ("01 · REQUEST", "GET paid resource", "Stays", "Changes",
  "Disclosure", "You need", "Registration", "Source", "Limits", "Plan", "Hosted", "Packages", "repository
  record", "official packages", "hosted testnet", "Express · Node", "design partners", "verification limits",
  "by application · on request") carry no claim of their own and are not rows. Headings and tags that do carry
  a claim are rows.
- Pure navigation is not a row: the two links at LP line 146, the link at LP line 183, and the last sentence
  of the FAQ answer at LP line 223 ("See the Router page and SubEtha and the Router in the Docs.").
- Where the landing page says "you / your" and the Docs say "the Provider / its" (or the reverse) for the
  same party, that is treated as the same statement.
- A FOUND that rests on two Docs passages names both.
- `extensions.subetha.info` in this file is the name of a field in the 402 response, not a hostname.

---

## Hero

LP line 13.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| H1 | Testnet work with design partners. | FOUND | `v2/index.md:21` (intro, before "What this means for buyers") | "SubEtha v2 is offered as testnet design-partner work." |
| H2 | The records behind this page: public Sepolia runs on 2026-10-31 and 2026-11-01 | FOUND | `v2/index.md:336-337` ("Where it stands"); rows at `v2/status.md:47-48` ("Records") | "two bounded public Sepolia runs on 2026-10-31 and 2026-11-01" |
| H3 | and a hosted Base Sepolia configuration since 2026-11-09. | FOUND | `v2/index.md:337-338` ("Where it stands"); `start-here/index.md:125` ("Terminology") | "the switch to the multi-Provider Base Sepolia hosted configuration on 2026-11-09"; "the shared testnet Coordinator since 2026-11-09" |
| H4 | Not production. | PARTIAL | `v2/providers.md:293-294` ("Source access and licence"); `v2/status.md:147-148` ("Packages and licence") | Docs say "Production-use permission is not established by the evidence. This offering is framed as testnet design-partner work." No Docs sentence says flatly that it is not production; the Docs wording is weaker. |
| H5 | Mainnet is a plan, not a status. | FOUND | `v2/status.md:115-118` ("Plan, not status"); `start-here/index.md:58-60` ("What SubEtha v2 is, and is not") | Heading "Plan, not status"; "we plan to extend to mainnet assets across chains supported by zERC20 v2"; "A mainnet service today: the records are testnet records." |

## How it works

LP lines 33-35 (step 01), 42-44 (step 04), the second half of line 47 (step 05), lines 48-53 (After delivery) and line 54 (code-box summary).

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| W1 | The buyer's agent requests a paid resource with the unmodified official x402 client. | FOUND | `v2/index.md:253` ("How a purchase works", step 1) with `v2/index.md:145-147` (same section) | "The agent requests the paid resource."; "The buyer signs a standard EIP-3009 `transferWithAuthorization` with the unmodified official client" |
| W2 | No SubEtha client is needed to pay. | FOUND | `v2/index.md:147` ("How a purchase works") | "No SubEtha client is required to pay." |
| W3 | (heading) Your handler runs, its output is held | FOUND | `start-here/index.md:70` ("The five-minute mental model", step 4) | "Your handler runs, and its output is held." |
| W4 | The official middleware verifies, then your existing Express handler runs. | FOUND | `start-here/index.md:70-71` ("The five-minute mental model"); `v2/providers.md:63` ("Requirements") | "The official middleware verifies, your existing handler runs"; "around an existing Express handler" |
| W5 | Its response is held, not sent, until settlement. | FOUND | `v2/providers.md:65-66` ("Requirements"); `v2/index.md:258-259` ("How a purchase works", step 5) | "The existing handler runs before settlement; its output is held and released only after settlement." |
| W6 | Side effects are not rolled back if settlement fails. | FOUND | `v2/providers.md:70-71` ("Requirements"); `v2/index.md:269` ("How a purchase works") | "their side effects are **not rolled back** if settlement or release fails" (Docs also cover a failed release) |
| W7 | On the hosted testnet that is SubEtha's settle facilitator unless you configure an x402 facilitator of your own | FOUND | `v2/index.md:131-133` ("How the parts fit together") with `v2/status.md:62` ("Records") | Two passages: "SubEtha's settle facilitator is the default where the Coordinator offers it; a Provider can configure an x402 facilitator of its own instead"; "the hosted testnet offers its settle facilitator to registered Providers since 2026-11-25" |
| W8 | this default needs the Provider extension 0.4.0 or later. | FOUND | `v2/providers.md:103-104` ("Through SubEtha's settle facilitator") | "This default needs `@subetha/provider` 0.4.0 or later." |
| W9 | The SubEtha Coordinator re-validates the mined receipt (one authorization used, one transfer of the order amount to the order's address, on time by block time) | FOUND | `v2/providers.md:80-82` ("Delivery on the hosted testnet"); `v2/index.md:151-153` | "re-validates the mined receipt (one `AuthorizationUsed`, one transfer of the order amount to the order's address, on time by block time)" |
| W10 | and your response is released with status 200. | FOUND | `v2/index.md:265-266` ("How a purchase works", step 9); `start-here/index.md:78` | "The Provider asks for the release and the Coordinator grants it. The Provider answers `200` with the body" |
| W11 | (heading) Delivery, finality and the merchant side are separate. | FOUND | `v2/index.md:153-154` and `v2/index.md:136-137` | "Chain finality is later and separate from delivery."; "What the merchant's side of zERC20 v2 observes afterwards is separate and later" |
| W12 | Chain finality comes later and is separate from delivery. | FOUND | `v2/index.md:153-154` ("How a purchase works") | "Chain finality is later and separate from delivery." |
| W13 | A mined payer-to-address transfer and a delivered body do not establish merchant-side private mint or spendability. | FOUND | `v2/providers.md:52-53` ("What stays, what changes") | "A mined payer-to-burn-address transfer and body delivery do not establish merchant-side private mint or spendability" |
| W14 | Neither was observed in the documented Sepolia runs | FOUND | `v2/status.md:102-103` ("Verification limits"); `v2/providers.md:258-259` ("Limits") | "Merchant private-state mint and spendability were not observed in the documented Sepolia runs T9 and T10-H." |
| W15 | the hosted record of 2026-11-09 confirms relay, delivery and recovery, not merchant spendability. | FOUND | `v2/status.md:103-104` ("Verification limits"); `v2/providers.md:259-260` | "confirms the relay of that time, delivery and recovery 200, and does not establish merchant private-state mint or spendability" |
| W16 | Recovery needs no second payment | FOUND | `v2/index.md:157` ("How a purchase works") | "Recovery needs no second payment." |
| W17 | the order id and a recovery URL travel in `extensions.subetha.info` | FOUND | `v2/index.md:157-158` | "The order id and a recovery URL travel in `extensions.subetha.info`." |
| W18 | the wallet that paid recovers with the official SIWX extension | FOUND | `v2/index.md:158` | "The wallet that paid recovers with the official SIWX extension" |
| W19 | and the recovery route accepts no payment. | FOUND | `v2/index.md:158-159` | "the recovery route accepts no payment" |
| W20 | Recovery depends on retained order state | FOUND | `v2/index.md:159` | "Recovery depends on retained order state" |
| W21 | the hosted service promises no retention. | FOUND | `v2/index.md:159-160` | "the hosted service promises no retention" |
| W22 | A 202 is not delivery. | FOUND | `v2/providers.md:74` ("Requirements") | "A 202 is not delivery." |
| W23 | Only status 200 is sold, one order per 402. | FOUND | `v2/providers.md:74` | "Only status 200 is sold, and there is one order per 402." |
| W24 | (code box) Hosted testnet (since 2026-11-09) | FOUND | `start-here/index.md:125` ("Terminology"); `v2/status.md:50` ("Records") | "the shared testnet Coordinator since 2026-11-09" |
| W25 | (code box) Buyer (unmodified official x402 client) → Provider (official middleware + SubEtha extension) | FOUND | `v2/index.md:121-124` ("How the parts fit together") | "The client is unmodified."; "your existing handler, the official x402 middleware, and the SubEtha extension" |
| W26 | (code box) Provider ↔ SubEtha Coordinator (holds your POS key only; sends no transaction) | FOUND | `v2/index.md:128-129` | "The only key it holds for each Provider is that Provider's POS key. It sends no transaction and cannot spend." |
| W27 | (code box) Provider → facilitator, SubEtha's or your own (broadcasts, pays gas) | FOUND | `v2/index.md:131-133`; `v2/index.md:261-262` (step 7) | "it broadcasts the signed authorization and pays the gas"; "The Provider submits the authorization to the facilitator, once." |
| W28 | (code box) → public zUSDC transfer: payer → per-order burn address | FOUND | `v2/index.md:148-150` ("How a purchase works") | "a new burn-sale address ... The payment is a **public** zUSDC transfer from the payer to that address." |
| W29 | (code box) Body released after the mined receipt is re-validated. | FOUND | `v2/index.md:151-152` | "The body is released after the Coordinator re-validates the mined receipt" |
| W30 | (code box) Chain finality later. | FOUND | `v2/index.md:151` and `153-154` | "Delivery on the mined receipt; chain finality later." |
| W31 | (code box) Merchant-side mint and spendability separate. | FOUND | `v2/index.md:136-137`; `v2/providers.md:52-53` | "What the merchant's side of zERC20 v2 observes afterwards is separate and later, and body delivery does not establish it." |

## The parts

LP lines 56-66.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| P1 | Configuration shown: the SubEtha Coordinator with a facilitator, the shape of the hosted testnet. | FOUND | `v2/index.md:118` ("How the parts fit together", figure caption) | Identical. |
| P2 | (heading) Five parts. Two of them are SubEtha's. | FOUND | `v2/index.md:50` ("How the parts fit together") | "Five parts take part in a SubEtha v2 purchase. Two of them are SubEtha's" |
| P3 | The extension inside your Provider and the Coordinator are SubEtha's. | FOUND | `v2/index.md:50-51` | "Two of them are SubEtha's: the extension inside your Provider, and the Coordinator." |
| P4 | Settlement is done by a facilitator, which can be SubEtha's or your own. | FOUND | `v2/index.md:51` | Identical. |
| P5 | AI agent with the official x402 client. The client is unmodified. | FOUND | `v2/index.md:121` | Identical. |
| P6 | The agent holds its own wallet key | FOUND | `v2/index.md:121` | "The agent holds its own wallet key" |
| P7 | and signs one EIP-3009 authorization. | FOUND | `v2/index.md:121-122` | "and signs one EIP-3009 authorization" |
| P8 | It runs no SubEtha software. | FOUND | `v2/index.md:122` | Identical. |
| P9 | API Provider. Your server: your existing handler, the official x402 middleware and the SubEtha extension around it. | FOUND | `v2/index.md:123-124` | "Your server: your existing handler, the official x402 middleware, and the SubEtha extension (`@subetha/provider/x402`) around it." |
| P10 | It holds its order store and its Provider token for the Coordinator. | FOUND | `v2/index.md:124` | Identical. |
| P11 | The seed and the view key stay in your own wallet, off this server | FOUND | `v2/index.md:124-125` | "The seed and the view key stay in the Provider's own wallet, off this server" |
| P12 | you make a POS key there and give only that key to the Coordinator. | FOUND | `v2/index.md:125-126` | "the Provider makes a POS key there and gives only that key to the Coordinator" |
| P13 | SubEtha Coordinator. It issues the per-order receiving address | FOUND | `v2/index.md:127` | "It issues the per-order receiving address" |
| P14 | binds the order to the buyer's authorization | FOUND | `v2/index.md:127-128` | "binds the order to the buyer's authorization" |
| P15 | re-validates the mined receipt | FOUND | `v2/index.md:128` | "re-validates the mined receipt" |
| P16 | and grants the release when your Provider asks for it. | FOUND | `v2/index.md:128` | "and grants the release when the Provider asks for it" |
| P17 | The only key it holds for each Provider is that Provider's POS key. | FOUND | `v2/index.md:128-129` | Identical. |
| P18 | It sends no transaction and cannot spend. | FOUND | `v2/index.md:129` | Identical. |
| P19 | What its operator sees is under Who sees what. | FOUND | `v2/index.md:129-130`; the content at `v2/index.md:294-300` ("Who sees what") | "What its operator sees, and what a Provider has to trust, is under Who sees what." |
| P20 | Facilitator. In the x402 sense: it broadcasts the signed authorization and pays the gas. | FOUND | `v2/index.md:131` | Identical. |
| P21 | SubEtha's settle facilitator is the default where the Coordinator offers it | FOUND | `v2/index.md:131-132` | Identical. |
| P22 | if you configure an x402 facilitator of your own, that one is always used. | FOUND | `v2/index.md:132-133`; `v2/providers.md:143-144` | "a Provider can configure an x402 facilitator of its own instead, and then that one is always used" |
| P23 | SubEtha's settle facilitator sends only an authorization that the Coordinator reports as bound to an order. | FOUND | `v2/index.md:133-134` | Identical. |
| P24 | Public chain. It shows one zUSDC transfer from the payer to the per-order address | FOUND | `v2/index.md:135` | Identical. |
| P25 | on the hosted testnet the chain is Base Sepolia. | FOUND | `v2/index.md:135-136` | Identical. |
| P26 | What the merchant's side of zERC20 v2 observes afterwards is separate and later | FOUND | `v2/index.md:136` | Identical. |
| P27 | and body delivery does not establish it. | FOUND | `v2/index.md:136-137` | Identical. |
| P28 | Before 2026-11-27 the Coordinator was called "the facilitator" | FOUND | `v2/index.md:44` ("Names"); `start-here/index.md:91` ("Names") | "Before 2026-11-27 the Coordinator was called "the facilitator"" |
| P29 | package names, variables and messages still use that word. | FOUND | `v2/index.md:44`; `start-here/index.md:91` | Identical. |
| P30 | A single merchant can also run both jobs in one process: the self-run standalone facilitator. | FOUND | `v2/index.md:139-140` ("How the parts fit together"); `v2/index.md:305` ("Who sees what") | "A single merchant can also run both jobs in one process: see the standalone facilitator" |
| P31 | It is a different configuration | FOUND | `v2/index.md:278-279`; `v2/status.md:74` ("Hosted custody and operator visibility") | "A standalone facilitator (self-run) is a different configuration" |
| P32 | and receives less maintenance. | FOUND | `v2/index.md:305`; `v2/providers.md:235` ("Trust boundary") | "The standalone form remains available and receives less maintenance." |

## One purchase

LP lines 68-79.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| O1 | Hosted testnet configuration: the successful path of one purchase. | PARTIAL | `v2/index.md:250` (figure caption) and `v2/index.md:271-272` ("How a purchase works") | "The successful path of one purchase." is there, but the Docs label the sequence "Configuration shown: the SubEtha Coordinator as the product repository describes it since 2026-11-22", not "hosted testnet configuration". The qualifier differs. |
| O2 | Settlement does not guarantee an immediate release or a 200 | FOUND | `v2/index.md:250` (figure caption) | Identical. |
| O3 | a response that is not released in time gets a 202 with the order id and a recovery URL | FOUND | `v2/index.md:250` | "a response that is not released in time gets a 202 with the order id and a recovery address" (Docs word: "address" for the same URL; "recovery URL" at `v2/index.md:157`) |
| O4 | and a 202 is not delivery. | FOUND | `v2/index.md:250`; `v2/providers.md:74` | "and a 202 is not delivery" |
| O5 | (heading) Nine steps, numbered as in the diagram. | FOUND | `v2/index.md:165` (figure description) and `v2/index.md:253-267` | "The numbered steps are listed as text below the diagram."; the list has nine steps and the figure numbers 1 to 9. |
| O6 | The agent requests the paid resource. | FOUND | `v2/index.md:253` (step 1) | Identical. |
| O7 | The Provider asks the Coordinator for an order. | FOUND | `v2/index.md:254` (step 2) | Identical. |
| O8 | The Coordinator answers with a fresh per-order address, made with the Provider's POS key. | FOUND | `v2/index.md:254-255` (step 2) | Identical. |
| O9 | The Provider answers 402: scheme `exact`, zUSDC, the amount, and `payTo` set to that address. | FOUND | `v2/index.md:256` (step 3) | Identical. |
| O10 | The agent signs one EIP-3009 authorization and sends the same request again, with the payment. | FOUND | `v2/index.md:257` (step 4) | Identical. |
| O11 | The Provider has the Coordinator verify it. | FOUND | `v2/index.md:258` (step 5) | Identical. |
| O12 | Then the Provider's own handler runs, and its output is held, not sent. | FOUND | `v2/index.md:258-259` (step 5) | Identical. |
| O13 | The Provider binds the order to this one authorization at the Coordinator. | FOUND | `v2/index.md:260` (step 6) | Identical. |
| O14 | The Provider submits the authorization to the facilitator, once. | FOUND | `v2/index.md:261` (step 7) | Identical. |
| O15 | The facilitator broadcasts it and pays the gas: a public zUSDC transfer from the payer to the per-order address. | FOUND | `v2/index.md:261-262` (step 7) | Identical. |
| O16 | The Provider asks the Coordinator to reconcile. | FOUND | `v2/index.md:263` (step 8) | Identical. |
| O17 | The Coordinator reads the mined receipt from the chain and re-validates it. | FOUND | `v2/index.md:263-264` (step 8) | Identical. |
| O18 | The Provider asks for the release and the Coordinator grants it. | FOUND | `v2/index.md:265` (step 9) | Identical. |
| O19 | The Provider answers 200 with the body and the payment receipt | FOUND | `v2/index.md:265-266` (step 9) | Identical. |
| O20 | and then reports to the Coordinator that the response was sent. | FOUND | `v2/index.md:266` (step 9) | Identical. |
| O21 | "Sent" is not proof that the buyer kept it. | FOUND | `v2/index.md:266-267` (step 9) | Identical. |

## For Providers

LP lines 121-146.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| F1 | The documented integration is Express on Node. | FOUND | `v2/providers.md:58` ("Requirements"); `v2/index.md:320` ("What you need") | "The documented integration is Express on Node >= 22.12" |
| F2 | The Provider packages install from the npm registry at exact versions | FOUND | `v2/index.md:326` ("What you need"); `v2/providers.md:273-275` | "The extension and the Provider tools install from the npm registry at exact versions" |
| F3 | access to the source repository is provided to design partners on request. | FOUND | `v2/providers.md:281-282` ("Source access and licence") | "source access is an authorized checkout of the private repository, provided to design partners on request" |
| F4 | Registration on the hosted testnet is by application, reviewed by the operator | FOUND | `v2/providers.md:183-184` ("Registering on the hosted testnet") | "You apply by email ...; the operator reviews the application" |
| F5 | or by the operator on request. | FOUND | `v2/providers.md:194` ("Registering on the hosted testnet"); `v2/providers.md:303-304` ("Contact") | "**Through the operator.** This path stays open"; "testnet registration, by application or on request" |
| F6 | (What stays the same) The standard x402 `exact` flow | FOUND | `v2/providers.md:34` ("What stays, what changes") | "The standard x402 `exact` flow." |
| F7 | the official client on the buyer side | FOUND | `v2/providers.md:34` | "The unmodified official client on the buyer side." |
| F8 | and the official `@x402/express` middleware on yours. | FOUND | `v2/providers.md:35` with `v2/providers.md:64` ("Requirements") | "The official Express middleware on your side."; "the official `@x402/express` 2.28.0 middleware" |
| F9 | (What changes) Your customers pay in zUSDC (wrapped USDC | FOUND | `v2/providers.md:40` ("What stays, what changes") | "Customers need zUSDC (wrapped USDC) instead of the asset your ordinary routes take." |
| F10 | wrapping is a public step). | FOUND | `v2/index.md:317` ("What you need"); `start-here/index.md:123` | "Wrapping is a public step" |
| F11 | The SubEtha Coordinator supplies a per-order `payTo`. | FOUND | `v2/providers.md:41` | "The SubEtha Coordinator supplies a per-order `payTo`" |
| F12 | Your integration holds the response until the mined receipt is re-validated. | FOUND | `v2/providers.md:43-44` | "The integration holds your handler's response until the mined receipt has been re-validated, then releases it." |
| F13 | In the hosted configuration your POS key determines the intended wallet destination. | FOUND | `v2/providers.md:45-46` | "In the hosted configuration, your POS key determines the intended wallet destination of each order's address." |
| F14 | A mined transfer and a delivered body do not establish merchant-side private mint or spendability. | FOUND | `v2/providers.md:52-53` | "A mined payer-to-burn-address transfer and body delivery do not establish merchant-side private mint or spendability" |
| F15 | (heading) Delivery risk on the hosted testnet | FOUND | `v2/providers.md:78` (heading "Delivery on the hosted testnet") | Section of the same subject; its claims are F16 to F19. |
| F16 | Delivery follows the mined receipt; there is no finality gate. | FOUND | `v2/providers.md:80` ("Delivery on the hosted testnet") | "On the hosted testnet, delivery follows the mined receipt without a finality gate." |
| F17 | A chain reorg or an ASP rejection can occur after delivery, so delivering the body does not guarantee merchant credit or spendability. | FOUND | `v2/providers.md:82-83` | "A reorg or an ASP rejection can occur after delivery, so body delivery does not guarantee merchant credit or spendability." |
| F18 | Provider-only rage exit is unverified and is not a verified remedy. | FOUND | `v2/providers.md:84` | Identical. |
| F19 | Keep paid handlers idempotent or read-only. | FOUND | `v2/providers.md:71` ("Requirements") | Identical. |
| F20 | Node 22.12 or later | FOUND | `v2/providers.md:58` ("Requirements") | "Node >= 22.12 (verified with v22.23.4)" |
| F21 | and pnpm 10.15.1 | FOUND | `v2/providers.md:58` | "and pnpm 10.15.1" |
| F22 | an Express app whose paid handler you wrap with `@subetha/provider/x402` | FOUND | `v2/providers.md:63` | "The Provider mounts `@subetha/provider/x402` around an existing Express handler" |
| F23 | (`createSubetha` gives `guard`, a `paymentMiddleware` built on `@x402/express` 2.28.0, `observer`, `handlers` and `start()`) | FOUND | `v2/providers.md:63-65` | "`createSubetha` returns `guard`, `paymentMiddleware` (the official `@x402/express` 2.28.0 middleware, built for you), `observer`, `handlers` and `start()`" |
| F24 | compiled entry points run with plain `node`. | FOUND | `v2/providers.md:59` | "Compiled entry points run with plain `node`, not `tsx`." |
| F25 | Other server frameworks are not established by the records. | FOUND | `v2/providers.md:59-60` | "The records do not establish integration with other server frameworks." |
| F26 | Use the supported response API: raw-socket writes bypass the guard. | FOUND | `v2/providers.md:72-73` | "Use the supported response API. A handler that writes to the raw socket bypasses the response guard." |
| F27 | Your customers need an EOA (smart-contract wallets cannot pay) | FOUND | `v2/buyers.md:32` ("Get test zUSDC") | "**An EOA.** Smart-contract wallets cannot pay" |
| F28 | a little Base Sepolia ETH for the mint, approve and wrap transactions | FOUND | `v2/buyers.md:33` | "**A little Base Sepolia ETH** for three public transactions: mint test USDC, approve, and wrap." |
| F29 | test zUSDC | FOUND | `v2/buyers.md:34` | "**Test zUSDC**, obtained in three public steps" |
| F30 | and the unmodified official client. | FOUND | `v2/buyers.md:23-25` ("The official client is enough") | "You pay with the unmodified official client, `@x402/fetch` and `@x402/evm` 2.28.0." |
| F31 | Registration is testnet only, and there are two ways in. | FOUND | `v2/providers.md:181` ("Registering on the hosted testnet") | Identical. |
| F32 | You apply by email to contact@subethalabs.com | FOUND | `v2/providers.md:183` | "You apply by email to `contact@subethalabs.com`" |
| F33 | the operator reviews the application and, if it is approved, sends an invite code. | FOUND | `v2/providers.md:183-184` | Identical. |
| F34 | Approval is not guaranteed and capacity is limited. | FOUND | `v2/providers.md:184-185` | Identical. |
| F35 | With the code you make a POS key, register, pay a one-time probe and activate from your own machine, signed by your own EOA. | FOUND | `v2/providers.md:185-186` | Identical. |
| F36 | The Provider tools and the extension install from the npm registry at exact versions | FOUND | `v2/providers.md:188-190` | "The Provider tools and the extension are installed from the npm registry at the exact versions listed on that page" |
| F37 | and approved applicants also receive them as tarballs with the invite code | FOUND | `v2/providers.md:283-284` ("Source access and licence"); `v2/index.md:327-328` | "Approved applicants also receive them as package tarballs with the invite code" |
| F38 | every copy is checked against the integrity values in the registration guide. | FOUND | `v2/providers.md:284-285`; values at `v2/providers/register.md:128-136` ("Get the tools") | "every copy is checked against an integrity value on the registration guide" |
| F39 | The operator path stays open | FOUND | `v2/providers.md:194` | "**Through the operator.** This path stays open" |
| F40 | you make a POS key in your own wallet and send the operator the POS key file and your Provider address | FOUND | `v2/providers.md:196-197` | "Make a POS key in your own wallet. Send the operator the POS key file and your Provider address." |
| F41 | never a seed or a view key | FOUND | `v2/providers.md:197` | "**Never send a seed or a view key.**" |
| F42 | the operator registers you and issues a Provider token and a one-time probe address | FOUND | `v2/providers.md:198` | Identical. |
| F43 | you complete the operator's probe-payment instructions | FOUND | `v2/providers.md:199-200` | "Pay the probe from your own EOA as the operator instructs (the operator does not pay it or send you funds)" |
| F44 | confirm the payment in your own wallet and notify the operator | FOUND | `v2/providers.md:200` | "confirm the payment in your own wallet, and notify the operator" |
| F45 | orders open after activation. | FOUND | `v2/providers.md:200-201` | "Orders become available only after operator activation." |
| F46 | Either way, you run the official middleware with the SubEtha extension pointed at your own lane of the hosted Coordinator, with your Provider token. | FOUND | `v2/providers.md:202-203` (operator path, step 4) with `v2/providers/register.md:469-476` and `512-513` ("Run your Provider", application path) | Two passages, one per path: "Run the official middleware with the SubEtha extension pointed at your own lane of the hosted Coordinator, with your Provider token"; "`COORDINATOR_URL`: your Provider lane URL" |
| F47 | Keep every probe address and supply all of them, with your own view key, to each audit | FOUND | `v2/providers.md:211-212` ("Audit and withdraw") | "Keep every generation's probe address. Supply all of them, with your own view key, to each audit." |
| F48 | audit regularly. | FOUND | `v2/providers.md:213` | "Audit regularly." |
| F49 | Withdrawals are public, journaled and not repeated automatically. | FOUND | `v2/providers.md:219` | Identical. |
| F50 | The v2 Provider extension is the `./x402` entry of `@subetha/provider` 0.5.0. | FOUND | `v2/providers.md:273` ("Source access and licence") | Identical. |
| F51 | That version, with `@subetha/x402-scheme` 0.2.0 and the Provider tools `@subetha/provider-tools` 0.3.0, is installed from the npm registry at exactly those versions. | FOUND | `v2/providers.md:273-275` | Identical. |
| F52 | The three versions carry no npm provenance attestation | FOUND | `v2/providers.md:283`; `v2/providers/register.md:164` | "The three versions carry no npm provenance attestation." |
| F53 | every copy is checked against the integrity values in the registration guide. | FOUND | `v2/providers.md:284-285` | Same passage as F38. |
| F54 | 0.5.0 settles as 0.4.0 does | FOUND | `v2/providers.md:168-169` ("What holds either way", Versions) | "0.5.0, the version the registration guide installs, settles as 0.4.0 does." |
| F55 | it and the tools 0.3.0 add the names `coordinator` and `--coordinator-url` for the Coordinator's address | FOUND | `v2/providers.md:275-276` | "0.5.0 and 0.3.0 add the names `coordinator` and `--coordinator-url` for the Coordinator's address" |
| F56 | and the old names still work. | FOUND | `v2/status.md:129-130` ("Packages and licence"); `start-here/index.md:96` ("Names in code and configuration") | "and the old names still work" |
| F57 | `@subetha/provider` 0.3.0 settles only through a facilitator of your own | FOUND | `v2/providers.md:279-280` | "0.3.0 settles only through a facilitator of your own" |
| F58 | 0.2.0 has the `./x402` entry but cannot settle that way | FOUND | `v2/providers.md:280` with `v2/providers.md:168` | "0.2.0 has the `./x402` entry but no `settlement.facilitator`"; "0.2.0 has no `settlement.facilitator` and cannot settle with the Coordinator" |
| F59 | and 0.1.0 is V1 with no `./x402` subpath. | FOUND | `v2/providers.md:280-281` | "0.1.0 is the V1 package with no `./x402` subpath" |
| F60 | The v2 facilitator and adapter are private workspace packages | FOUND | `v2/providers.md:281` | Identical. |
| F61 | source access is an authorized checkout of the private repository, provided to design partners on request. | FOUND | `v2/providers.md:281-282` | Identical. |
| F62 | SubEtha-authored code is Apache-2.0 | FOUND | `v2/providers.md:290` | "SubEtha-authored code is Apache-2.0." |
| F63 | the zERC20 v2 SDKs are installed from npm under their own terms | FOUND | `v2/providers.md:290-291` | "The zERC20 v2 SDKs are installed from npm under their own terms" |
| F64 | the repository grants no commercial-use rights, public-hosting rights ... for any zERC20 component. | PARTIAL | `v2/providers.md:291-292`; `v2/status.md:145-146`; `v2/providers/register.md:245-246` | Docs say "rights in zERC20 components are governed by their own licences, and use of zERC20's hosted services by zERC20's Terms". No Docs sentence says that the repository grants no commercial-use rights or no public-hosting rights. |
| F65 | the repository grants no ... official status for any zERC20 component. | FOUND | `v2/providers.md:292` | "The repository grants no official status for any zERC20 component." |

## Where it stands

LP lines 150-183.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| S1 | Read from the product repository's own records | FOUND | `v2/status.md:34` (intro, before "Records") | "The records on this page are historical records from the product repository, each with its date" |
| S2 | as of 2026-11-13 | MISSING | none (nearest: review footers, e.g. `v2/status.md:157`) | The Docs footers say "Reviewed 2026-11-16 against the product repository" and list later re-reads. No Docs passage gives 2026-11-13 as a reading date; in the Docs that date appears only as a record row (`v2/status.md:51`). |
| S3 | the settlement entries were re-read on 2026-11-28 | MISSING | none (nearest: `v2/status.md:157` and `160`) | The Docs record settlement re-reads on 2026-11-23, 2026-11-25 and 2026-11-27. For 2026-11-28 they record a wording change only ("No claim was changed and the pin is unchanged"), not a re-read. |
| S4 | and the package entries on 2026-11-29. | FOUND | `v2/status.md:162` (footer) | "Re-read on 2026-11-29 ...: the package versions follow the kit release of that day" |
| S5 | This is not a current availability check | FOUND | `v2/status.md:35-36` (intro) | "None of it is a current availability check" |
| S6 | and this page made no payment. | FOUND | `v2/status.md:36` | "this site made no payment to produce it" |
| S7 | 2026-10-31: Public Sepolia, one bounded run (T9) | FOUND | `v2/status.md:47` ("Records") | "2026-10-31; Public Sepolia (`eip155:11155111`), self-run facilitator, one bounded run (T9)" |
| S8 | One payment by the unmodified official client | PARTIAL | `v2/status.md:47` | The record row says "One payment by the unmodified client": the word "official" is not in the row. (The Docs say "unmodified official client" for the product in general, e.g. `v2/index.md:146`, not for this run.) |
| S9 | body delivered on the re-validated mined receipt | PARTIAL | `v2/status.md:47` | The record row says "delivery on the mined receipt": "re-validated" is not in the row. (General statement "Delivery on the re-validated mined receipt" at `start-here/index.md:44`, not tied to this run.) |
| S10 | chain finality reached later. | FOUND | `v2/status.md:47` | "chain finality later" |
| S11 | After a Provider restart the same order was recovered with SIWX and zero payment signatures | FOUND | `v2/status.md:47` | "after a Provider restart, SIWX recovery of the same order with zero payment signatures" |
| S12 | another wallet got 403. | FOUND | `v2/status.md:47` | "another wallet got 403" |
| S13 | 2026-11-01: Public Sepolia, one bounded run (T10-H) | FOUND | `v2/status.md:48` ("Records") | "2026-11-01; Public Sepolia (`eip155:11155111`), self-run facilitator, one bounded run (T10-H)" |
| S14 | The official approval hook: deny and mismatch gave zero signatures and no settlement | FOUND | `v2/status.md:48` | "The official approval hook: deny and mismatch gave zero signatures and zero settlements" |
| S15 | allow gave one settlement and the body. | FOUND | `v2/status.md:48` | "allow gave one settlement and the body" |
| S16 | The same recovery results | FOUND | `v2/status.md:48` | "Same recovery results as T9." |
| S17 | the denied order answered 409. | FOUND | `v2/status.md:48` | "The denied order answered 409." |
| S18 | (heading) 2026-11-09: Hosted Base Sepolia configuration, several Providers | FOUND | `v2/status.md:50` ("Records") | "2026-11-09; Base Sepolia (`eip155:84532`), hosted multi-Provider configuration" (Docs word: "multi-Provider") |
| S19 | The repository records the switch to the hosted configuration on 2026-11-09 | FOUND | `v2/status.md:50`; `v2/index.md:337-338` | "Switch to the hosted configuration" |
| S20 | followed by one public purchase verifying relay, delivery and recovery 200. | FOUND | `v2/status.md:50` | "followed by one public purchase verifying relay, delivery and recovery 200" |
| S21 | The operator sees, per order, the payer address, amount, transaction, digest and Provider | FOUND | `v2/status.md:66-67` ("Hosted custody and operator visibility") | "sees, per order, the payer address, amount, transaction, digest and Provider" |
| S22 | it holds only each Provider's POS key (which derives addresses, writes that Provider's lane and tells which addresses are the Provider's) | FOUND | `v2/status.md:67-68` | "It holds only each Provider's POS key: it can derive addresses, write that Provider's lane, and know which addresses are the Provider's." |
| S23 | it signs no transaction | FOUND | `start-here/index.md:125` ("Terminology"); `v2/index.md:272` | "It signs no transaction and delivers on the mined receipt." |
| S24 | cannot spend | FOUND | `v2/status.md:68` | "It cannot spend." |
| S25 | and holds no seed and no view key. | FOUND | `v2/status.md:68-69` | "It holds no seed and no view key." |
| S26 | A measurement on 2026-11-08 ... describe[s] new-order creation as serialized, about 9 s per order | FOUND | `v2/status.md:49` ("Records") | "2026-11-08; capacity measurement; New-order creation is serialized, about 9 s per order." |
| S27 | and the quickstart describe new-order creation as serialized, about 9 s per order | MISSING | none (nearest: `v2/status.md:49`) | The Docs attribute the figure to the measurement of 2026-11-08 only. No Docs passage says that the quickstart describes it. |
| S28 | this is not a latency guarantee. | FOUND | `v2/status.md:49` | "This is a measurement, not a latency guarantee." |
| S29 | (heading) 2026-11-22 · 2026-11-25: Settlement moved to a facilitator on the Provider's side | FOUND | `v2/status.md:53-54` ("Records") | Rows of 2026-11-22 and 2026-11-25; "a Provider settles through an x402 facilitator of its own"; "the settle facilitator was opened to registered Providers" |
| S30 | Until 2026-11-22 the Coordinator relayed settlement to a delegated x402 facilitator itself | FOUND | `v2/index.md:277-278` ("How a purchase works"); `v2/providers.md:89-90` ("Settlement") | "Until 2026-11-22 the Coordinator relayed settlement to a delegated x402 facilitator itself" |
| S31 | that relay was removed | FOUND | `v2/index.md:278`; `v2/status.md:53` | "that relay was removed" |
| S32 | and a Provider now submits each payment once to a facilitator. | FOUND | `v2/index.md:274-275`; `v2/providers.md:160-161` | "the Provider submits each payment once to a settlement facilitator, which broadcasts it" |
| S33 | The repository records that the hosted testnet offers SubEtha's settle facilitator to registered Providers since 2026-11-25 | FOUND | `v2/status.md:62` ("Records") | "The product repository records that the hosted testnet offers its settle facilitator to registered Providers since 2026-11-25" |
| S34 | and one payment through it that day: one test Provider, one buyer, the order delivered. | FOUND | `v2/status.md:54` | "one payment the same day ...: one test Provider running the published packages, one buyer, the order delivered" |
| S35 | The record rests on the operator's run record, outside the repository. | FOUND | `v2/status.md:54` | Identical. |
| S36 | It is one payment, not sustained-operation or scale evidence. | FOUND | `v2/status.md:54` and `58` | "One payment; not sustained-operation or scale evidence." |
| S37 | Several payers, more orders, budget refills, monitoring and hosting are not covered by the Sepolia sample. | FOUND | `v2/status.md:94-95` ("Verification limits"); `v2/providers.md:250-251` | "The Sepolia sample does not cover several payers, more orders, budget refills, monitoring or hosting." |
| S38 | Browser wallet signing and browser purchase-to-recovery are not verified. | FOUND | `v2/status.md:96` | Identical. |
| S39 | Multi-instance deployment, Router integration, mainnet and a latency SLA are outside the sample's verification scope | FOUND | `v2/status.md:97-98` | Identical. |
| S40 | the sample states that the Router and SVM are out of its scope. | FOUND | `v2/status.md:98` | "the sample states Router and SVM are out of its scope" |
| S41 | Real reorgs and sustained latency are not proven. | FOUND | `v2/status.md:99` | Identical. |
| S42 | The hosted record adds one purchase at switchover, not sustained-operation or scale evidence. | FOUND | `v2/status.md:100` | "The hosted record of 2026-11-09 adds one purchase at switchover, not sustained-operation or scale evidence." |
| S43 | Provider-only rage exit is unverified. | FOUND | `v2/status.md:101` | Identical. |
| S44 | Merchant-side private mint and spendability were not observed in the documented runs. | PARTIAL | `v2/status.md:102-104` ("Verification limits") | Docs limit "not observed" to "the documented Sepolia runs T9 and T10-H" and say of the hosted record of 2026-11-09 that it "does not establish" them. The landing page's "the documented runs" is not limited to the Sepolia runs. |
| S45 | SubEtha is not intended to be a Sepolia-only service | FOUND | `v2/status.md:117` ("Plan, not status") | Identical. |
| S46 | we plan to extend to mainnet assets across chains supported by zERC20 v2, with integration and validation per chain and asset. | FOUND | `v2/status.md:117-118` | Identical. |
| S47 | The prerequisites for mainnet remain open. | PARTIAL | `v2/status.md:118-122` ("Plan, not status") | Docs name three open gates ("The mainnet gates C1 ..., C2 ... and C12 ... are open") and say that a fourth, C3, "was resolved on 2026-11-22". No Docs sentence says in general that the prerequisites remain open. |
| S48 | (tag) no date | FOUND | `v2/status.md:122`; `start-here/index.md:60` | "No date is promised." |
| S49 | Capacity is limited and the service may be paused or reset | FOUND | `v2/status.md:82` ("What the hosted testnet does not promise"); `v2/providers.md:245-246` | "Capacity is limited and the service may be paused or reset." |
| S50 | it promises no availability or retention. | FOUND | `v2/providers.md:245` ("Limits"); `v2/status.md:79-81` | "The hosted testnet promises no availability or retention." |
| S51 | The Coordinator sends no payment. | FOUND | `v2/status.md:87` | "The Coordinator sends no payment (its relay was removed on 2026-11-22)." |
| S52 | You settle through SubEtha's settle facilitator where it is offered, inside a budget its operator sets and may change | FOUND | `v2/status.md:88-89` | "A Provider settles through SubEtha's settle facilitator where it is offered, inside a budget its operator sets and may change" |
| S53 | or through an x402 facilitator of your own. | FOUND | `v2/status.md:89-90` | "or through an x402 facilitator of its own" |
| S54 | Neither availability nor terms of either are promised. | FOUND | `v2/status.md:90` | Identical. |
| S55 | (tag) no SLA | FOUND | `v2/providers.md:303` ("Contact") | "No demo, delivery date or SLA is promised." |
| S56 | v2 Provider extension: the `./x402` entry of `@subetha/provider` 0.5.0 | FOUND | `v2/status.md:126` ("Packages and licence") | "The v2 Provider extension is the `./x402` entry of `@subetha/provider` 0.5.0." |
| S57 | installed from the npm registry at that exact version with `@subetha/x402-scheme` 0.2.0 and `@subetha/provider-tools` 0.3.0 | FOUND | `v2/status.md:126-128` | "with `@subetha/x402-scheme` 0.2.0 and the Provider tools `@subetha/provider-tools` 0.3.0, is installed from the npm registry at exactly those versions" |
| S58 | no npm provenance attestation. | FOUND | `v2/status.md:134` | "The three versions carry no npm provenance attestation." |
| S59 | `@subetha/provider` 0.1.0: V1, no `./x402` subpath. | FOUND | `v2/status.md:132` | "0.1.0 is the V1 package with no `./x402` subpath" |
| S60 | Facilitator and adapter: private workspace packages. | FOUND | `v2/status.md:132` | "The v2 facilitator and adapter are private workspace packages" |
| S61 | Re-read on 2026-11-29. | FOUND | `v2/status.md:162` (footer) | "Re-read on 2026-11-29 ...: the package versions follow the kit release of that day" |
| S62 | SubEtha code is Apache-2.0 | FOUND | `v2/status.md:144` | "SubEtha-authored code is Apache-2.0." |
| S63 | the zERC20 v2 SDKs follow their own npm terms | FOUND | `v2/status.md:144-145` | "The zERC20 v2 SDKs are installed from npm under their own terms" |
| S64 | no commercial-use, public-hosting ... grant exists for any zERC20 component. | PARTIAL | `v2/status.md:145-146` | Same difference as F64: Docs say rights "are governed by their own licences"; no Docs sentence denies a commercial-use or public-hosting grant. |
| S65 | no ... official-status grant exists for any zERC20 component. | FOUND | `v2/status.md:146` | "The repository grants no official status for any zERC20 component." |
| S66 | Production-use permission is not established by the evidence. | FOUND | `v2/status.md:147` | Identical. |
| S67 | (tag) source on request | FOUND | `v2/status.md:132-133` | "source access is an authorized checkout of the private repository, provided to design partners on request" |

## SubEtha and the Router

LP lines 187-212, without the sentences that stay on the landing page.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| R1 | The Provider-side path on this page is not the Router. | FOUND | `v2/index.md:351-352` ("SubEtha and the Router") | "The Provider-side path described on this page is not the Router." |
| R2 | (heading) On that route, the Router is a registered Provider. | FOUND | `v2/index.md:355-356` | "On that route ...: the Router is a registered Provider at the SubEtha Coordinator" |
| R3 | [the route is] using SubEtha's settle facilitator from 2026-11-24. | FOUND | `v2/index.md:355`; `v2/status.md:153` ("Router") | "and using SubEtha's settle facilitator from 2026-11-24" |
| R4 | On that route the Router's inbound leg is a SubEtha v2 payment | FOUND | `v2/index.md:355-356` | Identical. |
| R5 | the Router is a registered Provider at the SubEtha Coordinator | FOUND | `v2/index.md:356` | Identical. |
| R6 | and the agent pays zUSDC to a per-order address that the Coordinator issued for the Router. | FOUND | `v2/index.md:356-357` | Identical. |
| R7 | The Router's outbound leg is a second, independent payment | FOUND | `v2/index.md:357-358` | Identical. |
| R8 | the Router buys from an ordinary x402 Provider in USDC, from the Router operator's own funds. | FOUND | `v2/index.md:358` | Identical. |
| R9 | The current Router configuration has no outbound zUSDC rail. | FOUND | `v2/index.md:359` | Identical. |
| R10 | So, for the inbound payment of that route, the Router stands where the API Provider stands in the parts diagram. | FOUND | `v2/index.md:417-418` | "the Router stands where the API Provider stands in How the parts fit together" |
| R11 | It uses the same Coordinator and settle facilitator services. | FOUND | `v2/index.md:418-419` | Identical. |
| R12 | [Nothing ... establishes privacy properties ...,] including any effect of buying an ordinary Provider through the Router on the visibility of that Provider's upstream settlement. | FOUND | `v2/index.md:540-542` ("What this does not say") | Identical from "including". |
| R13 | Both transfers are public | FOUND | `v2/index.md:542` | Identical. |
| R14 | and the Router's outbound payment follows its inbound payment. | FOUND | `v2/index.md:542` | Identical. |
| R15 | Router purchase results are not evidence for the Provider-side property described on this page. | FOUND | `v2/index.md:542-543` | "Router purchase results are not evidence for the Provider-side property described here." |
| R16 | This route is outside the verification scope of the documented Provider path | FOUND | `v2/index.md:544`; `v2/status.md:153-154` | Identical. |
| R17 | (caption and heading) One purchase on that route. | FOUND | `v2/index.md:509` (figure caption) | Identical. |
| R18 | (heading) Ten steps, numbered as in the diagram. | FOUND | `v2/index.md:424` (figure description) and `v2/index.md:512-528` | "The numbered steps are listed as text below the diagram."; the list has ten steps and the figure numbers 1 to 10. |
| R19 | The agent asks the Router for a quote, or requests the Router's x402 entry for that route. | FOUND | `v2/index.md:512` (step 1) | Identical. |
| R20 | The Router reads the upstream Provider's 402, to learn what the API costs. | FOUND | `v2/index.md:513` (step 2) | Identical. |
| R21 | It checks that offer again before the inbound settlement, and once more before it pays. | FOUND | `v2/index.md:513-514` (step 2) | Identical. |
| R22 | The Router asks the Coordinator for an order and gets a per-order address. | FOUND | `v2/index.md:515` (step 3) | Identical. |
| R23 | The Router makes its offer to the agent: zUSDC, the amount, and `payTo` set to that address. | FOUND | `v2/index.md:516` (step 4) | Identical. |
| R24 | No funds move yet. | FOUND | `v2/index.md:516` (step 4) | Identical. |
| R25 | With the human's approval, the client signs one EIP-3009 authorization, and the agent sends the purchase. | FOUND | `v2/index.md:517` (step 5) | Identical. |
| R26 | Approval is the buyer's side: the MCP flow asks for it | FOUND | `v2/index.md:518` (step 5) | Identical. |
| R27 | and the standard x402 entry has no approval step on the Router's side. | FOUND | `v2/index.md:518-519` (step 5) | Identical. |
| R28 | The Router has the Coordinator verify the authorization and bind the order to it. | FOUND | `v2/index.md:520` (step 6) | Identical. |
| R29 | The Router submits the authorization to SubEtha's settle facilitator, once. | FOUND | `v2/index.md:521` (step 7) | Identical. |
| R30 | The settle facilitator broadcasts it and pays the gas. | FOUND | `v2/index.md:521-522` (step 7) | Identical. |
| R31 | The Router asks the Coordinator to reconcile and then for the release | FOUND | `v2/index.md:523` (step 8) | Identical. |
| R32 | the Coordinator re-validates the mined receipt and grants it. | FOUND | `v2/index.md:523-524` (step 8) | Identical. |
| R33 | The Router checks the upstream offer again and, if it still matches, pays the upstream Provider's own x402 price in USDC. | FOUND | `v2/index.md:525-526` (step 9) | Identical. |
| R34 | The upstream Provider returns the data. | FOUND | `v2/index.md:526` (step 9) | Identical. |
| R35 | The Router records the result, reports completion to the Coordinator, and returns the data to the agent. | FOUND | `v2/index.md:527` (step 10) | Identical. |
| R36 | A failed completion report does not undo the recorded result. | FOUND | `v2/index.md:527-528` (step 10) | Identical. |
| R37 | The inbound payment goes through the same order, verification, binding, submission, reconciliation and release stages as a Provider's purchase above. | FOUND | `v2/index.md:530-531` | Identical. |
| R38 | The difference is the order of the work: the Router buys the upstream resource only after the release, whereas a Provider's own handler runs before settlement. | FOUND | `v2/index.md:531-532` | Identical. |
| R39 | Step 9 is a second payment. | FOUND | `v2/index.md:532-533` | Identical. |
| R40 | If the upstream offer changed or the upstream Provider refuses, the buyer's inbound payment has already settled | FOUND | `v2/index.md:533-534` | Identical. |
| R41 | and the Router reports that the payment was made and the data is unavailable. | FOUND | `v2/index.md:534` | Identical. |
| R42 | Per the Router's own documentation, an outcome other than "delivered" does not prove that nothing was paid. | FOUND | `v2/index.md:534-535` | Identical. |

## FAQ

The listed parts of the answers at LP lines 219, 221, 223, 225 and 227.

| # | Landing-page statement | Status | Docs location | Docs wording, or what differs |
|---|---|---|---|---|
| Q1 | (219) and the Provider and facilitator processes are not designed for browser embedding | PARTIAL | `v2/providers.md:60-61` ("Requirements") | Docs say "Provider and Coordinator processes are not designed for browser embedding." The Docs name the Coordinator, not "facilitator processes"; nothing in the Docs says this of a facilitator (settle facilitator or an x402 facilitator). |
| Q2 | (221) EIP-3009 verifies ECDSA only | FOUND | `v2/buyers.md:32` ("Get test zUSDC") | "Smart-contract wallets cannot pay; EIP-3009 verifies ECDSA only." |
| Q3 | (221) [a little Base Sepolia ETH] for the mint, approve and wrap transactions | FOUND | `v2/buyers.md:33`; `v2/buyers.md:122-123` ("Who pays gas") | "for three public transactions: mint test USDC, approve, and wrap" |
| Q4 | (221) [test zUSDC] obtained by wrapping test USDC | FOUND | `v2/buyers.md:34-35` | "**Test zUSDC**, obtained in three public steps: get test USDC ..., approve ..., then wrap it" |
| Q5 | (221) a signed authorization stays usable on chain until its `validBefore` | FOUND | `v2/buyers.md:104` ("Do not sign twice") | "A signed authorization remains usable on chain until its `validBefore`." |
| Q6 | (221) and a refusal is not a revocation. | FOUND | `v2/buyers.md:106` | "A refusal or timeout is not revocation and not proof that nothing was broadcast." |
| Q7 | (223) The SubEtha Router is a separate product with its own page | FOUND | `v2/index.md:349` ("SubEtha and the Router") | "The SubEtha Router is a separate product with its own page" |
| Q8 | (223) an MCP server that lets an agent pay on one testnet rail and reach a paid API on another, testnet-only and unaudited. | FOUND | `v2/index.md:350-351` | "per that page, an MCP server that lets an agent pay on one testnet rail and reach a paid API on another, testnet-only and unaudited" (Docs add the attribution "per that page") |
| Q9 | (223) The Provider-side path on this page is not the Router | FOUND | `v2/index.md:351-352` | "The Provider-side path described on this page is not the Router." |
| Q10 | (223) and nothing here establishes privacy properties for purchases made through the Router. | FOUND | `v2/index.md:540`; `start-here/index.md:132` | "Nothing on these pages establishes privacy properties for purchases made through the Router" |
| Q11 | (223) Router deployment records document one capped SubEtha v2 demonstration route on the hosted testnet, enabled on 2026-11-21 | FOUND | `v2/index.md:354-355`; `v2/status.md:152-153` | "Router deployment records document one capped SubEtha v2 demonstration route on the hosted testnet, enabled on 2026-11-21" |
| Q12 | (223) it is described under SubEtha and the Router on this page. | FOUND | `v2/status.md:154-155` ("Router"); the section itself at `v2/index.md:347` | "see SubEtha and the Router" |
| Q13 | (223) That route is outside the verification scope of the documented Provider path | FOUND | `v2/index.md:544`; `v2/status.md:153-154` | "This route is outside the verification scope of the documented Provider path" |
| Q14 | (223) and no further integration or roadmap promise is made. | FOUND | `v2/index.md:544-545`; `v2/status.md:154` | "no further integration or roadmap promise is made" |
| Q15 | (225) SubEtha's own code is Apache-2.0 | FOUND | `v2/providers.md:290` ("Source access and licence") | "SubEtha-authored code is Apache-2.0." |
| Q16 | (225) the zERC20 v2 SDKs are installed from npm under their own terms | FOUND | `v2/providers.md:290-291` | Identical. |
| Q17 | (225) the repository grants no commercial-use rights, public-hosting rights ... for any zERC20 component. | PARTIAL | `v2/providers.md:291-292`; `v2/status.md:145-146` | Same difference as F64: Docs say rights "are governed by their own licences"; no Docs sentence denies commercial-use or public-hosting rights. |
| Q18 | (225) the repository grants no ... official status for any zERC20 component. | FOUND | `v2/providers.md:292` | "The repository grants no official status for any zERC20 component." |
| Q19 | (227) The Provider packages are published | FOUND | `v2/status.md:126-128` ("Packages and licence") | "is installed from the npm registry at exactly those versions. 0.5.0 and 0.3.0 (on the registry since 2026-11-29)" |
| Q20 | (227) the source repository is not. | FOUND | `v2/providers.md:281-282` | "source access is an authorized checkout of the private repository" |
| Q21 | (227) The v2 Provider extension (`@subetha/provider` 0.5.0), `@subetha/x402-scheme` 0.2.0 and the Provider tools are installed from the npm registry at exact versions. | FOUND | `v2/providers.md:273-275` | "That version, with `@subetha/x402-scheme` 0.2.0 and the Provider tools `@subetha/provider-tools` 0.3.0, is installed from the npm registry at exactly those versions." |
| Q22 | (227) The repository is private | FOUND | `v2/providers.md:282`; `v2/status.md:133` | "the private repository" |
| Q23 | (227) the v2 facilitator and adapter are private workspace packages | FOUND | `v2/providers.md:281` | "The v2 facilitator and adapter are private workspace packages" |
| Q24 | (227) and source access is an authorized checkout provided to design partners on request. | FOUND | `v2/providers.md:281-282` | "source access is an authorized checkout of the private repository, provided to design partners on request" |

---

## To carry into the Docs

Every PARTIAL and MISSING statement, with the Docs page and section where it would naturally belong.

| # | Status | Statement | What the Docs lack | Natural place in the Docs |
|---|---|---|---|---|
| H4 | PARTIAL | Not production. | A flat statement that the offering is not production. The Docs say only that production-use permission is not established and that the offering is testnet design-partner work. | `v2/status.md`, section "Plan, not status" (or the page intro); also fits `v2/index.md`, the intro paragraph that begins "SubEtha v2 is offered as testnet design-partner work". |
| O1 | PARTIAL | Hosted testnet configuration: the successful path of one purchase. | The purchase sequence is labelled as the Coordinator "as the product repository describes it since 2026-11-22", not as the hosted testnet configuration. Either the Docs say the nine steps are the hosted testnet configuration, or the landing-page label was the stronger claim and is dropped. | `v2/index.md`, section "How a purchase works" (the figure caption and the "Configuration shown" paragraph after the nine steps). |
| F64, S64, Q17 | PARTIAL | The repository grants no commercial-use rights and no public-hosting rights for any zERC20 component. | The two denials. The Docs keep only "no official status" and say rights "are governed by their own licences". | `v2/providers.md`, section "Source access and licence", and the matching paragraph of `v2/status.md`, section "Packages and licence" (the same paragraph is also on `v2/providers/register.md`, section "Get the tools"). |
| S2 | MISSING | [Read from the repository's records] as of 2026-11-13. | A reading date of 2026-11-13. This is the landing page's own review date; the Docs state their own (reviewed 2026-11-16, later re-reads). It may not need carrying at all once the landing page no longer reproduces the records. | If carried: `v2/status.md`, the review footer at the end of the page. |
| S3 | MISSING | The settlement entries were re-read on 2026-11-28. | A re-read on 2026-11-28. The Docs record 2026-11-28 as a wording change with the pin unchanged. Same remark as S2: this is the landing page's own review date. | If carried: `v2/status.md`, the review footer at the end of the page. |
| S8 | PARTIAL | [T9] One payment by the unmodified official client. | The word "official" in the 2026-10-31 record row. | `v2/status.md`, section "Records", row 2026-10-31. |
| S9 | PARTIAL | [T9] body delivered on the re-validated mined receipt. | The word "re-validated" in the 2026-10-31 record row. | `v2/status.md`, section "Records", row 2026-10-31. |
| S27 | MISSING | The quickstart [also] describes new-order creation as serialized, about 9 s per order. | The attribution to the quickstart; the Docs cite the measurement of 2026-11-08 only. | `v2/status.md`, section "Records", row 2026-11-08. |
| S44 | PARTIAL | Merchant-side private mint and spendability were not observed in the documented runs. | The Docs limit "not observed" to the Sepolia runs T9 and T10-H and say "does not establish" for the hosted record. A statement covering all documented runs is not in the Docs. | `v2/status.md`, section "Verification limits" (same bullet in `v2/providers.md`, section "Limits"). |
| S47 | PARTIAL | The prerequisites for mainnet remain open. | A general sentence. The Docs list gates C1, C2 and C12 as open and C3 as resolved on 2026-11-22, so "the prerequisites remain open" without exception is not what the Docs say. | `v2/status.md`, section "Plan, not status". |
| Q1 | PARTIAL | The Provider and facilitator processes are not designed for browser embedding. | The Docs say "Provider and Coordinator processes". Nothing is said of a facilitator process. If the landing page meant the service now called the Coordinator, the Docs already cover it and nothing needs carrying. | `v2/providers.md`, section "Requirements". |
