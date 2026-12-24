"""Construit le site juge.montirsportif.com (lancé par .github/workflows/construire.yml).
Construit le squelette du site juge.montirsportif.com à partir du gabarit Handi/Pistolet."""
import json, os, re, shutil, sys

SRC = os.environ.get('SRC', '_src')   # copies des dépôts handi et pistol (gabarit commun)
H = SRC + '/handi'
P = SRC + '/pistol'
J = os.environ.get('OUT', '.')
DOM = 'https://juge.montirsportif.com/'
ACC = '#C00D1E'
ACC_ID = 'c00d1e'
TODAY = '2026-12-12'

# ---------- fichiers communs ----------
for d in ('css', 'fonts'):
    shutil.copytree(H + '/' + d, J + '/' + d, dirs_exist_ok=True)
os.makedirs(J + '/js', exist_ok=True); os.makedirs(J + '/img/illus', exist_ok=True)
for f in ['icones.svg', 'logo.webp', 'logo.png'] + [x for x in os.listdir(H + '/img') if x.startswith('picto-') or x.startswith('fftir-ecole-de-tir')]:
    shutil.copy(H + '/img/' + f, J + '/img/' + f)
# illustrations recolorées dans la couleur du site
ILL = {'shield': 'shield-5a6676', 'stairs': 'stairs-12938a', 'commands': 'commands-c6302c', 'book': 'book-c00d1e',
       'faq': 'faq-44546a', 'team': 'team-44546a', 'map': 'map-44546a', 'calendar': 'calendar-12938a', 'compass': 'compass-44546a'}
for k, src in ILL.items():
    s = open(P + '/img/illus/' + src + '.svg').read()
    s = re.sub('#' + src.split('-')[1], ACC, s, flags=re.I)
    open(J + '/img/illus/%s-%s.svg' % (k, ACC_ID), 'w').write(s)

SITES_SEARCH = '[["pistol","Pistolet"],["prep","Préparation"],["rifle","Carabine"],["edt","École de tir"],["sq","SQ"],["thot","Thot"],["tar","TAR"],["handi","Handi"],["juge","Juge"],["club","Club"],["actu","Actu"]]'
s = open(H + '/js/search.js').read()
s = s.replace('var SELF="handi";', 'var SELF="juge";')
s = re.sub(r'var SITES=\[.*?\]\];', 'var SITES=' + SITES_SEARCH + ';', s, count=1)
s = s.replace('Rechercher : classification, matériel, épreuves…', 'Rechercher : livret, commandements, incident…')
open(J + '/js/search.js', 'w').write(s)

s = open(H + '/js/share.js').read().replace('https://handi.montirsportif.com/', DOM)
s = s.replace("['handi', 'Handi'], ['club', 'Club']", "['handi', 'Handi'], ['juge', 'Juge'], ['club', 'Club']")
open(J + '/js/share.js', 'w').write(s)
shutil.copy(H + '/js/listen.js', J + '/js/listen.js')

# ---------- pages ----------
NAV = [('index.html', 'Accueil'), ('le-juge-arbitre.html', 'Le juge-arbitre'), ('devenir-juge-arbitre.html', 'Devenir juge-arbitre'),
       ('arbitrage-par-discipline.html', 'Par discipline'), ('reviser.html', 'Réviser'),
       ('questions-frequentes.html', 'Questions fréquentes'), ('a-propos.html', 'À propos')]

s = open(H + '/js/nav.js').read()
T = "  var T = {\n" + ",\n".join("    '%s': [%s, %s]" % (u, json.dumps(t, ensure_ascii=False).replace('"', "'"), "null" if u == 'index.html' else "'index.html'")
                                for u, t in NAV + [('c-est-nouveau.html', "C’est nouveau"), ('plan-du-site.html', 'Plan du site')]) + "\n  };"
s = re.sub(r"  var T = \{.*?\n  \};", lambda m: T, s, count=1, flags=re.S)
s = s.replace("    add(rel('navigation.html'), ico('compass') + 'Naviguer dans le site');\n", '')
s = s.replace("    ['handi', 'Handi', 'Handi-tir et para-tir', 'picto-handy.png'],\n",
              "    ['handi', 'Handi', 'Handi-tir et para-tir', 'picto-handy.png'],\n    ['juge', 'Juge', 'Le juge-arbitre', 'picto-juge.png'],\n")
s = s.replace('(pistol|prep|rifle|edt|sq|thot|tar|handi|club|actu)', '(pistol|prep|rifle|edt|sq|thot|tar|handi|juge|club|actu)')
assert "'juge'" in s and 'navigation.html' not in s
open(J + '/js/nav.js', 'w').write(s)

