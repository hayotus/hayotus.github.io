#!/usr/bin/env python3
"""Backtest: 2025 ni 2024 dan hisoblash (2026/2027 usuli bilan), haqiqiy 2025 bilan solishtirish.

Usul = build-daily-years.py dagi aynan shu: bayram->bayram, aks holda oy ichida
shu hafta kuni + shu hafta (n-chi), koeffitsiyent = 2024/2023 safarlar o'sishi.
Faktor: 239,460,997 / 232,479,150 = 1.03003 (2026 uchun 2025/2024 = 1.01720 ishlatilgan).
"""
import json, datetime, calendar, random

ROOT = '.'
def load(year):
    out = {}
    for m in range(1, 13):
        out.update(json.load(open(f'{ROOT}/daily-{year}-{m:02d}.json'))['daily'])
    return out

def nth_weekday(year, month, weekday, n):
    days = [d for d in range(1, calendar.monthrange(year, month)[1] + 1)
            if datetime.date(year, month, d).weekday() == weekday]
    return datetime.date(year, month, days[n - 1] if n > 0 else days[-1])

def holidays(year):
    tg = nth_weekday(year, 11, 3, 4)
    return {'newyear': datetime.date(year, 1, 1), 'mlk': nth_weekday(year, 1, 0, 3),
            'presidents': nth_weekday(year, 2, 0, 3), 'memorial': nth_weekday(year, 5, 0, -1),
            'juneteenth': datetime.date(year, 6, 19), 'jul4': datetime.date(year, 7, 4),
            'labor': nth_weekday(year, 9, 0, 1), 'columbus': nth_weekday(year, 10, 0, 2),
            'veterans': datetime.date(year, 11, 11), 'thanksgiving': tg,
            'blackfriday': tg + datetime.timedelta(days=1),
            'dec24': datetime.date(year, 12, 24), 'christmas': datetime.date(year, 12, 25),
            'dec31': datetime.date(year, 12, 31)}

SRC_YEAR = 2024
HOL_SRC = holidays(SRC_YEAR)
HOL_SRC_DATES = set(HOL_SRC.values())

def src_date(target):
    hol = holidays(target.year)
    for name, hd in hol.items():
        if hd == target:
            return HOL_SRC[name]
    n = (target.day - 1) // 7 + 1
    cands = [datetime.date(SRC_YEAR, target.month, d)
             for d in range(1, calendar.monthrange(SRC_YEAR, target.month)[1] + 1)
             if datetime.date(SRC_YEAR, target.month, d).weekday() == target.weekday()]
    s = cands[n - 1] if n <= len(cands) else cands[-1]
    if s in HOL_SRC_DATES:
        for shift in (-7, 7, -14, 14):
            alt = s + datetime.timedelta(days=shift)
            if alt.month == target.month and alt not in HOL_SRC_DATES:
                return alt
    return s

FACTOR = 239460997 / 232479150
print(f'Koeffitsiyent 2024/2023 = {FACTOR:.5f}  (2026 uchun ishlatilgan: 1.01720)')
print()

d24 = load(2024)
d25 = load(2025)
zones = json.load(open(f'{ROOT}/zones-all.json'))
zname = {x['id']: x['name'] for x in zones}

