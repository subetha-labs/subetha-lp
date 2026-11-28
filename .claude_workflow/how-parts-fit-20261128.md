# How the parts fit together — design and verification note (2026-11-28)

Branch `docs/lp-how-parts-fit-20261128` (base `main` @ `acc75d6`). This note contains no internal endpoint, address,
path template, price, credential or private repository link. Raw logs, screenshots, the build scripts and the review
transcripts are local-only and not committed.

## 1. Request and decisions

Owner request (2026-11-28): the relation between the AI agent's x402 client, the API Provider, the SubEtha extension
in the Provider, the SubEtha Coordinator and the facilitator has become hard to follow; add an easy component diagram
and a sequence diagram with a short explanation, and the same for how SubEtha v2 relates to the SubEtha Router.

- The request changes two rules of `DESIGN_NOTES.md`: "The Router: one FAQ entry, nothing more" and "No new
  images". Both are rewritten there with the date. Diagrams are inline SVG: no file, script, dependency or font.
- The content of the four diagrams and their steps is the content specification reviewed for the docs site on the
  same day; the page uses the same statements, with shorter labels where the page font is wider.
- The page still called the multi-Provider service "the facilitator" and described the relay that was removed on
  2026-11-22. That wording is brought to the current names and settlement path, with one dated row under "Where it
  stands".
- Out of scope, on purpose: the package and source statements ("source 0.2.0, unpublished", "no v2 package on npm").
  They are behind the product. Each of the three places now ends with a dated qualification. A proper revision
  needs its own change, because the claims guard has a rule on npm availability.

## 2. What changed

- `index.html`, EN and JA trees alike:
  - "How it works": step 05 and the text diagram follow the current path (the Provider hands the authorization to a
    facilitator; the Coordinator re-validates). New blocks `#parts` (component diagram, one paragraph per part) and
    `#purchase` (sequence diagram, nine steps).
  - New section 06 `#router-relation`: the relation on one capped demonstration route, from dated deployment
    records; a component diagram; a sequence diagram with ten steps; what it does not say. FAQ and Contact are 07
    and 08.
  - "Who sees what", "For Providers", "Where it stands", FAQ: "facilitator" for the multi-Provider service is
    "SubEtha Coordinator"; the self-run row is the "standalone facilitator"; the hosted row on settlement is
    rewritten; the Router FAQ answer points to the new section.
- `scripts/check-private-source-links.py`: the page contract pins the new ids and sentences (the limits of the
  Router section among them). `scripts/check-mobile-layout.py`: a diagram may scroll inside its `.dgbox`.
- `DESIGN_NOTES.md`, `README.md`: the rules and the page structure.
- `router/` is unchanged.

## 3. Checks (all green)

| step | result |
|---|---|
| `check-private-source-links.py`, `--fixtures`, `--repo` | `PRIVATE_SOURCE_LINKS_OK`, `ROOT_CONTRACT_OK`, `OUTPUT_FIXTURES_OK`, `REPO_OUTPUT_OK` |
| `check-claims.py --fixtures`, `check-claims.py` | `CLAIMS_FIXTURES_OK` 78; `CLAIMS_OK` 9 rules, 19 trigger occurrences (no new exception) |
| `check-router.py`, `check-mobile-layout.py`, `check-mobile-scope.py` | `ROUTER_STRUCTURE_OK`, `MOBILE_CONTRACT_OK`, `MOBILE_SCOPE_FIXTURES_OK` |
| the `validate.yml` Python block and credential grep | `HTML_PARSE_OK`, `CREDENTIAL_SCAN_OK` |

One thing the output guard taught: it reads attribute values as text, so a coordinate followed by a token name read
as a price. In the SVG the `class` attribute therefore comes last on every `text` element.

## 4. Browser pass (headless Chrome, local `python3 -m http.server`)

EN and JA at 1280, 1100 and 390 px, 186 checks, all pass: the language switch; four diagram blocks visible; no
duplicate id; every fragment link resolves; the page does not scroll horizontally; each diagram box is a focusable,
labelled region and its SVG carries a description; smallest SVG text 12 px; text contrast at least 7, muted text at
least 4.5; no text outside the drawing or its box; at 1280 and 1100 px each figure fits its box, at 390 px it
scrolls inside its own box. Screenshots of all 24 views were made; the writer looked at the EN and JA sets at
1280 px and at samples at 390 px.

Not done: Firefox, Safari, a screen reader, the optional Playwright mode of the mobile checker.

## 5. Independent review

Codex CLI (`gpt-6-astra`, read-only), three rounds on the working tree against the content specification, the docs
site text and the product repository: REVISE (six findings: the text diagram still implied the relay; the 0.4.0
requirement; two shortened labels; one Japanese sentence; the configuration of the purchase diagram; one line of the
design notes), REVISE (the 0.4.0 sentence was too broad), LGTM.

## 6. Limits

- The Router facts come from the Router's deployment records and the product's operations notes; they are dated
  records, not an availability check. Publishing them on this page is a new public statement: owner decision at
  merge.
- A merge publishes the page (Cloudflare Pages). No deployment was made or tested.

## 7. Second change of the day: package and source statements (owner decision, 2026-11-28)

Branch `docs/lp-package-statements-20261128`, stacked on the change above. "For Providers" (intro, registration,
"Source and licence"), "Where it stands" ("Packages and licence") and the FAQ ("Is the source public?") now follow
the docs site's "Source access and licence": `@subetha/provider` 0.4.0, `@subetha/x402-scheme` 0.2.0 and
`@subetha/provider-tools` 0.2.0, installed from the npm registry at exact versions; no npm provenance attestation;
every copy checked against the integrity values in the registration guide; the repository stays private. The dated
qualification added in section 2 is removed again, because the statements themselves are now current.

The page contract pins the exact-version, no-provenance, integrity-check and private-repository sentences in both
languages. The claims guard's `npm-v2` rule is unchanged; it covers a few patterns only, as `DESIGN_NOTES.md` says.

Checks: all checkers and fixtures green. Review: Codex CLI (`gpt-6-astra`), REVISE (the note overstated what the
guard rule protects) then LGTM. No browser pass was repeated: text only, no layout or markup change.
