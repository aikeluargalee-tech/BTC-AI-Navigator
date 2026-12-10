/* Service worker for BTC Companion 2027+ (/desk/)
 * - Keeps app shell installable & offline-capable
 * - Leaves external live spot APIs & MP4 range streams untouched
 * - Uses Network-First (no-store) for live market JSON/MD feeds so data is never stale
 */
const CACHE_NAME = "btc-companion-desk-v23";
const SCOPE_PREFIX = new URL("./", self.location).pathname;

const SHELL_ASSETS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./style.css?v=23",
  "./lang.js?v=23",
  "./traps_i18n.js?v=23",
  "./app.js?v=23",
  "./data/spot_traps.json",
  "./assets/icon-192.png",
  "./assets/icon-512.png",
  "./assets/icon-maskable-512.png",
  "./assets/apple-touch-icon.png",
  "./assets/flags/en.png",
  "./assets/flags/zh.png",
  "./assets/flags/id.png",
  "./assets/flags/ko.png",
  "./assets/flags/ja.png",
  "./assets/flags/es.png",
  "./assets/flags/fr.png",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(SHELL_ASSETS))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

function isLiveFeedPath(pathname) {
  return (
    pathname.endsWith("/metrics.json") ||
    pathname.endsWith("/data.md") ||
    pathname.endsWith("/pack.md") ||
    pathname.endsWith("/pack.json") ||
    pathname.endsWith("/btc-ai-trading-navigator-v1.3.md")
  );
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET" || req.headers.has("range")) return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith(".mp4")) return;

  if (isLiveFeedPath(url.pathname)) {
    event.respondWith(
      fetch(req, { cache: "no-store" })
        .then((res) => {
          if (res && res.ok) {
            const clone = res.clone();
            caches.open(CACHE_NAME).then((c) => c.put(req, clone)).catch(() => {});
          }
          return res;
        })
        .catch(() => caches.match(req))
    );
    return;
  }

  if (req.mode === "navigate") {
    event.respondWith(
      fetch(req, { cache: "no-cache" })
        .then((res) => {
          if (res && res.ok) {
            const clone = res.clone();
            caches.open(CACHE_NAME).then((c) => c.put("./index.html", clone)).catch(() => {});
          }
          return res;
        })
        .catch(() => caches.match("./index.html"))
    );
    return;
  }

  event.respondWith(
    caches.match(req).then((cached) => {
      const netFetch = fetch(req, { cache: "no-cache" })
        .then((res) => {
          if (res && res.ok && res.type === "basic" && url.pathname.startsWith(SCOPE_PREFIX)) {
            const clone = res.clone();
            caches.open(CACHE_NAME).then((c) => c.put(req, clone)).catch(() => {});
          }
          return res;
        })
        .catch(() => cached);
      return cached || netFetch;
    })
  );
});
