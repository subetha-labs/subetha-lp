#!/usr/bin/env python3
"""Regenerates the fixtures of scripts/check-budget.py (python3 -B tests/budget/generate.py).

Each fixture is a synthetic page with an EN and a JA tree. Sizes are set exactly: the generator
measures what it wrote with the checker's own counter and refuses to write a fixture whose counts
differ from the ones it states in its `<!-- count: ... -->` comments. Failing fixtures are stored
base64-encoded, like the other guards' fixtures.
"""
import base64
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('check_budget', HERE.parent.parent / 'scripts' / 'check-budget.py')
cb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cb)

SECTIONS = [n for n in cb.LIMITS if n != 'chrome']
EN = {'chrome': 20, 'hero': 100, 'problem': 100, 'how-it-works': 100, 'visibility': 100, 'start': 100, 'faq': 100, 'contact': 30}
JA = {'chrome': 40, 'hero': 300, 'problem': 300, 'how-it-works': 300, 'visibility': 300, 'start': 300, 'faq': 300, 'contact': 100}


def w(n, p='w'):
    return ' '.join(f'{p}{i}' for i in range(n))


def j(n):
    return 'あ' * n


def page(en=None, ja=None, *, expect=None, h1=None, lede=None, links_en=3, menu_en=3, links_ja=3, menu_ja=3, faq_en=3,
         extra_en='', extra_ja='', drop_en=None, add_section_en=None, logo=True, counts=()):
    en = {**EN, **(en or {})}
    ja = {**JA, **(ja or {})}
    h1 = h1 if h1 is not None else w(8, 'h')
    lede = lede if lede is not None else w(20, 'l')

    def tree(lang, sizes, fill, nlinks, nmenu, nfaq, extra, footer):
        suf = '' if lang == 'en' else '-ja'
        logo_link = f'<a href="#top{suf}" aria-label="home"></a>' if logo else ''
        out = [f'<div id="{lang}"' + (' lang="ja"' if lang == 'ja' else '') + '>']
        out.append('<header>' + logo_link + '<nav class="nav">' + ' '.join(f'<a href="#s{i}">l</a>' for i in range(nlinks)) + '</nav>'
                   '<details class="mobile-menu"><summary>m</summary><nav aria-label="Mobile navigation">'
                   + ' '.join(f'<a href="#s{i}">l</a>' for i in range(nmenu)) + '</nav></details></header>')
        out.append(f'<main id="top{suf}">')
        for name in SECTIONS:
            n = sizes[name]
            if lang == 'en' and name == drop_en:
                continue
            attrs = 'class="hero"' if name == 'hero' else f'id="{name}{suf}"'
            if name == 'hero' and lang == 'en':
                rest = n - len(h1.split()) - len(lede.split())
                assert rest >= 0
                body = f'<h1>{h1}</h1><p class="hero-lede">{lede}</p><p>{w(rest)}</p>'
            elif name == 'faq':
                body = f'<p>{fill(n)}</p>' + ''.join('<details><summary></summary></details>' for _ in range(nfaq))
            else:
                body = f'<p>{fill(n)}</p>'
            if name == 'problem':
                body += extra
            out.append(f'<section {attrs}>{body}</section>')
        if lang == 'en' and add_section_en:
            out.append(f'<section id="{add_section_en}"><p>{w(5)}</p></section>')
        out.append(f'</main><footer><p>{fill(footer)}</p></footer></div>')
        return ''.join(out)

    def render(footer_en, footer_ja):
        html = '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>' + w(50, 't') + '</title><style>.x{}</style></head><body>\n'
        if expect:
            html += f'<!-- expect: {expect} -->\n'
        for c in counts:
            html += f'<!-- count: {c} -->\n'
        html += tree('en', en, w, links_en, menu_en, faq_en, extra_en, footer_en) + '\n'
        html += tree('ja', ja, j, links_ja, menu_ja, 3, extra_ja, footer_ja) + '\n'
        return html + '<script>var words = "these are not counted";</script></body></html>\n'

    # the header's own text is part of "chrome": size the footer so that chrome hits its target
    base = cb.measure(render(0, 0))
    html = render(en['chrome'] - base['en']['sections']['chrome'], ja['chrome'] - base['ja']['sections']['chrome'])
    m = cb.measure(html)
    for tree_name, sizes in (('en', en), ('ja', ja)):
        for name, n in sizes.items():
            if tree_name == 'en' and name == drop_en:
                continue
            got = m[tree_name]['sections'].get(name)
            extra = extra_en if tree_name == 'en' else extra_ja
            if name == 'problem' and extra:
                continue
            assert got == n, (tree_name, name, n, got)
    return html


def plain(name, html):
    (HERE / name).write_text(html, encoding='utf-8')


def b64(name, html):
    (HERE / name).write_bytes(base64.b64encode(html.encode('utf-8')) + b'\n')


for old in list(HERE.glob('pass-*.html')) + list(HERE.glob('fail-*.b64')):
    old.unlink()

plain('pass-typical.html', page(counts=('en TOTAL 650', 'ja TOTAL 1940')))
plain('pass-at-limit.html', page(en={'chrome': 60, 'hero': 170}, ja={'chrome': 150}, h1=w(14, 'h'), lede=w(40, 'l'), links_en=5, menu_en=5,
                                 links_ja=5, menu_ja=5, faq_en=5, extra_en='<p>since 2026-11-09 and 2026-11-21</p>',
                                 counts=('en chrome 60', 'en hero 170', 'ja chrome 150')))

