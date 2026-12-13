# TLC Radar — iPhone app (AltStore, bepul)

Bu — TLC Radar ning iOS ilova qobig'i (Capacitor). App Store siz,
**bepul Apple ID** bilan AltStore orqali o'rnatiladi.

## Qanday ishlaydi

Ilova ochilganda **jonli veb versiyani** yuklaydi:
`https://hayotus.github.io/radar/`

- Veb versiya yangilansa, ilova ham darhol yangilanadi —
  qayta o'rnatish kerak emas.
- Internet bo'lmasa, "Internet yo'q" sahifasi chiqadi
  (www/index.html — oflayn zaxira).
- Navigatsiya havolalari (Google Maps, Waze, Uber, Lyft)
  tegishli ilovada ochiladi.

**Nega jonli yuklash, ichiga joylash emas?** Ichiga joylansa har
veb yangilanishida IPA qayta qurilib, telefonga qayta o'rnatish
kerak bo'lardi. Jonli yuklashda bunday muammo yo'q. App Store
uchun bu usul o'tmasdi (Apple 4.2 qoidasi), lekin AltStore
sideload uchun cheklov yo'q.

## IPA ni qurish (GitHub Actions)

1. Bu papka repo da `radar/ios-app/` da turadi,
   `.github-workflow-build-ios.yml` esa repo ildizida
   `.github/workflows/build-ios.yml` bo'lishi kerak.
2. GitHub → **Actions** → **Build iOS IPA (unsigned)** →
   **Run workflow**.
3. Tayyor bo'lgach, run sahifasidan **TLC-Radar-ipa**
   artifact ini yuklab oling — ichida `TLC-Radar.ipa` bor.
   IPA imzosiz; AltStore o'rnatishda sizning Apple ID ingiz
   bilan imzolaydi.

## Telefonga o'rnatish (AltStore)

Birinchi marta kompyuter kerak (Windows yoki Mac):

1. Kompyuterga **AltServer** o'rnating (altstore.io) va
   iTunes/iCloud (Windows da) borligini tekshiring.
2. iPhone ni USB bilan ulang (yoki bir Wi-Fi da bo'ling),
   AltServer menyusidan **Install AltStore** → telefoningizni
   tanlang, Apple ID va parolingizni kiriting.
3. Telefonda: **Settings → General → VPN & Device Management**
   → Apple ID ingizni tanlab **Trust** bosing.
4. `TLC-Radar.ipa` ni telefonga o'tkazing (AirDrop, Files,
   Telegram o'zingizga va h.k.), **AltStore** ilovasida
   **My Apps → +** orqali IPA ni tanlang.
5. Radar ikonkasi Home Screen da chiqadi.

## 7 kunlik yangilash (muhim)

Bepul Apple ID bilan imzolangan ilova **7 kundan keyin
ochilmay qoladi**. Yangilash:

- Telefon va kompyuter **bir Wi-Fi** da bo'lganda AltStore
  ilovasini oching — u o'zi yangilaydi (AltServer kompyuterda
  ishlab turishi kerak).
- Yoki **SideStore** muqobili: kompyutersiz, telefonning
  o'zidan yangilaydi (birinchi sozlash murakkabroq).

## Cheklovlar

- Bir vaqtda eng ko'pi **3 ta** bepul sideload ilova
  (AltStore ning o'zi ham shunga kiradi).
- **Push ishlamasligi mumkin:** bepul shaxsiy hisobda APNs
  ruxsati yo'q, shuning uchun Personal alerts push i bu
  ilovada kelmasligi mumkin. Push kerak bo'lsa — Home Screen
  ga qo'shilgan veb versiya (PWA) ishlaydi.
- **Fon GPS cheklangan:** ilova yopiq turganda joylashuv
  yangilanishi kafolatlanmaydi.
- Har 7 kunda yangilash unutilsa, ilova ochilmaydi —
  qayta o'rnatish kerak bo'ladi (ma'lumot saqlanadi).

## Papka tarkibi

| Fayl | Nima |
|---|---|
| `capacitor.config.ts` | appId, jonli URL, ruxsat etilgan domenlar |
| `www/index.html` | Oflayn zaxira sahifa |
| `assets/icon.png` | 1024×1024 ikonka |
| `assets/splash.png` | 2732×2732 splash |
| `ios/` | Xcode loyihasi (Capacitor generatsiya qilgan) |
| `scripts/patch-ios.py` | Build oldidan Info.plist + ikonka + splash |
| `.github-workflow-build-ios.yml` | IPA build workflow (repo ildiziga ko'chiriladi) |
