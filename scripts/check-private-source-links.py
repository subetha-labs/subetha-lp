#!/usr/bin/env python3
"""Offline public-output guard: served inventory, redirect boundary, v2 page contract, public-file contract, D3 shapes, D4 links.

    python3 -B scripts/check-private-source-links.py            # served inventory, mandatory files, public-file contract
    python3 -B scripts/check-private-source-links.py --repo     # D3/D4 over every tracked text file
    python3 -B scripts/check-private-source-links.py --fixtures # self-test: site-root boundary, public-file contracts, tests/contract, tests/output/fail-*
    python3 -B scripts/check-private-source-links.py --list     # URLs, commands, amounts and NAME= tokens for review

Known hosted hostnames, paths, path templates, credential names and runbook script names are matched by SHA-256
digest only; this public file never spells them out. Shape rules (hosts under the company domain, facilitator-style
route segments, URL placeholders, faucet URLs, 40-hex addresses, authorization values, amounts) are literal.
"""
import argparse
import base64
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
DOCS_V2 = 'https://docs.subethalabs.com/v2/'
PROVIDERS_URL = DOCS_V2 + 'providers/'
STATUS_URL = DOCS_V2 + 'status/'
REGISTER_URL = DOCS_V2 + 'providers/register/'
HOW_URL = DOCS_V2 + 'how-it-works/'
PURCHASE_URL = DOCS_V2 + 'purchase/'
BUYERS_URL = DOCS_V2 + 'buyers/'
ROUTER_DOCS = DOCS_V2 + 'router/'
ROUTER_PAGE = '/router/'
PRIVATE_REPOS = {
    ('peaceandwhisky', 'subetha'),
    ('peaceandwhisky', 'subetha-router'),
    ('subetha-labs', 'subetha-router'),
    ('subetha-labs', 'subetha-protocol'),
    ('fixture-org', 'private-fixture'),          # synthetic entry used only by fixtures (tests/output, check-mobile-scope.py)
}
# Count-fixed exceptions, identified by the PRIVATE_REPOS entry, never by writing a URL. Since 2026-11-14 no tracked
# file carries a real private repository link: the last one (a fixture string in scripts/check-mobile-scope.py) was
# replaced by the synthetic entry, which stays count-fixed. run_repo() rejects any exception naming a real repository.
PRIVATE_LINK_EXCEPTIONS = {
    'scripts/check-mobile-scope.py': (('fixture-org', 'private-fixture'), 1, 'synthetic fixture string for the private-link rejection case'),
    # fixture-only entries (synthetic repository) proving that fewer or more occurrences than declared fail
    'pass-privatelink-count.html': (('fixture-org', 'private-fixture'), 2, 'fixture'),
    'fail-privatelink-count-fewer.html': (('fixture-org', 'private-fixture'), 2, 'fixture'),
    'fail-privatelink-count-more.html': (('fixture-org', 'private-fixture'), 2, 'fixture'),
}
# Third-party test-network faucet links of the Router product (outside D3, spec rev 4), per file, URL and count.
FAUCET_EXCEPTIONS = {
    'router/llms.txt': {'https://faucet.circle.com': 4,
                        'https://docs.tempo.xyz/docs/quickstart/faucet': 1,
                        'https://faucet.solana.com': 1},
    'pass-faucet-count.txt': {'https://faucet.example.test/claim': 2},
    'fail-faucet-count-fewer.txt': {'https://faucet.example.test/claim': 2},
    'fail-faucet-count-more.txt': {'https://faucet.example.test/claim': 2},
    # This file names the same three public URLs once each (the table above); the repository-wide pass sees them.
    'scripts/check-private-source-links.py': {'https://faucet.circle.com': 2,
                                              'https://docs.tempo.xyz/docs/quickstart/faucet': 2,
                                              'https://faucet.solana.com': 2,
                                              'https://faucet.example.test/claim': 4},
}
PUBLIC_HOSTS = {'subethalabs.com', 'www.subethalabs.com', 'docs.subethalabs.com', 'router.subethalabs.com',
                'provider-x402.subethalabs.com', 'provider-mpp.subethalabs.com',
                'provider-x402-sol.subethalabs.com'}   # exact hostnames only; the three demo providers are already public on /router/
