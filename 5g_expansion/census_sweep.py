"""List-gap sweep results (Part B, 2026-12-08), applied by census_list.py.

The sweep (5g_expansion/listgap_searches.py, Perplexity sonar-pro, cached in data/5g_expansion_searches.jsonl under
'exp|gap|') only pointed at operators. Nothing here rests on the sweep's answer alone: every row cites a page we read
(operator release, regulator, or dated news report), with the date and a short verbatim quote. Launch years come only
from a source that dates the commercial launch, never from an SA, trial, licence or deployment-start date.

  SWEEP_MAIN   existing census rows (Wikipedia pre-commercial, or GSA candidates) moved to main
  SWEEP_ADD    operators not on the Wikipedia revision: 'main' (dated commercial launch read) or 'check' (a source we
               read says 5G is live, but undated, not clearly commercial, or limited to a pilot site)
  SWEEP_HELD   leased/wholesale-network cases held for Prof. Shen (not census rows)
  SWEEP_FLAGS  notes on existing rows that stay as they are
"""

SWEEP = 'list-gap sweep 2026-12-08 (Perplexity pointer; source read)'


def src(url, date, quote):
    return f"{url} ({date}): '{quote}'"


# key (country|operator as in the census) -> (launch as stated, source)
SWEEP_MAIN = {
    # GSA candidates (GSA is the list source; the launch source dates the commercial launch)
    'Armenia|UCOM': ('1 Nov 2024', src('https://old.ucom.am/en/news/2024/11/01/ucom-launches-5g-network-across-nine-armenian-cities/646',
                                       '1 Nov 2024', 'The new high-speed network is accessible to all subscribers of prepaid, postpaid, and corporate mobile plans')),
    'Costa Rica|Liberty Latin America': ('Mar 2026', src('https://www.ericsson.com/en/press-releases/latin-america/2026/liberty-and-ericsson-enhance-5g-coverage-to-key-regions-and-tourist-communities-in-costa-rica',
                                                         '3 Mar 2026', 'announces the commercial launch of the first sites of its 5G network in Costa Rica across multiple regions')),
    'Costa Rica|Claro': ('Sep 2025', src('https://www.claro.cr/institucional/Claro-lanza-la-red-5G/', '18 Sep 2025',
                                         'todos los clientes Claro, tanto postpago como prepago tendrán acceso a la red 5G sin necesidad de cambiar de plan')),
    'Namibia|MTC': ('Aug 2025', src('https://thebrief.com.na/2025/09/loc8-to-launch-5g-network-in-namibia-by-early-2026/', '18 Sep 2025',
                                    'MTC became the first operator to launch 5G in Namibia in August 2025.')),
    'Eswatini|Swazi Mobile': ('Mar 2025', src('https://esimwatchdog.com/cheapest-esim-eswatini/', 'undated retailer page (secondary)',
                                                 'Eswatini Mobile announced its 5G launch in March 2025, starting in Matsapha and Manzini')
                                 + "; name: https://shop.eswatinimobile.co.sz/about-us/: 'Eswatini Mobile Limited (formerly known as Swazi Mobile Limited)'"),
    # Wikipedia pre-commercial rows
    'Tunisia|Tunisie Telecom': ('14 Feb 2025', src('https://www.telecompaper.com/news/tunisian-operators-launch-5g-services--1527944', '18 Feb 2025',
                                                   'Tunisie Telecom started running 5G in every region of the country at midnight on 14 February.')),
    'Congo|MTN': ('Nov 2024', src('https://www.mtn.com/mtn-group-extends-the-magic-of-5g-technology-to-benin-and-congo-brazzaville/', '25 Nov 2024',
                                  'MTN Group is pleased to announce the official commercial launch of 5G networks in Benin and the Republic of Congo')),
    'Ecuador|CNT': ('8 Oct 2025', src('https://www.mobileworldlive.com/spanish/cnt-enciende-la-primera-red-5g-de-ecuador-antes-que-las-operadoras-privadas/',
                                      '8 Oct 2025', 'encendió oficialmente este miércoles 8 de octubre la primera red 5G comercial del país')),
    'Fiji|Digicel': ('15 Sep 2025', src('https://www.digicelpacific.com/news/the-dawn-of-5g-digicel-fiji-powers-up-parts-of-suva-nadi-lautoka-ushering-in-a-ne',
                                        '15 Sep 2025', 'Digicel Fiji has launched its 5G network in Suva, Nadi and Lautoka')),
    'Georgia|MagtiCom': ('by 23 Oct 2024', src('https://www.magticom.ge/en/5gpress', '23 Oct 2024',
                                               'The latest generation 5G network from Magti is now available in almost all of Georgia.')),
    'Lesotho|Vodacom': ('25 Aug 2018', src('https://vodacom.com/news-article.php?articleID=4513', '25 Aug 2018',
                                           'created Africa’s first standards-based, commercial 5G service in Lesotho')),
    'Mauritania|Mattel': ('9 Nov 2026', src('https://www.mattel.mr/fr/actualit%C3%A9/mattel-acc%C3%A9l%C3%A8re-la-transformation-num%C3%A9rique-en-mauritanie-avec-le-lancement-commercial-de',
                                            '10 Nov 2026', 'le lancement commercial de son réseau 5G')),
    'Senegal|Free': ('Mar 2024', 'GSMA Intelligence, 5G in Africa 2025 (https://www.gsma.com/about-us/regions/africa/wp-content/uploads/2025/10/5G-in-Africa-v4-FINAL.pdf), '
                                 "p.23: 'In March 2024, Free became the first operator to launch commercial 5G fixed and mobile services in Senegal.'"),
    'Gabon|Gabon Telecom': ('26 Oct 2026 (trades as Moov Africa Gabon Télécom)',
                            src('https://www.gabonreview.com/gabon-moov-africa-gabon-telecom-lance-la-5g-dans-le-grand-libreville-et-a-port-gentil/',
                                'Oct 2026', 'Moov Africa Gabon Télécom lance la 5G dans le Grand Libreville et à Port-Gentil')
                            + ' (headline; official national launch 26 Oct 2026 at Gabon Digital Week)'),
}
# GSA candidates the sweep could not confirm as a commercial launch: stay 'check', with the source read.
# Researcher decision 2026-12-08: JT Jersey matches the other 'first sites live, not clearly commercial' rows.
SWEEP_CHECK = {
    'Jersey|JT': ('May 2025 first sites live, commercial sale not explicit', src('https://www.ericsson.com/en/press-releases/3/2025/jersey-telecoms-new-5g-network-goes-live',
                                                                  '27 May 2025', 'with the first sites going live on the new 5G network over the weekend')),
}
SWEEP_RENAME = {'Eswatini|Swazi Mobile': 'Eswatini Mobile'}   # GSA's name -> the operator's own name

