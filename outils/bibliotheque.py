#!/usr/bin/env python3
"""Fabrique bibliotheque.html (liste des documents) depuis data/bibliotheque.txt.
Usage, depuis la racine du site : python3 outils/bibliotheque.py
La page garde son en-tête, son menu et son pied ; seules la liste et les listes de choix sont réécrites."""
import re, html, unicodedata, collections
def E(s): return html.escape(s)
def V(s): return re.sub(r'(\d) (m\b|×)', r'\1&nbsp;\2', E(s))  # texte affiché : « 10 m » reste sur une ligne
MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
def norme(s): return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', s.lower().replace('œ', 'oe').replace('×', 'x').replace('’', ' ').replace('°', ' ')).encode('ascii', 'ignore').decode()).strip()
def date(d):
    if not d: return 'sans date'
    p = d.split('-')
    if len(p) == 1: return p[0]
    m = MOIS[int(p[1]) - 1] + ' ' + p[0]
    return ('1<sup>er</sup>' if int(p[2]) == 1 else str(int(p[2]))) + ' ' + m if len(p) == 3 else m
def cle(d): return (d + '-00-00')[:10] if d else '0000-00-00'
docs = []; base = ''; releve = ''
for li in open('data/bibliotheque.txt', encoding='utf-8'):
    li = li.rstrip('\n')
    if li.startswith('@base'): base = li.split()[1]; continue
    if li.startswith('@releve'): releve = li.split()[1]; continue
    if not li.strip() or li[0] == '#': continue
    c = [x.strip() for x in li.split('|')]; c += [''] * (11 - len(c)); assert len(c) == 11, li
    l = lambda x: [y.strip() for y in x.split(',') if y.strip()]
    docs.append(dict(g=c[0], type=c[1], t=c[2], d=c[3], disc=l(c[4]), dist=l(c[5]), suj=l(c[6]), lg=c[7], u=c[8] if c[8].startswith('http') else base + c[8], mots=c[9], note=c[10]))
assert len({x['u'] for x in docs}) == len(docs), 'adresse en double'
def org(u): return 'ISSF' if 'issf-sports.org' in u else 'WSPS (para-tir)' if 'paralympic.org' in u else 'FFTir'
LG = {'fr': 'Français', 'en': 'Anglais'}
def ext(u):
    u = u.lower()
    if u.endswith('/shooting/rules'): return 'Page'
    return 'ZIP' if u.endswith('zip') else 'Excel' if u.endswith('xlsx') else 'Word' if u.endswith('docx') else 'PDF'
for x in docs: x['org'] = org(x['u']); x['lgn'] = LG[x['lg']]
def item(x):
    tags = x['disc'] + x['dist'] + x['suj']
    q = norme(' '.join([x['t'], x['type'], x['g'], x['mots'], date(x['d'])] + tags + [x['org']] + (['anglais'] if x['lg'] == 'en' else [])))
    q = ' '.join(dict.fromkeys(q.split()))
    J = lambda v: E('|'.join(v))
    return ('<li class="bi-doc" data-d="%s" data-type="%s" data-disc="%s" data-dist="%s" data-suj="%s" data-an="%s" data-lg="%s" data-org="%s" data-q="%s">'
      '<a href="%s" target="_blank" rel="noopener"><span class="bi-ty">%s</span><b>%s</b> <span class="bi-pdf">%s ↗<span class="bi-vh"> (nouvel onglet)</span></span></a>'
      '<p class="bi-inf">%s · %s%s</p>%s</li>') % (cle(x['d']), E(x['type']), J(x['disc']), J(x['dist']), J(x['suj']), x['d'][:4] or 'Sans date', x['lgn'], E(x['org']), q,
      E(x['u']), E(x['type']), V(x['t']), ext(x['u']), V(' · '.join('Toutes disciplines' if y == 'Toutes' else y for y in tags)), '<time datetime="%s">%s</time>' % (x['d'], date(x['d'])) if x['d'] else 'sans date', ' · ' + E(x['org']) + (' · en anglais' if x['lg'] == 'en' else ''), '<p class="bi-note">%s</p>' % E(x['note']) if x['note'] else '')
G = collections.OrderedDict()
for x in docs: G.setdefault(x['g'], []).append(x)
def ancre(g): return 'doc-' + norme(g).replace(' ', '-')
liste = '\n'.join('<div class="bi-gr" id="%s"><h3>%s</h3><ul class="bi-l">\n%s\n</ul></div>' % (ancre(g), E(g), '\n'.join(item(x) for x in v)) for g, v in G.items())
somm = ''.join('<li><a href="#%s">%s</a></li>' % (ancre(g), E(g)) for g, v in G.items())
def uniq(k):
    o = []
    for x in docs:
        for v in (x[k] if isinstance(x[k], list) else [x[k]]):
            if v not in o: o.append(v)
    return o
def opts(v, noms=None): return ''.join('<option value="%s">%s</option>' % (E(a), E((noms or {}).get(a, a))) for a in v)
def puces(k, v): return ''.join('<label class="bi-p"><input type="checkbox" data-f="%s" value="%s"><span>%s <small></small></span></label>' % (k, E(a), E(a)) for a in v)
ans = sorted({x['d'][:4] for x in docs if x['d']}, reverse=True) + (['Sans date'] if any(not x['d'] for x in docs) else [])
R = {'LISTE': '\n' + liste + '\n',
     'SOMM': somm, 'DISC': opts(sorted((v for v in uniq('disc') if v != 'Toutes'), key=norme)), 'SUJ': opts(sorted(uniq('suj'), key=norme)),
     'ORG': opts(uniq('org')), 'LG': opts(['Français', 'Anglais']), 'AN': opts(ans), 'TYPE': puces('type', uniq('type')), 'DIST': puces('dist', sorted(uniq('dist'), key=lambda s: int(s.split()[0]))),
     'NB': str(len(docs)), 'RELEVE': '<time datetime="%s">%s</time>' % (releve, date(releve))}
p = 'bibliotheque.html'; t = open(p, encoding='utf-8').read()
for k, v in R.items():
    t, n = re.subn(r'(<!--%s-->).*?(<!--/%s-->)' % (k, k), lambda m: m[1] + v + m[2], t, flags=re.S); assert n, k
open(p, 'w', encoding='utf-8').write(t); print(len(docs), 'documents,', len(G), 'groupes')
