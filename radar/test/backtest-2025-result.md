# Backtest 2025 — natija (Test radar chat, 2026-12-06)

Usul: 2025 ni 2024 dan hisoblash, xuddi 2026/2027 hisoblagan usulda
(bayram → bayram, aks holda oy ichida shu hafta kuni + shu hafta,
koeffitsiyent = 2024/2023 = 1.03003).
Skript: `test-backtest-2025.py` (2026 uchun ishlatilgan koeffitsiyent 1.01720).
**20 round** (user 2026-12-06: "test round 20" — 10 roundga yana 10 ta qo'shildi).

## 20 ta round (A — hozirgi usul)

| # | Sana | Soat | Zona | Bashorat | Haqiqiy | Farq | Xato |
|---|---|---|---|---|---|---|---|
| 1 | 2025-01-15 | 08:00 | JFK Airport | 276 | 321 | -45 | 14.0% |
| 2 | 2025-03-20 | 17:00 | LaGuardia Airport | 838 | 802 | +36 | 4.5% |
| 3 | 2025-05-10 | 12:00 | Crown Heights North | 519 | 448 | +71 | 15.8% |
| 4 | 2025-06-14 | 18:00 | East Chelsea | 443 | 395 | +48 | 12.2% |
| 5 | 2025-07-04 | 20:00 | Midtown Center | 175 | 160 | +15 | 9.4% |
| 6 | 2025-09-03 | 08:00 | West Village | 259 | 229 | +30 | 13.1% |
| 7 | 2025-10-31 | 17:00 | JFK Airport | 698 | 609 | +89 | 14.6% |
| 8 | 2025-11-27 | 12:00 | LaGuardia Airport | 507 | 379 | +128 | 33.8% |
| 9 | 2025-12-24 | 18:00 | East Harlem North | 363 | 369 | -6 | 1.6% |
| 10 | 2025-02-14 | 02:00 | Lower East Side | 377 | 337 | +40 | 11.9% |
| 11 | 2025-04-05 | 10:00 | Times Sq/Theatre District | 348 | 316 | +32 | 10.1% |
| 12 | 2025-08-16 | 22:00 | Williamsburg (North Side) | 852 | 695 | +157 | 22.6% |
| 13 | 2025-11-28 | 15:00 | JFK Airport (Black Friday) | 515 | 555 | -40 | 7.2% |
| 14 | 2025-12-31 | 21:00 | Times Sq/Theatre District | 2 | 2 | +0 | 0.0% |
| 15 | 2025-06-22 | 09:00 | Flushing | 115 | 138 | -23 | 16.7% |
| 16 | 2025-03-07 | 07:00 | Penn Station/Madison Sq West | 131 | 119 | +12 | 10.1% |
| 17 | 2025-09-21 | 13:00 | SoHo | 214 | 216 | -2 | 0.9% |
| 18 | 2025-05-25 | 16:00 | Riverdale | 61 | 67 | -6 | 9.0% |
| 19 | 2025-10-12 | 03:00 | East Village | 882 | 719 | +163 | 22.7% |
| 20 | 2025-07-19 | 11:00 | Bay Ridge | 186 | 220 | -34 | 15.5% |

**20 round o'rtacha xato (MAPE): 12.3%** (10 roundda 13.1% edi)
Eng katta xato: 33.8% (Thanksgiving) | Eng kichik: 0.0% (Times Sq, Yangi yil arafasi)

## Jami

Bashorat: 247,788,030 | Haqiqiy: 245,334,807 | Farq: **+1.00%**

## 1000 ta tasodifiy katak (kun, soat, zona)

MAPE **24.3%** | median xato **14.9%** | 90% katak < 50.0% xato
Haqiqiy 0 bo'lgan kataklar: 33 ta — xato hisoblanmadi.

## 20 round — boshqa usullar (test-backtest-variants2.py)

| Usul | 20 round MAPE | Eng katta xato |
|---|---|---|
| A hozirgi | 12.3% | 33.8% |
| B 2 yil o'rtachasi | **11.0%** | **21.1%** |
| G gibrid (<100=B) | 11.9% | 33.8% |
| I B bias-tuz. * | 10.0% | 23.9% |
| K 2 yil darajalangan | 11.5% | 22.9% |
| L K+soatlik | 11.4% | 25.3% |
| E 3 yil darajalangan | 58.9% | 900.0% — RAD ETILDI |

\* I bias-tuzatish in-sample — ishonchli emas.

## E nima uchun rad etildi (14-round tekshiruvi)

2025-12-31 21:00 Times Sq: haqiqiy **2** safar (Yangi yil arafasi — hudud yopiq).
2024: 2, 2023: 2, **2022: 47**. 2022 yilda Yangi yil arafasi hali ochiq bo'lgan —
eski yil bayram tartibini buzadi. E (3 yil o'rtachasi) 20 deb bashorat qildi → 900% xato.
A va B — 2 deb, aniq. Xulosa: 3 yillik o'rtacha eski, eskirgan tartiblarni tortib
keladi; 2 yil xavfsizroq. Kichik katakda (haqiqiy 2) foiz xato ulkan chiqadi,
mutlaq farq esa atigi +18 safar — shuning uchun jami va 1000 katak bilan birga
baholash kerak.

## Xatodan xulosa (2026/2027 uchun)

- 20 rounddan 12 tasi ortiqcha bashorat qildi — kichik tizimli ortiqcha bias bor.
- Eng yomon round — Thanksgiving (33.8% ortiqcha): bayram kunlari alohida yondashuv kerak.
- Eng aniq — 31-dekabr Times Sq (0.0%) va SoHo 21-sentabr (0.9%).
- Umumiy jami (±1%) va katta zonalar ishonchli; bitta zona-soat ±12% atrofida.
- **User qarori (2026-12-06): hozircha A da qolsin — 2026/2027 B usulda qayta
  hisoblanmaydi.** B taklifi yopildi, qayta ko'tarilmaydi — user o'zi so'ramasa.