GTM = open(H + '/a-propos.html').read().split('<meta name="viewport"')[0].split('<meta charset="utf-8">\n')[1]
STYLES = '''<style>.home-tools{margin:0 0 1rem}.home-tools .print-btn{margin-left:0;display:inline-block;text-decoration:none}.nav-site-btn{background:var(--acc)!important;border-color:var(--acc)!important;color:#fff!important;font-weight:600}@media print{.home-tools{display:none}}</style>
<style>.tile .soon{margin-top:.3rem;font-weight:700;color:var(--t);font-size:.75rem;letter-spacing:.04em;text-transform:uppercase}.nav-ext{margin-left:auto}</style>
<style>.wip{border:1px dashed var(--acc);border-radius:12px;padding:.7rem 1rem;color:var(--mut);background:var(--card);margin:.8rem 0}.wip b{color:var(--acc)}</style>'''
SEARCH_BTN = '<button type="button" class="srch-btn" id="srch-btn" aria-label="Rechercher dans le site" title="Rechercher (touche /)"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><line x1="15.5" y1="15.5" x2="21" y2="21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span>Rechercher</span></button>'
FOOT = '''<footer> <img class="footlogo" src="img/logo.webp" alt="MonTirSportif" width="700" height="449"> <p><b>MonTirSportif</b> — La passion du tir et du partage. Nous écrire : <a href="mailto:contact@MonTirSportif.fr">contact@MonTirSportif.fr</a></p>
<p class="foot-links"><a href="c-est-nouveau.html">C’est nouveau</a> · <a href="plan-du-site.html">Plan du site</a> · <a href="a-propos.html">À propos</a> · <a href="https://pistol.montirsportif.com/bensport.html" target="_blank" rel="noopener">bensport</a></p>
<div id="mts-footer-commun"><p class="foot-links"><a href="https://pistol.montirsportif.com/mentions-legales.html">Mentions légales</a> · <a href="https://pistol.montirsportif.com/confidentialite.html">Confidentialité et cookies</a></p></div>
<script src="https://pistol.montirsportif.com/js/footer-commun.js" defer></script>
</footer>

<script src="js/share.js?v=20261212j"></script>
<script src="js/nav.js?v=20261224mlaic" defer></script>
<script src="js/search.js?v=20261212j" data-base=""></script>
<script src="js/listen.js"></script>
<script>(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var t=document.getElementById(h);if(!t)return;if(t.tagName==="SECTION"){var m=t.querySelector(":scope>details.sec-more");if(m)m.open=true;}var d=t.closest("details");while(d){d.open=true;d=d.parentElement&&d.parentElement.closest("details");}if(t.tagName!=="SECTION")setTimeout(function(){t.scrollIntoView();},0);}window.addEventListener("hashchange",o);if(document.readyState!=="loading")o();else document.addEventListener("DOMContentLoaded",o);})();</script>
</body>
</html>
'''
WIP = '<div class="wip"><b>En préparation.</b> Cette partie sera rédigée prochainement.</div>'


def nav(cur):
    return '<nav id="nav">' + ''.join('<a href="%s"%s style="--navc:%s">%s</a>' % (u, ' class="on"' if u == cur else '', ACC, t) for u, t in NAV) + '</nav>'


def head(url, title, desc, crumb=None, extra='', base=False, noindex=False):
    full = DOM + ('' if url == 'index.html' else url)
    ld = ''
    if crumb:
        ld = '<script type="application/ld+json">%s</script>\n' % json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "MonTirSportif – Juge", "item": DOM}, {"@type": "ListItem", "position": 2, "name": crumb, "item": full}]}, ensure_ascii=False)
    return '''<!DOCTYPE html>
<html lang="fr" data-mts-site="juge">
<head>
<meta charset="utf-8">
%s%s<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
%s<link rel="icon" type="image/png" href="img/favicon-juge.png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="apple-mobile-web-app-title" content="Juge">
<meta name="theme-color" content="#e9ecf0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121519" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" href="img/app/apple-touch-icon-v2.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MonTirSportif">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%simg/partage/index.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Le juge-arbitre de tir sportif">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="%simg/partage/index.jpg">
<link rel="preload" href="https://pistol.montirsportif.com/fonts/luciole-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css?v=20261209b">
%s
%s%s
<link rel="stylesheet" href="https://pistol.montirsportif.com/css/mts-commun.css">
</head>
''' % ('<base href="%s">\n' % DOM if base else '', GTM, title, desc,
       ('<meta name="robots" content="noindex">\n' if noindex else '<link rel="canonical" href="%s">\n' % full),
       title, desc, full, DOM, DOM, STYLES, ld, extra)


def page(url, title, desc, crumb, illus, kicker, h1, lead, sections, cur=None, extra_head='', after=''):
    som = ''.join('<li><a href="#%s">%s</a><span> — %s</span></li>' % (i, t, k) for i, k, t, _ in sections)
    body = ''
    for n, (i, k, t, html) in enumerate(sections):
        body += '<section id="%s"%s><div class="kicker">%s</div><h2>%s</h2>\n%s</section>\n' % (i, ' class="first"' if n == 0 else '', k, t, html)
    vid = url[:-5]
    out = head(url, title, desc, crumb, extra_head) + '''<body>
<a class="skip-link" href="#%s">Aller au contenu</a>
<header><div class="bar"><a class="logo" href="index.html" aria-label="MonTirSportif Juge — accueil"><img src="img/logo.webp" alt="MonTirSportif" width="700" height="449"></a>
%s%s</div></header>
<main class="view on" id="%s" style="--acc:%s">
<div class="theme-head"><img class="th-illus" src="img/illus/%s-%s.svg" alt="" width="400" height="300"><a class="back" href="index.html">← Retour</a><button type="button" class="print-btn" onclick="window.print()" title="Imprimer cette page ou l’enregistrer en PDF"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>Imprimer</button><div class="kicker">%s</div><h1>%s</h1>
<p class="lead">%s</p>
<nav class="somm" aria-label="Sommaire"><p class="somm-t">Sommaire</p><ul>%s</ul></nav></div>
%s%s<p class="print-src" style="margin-top:8mm;font-size:9pt;color:#444">MonTirSportif – %s%s</p></main>
''' % (vid, nav(cur or url), SEARCH_BTN, vid, ACC, illus, ACC_ID, kicker, h1, lead, som, body, after, DOM, url) + FOOT
    open(J + '/' + url, 'w').write(out)
    return sections


