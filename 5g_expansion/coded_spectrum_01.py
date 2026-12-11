"""Spectrum/restrictions batch spectrum01 (12 countries; coded 2026-12-11).

Notes
- Core-panel countries (Belgium, Italy): COUNTRIES entry kept consistent with the core panel (yes, binding); only DIGI,
  Eolo, OpNet carry operator entries.
- Many micro-states have no readable regulator table: ND with a reason (Andorra, Faroe Islands, San Marino, Cyprus
  per-operator blocks, Malta Melita size, Monaco bands). Cyprus winners (Cyta, Epic, Cablenet, Primetel; 460 MHz, EUR 41.6m)
  are known but per-operator blocks only appeared on a blog that now redirects to a spam domain, so not used.
- Luxembourg|Tango: the ILR/government results name Proximus Luxembourg SA (Tango is its brand; not stated on the page).
- Guernsey: the GCRA decision (28 Apr 2026) recommends the allocation to Ofcom, which grants the licence; JT got 2x10 MHz
  at 700 (not the 2x15 requested) and 100 MHz at 3.6 GHz.
- Malta: 3.6 GHz licence PDFs read for GO (3700-3800) and Epic (3500-3600); Melita's licence PDF is a scan (no text).
  Expiry dates are computed as commencement date + the stated 15-year term.
- Italy: Eolo 26 GHz award read on selectra.net (consumer comparison site, borderline source type; flagged).
- Aland: Finland's Act on Electronic Communications Services s.244a applies nationally; that it applies in Aland is not
  stated by the source (assumed: telecom licensing is national there, Self-Government Act consent for licences only).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
CODED_AT = '2026-12-11'
register(domains={
    'government': ['gouvernement.lu', 'mimit.gov.it', 'gcra.gg', 'traficom.fi', 'hankeikkuna.fi', 'mca.org.mt'],
    'news': ['ilsole24ore.com', 'selectra.net', 'cyprusprofile.com'],
    'research_industry_group': ['cms.law'],
})

CMS_LU = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/luxembourg'
LU_GOV = 'https://gouvernement.lu/fr/actualites/toutes_actualites/communiques/2020/07-juillet/22-resultats-5g.html'
CMS_BE = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/belgium'
CMS_MC = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/monaco'
MIMIT_GP = 'https://www.mimit.gov.it/it/comunicazioni/servizi-alle-imprese/tecnologia-5g/golden-power'
SOLE = 'https://en.ilsole24ore.com/art/tlc-a-new-round-of-frequency-allocations-begins-with-a-particular-focus-on-fwa-operators-AJcQ7dx'
SELECTRA = 'https://selectra.net/internet/attualita/mercato/frequenze-5g-26-ghz-eolo-iliad-novembre-2026'
GCRA = 'https://www.gcra.gg/sites/default/files/case-document/5G%20Final%20Decision%20-%20JT%20Spectrum%20-%20non-confidential.pdf'
TRAFICOM = 'https://www.traficom.fi/en/communications/radio-licences-and-frequencies/frequency-planning-and-use/frequencies-and-license'
FI_MEMO = 'https://api.hankeikkuna.fi/asiakirjat/03da2c52-7fe6-4130-a8e3-db3c98595515/693c10b4-85d3-4019-a90f-83bd15aae2c2/MUISTIO_20251219081537.PDF'
MCA_ART = 'https://www.mca.org.mt/articles/assignment-36-ghz-band-submissions-call-expression-interest'
MCA_LIC = 'https://www.mca.org.mt/regulatory/authorizations_licensing/spectrum-licensing'
MCA_GO = 'https://www.mca.org.mt/sites/default/files/pageattachments/MCA-L-21-4277_GO%20plc_3600MHz.pdf'
MCA_EPIC = 'https://www.mca.org.mt/sites/default/files/pageattachments/MCA-L-21-4278_Epic_3600MHz.pdf'
CY_AUC = 'https://developingtelecoms.com/telecom-business/telecom-regulation/10433-cyprus-lines-up-four-bidders-for-5g-spectrum.html'
IS_TP = 'https://telecompaper.com/news/icelandic-watchdog-goes-ahead-with-allocation-of-5g-spectrum-to-nova-siminn-and-vodafone--1329873'

NO_REG = 'no source describing the national vendor regime found'
NO_TABLE = 'no regulator assignment table or award document read for this operator'

COUNTRIES = {
    'Andorra': dict(vendor_restriction_exists=ND(NO_REG), spectrum_award_mechanism=ND('no source on how the 5G spectrum was assigned')),
    'Belgium': dict(
        vendor_restriction_exists=V('yes', CMS_BE, "CMS 5G guide, Belgium: measures stem from the 'Law of 17 February 2022 and its implementing decrees'; restrictions on high-risk suppliers by network segment ('core network, backbone, backhaul, transport or radio access'); consistent with the core panel rows"),
        restriction_instrument_type=V(['statute'], CMS_BE, 'Law of 17 February 2022 (core panel adds administrative designation for some operators; the law covers all operators)'),
        restriction_bindingness=V('binding', CMS_BE, 'statute with ministerial authorisation criteria (Royal Decree of 16 April 2023)'),
        restriction_scope=V(['core', 'ran'], CMS_BE, "core panel scope for Belgian operators; CMS also lists backbone, backhaul and transport segments"),
        rip_and_replace_deadline=ND('core panel has not_disclosed; CMS says restrictions apply only from 1 January 2028 or 1 January 2031 by segment, mapping to elements not stated'),
        spectrum_award_mechanism=V(['auction'], CMS_BE, 'BIPT ran the 700 MHz, 3600 MHz and 1400 MHz processes; 5G auction completed July 2022'),
    ),
    'Cyprus': dict(vendor_restriction_exists=ND(NO_REG),
                   spectrum_award_mechanism=V(['auction'], CY_AUC, 'Department of Electronic Communications auction of 700 MHz and 3.6 GHz lots on 17 Dec 2020')),
    'Faroe Islands': dict(vendor_restriction_exists=ND(NO_REG), spectrum_award_mechanism=ND('no source on how the 5G spectrum was assigned')),
    'Guernsey': dict(vendor_restriction_exists=ND(NO_REG),
                     spectrum_award_mechanism=V(['administrative_allocation'], GCRA, 'GCRA assesses an application under its Spectrum Licensing Framework and recommends to Ofcom, which grants the licence (decision of 28 Apr 2026)')),
    'Iceland': dict(vendor_restriction_exists=ND(NO_REG),
                    spectrum_award_mechanism=V(['administrative_allocation'], IS_TP, 'PTA issued 5G frequency permits to Siminn, Nova and Vodafone Iceland without an auction')),
    'Italy': dict(
        vendor_restriction_exists=V('yes', MIMIT_GP, "MIMIT: under art. 1-bis of decree-law 15 March 2012 n. 21 companies must notify the Prime Minister's Office of plans to acquire 5G goods and services with supplier data; the government may veto or set prescriptions ('esercizio del potere di veto ... o per la formulazione di prescrizioni e condizioni'); applies to every 5G operator incl. FWA ones"),
        restriction_instrument_type=V(['statute'], MIMIT_GP, 'decree-law 21/2012 arts 1-bis and 2 (golden power); core panel codes administrative designation for some Italian operators (case-by-case decisions under it)'),
        restriction_bindingness=V('binding', MIMIT_GP, 'veto power of the government'),
        restriction_scope=ND('golden power reviews all 5G supply contracts; no element list in the source (core panel mostly not_disclosed)'),
        rip_and_replace_deadline=ND('no replacement deadline in the statute; case-by-case prescriptions'),
        spectrum_award_mechanism=V(['auction'], SOLE, '2018 national 5G auction; the 26 GHz low band was tendered by MIMIT in 2025-26 (AGCOM delibera 232/25/CONS)'),
    ),
    'Luxembourg': dict(
        vendor_restriction_exists=V('no', CMS_LU, "CMS 5G guide, Luxembourg: 'There is no official regulatory or political stance against Chinese technology in Luxembourg. However, operators must ensure their networks are secure.'"),
        spectrum_award_mechanism=V(['auction'], LU_GOV, 'ILR auction of 700 MHz and 3600 MHz, 13-18 July 2020, EUR 41.33 million'),
    ),
    'Malta': dict(vendor_restriction_exists=ND(NO_REG),
                  spectrum_award_mechanism=V(['direct_award'], MCA_ART, "MCA: demand 'did not exceed the amount of spectrum available', so 'the MCA shall proceed with the assignment of the 3.6 GHz spectrum directly to the interested candidates' (GO, Melita, Epic)")),
    'Monaco': dict(
        vendor_restriction_exists=V('no', CMS_MC, "CMS 5G guide, Monaco: 'no specific regulation on 5G in Monaco'; 'The Government and Monaco Telecom consider that all providers have potential security vulnerabilities'; Monaco Telecom partnered with Huawei for 5G"),
        spectrum_award_mechanism=V(['direct_award'], CMS_MC, "Monaco Telecom is 'the only operator in Monaco to have access to the frequencies' under a public concession from the Government, renewed 17 May 2021 (15 years + 5 tacit)"),
    ),
    'San Marino': dict(vendor_restriction_exists=ND(NO_REG), spectrum_award_mechanism=ND('no source on how the 5G spectrum was assigned (ITU 2020 profile only says 3.5 and 26 GHz were the key bands to be auctioned)')),
    'Åland Islands': dict(
        # Coordinator 2026-12-11: Finland's s.244a memo (Traficom, 5 Dec 2025) does not say the Act applies in Åland, which
        # legislates its own telecoms under the Autonomy Act; applicability was assumed by the coder, so ND.
        vendor_restriction_exists=ND("only a Finnish (Traficom) source read; it does not say Finland's s.244a applies in Åland"),
        spectrum_award_mechanism=ND('licence table read, but no source on the selection method'),
    ),
}

def ndall(reason):
    return dict(spectrum_low=ND(reason), spectrum_mid=ND(reason), spectrum_high=ND(reason), licenses=ND(reason))

def lu(name_note, mhz_mid):
    return dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 2x10 (partial)'), LU_GOV, 'July 2020 auction result; other (4G) bands not covered by the source' + name_note),
        spectrum_mid=V(dict(mhz=None, label=f'3600 MHz: {mhz_mid} (partial)'), LU_GOV, 'July 2020 auction result; other mid bands not covered by the source'),
        spectrum_high=ND('no 26 GHz assignment in the sources read'),
        licenses=V([dict(band='700 MHz; 3600 MHz', award='2020-07', expiry='not_disclosed', renewal='renewable at least once for 5 years')], CMS_LU,
                   "'The licences are granted for an initial term of fifteen years'; 'renewable at least once for a period of five years' (expiry date not stated)"),
    )

OPERATORS = {
    'Luxembourg|Post': lu('', 110),
    'Luxembourg|Orange': lu('', 110),
    'Luxembourg|Tango': lu('; holder named on the page is Proximus Luxembourg SA (Tango brand)', 100),
    'Belgium|DIGI': ndall('BIPT results list Citymesh Mobile (DIGI Belgium is 51% Digi Romania / 49% Citymesh), not DIGI, and give no MHz; no per-operator table read'),
    'Italy|Eolo': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=ND(NO_TABLE),
        spectrum_high=ND("26 GHz award (18 Nov 2026) read only on selectra.net, a consumer comparison site (banned kind; coordinator 2026-12-11): MIMIT decree to read"),
        licenses=ND('26 GHz award read only on selectra.net (see spectrum_high)'),
    ),
    'Italy|OpNet': ndall('OpNet FWA runs on the WindTre 4G/5G network after the 2024 sale; no assignment table or award names it'),
    'Iceland|Síminn': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=V(dict(mhz=None, label='3.5-3.8 GHz: 100 (3500-3600) (partial)'), IS_TP, 'PTA 5G permits; other mid bands not read'),
        spectrum_high=ND(NO_TABLE),
        licenses=V([dict(band='3500-3600 MHz', award='not_disclosed', expiry='2021-12-31', renewal='not stated')], IS_TP,
                   "'The permits will be valid only until 31 December 2021' (initial permits; later extension not confirmed)"),
    ),
    'Iceland|Nova': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=V(dict(mhz=None, label='3.5-3.8 GHz: 100 (3600-3700) (partial)'), IS_TP, 'PTA 5G permits; other mid bands not read'),
        spectrum_high=ND(NO_TABLE),
        licenses=V([dict(band='3600-3700 MHz', award='not_disclosed', expiry='2021-12-31', renewal='not stated')], IS_TP,
                   "'The permits will be valid only until 31 December 2021' (initial permits; later extension not confirmed)"),
    ),
    'Iceland|Sýn': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=V(dict(mhz=None, label='3.5-3.8 GHz: 100 (3700-3800) (partial)'), IS_TP, 'PTA 5G permits (Vodafone Iceland, now Sýn); other mid bands not read'),
        spectrum_high=ND(NO_TABLE),
        licenses=V([dict(band='3700-3800 MHz', award='not_disclosed', expiry='2021-12-31', renewal='not stated')], IS_TP,
                   "'The permits will be valid only until 31 December 2021' (initial permits; later extension not confirmed)"),
    ),
    'Cyprus|Cytamobile-Vodafone': ndall('2020 auction winners include Cyta but per-operator blocks not in a usable source'),
    'Cyprus|Cablenet': ndall('2020 auction winners include Cablenet but per-operator blocks not in a usable source'),
    'Andorra|Andorra Telecom': ndall(NO_TABLE),
    'Monaco|Monaco Telecom': ndall('CMS guide names no bands or MHz for the concession'),
    'San Marino|TIM': ndall(NO_TABLE),
    'Faroe Islands|Faroese Telecom': ndall(NO_TABLE),
    'Åland Islands|Ålcom': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 2x15 (703-718 / 758-773) (partial)'), TRAFICOM, "Traficom register: Ålands Telekommunikation Ab (Ålcom), province of Åland; other low bands not read"),
        spectrum_mid=V(dict(mhz=None, label='3.5 GHz: 100 (3700-3800) (partial)'), TRAFICOM, 'Traficom register; other mid bands not read'),
        spectrum_high=V(dict(mhz=0, label='none held'), TRAFICOM, "26 GHz: no Åland entries; 'all three licence holders are nationwide, excluding Åland'"),
        licenses=V([dict(band='3700-3800 MHz', award='2020-03-01', expiry='2033-12-31', renewal='not stated'),
                    dict(band='700 MHz', award='2024-12-10', expiry='2033-12-31', renewal='not stated')], TRAFICOM,
                   "validity 1.3.2020-31.12.2033 (3.5 GHz) and 10.12.2024-31.12.2033 (700 MHz); register lists Ålands Telekommunikation Ab, Ålcom's company"),
    ),
    'Guernsey|JT': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 2x10 (703-713 / 758-768) (partial)'), GCRA, 'GCRA final decision 28 Apr 2026 recommends the allocation to Ofcom; other low bands not read'),
        spectrum_mid=V(dict(mhz=None, label='3.6 GHz: 100 (3510-3610) (partial)'), GCRA, 'same decision; other mid bands not read'),
        spectrum_high=ND(NO_TABLE),
        licenses=V([dict(band='700 MHz; 3.6 GHz', award='2026-04', expiry='not_disclosed', renewal='not stated')], GCRA,
                   'GCRA decision recommending to Ofcom; the licence itself is granted by Ofcom (not read)'),
    ),
    'Malta|GO': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=V(dict(mhz=None, label='3.6 GHz: 100 (3700-3800) (partial)'), MCA_GO, 'MCA licence Annex I: 3700-3800 MHz; other mid bands not read'),
        spectrum_high=ND(NO_TABLE),
        licenses=V([dict(band='3700-3800 MHz', award='2021-10-25', expiry='15-year term from commencement (2021-10-25)', renewal='not stated')], MCA_GO,
                   "Commencement Date 25 October 2021, 'Term of Grant: 15 years' (expiry computed)"),
    ),
    'Malta|Epic': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=V(dict(mhz=None, label='3.6 GHz: 100 (3500-3600) (partial)'), MCA_EPIC, 'MCA licence Annex I: 3500-3600 MHz; other mid bands not read'),
        spectrum_high=ND(NO_TABLE),
        licenses=V([dict(band='3500-3600 MHz', award='2021-08-26', expiry='15-year term from commencement (2021-08-26)', renewal='not stated')], MCA_EPIC,
                   "Commencement Date 26 August 2021, 'Term of Grant: 15 years' (expiry computed)"),
    ),
    'Malta|Melita': dict(
        spectrum_low=ND(NO_TABLE),
        spectrum_mid=V(dict(mhz=None, label='3.6 GHz: licence held, size not read (partial)'), MCA_LIC, "MCA lists 'Licence Melita Limited 3600 MHz'; the licence PDF is an image scan"),
        spectrum_high=ND(NO_TABLE),
        licenses=ND('licence PDF is a scan; commencement date and term not readable'),
    ),
}