# 20 ta round: (sana, soat, zona id) — user 2026-12-06: "test round 20"
rounds = [
    ('2025-01-15', 8, 132),   # JFK, ertalab pik
    ('2025-03-20', 17, 138),  # LGA, kech pik
    ('2025-05-10', 12, 61),   # Crown Heights North, shanba tushlik
    ('2025-06-14', 18, 68),   # East Chelsea, shanba kech
    ('2025-07-04', 20, 161),  # Midtown Center, bayram (Jul 4)
    ('2025-09-03', 8, 249),   # West Village, ertalab pik
    ('2025-10-31', 17, 132),  # JFK, juma kech pik
    ('2025-11-27', 12, 138),  # LGA, Thanksgiving
    ('2025-12-24', 18, 74),   # East Harlem North, Dec 24
    ('2025-02-14', 2, 148),   # Lower East Side, tun 02:00
    ('2025-04-05', 10, 230),  # Times Sq, shanba ertalab
    ('2025-08-16', 22, 255),  # Williamsburg North, shanba tun
    ('2025-11-28', 15, 132),  # JFK, Black Friday tushdan keyin
    ('2025-12-31', 21, 230),  # Times Sq, Yangi yil arafasi kechasi
    ('2025-06-22', 9, 92),    # Flushing, yakshanba ertalab
    ('2025-03-07', 7, 186),   # Penn Station, juma ertalab pik
    ('2025-09-21', 13, 211),  # SoHo, yakshanba tushlik
    ('2025-05-25', 16, 200),  # Riverdale, yakshanba (Memorial Day weekend)
    ('2025-10-12', 3, 79),    # East Village, yakshanba tun 03:00
    ('2025-07-19', 11, 14),   # Bay Ridge, shanba tushlik oldi
]
errs = []
print('ROUND  | SANA       | SOAT | ZONA                     | BASHORAT | HAQIQIY | FARQ  | XATO')
print('-' * 105)
for i, (ds, h, zid) in enumerate(rounds, 1):
    t = datetime.date.fromisoformat(ds)
    s = src_date(t)
    pred = int(round(d24[s.strftime('%m-%d')][zid - 1][h] * FACTOR))
    act = d25[ds[5:]][zid - 1][h]
    diff = pred - act
    err = abs(diff) / act * 100 if act else (0.0 if pred == 0 else 100.0)
    errs.append(err)
    print(f'{i:>5}  | {ds} | {h:02d}:00 | {zname[zid]:<24} | {pred:>8} | {act:>7} | {diff:>+5} | {err:5.1f}%  (manba: 2024-{s.strftime("%m-%d")})')
print('-' * 105)
print(f'20 round o\'rtacha xato (MAPE): {sum(errs)/len(errs):.1f}%')
print(f'Eng katta xato: {max(errs):.1f}% | Eng kichik: {min(errs):.1f}%')
print()

# Umumiy: barcha kunlar jami (2025 kunlik fayl summasi bilan)
tot_pred, tot_act = 0, 0
for dk, day in d25.items():
    t = datetime.date(2025, int(dk[:2]), int(dk[3:]))
    s = src_date(t)
    src = d24[s.strftime('%m-%d')]
    tot_pred += sum(int(round(v * FACTOR)) for zone in src for v in zone)
    tot_act += sum(sum(zone) for zone in day)
print(f'JAMI safarlar: bashorat {tot_pred:,} | haqiqiy {tot_act:,} | farq {(tot_pred-tot_act)/tot_act*100:+.2f}%')
print()

# Keng tanlama: 1000 ta tasodifiy (kun, soat, zona) — o'rtacha xato
random.seed(42)
keys = list(d25.keys())
ape, zero_cells = [], 0
for _ in range(1000):
    dk = random.choice(keys)
    zi = random.randrange(263)
    h = random.randrange(24)
    t = datetime.date(2025, int(dk[:2]), int(dk[3:]))
    s = src_date(t)
    pred = int(round(d24[s.strftime('%m-%d')][zi][h] * FACTOR))
    act = d25[dk][zi][h]
    if act == 0:
        zero_cells += 1
        continue
    ape.append(abs(pred - act) / act * 100)
ape.sort()
print(f'1000 ta tasodifiy katak: MAPE {sum(ape)/len(ape):.1f}% | median xato {ape[len(ape)//2]:.1f}% | 90% katak < {ape[int(len(ape)*0.9)]:.1f}% xato')
print(f'(haqiqiy 0 bo\'lgan kataklar: {zero_cells} ta — xato hisoblanmadi)')
