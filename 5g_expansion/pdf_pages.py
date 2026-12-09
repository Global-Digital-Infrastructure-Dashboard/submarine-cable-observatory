"""Read a saved PDF a few pages at a time instead of whole (Stage 3 rule, researcher 2026-12-09).

The text is extracted once into FILE.pages.txt next to the PDF in data/5g_direct/BATCH/, with a '=== page N ===' line
before each page; later calls reuse it. Search it for the operator and field, then print only the pages that match.

  python3 5g_expansion/pdf_pages.py find data/5g_direct/census07/x.pdf 'Vodacom' 'subscriber|market share'
      pages where every pattern matches (case-insensitive regexes), with a one-line snippet per hit
  python3 5g_expansion/pdf_pages.py show data/5g_direct/census07/x.pdf 12 13
      the full text of pages 12 and 13 only
"""
import os
import re
import sys

from pypdf import PdfReader


def pages(pdf):
    cache = pdf[:-4] + '.pages.txt' if pdf.lower().endswith('.pdf') else pdf + '.pages.txt'
    if not os.path.exists(cache):
        out = []
        for i, page in enumerate(PdfReader(pdf).pages, 1):
            try:
                text = page.extract_text() or ''
            except Exception as e:  # one bad page shouldn't lose the rest
                text = f'[extraction failed: {e}]'
            out.append(f'=== page {i} ===\n{text}\n')
        with open(cache, 'w') as f:
            f.write(''.join(out))
    parts = re.split(r'^=== page (\d+) ===\n', open(cache).read(), flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def find(pdf, patterns):
    regs = [re.compile(p, re.I) for p in patterns]
    hits = 0
    for n, text in pages(pdf).items():
        if all(r.search(text) for r in regs):
            hits += 1
            m = regs[-1].search(text)
            snippet = ' '.join(text[max(0, m.start() - 100):m.end() + 100].split())
            print(f'p.{n}: …{snippet}…')
    print(f'{hits} matching page(s) of {len(pages(pdf))}')


def show(pdf, nums):
    p = pages(pdf)
    for n in nums:
        print(f'=== page {n} ===\n{p.get(n, "[no such page]")}')


if __name__ == '__main__':
    if len(sys.argv) < 4 or sys.argv[1] not in ('find', 'show'):
        sys.exit(__doc__)
    if sys.argv[1] == 'find':
        find(sys.argv[2], sys.argv[3:])
    else:
        show(sys.argv[2], [int(x) for x in sys.argv[3:]])
