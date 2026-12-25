# MonTirSportif – Juge

https://juge.montirsportif.com/ — le juge-arbitre de tir sportif (site en français).

Site statique construit sur le modèle des sites Pistolet et Handi : même feuille de style (`css/site.css`),
mêmes scripts (`js/nav.js`, `js/search.js`, `js/share.js`, `js/listen.js`), application installable (`sw.js`, `manifest.webmanifest`).

- Pages : `index.html`, `le-juge-arbitre.html`, `devenir-juge-arbitre.html`, `arbitrage-par-discipline.html`, `arbitrage-10m.html`, `arbitrage-25m.html`, `arbitrage-50m.html`, `arbitrage-ecole-de-tir.html`, `bibliotheque.html`, `reviser.html`, `organisation-arbitrage.html`, `quiz.html`, `disciplines-en-bref.html`,
  `questions-frequentes.html`, `a-propos.html`, `plan-du-site.html`, `c-est-nouveau.html`.
- Les parties encore à rédiger sont marquées par un encadré « En préparation » (`<div class="wip">`).
- Couleur du site : #C00D1E (la veste rouge).
- Le squelette a été fabriqué une fois par `outils/build.py` et `outils/images.py`, à partir des dépôts handi et pistol.
  On modifie ensuite les pages directement : relancer ces scripts réécrirait les pages.
- Bibliothèque : les documents sont dans `data/bibliotheque.txt` (une ligne par document) ; `python3 outils/bibliotheque.py` puis `python3 outils/index_bibliotheque.py` mettent à jour la page et la recherche.
- Après l’ajout d’une page : l’ajouter au menu (`<nav id="nav">`), au fil d’Ariane (`js/nav.js`, liste `T`),
  à `sitemap.xml`, à `sw.js` (liste `PRECACHE`, et changer `VERSION`) et à l’index de recherche `js/search-index.js`.