def links(items):
    return '<div class="links">' + ''.join('<a href="%s"%s><b>%s</b><small>%s</small></a>' % (u, ' target="_blank" rel="noopener"' if u.startswith('http') else '', b, s) for u, b, s in items) + '</div>'


FFTIR_LINKS = [
    ('https://www.fftir.org/devenir-arbitre/', 'Devenir arbitre', 'FFTir ↗'),
    ('https://fftir.org/images/documents/livret_1_juge_arbitre_janvier_2019.pdf', 'Livret 1 du juge-arbitre', 'FFTir · PDF ↗'),
    ('https://drive.google.com/file/d/1U_esxtOtOYzBsFZDkCnS1TjHFGJxN0QZ/view', 'Synthèse du livret 1', 'MonTirSportif · PDF ↗'),
    ('https://www.montirsportif.com/livret-juge-arbitre-n2/', 'Livret 2 du juge-arbitre', 'montirsportif.com ↗')]
REV_LINKS = [
    ('https://www.montirsportif.com/arbitre-livret-1-quizz/', 'Quiz du livret 1', 'montirsportif.com ↗'),
    ('https://www.montirsportif.com/qcm-juge-arbitre-livret-1/', 'QCM du livret 1', 'montirsportif.com ↗'),
    ('https://www.montirsportif.com/juge-arbitre-livret-1-revision-par-discipline/', 'Réviser par discipline', 'montirsportif.com ↗'),
    ('https://www.montirsportif.com/qcm-fftir/', 'Le QCM FFTir', 'montirsportif.com ↗')]

ALL = {}

ALL['le-juge-arbitre.html'] = page('le-juge-arbitre.html', 'Le juge-arbitre de tir : rôle et missions – MonTirSportif Juge',
    'Le juge-arbitre de tir sportif : son rôle avant, pendant et après le match, ses qualités, son comportement, son statut et la veste rouge.',
    'Le juge-arbitre', 'shield', 'Les vestes rouges', 'Le juge-arbitre',
    'Le juge-arbitre garantit l’intégrité sportive : son impartialité est sa première qualité. Sans arbitre, pas de compétition.', [
    ('ja-role', 'Ses missions', 'Le rôle du juge-arbitre', '''<p>Bénévole, le juge-arbitre offre à tous les mêmes conditions pour que chacun donne le meilleur de lui-même.</p>
<div class="grid3"><div class="card"><h3>Avant le match</h3><p>Contrôle des armes et des équipements, des plans de tir et des palmarès.</p></div>
<div class="card"><h3>Pendant le match</h3><p>Positions de tir, incidents, cibles papier ou électroniques, direction des tirs, annonce et comptage des résultats.</p></div>
<div class="card"><h3>Au jury</h3><p>Contrôle des installations, réclamations, vérification du classement.</p></div></div>
''' + WIP),
    ('ja-qualites', 'Le savoir-être', 'Les qualités du juge-arbitre', WIP),
    ('ja-comportement', 'Sur le pas de tir', 'Le comportement en compétition', '<p>L’attitude, la façon d’intervenir pendant un match et le rôle pédagogique auprès des tireurs.</p>' + WIP),
    ('ja-statut', 'Les niveaux', 'Le statut et l’évolution', WIP),
    ('ja-veste', 'La tenue', 'La veste rouge', WIP)])

ALL['devenir-juge-arbitre.html'] = page('devenir-juge-arbitre.html', 'Devenir juge-arbitre de tir : formation et livrets – MonTirSportif Juge',
    'Devenir juge-arbitre à la FFTir : pourquoi s’engager, la formation, le livret 1, le livret 2, l’examen et les documents officiels.',
    'Devenir juge-arbitre', 'stairs', 'Se former', 'Devenir juge-arbitre',
    'La FFTir forme ses juges-arbitres à partir de deux livrets. La formation se poursuit par la pratique, au fil des compétitions.', [
    ('dv-pourquoi', 'S’engager', 'Pourquoi devenir juge-arbitre ?', WIP),
    ('dv-formation', 'Le parcours', 'La formation', '<p>La formation s’appuie sur deux livrets, puis sur la pratique en compétition.</p>' + WIP),
    ('dv-livret1', 'Les bases', 'Le livret 1', '<p>Le livret 1 couvre le juge-arbitre (accès, évolution, statut), son comportement (attitude, intervention en match, rôle pédagogique), la sécurité (transport, pas de tir, stockage) et les connaissances générales des disciplines.</p>' + WIP),
    ('dv-livret2', 'Aller plus loin', 'Le livret 2', WIP),
    ('dv-examen', 'Valider', 'L’examen', WIP),
    ('dv-documents', 'Les textes', 'Les documents officiels', links(FFTIR_LINKS))])

