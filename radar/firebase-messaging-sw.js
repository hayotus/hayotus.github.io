// TLC Radar — Firebase Cloud Messaging service worker (v4.97)
// Ilova yopiq turganda push alertlarni ko'rsatadi.
// Asosiy sw.js dan alohida scope ('push-scope/') da ro'yxatdan o'tadi —
// shuning uchun ilova keshi (sw.js, scope /radar/) bilan urishmaydi.
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');

firebase.initializeApp({ apiKey: 'AIzaSyDbi1VC2y6amuvNTommIwaGb2oBEjv8WAU', authDomain: 'hayotus.github.io', projectId: 'tlc-radar', storageBucket: 'tlc-radar.firebasestorage.app', messagingSenderId: '815754201108', appId: '1:815754201108:web:b9ed2244cd03dfd14eff01' });

const messaging = firebase.messaging();
messaging.onBackgroundMessage(payload => {
  const n = (payload && payload.notification) || {};
  const title = n.title || 'TLC Radar';
  self.registration.showNotification(title, {
    body: n.body || '',
    icon: 'icon-192.png',
    badge: 'icon-192.png',
    data: { url: 'https://hayotus.github.io/radar/' }
  });
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || 'https://hayotus.github.io/radar/';
  e.waitUntil(clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    for (const c of list) {
      if (c.url.indexOf('hayotus.github.io/radar') !== -1 && 'focus' in c) return c.focus();
    }
    return clients.openWindow(url);
  }));
});
