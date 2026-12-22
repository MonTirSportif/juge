/* MonTirSportif – recherche d'une règle ISSF par son numéro (ou par un mot de son titre).
   La table est écrite dans bibliotheque.html (outils/regles.py) : sans JavaScript, les chapitres restent consultables.
   La règle cherchée est gardée dans l'adresse : bibliotheque.html#regle-6.10.3.5 */
(function () {
  'use strict';
  var F = document.getElementById('rg-form'); if (!F) return;
  var Q = document.getElementById('rg-q'), R = document.getElementById('rg-res');
  function A(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norme(s) { return s.toLowerCase().replace(/œ/g, 'oe').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  var T = [], C = {}, note = document.getElementById('rg-note').href;
  A('.rg-ch').forEach(function (d) {
    var c = C[d.getAttribute('data-ch')] = { n: d.getAttribute('data-ch'), nom: d.getAttribute('data-nom'), u: d.getAttribute('data-u'), env: d.hasAttribute('data-env'), r: [] };
    A('a[data-n]', d).forEach(function (a) {
      var n = a.getAttribute('data-n').split('-'), i = n[0].lastIndexOf('.'), pre = n[0].slice(0, i + 1), de = +n[0].slice(i + 1), fin = +(n[1] || de), s = a.querySelector('span').textContent;
      if (s.indexOf('Sans titre') === 0) s = '';
      for (var k = de; k <= fin; k++) c.r.push({ n: pre + k, t: s, p: +a.getAttribute('data-p'), c: c, q: ' ' + norme(s) });
    });
    c.r.forEach(function (r, i) { /* la règle va jusqu'au début de la suivante, de même niveau ou plus haut */
      var niv = r.n.split('.').length, j = i + 1; while (j < c.r.length && c.r[j].n.split('.').length > niv) j++;
      r.f = j < c.r.length ? c.r[j].p : r.p; T.push(r);
    });
  });
  var FR = A('#rg-fr [data-fr]').map(function (l) { return { n: l.getAttribute('data-fr'), h: l.querySelector('span').innerHTML }; });
  function trouve(n) { return T.filter(function (r) { return r.n === n; })[0]; }
  function sous(a, b) { return a === b || a.indexOf(b + '.') === 0; }
  /* « Règle 6.10.3.5 b) », « 6,10,3,5 », « 6 10 3 5 », « 6.7.6.2.g » */
  function numero(s) {
    var m = s.toLowerCase().trim().replace(/^(rtg|issf|r[eè]gles?|articles?|art\.?|n°|§|\s)+/, '').match(/^(\d+(?:\s*[.,\s]\s*\d+)*)\.?\s*(?:([a-z])\s*\)?)?\s*$/);
    if (m && m[2] && !/\d\D+\d/.test(m[1])) return null; /* « 10 m » n'est pas un numéro de règle */
    return m && { n: m[1].replace(/[^\d]+/g, '.').replace(/(^|\.)0+(?=\d)/g, '$1'), l: m[2] || '' };
  }
  function pages(r, detail) {
    var e = r.c.env ? 'vers la page ' : 'page ';
    return detail && r.f > r.p ? (r.c.env ? 'vers les pages ' : 'pages ') + r.p + ' à ' + r.f : e + r.p;
  }
  function lien(r) { return '<a class="rg-go" href="' + esc(r.c.u) + '#page=' + r.p + '" target="_blank" rel="noopener">Ouvrir le règlement, page ' + r.p + '\u00a0↗<span class="bi-vh"> (nouvel onglet)</span></a>'; }
  function bouton(r) { return '<li><button type="button" data-rg="' + r.n + '"><b>' + r.n + '</b> <span>' + esc(r.t || 'Sans titre') + '</span></button></li>'; }
  function france(n) {
    var l = FR.filter(function (f) { return sous(f.n, n) || sous(n, f.n); });
    return l.length ? '<div class="bi-ret bi-att" role="note"><p>Attention</p><p>En France, une adaptation existe (note de la FFTir de juillet 2025).</p><ul>' + l.map(function (f) { return '<li><b>' + f.n + '</b> ' + f.h + '</li>'; }).join('') + '</ul><p><a href="' + esc(note) + '" target="_blank" rel="noopener">Lire la note de la FFTir ↗<span class="bi-vh"> (nouvel onglet)</span></a></p></div>' : '';
  }
  function fiche(x) {
    var p = x.n.split('.'), c = C[p[0]], tout = x.n + (x.l ? ' ' + x.l + ')' : '');
    if (!c) return '<p><b>Le chapitre ' + p[0] + ' n’est pas dans cette recherche.</b> Elle couvre les chapitres 6 à 10. Pour les autres, ouvrez le règlement complet de l’ISSF, en anglais, dans la liste des documents.</p>';
    if (p.length === 1) return '<p class="rg-t"><b>Chapitre ' + c.n + '</b> ' + esc(c.nom) + '</p><p>Choisissez une section.</p><ul class="rg-l">' + c.r.filter(function (r) { return r.n.split('.').length === 2; }).map(bouton).join('') + '</ul>';
    if (p[0] === '6' && p[1] === '22') return '<p><b>La règle ' + tout + ' a changé de numéro.</b> Le code vestimentaire est maintenant la section 6.20.</p>' + fiche({ n: '6.20', l: '' });
    var r = null, k = p.length; while (k > 1 && !(r = trouve(p.slice(0, k).join('.')))) k--;
    var S = c.r.filter(function (y) { return y.n.split('.').length === 2; });
    if (!r) return '<p><b>La règle ' + tout + ' n’existe pas.</b> Le chapitre ' + c.n + ' (' + esc(c.nom) + ') va de ' + S[0].n + ' à ' + S[S.length - 1].n + '.</p>';
    var E = c.r.filter(function (y) { return y.n.indexOf(r.n + '.') === 0; }), h = '', s = trouve(p.slice(0, 2).join('.'));
    /* troisième niveau connu mais numéro absent : on le dit, et on montre la section */
    if (k === 2 && p.length > 2 && E.length) return '<p><b>La règle ' + p.slice(0, 3).join('.') + ' n’est pas dans la table du règlement.</b> La section ' + r.n + ' va de ' + E[0].n + ' à ' + E[E.length - 1].n + '.</p>' + fiche({ n: r.n, l: '' });
    var plus = k < p.length || x.l;
    h += '<p class="rg-fil">' + c.n + ' ' + esc(c.nom) + (r !== s ? ' <span aria-hidden="true">›</span> <button type="button" data-rg="' + s.n + '">' + s.n + ' ' + esc(s.t) + '</button>' : '') + '</p>';
    h += '<p class="rg-t"><b>' + r.n + '</b> ' + esc(r.t || 'Sans titre dans le règlement') + '</p>';
    if (plus) h += '<p>Le détail ' + tout + ' est dans la règle ' + r.n + ', ' + pages(r, 1) + '. Dans le PDF, cherchez <b>' + x.n + '</b>.</p>';
    else h += '<p>' + (pages(r, 1).charAt(0).toUpperCase() + pages(r, 1).slice(1)) + ' du règlement.</p>';
    h += lien(r) + france(x.n + (x.l ? '.' + x.l : ''));
    if (!plus && E.length) h += '<p>Les règles de cette section :</p><ul class="rg-l">' + E.map(bouton).join('') + '</ul>';
    return h;
  }
  function titres(q) {
    var M = norme(q).split(' ').filter(function (m) { return m.length > 1 && !/^(de|du|des|le|la|les|au|aux|et|en|un|une|regle|regles)$/.test(m); });
    if (!M.length) return '<p>Tapez un numéro de règle ou un mot de son titre.</p>';
    var l = T.filter(function (r) { return r.t && M.every(function (m) { return r.q.indexOf(' ' + (m.length > 4 ? m.replace(/s$/, '') : m)) >= 0; }); });
    if (!l.length) return '<p><b>Aucun titre de règle ne contient « ' + esc(q.trim()) + ' ».</b> Essayez un mot plus court ou le numéro de la règle.</p>';
    return '<p><b>' + l.length + (l.length > 1 ? ' règles trouvées' : ' règle trouvée') + '</b></p>' + Object.keys(C).map(function (k) {
      var g = l.filter(function (r) { return r.c === C[k]; }); return g.length ? '<p class="rg-c">' + k + ' ' + esc(C[k].nom) + '</p><ul class="rg-l">' + g.map(bouton).join('') + '</ul>' : '';
    }).join('');
  }
  function maj(sansAdresse) {
    var q = Q.value, x = numero(q); R.hidden = !q.trim(); R.innerHTML = q.trim() ? (x ? fiche(x) : titres(q)) : '';
    if (!sansAdresse) { var h = q.trim() ? '#regle-' + encodeURIComponent(x ? x.n + (x.l ? '.' + x.l : '') : q.trim()) : ''; if (h || /^#regle-/.test(location.hash)) try { history.replaceState(null, '', location.pathname + location.search + h); } catch (e) {} }
  }
  function aller(v, focus) { Q.value = v; maj(); if (focus) { R.focus({ preventScroll: true }); } F.scrollIntoView({ block: 'start' }); }
  function lire() { var m = /^#regle-(.+)$/.exec(location.hash); if (m) { try { Q.value = decodeURIComponent(m[1]); } catch (e) { return; } maj(true); F.scrollIntoView({ block: 'start' }); } }
  F.addEventListener('submit', function (e) { e.preventDefault(); maj(); Q.blur(); });
  Q.addEventListener('input', function () { maj(); });
  document.addEventListener('click', function (e) { var b = e.target.closest('[data-rg]'); if (b) aller(b.getAttribute('data-rg'), true); });
  /* un numéro tapé dans la recherche de documents : on propose la recherche de règle */
  var D = document.getElementById('bi-q'), P = document.getElementById('rg-pont');
  function pont() { var x = /\d\s*[.,]\s*\d/.test(D.value) && numero(D.value); P.hidden = !x; if (x) { P.textContent = 'Voir la règle ' + x.n; P.setAttribute('data-rg', x.n + (x.l ? '.' + x.l : '')); } }
  if (D && P) { D.addEventListener('input', pont); setTimeout(pont, 0); }
  F.hidden = false; addEventListener('hashchange', lire); lire();
})();