ALL['arbitrage-par-discipline.html'] = page('arbitrage-par-discipline.html', 'L’arbitrage par discipline : 10, 25 et 50 m – MonTirSportif Juge',
    'L’arbitrage discipline par discipline : pas de tir 10 m, 25 m et 50 m, école de tir et autres disciplines. Commandements, consignes et incidents.',
    'Par discipline', 'commands', 'Sur le pas de tir', 'L’arbitrage par discipline',
    'Les commandements, les consignes et la gestion des incidents, pas de tir par pas de tir.', [
    ('ad-10m', 'Air comprimé', 'Pas de tir 10 m', '<p>En attendant, le mémo du site Pistolet : <a href="https://pistol.montirsportif.com/arbitrage.html#arb-10m" target="_blank" rel="noopener">l’arbitrage au pistolet à 10 m ↗</a>.</p>' + WIP),
    ('ad-25m', 'Pistolet', 'Pas de tir 25 m', '<p>En attendant, le mémo du site Pistolet : <a href="https://pistol.montirsportif.com/arbitrage.html#arb-25m" target="_blank" rel="noopener">l’arbitrage au pistolet à 25 m ↗</a>.</p>' + WIP),
    ('ad-50m', 'Petit calibre', 'Pas de tir 50 m', '<p>En attendant, le mémo du site Pistolet : <a href="https://pistol.montirsportif.com/arbitrage.html#arb-50m" target="_blank" rel="noopener">l’arbitrage au pistolet à 50 m ↗</a>.</p>' + WIP),
    ('ad-edt', 'Les jeunes', 'École de tir', '<p>En attendant, le mémo du site Pistolet : <a href="https://pistol.montirsportif.com/arbitrage.html#arb-edt" target="_blank" rel="noopener">l’école de tir à 10 m ↗</a>.</p>' + WIP),
    ('ad-autres', 'Et aussi', 'Les autres disciplines', WIP)])

ALL['reviser.html'] = page('reviser.html', 'Réviser l’examen de juge-arbitre : QCM et quiz – MonTirSportif Juge',
    'Réviser l’examen de juge-arbitre de tir : QCM et quiz du livret 1, révision par discipline et QCM FFTir sur montirsportif.com.',
    'Réviser', 'book', 'S’entraîner', 'Réviser',
    'Des QCM et des quiz pour préparer l’examen de juge-arbitre.', [
    ('rv-qcm', 'S’entraîner', 'QCM et quiz', links(REV_LINKS)),
    ('rv-methode', 'Bien réviser', 'La méthode', WIP)])

ALL['questions-frequentes.html'] = page('questions-frequentes.html', 'Questions fréquentes sur le juge-arbitre – MonTirSportif Juge',
    'Les questions fréquentes sur le juge-arbitre de tir sportif : son rôle, la formation, les livrets et la révision.',
    'Questions fréquentes', 'faq', 'Vos questions', 'Questions fréquentes',
    'Les réponses aux questions que l’on se pose le plus souvent sur l’arbitrage.', [
    ('faq-liste', 'Les réponses', 'Les questions', '''<details class="card faq-item"><summary>Qui sont les « vestes rouges » ?</summary><p>Ce sont les juges-arbitres, reconnaissables à leur veste rouge. Ils veillent à la sécurité et à l’équité de la compétition. Voir <a href="le-juge-arbitre.html">Le juge-arbitre</a>.</p></details>
<details class="card faq-item"><summary>Où trouver le livret 1 du juge-arbitre ?</summary><p>Sur le site de la FFTir. Le lien est sur la page <a href="devenir-juge-arbitre.html#dv-documents">Devenir juge-arbitre</a>.</p></details>
<details class="card faq-item"><summary>Comment réviser l’examen ?</summary><p>Avec les QCM et les quiz de la page <a href="reviser.html">Réviser</a>.</p></details>
''' + '<div class="wip"><b>D’autres questions arrivent.</b> Une question ? Écrivez-nous à <a href="mailto:contact@MonTirSportif.fr">contact@MonTirSportif.fr</a>.</div>')])

