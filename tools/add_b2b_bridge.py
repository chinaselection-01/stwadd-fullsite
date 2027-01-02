# -*- coding: utf-8 -*-
"""Insert a B2B bridge module into consumer-facing buyer-guide articles.

Pure addition: one styled div before the existing inquiry-button unit.
Skips pages that already link the OEM/ODM page or already carry the bridge.
English pages only (root a-*.html); localized versions inherit via later translation.
"""
import re, os, sys, argparse

BRIDGE = (
    '<div class="b2b-bridge" style="background:#f2f4f7;border-left:4px solid #c0392b;'
    'padding:16px 20px;margin:24px 0;line-height:1.7">'
    '<strong>Turn this into a product line.</strong> STWADD is a factory-backed drinkware '
    'supply company in Yongkang, China (est. 2017). We run OEM/ODM bottles and tumblers '
    'from 500 pcs in 304/316 steel \u2014 decoration, tooling, testing and AQL 2.5 QC included. '
    'See our <a href="/oem-odm.html">OEM/ODM capabilities</a>, get the real numbers in our '
    '<a href="/a-how-much-does-it-cost-to-make-custom-water-bottles.html">custom bottle cost '
    'breakdown</a>, or <a href="/contact-us.html">request a quote</a> \u2014 more buyer guides '
    'live in the <a href="/guides/index.html">buyer\u2019s guide library</a>.'
    '</div>\n\n'
)

MARKER = 'package-unit-type="article-contents-button-inquiry"'
CARE = ['clean', 'odor', 'smell', 'rust', 'dent', 'fix', 'repair', 'mold', 'mildew',
        'wash', 'care', 'maintain', 'remove', 'stain', 'leak', 'open', 'stuck', 'lid']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    args = ap.parse_args()

    stats = {'candidates': 0, 'already': 0, 'no_marker': 0, 'multi_marker': 0, 'done': 0}
    problems = []
    for fn in sorted(os.listdir('.')):
        if not (fn.startswith('a-') and fn.endswith('.html')):
            continue
        if not any(k in fn for k in CARE):
            continue
        stats['candidates'] += 1
        s = open(fn, encoding='utf-8').read()
        if 'b2b-bridge' in s or '/oem-odm.html' in s:
            stats['already'] += 1
            continue
        if 'lp-cta' in s:
            stats['already'] += 1  # newer template pages already carry CTA blocks
            continue
        if MARKER not in s:
            stats['no_marker'] += 1
            problems.append((fn, 'no inquiry marker'))
            continue
        if s.count(MARKER) > 1:
            stats['multi_marker'] += 1
            problems.append((fn, f'{s.count(MARKER)} inquiry markers'))
            continue
        idx = s.find(MARKER)
        div_start = s.rfind('<div', 0, idx)
        if div_start < 0:
            problems.append((fn, 'no opening div before marker'))
            continue
        new = s[:div_start] + BRIDGE + s[div_start:]
        # safety: only insertion, everything outside must be identical
        assert s in new.replace(BRIDGE, '', 1) or new.replace(BRIDGE, '', 1) == s
        # html parse check
        from html.parser import HTMLParser
        class P(HTMLParser):
            pass
        p = P(); p.feed(new)
        stats['done'] += 1
        if args.apply:
            open(fn, 'w', encoding='utf-8').write(new)

    print(stats)
    if problems:
        print('problems:')
        for f, m in problems[:20]:
            print('  ', f, '->', m)
    if not args.apply:
        print('(dry run - pass --apply to write)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
