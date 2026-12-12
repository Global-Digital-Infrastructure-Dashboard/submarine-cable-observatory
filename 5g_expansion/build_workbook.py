"""Build one Excel workbook from the 5G expansion CSVs (Prof. Shen item 5; user spec 2026-12-11).

  data/5g_expansion_workbook.xlsx
    README              DATA_DICTIONARY.md (markdown tables split into cells) plus build date and row counts
    panel               data/5g_expansion_panel.csv
    ran_vendors         data/5g_expansion_ran_vendors.csv
    gov_stakes          data/5g_expansion_gov_stakes.csv
    vendor_switches     data/5g_expansion_vendor_switches.csv
    spectrum_restr      data/5g_expansion_spectrum_restrictions.csv
    census_list         data/5g_census_operators.csv

Every tab is rebuilt from the CSVs each run (nothing is edited by hand), so rerun it after any fix:
  python3 5g_expansion/build_panel.py && python3 5g_expansion/build_spectrum.py && python3 5g_expansion/build_workbook.py
Header rows are frozen (and the id column on the data tabs), with an autofilter over each table. Numbers that are plain
numbers in the CSV (shares, counts, years, percentages) are written as numbers; ids, URLs, dates and notes stay text.
The workbook is gitignored like the CSVs (it carries the same third-party-sourced values).
Run from the repo root.
"""
import csv, datetime, os, re, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

OUT = 'data/5g_expansion_workbook.xlsx'
TABS = [('panel', 'data/5g_expansion_panel.csv'),
        ('ran_vendors', 'data/5g_expansion_ran_vendors.csv'),
        ('gov_stakes', 'data/5g_expansion_gov_stakes.csv'),
        ('vendor_switches', 'data/5g_expansion_vendor_switches.csv'),
        ('spectrum_restr', 'data/5g_expansion_spectrum_restrictions.csv'),
        ('census_list', 'data/5g_census_operators.csv')]
NUM = re.compile(r'^-?\d+(\.\d+)?$')
TEXT_COLS = re.compile(r'(url|_id$|^operator_id$|date|as_of|_at$|batch|note|name|source)', re.I)
HEAD_FONT, HEAD_FILL = Font(bold=True, color='FFFFFF'), PatternFill('solid', fgColor='305496')
MAX_CELL = 32767   # Excel's cell limit


def cell_value(col, v):
    if v and NUM.match(v) and not TEXT_COLS.search(col) and len(v.lstrip('-').split('.')[0]) <= 12:
        return float(v) if '.' in v else int(v)
    return v[:MAX_CELL]


def write_table(ws, header, rows, freeze_col=1):
    ws.append(header)
    for c in ws[1]:
        c.font, c.fill, c.alignment = HEAD_FONT, HEAD_FILL, Alignment(wrap_text=True, vertical='top')
    for r in rows:
        ws.append([cell_value(h, r.get(h, '')) for h in header])
    for i, h in enumerate(header, 1):
        longest = max([len(h)] + [len(str(r.get(h, ''))) for r in rows[:500]])
        ws.column_dimensions[get_column_letter(i)].width = max(8, min(longest + 2, 45))
    ws.freeze_panes = ws.cell(row=2, column=freeze_col + 1)
    ws.auto_filter.ref = f'A1:{get_column_letter(len(header))}{len(rows) + 1}'


def readme(ws, counts):
    ws.append([f'5G expansion dataset workbook, built {datetime.date.today().isoformat()} by 5g_expansion/build_workbook.py '
               'from the CSVs in data/ (rerun after any fix; do not edit by hand)'])
    ws['A1'].font = Font(bold=True, size=12)
    ws.append([])
    ws.append(['tab', 'source file', 'rows'])
    for c in ws[3]:
        c.font, c.fill = HEAD_FONT, HEAD_FILL
    for tab, path, n in counts:
        ws.append([tab, path, n])
    ws.append([])
    ws.append(['DATA_DICTIONARY.md follows (markdown tables are split into columns)'])
    ws.cell(row=ws.max_row, column=1).font = Font(bold=True)
    for line in open('5g_expansion/DATA_DICTIONARY.md'):
        line = line.rstrip('\n')
        if re.match(r'^\|[-| ]+\|$', line):          # table separator row
            continue
        if line.startswith('|'):
            ws.append([c.strip().replace('`', '') for c in line.strip('|').split('|')])
        else:
            ws.append([line.replace('`', '').replace('**', '')])
            if line.startswith('#'):
                ws.cell(row=ws.max_row, column=1).font = Font(bold=True, size=11 if line.startswith('##') else 12)
    ws.column_dimensions['A'].width = 45
    ws.column_dimensions['B'].width = 120
    ws.column_dimensions['C'].width = 10
    ws.freeze_panes = 'A2'


def main():
    wb = Workbook()
    ws_readme = wb.active
    ws_readme.title = 'README'
    counts = []
    for tab, path in TABS:
        if not os.path.exists(path):
            sys.exit(f'{path} missing: run build_panel.py / build_spectrum.py / census_list.py first')
        with open(path, newline='') as f:
            reader = csv.DictReader(f)
            header, rows = reader.fieldnames, list(reader)
        write_table(wb.create_sheet(tab), header, rows)
        counts.append((tab, path, len(rows)))
    readme(ws_readme, counts)
    wb.save(OUT)
    print(f'{OUT}: ' + ', '.join(f'{t} {n}' for t, _, n in counts))


if __name__ == '__main__':
    main()
