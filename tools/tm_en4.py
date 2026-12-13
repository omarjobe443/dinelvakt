# Översättningar för januariläget på Högkostnadsskyddet 2026 (byter läge 1 januari 2027).
# Rubriker och stycken som finns i två lägen byggs med samma hk() som i gen_guide.py, så att nycklarna stämmer exakt.
P4 = []
def t(sv, en): P4.append((sv, en))
def hk2(nu_sv, sen_sv, nu_en, sen_en, tag='span'):
    w = lambda n, s: f'<{tag} data-hk="nu">{n}</{tag}><{tag} data-hk="sen" hidden>{s}</{tag}>'
    t(w(nu_sv, sen_sv), w(nu_en, sen_en))
    t(sen_sv, sen_en)   # när sidan byggs efter nyår finns bara januariläget
hk2('Högkostnadsskyddet för el 2026', 'Högkostnadsskyddet 2026',
    "Sweden's 2026 electricity price support", "Sweden's 2026 electricity price support (Högkostnadsskyddet 2026)")
hk2('Blir elen riktigt dyr en hel månad kan du få pengar tillbaka från staten. Så fungerar det – och så här ligger din månad till just nu.',
    'Högkostnadsskyddet gällde oktober, november och december 2026. Här kan du uppskatta ersättningen för de månaderna i ditt elområde.',
    'If electricity becomes really expensive for a whole month, you can get money back from the state. Here is how it works – and where your month stands right now.',
    'The price support (högkostnadsskydd) applied to October, November and December 2026. Here you can estimate the compensation for those months in your price area.')
hk2('Gäller skyddet efter nyår?', 'Gäller skyddet 2027?', 'Does the support continue after New Year?', 'Does the support apply in 2027?')
hk2('Inte som det ser ut i dag. Högkostnadsskyddet gäller kalenderåret 2026, och det finns ännu inget beslut om ett motsvarande skydd för 2027.',
    'Nej. Högkostnadsskyddet gällde oktober, november och december 2026. För 2027 finns inget beslutat högkostnadsskydd.',
    'Not as things stand today. The price support applies to the calendar year 2026, and there is not yet any decision on similar support for 2027.',
    'No. The price support applied to October, November and December 2026. No price support has been decided for 2027.')
t('Högkostnadsskyddet gällde oktober, november och december 2026. För 2027 finns inget beslutat högkostnadsskydd.',
  'The price support applied to October, November and December 2026. No price support has been decided for 2027.')
t('Stöd ges för månader då <b>snittspotpriset i elområdet översteg 1,50 kr/kWh</b>. Regeringen har bekräftat stöd för oktober i SE4 och för november i SE3 och SE4.',
  'Support is paid for months when <b>the average spot price in the price area exceeded 1.50 kr/kWh</b>. The government has confirmed support for October in SE4 and for November in SE3 and SE4.')
t('Försäkringskassan planerar en samlad utbetalning under vårvintern 2027 och fastställer det verkliga beloppet.',
  'Försäkringskassan (the Swedish Social Insurance Agency) plans a single payment in late winter 2027 and determines the actual amount.')
t('Räkna på oktober, november och december 2026', 'Calculate for October, November and December 2026')
t('Kalkylatorn behöver JavaScript för att hämta elpriserna.', 'The calculator needs JavaScript to fetch the electricity prices.')
t('Formel: 90 % av månadens förbrukning, högst 5 000 kWh per månad och uttagspunkt, × den del av månadsmedelpriset som överstiger 1,50 kr/kWh. För oktober i SE4 anger förordningen ett fast stödbelopp på 7 öre/kWh. Oktober och november är fastställda månader. December är preliminär tills priserna för hela månaden finns. Januari 2027 och senare månader ingår inte.',
  'Formula: 90% of the month’s consumption, at most 5,000 kWh per month and metering point, × the part of the monthly average price above 1.50 kr/kWh. For October in SE4, the regulation sets a fixed support rate of 7 öre/kWh. October and November are confirmed months. December is preliminary until prices for the whole month are available. January 2027 and later months are not included.')
_tail_sv = ' Budgetöverenskommelsen mellan SD, M, KD och L avsätter cirka två miljarder kronor till elstöd 2027, men hur stödet ska utformas är ännu inte bestämt. <a href="/nyhet-elstod-2027-budget">Läs mer i vår nyhet.</a>'
_tail_en = ' The budget agreement between SD, M, KD and L sets aside around SEK 2 billion for electricity support in 2027, but how the support will be designed has not yet been decided. <a href="/nyhet-elstod-2027-budget">Read more in our news story.</a>'
_n_sv = 'Inte som det ser ut i dag. Högkostnadsskyddet gäller kalenderåret 2026, och det finns ännu inget beslut om ett motsvarande skydd för 2027.'
_s_sv = 'Nej. Högkostnadsskyddet gällde oktober, november och december 2026. För 2027 finns inget beslutat högkostnadsskydd.'
_n_en = 'Not as things stand today. The price support applies to the calendar year 2026, and there is not yet any decision on similar support for 2027.'
_s_en = 'No. The price support applied to October, November and December 2026. No price support has been decided for 2027.'
t(f'<span data-hk="nu">{_n_sv}</span><span data-hk="sen" hidden>{_s_sv}</span>' + _tail_sv, f'<span data-hk="nu">{_n_en}</span><span data-hk="sen" hidden>{_s_en}</span>' + _tail_en)
t(_s_sv + _tail_sv, _s_en + _tail_en)
t('Högkostnadsskyddet 2026 – Din Elvakt', "Sweden's 2026 electricity price support (Högkostnadsskyddet 2026) – Din Elvakt")
t('Högkostnadsskyddet gällde oktober, november och december 2026. Uppskatta ersättningen i ditt elområde: 90 % av förbrukningen × den del av månadsmedelpriset som överstiger 1,50 kr/kWh.',
  'The price support applied to October, November and December 2026. Estimate the compensation in your price area: 90% of consumption × the part of the monthly average price above 1.50 kr/kWh.')
t('Högkostnadsskyddet gäller oktober, november och december 2026.', 'The price support (högkostnadsskydd) applies to October, November and December 2026.')
