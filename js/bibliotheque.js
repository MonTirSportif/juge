/* MonTirSportif – bibliothèque du juge-arbitre : recherche multicritère dans la liste de bibliotheque.html.
   Les documents sont écrits dans la page (outils/bibliotheque.py) : sans JavaScript, toute la liste reste visible.
   Entre critères : ET ; entre plusieurs choix d'un même critère : OU. Les choix sont gardés dans l'adresse de la page. */
(function () {
  'use strict';
  var F = document.getElementById('bi-form'); if (!F) return;
  function $(i) { return document.getElementById(i); }
  function A(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function norme(s) { return s.toLowerCase().replace(/œ/g, 'oe').replace(/×/g, 'x').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  var VIDES = { de: 1, du: 1, des: 1, le: 1, la: 1, les: 1, l: 1, d: 1, a: 1, au: 1, aux: 1, et: 1, en: 1, pour: 1, un: 1, une: 1 };
  var docs = A('.bi-doc').map(function (el, i) {
    function l(k) { return (el.getAttribute('data-' + k) || '').split('|').filter(Boolean); }
    return { el: el, ul: el.parentNode, i: i, d: el.getAttribute('data-d'), q: ' ' + el.getAttribute('data-q'), t: norme(el.querySelector('b').textContent),
      type: l('type'), disc: l('disc'), dist: l('dist'), suj: l('suj'), an: l('an'), org: l('org'), lg: l('lg') };
  });
  var groupes = A('.bi-gr'), plat = $('bi-plat'), CL = ['type', 'disc', 'dist', 'suj', 'an', 'org', 'lg'], NOMS = { disc: 'bi-disc', suj: 'bi-suj', an: 'bi-an', org: 'bi-org', lg: 'bi-lg' };
  function etat() {
    var e = { q: $('bi-q').value, tri: $('bi-tri').value, type: [], dist: [] };
    A('input[data-f]', F).forEach(function (c) { if (c.checked) e[c.getAttribute('data-f')].push(c.value); });
    Object.keys(NOMS).forEach(function (k) { e[k] = $(NOMS[k]).value ? [$(NOMS[k]).value] : []; });
    return e;
  }
  function mots(q) { return norme(q).replace(/(\d+) ?(m|metres?)\b/g, '$1 m').split(' ').filter(function (m) { return m && !VIDES[m]; }); }
  /* « m » seul ne sert à rien : « 10 m » cherche la distance 10 */
  function texte(d, M) { return M.every(function (m) { return m === 'm' || d.q.indexOf(' ' + (m.length > 4 ? m.replace(/s$/, '') : m)) >= 0; }); }
  function ok(d, e, M, sauf) {
    if (!texte(d, M)) return false;
    return CL.every(function (k) { return k === sauf || !e[k].length || e[k].some(function (v) { return d[k].indexOf(v) >= 0; }) || (k === 'disc' && d.disc.indexOf('Toutes') >= 0); });
  }
  function nb(e, M, k, v) { var f = {}; CL.forEach(function (x) { f[x] = e[x]; }); f[k] = [v]; return docs.filter(function (d) { return ok(d, f, M); }).length; }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function maj(sansAdresse) {
    var e = etat(), M = mots(e.q), n = 0, vus = [];
    docs.forEach(function (d) { var o = ok(d, e, M); d.el.hidden = !o; if (o) { n++; vus.push(d); } });
    /* rangement : par discipline (groupes) ou liste unique */
    if (e.tri === 'groupe') { docs.forEach(function (d) { d.ul.appendChild(d.el); }); }
    else {
      docs.slice().sort(function (a, b) { return e.tri === 'date' ? (a.d < b.d ? 1 : a.d > b.d ? -1 : a.i - b.i) : a.t.localeCompare(b.t, 'fr', { numeric: true }); }).forEach(function (d) { plat.appendChild(d.el); });
    }
    plat.hidden = e.tri === 'groupe';
    groupes.forEach(function (g) { g.hidden = e.tri !== 'groupe' || !g.querySelector('.bi-doc:not([hidden])'); });
    /* nombre de documents derrière chaque choix */
    A('input[data-f]', F).forEach(function (c) { var x = nb(e, M, c.getAttribute('data-f'), c.value); c.parentNode.querySelector('small').textContent = x; c.parentNode.classList.toggle('vide', !x && !c.checked); });
    Object.keys(NOMS).forEach(function (k) { A('option', $(NOMS[k])).forEach(function (o) { if (!o.value) return; var x = nb(e, M, k, o.value); o.textContent = o.value + ' (' + x + ')'; o.disabled = !x && !o.selected; }); });
    /* critères en cours */
    var act = [];
    if (e.q.trim()) act.push(['q', '', '« ' + e.q.trim() + ' »']);
    CL.forEach(function (k) { e[k].forEach(function (v) { act.push([k, v, v]); }); });
    $('bi-act').innerHTML = act.map(function (a) { return '<button type="button" class="bi-x" data-k="' + a[0] + '" data-v="' + esc(a[1]) + '" aria-label="Retirer le critère ' + esc(a[2]) + '">' + esc(a[2]) + ' <span aria-hidden="true">×</span></button>'; }).join('') + (act.length ? '<button type="button" class="bi-raz" id="bi-raz">Tout effacer</button>' : '');
    $('bi-nb').textContent = n === docs.length ? n + ' documents' : n + (n > 1 ? ' documents trouvés sur ' : ' document trouvé sur ') + docs.length;
    $('bi-rien').hidden = n > 0;
    var p = act.length - (e.q.trim() ? 1 : 0); $('bi-nf').textContent = p ? ' (' + p + ')' : '';
    if (!sansAdresse) {
      var u = [];
      if (e.q.trim()) u.push('q=' + encodeURIComponent(e.q.trim()));
      CL.forEach(function (k) { e[k].forEach(function (v) { u.push(k + '=' + encodeURIComponent(v)); }); });
      if (e.tri !== 'groupe') u.push('tri=' + e.tri);
      try { history.replaceState(null, '', location.pathname + (u.length ? '?' + u.join('&') : '') + location.hash); } catch (x) {}
    }
  }
  function regler(o) {
    $('bi-q').value = o.q || ''; if (o.tri && $('bi-tri').querySelector('option[value="' + o.tri + '"]')) $('bi-tri').value = o.tri;
    A('input[data-f]', F).forEach(function (c) { c.checked = (o[c.getAttribute('data-f')] || []).indexOf(c.value) >= 0; });
    Object.keys(NOMS).forEach(function (k) { var v = (o[k] || [])[0] || '', s = $(NOMS[k]); s.value = A('option', s).some(function (x) { return x.value === v; }) ? v : ''; });
  }
  function lire(ch) { var o = {}; try { new URLSearchParams(ch).forEach(function (v, k) { if (k === 'q' || k === 'tri') o[k] = v; else if (CL.indexOf(k) >= 0) (o[k] = o[k] || []).push(v); }); } catch (x) {} return o; }
  /* sommaire : une rubrique masquée par la recherche ou le rangement réapparaît quand on la choisit */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('a[href^="#doc-"]'); if (!a) return;
    var g = $(a.getAttribute('href').slice(1)); if (g && g.hidden) { regler({}); $('bi-tri').value = 'groupe'; maj(); }
  }, true);
  F.addEventListener('submit', function (ev) { ev.preventDefault(); $('bi-q').blur(); });
  F.addEventListener('input', function () { maj(); }); F.addEventListener('change', function () { maj(); });
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('.bi-x,#bi-raz,#bi-raz2,[data-r]'); if (!b) return;
    if (b.hasAttribute('data-r')) regler(lire(b.getAttribute('data-r')));
    else if (!b.classList.contains('bi-x')) regler({});
    else {
      var k = b.getAttribute('data-k'), v = b.getAttribute('data-v');
      if (k === 'q') $('bi-q').value = ''; else if (NOMS[k]) $(NOMS[k]).value = '';
      else A('input[data-f="' + k + '"]', F).forEach(function (c) { if (c.value === v) c.checked = false; });
    }
    maj(); if (b.hasAttribute('data-r')) $('bi-res').scrollIntoView({ block: 'start' }); $(b.hasAttribute('data-r') ? 'bi-nb' : 'bi-q').focus({ preventScroll: true });
  });
  if (window.matchMedia && matchMedia('(min-width:760px)').matches) $('bi-plus').open = true;
  F.hidden = false; $('bi-rap').hidden = false;
  regler(lire(location.search)); maj(true);
})();
