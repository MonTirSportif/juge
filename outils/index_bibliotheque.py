#!/usr/bin/env python3
"""Met à jour les entrées de la bibliothèque dans js/search-index.js (à lancer après outils/bibliotheque.py)."""
import json, re, html
from urllib.parse import quote
T = 'Bibliothèque du juge-arbitre'
txt = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\xa0', ' ')).strip()
x = open('js/search-index.js', encoding='utf-8').read(); a = x.index('[{'); b = x.rindex('}]') + 2
t = open('bibliotheque.html', encoding='utf-8').read()
D = [d for d in json.loads(x[a:b]) if not d['u'].startswith('bibliotheque.html')]
desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', t)[1])
E = [{'u': 'bibliotheque.html', 't': T, 'p': 'Page', 'x': desc}]
for m in re.finditer(r'<section id="([^"]+)".*?<h2>(.*?)</h2>(.*?)</section>', t, re.S):
    E.append({'u': 'bibliotheque.html#' + m[1], 't': txt(m[2]), 'p': T, 'x': 'Recherche multicritère dans les règlements, notes d’arbitrage, mémentos et livrets.' if m[1] == 'bi-chercher' else 'Recherche par numéro (6.10.3.5) ou par mot dans les règles ISSF : carabine, pistolet, plateau, cible mobile, règles techniques générales.' if m[1] == 'bi-regles' else txt(m[3])[:400]})
for m in re.finditer(r'data-type="([^"]*)".*?<b>(.*?)</b>.*?<p class="bi-inf">(.*?)</p>', t):
    E.append({'u': 'bibliotheque.html?q=' + quote(txt(m[2])) + '#bi-res', 't': txt(m[2]), 'p': 'Bibliothèque · ' + txt(m[1]), 'x': txt(m[3])})
open('js/search-index.js', 'w', encoding='utf-8').write(x[:a] + json.dumps(D + E, ensure_ascii=False) + x[b:]); print(len(D), '+', len(E))
