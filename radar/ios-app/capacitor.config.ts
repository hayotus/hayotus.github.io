import type { CapacitorConfig } from '@capacitor/cli';

// TLC Radar iOS qobig'i (AltStore / bepul Apple ID sideload).
//
// server.url: ilova har doim JONLI veb versiyani yuklaydi
// (https://hayotus.github.io/radar/). Veb yangilansa ilova ham
// darhol yangilanadi — qayta o'rnatish kerak emas.
// www/ dagi sahifa faqat oflayn zaxira (internet bo'lmasa ko'rinadi).
const config: CapacitorConfig = {
  appId: 'io.github.hayotus.tlcradar',
  appName: 'TLC Radar',
  webDir: 'www',
  server: {
    url: 'https://hayotus.github.io/radar/',
    cleartext: false,
    // Bu domenlarga o'tish ilova ichida ruxsat etiladi.
    // Ro'yxatda yo'q havolalar (masalan, navigatsiya uchun
    // Google Maps / Waze / Uber / Lyft ilovalari) tizim
    // brauzerida yoki tegishli ilovada ochiladi.
    allowNavigation: [
      'hayotus.github.io',
      '*.google.com',
      'maps.apple.com',
      '*.waze.com',
      '*.uber.com',
      '*.lyft.com',
    ],
  },
  ios: {
    // Xarita to'liq ekran bo'lsin, kontent safe-area ostiga kirmasin.
    contentInset: 'never',
    backgroundColor: '#121212',
  },
  plugins: {
    PushNotifications: {
      presentationOptions: ['badge', 'sound', 'alert'],
    },
  },
};

export default config;
