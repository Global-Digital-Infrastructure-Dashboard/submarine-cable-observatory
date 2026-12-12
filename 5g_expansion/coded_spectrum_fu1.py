"""Spectrum/restrictions follow-up fu1 (2026-12-11): vendor-restriction regime for the non-core EU places and the French overseas places.
Commission document: Second report on Member States' progress in implementing the EU Toolbox on 5G Cybersecurity (June 2023; the 15 June 2023
Communication and press page, and the Jan 2026 CSA2 Q&A page, were also read). NONE of them names a country (only counts: 21 Member States with
adopted legislation, 3 under preparation, 3 none; 10 with actual restrictions), so the report cannot confirm or correct Belgium, Italy, Romania
(left as coded: 'yes' from CMS / MIMIT) or Luxembourg (left 'no' from the CMS guide), and cannot code Cyprus, Malta, Latvia, Slovenia (left ND).
Trade press (Euronews, 12 Feb 2024, quoting a Commission spokesperson) says Latvia is among the few that 'actually used' restrictions, but names
no instrument, bindingness or scope, so Latvia stays ND. Slovenia: only drafts (ZEKom-2 TRIS notification; AKOS general act 2023/0634/SI draft); ND.
Aland Islands: no source read says Finnish s.244a applies in Aland; left ND (no change).
France (Loi 2019-810, CPCE L.34-11 to L.34-13): Legifrance blocks fetching (403); the consolidated CPCE was read from codes.droit.org (a
Legifrance-derived rendering by a private site; coordinator: registered as 'other', tier 3). Applicability: L.34-11 covers 'le territoire national'; Constitution art. 73 (Conseil
constitutionnel site): laws apply de plein droit in the overseas departments and regions (Reunion, Guadeloupe, Martinique, French Guiana, Mayotte);
CPCE L.141: 'Le present code est applicable a Mayotte'. Saint-Martin is an art. 74 collectivity (not a department): no source read shows L.34-11
applies there, so it stays ND. Scope coded 'ran' only (the statute names equipment connecting terminals to the mobile radio network, excluding
4G); instrument statute (core panel also lists administrative designation for individual authorisation decisions; not read here); deadline ND.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['conseil-constitutionnel.fr', 'www.conseil-constitutionnel.fr'], 'other': ['codes.droit.org']})
CODED_AT = '2026-12-11'
OVERRIDES = True
CPCE = 'https://codes.droit.org/PDF/Code%20des%20postes%20et%20des%20communications%20électroniques.pdf'
CONST = 'https://www.conseil-constitutionnel.fr/le-bloc-de-constitutionnalite/texte-integral-de-la-constitution-du-4-octobre-1958-en-vigueur'
SCOPE = ("L.34-11: prior authorisation of the Prime Minister for 'l'exploitation sur le territoire national des appareils ... permettant de connecter "
         "les terminaux des utilisateurs finaux au réseau radioélectrique mobile, à l'exception des réseaux de quatrième génération et des générations antérieures'")

def fr(extra):
    return dict(
        vendor_restriction_exists=V('yes', CPCE, SCOPE + '. ' + extra),
        restriction_instrument_type=V(['statute'], CPCE, 'Loi n° 2019-810 of 1 Aug 2019 (CPCE L.34-11 to L.34-13): authorisation regime; refusal for serious risk incl. operator or suppliers under the control of a non-EU State'),
        restriction_bindingness=V('binding', CPCE, 'five years imprisonment and EUR 300,000 fine for operating such equipment without authorisation or against its conditions'),
        restriction_scope=V(['ran'], CPCE, 'statute covers the equipment connecting user terminals to the 5G mobile radio network (RAN); no core/transport element in the text'),
        rip_and_replace_deadline=ND('no replacement deadline in the statute; set case by case in authorisation decisions not read here'),
    )

DEP = "Overseas department: Constitution art. 73 'les lois et règlements sont applicables de plein droit' (Conseil constitutionnel site)."
COUNTRIES = {
    'Reunion': fr(DEP), 'Guadeloupe': fr(DEP), 'Martinique': fr(DEP), 'French Guiana': fr(DEP),
    'Mayotte': fr(DEP + " CPCE L.141: 'Le présent code est applicable à Mayotte.'"),
}
OPERATORS = {}
