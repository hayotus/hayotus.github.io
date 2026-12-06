# Backtest 2025 — natijalar jurnali (Test radar chat)

Usul: 2025 ni 2024 dan hisoblash, xuddi 2026/2027 hisoblagan usulda
(bayram → bayram, aks holda oy ichida shu hafta kuni + shu hafta).
Haqiqiy 2025 bilan solishtiriladi. Har bir test sanasi bilan yozib boriladi.

## Test 1 — 2026-12-06 13:13 (baza usul, A)

Skript: `test-backtest-2025.py`. Koeffitsiyent 2024/2023 = 1.03003
(2026 uchun jonli ishlatilgan: 1.01720).

10 round MAPE **13.1%** (eng yomon 33.8% — Thanksgiving LGA; eng yaxshi 1.6% — Dec 24).
Jami: bashorat 247,788,030 vs haqiqiy 245,334,807 → **+1.00%**.
1000 tasodifiy katak: MAPE **24.3%**, median **14.9%**, 90% katak < 50% xato.
Batafsil 10 round jadvali: `backtest-2025-result.md` da.

## Test 2 — 2026-12-06 (A–D solishtirish)

Skript: `/tmp/backtest2.py` (1000 katak, bir xil tanlama, seed 42).
Soatlik faktorlar 2023→2024: min 0.9946 (soat 2), max 1.0826 (soat 7);
tungi (0–5) o'rtacha 1.0186, kunduzgi (6–23) 1.0346.
Bayram faktor 2023→2024: 1.0275 (global 1.0300).

| Usul | 1000 katak MAPE | Median | Bias (tanlama) | 90% < |
|---|---|---|---|---|
| A hozirgi (1 yil × global) | 24.3% | 14.9% | +1.8% | 50.0% |
| B 2 yil o'rtachasi × global | **22.7%** | **13.4%** | +3.7% | 44.4% |
| C 1 yil × soatlik faktor | 24.2% | 14.9% | +2.0% | 50.0% |
| D 2 yil × soatlik | 22.8% | 13.5% | +3.5% | 44.6% |

Xato qayerda katta (usul A): tungi soatlar (0–5) 36.7%, kunduzgi 20.6%;
katta kataklar (≥100) MAPE 13.6%, kichik (<100) 32.2%.

## Test 3 — 2026-12-06 13:2x (qo'shimcha usullar E–L)

Skript: `test-backtest-variants2.py` (xuddi shu 1000 katak, seed 42).
Yil jamlar (fayldan): 2022=213,772,498; 2023=234,129,831; 2024=241,158,116; 2025=245,334,807.
F=2024/2023=1.03002; 2022→2025 faktor=1.16197.

| Usul | 1000 katak MAPE | Median | Bias (tanlama) | 90% < | Jami farq | 10 round MAPE |
|---|---|---|---|---|---|---|
| A hozirgi | 24.3% | 14.9% | +1.8% | 50.0% | +1.01% | 13.1% (max 33.8%) |
| B 2 yil o'rt. | 22.7% | 13.4% | +3.7% | 44.4% | **-0.29%** | **11.0% (max 18.8%)** |
| C soatlik | 24.2% | 14.9% | +2.0% | 50.0% | +1.05% | — |
| D 2y+soatlik | 22.8% | 13.5% | +3.5% | 44.6% | -0.27% | — |
| E 3 yil darajalangan | 22.6% | 13.0% | +4.2% | 47.9% | +1.24% | 14.6% (max 27.8%) |
| F A+bayram faktor | 24.3% | 14.9% | +1.8% | 50.0% | +1.00% | — |
| G gibrid (<100=B) | 22.9% | 13.3% | +4.4% | 46.2% | — | 13.1% (max 33.8%) |
| H A bias-tuz. * | 24.1% | 14.8% | +0.3% | 50.0% | — | — |
| I B bias-tuz. * | 22.6% | 14.0% | +0.4% | 42.9% | — | 8.9% (max 14.4%) |
| J D bias-tuz. * | 22.7% | 14.0% | +0.5% | 42.9% | — | — |
| K 2 yil darajalangan | 22.9% | 13.6% | +5.1% | 46.2% | +1.18% | 12.0% (max 20.5%) |
| L K+soatlik | 22.9% | 13.5% | +5.2% | 45.2% | +1.20% | 11.4% (max 25.3%) |

