const inhalt = document.getElementById('inhalt');
const toc = document.getElementById('toc');
const eintraege = [...toc.querySelectorAll('li')];
const suche = document.getElementById('suche');
const sucheLeeren = document.getElementById('suche-leeren');
const keineTreffer = document.getElementById('keine-treffer');
const thema = document.getElementById('thema');
const seitentitel = document.title;
const geladen = {};   // schon geladene Themen (Dateiname -> HTML)
let aufruf = 0;       // zählt mit, damit nur das zuletzt angeklickte Thema erscheint


// 1. Inhaltsverzeichnis: feste Nummern (bleiben beim Suchen gleich)
eintraege.forEach((li, i) => { li.querySelector('a').dataset.nr = i + 1; });


// 2. Suche: Titel und Tags durchsuchen, ganze Themen ein-/ausblenden
const klein = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

function filtere() {
  const woerter = klein(suche.value).split(/\s+/).filter(Boolean);
  let treffer = 0;
  eintraege.forEach(li => {
    const text = klein(li.textContent + ' ' + (li.dataset.tags || ''));
    const passt = woerter.every(w => text.includes(w));
    li.hidden = !passt;
    if (passt) treffer++;
  });
  keineTreffer.hidden = treffer > 0;
}

function leereSuche() {
  suche.value = '';
  filtere();
}

suche.addEventListener('input', filtere);
suche.addEventListener('keydown', e => { if (e.key === 'Escape') leereSuche(); });
sucheLeeren.addEventListener('click', () => { leereSuche(); suche.focus(); });


// 3. Thema laden und anzeigen
// $$…$$ -> zentrierte Formel, $…$ -> Formel im Text, \$ -> $
function formeln(html) {
  return html
    .replace(/(?<!\\)\$\$([\s\S]+?)(?<!\\)\$\$/g, '<span class="eq"><span class="tex">$1</span></span>')
    .replace(/(?<!\\)\$([^$\n]+?)(?<!\\)\$/g, '<span class="tex">$1</span>')
    .replace(/\\\$/g, '$');
}

async function holeThema(datei) {
  if (!geladen[datei]) {
    // no-cache: fragt jedes Mal kurz beim Server nach, ob es eine neue Fassung gibt
    const antwort = await fetch(`themen/${datei}.html`, { cache: 'no-cache' });
    if (!antwort.ok) throw new Error(`themen/${datei}.html nicht gefunden`);
    geladen[datei] = await antwort.text();
  }
  return geladen[datei];
}

async function zeigeThema(name, link) {
  const nr = ++aufruf;
  const titel = link.innerHTML;
  document.title = `${link.textContent} – ${seitentitel}`;
  thema.innerHTML = `<h2><span>${titel}</span>` +
    `<a href="#" class="schliessen" aria-label="Zum Inhaltsverzeichnis">✕</a></h2>`;

  let html;
  try {
    html = await holeThema(link.dataset.datei || name);
  } catch (fehler) {
    if (nr !== aufruf) return;
    const hinweis = location.protocol === 'file:'
      ? 'Zum Testen auf dem eigenen Rechner bitte mit „Live Server“ in VS Code öffnen (siehe ANLEITUNG.md).'
      : `Die Datei <code>themen/${link.dataset.datei}.html</code> wurde nicht gefunden – ` +
        'stimmt <code>data-datei</code> in der index.html mit dem Dateinamen überein?';
    thema.insertAdjacentHTML('beforeend', `<p class="fehler">Das Thema konnte nicht geladen werden. ${hinweis}</p>`);
    return;
  }
  if (nr !== aufruf) return;   // inzwischen woanders hin geklickt

  // Erst in einer <template> vorbereiten, damit Bilder gleich vom richtigen Ort laden
  // (im Thema steht images/…, von der Startseite aus ist das themen/images/…)
  const vorlage = document.createElement('template');
  vorlage.innerHTML = formeln(html);
  vorlage.content.querySelectorAll('img').forEach(img => {
    const src = img.getAttribute('src');
    if (src && !/^([a-z]+:|\/)/i.test(src)) img.setAttribute('src', `themen/${src}`);
    img.loading = 'lazy';
  });
  thema.append(vorlage.content);
  if (window.temml) thema.querySelectorAll('.tex').forEach(el => temml.render(el.textContent, el));

  baueSchritte();
}


// 4. Schritte in einen wischbaren Rahmen packen und Navigation darunter setzen
function baueSchritte() {
  const schritte = [...thema.querySelectorAll('.schritt')];
  if (!schritte.length) return;
  const rahmen = document.createElement('div');
  rahmen.className = 'schritte';
  schritte[0].before(rahmen);
  rahmen.append(...schritte);

  rahmen.insertAdjacentHTML('afterend', `
    <div class="navigation">
      <button type="button" class="pfeil zurueck" aria-label="Zurück">‹</button>
      <span class="punkte">${schritte.map((_, i) =>
        `<button type="button" class="punkt" aria-label="Schritt ${i + 1}"></button>`).join('')}</span>
      <button type="button" class="pfeil weiter" aria-label="Weiter">›</button>
    </div>`);

  const zurueck = thema.querySelector('.navigation .zurueck');
  const weiter = thema.querySelector('.navigation .weiter');
  const punkte = [...thema.querySelectorAll('.navigation .punkt')];
  let aktuell = 0;

  function markiere() {
    aktuell = Math.round(rahmen.scrollLeft / rahmen.clientWidth) || 0;
    punkte.forEach((p, j) => {
      p.classList.toggle('aktiv', j === aktuell);
      p.toggleAttribute('aria-current', j === aktuell);
    });
    zurueck.disabled = aktuell === 0;
    weiter.disabled = aktuell === schritte.length - 1;
  }

  const zeige = i => {
    rahmen.scrollTo({ left: i * rahmen.clientWidth, behavior: 'smooth' });
    markiere();
  };

  rahmen.addEventListener('scroll', markiere);
  zurueck.onclick = () => zeige(aktuell - 1);
  weiter.onclick = () => zeige(aktuell + 1);
  punkte.forEach((p, i) => { p.onclick = () => zeige(i); });
  markiere();
}


// 5. Ansicht je nach Adresse umschalten: …/#thema-name oder Inhaltsverzeichnis
function zeigeAnsicht() {
  const name = decodeURIComponent(location.hash.slice(1));
  const link = name && toc.querySelector(`a[href="#${CSS.escape(name)}"]`);

  inhalt.hidden = !!link;
  thema.hidden = !link;
  if (link) {
    zeigeThema(name, link);
  } else {
    aufruf++;
    thema.innerHTML = '';
    leereSuche();   // zurück im Inhaltsverzeichnis: Suche leer, alle Themen sichtbar
    document.title = seitentitel;
  }
  window.scrollTo(0, 0);
}

window.addEventListener('hashchange', zeigeAnsicht);
zeigeAnsicht();

// ✕-Link: zurück zum Inhaltsverzeichnis ohne "#" in der Adresse
document.addEventListener('click', e => {
  if (!e.target.closest('.schliessen')) return;
  e.preventDefault();
  history.pushState(null, '', location.pathname + location.search);
  zeigeAnsicht();
});
window.addEventListener('popstate', zeigeAnsicht);


// 6. Datum der letzten Änderung im Footer (Format: DD/MM/YYYY, hh:mm)
const d = new Date(document.lastModified);
const aktualisiert = document.getElementById('aktualisiert');
aktualisiert.dateTime = d.toISOString();
aktualisiert.textContent = d.toLocaleString('en-GB', { dateStyle: 'short', timeStyle: 'short' });
