# Svenska sökvägar -> engelska sökvägar.
SLUG_EN = {
    '': '', 'idag': 'today', 'dag': 'my-day', 'avtal': 'contract-check', 'integritet': 'privacy',
    'nyheter': 'news', 'guide': 'guide', 'om': 'about',
    'guide-elrakningen': 'guide-electricity-bill', 'guide-elavtal': 'guide-contract-types',
    'guide-effektavgift': 'guide-capacity-charges', 'guide-hogkostnadsskydd': 'guide-price-support-2026',
    'guide-varfor-dyr-el': 'guide-why-electricity-is-expensive',
    'vad-kostar-en-tvattmaskin': 'washing-machine-cost', 'vad-kostar-det-att-ladda-en-elbil': 'ev-charging-cost', 'apparatkalkylator': 'appliance-cost-calculator', 'vad-kostar-det-att-kora-en-diskmaskin': 'dishwasher-cost', 'vad-kostar-det-att-kora-en-torktumlare': 'tumble-dryer-cost', 'kalkylatorer': 'calculators',
    'guide-elomraden': 'guide-price-areas', 'guide-energiskatt': 'guide-energy-tax', 'guide-ny-i-sverige': 'guide-new-to-sweden',
    'sol-och-batterikollen': 'solar-battery-check', 'sol-och-batterikollen-tack': 'solar-battery-check-thanks',
    'nyhet-solceller-inmatningsavgift-2027': 'news-solar-feed-in-fees-2027',
    'nyhet-elstod-december-se4': 'news-december-support-se4',
    'nyhet-ringhals-3-forsenas-7-januari': 'news-ringhals-3-delayed-7-january',
    'nyhet-ringhals-3-forsenas-30-december': 'news-ringhals-3-delayed-30-december',
    'nyhet-elpriset-rasar-jul-elstod-se3': 'news-christmas-price-crash-support-se3',
    'nyhet-elskatt-sanks-februari-2027': 'news-energy-tax-cut-february-2027',
    'nyhet-elstod-forordning-beslutad': 'news-price-support-regulation-adopted',
    'nyhet-avbetalning-elrakning': 'news-electricity-bill-payment-plans',
    'nyhet-flaskhalsintakter-foretag-elstod': 'news-congestion-revenue-business-support',
    'nyhet-elskatten-indexering-2027': 'news-energy-tax-indexation-2027',
    'nyhet-ringhals-4-startar-tidigare': 'news-ringhals-4-restarts-early',
    'nyhet-elpriset-14-december': 'news-electricity-price-14-december',
    'nyhet-budgeten-klubbad-elstod-2027': 'news-budget-passed-support-2027',
    'nyhet-ringhals-3-star-over-jul': 'news-ringhals-3-offline-over-christmas',
    'nyhet-elstod-2027-budget': 'news-support-2027-budget',
    'nyhet-natavgiften-hojs-2027': 'news-grid-fees-rise-2027',
    'nyhet-elpriset-8-december': 'news-electricity-price-8-december',
    'nyhet-elpriset-rusar-4-december': 'news-price-soars-4-december',
    'nyhet-elstod-november-se3-se4': 'news-november-support-se3-se4',
    'nyhet-hogkostnadsskyddet-upphor': 'news-price-support-ends',
}
NO_EN = set()  # sidor som bara finns på svenska

def en_slug(sv):
    if sv in SLUG_EN: return SLUG_EN[sv]
    if sv.startswith('nyhet-'): return 'news-' + sv[6:]
    return None

def en_path(sv_path):
    s = sv_path.strip('/')
    if s in NO_EN: return None
    e = en_slug(s)
    return None if e is None else '/en/' + e if e else '/en/'
