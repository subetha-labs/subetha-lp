# SubEtha LP — Design Notes

Status: v2 content on the v4 visual design (2026-11-13); names, settlement path and diagrams updated on 2026-11-28
(see "Revision of 2026-11-28"). The V1-era archive page was removed on 2026-11-14 (its
old URLs still redirect to `/`). The visual system is unchanged; this revision replaces what the page says.

## Why the rewrite

The page described the first PoC (permit mode, proof-gated mint, a participant-scoped payment history). The product
that exists today is SubEtha v2: standard x402 v2 `exact` on the wire, zUSDC paid to a per-order address from the
zERC20 v2 point of sale, delivery on the re-validated mined receipt, recovery without a second payment, and a hosted
multi-Provider testnet configuration since 2026-11-09. Every section was rewritten against that evidence.

## Design direction (unchanged)

Editorial paper background, ink typography, rules and asymmetric layouts; cards only for real objects (the public
ledger reading, timeline rows); restrained motion with a reduced-motion path. No new dependencies, image files or
fonts. Diagrams are inline SVG in the page (owner request, 2026-11-28): no file, no script, styled by the page's
own palette, each inside a focusable box that scrolls on its own on a narrow screen.

## Content rules

- Headline and subline are fixed sentences; every qualifier in the subline must survive editing.
- Order: buyer value → Provider value (labelled hypothesis) → mechanism → who sees what → what you need →
  dated records → contact.
