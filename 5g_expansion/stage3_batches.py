"""Stage 3 batch plan (2026-12-08): the 204 census main operators in batches of about 10, grouped by parent company so
each parent's government stakes are coded once (Orange, América Movil, Ooredoo/Zain, stc/e&, Vodacom/MTN/Airtel,
Telefónica/Millicom/Liberty, Axian/Iliad/SFR, Digicel/Telstra, ...). The grouping is only for batching, not data.
Rounds 1-2: 4 coders x ~10 operators (2026-12-08). From round 3: 2 coders x ~5 operators (2026-12-09).

  python3 5g_expansion/stage3_batches.py          check the plan covers every census main row exactly once
  python3 5g_expansion/stage3_batches.py census07 print one batch's operators
"""
import csv
import sys

BATCHES = {
    # calibration (coded 2026-12-08)
    'census01': ['Tunisia|Tunisie Telecom', 'South Africa|Vodacom', 'Gambia|Qcell', 'Oman|Omantel', 'Kazakhstan|Kcell'],
    'census02': ['Peru|Entel', 'Bermuda|One', 'Japan|Rakuten Mobile', 'Fiji|Digicel', 'Iceland|Síminn'],
    # round 1
    'census03': ['Egypt|Orange', 'Morocco|Orange', 'Reunion|Orange', 'Saint-Martin|Orange', 'Senegal|Orange',
                 'Tunisia|Orange Tunisie', 'Guadeloupe|Orange Caraïbe', 'Martinique|Orange Caraïbe',
                 'French Guiana|Orange Caraïbe', 'Mayotte|Orange', 'Liberia|Orange Liberia', 'Moldova|Orange Moldova'],
    'census04': ['Argentina|Claro', 'Chile|Claro', 'Colombia|Claro', 'Guatemala|Claro', 'Mexico|Telcel', 'Peru|Claro',
                 'Puerto Rico US Virgin Islands|Claro', 'Costa Rica|Claro', 'Paraguay|Claro', 'Ecuador|Claro Ecuador',
                 'Serbia|A1', 'Slovenia|A1'],
    'census05': ['Kuwait|Ooredoo', 'Oman|Ooredoo', 'Qatar|Ooredoo', 'Maldives|Ooredoo', 'Algeria|Ooredoo Algeria',
                 'Tunisia|Ooredoo Tunisie', 'Bahrain|Zain', 'Kuwait|Zain', 'Saudi Arabia|Zain', 'Jordan|Zain Jordan',
                 'Oman|Vodafone', 'Qatar|Vodafone'],
    'census06': ['Bahrain|stc', 'Kuwait|stc', 'Saudi Arabia|stc', 'Egypt|e&', 'Saudi Arabia|Mobily', 'Serbia|Yettel',
                 'Morocco|Maroc Telecom', 'Benin|Moov Africa Benin', 'Gabon|Gabon Telecom', 'Bahrain|Batelco',
                 'Maldives|Dhiraagu', 'Jordan|Umniah'],
    # round 2
    'census07': ['Egypt|Vodafone', 'Lesotho|Vodacom', 'Tanzania|Vodacom', 'Congo|MTN', 'Rwanda|MTN', 'South Africa|MTN',
                 'Tanzania|Airtel', 'Gabon|Airtel Gabon', 'Seychelles|Airtel Seychelles', 'India|Airtel'],
    'census08': ['Argentina|Movistar', 'Chile|Movistar', 'Colombia|Movistar', 'Mexico|Movistar', 'Peru|Movistar',
                 'Colombia|Tigo', 'Guatemala|Tigo', 'El Salvador|Tigo', 'Puerto Rico US Virgin Islands|Liberty',
                 'Costa Rica|Liberty Latin America', 'Cayman Islands|FLOW'],
    'census09': ['Tanzania|Tigo', 'Comoros|Yas Comores', 'Senegal|Free', 'Togo|Togocom', 'Reunion|Telco OI', 'Reunion|SRR',
                 'Reunion|Zeop Mobile', 'Guadeloupe|SFR Caraïbe', 'Martinique|SFR Caraïbe', 'French Guiana|SFR Caraïbe',
                 'French Polynesia|Vini', 'French Polynesia|Vodafone'],
    'census10': ['Bermuda|Digicel', 'Cayman Islands|Digicel', 'Samoa|Digicel', 'Tonga|Digicel', 'Australia|Telstra',
                 'Australia|Optus', 'Australia|Vodafone', 'Fiji|Vodafone Fiji', 'Fiji|Telecom Fiji', 'Tonga|TCC',
                 'Nauru|Neotel', 'American Samoa|Bluesky'],
    # Re-split 2026-12-09 (researcher: 5 operators per coder, 2 coders at a time, parents kept together where possible)
    'census11': ['Japan|au', 'Japan|NTT Docomo', 'Guam N. Mariana Islands|Docomo', 'Japan|Softbank', 'Philippines|Smart'],
    'census12': ['South Korea|LG U+', 'South Korea|KT', 'South Korea|SK Telecom', 'Philippines|Globe',
                 'Guam N. Mariana Islands|GTA'],
    'census13': ['Hong Kong|3', 'Hong Kong|China Mobile', 'Hong Kong|HKT', 'Hong Kong|SmarTone', 'Macau|CTM'],
    'census14': ['Taiwan|Asia Pacific Telecom', 'Taiwan|Chunghwa Telecom', 'Taiwan|FET', 'Taiwan|Taiwan Mobile',
                 'Taiwan|Taiwan Star'],
    'census15': ['Macau|China Telecom', 'Philippines|DITO', 'Cambodia|Metfone', 'Laos|Unitel', 'Peru|Bitel'],
    'census16': ['India|Jio', 'India|Vi', 'Bhutan|Bhutan Telecom', 'Bhutan|Tashicell', 'Sri Lanka|SLT-Mobitel'],
    'census17': ['Malaysia|U Mobile', 'Cambodia|Smart', 'Cambodia|Cellcard', 'British Virgin Islands|CCT'],   # DNB moved to census32
    'census18': ['Canada|Bell', 'Canada|Rogers', 'Canada|Telus', 'Canada|SaskTel', 'Canada|Eastlink'],
    'census19': ['Canada|Freedom Mobile / Vidéotron', 'Canada|Xplornet', 'Puerto Rico US Virgin Islands|T-Mobile',
                 'Puerto Rico US Virgin Islands|Aeronet', 'Mexico|AT&T'],
    'census20': ['Russia|MTS', 'Armenia|MTS', 'Russia|MegaFon', 'Russia|Beeline', 'Russia|T2'],
    'census21': ['Kazakhstan|Tele2', 'Armenia|UCOM', 'Georgia|Cellfie', 'Georgia|MagtiCom', 'Georgia|Silknet'],
    'census22': ['North Macedonia|Telekom', 'Serbia|mts', 'Slovenia|Telekom', 'Slovenia|T-2', 'Slovenia|Telemach'],
    'census23': ['Albania|One Albania', 'Albania|Vodafone Albania', 'Cyprus|Cytamobile-Vodafone', 'Cyprus|Cablenet',
                 'Andorra|Andorra Telecom'],
    'census24': ['Monaco|Monaco Telecom', 'San Marino|TIM', 'Iceland|Nova', 'Iceland|Sýn', 'Faroe Islands|Faroese Telecom'],
    'census25': ['New Zealand|2degrees', 'New Zealand|One', 'New Zealand|Spark', 'Åland Islands|Ålcom', 'Guernsey|JT'],
    'census26': ['Algeria|Djezzy', 'Egypt|Telecom Egypt', 'Morocco|Inwi', 'Mauritania|Mattel', 'Mauritania|Chinguitel'],
    'census27': ['Mauritania|Rimatel', 'Mauritius|Emtel', 'Mauritius|Mauritius Telecom', 'Seychelles|C&W', 'Malawi|TNM'],
    'census28': ['Angola|Africell', 'Angola|Unitel', 'Namibia|MTC', 'Eswatini|Eswatini Mobile',
                 'Lesotho|Econet Telecom Lesotho'],
    'census29': ['South Africa|Rain', 'South Africa|Telkom', 'Bermuda|Paradise Mobile', 'Tajikistan|Babilon Mobile'],
    'census30': ['Argentina|Personal', 'Bolivia|Entel', 'Chile|Entel', 'Chile|WOM'],
    'census31': ['Colombia|DirecTV', 'Ecuador|CNT', 'Venezuela|Digitel'],
    # Wholesale rule (Prof. Shen, 2026-12-09): each wholesale network with its retailers, so the network's vendors are coded once
    # and reused 'via <network>' on the retail rows.
    'census32': ['Malaysia|DNB', 'Malaysia|CelcomDigi', 'Malaysia|Maxis', 'Malaysia|unifi Mobile', 'Malaysia|YTL Yes'],
    'census33': ['Belarus|beCloud', 'Belarus|life:)', 'Brunei|DST', 'Brunei|imagine', 'Brunei|Progresif'],
    'census34': ['Ghana|Next-Gen Infraco', 'South Africa|Comsol', 'Australia|NBN Co'],
}
ROUNDS = {1: ['census03', 'census04', 'census05', 'census06'], 2: ['census07', 'census08', 'census09', 'census10']}
ROUNDS.update({3 + i: [f'census{n:02d}' for n in (11 + 2 * i, 12 + 2 * i) if n <= 34] for i in range(12)})   # rounds 3-14


def check():
    with open('data/5g_census_operators.csv') as f:
        main = [f"{r['country']}|{r['operator']}" for r in csv.DictReader(f) if r['provisional_sample_status'] == 'main']
    planned = [o for ops in BATCHES.values() for o in ops]
    dup = sorted({o for o in planned if planned.count(o) > 1})
    assert not dup, f'in two batches: {dup}'
    assert set(planned) == set(main), (f'missing: {sorted(set(main) - set(planned))}; '
                                       f'not main: {sorted(set(planned) - set(main))}')
    assert sorted(b for bs in ROUNDS.values() for b in bs) == sorted(set(BATCHES) - {'census01', 'census02'})
    print(f'{len(planned)} operators in {len(BATCHES)} batches; every census main row exactly once')


if __name__ == '__main__':
    if len(sys.argv) > 1:
        print('\n'.join(BATCHES[sys.argv[1]]))
    else:
        check()