R = dict(AF='Africa', LA='Latin America & Caribbean', AP='Asia-Pacific', ME='Middle East',
         EE='Central Asia & Eastern Europe', WE='Western Europe', NA='North America')

# (region, country, operator, status, launch as stated, source, territory, note)
SWEEP_ADD = [
    # ---- main: dated commercial launch, source read ----
    ('AF', 'Algeria', 'Ooredoo Algeria', 'main', 'Dec 2025', src('https://techafricanews.com/2025/12/05/ooredoo-algeria-and-zte-launch-landmark-5g-commercial-service-in-algiers',
        '5 Dec 2025', 'has officially launched 5G commercial services in Algiers'), False, ''),
    ('AF', 'Benin', 'Moov Africa Benin', 'main', '24 Apr 2026', src('https://www.ecofinagency.com/news-digital/2704-55043-moov-africa-benin-enters-5g-race-as-telecom-competition-intensifies',
        '27 Apr 2026', 'Moov Africa Benin launched its commercial 5G services on April 24.'), False, ''),
    ('AP', 'Cambodia', 'Cellcard', 'main', '1 Jan 2026', src('https://www.telecomreviewasia.com/news/service-news/27965-cambodia-launches-nationwide-5g-services-starting-january-2026',
        'posted 2 Jan 2026', 'customers of these three mobile operators will be able to access 5G services from 12:01 a.m. on January 1, 2026.'), False,
        'the three operators are Smart, Cellcard and Metfone'),
    ('AP', 'Cambodia', 'Metfone', 'main', '1 Jan 2026', src('https://www.telecomreviewasia.com/news/service-news/27965-cambodia-launches-nationwide-5g-services-starting-january-2026',
        'posted 2 Jan 2026', 'customers of these three mobile operators will be able to access 5G services from 12:01 a.m. on January 1, 2026.'), False,
        'Metfone is Viettel Cambodia'),
    ('AP', 'Fiji', 'Vodafone Fiji', 'main', '15 Sep 2025', src('https://www.vodafone.com.fj/about/about-us/media-releases/media-release-2025/vodafone-fiji-goes-live-with-5g',
        '12 Sep 2025', 'Vodafone Fiji is proud to announce that it will officially go LIVE on 5G, effective September 15, 2025.'), False, ''),
    ('AP', 'French Polynesia', 'Vini', 'main', '18 Aug 2025', "Vini/ONATi press kit 'Lancement de la 5G Vini', 18 Aug 2025 "
        "(https://www.vini.pf/sites/default/files/2025-08/Dossier%20de%20presse%20-%20Lancement%20de%20la%205G%20Vini.pdf): "
        "'La 5G a été intégrée à plusieurs offres, y compris prépayées, sans surcoût pour les clients.'", True, 'Vini is ONATi'),
    ('AP', 'Laos', 'Unitel', 'main', 'Nov 2024', src('https://en.vietnamplus.vn/viettels-subsidiary-a-success-model-in-vietnam-laos-economic-cooperation-post304325.vnp',
        '20 Nov 2024', 'Unitel launched its 5G services'), False, 'Viettel subsidiary (Star Telecom)'),
    ('AF', 'Lesotho', 'Econet Telecom Lesotho', 'main', '22 Feb 2024', src('https://www.ecofinagency.com/telecom/2702-45216-econet-lesotho-rolls-out-5g-technology-following-vodacoms-lead',
        '27 Feb 2024', 'announced on February 22 that it has launched fifth-generation (5G) mobile technology in the country.'), False, ''),
    ('AF', 'Mauritania', 'Chinguitel', 'main', '1 Jun 2026', src('https://sudatel.sd/en/news-and-announcement/chinguitel-leads-digital-transformation-with-the-launch-of-mauritanias-first-5g-services/',
        '1 Jun 2026', 'Chinguitel today announced the official commercial launch of 5G services in Mauritania'), False, ''),
    ('AF', 'Mauritania', 'Rimatel', 'main', '27 Oct 2026', src('https://eng.madar.mr/maghreb/mauritania/mauritania-rimatel-launches-5g-nouakchott-nouadhibou-rosso-prefix-7-orange-deal-20261027',
        '27 Oct 2026', 'Rimatel launched its 5G network on Tuesday, October 27, 2026, in three cities'), False, ''),
    ('LA', 'Peru', 'Bitel', 'main', 'Jan 2025 (weak: "launch", not "commercial")', src('https://www.zte.com.cn/global/about/news/zte-and-bitel-revolutionize-perus-telecom-landscape-with-groundbreaking-collaboration',
        '20 Jan 2025', "Bitel marks a milestone in Peru's connectivity with the launch of its 5G network."), False, 'Viettel subsidiary'),
    ('AF', 'Reunion', 'SRR', 'main', '2 Aug 2022', 'https://www.reunionenclair.re/reseau-mobile (ARCEP data to Q2 2026, 3 Nov 2026), table '
        "'Première ouverture 5G': 'SRR ... 2 août 2022'", True, 'SFR Réunion'),
    ('AF', 'Reunion', 'Telco OI', 'main', '3 Aug 2023', 'https://www.reunionenclair.re/reseau-mobile (ARCEP data to Q2 2026, 3 Nov 2026), table '
        "'Première ouverture 5G': 'Telco OI ... 3 août 2023'", True, 'Free Réunion'),
    ('AF', 'Reunion', 'Zeop Mobile', 'main', '16 Sep 2025', 'https://www.reunionenclair.re/reseau-mobile (ARCEP data to Q2 2026, 3 Nov 2026), table '
        "'Première ouverture 5G' and text: 'la plus récente du 16 septembre 2025'", True, ''),
    ('AF', 'Senegal', 'Orange', 'main', 'Mar 2024 FWA; Jun 2024 mobile', 'GSMA Intelligence, 5G in Africa 2025 (https://www.gsma.com/about-us/regions/africa/wp-content/uploads/2025/10/5G-in-Africa-v4-FINAL.pdf), '
        "p.23: 'Orange Senegal also launched a commercial 5G FWA service in March 2024, before going live with its 5G mobile service in June 2024.'", False, 'Sonatel'),
    ('AF', 'Seychelles', 'Airtel Seychelles', 'main', '3 Jul 2026', src('https://www.nation.sc/articles/31374/airtel-seychelles-launches-5g-network-and-partners-with-sbc-by-vidya-gappy',
        '4 Jul 2026', 'Airtel Seychelles has officially launched its highly anticipated 5G services'), False, ''),
    ('AP', 'Sri Lanka', 'SLT-Mobitel', 'main', 'Dec 2025', src('https://www.slt.lk/reports-html/annual/2025/steering_with_vision_and_resolve/group_chairman_s_review.html',
        'SLT Annual Report 2025', 'the commercial launch of 5G in December 2025'), False, ''),
    ('AF', 'Tunisia', 'Ooredoo Tunisie', 'main', 'Feb 2025 (week before 17 Feb)', src('https://www.telecompaper.com/news/tunisian-operators-launch-5g-services--1527944',
        '18 Feb 2025', 'Tunisian mobile operators Orange, Ooredoo and Tunisie Telecom all have officially launched'), False,
        'also SAMENA Daily 17 Feb 2025 (samenacouncil.org/samena_daily_news?news=104454)'),
    ('AF', 'Tunisia', 'Orange Tunisie', 'main', 'Feb 2025 (Friday before 17 Feb)', src('https://www.samenacouncil.org/samena_daily_news?news=104454',
        '17 Feb 2025', 'Orange Tunisia, which unveiled its 5G service on Friday'), False, 'Telecompaper 18 Feb 2025: all three officially launched'),
    ('WE', 'Cyprus', 'Cablenet', 'main', 'Jan 2026', src('https://cablenet.com.cy/en/cablenet-sets-new-standards-in-mobile-connectivity-with-the-launch-of-5g-unlimited-plans/',
        '22 Jan 2026', 'Available nationwide across all Cablenet stores and online, the new 5G Unlimited plans'), False, ''),
    ('ME', 'Jordan', 'Zain Jordan', 'main', 'Dec 2023', src('https://www.jordanpulse.com/article/2869', '6 Dec 2023',
        'offered the service commercially to its customers and subscribers'), False, ''),
    ('ME', 'Jordan', 'Umniah', 'main', '17 May 2023', 'Jordan Times, "Umniah announces launch of 5G services in Jordan" '
        '(https://jordantimes.com/news/local/umniah-announces-launch-5g-services-jordan) and Umniah release dated Amman, 17 May 2023: '
        "'announced during a press conference held today, the launch of its 5G services in the Kingdom'", False,
        'Umniah year-end review says commercial launch in April 2023; year 2023 either way'),
    ('AF', 'Gabon', 'Airtel Gabon', 'main', '26 Oct 2026', 'allAfrica, "Gabon: Airtel déploie la 5G à Libreville, Akanda et jusqu\'à Ntoum" '
        '(https://fr.allafrica.com/stories/202610280591.html, 28 Oct 2026); official national 5G launch 26 Oct 2026 at Gabon Digital Week', False, ''),
    # new places (not on the Wikipedia revision at all)
    ('WE', 'Åland Islands', 'Ålcom', 'main', 'Dec 2022', 'Nordregio, Nordic-Baltic 5G Monitoring (https://www.diva-portal.org/smash/get/diva2:1768100/FULLTEXT01.pdf), '
        "p.56: 'In December 2022, Ålcom launched its 5G service to all its customers, starting in the capital of Mariehamn.'", True, 'Ålands Telekommunikation'),
    ('AP', 'American Samoa', 'Bluesky', 'main', 'Feb 2024', src('https://www.bluesky.as/5g/', '13 Feb 2024',
        'Bluesky can now offer 5G capabilities resulting in enhanced mobile broadband and improved user experiences.'), True, ''),
    ('EE', 'Albania', 'One Albania', 'main', 'Dec 2024', 'ITU, Closing the Rural Connectivity Gap in Albania (Jun 2025), p.41: '
        "'AKEP issued individual authorizations to the two mobile operators. 5G services were launched in December 2024.'", False, ''),
    ('EE', 'Albania', 'Vodafone Albania', 'main', 'Dec 2024', 'ITU, Closing the Rural Connectivity Gap in Albania (Jun 2025), p.41 (as One Albania); '
        + src('https://reports.investors.vodafone.com/view/897876789/233/', 'Vodafone Annual Report 2025',
              'VFAL obtained the official licence on 11 November 2024 and has since rolled out the first 5G service in Albania.'), False, ''),
    ('AF', 'Comoros', 'Yas Comores', 'main', 'May 2025', src('https://lagazettedescomores.com/soci%C3%A9t%C3%A9/t%C3%A9l%C3%A9communications-yas-comores-a-lanc%C3%A9-officiellement-la-5g-.html',
        '20 May 2025', 'offre la 5G aux habitants de la capitale') + ' (headline: a lancé officiellement la 5G)', False, 'formerly Telma Comores'),
    ('WE', 'Guernsey', 'JT', 'main', '17 Jun 2026', src('https://www.jtglobal.com/category/guernsey/', '17 Jun 2026',
        'to be the first operator to deliver 5G services in Guernsey'), True, ''),
    ('LA', 'Guadeloupe', 'Orange Caraïbe', 'main', 'Feb 2025', 'Analysys Mason, 5G launches 1H 2025 (Aug 2025), p.2: '
        "'Guadeloupe: Orange Caraibe and SFR Caraibe both launched the country’s first 5G networks in February 2025.'", True, ''),
    ('LA', 'Guadeloupe', 'SFR Caraïbe', 'main', 'Feb 2025', 'Analysys Mason, 5G launches 1H 2025 (Aug 2025), p.2 (same sentence)', True, 'Outremer Telecom'),
    ('LA', 'Martinique', 'Orange Caraïbe', 'main', 'Feb 2025', 'Analysys Mason, 5G launches 1H 2025 (Aug 2025), p.2: '
        "'Martinique: Orange Caraibe and SFR Caraibe also launched Martinique’s first 5G networks in February 2025.'", True, ''),
    ('LA', 'Martinique', 'SFR Caraïbe', 'main', 'Feb 2025', 'Analysys Mason, 5G launches 1H 2025 (Aug 2025), p.2 (same sentence)', True, 'Outremer Telecom'),
    ('LA', 'French Guiana', 'Orange Caraïbe', 'main', '1 Aug 2023', src('https://www.telecompaper.com/news/orange-and-sfr-start-offering-5g-in-french-guiana--1471543',
        '1 Aug 2023', 'have both announced the launch of their 5G commercial offers in French Guiana'), True, ''),
    ('LA', 'French Guiana', 'SFR Caraïbe', 'main', 'Aug 2023', src('https://www.telecompaper.com/news/orange-and-sfr-start-offering-5g-in-french-guiana--1471543',
        '1 Aug 2023', 'have both announced the launch of their 5G commercial offers in French Guiana'), True, 'Outremer Telecom'),
    ('AF', 'Mayotte', 'Orange', 'main', 'May 2025', src('https://www.telecompaper.com/news/orange-switches-on-5g-in-mayotte-with-80-coverage--1535523',
        '6 May 2025', 'all its mobile customers can benefit from 5G automatically and at no additional cost.'), True, ''),
    ('AF', 'Liberia', 'Orange Liberia', 'main', 'Nov 2026', src('https://www.orange.com.lr/en/newevents/orange-liberia-launches-commercial-5g-service-bringing-a-new-era-of-connectivity-to-liberia.html',
        '3 Nov 2026', 'Orange Liberia has officially launched its commercial 5G service.'), False, ''),
    ('EE', 'Moldova', 'Orange Moldova', 'main', '2025 (year only)', src('https://businessdaily.md/en/infomarket/401211', '5 May 2026',
        'In 2025, the company launched its 5G network, with speeds of up to 2.1 Gbps'), False, ''),
    ('AP', 'Nauru', 'Neotel', 'main', 'Jan 2025', src('https://www.sdxcentral.com/news/neotel-launches-5g-network-in-nauru-micronesia/', '30 Jan 2025',
        'Nauru Telikom (Neotel) has launched 5G in Nauru'), False, ''),
    ('LA', 'Paraguay', 'Claro', 'main', 'Dec 2025', src('https://www.telecompaper.com/news/claro-paraguay-activates-countrys-first-5g-network-with-usd-35-mln-investment--1557636',
        '19 Dec 2025', 'Claro (America Movil) has become the first operator to launch 5G services in Paraguay'), False, ''),
    ('LA', 'El Salvador', 'Tigo', 'main', 'Nov 2025', src('https://www.telecompaper.com/news/tigo-el-salvador-activates-5g-service--1552854', '3 Nov 2025',
        'has announced the launch of its commercial 5G service'), False, ''),
    ('AP', 'Tonga', 'TCC', 'main', 'Dec 2024 ("last week")', src('https://www.sdxcentral.com/news/tcc-and-digicel-tonga-roll-out-commercial-5g/', '9 Dec 2024',
        'Tonga Communications Corporation (TCC) and Digicel Tonga have both launched their commercial 5G networks.'), False, ''),
    ('AP', 'Tonga', 'Digicel', 'main', '29 Nov 2024', src('https://www.sdxcentral.com/news/tcc-and-digicel-tonga-roll-out-commercial-5g/', '9 Dec 2024',
        'Digicel launched its 5G network on November 29'), False, ''),
    ('LA', 'British Virgin Islands', 'CCT', 'main', 'Oct 2025', src('https://bvinews.com/cct-launches-5g-network-in-the-bvi/', '2 Oct 2025',
        'the service is now available in parts of the territory'), True, 'Caribbean Cellular Telephone'),
    # round 3 (readable alternative sources, 2026-12-08)
    ('LA', 'Ecuador', 'Claro Ecuador', 'main', '3 Dec 2025', src('https://www.eluniverso.com/noticias/economia/claro-red-5g-disponible-ecuador-primeras-ciudades-2025-nota/',
        '3 Dec 2025', 'La red ya está disponible en Guayaquil, Quito, Puerto Ayora, Coca y se expande a más ciudades y sectores'), False,
        'Conecel; the article says Claro started 5G service on 3 Dec'),
    ('AP', 'Fiji', 'Telecom Fiji', 'main', '4 Dec 2025', src('https://www.telecom.com.fj/telecom-fiji-knowledge/telecom-fiji-officially-launches-5g-network-marking-a-major-leap-in-national-connectivity/',
        '7 Jan 2026', 'Telecom Fiji officially launched its 5G network on 4 December 2025'), False, ''),
    ('LA', 'Venezuela', 'Digitel', 'main', '20 Jun 2025 (FWA)', src('https://www.digitel.com.ve/la-corporacion/sala-de-prensa/digitel-lanza-el-primer-servicio-5g-en-venezuela-con-su-nueva-solucion-de-internet-fijo-inalambrico',
        '20 Jun 2025', 'Digitel se convierte en la primera operadora en ofrecer al mercado venezolano la tecnología 5G'), False,
        'launch is 5G fixed wireless (Internet Fijo Inalámbrico 5G o FWA); no mobile 5G stated'),
    # ---- check: a read source says 5G is live, but undated / not clearly commercial / pilot-site only ----
    ('EE', 'Armenia', 'Team Telecom Armenia', 'check', 'not dated', src('https://finport.am/full_news.php?id=53154&lang=3', '19 May 2025',
        'has launched a 5G network in the Erebuni administrative district of the capital'), False, 'formerly Beeline Armenia; one district, commercial availability not stated'),
    ('EE', 'North Macedonia', 'A1 Makedonija', 'check', 'conflict', src('https://www.sent.dm/resources/phone-number-standards/mk', 'undated',
        'Makedonski Telekom and A1 Macedonia both launched commercial 5G services in 2022.'), False,
        "A1's own release (newsroom.a1.com, 13 Jul 2022) frames it as future: 'enabled a high level of technological readiness for the commercial introduction of 5G'"),
    ('WE', 'Cyprus', 'Epic', 'check', '9 Jul 2021 (secondary only)', src('https://www.brand.com/brandpedia/epic-cyprus', 'updated 24 Aug 2026',
        'Epic officially launched commercial 5G service on 9 July 2021.'), False, 'third-party profile citing Wikipedia; no primary source read'),
    ('EE', 'Tajikistan', 'ZET-Mobile', 'check', 'conflict', src('https://asiaplus.news/en/2021/10/26/tajikistan-has-expensive-and-slow-internet-connection/',
        '26 Oct 2021', 'today offers full 5G connection services at four points in the capital.'), False,
        'which operator and whether still live is unclear; sweep said not launched; zet-mobile.com/5g did not render'),
    ('AF', 'Burundi', 'Lumitel', 'check', 'national launch 19 Dec 2025', src('https://burungacheck.website/2026/03/06/when-5g-arrives-before-reliable-3g/', '6 Mar 2026',
        'While 5G has officially launched in Burundi'), False, 'ARCT announced the official launch 19 Dec 2025; operator not named in the quote; Viettel Burundi'),
    ('AF', 'Comoros', 'Comores Telecom', 'check', '2 Jun 2025 (pilot site)', src('https://www.lagazettedescomores.com/soci%C3%A9t%C3%A9/t%C3%A9l%C3%A9communications-comores-telecom-lance-%C3%A0-son-tour-la-5g-.html',
        '4 Jun 2025', 'La société Comores Télécom a procédé, le 2 juin dernier, au lancement officiel de la 5G'), False,
        "first availability limited to the 'site pilote de Hamramba' (Huri brand)"),
    ('LA', 'Saint Barthélemy', 'Orange Caraïbe', 'check', 'Aug 2023 (secondary only)', src('https://itsnum.com/esim/saint-barthelemy/', 'updated 8 Dec 2026',
        'Orange launched 5G in Saint-Jean in August 2023, one of its first two areas on the island.'), True, 'eSIM retailer page; no primary source read'),
    ('EE', 'Moldova', 'Moldcell', 'check', 'not dated', src('https://moldcell.md/rom/5G', 'undated (© 2026)',
        'locuitorii din Cahul, Ungheni, Caușeni și Bălți se pot bucura deja de tehnologia revoluționară 5G.'), False, 'own page, live in four towns, no launch date'),
    ('LA', 'Venezuela', 'Movistar Venezuela', 'check', 'not dated', src('https://www.samenacouncil.org/samena_daily_news?news=110326', '20 Apr 2026',
        'Movistar customers with 5G-enabled mobile devices are experiencing minimal latency'), False, 'repost of an Ultimas Noticias article; network described as currently available'),
    ('LA', 'Guadeloupe', 'Free Caraïbe', 'check', 'launched 1 Dec 2026 with network ownership unclear', src('https://www.megazap.fr/Free-Caraibe-lance-la-5G-et-enrichit-son-forfait-300-Go-a-1599-euros-par-mois-sans-surcout_a17605.html',
        '1 Dec 2026', 'le lancement de la 5G en Martinique, en Guadeloupe, en Guyane'), True,
        'iliad subsidiary; whether its 5G runs on its own radio network is not stated (own-network rule)'),
    ('LA', 'Martinique', 'Free Caraïbe', 'check', 'launched 1 Dec 2026 with network ownership unclear', 'same source as Free Caraïbe, Guadeloupe', True, 'see Guadeloupe row'),
    ('LA', 'French Guiana', 'Free Caraïbe', 'check', 'launched 1 Dec 2026 with network ownership unclear', 'same source as Free Caraïbe, Guadeloupe', True, 'see Guadeloupe row'),
    ('EE', 'Montenegro', 'm:tel', 'check', 'May 2023 first sites (secondary)', src('https://esimgenius.ai/articles/best-esim-for-montenegro', 'updated 19 Nov 2026',
        'm:tel followed with its first 3.6 GHz sites in Podgorica in May 2023'), False,
        "own page (mtel.me/Privatni/Mobilna/5G) says it introduced 5G but gives no date or commercial wording"),
    ('LA', 'Saint-Martin', 'Dauphin Telecom', 'check', 'not dated (progressive rollout)', src('https://dauphintelecom.com/blog/2025/08/18/dauphin-telecom-5g/',
        '18 Aug 2025', 'La 5G est déjà disponible dans plusieurs zones aux Antilles.'), True, 'operator blog; Saint-Martin antennas being deployed progressively'),
    ('AF', 'Mayotte', 'Telco OI', 'check', 'not dated', src('https://en.arcep.fr/news/press-releases/view/n/mobile-quality-of-service-indian-ocean-031226.html',
        '3 Dec 2026', 'Although commercially available, the 5G networks belonging to Zeop Mobile In Réunion and to Telco OI in Mayotte'), True,
        'regulator says commercially available; no launch date (Free Mayotte)'),
]