SITES = [('guide', 'https://guide.montirsportif.com/', 'picto-guide.webp', 'Le guide', 'Toutes les pages des sites MonTirSportif au même endroit : recherche, parcours et dossiers.'),
         ('pistol', 'https://pistol.montirsportif.com/', 'picto-pistolet-fftir.webp', 'Le site Pistolet', 'Le pistolet ISSF : technique, mental, matériel, épreuves de 10 à 50 m, outils d’entraînement.'),
         ('prep', 'https://prep.montirsportif.com/', 'picto-prep.webp', 'Le site Préparation du tireur', 'Technique, mental, matériel, physique et tactique de match, avec exercices et fiches.'),
         ('rifle', 'https://rifle.montirsportif.com/', 'picto-carabine-fftir.webp', 'Le site Carabine', 'La carabine ISSF : épreuves à 10, 50 et 300 m, préparation du tireur.'),
         ('edt', 'https://edt.montirsportif.com/', 'fftir-ecole-de-tir.webp', 'Le site École de tir', 'Les jeunes de 7 à 14 ans : catégories, cibles couleur, compétitions.'),
         ('handi', 'https://handi.montirsportif.com/', 'picto-handy.webp', 'Le site Handi', 'Handi-tir et Para-tir : classification, épreuves paralympiques, matériel adapté.'),
         ('juge', DOM, 'picto-juge.webp', 'Le site Juge', 'Le juge-arbitre : son rôle, la formation, l’arbitrage par discipline, la révision.'),
         ('tar', 'https://tar.montirsportif.com/', 'picto-tar-fftir.webp', 'Le site TAR', 'Le tir aux armes réglementaires : fondamentaux, épreuves, compétitions.'),
         ('sq', 'https://sq.montirsportif.com/', 'picto-sq.webp', 'SQ', 'La cible électronique SQ Air expliquée : exercices, séance type, fiches.'),
         ('club', 'https://club.montirsportif.com/', 'picto-club.webp', 'Le site Club', 'Créer, gérer et animer un club : association, licences, stand, encadrement.'),
         ('actu', 'https://actu.montirsportif.com/', 'picto-actu.webp', 'Le site Actu', 'L’actualité du tir sportif : calendrier des championnats, informations fédérales.'),
         ('thot', 'https://thot.montirsportif.com/', 'picto-thot.webp', 'Le site Thot', 'Le mot de passe fort expliqué : les 5 règles, un testeur et les bons réflexes.')]
sites_html = '<style>.mts-sites{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:.7rem;margin:1rem 0 .6rem}.mts-sites a,.mts-sites div{display:flex;gap:.75rem;align-items:flex-start;padding:.8rem .9rem;border:1px solid var(--line,#ddd);border-radius:14px;background:var(--card,#fff);color:inherit;text-decoration:none}.mts-sites a:hover{border-color:currentColor}.mts-sites img{width:44px;height:44px;flex:none;object-fit:contain}.mts-sites b{display:block;font-size:1.02rem}.mts-sites small{display:block;font-size:.88rem;line-height:1.35;opacity:.85;margin-top:.15rem}.mts-sites .dom{font-size:.78rem;opacity:.65;margin-top:.3rem}.mts-sites .here{border-style:dashed;opacity:.8}.mts-sites .here b:after{content:" · vous êtes ici";font-weight:400;font-size:.8rem}</style><div class="mts-sites">'
for k, u, img, b, sm in SITES:
    inner = '<img src="img/%s" alt="" width="44" height="44" loading="lazy"><span><b>%s</b><small>%s</small><span class="dom">%s%s</span></span>' % (img, b, sm, u.split('//')[1].rstrip('/'), '' if k == 'juge' else ' ↗')
    sites_html += ('<div class="here" aria-current="page">%s</div>' % inner) if k == 'juge' else '<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, inner)
sites_html += '</div><p class="sq-help" style="font-size:.9rem">Et le site historique <a href="https://www.montirsportif.com/" target="_blank" rel="noopener">MonTirSportif.com ↗</a> : QCM FFTir, quiz et cibles à imprimer.</p>'

ALL['a-propos.html'] = page('a-propos.html', 'À propos – MonTirSportif Juge',
    'À propos du site Juge de MonTirSportif : le projet, la famille de sites, contact, avertissement et cookies.',
    'À propos', 'team', 'Qui sommes-nous ?', 'À propos du site Juge',
    'Le site Juge rassemble l’essentiel sur le juge-arbitre de tir sportif : pour ceux qui veulent le devenir, ceux qui le sont, et les tireurs qui veulent savoir à quoi s’attendre en match.', [
    ('ap-site', 'Le site', 'Le site Juge', '<p>MonTirSportif est un projet associatif porté par un collectif de tireurs bénévoles. Pour l’équipe, les partenaires et le soutien au projet, voir <a href="https://pistol.montirsportif.com/a-propos.html" target="_blank" rel="noopener">la page À propos du site Pistolet ↗</a>.</p>'),
    ('ap-famille', 'Nos sites', 'La famille MonTirSportif', sites_html),
    ('ap-contact', 'Nous écrire', 'Contact et réseaux', '''<div class="grid2"><div class="card"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-mail"/></svg>Par e-mail</h3><p><a href="mailto:contact@MonTirSportif.fr"><b>contact@MonTirSportif.fr</b></a></p><p>Une question, une erreur repérée, une idée ? Écrivez-nous.</p></div><div class="card"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-share"/></svg>Sur les réseaux</h3><ul class="check"><li><a href="https://www.youtube.com/@montirsportif" target="_blank" rel="noopener">YouTube ↗</a></li><li><a href="https://www.facebook.com/montirsportif" target="_blank" rel="noopener">Facebook ↗</a></li><li><a href="https://www.instagram.com/montirsportif/" target="_blank" rel="noopener">Instagram ↗</a></li><li><a href="https://www.tiktok.com/@montirsportif" target="_blank" rel="noopener">TikTok ↗</a></li></ul></div></div>'''),
    ('avertissement', 'À lire', 'Avertissement', '<p>Les informations de ce site sont des repères pour se former et réviser. Pour les règles de compétition et l’arbitrage, seuls les règlements officiels de l’ISSF et de la FFTir font foi.</p>'),
    ('cookies', 'Vie privée', 'Cookies et données personnelles', '<p>Ce site ne dépose aucun cookie publicitaire. Nous mesurons l’audience avec Google Analytics pour savoir quelles pages sont lues et améliorer le site.</p><p>Tout le détail, commun à tous les sites MonTirSportif : <a href="https://pistol.montirsportif.com/confidentialite.html">Confidentialité et cookies</a> · <a href="https://pistol.montirsportif.com/mentions-legales.html">Mentions légales</a>.</p>')])

