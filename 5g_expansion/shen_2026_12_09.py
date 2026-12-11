"""Prof. Shen's answers of 2026-12-09, applied to rows coded before them (census01-12 and the first half).

build_panel.py reads these for any operator whose batch does not set the key itself; a batch coded from round 4 on sets
`share_source`, `network_model`, `wholesale_network` and `parent_group` in each operator dict instead (stage3_coding_brief.md).

  SHARE_SOURCE    share source for coded shares whose source URL is not a government page (a government-page share is
                  'regulator' by default): regulator when the figure is the regulator's whoever republishes it,
                  company_reported for the operator's or its parent's own figure, third_party for first-half figures from
                  an analyst, NGO, academic paper, aggregator or another operator (flagged for the share-gap sweep)
  NETWORK_MODEL   coded rows that are not own_network: (network_model, wholesale_network, note)
  GSA_LAUNCH      gsa_launch_year: the year a GSA report we hold gives for the operator's commercial 5G launch (an SA
                  launch is not a launch year). Every other row is not_disclosed. Keys may be census rows not yet coded.
"""
from census_list import GSA_APR, GSA_AFR, AFR_2025

_REG = ['Uruguay|ANTEL', 'Uruguay|Movistar', 'Uruguay|Claro',            # URSEC counts via TelcoBrief, one regulator table
        'Latvia|LMT', 'Latvia|Tele2', 'Latvia|Bite',                      # SPRK via LSM
        'Iran|MCI', 'Iran|MTN Irancell',                                  # CRA via Digiato
        'Zambia|MTN', 'Zambia|Airtel',                                    # ZICTA via ITWeb Africa
        'Morocco|Maroc Telecom', 'Morocco|Orange',                        # ANRT via Finances News / Orange URD ('source: ANRT')
        'Portugal|MEO', 'Portugal|NOS', 'Portugal|Vodafone Portugal', 'Portugal|DIGI Portugal',   # ANACOM via NOS
        'Croatia|Hrvatski Telekom', 'Croatia|A1 Hrvatska', 'Croatia|Telemach Hrvatska']           # HAKOM via EIZ
_CO = ['Singapore|SIMBA', 'Israel|Cellcom', 'Uganda|MTN', 'Benin|MTN', 'Bangladesh|GP', 'United Arab Emirates|du',
       'Oman|Omantel', 'Kazakhstan|Kcell', 'Senegal|Orange', 'Kuwait|Ooredoo', 'Oman|Ooredoo', 'Congo|MTN', 'South Africa|MTN',
       'Seychelles|Airtel Seychelles',   # Airtel's own registration document (2019), figure sourced to Delta Partners (2018)
       'Comoros|Yas Comores', 'Senegal|Free', 'France|Orange France', 'France|Bouygues Telecom', 'Denmark|3 Denmark',
       'Australia|Optus']                # Singtel FY2026 MD&A, coded 2026-12-09 under rule 4
_THIRD = ['Uzbekistan|Ucell', 'Uzbekistan|Uzbektelecom', 'Uzbekistan|Mobiuz',     # Freedom House citing operator data
          'Israel|Partner', 'Israel|Pelephone', 'Israel|HOT',                     # Cellcom's estimate of its rivals
          'Vietnam|Viettel', 'Vietnam|VinaPhone', 'Vietnam|MobiFone',             # GSMA report
          'Tajikistan|Tcell', 'Tajikistan|MegaFon',                               # computed from TAdviser (aggregator) counts
          'Turkey|Vodafone',                                                      # Computer Weekly, 'roughly 31%'
          'Indonesia|Telkomsel', 'Indonesia|Indosat Ooredoo Hutchison', 'Indonesia|XLSmart',   # academic article
          'Estonia|Elisa Eesti',                                                  # S&P rating report
          'China|China Mobile', 'China|China Unicom', 'China|China Telecom', 'China|China Broadnet']   # TeleGeography
SHARE_SOURCE = {**{k: 'regulator' for k in _REG}, **{k: 'company_reported' for k in _CO}, **{k: 'third_party' for k in _THIRD}}

NETWORK_MODEL = {
    'Brunei|UNN': ('wholesale', 'not_applicable',
                   "UNN (22 Jun 2023): AITI 'together with Unified National Networks (UNN), Datastream Digital (DST), Imagine, and "
                   "Progresif' announced that 5G 'Mobile Services are now available nationwide'; the three retailers sell on UNN"),
}

_TUN = (f"{GSA_AFR}: {AFR_2025} GSA names no operator; the census has exactly three Tunisian operators (Tunisie Telecom, "
        "Orange Tunisie, Ooredoo Tunisie), so GSA's count of three matches the census exactly and the year is read as applying to each (accepted, Shen 2026-12-10)")
GSA_LAUNCH = {
    'Libya|Al-Madar': (2026, GSA_APR),
    'Samoa|Digicel': (2026, GSA_APR),
    'Algeria|Djezzy': (2026, GSA_APR),
    'Cambodia|Smart': (2026, GSA_APR),
    'Tajikistan|Babilon Mobile': (2026, GSA_APR),
    'Ghana|Next-Gen Infraco': (2026, GSA_APR),
    'Namibia|MTC': (2025, f'{GSA_AFR}: {AFR_2025}'),
    'Eswatini|Eswatini Mobile': (2025, f"{GSA_AFR}: {AFR_2025} (GSA's name: Swazi Mobile)"),
    'Tunisia|Tunisie Telecom': (2025, _TUN),
    'Tunisia|Orange Tunisie': (2025, _TUN),
    'Tunisia|Ooredoo Tunisie': (2025, _TUN),
}