COMPANY_DOMAIN = 'subethalabs.com'
ROUTE_SEGMENTS = {'verify', 'settle', 'supported', 'orders'}
# SHA-256 digests of lower-cased prohibited tokens (hostnames and labels, paths and segments, templates,
# credential names, runbook script names, asset addresses) plus synthetic fixture-only tokens.
DENY_DIGESTS = set('''
00d84e88fcad934bd259eecb588b00aa51c01024cc1ad83e62a3b09c31c3d772 0d93e2e9eaa27527e259aa216a010e47b9ed42e1512d2c45616ea66797253ab6
0e5f297c29387580682645d1cd6b72944929a92b2ba3a6448c198803aff3f1c5 1f4166afa21cce3af79635c3df81d282117343e929c1c76cfdc084f3c2a56c18
20b568062e9c513c9ccd8aa69ddc4cd0fffd212f5aed42df8181911b48fca140 2875e41d887efa2da4275172d850190148311f3df5f32debfcb54ab85bd0c729
333c7ca227074541125bc71015d62387afdbf0aa9ab9e2b6a117f9df7dae5f25 35415c64bb38f5259a4b912e9657841d55eeb0cd32faa96071f2f9b6f7fe4f01
434d03bdfb184235e66abd4661c74a498558f77ae2fabc78d9efdc36ebbe294e 459e6425eed7c513d084c2c8ccb1b13f4439adb265fba94954ea619f3ae010ca
48ec97059444d2e369c6f13126d5bba0ddbc81bfc59fc9ae2ef70c3144e234da 4c04f2ae7f8058fa32e848ae096687702834207f9f06fb7a5a032af1272eab34
4f1bd724ec45e6eded653d7415447a707e7b5ef58f12a01e226342fbf1ee2b49 6a064a8759a25430eb3f46f6968dd68d207a5dd03faadc58e58bf0b4e8a044df
6a6890d6bbc7276c90cee42854445d9a0149098840ab418943fcfb882051ba1b 7b5d2c02d678a94ac8605395d05fae0c1d3f78f84fe928540a9e34de2da11d9c
877f04849e1971cb3f5da9a55437cb283f009a544fb54be97863a6497ccebf1b 8d8d9e33792b62e46e4e44422fe4b6d22234854c3c4b5ccbbb4f71e60680d170
9614c66078398adb542d42f10928e6270a92683e60452d6124767f0b4da25853 9a2c277fcef9606563e191a11ad3942cd3e5773af9a2aca1f140c06c9eaf7179
9bb1e6b395f4e6c99a5d70e4b01f9c48eed0b82bd9d7c91f449674be151f49ed a3b22246e9ecbb73006e5ec2c9a49830986b32e5fce2cd3e89dfa245e44159ce
a5f46460e907939b6bff6ba041f082ad9f58d94871cec09e912a7328de372ad3 aa82e5d92b833ac1072dfaa763f8123c8eec9ca28560a8004048539e6e76d59e
ade9fff73ccdfd0f9de8d7021e8f3461389925d284d71508fdfdb71fb568fc23 
b81b13675932352159d367f556e1817748416dfc8a67a7fe3b4c10bfa067c0c2 cfa085fc8de6eccbb94286cb7fec8bd1221ce074f07b4afe27a1a4cd7362e9a2
d5402a4758a81e49259c6c8f65b879bb0aa8985b3fff39e9a199d34bb86c0736 d951bc1be10714a7792e1ac99cb4fb08b8c5fd7aa6e641a4c76211ed1755a945
dae4f4d69fda149c639bb7d424c8eb88a23bbcd835d52720d95053f6b71a68bc dbdcbc19524065ea842235cfb00006f13f6319aba48d549436951d92c4a28e98
e0f2ef3367d341942d6369fe6ec8e85f4e6cf2305cbb63db8f27b07493442818 e81508453204821f897de8f19e8e57dcbcee27a1e1d50239c0891cf1446e1038
15e565e9cc2b3f317ed89495ae2b5435b9e19421f7d1e3efcf31163ee4da2c56 062e0914e679afa4736380510a678be0f96b336beaaecc3d028f66d9e08f9bd6 abf87c0d0b0e2148deab364b6e364cfca8c754ed2fe54c1be06d22f07c892c9c 0055b038262e562567b5a1bb6e580c489cecc0c5c9ce08ed817f873dc42d0356 ca32ad902f78bfee121f385616b828b4929ca291d2675f6917701a52de2d96d1
'''.split())
BINARY_SUFFIXES = {'.png', '.ico', '.jpg', '.jpeg', '.gif', '.webp', '.woff', '.woff2', '.ttf', '.otf', '.pdf'}
SITE_ORIGIN = 'https://subethalabs.com'
# Site-root files every public site is expected to answer for, listed one by one (2026-11-30). The boundary is not
# widened by pattern: any other tracked file outside index.html, _redirects, router/ and assets/ is still a stray.
SITE_ROOT_FILES = ('404.html', 'robots.txt', 'sitemap.xml', '.well-known/security.txt')
SITEMAP_URLS = (SITE_ORIGIN + '/', SITE_ORIGIN + '/router/')     # pages that exist; nothing else is listed
SECURITY_CONTACT = 'mailto:contact@subethalabs.com'
SECURITY_CANONICAL = SITE_ORIGIN + '/.well-known/security.txt'
MANDATORY = ('index.html', 'router/index.html', 'router/llms.txt') + SITE_ROOT_FILES   # the V1 archive page was removed on 2026-11-14; its URLs still 302 to /
EXPECTED_REDIRECTS = {
    ('/index-v3-previous.html', '/', '302'), ('/index-v3-previous', '/', '302'),
    ('/scripts/*', '/', '302'), ('/tests/*', '/', '302'), ('/.github/*', '/', '302'),
    ('/.claude_workflow/*', '/', '302'), ('/README.md', '/', '302'), ('/DESIGN_NOTES.md', '/', '302'),
}
URL = re.compile(r'https?://[^\s"\'<>()\[\]]+')
PATH_TOKEN = re.compile(r'(?<![\w/.:<])/(?:[\w<>{}:.-]+/)*[\w<>{}:.-]*')
WORD_TOKEN = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]*')
ADDRESS = re.compile(r'0x[0-9a-fA-F]{40}')
AUTH_VALUE = re.compile(r'\b(?:Bearer|Basic)\s+[A-Za-z0-9._~+/=-]{8,}')
SECRET_ASSIGN = re.compile(r'\b(?:token|secret|password|passphrase|api[-_ ]?key)\b\s*[:=]\s*["\']?[A-Za-z0-9._-]{12,}', re.I)
ASSET_WORD = r'(?:atomic|zUSDC|USDC|pathUSD|USDG|base units|ETH|SOL)'
AMOUNT = re.compile(r'\b\d[\d,]*(?:\.\d+)?\s*' + ASSET_WORD + r'\b|\b' + ASSET_WORD + r'\s*\d[\d,]*(?:\.\d+)?\b|atomic\s+zUSDC|zUSDC\s+per\s+purchase|[$¥€]\s*\d[\d,]*(?:\.\d{1,2})?(?=\s|$|[.,;:)])(?!,\S)', re.I)
# Pre-existing Router product prices and fees already public on /router/ (not v2 D3 items), per file and count.
AMOUNT_EXCEPTIONS = {
    'router/index.html': {'11000 base units': 2, '0.011 USDC': 2, '10000 base units': 4},
    'router/llms.txt': {'10000 base units': 2, '0.01 USDC': 1},
    # This file spells those Router amounts twice each (the table above and this entry); the repository-wide pass sees them.
    'scripts/check-private-source-links.py': {'11000 base units': 2, '0.011 USDC': 2, '10000 base units': 3, '0.01 USDC': 2},
}
FAUCET_URL = re.compile(r'https?://[^\s"\'<>()\[\]]*faucet[^\s"\'<>()\[\]]*', re.I)
PLACEHOLDER = re.compile(r'<[^>]+>|\{[^}]+\}|(?<=/):[A-Za-z]\w*')
ONE_LETTER_SEGMENT = re.compile(r'(?:^|/)[a-z]/[\w<{]')   # a one-letter segment followed by another segment
NAME_ASSIGN = re.compile(r'\b([A-Z][A-Z0-9_]{3,})=')
SCRIPT_TOKEN = re.compile(r'\b[\w.-]+\.(?:mjs|cjs|sh)\b')
SLASH_TOKEN = re.compile(r'\b[A-Za-z][\w.-]*(?:/[A-Za-z<{][\w.<>{}-]*)+')
TOKEN_VALUE = re.compile(r'\b(?:ghp|gho|ghu|ghs|github_pat|sk|pk|xox[baprs]|AKIA)_?[A-Za-z0-9]{10,}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}|Authorization:\s*[A-Za-z0-9._~+/=-]{16,}')
LONG_OPAQUE = re.compile(r'\b(?:[A-Fa-f0-9]{32,}|[A-Za-z0-9+/]{40,}={0,2})\b')
COMMENT = re.compile(r'<!--.*?-->', re.S)
TAG = re.compile(r'<(/?)([A-Za-z][\w-]*)([^<>]*)>')
HTML_TAGS = set('''a abbr address area article aside audio b base bdi bdo blockquote body br button canvas caption cite code col colgroup data datalist dd del details dfn dialog div dl dt em embed fieldset figcaption figure footer form h1 h2 h3 h4 h5 h6 head header hgroup hr html i iframe img input ins kbd label legend li link main map mark menu meta meter nav noscript object ol optgroup option output p param picture pre progress q rp rt ruby s samp script section select slot small source span strong style sub summary sup svg table tbody td template textarea tfoot th thead time title tr track u ul var video wbr path g rect circle polygon polyline line text defs use clipPath linearGradient stop'''.split())


def strip_tags(source):
    """Remove real HTML/SVG tags and keep angle-bracket placeholders such as <id> that are not element names."""
    def keep_or_drop(match):
        closing, name, attrs = match.groups()
        if closing or attrs.strip() or name.lower() in HTML_TAGS:
            values = re.findall(r'=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s"\'>]+))', attrs)
            return ' ' + ' '.join(a or b or d for a, b, d in values) + ' '
        return match.group(0)
    return TAG.sub(keep_or_drop, source)
COMMAND_LINE = re.compile(r'(?m)^\s*(?:\$\s+)?(?:npm|pnpm|npx|node|curl|claude|codex|grok|python3|git|BUYER_KEY|RESOURCE_URL)\b.*$')


class Page(HTMLParser):
    void = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.stack, self.nodes, self.ids = [], [], {}
        self.feed(source)
        self.close()
        assert not self.stack, 'Unclosed HTML tags'

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        lang = attrs.get('lang', self.stack[-1]['lang'] if self.stack else '')
        node = {'tag': tag, 'attrs': attrs, 'lang': lang, 'text': '', 'ancestors': list(self.stack)}
        self.nodes.append(node)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, f'Duplicate ID: {attrs["id"]}'
            self.ids[attrs['id']] = node
        if tag not in self.void:
            self.stack.append(node)

    def handle_endtag(self, tag):
        assert self.stack and self.stack[-1]['tag'] == tag, f'Mismatched </{tag}>'
        self.stack.pop()

    def handle_data(self, text):
        for node in self.stack:
            node['text'] += text


def digest(token):
    return hashlib.sha256(token.lower().encode()).hexdigest()


def tracked_files():
    out = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode()
    return sorted(p for p in out.split('\0') if p)


def redirect_rules():
    rules = []
    for line in (ROOT / '_redirects').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.lstrip().startswith('#'):
            rules.append(tuple(line.split()))
    return rules


def redirected(path, rules):
    for source, target, status in rules:
        if target != '/':
            continue
        if source.endswith('/*') and path.startswith(source[:-1]):
            return True
        if path == source:
            return True
    return False


def is_site_file(path):
    return (path == 'index.html' or path == '_redirects' or path in SITE_ROOT_FILES
            or path.startswith('router/') or path.startswith('assets/'))


def public_inventory():
    """Tracked files minus redirected paths, plus the mandatory files. Fails closed on any stray file, on a
    mandatory file that is missing or untracked, and on a mandatory file hidden behind a redirect rule."""
    rules = redirect_rules()
    tracked = tracked_files()
    served = [p for p in tracked if not redirected('/' + p, rules)]
    stray = [p for p in served if not is_site_file(p)]
    assert not stray, f'Tracked files would be served outside the site boundary; add a redirect rule: {stray}'
    missing = [p for p in MANDATORY if p not in served or not (ROOT / p).is_file()]
    assert not missing, f'Mandatory public files must exist, be tracked and not be redirected: {missing}'
    return sorted(set(served) | set(MANDATORY))


def check_redirects():
    routes = set(redirect_rules())
    assert routes == EXPECTED_REDIRECTS, f'_redirects must contain exactly the expected rule set; got {sorted(routes)}'