# SWEEP_ADD rows whose 5G is fixed-wireless only (sample_status_note, as for Wikipedia's bare 'FWA' rows).
SWEEP_FWA_ONLY = {'Venezuela|Digitel'}

# Rows in countries the first-half panel already covers (they join the panel after Stage 3, like Babilon Mobile).
SWEEP_IN_COVERED = {'Benin|Moov Africa Benin', 'Laos|Unitel', 'Sri Lanka|SLT-Mobitel', 'Jordan|Zain Jordan', 'Jordan|Umniah',
                    'Tajikistan|ZET-Mobile', 'Montenegro|m:tel'}

# Leased/wholesale-network cases from Step 8: held for Prof. Shen with Next-Gen Infraco and YTL Yes, not census rows.
# Superseded 2026-12-09: Prof. Shen's wholesale rule; see census_list.WHOLESALE_ADD and NOT_ADDED (kept for the record).
SWEEP_HELD = {
    'South Africa|Cell C': 'retail 5G mainly on MTN/Vodacom networks per the sweep (pointer, not read); leased-network rule question',
    'South Africa|Comsol': 'wholesale 5G network sold through partner providers (soft launch; same question as Next-Gen Infraco)',
    'Brunei|DST': 'retails 5G on UNN, the national wholesale network (UNN is in the panel); sweep pointer, launch not checked',
    'Brunei|imagine': 'retails 5G on UNN (see DST)',
    'Brunei|Progresif': 'retails 5G on UNN (see DST)',
    'Belarus|life:)': '5G on beCloud, the state wholesale network (sweep pointer: reform.news/en/life-launches-5g-network/, not read)',
    'Malaysia|CelcomDigi': "retails 5G on DNB's wholesale network (see the DNB flag)",
    'Malaysia|Maxis': "retails 5G on DNB's wholesale network (see the DNB flag)",
    'Malaysia|unifi Mobile': "retails 5G on DNB's wholesale network (see the DNB flag)",
    'Australia|NBN Co': 'wholesale-only fixed-wireless network (no retail customers of its own)',
    'Belgium|DIGI': "retails 5G on Citymesh's network (Citymesh Mobile is in the panel)",
}

