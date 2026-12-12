# Engelska par för dag.html -> en/my-day.html ("Räkna på din dag")
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dag_src') + '/'
_app = open(D + 'app.js', encoding='utf-8').read()
_a = _app.index("const DLOC='sv-SE',T={"); _b = _app.index("krU:'kr'};", _a) + len("krU:'kr'};")
DAY = [
 (_app[_a:_b], open(D + 'T_en.js', encoding='utf-8').read().strip()),
 ('<h1 id="h1">Räkna på din dag</h1>', '<h1 id="h1">Calculate your day</h1>'),
 ('<p class="intro" id="intro">Se hur mycket el ditt hem beräknas använda idag och vad det kan kosta. Välj bostad och vad som används under dagen, så uppskattar Din Elvakt förbrukningen, kostnaden och hur månaden kan sluta. Du behöver inga mätvärden.</p>',
  '<p class="intro" id="intro">See how much electricity your home is estimated to use today and what it may cost. Choose your type of home and what is used during the day, and Din Elvakt estimates the consumption, the cost and how the month could end. You do not need any meter readings.</p>'),
 ('<p class="hint">Vill du bara räkna på en tvätt? <a href="/vad-kostar-en-tvattmaskin">Se vad det kostar att köra en tvättmaskin</a>.</p>',
  '<p class="hint">Only want to calculate a single wash? <a href="/en/washing-machine-cost">See how much it costs to run a washing machine</a>.</p>'),
]
