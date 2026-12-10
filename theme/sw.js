/* Service worker: cache the multi-page guide for offline reading.
   Precaches the hub and assets; background-fetches the rest of the HTML. */
const MANIFEST_URL = './site-manifest.json';

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const manifest = await (await fetch(MANIFEST_URL, {cache: 'no-store'})).json();
    const cacheName = 'guide-' + manifest.version;
    const cache = await caches.open(cacheName);
    const core = [
      './',
      './index.html',
      './site-manifest.json',
      './assets/style.css',
      './assets/fonts.css',
      './assets/fonts/stix-400.woff2',
      './assets/fonts/stix-400i.woff2',
      './assets/fonts/stix-600.woff2',
      './assets/fonts/stix-600i.woff2',
      './assets/fonts/stix-700.woff2',
      './assets/fonts/plex-500.woff2',
      './assets/fonts/plex-600.woff2',
    ];
    await cache.addAll(core);
    self.skipWaiting();
    // Idle-prefetch remaining pages (do not block install).
    prefetchRest(cache, manifest.pages);
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const manifest = await (await fetch(MANIFEST_URL, {cache: 'no-store'})).json();
    const keep = 'guide-' + manifest.version;
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k.startsWith('guide-') && k !== keep).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  event.respondWith((async () => {
    const cached = await caches.match(req, {ignoreSearch: true});
    if (cached) return cached;
    try {
      const res = await fetch(req);
      if (res.ok && (url.pathname.endsWith('.html') || url.pathname.endsWith('/'))) {
        const manifest = await (await caches.match(MANIFEST_URL) || fetch(MANIFEST_URL)).json().catch(() => null);
        const cacheName = manifest ? 'guide-' + manifest.version : null;
        if (cacheName) {
          const cache = await caches.open(cacheName);
          cache.put(req, res.clone());
        }
      }
      return res;
    } catch (err) {
      if (cached) return cached;
      throw err;
    }
  })());
});

async function prefetchRest(cache, pages) {
  const pending = pages.filter((p) => p !== 'index.html').map((p) => './' + p);
  for (const url of pending) {
    try {
      if (await cache.match(url)) continue;
      await cache.add(url);
    } catch (_) { /* offline or transient; navigation fetch will retry */ }
    await new Promise((r) => setTimeout(r, 50));
  }
}
