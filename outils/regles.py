#!/usr/bin/env python3
"""Fabrique la table des règles ISSF de bibliotheque.html depuis data/regles.txt.
Usage, depuis la racine du site : python3 outils/regles.py  (après outils/bibliotheque.py)
Les adresses des règlements viennent de data/bibliotheque.txt : une seule source."""
import re, html
E = html.escape
def V(s): return re.sub(r'(\d) (m\b)', r'\1&nbsp;\2', re.sub(r'« | »', lambda m: m.group().replace(' ', '\u00a0'), E(s))).replace(' :', '&nbsp;:')
base, adr = '', {}
for l in open('data/bibliotheque.txt', encoding='utf-8'):
    if l.startswith('@base'): base = l.split()[1]
    elif l.strip() and l[0] not in '#@':
        c = [x.strip() for x in l.split('|')]; adr[c[2]] = c[8] if c[8].startswith('http') else base + c[8]
docs, fr = [], []
for l in open('data/regles.txt', encoding='utf-8'):
    l = l.strip()
    if not l or l[0] == '#': continue
    c = [x.strip() for x in l.split('|')]
    if l.startswith('@doc'):
        u = adr[c[2]]; docs.append({'n': c[0][5:], 'nom': c[1], 'u': u, 'env': c[4] == 'environ', 'r': []})
        if u.rsplit('/', 1)[1] != c[3]: print('ATTENTION : nouvelle version de « %s ». Relever de nouveau les pages, puis corriger @doc.' % c[2])
    elif l.startswith('@france'): fr.append((c[0][8:], c[1]))
    else: docs[-1]['r'].append((c[0], c[1], int(c[2])))
tous = [r[0] for d in docs for r in d['r']]; assert len(tous) == len(set(tous)), 'numéro en double'
for d in docs:
    assert all(n.startswith(d['n'] + '.') for n, _, _ in d['r'])
    p = [x[2] for x in d['r']]; assert p == sorted(p), ('pages dans le désordre', d['nom'])
out = []
for d in docs:
    sec = []
    for n, t, p in d['r']:
        if n.count('.') == 1: sec.append([(n, t, p), []])
        else: sec[-1][1].append((n, t, p))
    def ligne(n, t, p):
        a, b = (n.split('-') + [''])[:2]; nom = n if not b else '%s à %s.%s' % (a, a.rsplit('.', 1)[0], b)
        return '<a href="%s#page=%d" target="_blank" rel="noopener" data-n="%s" data-p="%d"><b>%s</b> <span>%s</span> <small>p.&nbsp;%d</small></a>' % (E(d['u']), p, n, p, nom, V(t) if t else 'Sans titre dans le règlement', p)
    out.append('<details class="rg-ch" id="regles-%s" data-ch="%s" data-nom="%s" data-u="%s"%s><summary><b>%s</b>&nbsp;· %s</summary><ul>%s</ul></details>' % (
        d['n'], d['n'], E(d['nom']), E(d['u']), ' data-env="1"' if d['env'] else '', d['n'], E(d['nom']),
        ''.join('<li>%s%s</li>' % (ligne(*s), '<ul>%s</ul>' % ''.join('<li>%s</li>' % ligne(*x) for x in k) if k else '') for s, k in sec)))
t = open('bibliotheque.html', encoding='utf-8').read()
def poser(m, v):
    global t
    t, n = re.subn(r'<!--%s-->.*?<!--/%s-->' % (m, m), lambda _: '<!--%s-->%s<!--/%s-->' % (m, v, m), t, flags=re.S); assert n == 1, m
poser('REGLES', '\n'.join(out))
poser('FRANCE', ''.join('<li data-fr="%s"><b>%s</b> <span>%s</span></li>' % (n, n, V(x)) for n, x in fr))
open('bibliotheque.html', 'w', encoding='utf-8').write(t)
print(len(tous), 'lignes de règles,', len(docs), 'chapitres,', len(fr), 'adaptations françaises')
