// Keeps the last page on the phone, so the shopping list (#winkel) also opens without signal.
// Registered the first time someone opens that list. The network always goes first, so new prices show up as usual.
const C = 'foodie-1', WAIT = 3000;
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== C) await caches.delete(k);
  await self.clients.claim();
})()));
async function page(e, path) {
  const c = await caches.open(C), kept = await c.match(path);
  const net = fetch(e.request).then(async r => {
    if (r.ok && (r.headers.get('content-type') || '').includes('text/html')) await c.put(path, r.clone());
    return r;
  });
  e.waitUntil(net.catch(() => {}));
  if (!kept) return net;
  // weak signal: after 3 seconds, or on a server error, use the kept page
  return Promise.race([
    net.then(r => (r.status >= 500 ? kept : r), () => kept),
    new Promise(ok => setTimeout(ok, WAIT, kept)),
  ]);
}
async function keep(e, path) {
  const c = await caches.open(C), kept = await c.match(path);
  if (kept) return kept;
  const r = await fetch(e.request);
  if (r.ok) e.waitUntil(c.put(path, r.clone()));
  return r;
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (e.request.mode === 'navigate') e.respondWith(page(e, u.pathname));
  else if (/^\/(fonts|vendor)\//.test(u.pathname)) e.respondWith(keep(e, u.pathname)); // these never change under the same name
});
