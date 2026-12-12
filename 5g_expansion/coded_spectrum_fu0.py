"""Spectrum/restrictions follow-up fu0 (coordinator, 2026-12-11): user rule of 2026-12-11, 'no restriction' only where a
source says so. Audit of the 13 'no' countries (all from the CMS Expert Guide to 5G): 12 quote a statement that no
restriction/ban/policy exists; Mozambique's quote ('No significant comments. Mozambique has welcomed the use of Chinese
technology') does not say no restriction applies, so it becomes ND. Field-level override (build_spectrum.py OVERRIDES).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import ND
CODED_AT = '2026-12-11'
OVERRIDES = True
COUNTRIES = {
    'Mozambique': dict(vendor_restriction_exists=ND(
        "CMS Expert Guide to 5G, Mozambique: 'No significant comments. Mozambique has welcomed the use of Chinese technology' "
        "does not state that no restriction applies (user rule 2026-12-11: 'no' only where a source says so)")),
}
OPERATORS = {}
