# Public site files: 404, robots, sitemap, security.txt (2026-11-30)

## Requirement

On 2026-11-30 the deployed site answered every path with the landing page and status 200: the robots file, the
sitemap, the security contact file, the terms and privacy paths, and any path that does not exist. There was no
real file behind any of them and no 404.

Add the four files a public site is expected to answer for, without loosening the publication boundary:

- `404.html`: a short page in the landing page's look.
- `robots.txt`: allow everything, name the sitemap.
- `sitemap.xml`: the two pages that exist, the root and the Router page.
- `.well-known/security.txt`: RFC 9116, the same contact address as the Router's security policy.

Out of scope: wording of `index.html`, terms and privacy pages (legal decision pending), OG image and Twitter card
(reported as a separate proposal), merge.

## Design

Cloudflare Pages, as documented (serving pages, redirects, preview deployments; read 2026-11-30):

- With no top-level `404.html`, a request that matches no asset falls back to the root `index.html` with 200.
  With one, Pages answers 404 with the closest `404.html`, looking up the directory tree.
- Redirect rules are followed whether or not an asset matches. So the 302 rules of `_redirects` keep working, and
  the internal files stay behind them.
- HTML is served without its extension, and a directory index at the directory path with a trailing slash.
- Preview deployments carry a noindex response header.
- Not stated in the documentation and therefore measured on the preview deployment: delivery of a dot directory,
  the content types of the text and XML files, the Router paths, and the 302 rules next to a 404 page.

Consequences for the files:

- `404.html` is served at any path depth, so every reference in it is root-absolute or https. It has no script, no
  in-page anchor, no mail-client link, and asks not to be indexed. It shows English and Japanese together; the
  language switch of the landing page is script-driven and is not needed for two sentences.
- The language anchors of the landing page are resolved in the browser and never reach the server; nothing changes.
- The mobile contract (`check-mobile-layout.py`) covers the two real pages and is not touched. The 404 page carries
  its own small responsive rules and does not load the mobile stylesheet or script.
- The no-mail-client-link rule is about pages. The security contact file must give a URI (RFC 9116), so it uses the
  mail scheme there; it is a machine-readable address, not a link.

Guard (`scripts/check-private-source-links.py`):

- `SITE_ROOT_FILES` lists the four files one by one; `is_site_file()` admits exactly those names. No pattern.
- The four files are mandatory: missing, untracked or hidden behind a redirect rule fails.
- A contract per file: robots is exactly three directives; the sitemap is a urlset with exactly the two URLs, one
  loc each, no attributes, no stray text; the security file has exactly four fields, a fixed-width UTC Expires in
  the future and at most 366 days ahead; the 404 page as described above, with reference forms the check does not
  resolve refused outright (srcset, inline style, CSS url and import, backslash, dot segments, percent escapes,
  duplicate attributes, the redirects configuration file as a target).
- Self-test in `--fixtures`: the four names in, twelve lookalike names out, 4 passing and 39 failing contract cases
  on synthetic content.

Time-based check: once Expires has passed, the served check fails, in CI too, on any pull request. That is on
purpose (an expired security contact file is a defect), and it has a cost: the failure appears on whatever change
comes next, and nothing runs on the expiry date itself because the workflow has no schedule. Renew before
2027-11-01.

## Verification (local, 2026-11-30)

| Check | Result |
|---|---|
| `check-private-source-links.py` | `PRIVATE_SOURCE_LINKS_OK` (20 files), `ARCHIVE_REDIRECT_CONFIG_OK`, `PUBLIC_FILES_OK` (Expires in 336 days), `ROOT_CONTRACT_OK` |
| `check-private-source-links.py --fixtures` | `PUBLIC_FILE_FIXTURES_OK`, `BINARY_CLASSIFICATION_OK`, `OUTPUT_FIXTURES_OK` (36 negative, 18 categories, 3 positive) |
| `check-private-source-links.py --repo` | `REPO_OUTPUT_OK` |
| `check-claims.py --fixtures` | `CLAIMS_FIXTURES_OK` (78 fixtures) |
| `check-claims.py` | `CLAIMS_OK` (9 rules, 19 trigger occurrences, no new exception) |
| `check-router.py` | `ROUTER_STRUCTURE_OK` |
| `check-mobile-layout.py` | `MOBILE_CONTRACT_OK` |
| `check-mobile-scope.py` | `MOBILE_SCOPE_FIXTURES_OK` |
| `check-private-source-links.py --list` | exit 0; the four files list only the site's own URLs, the docs link, the font hosts and the sitemap namespace |
| CI inline HTML marker block, credential scan | `HTML_PARSE_OK`, `CREDENTIAL_SCAN_OK` |

Deployed behaviour is measured on the preview deployment and recorded in the pull request.

## Independent review

Codex CLI, model `gpt-6-astra`, read-only sandbox, four rounds on the staged diff.

1. Round 1, changes requested: a second loc in a sitemap entry passed; a loose Expires timestamp passed; dot
   segments in a 404 reference passed; srcset and CSS references were not looked at; noindex matched as a substring;
   a parser error was matched by class name; the README called the redirects file a served file. All fixed.
2. Round 2, changes requested: a CSS escape could spell a reference past the check; content inside loc was not
   checked; the redirects file was accepted as a reference target; "within a year" was imprecise. All fixed.
3. Round 3, changes requested: a duplicated attribute passed, because the page parser keeps the last one and a
   browser the first. Fixed.
4. Round 4: `LGTM`.

In every round the reviewer found no widening of the inventory and no defect in the four files themselves.