# every section budget: exactly at the limit passes, one over fails (EN words, JA characters)
for name, (en_limit, ja_limit) in cb.LIMITS.items():
    plain(f'pass-at-limit-{name}.html', page(en={name: en_limit}, ja={name: ja_limit},
                                             counts=(f'en {name} {en_limit}', f'ja {name} {ja_limit}')))
    b64(f'fail-en-over-{name}.html.b64', page(en={name: en_limit + 1}, counts=(f'en {name} {en_limit + 1}',),
                                              expect=f'en: section "{name}" is over budget: {en_limit + 1} words, limit {en_limit}'))
    b64(f'fail-ja-over-{name}.html.b64', page(ja={name: ja_limit + 1}, counts=(f'ja {name} {ja_limit + 1}',),
                                              expect=f'ja: section "{name}" is over budget: {ja_limit + 1} characters, limit {ja_limit}'))

# the page total: every section under its own limit, the sum exactly at the total, then one over
en_total = {'chrome': 60, 'hero': 170, 'problem': 170, 'how-it-works': 200, 'visibility': 350, 'start': 340, 'faq': 150, 'contact': 60}
ja_total = {'chrome': 150, 'hero': 600, 'problem': 500, 'how-it-works': 750, 'visibility': 1300, 'start': 1200, 'faq': 700, 'contact': 200}
assert sum(en_total.values()) == cb.TOTAL[0] and sum(ja_total.values()) == cb.TOTAL[1]
plain('pass-total-at-limit.html', page(en=en_total, ja=ja_total, counts=(f'en TOTAL {cb.TOTAL[0]}', f'ja TOTAL {cb.TOTAL[1]}')))
b64('fail-en-total-one-over.html.b64', page(en={**en_total, 'faq': 151}, ja=ja_total, counts=(f'en TOTAL {cb.TOTAL[0] + 1}',),
                                           expect=f'en: the page is over budget: {cb.TOTAL[0] + 1} words, limit {cb.TOTAL[0]}'))
b64('fail-ja-total-one-over.html.b64', page(en=en_total, ja={**ja_total, 'faq': 701}, counts=(f'ja TOTAL {cb.TOTAL[1] + 1}',),
                                           expect=f'ja: the page is over budget: {cb.TOTAL[1] + 1} characters, limit {cb.TOTAL[1]}'))

# styles are not interpreted: text in a hidden element counts like any other text, so hiding text
# cannot take it out of the budget (the check can only count too much)
b64('fail-en-hidden-attribute-counted.html.b64', page(extra_en=f'<p hidden>{w(500, "x")}</p>', counts=('en problem 600',),
                                                    expect='en: section "problem" is over budget: 600 words'))
b64('fail-en-display-none-counted.html.b64', page(extra_en=f'<p style="display:none">{w(500, "x")}</p>', counts=('en problem 600',),
                                                expect='en: section "problem" is over budget: 600 words'))
b64('fail-ja-hidden-attribute-counted.html.b64', page(extra_ja=f'<div hidden><p>{j(500)}</p></div>', counts=('ja problem 800',),
                                                    expect='ja: section "problem" is over budget: 800 characters'))

b64('fail-en-h1.html.b64', page(h1=w(15, 'h'), expect='en: the headline has 15 words'))
b64('fail-en-lede.html.b64', page(lede=w(41, 'l'), expect='en: the hero subline has 41 words'))
b64('fail-en-links-desktop.html.b64', page(links_en=6, expect='en: 6 header links (desktop)'))
b64('fail-ja-links-menu.html.b64', page(menu_ja=6, expect='ja: 6 header links (menu)'))
b64('fail-en-links-no-logo.html.b64', page(links_en=6, logo=False, expect='en: 6 header links (desktop)'))
# only one logo is exempt, and only outside the navigation: look-alike links count
home = '<a href="#top" aria-label="Home">Home</a>'
in_nav = page(links_en=3, expect='en: 6 header links (desktop)')
assert in_nav.count('<nav class="nav">') == 2
b64('fail-en-links-labelled-home-in-nav.html.b64', in_nav.replace('<nav class="nav">', '<nav class="nav">' + home * 3 + ' ', 1))
second = page(links_en=5, expect='en: 6 header links (desktop)')
b64('fail-en-links-second-logo.html.b64', second.replace('<nav class="nav">', '<a href="#top" aria-label="home again"></a><nav class="nav">', 1))
b64('fail-en-faq.html.b64', page(faq_en=6, expect='en: 6 FAQ items'))
b64('fail-en-date.html.b64', page(extra_en='<p>run on 2026-10-31</p>', expect='en: dated records belong in the Docs, not on this page: 2026-10-31'))
b64('fail-ja-date.html.b64', page(extra_ja='<p>2026-11-25 の記録</p>', expect='ja: dated records belong in the Docs, not on this page: 2026-11-25'))
b64('fail-en-missing-section.html.b64', page(drop_en='start', expect='en: section "start" is missing'))
b64('fail-en-unknown-section.html.b64', page(add_section_en='status', expect='en: section "status" has no budget'))
b64('fail-en-nested-section.html.b64', page(extra_en='<section id="extra"><p>extra</p></section>', expect='en: section "extra" is nested inside another section'))
b64('fail-ja-nested-section.html.b64', page(extra_ja='<section id="extra-ja"><p>追加</p></section>', expect='ja: section "extra-ja" is nested inside another section'))
print('wrote', len(list(HERE.glob('pass-*.html'))), 'pass and', len(list(HERE.glob('fail-*.b64'))), 'fail fixtures')