# Notes on existing census rows that stay as they are.
SWEEP_FLAGS = {
    'Belarus|A1': 'list-gap sweep: Belarus 5G runs on beCloud, the state wholesale network (leased-network rule question, held with life:))',
    'Belarus|MTS': 'list-gap sweep: Belarus 5G runs on beCloud, the state wholesale network (leased-network rule question, held with life:))',
    'Algeria|Mobilis': ('list-gap sweep: commercial launch claimed (Dec 2025) only on ookla.com, which could not be read; SAMENA '
                       "(8 Dec 2025) says operators 'can now begin installing 5G sites and preparing commercial offers'; stays pilot_only"),
    'Lebanon|touch': 'list-gap sweep: no commercial launch found; Alfa launch (Jul 2026) source could not be read',
    'Ivory Coast|MTN': 'list-gap sweep: only a passing undated mention of commercial 5G (technext24 Starlink article); stays pilot_only',
    'Ivory Coast|Orange': 'list-gap sweep: only a passing undated mention of commercial 5G (technext24 Starlink article); stays pilot_only',
    'Turkmenistan|Türkmenaragatnaşyk': 'list-gap sweep: Altyn Asyr 5G (Oct 2026) only in the Awaza tourist zone for events; not commercial',
}


# Four-operator-limit backfill (Prof. Shen's deferred item 3; follow-up pass 2026-12-11). Operators in first-half
# countries that the first half left out (cap of 4 per country, or not drawn), from the same Wikipedia revision, plus
# DIGI Belgium (census_list.NOT_ADDED). Listed as 'check'; each moves to main only once a coder finds a source that it
# sells 5G on its own network by 31 Dec 2026 (inclusion rule). Airtel Sri Lanka is not listed: merged into Dialog (2021).
# (region, country, operator, why listed)
BACKFILL = [
    ('LA', 'Brazil', 'Brisanet', 'Wikipedia: commercial'),
    ('LA', 'Brazil', 'Unifique', 'Wikipedia: commercial'),
    ('LA', 'Brazil', 'Veloso NET', 'Wikipedia: commercial'),
    ('LA', 'Brazil', 'iez!', 'Wikipedia: pre-commercial (Cloud2U)'),
    ('EE', 'Czechia', 'Nordic Telecom', 'Wikipedia: commercial'),
    ('WE', 'Italy', 'Eolo', 'Wikipedia: commercial'),
    ('WE', 'Italy', 'OpNet', 'Wikipedia: commercial'),
    ('EE', 'Romania', 'Telekom Romania Mobile', "Wikipedia: commercial ('Telekom')"),
    ('NA', 'United States', 'C Spire', 'Wikipedia: commercial'),
    ('NA', 'United States', 'Cellcom', 'Wikipedia: commercial'),
    ('NA', 'United States', 'GCI', 'Wikipedia: commercial'),
    ('NA', 'United States', 'Nex-Tech', 'Wikipedia: commercial'),
    ('WE', 'Belgium', 'DIGI', 'census_list.NOT_ADDED: own network being built, wholesale access on Proximus'),
    ('AP', 'Bangladesh', 'Teletalk', 'Wikipedia: pre-commercial'),
    ('AP', 'Sri Lanka', 'Hutch', 'Wikipedia: pre-commercial'),
]
# Backfill rows confirmed at coding (key -> coder's basis); everything else in BACKFILL stays 'check'.
BACKFILL_MAIN = {
    'Brazil|Brisanet': 'paid 5G from Aug 2023 (Teletime, 16 Aug 2023; coded_batch_backfill1)',
    'Brazil|Unifique': 'paid 5G from Nov 2023 (Minha Operadora, 9 Nov 2023; backfill1)',
    'Brazil|Veloso NET': '5G postpaid plan by Nov 2023 (Mobile Time, 27 Nov 2023; backfill1)',
    'Brazil|iez!': 'wholesale 5G network, plans sold by partner ISP NetSpeed from Apr 2026 (Teletime, 7 May 2026; backfill1)',
    'Italy|Eolo': '5G FWA sold from Oct 2025 (backfill1)',
    'Italy|OpNet': '5G FWA from 2021 (Linea EDP; backfill1); business sold to WindTre (2024)',
    'Romania|Telekom Romania Mobile': '5G from Jun 2023 (gadget.ro; backfill1); merged into Vodafone Romania',
    'Belgium|DIGI': '5G Home Internet on its own network from 21 Jan 2026 (DIGI release; coded_batch_backfill2)',
    'United States|C Spire': '5G from 23 Oct 2020 (C Spire release; backfill2)',
    'United States|Cellcom': '5G from Feb 2022 (RCR Wireless; backfill2)',
    'United States|GCI': '5G from Apr 2020 (GCI release; backfill2)',
}
