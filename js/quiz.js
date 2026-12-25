/* MonTirSportif – Juge : le quiz. Les questions sont dans js/quiz-questions.js. Rien n'est envoyé : tout reste dans la page. */
(function () {
  'use strict';
  var D = window.MTS_QUIZ, zone = document.getElementById('qz'); if (!D || !zone) return;
  var theme = 'tous', nombre = 10, liste = [], i = 0, rates = [], bons = 0;
  function el(n, a, t) { var e = document.createElement(n); for (var k in a || {}) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; }
  function melange(x) { x = x.slice(); for (var j = x.length - 1; j > 0; j--) { var k = Math.floor(Math.random() * (j + 1)), y = x[j]; x[j] = x[k]; x[k] = y; } return x; }
  function vide() { while (zone.firstChild) zone.removeChild(zone.firstChild); }
  function bouton(t, f, c) { var b = el('button', { type: 'button', 'class': c || 'qz-b' }, t); b.addEventListener('click', f); return b; }
  function choix(titre, opts, val, f) {
    var fs = el('fieldset', { 'class': 'qz-ch' }); fs.appendChild(el('legend', {}, titre));
    opts.forEach(function (o) {
      var l = el('label'), r = el('input', { type: 'radio', name: 'qz-' + titre.length, value: o[0] }); r.checked = o[0] === val;
      r.addEventListener('change', function () { f(o[0]); }); l.appendChild(r); l.appendChild(el('span', {}, o[1])); fs.appendChild(l);
    }); return fs;
  }
  function du(t) { return D.questions.filter(function (q) { return t === 'tous' || q.t === t; }); }
  function accueil() {
    vide();
    zone.appendChild(choix('Choisissez un thème', [['tous', 'Tous les thèmes (' + D.questions.length + ')']].concat(D.themes.map(function (t) { return [t.id, t.nom + ' (' + du(t.id).length + ')']; })), theme, function (v) { theme = v; }));
    zone.appendChild(choix('Combien de questions ?', [[10, '10'], [20, '20'], [999, 'Toutes']], nombre, function (v) { nombre = v; }));
    zone.appendChild(bouton('Commencer', function () { lancer(melange(du(theme)).slice(0, nombre)); }, 'qz-b qz-p'));
  }
  function lancer(l) { liste = l; i = 0; bons = 0; rates = []; question(); }
  function question() {
    var q = liste[i], fini = false; vide();
    zone.appendChild(el('p', { 'class': 'qz-n' }, 'Question ' + (i + 1) + ' sur ' + liste.length));
    var p = el('progress', { max: liste.length, value: i, 'aria-label': 'Avancement' }); zone.appendChild(p);
    var h = el('h3', { tabindex: '-1', id: 'qz-q' }, q.q); zone.appendChild(h);
    var g = el('div', { role: 'group', 'aria-labelledby': 'qz-q', 'class': 'qz-r' }), res = el('div', { 'aria-live': 'polite' });
    melange(q.a).forEach(function (a) {
      var b = bouton(a, function () {
        if (fini) return; fini = true; var ok = a === q.a[0]; if (ok) bons++; else rates.push(q);
        Array.prototype.forEach.call(g.children, function (x) { x.setAttribute('aria-disabled', 'true'); if (x.textContent === q.a[0]) { x.classList.add('ok'); x.insertAdjacentText('afterbegin', '✓ '); } else if (x === b) { x.classList.add('ko'); x.insertAdjacentText('afterbegin', '✗ '); } });
        var d = el('div', { 'class': 'tip qz-x' }); d.appendChild(el('b', {}, ok ? 'Bonne réponse. ' : 'Ce n’est pas ça. ')); d.appendChild(document.createTextNode((ok ? '' : 'La bonne réponse : ' + q.a[0].replace(/\.$/, '') + '. ') + q.x)); res.appendChild(d);
        p.value = i + 1; var s = bouton(i + 1 < liste.length ? 'Question suivante' : 'Voir mon résultat', function () { i++; if (i < liste.length) question(); else fin(); }, 'qz-b qz-p'); zone.appendChild(s); s.focus({ preventScroll: true });
      }, 'qz-a'); b.setAttribute('data-lire', ''); g.appendChild(b);
    });
    zone.appendChild(g); zone.appendChild(res); h.focus({ preventScroll: true });
    var y = zone.getBoundingClientRect().top; if (y < 0) window.scrollBy(0, y - 130);
  }
  function fin() {
    vide(); var h = el('h3', { tabindex: '-1' }, bons + ' bonne' + (bons > 1 ? 's' : '') + ' réponse' + (bons > 1 ? 's' : '') + ' sur ' + liste.length); zone.appendChild(h);
    var r = rates.slice();
    if (r.length) {
      zone.appendChild(el('p', {}, 'À revoir :')); var u = el('ul', { 'class': 'check' });
      r.forEach(function (q) { var l = el('li'); l.appendChild(el('b', {}, q.q)); l.appendChild(document.createTextNode(' ' + q.a[0].replace(/\.$/, '') + '. ' + q.x)); u.appendChild(l); }); zone.appendChild(u);
      var v = el('p', {}, 'Les pages à relire : '); D.themes.filter(function (t) { return r.some(function (q) { return q.t === t.id; }); }).forEach(function (t, k) { if (k) v.appendChild(document.createTextNode(' · ')); v.appendChild(el('a', { href: t.page }, t.nom)); }); zone.appendChild(v);
    } else zone.appendChild(el('p', {}, 'Tout est juste. Essayez un autre thème.'));
    if (r.length) zone.appendChild(bouton('Refaire mes erreurs', function () { lancer(melange(r)); }, 'qz-b qz-p'));
    zone.appendChild(bouton('Nouveau quiz', accueil)); h.focus({ preventScroll: true }); if (zone.getBoundingClientRect().top < 0) zone.scrollIntoView();
  }
  function ancre() { var a = location.hash.slice(1); if (D.themes.some(function (t) { return t.id === a; })) { theme = a; accueil(); zone.scrollIntoView(); } }
  accueil(); ancre(); window.addEventListener('hashchange', ancre);
})();
