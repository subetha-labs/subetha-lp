#!/usr/bin/env python3
"""Size budgets for the landing page (index.html).

The page states the point and links to the Docs for detail. This check keeps it that way: when a
section grows past its budget, move the detail to the Docs page that owns it, or raise the budget
here with a reason (DESIGN_NOTES.md, "Revision of 2026-12-01").

What is counted
- English: words of the visible text of the EN tree (<div id="en">): split on whitespace after
  inline tags are removed without inserting a space and block tags are replaced by a space.
  Collapsed FAQ answers count, and so does text in an element that is hidden by the `hidden`
  attribute or by CSS: the check does not interpret styles, so it can only count too much, never
  too little. Not counted: script, style, svg, template, comments, attributes, <title> and <meta>.
- Japanese: characters of the visible text of the JA tree (<div id="ja">), whitespace excluded.
- Sections are the <section> elements of each tree, named by id (the hero by its class); the
  tree's own <header> and <footer> are counted together as "chrome".

Usage
  python3 -B scripts/check-budget.py              # check index.html
  python3 -B scripts/check-budget.py --fixtures   # run tests/budget/
  python3 -B scripts/check-budget.py --report     # print the counts and exit 0
"""
import base64
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# section -> (EN words, JA characters). "start" and "visibility" are reasoned exceptions to the
# 250-word rule of thumb: "visibility" holds the full statement of limits in one place, and
# "start" holds the three reader entries plus the Router note with its mandatory scope.
LIMITS = {
    'chrome': (60, 150),
    'hero': (170, 600),
    'problem': (170, 500),
    'how-it-works': (200, 750),
    'visibility': (350, 1300),
    'start': (340, 1200),
    'faq': (250, 900),
    'contact': (60, 200),
}
TOTAL = (1500, 5400)
H1_WORDS = 14
LEDE_WORDS = 40
HEADER_LINKS = 5
FAQ_ITEMS = 5
ALLOWED_DATES = {'2026-11-09', '2026-11-21'}