ALL['c-est-nouveau.html'] = page('c-est-nouveau.html', 'C’est nouveau – MonTirSportif Juge', 'Les nouveautés du site Juge de MonTirSportif, de la plus récente à la plus ancienne.',
    'C’est nouveau', 'calendar', 'Le journal du site', 'C’est nouveau', 'Les nouveautés du site Juge, de la plus récente à la plus ancienne.', [
    ('nouveautes', 'Le journal', 'Les nouveautés', links([('index.html', 'Ouverture du site Juge', '12 décembre 2026 · Le squelette du site : le juge-arbitre, devenir juge-arbitre, l’arbitrage par discipline, réviser, questions fréquentes.')]))])

# plan du site : toutes les pages et leurs chapitres
plan = ''
for u, t in NAV:
    if u == 'index.html':
        plan += '<div class="card"><h3><a href="index.html">Accueil</a></h3></div>'
        continue
    secs = ALL[u]
    plan += '<div class="card"><h3><a href="%s">%s</a></h3><ul class="check">%s</ul></div>' % (u, t, ''.join('<li><a href="%s#%s">%s</a></li>' % (u, i, tt) for i, _, tt, _ in secs))
plan += '<div class="card"><h3><a href="c-est-nouveau.html">C’est nouveau</a></h3></div>'
ALL['plan-du-site.html'] = page('plan-du-site.html', 'Plan du site – MonTirSportif Juge', 'Toutes les pages du site Juge de MonTirSportif et leurs chapitres.',
    'Plan du site', 'map', 'Se repérer', 'Plan du site', 'Toutes les pages du site Juge et leurs chapitres.', [
    ('plan', 'Toutes les pages', 'Le plan du site', '<div class="grid2">' + plan + '</div>')])

# ---------- accueil ----------
HOME_SECS = [
    ('c-est-nouveau.html', 'C’est nouveau', 'Les dernières nouveautés du site'),
    ('#role', 'Le rôle du juge-arbitre', 'Les vestes rouges'),
    ('#rubriques', 'Les rubriques', 'Tout le site en un coup d’œil'),
    ('#devenir', 'Devenir juge-arbitre', 'Se former'),
    ('#reviser', 'Réviser', 'QCM et quiz'),
    ('questions-frequentes.html', 'Questions fréquentes', 'Les réponses aux questions courantes'),
    ('#sites', 'Tous nos sites', 'Aussi chez MonTirSportif')]
TILES = [('le-juge-arbitre.html', 'Le juge-arbitre', 'Rôle, qualités, comportement, statut'), ('devenir-juge-arbitre.html', 'Devenir juge-arbitre', 'Formation, livrets 1 et 2, examen'),
         ('arbitrage-par-discipline.html', 'Par discipline', '10 m, 25 m, 50 m, école de tir'), ('reviser.html', 'Réviser', 'QCM et quiz'),
         ('questions-frequentes.html', 'Questions fréquentes', 'Les réponses courantes'), ('plan-du-site.html', 'Plan du site', 'Toutes les pages')]
home = head('index.html', 'Juge-arbitre de tir sportif : rôle, formation, révision – MonTirSportif', 'Le juge-arbitre de tir sportif : son rôle, comment le devenir, l’arbitrage discipline par discipline et des QCM pour réviser l’examen.',
            extra='<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":"https://www.montirsportif.com/#organisation","name":"MonTirSportif","url":"https://www.montirsportif.com/","logo":"https://pistol.montirsportif.com/img/logo.png","email":"contact@MonTirSportif.fr"},{"@type":"WebSite","@id":"%s#site","name":"MonTirSportif – Juge","url":"%s","inLanguage":"fr-FR","publisher":{"@id":"https://www.montirsportif.com/#organisation"}}]}</script>\n<style>details.sec-more{margin-top:.6rem}details.sec-more>summary{display:inline-flex;align-items:center;gap:.4rem;padding:.5rem 1.1rem;border:1px solid var(--line);border-radius:99px;background:var(--card);font-weight:600;color:var(--acc)}details.sec-more>summary::after{display:none}details.sec-more[open]>summary{margin-bottom:.8rem}details.sec-more[open]>summary .sm-o{display:none}details.sec-more:not([open])>summary .sm-c{display:none}@media print{details.sec-more>*{display:block}}</style>\n' % (DOM, DOM))