\* H/I/J bias-tuzatish IN-SAMPLE (shu backtestning o'z biasidan olingan) —
10 round 8.9% optimistik ko'rinadi, ishonib bo'lmaydi. Jonli qo'llashdan oldin
biasni OLDINGI yil backtestidan (2024 ni 2023 dan bashorat qilish) olish kerak.

## Yakuniy xulosa

**Eng yaxshi usul — B: 2 yil o'rtachasi × global faktor.**
- 1000 katak MAPE 24.3% → 22.7% (−1.6 ball), median 14.9% → 13.4%
- 10 round MAPE 13.1% → 11.0%, eng yomon round 33.8% → 18.8% (Thanksgiving ancha yaxshilandi)
- Jami farq +1.01% → −0.29% (eng aniq jami)
- Sodda va barqaror; soatlik faktor (C/D) qo'shimcha foyda bermadi.

Bias haqida muhim izoh: B ning tanlama biasi +3.7% ko'rinsa-da, JAMI farq −0.29% —
tanlama biasi kichik kataklarning foiz xatolari bilan buzilgan (kichik kataklarda
foiz xato katta chiqadi, lekin safarlar soniga ta'siri kam). Jami bo'yicha B
eng kam biasli usul. Shuning uchun B tanlandi, I emas.

Rad etilganlar: E (median eng yaxshi, lekin 10 round va jami yomonroq — 2022 eski
shovqin qo'shadi); F (bayram faktor — tasodifiy tanlamada o'lchanarli ta'sir yo'q,
bayram kunlari yilning ~4% i); G (B dan yaxshiroq emas); K/L (darajaga keltirish
biasni oshiradi, foyda yo'q); C (soatlik faktor yolg'iz o'zi hech narsa bermadi).

## Taklif: 2026/2027 ni B usulda qayta hisoblash (HALI QILINMADI — ruxsat kutilmoqda)

Jonli holat (build-daily-years.py): 2026 = 2025 × 1.0172; 2027 = 2025 × 1.0172²
(faktor = reports-2025 trips / reports-2024 trips = 243,579,286 / 239,460,997 = 1.017198).
Faqat 2025 yil manba sifatida ishlatilgan.

B usulda: 2026 = (2025 + 2024 mapped) / 2 × 1.0172;
2027 = (2025 + 2024 mapped) / 2 × 1.0172².
(mapped = bayram → bayram, aks holda shu hafta kuni + shu hafta — hozirgi src_date.)

Kutilgan yaxshilanish (backtestdan): 1000 katak MAPE −1.6 ball, 10 round −2.1 ball,
eng yomon round −15 ball, jami farq +1.0% → −0.3% atrofida.

O'zgaradigan fayllar (~52 ta):
- daily-2026-MM.json (12), daily-2027-MM.json (12)
- daily-all-MM.json (12 — 2021–2027 o'rtachasi, 2026/2027 o'zgargani uchun)
- reports-2026.json, reports-2027.json (build-reports-2026-2027.py)
- trips-{m45,m90,mi50,mi100}-2026/2027.json (8), airport-{jfk,lga,ewr}-2026/2027.json (6)
- longtrips-2026.json, longtrips-2027.json
- trips-years.json (yil jamlar — agar 2026/2027 jamlar u yerda bo'lsa)
- GitHub ga yuklash (partiyalab, ~25 MB chegara) + yangi versiya (v4.63) + QA a–e.
- H6 "Umumiy" reports-*.json dan o'qiydi — avtomatik yangilanadi.

**Jonli saytga tegilmaydi — avval userga taklif ko'rsatilib, ruxsat so'raladi.**

## Test 4 — 2026-12-06 13:20 (20 round)

User: "test round 20". 10 roundga yana 10 ta qo'shildi (Times Sq, Williamsburg,
Black Friday JFK, Yangi yil arafasi Times Sq, Flushing, Penn Station, SoHo,
Riverdale, East Village tun, Bay Ridge). Skriptlar yangilandi:
`test-backtest-2025.py`, `test-backtest-variants2.py` (roundlar endi 20 ta).
Batafsil 20 round jadvali: `backtest-2025-result.md` da.

20 round (A): MAPE **12.3%** (10 roundda 13.1% edi), eng katta 33.8% (Thanksgiving),
eng kichik 0.0% (Times Sq 31-dekabr 21:00 — haqiqiy 2 safar).
Jami va 1000 katak o'zgarmadi (o'sha usul, o'sha tanlama): jami +1.00%, 1000 katak 24.3%.

20 round — usullar (test-backtest-variants2.py):

| Usul | 20 round MAPE | Eng katta |
|---|---|---|
| A hozirgi | 12.3% | 33.8% |
| B 2 yil o'rtachasi | **11.0%** | **21.1%** |
| G gibrid | 11.9% | 33.8% |
| I B bias-tuz. * | 10.0% | 23.9% |
| K 2 yil darajalangan | 11.5% | 22.9% |
| L K+soatlik | 11.4% | 25.3% |
| E 3 yil darajalangan | 58.9% | 900.0% — RAD ETILDI |

E rad etilish sababi (tekshirildi): 14-round Times Sq 31-dekabr 21:00 — haqiqiy 2,
2024: 2, 2023: 2, **2022: 47**. 2022 Yangi yil arafasi hali ochiq bo'lgan; E 20 deb
bashorat qildi (900% xato, mutlaq farq +18 safar). A va B — 2 deb, aniq.
Xulosa: 3 yil eski bayram tartibini tortib keladi; 2 yil xavfsizroq.

**User qarori (2026-12-06 13:21): "Yo'q, hozircha A da qolsin" — 2026/2027 B usulda
qayta hisoblanmaydi. B taklifi yopildi; user o'zi so'ramasa qayta ko'tarilmaydi.**

## Test 5 — 2026-12-06 13:32 (random roundlar)

User: "Sana soat zona har safar random tarzda olinsin". `test-backtest-2025.py`
yangilandi: 20 round endi har yugurishda tasodifiy (sana/soat/zona, haqiqiy 0
bo'lgan kataklar o'tkazib yuboriladi, alohida rng — 1000 katakdagi seed 42 o'zgarmadi).
`test-backtest-variants2.py` dagi qat'iy 20 round o'zgarishsiz qoldi (usullar
solishtiruvi uchun barqaror benchmark).

Birinchi random yugurish (2026-12-06 13:32, A usul):
20 random round MAPE **29.4%** (qat'iy roundlarda 12.3% edi — randomda kichik
kataklar ko'p), eng katta 169.6% (Sunset Park West 2025-10-14 08:00: manba kun
2024-10-08 da 534 safarlik bir kunlik sakrash, qo'shni kunlar 142–186 — tekshirildi),
eng kichik 0.0% (2 round). 9 round ortiqcha, 9 round kam, 2 round aniq.
Jami +1.00% va 1000 katak 24.3% — o'zgarmadi. Batafsil: `backtest-2025-result.md`
(endi har yugurishda yangilanadi — oxirgi random yugurish saqlanadi).

## GitHub: radar/test/ papkasi

User (2026-12-06 13:20): natijalar GitHub da `radar/` ichida `test/` papkasi ochilib,
shu yerda saqlansin. Yuklanadigan fayllar: `backtest-2025-results.md`,
`backtest-2025-result.md`, `test-backtest-2025.py`, `test-backtest-variants.py`,
`test-backtest-variants2.py`. Yuklash — brauzer orqali (GitHub connector yozolmaydi).
