const CACHE_NAME = 'rota-sol-v1';

const urlsToCache = [
  './',
  './index.html',
  './style.css',
  './app.js'
];

// instala
self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => {
        return cache.addAll(urlsToCache);
      })
  );
});

// ativa
self.addEventListener('activate', event => {
  console.log('Service Worker ativado');
});


// fetch
self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request)
      .then(response => {
        return response || fetch(event.request);
      })
  );
});