MORE = '<details class="sec-more"><summary><span class="sm-o">Afficher la suite ▾</span><span class="sm-c">Replier ▴</span></summary>%s</details>'
home += '''<body>
<a class="skip-link" href="#accueil">Aller au contenu</a>
<header><div class="bar"><a class="logo" href="index.html" aria-label="MonTirSportif Juge — accueil"><img src="img/logo.webp" alt="MonTirSportif" width="700" height="449"></a>
%s%s</div></header>
<main class="view on" id="accueil" style="--acc:%s">
<div class="hero"><div><img src="img/picto-juge.webp" alt="" width="110" height="110" style="display:block;width:110px;height:auto;margin:.2rem 0 .8rem"><div class="kicker">Juge-arbitre · Tir sportif</div>
<h1>Juge, au cœur de la compétition</h1>
<p class="lead">Sans arbitre, pas de compétition. Ce site présente le juge-arbitre de tir sportif : son rôle, comment le devenir, l’arbitrage discipline par discipline, et de quoi réviser l’examen.</p>
<nav class="somm" aria-label="Sommaire"><p class="somm-t">Sommaire</p><ul>%s</ul></nav></div>
<figure class="herologo"><div class="herologo-in"><img src="img/logo.webp" alt="Logo MonTirSportif" width="700" height="449"></div></figure></div>

<section id="role" class="first"><div class="kicker">Les vestes rouges</div><h2>Le rôle du juge-arbitre</h2>
<p>Le juge-arbitre garantit l’intégrité sportive : son impartialité est sa première qualité. Bénévole, il offre à tous les mêmes conditions pour que chacun donne le meilleur de lui-même.</p>
%s</section>

<section id="rubriques"><div class="kicker">Tout le site</div><h2>Les rubriques</h2>
<div class="tiles">%s</div></section>

<section id="devenir"><div class="kicker">Se former</div><h2>Devenir juge-arbitre</h2>
<p>La FFTir forme ses juges-arbitres à partir de deux livrets. La formation se poursuit par la pratique, au fil des compétitions.</p>
%s</section>

<section id="reviser"><div class="kicker">S’entraîner</div><h2>Réviser</h2>
<p>Des QCM et des quiz pour préparer l’examen de juge-arbitre.</p>
%s</section>

<section id="sites"><div class="kicker">Aussi chez MonTirSportif</div><h2>Tous nos sites</h2>
<p>MonTirSportif, ce sont des sites complémentaires, gratuits et sans publicité, pour tous les tireurs, les jeunes, les entraîneurs, les arbitres et les clubs.</p>
%s</section>
</main>
''' % (nav('index.html'), SEARCH_BTN, ACC,
       ''.join('<li><a href="%s">%s</a><span> — %s</span></li>' % x for x in HOME_SECS),
       MORE % ('<ul class="check"><li><b>Avant le match</b> : contrôle des armes et des équipements, des plans de tir et des palmarès.</li><li><b>Pendant le match</b> : positions de tir, incidents, cibles, direction des tirs, résultats.</li><li><b>Au jury</b> : installations, réclamations, vérification du classement.</li></ul><p><a href="le-juge-arbitre.html">Tout sur le juge-arbitre →</a></p>'),
       ''.join('<a class="tile" href="%s" style="--t:%s;text-decoration:none;color:inherit"><b>%s</b><small>%s</small></a>' % (u, ACC, t, s) for u, t, s in TILES),
       MORE % (links(FFTIR_LINKS) + '<p><a href="devenir-juge-arbitre.html">Le parcours pour devenir juge-arbitre →</a></p>'),
       MORE % links(REV_LINKS),
       MORE % sites_html) + FOOT
open(J + '/index.html', 'w').write(home)

# ---------- 404, hors connexion ----------
nf = head('404.html', 'Page introuvable – MonTirSportif Juge', 'Cette page n’existe pas.', base=True, noindex=True) + '''<body>
<a class="skip-link" href="#introuvable">Aller au contenu</a>
<header><div class="bar"><a class="logo" href="index.html" aria-label="MonTirSportif Juge — accueil"><img src="img/logo.webp" alt="MonTirSportif" width="700" height="449"></a>
%s%s</div></header>
<main class="view on" id="introuvable" style="--acc:%s">
<div class="theme-head"><img class="th-illus" src="img/illus/compass-%s.svg" alt="" width="400" height="300"><div class="kicker">Erreur 404</div><h1>Cette page n’existe pas</h1>
<p class="lead">L’adresse est peut-être mal tapée, ou la page a changé de place. Voici comment retrouver ce que vous cherchiez.</p></div>
<section><div class="grid2"><div class="card"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-search"/></svg>Rechercher</h3><p>Cherchez dans ce site et dans tous les sites MonTirSportif.</p><p><button type="button" class="dop-btn" id="nf-srch" style="cursor:pointer;border:0;font:inherit">Rechercher</button></p></div><div class="card"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-home"/></svg>Repartir d’un endroit connu</h3><ul class="check"><li><a href="https://guide.montirsportif.com/">Chercher dans le guide de tous les sites ↗</a></li><li><a href="./">L’accueil du site</a></li><li><a href="plan-du-site.html">Le plan du site : toutes les pages</a></li></ul></div></div></section>
<script>(function(){var b=document.getElementById("nf-srch");var w=decodeURIComponent(location.pathname.split("/").pop()||"").replace(/\\.html?$/i,"").replace(/[-_+.]+/g," ").trim();if(w&&w.length>2)b.textContent="Rechercher « "+w+" »";b.addEventListener("click",function(){if(window.mtsSearch)window.mtsSearch(w.length>2?w:"");else location.href="plan-du-site.html";});})();</script>
</main>
''' % (nav(None), SEARCH_BTN, ACC, ACC_ID) + FOOT
open(J + '/404.html', 'w').write(nf)
off = open(H + '/offline.html').read().replace('img/picto-handy.png', 'img/favicon-juge.png').replace('#e0601f', ACC)
open(J + '/offline.html', 'w').write(off)

