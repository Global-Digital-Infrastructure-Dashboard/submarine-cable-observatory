"""Spectrum/restriction batches (frozen 2026-12-11 from the panel after the backfill): non-core operators by region,
about 26 operators each. See spectrum_brief.md."""
BATCHES = {
    'spectrum01': ['Andorra', 'Belgium', 'Cyprus', 'Faroe Islands', 'Guernsey', 'Iceland', 'Italy', 'Luxembourg', 'Malta', 'Monaco', 'San Marino', 'Åland Islands'],   # Western Europe, 20 operators
    'spectrum02': ['Canada', 'United States'],   # North America, 10 operators (US: the 3 backfill rows; core rows are copied)
    'spectrum03': ['Albania', 'Armenia', 'Belarus', 'Georgia', 'Kazakhstan', 'Latvia', 'Moldova', 'Montenegro', 'North Macedonia', 'Romania'],   # Central Asia & Eastern Europe, 20 operators
    'spectrum04': ['Russia', 'Serbia', 'Slovenia', 'Tajikistan', 'Ukraine', 'Uzbekistan'],   # Central Asia & Eastern Europe, 20 operators
    'spectrum05': ['Bahrain', 'Iran', 'Israel', 'Jordan', 'Kuwait', 'Oman', 'Qatar', 'Saudi Arabia', 'Turkey', 'United Arab Emirates'],   # Middle East, 28 operators
    'spectrum06': ['Algeria', 'Angola', 'Benin', 'Botswana', 'Comoros', 'Congo', 'Egypt', 'Eswatini', 'Ethiopia', 'Gabon', 'Gambia', 'Ghana', 'Kenya', 'Lesotho', 'Liberia'],   # Africa, 25 operators
    'spectrum07': ['Libya', 'Madagascar', 'Malawi', 'Mauritania', 'Mauritius', 'Mayotte', 'Morocco', 'Mozambique', 'Namibia', 'Nigeria', 'Reunion', 'Rwanda', 'Senegal'],   # Africa, 25 operators
    'spectrum08': ['Seychelles', 'Somalia', 'South Africa', 'Tanzania', 'Togo', 'Tunisia', 'Uganda', 'Zambia', 'Zimbabwe'],   # Africa, 23 operators
    'spectrum09': ['American Samoa', 'Australia', 'Bangladesh', 'Bhutan', 'Brunei', 'Cambodia', 'Fiji', 'French Polynesia', 'Guam N. Mariana Islands', 'Hong Kong'],   # Asia-Pacific, 27 operators
    'spectrum10': ['India', 'Indonesia', 'Japan', 'Laos', 'Macau', 'Malaysia', 'Maldives', 'Nauru', 'New Zealand', 'Pakistan'],   # Asia-Pacific, 29 operators
    'spectrum11': ['Philippines', 'Samoa', 'Singapore', 'South Korea', 'Sri Lanka', 'Taiwan', 'Thailand', 'Tonga', 'Vietnam'],   # Asia-Pacific, 25 operators
    'spectrum12': ['Argentina', 'Barbados', 'Bermuda', 'Bolivia', 'Brazil', 'British Virgin Islands', 'Cayman Islands', 'Chile', 'Colombia', 'Costa Rica', 'Dominican Republic'],   # Latin America & Caribbean, 32 operators
    'spectrum13': ['Ecuador', 'El Salvador', 'French Guiana', 'Guadeloupe', 'Guatemala', 'Jamaica', 'Martinique', 'Mexico', 'Paraguay', 'Peru', 'Puerto Rico US Virgin Islands', 'Saint-Martin', 'Suriname', 'Trinidad and Tobago', 'Uruguay', 'Venezuela'],   # Latin America & Caribbean, 31 operators
}
