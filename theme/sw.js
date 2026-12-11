/* Service worker: keep the multi-page guide readable offline without serving stale pages.
   Pages, CSS, JS and the manifest are network-first (revalidated with the server, so a new deploy
   shows at once); the cache answers only offline or when the network is very slow. Fonts never
   change, so they are cache-first. One stable cache: a deploy refreshes pages as they are visited
   instead of downloading the whole book again. */
const CACHE = 'guide-pages';
const MANIFEST_URL = './site-manifest.json';
const NETWORK_TIMEOUT_MS = 4000;
const CORE = [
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

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await Promise.all(CORE.map((u) => cache.add(new Request(u, {cache: 'no-cache'})).catch(() => {})));
    self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    // Drop the old per-version caches ("guide-<hash>") left by the cache-first worker.
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k.startsWith('guide-') && k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
    // Fill in pages not cached yet, for offline reading (does not block activation).
    try {
      const manifest = await (await fetch(MANIFEST_URL, {cache: 'no-cache'})).json();
      prefetchMissing(await caches.open(CACHE), manifest.pages || []);
    } catch (_) { /* offline */ }
  })());
});

function isFont(url) {
  return url.pathname.endsWith('.woff2');
}

async function networkFirst(req) {
  const cache = await caches.open(CACHE);
  const net = fetch(req, {cache: 'no-cache'}).then((res) => {
    if (res.ok) cache.put(req, res.clone());
    return res;
  });
  net.catch(() => {}); // a late failure after the cache answered is not an error
  const timeout = new Promise((resolve) => setTimeout(resolve, NETWORK_TIMEOUT_MS, null));
  try {
    const res = await Promise.race([net, timeout]);
    if (res) return res;
    // Slow network: use the cached copy if there is one, else keep waiting.
    return (await cache.match(req, {ignoreSearch: true})) || await net;
  } catch (err) {
    const cached = await cache.match(req, {ignoreSearch: true});
    if (cached) return cached;
    throw err;
  }
}

async function cacheFirst(req) {
  const cache = await caches.open(CACHE);
  const cached = await cache.match(req);
  if (cached) return cached;
  const res = await fetch(req);
  if (res.ok) cache.put(req, res.clone());
  return res;
}

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  event.respondWith(isFont(url) ? cacheFirst(req) : networkFirst(req));
});

async function prefetchMissing(cache, pages) {
  for (const p of pages) {
    const url = './' + p;
    try {
      if (await cache.match(url)) continue;
      await cache.add(url);
    } catch (_) { /* offline or transient; a visit will fetch it */ }
    await new Promise((r) => setTimeout(r, 50));
  }
}