SKIP = {'script', 'style', 'svg', 'template', 'title'}
INLINE = {'a', 'abbr', 'b', 'bdi', 'bdo', 'cite', 'code', 'data', 'dfn', 'em', 'i', 'kbd', 'mark', 'q', 's', 'samp',
          'small', 'span', 'strong', 'sub', 'sup', 'time', 'u', 'var', 'wbr'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
DATE = re.compile(r'20\d\d-\d\d-\d\d')


class Page(HTMLParser):
    """Collects, per language tree, the visible text of each section and a few structural counts."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []  # (tag, attrs)
        self.text = {'en': {}, 'ja': {}}
        self.h1 = {'en': [], 'ja': []}
        self.lede = {'en': [], 'ja': []}
        self.links = {'en': {'desktop': 0, 'menu': 0}, 'ja': {'desktop': 0, 'menu': 0}}
        self.faq = {'en': 0, 'ja': 0}
        self.nested = {'en': [], 'ja': []}
        self._logo_seen = {'en': False, 'ja': False}

    # --- where are we?
    def _tree(self):
        for tag, attrs in self.stack:
            if tag == 'div' and attrs.get('id') in ('en', 'ja'):
                return attrs['id']
        return None

    def _inside(self, pred):
        return any(pred(tag, attrs) for tag, attrs in self.stack)

    def _section(self):
        tree_seen = False
        for tag, attrs in self.stack:
            if tag == 'div' and attrs.get('id') in ('en', 'ja'):
                tree_seen = True
                continue
            if not tree_seen:
                continue
            if tag in ('header', 'footer'):
                return 'chrome'
            if tag == 'section':
                sid = attrs.get('id') or ''
                if sid.endswith('-ja'):
                    sid = sid[:-3]
                if not sid and 'hero' in (attrs.get('class') or '').split():
                    sid = 'hero'
                return sid or '(section without id)'
        return None

    def _add(self, s):
        tree = self._tree()
        if tree is None or self._inside(lambda t, a: t in SKIP):
            return
        section = self._section()
        if section is None:
            section = '(outside any section)'
        self.text[tree].setdefault(section, []).append(s)
        if self._inside(lambda t, a: t == 'h1'):
            self.h1[tree].append(s)
        if self._inside(lambda t, a: 'hero-lede' in (a.get('class') or '').split()):
            self.lede[tree].append(s)

    # --- parser events
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in INLINE:
            self._add(' ')
        tree = self._tree()
        if tree and tag == 'section' and self._inside(lambda t, a: t == 'section'):
            self.nested[tree].append(attrs.get('id') or attrs.get('class') or '(no id)')
        if tree and tag == 'a' and attrs.get('href') is not None and self._inside(lambda t, a: t == 'header'):
            # The logo is the one header link that is not navigation: outside any <nav>, pointing at
            # the top of its own tree, labelled instead of holding text. At most one per tree is
            # exempt; every other header link counts, whatever it looks like.
            in_nav = self._inside(lambda t, a: t == 'nav')
            logo = (not in_nav and not self._logo_seen[tree] and 'aria-label' in attrs
                    and attrs.get('href') == ('#top' if tree == 'en' else '#top-ja'))
            if self._inside(lambda t, a: t == 'details' and 'mobile-menu' in (a.get('class') or '').split()):
                self.links[tree]['menu'] += 1
            elif logo:
                self._logo_seen[tree] = True
            else:
                self.links[tree]['desktop'] += 1
        if tree and tag == 'details' and self._section() == 'faq':
            self.faq[tree] += 1
        if tag not in VOID:
            self.stack.append((tag, attrs))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag not in INLINE:
            self._add(' ')

    def handle_data(self, data):
        self._add(data)


def words(parts):
    return len(''.join(parts).split())


def chars(parts):
    return len(re.sub(r'\s', '', ''.join(parts)))


def measure(html):
    page = Page()
    page.feed(html)
    page.close()
    out = {}
    for tree, count in (('en', words), ('ja', chars)):
        sections = {name: count(parts) for name, parts in page.text[tree].items()}
        sections = {name: n for name, n in sections.items() if n or name in LIMITS}
        text = ''.join(''.join(parts) for parts in page.text[tree].values())
        out[tree] = {
            'sections': sections,
            'total': sum(sections.values()),
            'h1': words(page.h1[tree]),
            'lede': words(page.lede[tree]),
            'links': page.links[tree],
            'faq': page.faq[tree],
            'dates': sorted(set(DATE.findall(text))),
            'nested': page.nested[tree],
        }
    return out


def problems(html):
    m = measure(html)
    errors = []
    for i, tree in enumerate(('en', 'ja')):
        unit = 'words' if tree == 'en' else 'characters'
        t = m[tree]
        for name in LIMITS:
            if name not in t['sections']:
                errors.append(f'{tree}: section "{name}" is missing')
        for name, n in t['sections'].items():
            if name not in LIMITS:
                errors.append(f'{tree}: section "{name}" has no budget ({n} {unit}); add it to LIMITS with a reason')
            elif n > LIMITS[name][i]:
                errors.append(f'{tree}: section "{name}" is over budget: {n} {unit}, limit {LIMITS[name][i]}')
        for name in t['nested']:
            errors.append(f'{tree}: section "{name}" is nested inside another section; give it its own budget at the top level')
        if t['total'] > TOTAL[i]:
            errors.append(f'{tree}: the page is over budget: {t["total"]} {unit}, limit {TOTAL[i]}')
        for kind in ('desktop', 'menu'):
            if t['links'][kind] > HEADER_LINKS:
                errors.append(f'{tree}: {t["links"][kind]} header links ({kind}), limit {HEADER_LINKS}')
        if t['faq'] > FAQ_ITEMS:
            errors.append(f'{tree}: {t["faq"]} FAQ items, limit {FAQ_ITEMS}')
        extra = [d for d in t['dates'] if d not in ALLOWED_DATES]
        if extra:
            errors.append(f'{tree}: dated records belong in the Docs, not on this page: {", ".join(extra)}')
    if m['en']['h1'] > H1_WORDS:
        errors.append(f'en: the headline has {m["en"]["h1"]} words, limit {H1_WORDS}')
    if m['en']['lede'] > LEDE_WORDS:
        errors.append(f'en: the hero subline has {m["en"]["lede"]} words, limit {LEDE_WORDS}')
    return errors, m


def report(m):
    for i, tree in enumerate(('en', 'ja')):
        unit = 'words' if tree == 'en' else 'chars'
        t = m[tree]
        for name in list(LIMITS) + [n for n in t['sections'] if n not in LIMITS]:
            limit = LIMITS.get(name, (None, None))[i]
            print(f'  {tree} {name:<24} {t["sections"].get(name, 0):>6} {unit} (limit {limit})')
        print(f'  {tree} {"TOTAL":<24} {t["total"]:>6} {unit} (limit {TOTAL[i]})')
        print(f'  {tree} h1 {t["h1"]} words, subline {t["lede"]} words, header links {t["links"]}, FAQ {t["faq"]}, dates {t["dates"]}')


REQUIRED_FIXTURES = (
    'pass-typical.html', 'pass-at-limit.html', 'pass-total-at-limit.html',
    *(f'pass-at-limit-{name}.html' for name in LIMITS),
    *(f'fail-{tree}-over-{name}.html.b64' for tree in ('en', 'ja') for name in LIMITS),
    'fail-en-total-one-over.html.b64', 'fail-ja-total-one-over.html.b64',
    'fail-en-h1.html.b64', 'fail-en-lede.html.b64', 'fail-en-links-desktop.html.b64', 'fail-ja-links-menu.html.b64',
    'fail-en-links-no-logo.html.b64', 'fail-en-links-labelled-home-in-nav.html.b64', 'fail-en-links-second-logo.html.b64',
    'fail-en-faq.html.b64', 'fail-en-date.html.b64', 'fail-ja-date.html.b64',
    'fail-en-missing-section.html.b64', 'fail-en-unknown-section.html.b64', 'fail-en-nested-section.html.b64',
    'fail-ja-nested-section.html.b64', 'fail-en-hidden-attribute-counted.html.b64', 'fail-en-display-none-counted.html.b64',
    'fail-ja-hidden-attribute-counted.html.b64',
)
COUNT = re.compile(r'<!-- count: (en|ja) (\S+) (\d+) -->')


def run_fixtures():
    directory = ROOT / 'tests' / 'budget'
    names = sorted(p.name for p in directory.iterdir() if p.is_file() and p.name.startswith(('pass-', 'fail-')))
    for required in REQUIRED_FIXTURES:
        assert required in names, f'missing budget fixture: {required}'
    for name in names:
        raw = (directory / name).read_bytes()
        if name.startswith('fail-'):
            assert name.endswith('.b64'), f'{name}: fail fixtures are stored base64-encoded'
        text = base64.b64decode(raw).decode('utf-8') if name.endswith('.b64') else raw.decode('utf-8')
        errors, m = problems(text)
        # a fixture may state what it is meant to measure, so that a passing fixture cannot pass by accident
        for tree, key, n in COUNT.findall(text):
            got = m[tree]['total'] if key == 'TOTAL' else m[tree]['sections'].get(key)
            assert got == int(n), f'{name}: expected {tree} {key} = {n}, measured {got}'
        if name.startswith('pass-'):
            assert not errors, f'{name}: expected no problem, got {errors}'
        else:
            expect = re.search(r'<!-- expect: (.*?) -->', text)
            assert expect, f'{name}: no expect comment'
            assert any(expect.group(1) in e for e in errors), f'{name}: expected "{expect.group(1)}" in {errors}'
    print(f'BUDGET_FIXTURES_OK {len(names)} fixtures')


def main():
    if '--fixtures' in sys.argv:
        run_fixtures()
        return
    errors, m = problems((ROOT / 'index.html').read_text(encoding='utf-8'))
    if '--report' in sys.argv:
        report(m)
        for e in errors:
            print('  would fail:', e)
        return
    if errors:
        report(m)
        for e in errors:
            print('BUDGET:', e, file=sys.stderr)
        sys.exit(1)
    print(f'BUDGET_OK en {m["en"]["total"]} words (limit {TOTAL[0]}), ja {m["ja"]["total"]} characters (limit {TOTAL[1]}); '
          f'h1 {m["en"]["h1"]} words, subline {m["en"]["lede"]} words, FAQ {m["en"]["faq"]}')


if __name__ == '__main__':
    main()
