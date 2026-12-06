# Backtest 2025 — natija (Test radar chat, 2026-12-06 13:34)

Usul: 2025 ni 2024 dan hisoblash, xuddi 2026/2027 hisoblagan usulda
(bayram → bayram, aks holda oy ichida shu hafta kuni + shu hafta,
koeffitsiyent = 2024/2023 = 1.03003).
Skript: `test-backtest-2025.py` (2026 uchun ishlatilgan koeffitsiyent 1.01720).
**20 round — HAR SAFAR RANDOM** (user 2026-12-06 13:32: "Sana soat zona har safar
random tarzda olinsin"). Har yugurishda sana/soat/zona tasodifiy tanlanadi;
haqiqiy qiymati 0 bo'lgan kataklar o'tkazib yuboriladi. Bu fayl — oxirgi yugurish.
Oldingi qat'iy 20 round natijasi jurnalda: `backtest-2025-results.md` (Test 4).

## 20 ta random round (A — hozirgi usul)

| # | Sana | Soat | Zona | Bashorat | Haqiqiy | Farq | Xato |
|---|---|---|---|---|---|---|---|
| 1 | 2025-01-22 | 14:00 | Columbia Street | 12 | 9 | +3 | 33.3% |
| 2 | 2025-02-18 | 23:00 | Kew Gardens | 37 | 33 | +4 | 12.1% |
| 3 | 2025-02-26 | 09:00 | Belmont | 110 | 110 | +0 | 0.0% |
| 4 | 2025-03-07 | 16:00 | College Point | 55 | 38 | +17 | 44.7% |
| 5 | 2025-03-28 | 22:00 | Bath Beach | 41 | 29 | +12 | 41.4% |
| 6 | 2025-04-07 | 18:00 | Richmond Hill | 135 | 132 | +3 | 2.3% |
| 7 | 2025-04-20 | 12:00 | Prospect-Lefferts Gardens | 259 | 279 | -20 | 7.2% |
| 8 | 2025-05-05 | 13:00 | Murray Hill | 218 | 354 | -136 | 38.4% |
| 9 | 2025-07-20 | 16:00 | Claremont/Bathgate | 74 | 99 | -25 | 25.3% |
| 10 | 2025-07-25 | 18:00 | Williamsbridge/Olinville | 162 | 209 | -47 | 22.5% |
| 11 | 2025-08-06 | 04:00 | Flushing | 59 | 73 | -14 | 19.2% |
| 12 | 2025-08-22 | 12:00 | Clinton West | 169 | 153 | +16 | 10.5% |
| 13 | 2025-08-25 | 08:00 | Bensonhurst West | 155 | 165 | -10 | 6.1% |
| 14 | 2025-08-27 | 13:00 | Upper West Side South | 178 | 146 | +32 | 21.9% |
| 15 | 2025-10-03 | 20:00 | Inwood Hill Park | 11 | 9 | +2 | 22.2% |
| 16 | 2025-10-15 | 22:00 | Yorkville East | 81 | 88 | -7 | 8.0% |
| 17 | 2025-11-11 | 22:00 | Jamaica | 166 | 220 | -54 | 24.5% |
| 18 | 2025-12-14 | 14:00 | Park Slope | 403 | 494 | -91 | 18.4% |
| 19 | 2025-12-18 | 15:00 | Astoria Park | 0 | 1 | -1 | 100.0% |
| 20 | 2025-12-26 | 09:00 | Sunset Park East | 70 | 81 | -11 | 13.6% |

**20 random round o'rtacha xato (MAPE): 23.6%** (oldingi random yugurish 29.4%,
qat'iy 20 roundda 12.3% edi — random tanlovda kichik kataklar ko'p)
Eng katta xato: 100.0% (Astoria Park — haqiqiy 1 safar, mutlaq farq atigi 1) |
Eng kichik: 0.0% (Belmont)

## Jami

Bashorat: 247,788,030 | Haqiqiy: 245,334,807 | Farq: **+1.00%** (o'zgarmadi)

## 1000 ta tasodifiy katak (kun, soat, zona)

MAPE **24.3%** | median xato **14.9%** | 90% katak < 50.0% xato (o'zgarmadi)
Haqiqiy 0 bo'lgan kataklar: 33 ta — xato hisoblanmadi.

## Xatodan xulosa

- Random roundlarda xato kattaroq (23.6%) — kichik kataklar foiz xatoni oshiradi;
  eng katta foiz (100%) atigi 1 safarlik katakda.
- 20 rounddan 8 tasi ortiqcha, 11 tasi kam bashorat qildi, 1 tasi aniq tushdi.
- Jami (+1.00%) va 1000 katak (24.3%) o'zgarmadi — umumiy aniqlik barqaror.
- **User qarori (2026-12-06): hozircha A da qolsin — 2026/2027 B usulda qayta
  hisoblanmaydi.** B taklifi yopildi, qayta ko'tarilmaydi — user o'zi so'ramasa.