- Names (since 2026-11-27): the multi-Provider service is the SubEtha Coordinator; a facilitator, in the x402
  sense, broadcasts and pays the gas (SubEtha's settle facilitator, or one the Provider chooses); the single-merchant
  daemon that does both jobs is the standalone facilitator. Package names and messages keep the old word.
- Two configurations exist: the hosted testnet (a Coordinator with a facilitator) and the self-run standalone
  facilitator. Every flow, row and diagram names its configuration ("hosted testnet (since 2026-11-09)" or
  "self-run"); they never share a sentence.
- What is public stays public in the copy: payer, amount, token, per-order address, time. The claimed property is
  the direct public link between a per-order `payTo` and the merchant's shielded funds, always with "not
  independently quantified" and "correlation remains".
- Dates are part of the status: 2026-10-31 and 2026-11-01 (public Sepolia runs), 2026-11-09 (hosted switchover),
  2026-11-08 (serialized-order measurement). Mainnet is a plan, not a status.
- No hosted hostnames, paths, URL templates, asset addresses, prices, probe amounts, token or header values, or
  runbook commands with connection details. Registration is described by role. Since 2026-11-28 (owner decision): the Provider
  packages are stated as installed from the npm registry at exact versions, with "no npm provenance attestation"
  and the integrity check next to them; the page shows no install command and no unversioned availability claim.
  Access to the source repository is "provided to design partners on request". (Until 2026-11-28 the page said
  there was no v2 npm package, which was true on 2026-11-13.)
- The Router is a separate product. Until 2026-11-28 the rule was "one FAQ entry, nothing more". By owner request
  (2026-11-28) the page has a section, "SubEtha and the Router", with two diagrams: it describes, from dated
  deployment records, the one capped demonstration route on which the Router's inbound leg is a SubEtha v2 payment.
  The section always carries its limits (one route, testnet, no privacy property established for Router purchases,
  no further integration or roadmap promise), says "on that route" and never that the Router is built on SubEtha v2
  in general, and states no present-tense availability. The Router page itself is unchanged.

## Guards

- `scripts/check-claims.py`: assertion-level claims guard (EN/JA). Trigger patterns for anonymity, untraceability,
  unqualified unlinkability, hidden amounts, "fully private", trustlessness, production readiness, current mainnet
  support and npm availability of the v2 extension. Each occurrence needs one exception naming the rule, the
  complete sentence and an eligible reason; exceptions are rejected when the sentence affirms the property, contains
  a reversing frame, or is split from the rest of its sentence by a formatting boundary. Fixtures in `tests/claims/`.
- `scripts/check-private-source-links.py`: served inventory derived from `_redirects` (fail-closed), exact expected
  redirect rules, the v2 page contract (ids, headline, subline qualifiers, configuration captions, Docs v2 links, no
  V1 wording), D3 shape rules plus a digest denylist, D4 private-repository links (since 2026-11-14 no tracked file
  carries a real private repository link; the mobile-scope fixture uses the synthetic `fixture-org/private-fixture`
  entry, count-fixed at one occurrence, and the `--repo` pass rejects any exception naming a real repository), and a
  `--repo` pass over the whole repository. Fixtures in `tests/output/`.
- `scripts/check-router.py`: unchanged. `scripts/check-mobile-layout.py`: since 2026-11-28 a diagram may scroll inside
  its own `.dgbox`, like a code box; the box itself and the page are still checked. `scripts/check-mobile-scope.py`: the
  private-link rejection fixture uses the synthetic entry (2026-11-14); the stale protected-file name of the deleted
  V1 archive was replaced by `DESIGN_NOTES.md`.
- Bounded mobile task scope (`check-router.py --scope mobile --base`): CI applies it only to pull requests whose head
  branch starts with `mobile/` (owner decision 2026-11-14). Before that, any change to `assets/mobile.css`,
  `assets/mobile-nav.js`, `scripts/check-mobile-layout.py` or `scripts/check-mobile-scope.py` routed the PR into the
  gate, which rejects every non-mobile change, so a fixture or checker edit in an ordinary PR could not pass CI.
  On other branches CI reports whether mobile files changed and reviews them as ordinary changes; the mobile layout
  contract and the scope fixtures still run on every PR and on pushes to `main`.

## Revision of 2026-11-28

- Wording: "facilitator" for the multi-Provider service became "SubEtha Coordinator"; the settlement text follows
  the removal of the relay (2026-11-22) and the settle facilitator (2026-11-25), with one dated row under "Where it
  stands". The status intro says which entries were re-read.
- New blocks in "How it works": the parts (a component diagram and one paragraph per part) and one purchase (a
  sequence diagram and its nine steps). New section 06, "SubEtha and the Router" (a component diagram, a sequence
  diagram with ten steps, the limits). FAQ and Contact are now 07 and 08.
- Package and source statements (second change of the day, owner decision): "For Providers", "Where it stands"
  and the FAQ now follow the docs site's "Source access and licence": `@subetha/provider` 0.4.0,
  `@subetha/x402-scheme` 0.2.0 and `@subetha/provider-tools` 0.2.0 from the npm registry at exact versions. The
  claims guard's `npm-v2` rule is unchanged. It matches a few patterns only (install commands, "available on npm",
  "npm package" near "v2"); it does not check that a statement about npm carries its qualifications. Those are held
  by the page contract, which now pins the exact-version, no-provenance and integrity-check sentences in both
  languages, and by review.
- Guards: the page contract pins the new ids and sentences; the mobile check lets a diagram scroll inside `.dgbox`.

## Revision of 2026-11-29

The package statements follow the kit release published that day: `@subetha/provider` 0.5.0 and
`@subetha/provider-tools` 0.3.0, with `@subetha/x402-scheme` 0.2.0 unchanged. "Source and licence" also says, in
both languages, that 0.5.0 settles as 0.4.0 does and that the two versions add the names `coordinator`
and `--coordinator-url` for the Coordinator's address, with the old names still working. The sentence "this default
needs the Provider extension 0.4.0 or later" under "How it works" stays as it is. The status intro dates the
package entries 2026-11-29. No layout, structural markup or guard change.

## Language parity

EN and JA carry the same sections, rows, dates and links. The EN tree is the static default. The language switch
updates `<html lang>`, the title, `aria-pressed` and the persisted preference.

## Verification gates

- Static HTML parse and v2 marker checks; all guards above
- Real browser desktop/mobile render (390 px and 1280 px), EN/JA toggle, anchor integrity, FAQ, copy CTA
- Console output, asset paths, horizontal overflow, reduced-motion path
- Post-merge: redirected paths (`README.md`, `scripts/`, `.github/`, `.claude_workflow/`, `tests/`) answer 302 to `/`

Publication, push to `main`, deploy and external claims remain human-review gates.