# ---------- index de recherche ----------
idx = []
def strip(h): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h)).strip()
for f in sorted(os.listdir(J)):
    if not f.endswith('.html') or f in ('404.html', 'offline.html'): continue
    t = open(J + '/' + f).read()
    title = strip(re.search(r'<h1>(.*?)</h1>', t, re.S).group(1)); desc = re.search(r'<meta name="description" content="([^"]*)"', t).group(1)
    idx.append({"u": f, "t": title, "p": "Page", "x": desc})
    for i, h2, body in re.findall(r'<section id="([^"]+)"[^>]*><div class="kicker">[^<]*</div><h2>(.*?)</h2>(.*?)</section>', t, re.S):
        x = strip(body.replace(WIP, ''))[:200] or 'En préparation.'
        idx.append({"u": '%s#%s' % (f, i), "t": strip(h2), "p": title, "x": x})
open(J + '/js/search-index.js', 'w').write('window.MTS_IDX=' + json.dumps(idx, ensure_ascii=False) + ';\n')

# ---------- PWA, référencement ----------
pages = ['index.html'] + [u for u, _ in NAV[1:]] + ['c-est-nouveau.html', 'plan-du-site.html']
json.dump({"name": "MonTirSportif – Juge", "short_name": "Juge", "description": "Le juge-arbitre de tir sportif – MonTirSportif, utilisable même sans réseau.",
           "lang": "fr", "start_url": "./?source=appli", "scope": "./", "display": "standalone", "background_color": "#e9ecf0", "theme_color": "#e9ecf0",
           "icons": [{"src": "img/app/icone-192-v2.png", "sizes": "192x192", "type": "image/png"}, {"src": "img/app/icone-512-v2.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "img/app/icone-maskable-512-v2.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
           "shortcuts": [{"name": "Devenir juge-arbitre", "url": "devenir-juge-arbitre.html"}, {"name": "Par discipline", "url": "arbitrage-par-discipline.html"}, {"name": "Réviser", "url": "reviser.html"}]},
          open(J + '/manifest.webmanifest', 'w'), ensure_ascii=False, indent=2)
sw = open(H + '/sw.js').read()
sw = sw.replace('site Handi', 'site Juge').replace("'mts-handi-", "'mts-juge-").replace("'mts-handi-2026-12-12-seo'", "'mts-juge-2026-12-12'")
sw = re.sub(r"var VERSION = '[^']*';", "var VERSION = 'mts-juge-2026-12-12';", sw)
pre = ['./', 'img/icones.svg'] + sorted(p for p in pages if p != 'index.html') + ['index.html', 'offline.html', 'css/site.css?v=20261209b'] + \
      ['fonts/' + f for f in sorted(os.listdir(J + '/fonts')) if f.endswith('.woff2')] + \
      ['img/app/apple-touch-icon-v2.png', 'img/app/icone-192-v2.png', 'img/app/icone-512-v2.png', 'img/logo.webp', 'img/picto-juge.webp', 'img/favicon-juge.png',
       'js/listen.js', 'js/nav.js?v=20261224mlaic', 'js/search.js?v=20261212j', 'js/share.js?v=20261212j', 'manifest.webmanifest']
sw = re.sub(r'var PRECACHE = \[.*?\];', 'var PRECACHE = ' + json.dumps(pre, indent=2, ensure_ascii=False) + ';', sw, flags=re.S)
assert 'handi' not in sw.lower()
open(J + '/sw.js', 'w').write(sw)
open(J + '/robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % DOM)
open(J + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (DOM, '' if p == 'index.html' else p, TODAY) for p in pages) + '</urlset>\n')
open(J + '/CNAME', 'w').write('juge.montirsportif.com\n')
open(J + '/README.md', 'w').write('''# MonTirSportif – Juge

https://juge.montirsportif.com/ — le juge-arbitre de tir sportif (site en français).

Site statique construit sur le modèle des sites Pistolet et Handi : même feuille de style (`css/site.css`),
mêmes scripts (`js/nav.js`, `js/search.js`, `js/share.js`, `js/listen.js`), application installable (`sw.js`, `manifest.webmanifest`).

- Pages : `index.html`, `le-juge-arbitre.html`, `devenir-juge-arbitre.html`, `arbitrage-par-discipline.html`, `reviser.html`,
  `questions-frequentes.html`, `a-propos.html`, `plan-du-site.html`, `c-est-nouveau.html`.
- Les parties encore à rédiger sont marquées par un encadré « En préparation » (`<div class="wip">`).
- Couleur du site : ''' + ACC + ''' (la veste rouge).
- Le squelette a été fabriqué une fois par `outils/build.py` et `outils/images.py` (action GitHub « Construire le site »,
  lancée à la main depuis l’onglet Actions). On modifie ensuite les pages directement : relancer l’action réécrirait les pages.
- Après l’ajout d’une page : l’ajouter au menu (`<nav id="nav">`), au fil d’Ariane (`js/nav.js`, liste `T`),
  à `sitemap.xml`, à `sw.js` (liste `PRECACHE`, et changer `VERSION`) et à l’index de recherche `js/search-index.js`.
''')
print('ok', len(idx), 'entrées de recherche')
