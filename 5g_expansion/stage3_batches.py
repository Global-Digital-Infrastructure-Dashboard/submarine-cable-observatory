"""Stage 3 batch plan (2026-12-08): the 204 census main operators in batches of about 10, grouped by parent company so
each parent's government stakes are coded once (Orange, América Movil, Ooredoo/Zain, stc/e&, Vodacom/MTN/Airtel,
Telefónica/Millicom/Liberty, Axian/Iliad/SFR, Digicel/Telstra, ...). The grouping is only for batching, not data.
Rounds of 4 coders (researcher decision 2026-12-08).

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
    # round 3
    'census11': ['Japan|au', 'Japan|NTT Docomo', 'Japan|Softbank', 'Guam N. Mariana Islands|Docomo',
                 'Guam N. Mariana Islands|GTA', 'South Korea|LG U+', 'South Korea|KT', 'South Korea|SK Telecom',
                 'Philippines|Smart', 'Philippines|Globe', 'Philippines|DITO'],
    'census12': ['Hong Kong|3', 'Hong Kong|China Mobile', 'Hong Kong|HKT', 'Hong Kong|SmarTone', 'Macau|China Telecom',
                 'Macau|CTM', 'Taiwan|Asia Pacific Telecom', 'Taiwan|Chunghwa Telecom', 'Taiwan|FET', 'Taiwan|Taiwan Mobile',
                 'Taiwan|Taiwan Star'],
    'census13': ['India|Jio', 'India|Vi', 'Bhutan|Bhutan Telecom', 'Bhutan|Tashicell', 'Sri Lanka|SLT-Mobitel',
                 'Malaysia|DNB', 'Malaysia|U Mobile', 'Cambodia|Smart', 'Cambodia|Cellcard', 'Cambodia|Metfone',
                 'Laos|Unitel', 'Peru|Bitel'],
    'census14': ['Canada|Bell', 'Canada|Eastlink', 'Canada|Freedom Mobile / Vidéotron', 'Canada|Rogers', 'Canada|SaskTel',
                 'Canada|Telus', 'Canada|Xplornet', 'Puerto Rico US Virgin Islands|T-Mobile',
                 'Puerto Rico US Virgin Islands|Aeronet', 'British Virgin Islands|CCT', 'Mexico|AT&T'],
    # round 4
    'census15': ['Russia|Beeline', 'Russia|MegaFon', 'Russia|MTS', 'Russia|T2', 'Kazakhstan|Tele2', 'Armenia|MTS',
                 'Armenia|UCOM', 'Georgia|Cellfie', 'Georgia|MagtiCom', 'Georgia|Silknet', 'Tajikistan|Babilon Mobile'],
    'census16': ['North Macedonia|Telekom', 'Serbia|mts', 'Slovenia|T-2', 'Slovenia|Telekom', 'Slovenia|Telemach',
                 'Albania|One Albania', 'Albania|Vodafone Albania', 'Cyprus|Cytamobile-Vodafone', 'Cyprus|Cablenet',
                 'Andorra|Andorra Telecom', 'Monaco|Monaco Telecom', 'San Marino|TIM'],
    'census17': ['Iceland|Nova', 'Iceland|Sýn', 'Faroe Islands|Faroese Telecom', 'Åland Islands|Ålcom', 'Guernsey|JT',
                 'New Zealand|2degrees', 'New Zealand|One', 'New Zealand|Spark', 'Bermuda|Paradise Mobile'],
    'census18': ['Algeria|Djezzy', 'Angola|Africell', 'Angola|Unitel', 'Egypt|Telecom Egypt', 'Malawi|TNM',
                 'Mauritania|Mattel', 'Mauritania|Chinguitel', 'Mauritania|Rimatel', 'Mauritius|Emtel',
                 'Mauritius|Mauritius Telecom', 'Morocco|Inwi', 'Seychelles|C&W'],
    # round 5
    'census19': ['South Africa|Rain', 'South Africa|Telkom', 'Namibia|MTC', 'Eswatini|Eswatini Mobile',
                 'Lesotho|Econet Telecom Lesotho', 'Argentina|Personal', 'Bolivia|Entel', 'Chile|Entel', 'Chile|WOM',
                 'Colombia|DirecTV', 'Ecuador|CNT', 'Venezuela|Digitel'],
}
ROUNDS = {1: ['census03', 'census04', 'census05', 'census06'], 2: ['census07', 'census08', 'census09', 'census10'],
          3: ['census11', 'census12', 'census13', 'census14'], 4: ['census15', 'census16', 'census17', 'census18'],
          5: ['census19']}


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
