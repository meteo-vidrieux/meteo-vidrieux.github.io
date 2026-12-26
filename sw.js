// Météo Vidrieux : toujours la version en ligne d'abord ; sans réseau, la dernière page et les dernières mesures reçues.
const C = 'vidrieux-1', PAGE = ['./', 'manifest.webmanifest', 'icone.png', 'icones/192.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(PAGE)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n != C).map(n => caches.delete(n)))).then(() => self.clients.claim())));
const reseau = async (req, cle, opt) => {
  const c = await caches.open(C);
  try {
    // réseau trop lent : au bout de 8 secondes, on sert la dernière version gardée s'il y en a une
    const vieux = await c.match(cle), r = await Promise.race([fetch(req, opt), ...(vieux ? [new Promise((_, non) => setTimeout(non, 8000))] : [])]);
    if (r.ok) await c.put(cle, r.clone()).catch(() => {});
    return r;
  } catch (err) {
    const r = await c.match(cle);
    if (r) return r;
    throw err;
  }
};
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method != 'GET') return;
  if (r.mode == 'navigate' && u.origin == location.origin) return e.respondWith(reseau(r.url, './', { cache: 'no-cache' }));
  if (u.origin == location.origin) return e.respondWith(reseau(r, u.pathname));
  // mesures et prévisions : même clé quel que soit le numéro anti-cache
  if (u.host == 'raw.githubusercontent.com' || /^(air-quality-)?api\.open-meteo\.com$/.test(u.host)) return e.respondWith(reseau(r, u.origin + u.pathname));
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(u.host)) return e.respondWith(caches.open(C).then(async c => (await c.match(r)) || reseau(r, r)));
});