def private_repo(href):
    import posixpath
    url = urlsplit(href)
    host = (url.hostname or '').lower().rstrip('.')    # a trailing DNS dot names the same host
    if host in {'github.com', 'www.github.com', 'raw.githubusercontent.com'}:
        # dot segments resolve the way a browser resolves them: /fixture-org/other/../private-fixture
        path = posixpath.normpath('/' + unquote(url.path).lstrip('/')) if url.path else '/'
        parts = path.lower().strip('/').split('/')
        if len(parts) >= 2:
            return (parts[0], parts[1].removesuffix('.git'))
    return None


class LinkAttrs(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.values = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ('href', 'src', 'content', 'action', 'data-href') and value:
                self.values.append(value)


def check_private_links(name, source, errors):
    """Count links to private product repositories once per original occurrence, after decoding each value."""
    import html as _html
    exception = PRIVATE_LINK_EXCEPTIONS.get(name)
    counts = {}
    pattern = re.compile(r'(?:https?://)?(?:[\w.%-]+(?::[^@\s/]*)?@)?(?:www\.)?(?:github\.com|raw\.githubusercontent\.com)\.?(?::\d+)?/[^\s"\'<>()\[\]`]+', re.I)
    # Decoding never adds or removes a link, it only spells it out, so counting on the decoded view counts each
    # original occurrence exactly once (entities first, then percent escapes, so %67ithub.com is seen as github.com).
    decoded = scheme_relative(unquote(_html.unescape(source)))
    for match in pattern.finditer(decoded):
        value = match.group(0)
        href = value if value.lower().startswith('http') else 'https://' + value
        repo = private_repo(href)
        if repo in PRIVATE_REPOS:
            counts[repo] = counts.get(repo, 0) + 1
    for repo, count in counts.items():
        if exception and exception[0] == repo:
            continue
        errors.append(f'{name}: Private product repo href ({repo[0]}/{repo[1]}) x{count}')
    if exception:
        repo, expected, reason = exception
        actual = counts.get(repo, 0)
        if actual != expected:
            errors.append(f'{name}: pre-existing private link exception expects {expected} occurrence(s) of {repo[0]}/{repo[1]}, found {actual} ({reason})')


def plain(name, source):
    """Text with HTML comments, script/style bodies and tags removed and entities decoded (used by --list)."""
    import html as _html
    without_code = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', ' ', source, flags=re.S | re.I)
    return _html.unescape(strip_tags(COMMENT.sub(' ', without_code)))


SCHEME_RELATIVE = re.compile(r'(?<![\w:/])//(?=[\w.-]+\.[A-Za-z]{2,}(?:[/:?#]|$))')


def scheme_relative(text):
    """A protocol-relative link (//host/path) is an https link on the deployed page; spell the scheme out."""
    return SCHEME_RELATIVE.sub('https://', text)


def raw_text(source):
    """Everything retrievable as text: tags removed, but comments, script/style bodies and attribute values kept."""
    import html as _html
    return _html.unescape(strip_tags(source))


def check_d3(name, source, errors, binary=False):
    """Every file, binaries included, gets the exact-match categories (digest denylist, hosts under the company
    domain, faucet URLs, 40-hex addresses, credential values, asset amounts, private links). The tokenisation
    heuristics that only make sense for text (path templates, one-letter segments, route segments, currency
    symbols) are skipped for non-UTF-8 content, where every byte pair would read as a path."""
    text = raw_text(source)       # comments, script/style bodies and attribute values are public too
    views = [scheme_relative(v) for v in (source, text, unquote(text))]   # raw, entity-decoded, fully decoded
    faucet_allow = dict(FAUCET_EXCEPTIONS.get(name, {}))
    faucet_seen = {}
    for match in FAUCET_URL.finditer(views[2]):      # fully decoded view: each original occurrence counted once
        url = match.group(0).rstrip('.,;:')
        faucet_seen[url] = faucet_seen.get(url, 0) + 1
    for url, count in faucet_seen.items():
        if url not in faucet_allow:
            errors.append(f'{name}: faucet URL is not allowed: {url}')
    for url, expected in faucet_allow.items():
        if faucet_seen.get(url, 0) != expected:
            errors.append(f'{name}: faucet exception for {url} expects {expected}, found {faucet_seen.get(url, 0)}')
    seen_urls = set()
    for match in [m for view in views for m in URL.finditer(view)]:
        raw = match.group(0).rstrip('.,;:)')
        if raw in seen_urls:
            continue
        seen_urls.add(raw)
        url = urlsplit(raw)
        host = (url.hostname or '').lower()
        if host.endswith(COMPANY_DOMAIN) and host not in PUBLIC_HOSTS:
            errors.append(f'{name}: host under the company domain outside the public allowlist: {host}')
        if digest(host) in DENY_DIGESTS or any(digest(label) in DENY_DIGESTS for label in host.split('.')):
            errors.append(f'{name}: denylisted hostname in URL: {raw[:80]}')
        check_path(name, url.path, raw, errors)
    for match in re.finditer(r'\b[\w-]+\.' + re.escape(COMPANY_DOMAIN) + r'\b', text):
        host = match.group(0).lower()
        if host not in PUBLIC_HOSTS:
            errors.append(f'{name}: bare host under the company domain outside the public allowlist: {host}')
    for view in ([] if binary else views[1:]):
        for match in PATH_TOKEN.finditer(view):
            token = match.group(0)
            if len(token) > 1:
                check_path(name, token, token, errors)
    for label, pattern in (('40-hex address', ADDRESS), ('authorization header value', AUTH_VALUE),
                           ('credential-like assignment', SECRET_ASSIGN), ('token-like value', TOKEN_VALUE)):
        if any(pattern.search(view) for view in views):
            errors.append(f'{name}: {label}')
    for match in ([] if binary else SLASH_TOKEN.finditer(text)):
        token = match.group(0)
        if token.startswith(('http', 'assets/', 'router/')) or '://' in token:
            continue
        check_path(name, '/' + token, token, errors)
    amount_allow = dict(AMOUNT_EXCEPTIONS.get(name, {}))
    amount_seen = {}
    for match in AMOUNT.finditer(unquote(text)):
        value = ' '.join(match.group(0).split())
        if binary and value[0] in '$¥€':
            continue                                   # a currency symbol next to a digit is byte noise in a binary
        amount_seen[value] = amount_seen.get(value, 0) + 1
    for value, count in amount_seen.items():
        if value not in amount_allow:
            errors.append(f'{name}: price or probe amount: {value}')
    for value, expected in amount_allow.items():
        if amount_seen.get(value, 0) != expected:
            errors.append(f'{name}: amount exception for {value} expects {expected}, found {amount_seen.get(value, 0)}')
    for match in NAME_ASSIGN.finditer(text):
        if digest(match.group(1)) in DENY_DIGESTS:
            errors.append(f'{name}: denylisted variable name')
    for match in SCRIPT_TOKEN.finditer(text):
        if digest(match.group(0)) in DENY_DIGESTS:
            errors.append(f'{name}: denylisted runbook script name')
    for token in set(WORD_TOKEN.findall(text)):
        if digest(token) in DENY_DIGESTS or digest(token.rstrip('.')) in DENY_DIGESTS:
            errors.append(f'{name}: denylisted token')
            break


def check_path(name, path, shown, errors):
    path = unquote(path)
    if PLACEHOLDER.search(path) or ONE_LETTER_SEGMENT.search(path):
        errors.append(f'{name}: URL path template or tenant-style path: {shown[:80]}')
    segments = [s for s in path.split('/') if s]
    for segment in segments:
        if segment.lower() in ROUTE_SEGMENTS:
            errors.append(f'{name}: facilitator-style route segment in a path: {shown[:80]}')
            break
    prefixes = ['/' + '/'.join(segments[:i + 1]) for i in range(len(segments))]
    if any(digest(s) in DENY_DIGESTS for s in segments) or any(digest(p) in DENY_DIGESTS for p in prefixes) \
            or any(digest(p.lstrip('/')) in DENY_DIGESTS for p in prefixes):
        errors.append(f'{name}: denylisted path: {shown[:80]}')


def check_text_file(name, source, errors, binary=False):
    check_private_links(name, source, errors)
    check_d3(name, source, errors, binary)


def require_links(page, lang, suffix):
    nodes = [n for n in page.nodes if n['lang'] == lang]
    links = [n for n in nodes if n['tag'] == 'a']
    for href in (DOCS_V2, PROVIDERS_URL, REGISTER_URL, STATUS_URL, HOW_URL, PURCHASE_URL, BUYERS_URL, ROUTER_DOCS, ROUTER_PAGE,
                 '#contact' + suffix, '#how-it-works' + suffix, '#visibility' + suffix):
        assert any(n['attrs'].get('href') == href and n['text'].strip() for n in links), f'Missing {lang} link: {href}'
    assert any(n['attrs'].get('data-copy') == 'contact@subethalabs.com' for n in nodes), f'Missing {lang} contact copy button'
    return nodes


# The v2 page contract (DESIGN_NOTES.md, "Revision of 2026-12-01"). The page is short: the hero says what changes and
# that the payments stay public, with a link to the limits; "Who sees what" holds the limits in full; any other section
# that speaks about the link to the merchant's funds repeats the short disclosure and the link.
ROOT_IDS = ('top', 'problem', 'how-it-works', 'parts', 'purchase', 'visibility', 'start', 'providers', 'status', 'router-relation', 'faq', 'contact')
HEADLINE = {
    'en': 'Same x402. A new receiving address for every order.',
    'ja': 'x402 はそのまま。受取アドレスは注文ごとに新しく。',
}
LEDE_QUALIFIERS = {
    'en': ('unmodified official x402 client', 'zUSDC (wrapped USDC)', 'its own receiving address',
           'direct on-chain link between order payments and your shielded funds'),
    'ja': ('無改造の公式 x402 クライアント', 'zUSDC（wrap した USDC）', '別の受取アドレス', '直接のオンチェーン上の結び付き'),
}
PUBLIC_LINE = {
    'en': 'The payments themselves stay public: payer, amount, token and time.',
    'ja': '支払いそのものは公開のままです（payer、金額、token、時刻）。',
}
# The limits, in full, inside "Who sees what". Each string is a whole statement or the part of one that carries it.
VISIBILITY_STATEMENTS = {
    'en': ('Payer address, amount, token, the per-order address and the time of the settle transaction.',
           'Coordinator operator, hosted testnet',
           "It holds only each Provider's POS key",
           'It sends no transaction and cannot spend; it holds no seed and no view key.',
           'Standalone facilitator operator, self-run',
           'Holds the merchant and broadcaster keys',
           'This is a property of the zERC20 v2 SDK design; it has not been independently quantified, and correlation remains possible.',
           'Public withdrawals are public',
           'can suggest a link; the evidence does not quantify identification accuracy',
           'does not carry over to the burn-sale path used here',
           'The operator could still withhold orders, attribute an order to another Provider, or hand out an address that is not yours'),
    'ja': ('payer のアドレス、金額、token、注文ごとのアドレス、settle トランザクションの時刻。',
           'Coordinator 運用者、hosted testnet',
           '保持するのは各 Provider の POS key だけ',
           'トランザクションを送らず、使うこともできません。seed も view key も持ちません。',
           'standalone facilitator 運用者、self-run',
           'merchant と broadcaster の鍵を持ち',
           'zERC20 v2 SDK の設計上の性質です。この性質は独立に定量評価されておらず、相関による推測は可能です。',
           '公開 withdraw は公開',
           '関連を示唆し得ます。根拠は識別精度を定量化していません。',
           '金額の秘匿性は引き継がれません',
           '運用者は注文を握りつぶす、別の Provider の注文として扱う、あなたのものではないアドレスを渡す'),
}
# Words that make a statement about the link between an order payment and the merchant's funds, or about what the
# public chain reveals less of. A section that uses one carries the short disclosure and a link to "Who sees what".
CLAIM_WORDS = {
    'en': ('direct on-chain link', 'directly linked', 'shielded funds', 'harder to tell', 'less exposed'),
    'ja': ('結び付', 'shielded funds', 'シールドされた資金', '辿りにくく', '晒されにくく'),
}
PUBLIC_PHRASES = {
    'en': ('The payments themselves stay public', 'Each payment stays public'),
    'ja': ('支払いそのものは公開のまま',),
}
ROUTER_STATEMENTS = {
    'en': ('One capped demonstration route, as the deployment records describe it. Testnet only.',
           'It is one capped demonstration route on a testnet, not a general integration.',
           'Nothing on this page establishes privacy properties for purchases made through the Router',
           'no further integration or roadmap promise is made',
           'enabled on 2026-11-21', 'On that route'),
    'ja': ('配備記録にある、上限つきの実証用 route 1 本です。testnet のみ。',
           '一般的な統合ではありません。',
           'Router 経由の購入の秘匿性について、このページは何も示しません。',
           'これ以上の統合や予定の約束はしません',
           '2026-11-21 に有効化', 'この route では'),
}
TREE_MARKERS = {
    'en': ('Configuration: hosted testnet (since 2026-11-09)', 'the source repository is not', 'Is it anonymous?',
           'Can I use it in production?', 'What do my customers need?', 'design partners',
           'Testnet registration requests go to the same address'),
    'ja': ('構成: hosted testnet（2026-11-09 以降）', 'ソースの repository は公開していません', '匿名ですか？', '本番で使えますか？',
           '顧客側で何が必要ですか？', '設計パートナー', 'テストネット登録の相談も同じ宛先'),
}


# Elements whose text a browser never shows, or shows only without scripting. None may sit inside a language tree,
# so that a required sentence cannot be present for the checks and absent for the visitor.
NOT_RENDERED = ('template', 'script', 'style', 'noscript', 'head', 'title', 'datalist', 'dialog')


def flat(text):
    return ' '.join(text.split())


def check_root(page, source):
    for required in ROOT_IDS:
        assert required in page.ids, f'Missing EN id: {required}'
        assert required + '-ja' in page.ids, f'Missing JA id: {required}-ja'
    for gone in ('history', 'history-ja', 'protocol', 'protocol-ja'):
        assert gone not in page.ids, f'V1 id must be removed: {gone}'
    for lang, suffix in (('en', ''), ('ja', '-ja')):
        nodes = require_links(page, lang, suffix)
        tree = page.ids[lang]
        in_tree = [n for n in page.nodes if tree in n['ancestors']]
        # What the checks below read as text is what a visitor is shown: no element of a tree is hidden in the markup.
        for n in in_tree + [tree]:
            assert n['tag'] not in NOT_RENDERED, f'{lang}: a <{n["tag"]}> element inside the page (its text is never shown)'
            assert 'hidden' not in n['attrs'], f'{lang}: a hidden element inside the page ({n["tag"]})'
            assert 'display' not in n['attrs'].get('style', '').lower(), f'{lang}: an inline display style inside the page ({n["tag"]})'
        h1 = [flat(n['text']) for n in nodes if n['tag'] == 'h1']
        assert h1 == [HEADLINE[lang]], f'{lang}: the headline must be exactly "{HEADLINE[lang]}", found {h1}'
        sections = [n for n in in_tree if n['tag'] == 'section']
        heroes = [n for n in sections if 'hero' in n['attrs'].get('class', '').split()]
        assert len(heroes) == 1, f'{lang}: expected one hero section'
        hero = heroes[0]
        ledes = [n for n in in_tree if 'hero-lede' in n['attrs'].get('class', '').split()]
        assert len(ledes) == 1 and hero in ledes[0]['ancestors'], f'{lang}: expected one hero subline inside the hero'
        lede = flat(ledes[0]['text'])
        for marker in LEDE_QUALIFIERS[lang]:
            assert marker in lede, f'{lang.upper()} subline qualifier missing: {marker}'
        # G3: the hero itself says that the payments stay public, and links the limits
        publics = [n for n in in_tree if 'hero-public' in n['attrs'].get('class', '').split()]
        assert len(publics) == 1 and hero in publics[0]['ancestors'], f'{lang}: the hero public line is missing'
        assert PUBLIC_LINE[lang] in flat(publics[0]['text']), f'{lang}: the hero public line must say: {PUBLIC_LINE[lang]}'
        assert any(n['tag'] == 'a' and n['attrs'].get('href') == '#visibility' + suffix and n['text'].strip() and publics[0] in n['ancestors']
                   for n in in_tree), f'{lang}: the hero public line must link #visibility{suffix}'
        # G4: the limits in full, inside "Who sees what"
        visibility = page.ids['visibility' + suffix]
        assert visibility['tag'] == 'section' and visibility in sections, f'{lang}: #visibility{suffix} must be a section of this tree'
        vtext = flat(visibility['text'])
        for statement in VISIBILITY_STATEMENTS[lang]:
            assert statement in vtext, f'Missing {lang.upper()} visibility statement: {statement}'
        for row in (n for n in in_tree if 'vis-row' in n['attrs'].get('class', '').split()):
            assert visibility in row['ancestors'], f'{lang}: a visibility row outside "Who sees what"'
            assert not ('hosted testnet' in row['text'] and 'self-run' in row['text']), f'{lang}: one row must not mix the hosted testnet and the self-run configuration'
        # G5: every other section that speaks about the link carries the short disclosure and the link to the limits
        for section in sections:
            if section is visibility:
                continue
            stext = flat(section['text'])
            name = section['attrs'].get('id') or 'hero'
            if any(word in stext for word in CLAIM_WORDS[lang]):
                assert any(phrase in stext for phrase in PUBLIC_PHRASES[lang]), \
                    f'{lang} {name}: a statement about linking needs the public-payment line in the same section'
                assert any(n['tag'] == 'a' and n['attrs'].get('href') == '#visibility' + suffix and n['text'].strip() and section in n['ancestors']
                           for n in in_tree), f'{lang} {name}: a statement about linking needs a link to #visibility{suffix} in the same section'
        for chrome in (n for n in in_tree if n['tag'] in ('header', 'footer')):
            assert not any(word in flat(chrome['text']) for word in CLAIM_WORDS[lang]), f'{lang}: the header or footer makes a statement about linking'
        # G10: the Router note keeps its scope, inside its own block
        router = flat(page.ids['router-relation' + suffix]['text'])
        for statement in ROUTER_STATEMENTS[lang]:
            assert statement in router, f'Missing {lang.upper()} Router statement: {statement}'
        text = flat(tree['text'])
        for marker in TREE_MARKERS[lang]:
            assert marker in text, f'Missing {lang.upper()} marker: {marker}'
        # G11: package availability is not stated here at all; versions and integrity values are in the Docs
        assert not re.search(r'\bnpm\b', text, re.I), f'{lang}: the page must not mention npm (package statements live in the Docs)'
    flat_source = source + '\n' + page.ids['en']['text'] + '\n' + page.ids['ja']['text']
    for pattern in (r'Poseidon', r'\bpermit\b', r'payment[- ]history', r'participant-scoped', r'proof-gated', r'\btreasury\b',
                    r'fail-closed', r'\baccepted\b', r'\bfinalized\b', r'web-demo', r'Demo preview', r'guided (?:browser|web) demo',
                    r'reference/payment-history', r'git\s+clone', r'\bclone\b', r'read\s+(?:the\s+)?code', r'コードを見る', r'クローン',
                    r'Agent Payment Intelligence Firewall', r'local reference implementation'):
        assert not re.search(pattern, flat_source, re.I), f'V1 wording must not remain: {pattern}'
    assert 'docs.subethalabs.com/"' not in source, 'Docs links must point at the v2 track'
    for node in page.nodes:
        if node['tag'] == 'img':
            assert node['attrs'].get('src', '').startswith('assets/brand/'), f'Unexpected image: {node["attrs"].get("src")}'


def check_page_source(name, source):
    """The page-level checks on one HTML source: well-formed, anchors resolve, and (index.html) the v2 page contract.
    Takes the source as text so that the contract fixtures can run it on mutated copies of the page."""
    page = Page(source)
    for node in page.nodes:
        href = node['attrs'].get('href', '')
        if href.startswith('#'):
            assert unquote(href[1:]) in page.ids, f'{name}: broken anchor {href}'
    if name == 'index.html':
        check_root(page, source)


def check_pages(inventory):
    for name in inventory:
        if not name.endswith('.html'):
            continue
        check_page_source(name, (ROOT / name).read_text(encoding='utf-8'))


def run_contract_fixtures():
    """tests/contract/mutations.json: each entry changes one thing in the real index.html and names the failure the
    page contract must then report. The unmutated page must pass, every `find` must be on the page exactly once (a
    stale or ambiguous fixture fails), and every mutation must fail with its expected message. Nothing is written
    to disk."""
    source = (ROOT / 'index.html').read_text(encoding='utf-8')
    check_page_source('index.html', source)
    spec = json.loads((ROOT / 'tests/contract/mutations.json').read_text(encoding='utf-8'))
    cases = spec['mutations']
    assert cases, 'no contract fixtures'
    names = set()
    for case in cases:
        name, expect = case['name'], case['expect']
        assert name not in names, f'duplicate contract fixture: {name}'
        names.add(name)
        # one edit (find/replace) or several (edits: [[find, replace], ...]); each find must occur exactly once
        edits = case['edits'] if 'edits' in case else [[case['find'], case['replace']]]
        mutated = source
        for find, replace in edits:
            assert source.count(find) == 1, f'{name}: the text to change must be on the page exactly once ({source.count(find)}): {find[:80]!r}'
            mutated = mutated.replace(find, replace)
        assert mutated != source, f'{name}: the mutation changes nothing'
        try:
            check_page_source('index.html', mutated)
        except AssertionError as error:
            assert expect in str(error), f'{name}: expected "{expect}", got "{error}"'
        else:
            raise AssertionError(f'{name}: the page contract accepted a page it must reject')
        print(f'CONTRACT_FIXTURE_OK {name}')
    for required in spec.get('required', []):
        assert required in names, f'missing contract fixture: {required}'
    print(f'CONTRACT_FIXTURES_OK {len(cases)} mutations of index.html, each rejected with its expected message')


def check_robots(text):
    """Allow everything and name the sitemap; no other directive."""
    lines = [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith('#')]
    expected = ['User-agent: *', 'Allow: /', 'Sitemap: ' + SITE_ORIGIN + '/sitemap.xml']
    assert lines == expected, f'robots.txt must be exactly {expected}, got {lines}'


def check_sitemap(text):
    """A sitemaps.org urlset listing exactly the pages that exist."""
    import xml.etree.ElementTree as ET
    assert '<!DOCTYPE' not in text and '<!ENTITY' not in text, 'sitemap.xml must not declare a DTD or entities'
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    try:
        root = ET.fromstring(text.encode('utf-8'))
    except ET.ParseError as error:
        raise AssertionError(f'sitemap.xml is not well-formed XML: {error}')
    assert root.tag == ns + 'urlset', f'sitemap.xml root must be a sitemaps.org urlset, got {root.tag}'
    assert all(child.tag == ns + 'url' for child in root), 'sitemap.xml may only contain url entries'
    assert all([part.tag for part in entry] == [ns + 'loc'] for entry in root), 'each sitemap.xml url entry must hold exactly one loc and nothing else'
    elements = [root] + [node for entry in root for node in (entry, entry[0])]
    assert not any(node.attrib for node in elements), 'sitemap.xml elements carry no attributes'
    assert not any(len(entry[0]) for entry in root), 'a sitemap.xml loc holds text only'
    structural = [root.text, root.tail] + [text for entry in root for text in (entry.text, entry.tail, entry[0].tail)]
    assert not any((text or '').strip() for text in structural), 'sitemap.xml has text outside loc'
    locs = tuple((entry[0].text or '').strip() for entry in root)
    assert locs == SITEMAP_URLS, f'sitemap.xml must list exactly {SITEMAP_URLS}, got {locs}'


def check_security_txt(text, now):
    """RFC 9116: one Contact, one Expires (in the future, at most a year ahead), Preferred-Languages, Canonical."""
    import datetime
    fields = {}
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        assert ':' in line, f'security.txt: not a field line: {line[:60]}'
        key, value = line.split(':', 1)
        fields.setdefault(key.strip().lower(), []).append(value.strip())
    expected = {'contact', 'expires', 'preferred-languages', 'canonical'}
    assert set(fields) == expected, f'security.txt fields must be exactly {sorted(expected)}, got {sorted(fields)}'
    assert fields['contact'] == [SECURITY_CONTACT], f'security.txt Contact must be {SECURITY_CONTACT}'
    assert fields['canonical'] == [SECURITY_CANONICAL], f'security.txt Canonical must be {SECURITY_CANONICAL}'
    assert fields['preferred-languages'] == ['en, ja'], 'security.txt Preferred-Languages must be "en, ja"'
    assert len(fields['expires']) == 1, 'security.txt must carry exactly one Expires field'
    stamp = fields['expires'][0]
    shape = 'security.txt Expires must be a fixed-width RFC 3339 UTC timestamp such as 2027-01-01T00:00:00Z'
    assert re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z', stamp), shape     # strptime alone accepts 2027-1-1T0:0:0Z
    try:
        expires = datetime.datetime.strptime(stamp, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        raise AssertionError(shape)
    assert expires > now, f'security.txt has expired ({stamp}); renew Expires'
    # RFC 9116 recommends less than a year ahead; 366 days is this repository's bound, not the RFC's wording.
    assert expires <= now + datetime.timedelta(days=366), 'security.txt Expires must be at most 366 days ahead (repository bound; RFC 9116 recommends less than a year)'
    return (expires - now).days


def check_not_found(source):
    """The 404 page is served at any depth, so every reference is root-absolute or an https URL; it carries no
    mail-client link, no script and no in-page anchor, and asks not to be indexed. Reference forms this check does
    not resolve (srcset, inline style, CSS url() and @import, dot segments, percent escapes) are refused outright."""
    assert source.startswith('<!doctype html>'), '404.html: missing doctype'
    assert 'mailto:' not in source, '404.html: contact email must not launch a mail client'
    page = Page(source)

    class Duplicates(HTMLParser):
        found = []

        def handle_starttag(self, tag, attrs):
            names = [name for name, _ in attrs]
            self.found += [f'{tag} {name}' for name in set(names) if names.count(name) > 1]

    Duplicates().feed(source)
    # Page keeps the last of two equal attribute names, a browser keeps the first; refuse the ambiguity.
    assert not Duplicates.found, f'404.html: duplicate attribute on one element: {Duplicates.found}'
    robots = [n['attrs'].get('content') for n in page.nodes if n['tag'] == 'meta' and n['attrs'].get('name') == 'robots']
    assert robots == ['noindex'], f'404.html: exactly one robots meta with content "noindex" is required, got {robots}'
    assert '\\' not in source, '404.html: no backslash (a CSS escape can spell url() or @import past this check)'
    assert not re.search(r'url\s*\(|@import', source, re.I), '404.html: no CSS url() or @import (not resolved by this check)'
    assert any(n['tag'] == 'meta' and n['attrs'].get('name') == 'viewport' for n in page.nodes), '404.html: missing viewport'
    assert not any(n['tag'] == 'script' for n in page.nodes), '404.html: no script'
    for node in page.nodes:
        for attr in ('srcset', 'style', 'poster', 'data', 'action', 'formaction', 'background', 'ping', 'imagesrcset'):
            assert attr not in node['attrs'], f'404.html: {attr} attribute is not allowed (not resolved by this check)'
        for attr in ('href', 'src'):
            value = node['attrs'].get(attr)
            if value is None:
                continue
            assert value == value.strip() and not re.search(r'\.\.|%|\\|\s', value if value.startswith('/') else ''), \
                f'404.html: {attr} must be a plain path without dot segments, escapes or spaces: {value}'
            assert value.startswith('https://') or (value.startswith('/') and not value.startswith('//')), \
                f'404.html: {attr} must be root-absolute or https (the page is served at any depth): {value}'
            if value.startswith('/'):
                target = value.lstrip('/').split('#')[0].split('?')[0]
                target = 'index.html' if target == '' else target + 'index.html' if target.endswith('/') else target
                assert (ROOT / target).is_file() and is_site_file(target) and target != '_redirects', f'404.html: {attr} points at a file that is not served: {value}'
    assert any(n['tag'] == 'a' and n['attrs'].get('href') == '/' for n in page.nodes), '404.html: missing link to /'


def check_public_files():
    import datetime
    check_robots((ROOT / 'robots.txt').read_text(encoding='utf-8'))
    check_sitemap((ROOT / 'sitemap.xml').read_text(encoding='utf-8'))
    check_not_found((ROOT / '404.html').read_text(encoding='utf-8'))
    return check_security_txt((ROOT / '.well-known/security.txt').read_text(encoding='utf-8'),
                              datetime.datetime.now(datetime.timezone.utc))


def expect_failure(label, function, *args):
    try:
        function(*args)
    except AssertionError:
        return
    raise AssertionError(f'public-file fixture should fail: {label}')


def run_public_file_fixtures():
    """Self-test of the site-root boundary and of each public-file contract, on synthetic content."""
    import datetime
    for name in SITE_ROOT_FILES + ('index.html', '_redirects', 'router/llms.txt', 'assets/mobile.css'):
        assert is_site_file(name), name
    for name in ('terms.html', 'privacy.html', 'robots.txt.bak', 'security.txt', '.well-known/other.txt', '.well-known/security.txt.sig',
                 'well-known/security.txt', 'sitemap-2.xml', '404/index.html', 'humans.txt', 'README.md', 'scripts/x.py'):
        assert not is_site_file(name), f'{name} must stay outside the site boundary'
    robots = 'User-agent: *\nAllow: /\n\nSitemap: ' + SITE_ORIGIN + '/sitemap.xml\n'
    check_robots(robots)
    expect_failure('robots disallow', check_robots, robots.replace('Allow: /', 'Disallow: /'))
    expect_failure('robots without sitemap', check_robots, 'User-agent: *\nAllow: /\n')
    expect_failure('robots foreign sitemap', check_robots, robots.replace(SITE_ORIGIN, 'https://example.test'))
    head = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    entry = '<url><loc>{}</loc></url>'
    sitemap = head + ''.join(entry.format(u) for u in SITEMAP_URLS) + '</urlset>'
    check_sitemap(sitemap)
    expect_failure('sitemap extra url', check_sitemap, sitemap.replace('</urlset>', entry.format(SITE_ORIGIN + '/terms') + '</urlset>'))
    expect_failure('sitemap missing url', check_sitemap, head + entry.format(SITEMAP_URLS[0]) + '</urlset>')
    expect_failure('sitemap wrong namespace', check_sitemap, sitemap.replace('sitemaps.org', 'example.test'))
    expect_failure('sitemap malformed', check_sitemap, sitemap.replace('</urlset>', ''))
    expect_failure('sitemap second loc', check_sitemap, sitemap.replace('</loc></url></urlset>', '</loc><loc>https://example.test/</loc></url></urlset>'))
    expect_failure('sitemap loc child', check_sitemap, sitemap.replace('/router/</loc>', '/router/<bad/></loc>'))
    expect_failure('sitemap attribute', check_sitemap, sitemap.replace('<url><loc>', '<url id="a"><loc>', 1))
    expect_failure('sitemap stray text', check_sitemap, sitemap.replace('</url></urlset>', '</url>https://example.test/</urlset>'))
    expect_failure('sitemap extra child', check_sitemap, sitemap.replace('</loc></url></urlset>', '</loc><priority>1.0</priority></url></urlset>'))
    now = datetime.datetime(2026, 11, 30, tzinfo=datetime.timezone.utc)
    security = ('Contact: ' + SECURITY_CONTACT + '\nExpires: 2027-11-01T00:00:00Z\nPreferred-Languages: en, ja\n'
                'Canonical: ' + SECURITY_CANONICAL + '\n')
    assert check_security_txt(security, now) == 336
    expect_failure('security.txt expired', check_security_txt, security, now + datetime.timedelta(days=400))
    expect_failure('security.txt too far ahead', check_security_txt, security.replace('2027-11-01', '2028-01-01'), now)
    expect_failure('security.txt bad date', check_security_txt, security.replace('2027-11-01T00:00:00Z', '2027-11-01'), now)
    expect_failure('security.txt loose date', check_security_txt, security.replace('2027-11-01T00:00:00Z', '2027-1-1T0:0:0Z'), now)
    expect_failure('security.txt other contact', check_security_txt, security.replace('contact@', 'someone@'), now)
    expect_failure('security.txt no canonical', check_security_txt, security.split('Canonical')[0], now)
    expect_failure('security.txt two expires', check_security_txt, security + 'Expires: 2027-10-01T00:00:00Z\n', now)
    expect_failure('security.txt extra field', check_security_txt, security + 'Policy: https://example.test/policy\n', now)
    page = ('<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex">'
            '<title>x</title></head><body><a href="/">home</a><img src="/assets/brand/favicon.ico" alt=""></body></html>')
    check_not_found(page)
    expect_failure('404 relative asset', check_not_found, page.replace('src="/assets', 'src="assets'))
    expect_failure('404 protocol-relative', check_not_found, page.replace('src="/assets', 'src="//example.test/assets'))
    expect_failure('404 unserved target', check_not_found, page.replace('/assets/brand/favicon.ico', '/README.md'))
    expect_failure('404 missing target', check_not_found, page.replace('/assets/brand/favicon.ico', '/terms'))
    expect_failure('404 anchor', check_not_found, page.replace('href="/"', 'href="#top"'))
    expect_failure('404 mail link', check_not_found, page.replace('home</a>', 'home</a><a href="mailto:x@example.test">m</a>'))
    expect_failure('404 indexable', check_not_found, page.replace('<meta name="robots" content="noindex">', ''))
    expect_failure('404 script', check_not_found, page.replace('</body>', '<script></script></body>'))
    expect_failure('404 dot segment', check_not_found, page.replace('/assets/brand/favicon.ico', '/assets/../README.md'))
    expect_failure('404 escaped path', check_not_found, page.replace('/assets/brand/favicon.ico', '/assets/%2e%2e/README.md'))
    expect_failure('404 srcset', check_not_found, page.replace('alt=""', 'alt="" srcset="assets/brand/favicon.ico 1x"'))
    expect_failure('404 inline style', check_not_found, page.replace('alt=""', 'alt="" style="color:red"'))
    expect_failure('404 css url', check_not_found, page.replace('</head>', '<style>body{background:url(assets/x.png)}</style></head>'))
    expect_failure('404 css escape', check_not_found, page.replace('</head>', '<style>body{background:u\\72l(assets/x.png)}</style></head>'))
    expect_failure('404 config target', check_not_found, page.replace('/assets/brand/favicon.ico', '/_redirects'))
    expect_failure('404 duplicate src', check_not_found, page.replace('src="/assets', 'src="assets/missing.svg" src="/assets'))
    expect_failure('404 duplicate content', check_not_found, page.replace('content="noindex"', 'content="index" content="noindex"'))
    expect_failure('404 loose noindex', check_not_found, page.replace('content="noindex"', 'content="notnoindex"'))
    expect_failure('404 no home link', check_not_found, page.replace('href="/"', 'href="/router/"'))
    print('PUBLIC_FILE_FIXTURES_OK site-root boundary (4 listed files in, 12 lookalikes out) and the robots, sitemap, security.txt and 404 contracts (4 passing, 39 failing cases)')


MAGIC = {'.png': (b'\x89PNG\r\n\x1a\n',), '.ico': (b'\x00\x00\x01\x00',), '.jpg': (b'\xff\xd8\xff',), '.jpeg': (b'\xff\xd8\xff',)}


def png_ok(data):
    """Signature; chunk walk with valid CRCs; a 13-byte IHDR with legal fields; IDAT payload that inflates to exactly
    the image's raw size; IEND last; no trailing bytes."""
    import struct, zlib
    if not data.startswith(MAGIC['.png'][0]):
        return False
    pos, kinds, idat, header = 8, [], b'', None
    while pos + 12 <= len(data):
        length = struct.unpack('>I', data[pos:pos + 4])[0]
        kind, body = data[pos + 4:pos + 8], data[pos + 8:pos + 8 + length]
        if not re.fullmatch(rb'[A-Za-z]{4}', kind) or pos + 12 + length > len(data):
            return False
        if struct.unpack('>I', data[pos + 8 + length:pos + 12 + length])[0] != (zlib.crc32(kind + body) & 0xffffffff):
            return False
        if kind == b'IHDR':
            if kinds or length != 13:
                return False
            header = struct.unpack('>IIBBBBB', body)
        if kind == b'IDAT':
            idat += body
        if kind == b'IEND' and length != 0:
            return False
        kinds.append(kind)
        pos += 12 + length
    if not (pos == len(data) and header and kinds[-1] == b'IEND' and b'IDAT' in kinds):
        return False
    width, height, depth, colour, compression, filt, interlace = header
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(colour)
    if not (0 < width < 2 ** 24 and 0 < height < 2 ** 24 and channels and depth in (1, 2, 4, 8, 16)
            and compression == 0 and filt == 0 and interlace in (0, 1)):
        return False
    try:
        raw = zlib.decompress(idat)
    except zlib.error:
        return False
    rowbytes = (width * channels * depth + 7) // 8
    if interlace == 0:
        return len(raw) == height * (1 + rowbytes)
    total = 0
    for sx, sy, ox, oy in ((8, 8, 0, 0), (8, 8, 4, 0), (4, 8, 0, 4), (4, 4, 2, 0), (2, 4, 0, 2), (2, 2, 1, 0), (1, 2, 0, 1)):
        pw, ph = (width - ox + sx - 1) // sx, (height - oy + sy - 1) // sy
        if pw and ph:
            total += ph * (1 + (pw * channels * depth + 7) // 8)
    return len(raw) == total


def jpeg_ok(data):
    """Marker walk from SOI: quantisation and Huffman tables and a frame header with real dimensions before the scan,
    a scan header naming at least one component, entropy data, then EOI as the last bytes."""
    if not data.startswith(b'\xff\xd8\xff'):
        return False
    pos, seen = 2, set()
    while pos + 2 <= len(data):
        if data[pos] != 0xFF:
            return False
        marker = data[pos + 1]
        if marker == 0xFF:
            pos += 1
            continue
        if marker == 0xD9:
            return pos + 2 == len(data) and {'DQT', 'DHT', 'SOF', 'SOS'} <= seen
        if marker == 0xD8 or 0xD0 <= marker <= 0xD7 or marker == 0x01:
            pos += 2
            continue
        if pos + 4 > len(data):
            return False
        length = int.from_bytes(data[pos + 2:pos + 4], 'big')
        if length < 2 or pos + 2 + length > len(data):
            return False
        segment = data[pos + 4:pos + 2 + length]
        if marker == 0xDB:
            seen.add('DQT')
        elif marker == 0xC4:
            seen.add('DHT')
        elif marker in (0xC0, 0xC1, 0xC2):
            if length < 11:
                return False
            height, width, components = int.from_bytes(segment[1:3], 'big'), int.from_bytes(segment[3:5], 'big'), segment[5]
            if not (width > 0 and height > 0 and components in (1, 3, 4) and length == 8 + 3 * components):
                return False
            seen.add('SOF')
        elif marker == 0xDA:
            if 'SOF' not in seen or length < 8 or length != 6 + 2 * segment[0]:
                return False
            seen.add('SOS')
        pos += 2 + length
        if marker == 0xDA:
            start = pos
            while pos + 1 < len(data) and not (data[pos] == 0xFF and data[pos + 1] != 0x00 and not 0xD0 <= data[pos + 1] <= 0xD7):
                pos += 1
            if pos == start:
                return False
    return False


def ico_ok(data):
    """ICONDIR with entries that each point inside the file at a PNG or a BITMAPINFOHEADER DIB whose fields and
    pixel-data size agree with the entry; the file ends where the last image ends."""
    import struct
    if not data.startswith(MAGIC['.ico'][0]) or len(data) < 6:
        return False
    count = struct.unpack('<H', data[4:6])[0]
    if count < 1 or len(data) < 6 + 16 * count:
        return False
    end = 6 + 16 * count
    for i in range(count):
        entry = data[6 + 16 * i:6 + 16 * i + 16]
        w, h, colours, reserved, planes, bits, size, offset = struct.unpack('<BBBBHHII', entry)
        if size < 40 or offset < 6 + 16 * count or offset + size > len(data):
            return False
        image = data[offset:offset + size]
        if png_ok(image):
            pass
        elif image[:4] == b'\x28\x00\x00\x00':
            bw, bh, bplanes, bbits, bcomp = struct.unpack('<iiHHI', image[4:20])
            width, height = w or 256, h or 256
            if not (bw == width and bh == 2 * height and bplanes == 1 and bbits in (1, 4, 8, 24, 32) and bcomp == 0):
                return False
            palette = (4 << bbits) if bbits <= 8 else 0
            xor = ((width * bbits + 31) // 32) * 4 * height
            and_mask = ((width + 31) // 32) * 4 * height
            if size != 40 + palette + xor + and_mask:
                return False
        else:
            return False
        end = max(end, offset + size)
    return end == len(data)


VALIDATORS = {'.png': png_ok, '.ico': ico_ok, '.jpg': jpeg_ok, '.jpeg': jpeg_ok}


def well_formed_binary(suffix, data):
    """Only formats this repository can validate structurally are accepted as binaries; anything else fails closed."""
    validator = VALIDATORS.get(suffix)
    return bool(validator and validator(data))


def classify_bytes(name, data):
    """'text' for UTF-8 content whatever the suffix; 'binary' only when the suffix is a known binary type AND the
    bytes form a well-formed file of that type; anything else fails closed."""
    try:
        data.decode('utf-8')
        return 'text'
    except UnicodeDecodeError:
        pass
    suffix = Path(name).suffix.lower()
    if well_formed_binary(suffix, data):
        return 'binary'
    raise AssertionError(f'{name}: unclassified artifact (not UTF-8 text and not a well-formed {suffix or "binary"} file)')


def read_scan_text(path):
    """Every file is scanned: UTF-8 with undecodable bytes replaced, plus a flag saying whether the content is a
    well-formed binary (then only the tokenisation heuristics are skipped, see check_d3). classify_bytes() still
    fails closed on an unclassifiable file."""
    data = path.read_bytes()
    binary = classify_bytes(path.name, data) == 'binary'
    return data.decode('utf-8', errors='replace'), binary


def readable(name):
    return (ROOT / name).is_file()


def run_served():
    check_redirects()
    inventory = public_inventory()
    check_pages(inventory)
    global SECURITY_DAYS_LEFT
    SECURITY_DAYS_LEFT = check_public_files()
    errors = []
    for name in inventory:
        if readable(name):
            check_text_file(name, *read_scan_text(ROOT / name)[:1], errors, binary=read_scan_text(ROOT / name)[1])
    return inventory, errors


def run_repo():
    errors = []
    names = [n for n in tracked_files() if readable(n)]
    for name in names:
        check_text_file(name, *read_scan_text(ROOT / name)[:1], errors, binary=read_scan_text(ROOT / name)[1])
    for name in PRIVATE_LINK_EXCEPTIONS:
        if not name.startswith(('pass-', 'fail-')):
            assert name in names, f'exception refers to an untracked file: {name}'
    # Since 2026-11-14 the only tracked file allowed to carry a private-repository-shaped link is the mobile-scope
    # fixture, with the synthetic entry, one occurrence. Every other tracked file must count zero (checked above per
    # file), and no exception, fixture or not, may name a real repository. Adding an entry here fails on purpose.
    synthetic = ('fixture-org', 'private-fixture')
    allowed = {'scripts/check-mobile-scope.py': (synthetic, 1)}
    actual = {n: (e[0], e[1]) for n, e in PRIVATE_LINK_EXCEPTIONS.items() if not n.startswith(('pass-', 'fail-'))}
    assert actual == allowed, f'file-level private-link exceptions must be exactly {allowed}, got {actual}'
    real = sorted(n for n, e in PRIVATE_LINK_EXCEPTIONS.items() if e[0] != synthetic)
    assert not real, f'private-link exceptions may only name the synthetic fixture repository, got {real}'
    return names, errors


def run_fixtures():
    run_public_file_fixtures()
    run_contract_fixtures()
    directory = ROOT / 'tests/output'
    cases = sorted(p for p in directory.iterdir() if p.name.startswith('fail-') and p.suffix == '.b64')
    assert cases, 'no output fixtures'
    categories = set()
    for path in cases:
        decoded = base64.b64decode(path.read_bytes()).decode('utf-8', errors='replace')   # binaries are scanned the same way
        expect = re.search(r'expect:\s*(.+)', decoded)
        assert expect, f'{path.name}: missing expect line'
        errors = []
        check_text_file(path.with_suffix('').name, decoded, errors, binary=path.name.endswith('.png.b64'))
        assert errors, f'{path.name} should fail'
        assert any(expect.group(1).strip() in e for e in errors), f'{path.name}: expected "{expect.group(1)}", got {errors}'
        categories.add(path.name.split('-')[1])
        print(f'FIXTURE_OK {path.name}')
    for required in ('host', 'hostdigest', 'route', 'template', 'tenant', 'faucet', 'address', 'auth', 'secret', 'amount',
                     'varname', 'script', 'token', 'pathdigest', 'privatelink', 'comment', 'attribute', 'binary'):
        assert required in categories, f'missing output fixture category: {required}'
    passes = sorted(p for p in directory.iterdir() if p.name.startswith('pass-') and p.suffix == '.b64')
    for path in passes:
        passing = base64.b64decode(path.read_bytes()).decode('utf-8')
        errors = []
        check_text_file(path.with_suffix('').name, passing, errors)
        assert not errors, f'{path.name} should pass: {errors}'
        print(f'FIXTURE_OK {path.name}')
    import struct, zlib
    def chunk(kind, body):
        return struct.pack('>I', len(body)) + kind + body + struct.pack('>I', zlib.crc32(kind + body) & 0xffffffff)
    good_png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 1, 1, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(b'\x00\xff')) + chunk(b'IEND', b'')
    assert classify_bytes('x.txt', 'plain text'.encode()) == 'text'
    assert classify_bytes('x.png', good_png) == 'binary'
    for name in ('assets/brand/favicon.ico', 'assets/web-demo.png'):
        assert classify_bytes(name, (ROOT / name).read_bytes()) == 'binary', name
    bad_crc = good_png[:-4] + b'\x00\x00\x00\x00'
    empty_chunks = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', b'') + chunk(b'IEND', b'')
    fake_jpeg = b'\xff\xd8\xff<p>Payments are anonymous.</p>\xff\xd9'
    for bad_name, bad in (('x.png', b'\xff\x00<p>Payments are anonymous.</p>'), ('x.bin', b'\xff\x00\x01'), ('x.png', b'\xff\xd8\xff\x00'),
                          ('x.png', b'\x89PNG\r\n\x1a\n<p>Payments are anonymous.</p>'), ('x.png', good_png + b'\xff<p>trailing</p>'),
                          ('x.png', bad_crc), ('x.png', empty_chunks), ('x.jpg', fake_jpeg), ('x.gif', b'GIF89a\xff;'), ('x.pdf', b'%PDF-1.4\xff%%EOF'),
                          ('x.png', b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', b'\x00' * 13) + chunk(b'IDAT', b'<p>Payments are anonymous.</p>') + chunk(b'IEND', b'')),
                          ('x.jpg', b'\xff\xd8\xff\xda\x00\x02<p>Payments are anonymous.</p>\xff\xd9'),
                          ('x.ico', b'\x00\x00\x01\x00\x01\x00' + b'\x01\x01\x00\x00\x01\x00\x20\x00' + (40).to_bytes(4, 'little') + (22).to_bytes(4, 'little') + b'\xff' + b'\x00' * 39 + b'<p>Payments are anonymous.</p>'),
                          ('x.ico', b'\x00\x00\x01\x00\x01\x00' + b'\xff' * 10)):
        try:
            classify_bytes(bad_name, bad)
        except AssertionError:
            pass
        else:
            raise AssertionError(f'{bad_name} with a foreign or absent signature must fail closed')
    print('BINARY_CLASSIFICATION_OK text by content; PNG/ICO/JPEG by structure (chunks, CRCs, directory, marker walk); everything else fails closed')
    print(f'OUTPUT_FIXTURES_OK {len(cases)} negative fixtures, {len(categories)} categories, {len(passes)} positive fixtures')


def run_list():
    """Print every URL, command-like line, amount, NAME= token and credential-shaped value of every tracked text file."""
    served = set(public_inventory())
    amount = re.compile(r'(?:[$¥€]\s*\d[\d,.]*|\b\d[\d,.]*\s*(?:%|atomic|zUSDC|USDC|pathUSD|ETH|SOL|USDG|KiB|MiB|GB|s\b|ms\b|秒|円|base units|per (?:order|purchase|request)))', re.I)
    for name in tracked_files():
        if not readable(name):
            continue
        text, is_binary = read_scan_text(ROOT / name)
        kind = 'binary' if is_binary else 'text'
        print(f'## {name} ({"served" if name in served else "repository only"}, {kind})')
        for label, pattern in (('url', URL), ('command', COMMAND_LINE), ('amount', amount), ('name=', NAME_ASSIGN),
                               ('script', SCRIPT_TOKEN), ('token', TOKEN_VALUE), ('auth', AUTH_VALUE),
                               ('secret=', SECRET_ASSIGN), ('opaque', LONG_OPAQUE)):
            seen = {}
            for match in pattern.finditer(text):
                value = ' '.join(match.group(0).split())
                seen[value] = seen.get(value, 0) + 1
            for value, count in sorted(seen.items()):
                print(f'{label}\t{count}\t{value[:120]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--repo', action='store_true', help='D3/D4 over every tracked text file')
    parser.add_argument('--fixtures', action='store_true', help='self-test against tests/output')
    parser.add_argument('--list', action='store_true', help='print URLs, commands, amounts and NAME= tokens for review')
    args = parser.parse_args()
    if args.fixtures:
        run_fixtures()
        return
    if args.list:
        run_list()
        return
    if args.repo:
        names, errors = run_repo()
        for error in errors:
            print(error)
        if errors:
            sys.exit(1)
        print(f'REPO_OUTPUT_OK D3 shapes/digests and D4 private links over {len(names)} tracked text files; real private repository links in tracked files: 0 (one synthetic fixture occurrence, count-fixed)')
        return
    inventory, errors = run_served()
    for error in errors:
        print(error)
    if errors:
        sys.exit(1)
    print(f'PRIVATE_SOURCE_LINKS_OK served inventory of {len(inventory)} files: ' + ', '.join(inventory))
    print('ARCHIVE_REDIRECT_CONFIG_OK exact expected rule set; every tracked non-site file is redirected to / (302); deployed behaviour not tested')
    print(f'PUBLIC_FILES_OK robots.txt (allow all, Sitemap line), sitemap.xml ({len(SITEMAP_URLS)} URLs), 404.html (noindex, root-absolute references), '
          f'.well-known/security.txt (RFC 9116 fields; Expires in {SECURITY_DAYS_LEFT} days)')
    print('ROOT_CONTRACT_OK v2 ids, headline, subline qualifiers, the hero public line and its link, the limits in "Who sees what", '
          'the disclosure next to every statement about linking, the Router note, Docs v2 links, no npm statement, no V1 wording')


if __name__ == '__main__':
    main()
