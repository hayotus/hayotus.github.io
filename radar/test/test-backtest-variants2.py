#!/usr/bin/env python3
"""Backtest 2025 — qo'shimcha usullar (E–L), xuddi shu 1000 katakli tanlama (seed 42).

Baza: test-backtest-2025.py (A) va /tmp/backtest2.py (A–D).
Yangi usullar:
  E  3 yil o'rtachasi, har yil 2025 darajasiga keltirilgan
     (2024xF, 2023xF^2, 2022xG23xF^2; F=2024/2023, G23=2023/2022)
  F  A + bayram kunlari alohida faktor (1.0275)
  G  gibrid: bashorat <100 bo'lsa B, aks holda A
  H  A bias-tuzatilgan (A / 1.018) — IN-SAMPLE, faqat diagnostika
  I  B bias-tuzatilgan (B / 1.037) — IN-SAMPLE, faqat diagnostika
  J  D bias-tuzatilgan (D / 1.035) — IN-SAMPLE, faqat diagnostika
  K  2 yil o'rtachasi, har yil darajaga keltirilgan (2024xF + 2023xF^2)/2
  L  K + soatlik faktor
Har usul uchun: 1000 katak MAPE/median/bias/90% + JAMI safarlar farqi +
eng yaxshi nomzodlar uchun 10 round MAPE.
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

def src_date(target, src_year):
    hol_src = holidays(src_year)
    hol_src_dates = set(hol_src.values())
    hol = holidays(target.year)
    for name, hd in hol.items():
        if hd == target:
            return hol_src[name]
    n = (target.day - 1) // 7 + 1
    cands = [datetime.date(src_year, target.month, d)
             for d in range(1, calendar.monthrange(src_year, target.month)[1] + 1)
             if datetime.date(src_year, target.month, d).weekday() == target.weekday()]
    s = cands[n - 1] if n <= len(cands) else cands[-1]
    if s in hol_src_dates:
        for shift in (-7, 7, -14, 14):
            alt = s + datetime.timedelta(days=shift)
            if alt.month == target.month and alt not in hol_src_dates:
                return alt
    return s

d22, d23, d24, d25 = load(2022), load(2023), load(2024), load(2025)
def year_total(d):
    return sum(sum(sum(z) for z in day) for day in d.values())
T22, T23, T24, T25 = year_total(d22), year_total(d23), year_total(d24), year_total(d25)
print(f'Yil jamlar (fayldan): 2022={T22:,} 2023={T23:,} 2024={T24:,} 2025={T25:,}')
F = T24 / T23
G23 = T23 / T22
print(f'F=2024/2023={F:.5f}  G23=2023/2022={G23:.5f}  F^2={F*F:.5f}  2022->2025 faktor={G23*F*F:.5f}')

# Soatlik faktorlar 2023->2024
h23 = [0]*24; h24 = [0]*24
for dk, day in d24.items():
    for zi in range(263):
        for h in range(24): h24[h] += day[zi][h]
for dk, day in d23.items():
    for zi in range(263):
        for h in range(24): h23[h] += day[zi][h]
hf = [h24[h]/h23[h] for h in range(24)]
HOL = set(holidays(2025).values())
HOL_F = 1.0275

def cell(d, dt, src_year, zi, h):
    s = src_date(dt, src_year)
    return d[s.strftime('%m-%d')][zi][h]

def pA(dt, zi, h): return int(round(cell(d24, dt, 2024, zi, h) * F))
def pB(dt, zi, h): return int(round((cell(d24, dt, 2024, zi, h) + cell(d23, dt, 2023, zi, h)) / 2 * F))
def pC(dt, zi, h): return int(round(cell(d24, dt, 2024, zi, h) * hf[h]))
def pD(dt, zi, h): return int(round((cell(d24, dt, 2024, zi, h) + cell(d23, dt, 2023, zi, h)) / 2 * hf[h]))
def pE(dt, zi, h):
    v = (cell(d24, dt, 2024, zi, h) * F + cell(d23, dt, 2023, zi, h) * F * F
         + cell(d22, dt, 2022, zi, h) * G23 * F * F) / 3
    return int(round(v))
def pF(dt, zi, h):
    f = HOL_F if dt in HOL else F
    return int(round(cell(d24, dt, 2024, zi, h) * f))
def pG(dt, zi, h):
    a = pA(dt, zi, h)
    return pB(dt, zi, h) if a < 100 else a
def pH(dt, zi, h): return int(round(pA(dt, zi, h) / 1.018))
def pI(dt, zi, h): return int(round(pB(dt, zi, h) / 1.037))
def pJ(dt, zi, h): return int(round(pD(dt, zi, h) / 1.035))
def pK(dt, zi, h):
    return int(round((cell(d24, dt, 2024, zi, h) * F + cell(d23, dt, 2023, zi, h) * F * F) / 2))
def pL(dt, zi, h):
    return int(round((cell(d24, dt, 2024, zi, h) * hf[h] + cell(d23, dt, 2023, zi, h) * hf[h] * F) / 2))

methods = [('A hozirgi', pA), ('B 2 yil ort.', pB), ('C soatlik', pC), ('D 2y+soatlik', pD),
           ('E 3 yil darajalangan', pE), ('F A+bayram faktor', pF), ('G gibrid <100=B', pG),
           ('H A bias-tuz. *', pH), ('I B bias-tuz. *', pI), ('J D bias-tuz. *', pJ),
           ('K 2 yil darajalangan', pK), ('L K+soatlik', pL)]

random.seed(42)
keys = list(d25.keys())
sample = []
for _ in range(1000):
    dk = random.choice(keys); zi = random.randrange(263); h = random.randrange(24)
    sample.append((datetime.date(2025, int(dk[:2]), int(dk[3:])), zi, h, d25[dk][zi][h]))

print()
print('1000 katak (bir xil tanlama, seed 42):')
for name, fn in methods:
    apes, signed = [], []
    for dt, zi, h, act in sample:
        if act == 0: continue
        p = fn(dt, zi, h)
        apes.append(abs(p - act) / act * 100); signed.append((p - act) / act * 100)
    apes.sort()
    print(f'{name}: MAPE {sum(apes)/len(apes):.1f}% | median {apes[len(apes)//2]:.1f}% | bias {sum(signed)/len(signed):+.1f}% | 90% < {apes[int(len(apes)*0.9)]:.1f}%')

# Jami farq: kun-soat agregatlaridan (tez)
# S_y[date][h] = shu kundagi barcha zonalar yig'indisi
def hour_sums(d, year):
    # Maqsad sanalar — d25 kalitlari (2025 kabisa yili emas; manba yillardagi
    # 02-29 kalitlari ustida aylanish xato beradi, shuning uchun d25 dan yuramiz)
    out = {}
    for dk in d25:
        dt = datetime.date(2025, int(dk[:2]), int(dk[3:]))
        s = src_date(dt, year)
        day = d[s.strftime('%m-%d')]
        out[dk] = [sum(day[zi][h] for zi in range(263)) for h in range(24)]
    return out
S22, S23, S24 = hour_sums(d22, 2022), hour_sums(d23, 2023), hour_sums(d24, 2024)
print()
print('JAMI safarlar farqi (haqiqiy 2025 = %s):' % f'{T25:,}')
def tot(fn_h):
    # fn_h(dk, h, s22, s23, s24) -> bashorat yig'indi shu soat uchun
    t = 0
    for dk in d25:
        dt = datetime.date(2025, int(dk[:2]), int(dk[3:]))
        for h in range(24):
            t += fn_h(dk, dt, h, S22[dk][h], S23[dk][h], S24[dk][h])
    return t
totals = {
 'A': tot(lambda dk, dt, h, a, b, c: c * F),
 'B': tot(lambda dk, dt, h, a, b, c: (c + b) / 2 * F),
 'C': tot(lambda dk, dt, h, a, b, c: c * hf[h]),
 'D': tot(lambda dk, dt, h, a, b, c: (c + b) / 2 * hf[h]),
 'E': tot(lambda dk, dt, h, a, b, c: (c * F + b * F * F + a * G23 * F * F) / 3),
 'F': tot(lambda dk, dt, h, a, b, c: c * (HOL_F if dt in HOL else F)),
 'K': tot(lambda dk, dt, h, a, b, c: (c * F + b * F * F) / 2),
 'L': tot(lambda dk, dt, h, a, b, c: (c * hf[h] + b * hf[h] * F) / 2),
}
for k, v in totals.items():
    print(f'  {k}: bashorat {v:,.0f} | farq {(v-T25)/T25*100:+.2f}%')

# 10 round — eng yaxshi nomzodlar
zones = json.load(open(f'{ROOT}/zones-all.json'))
zname = {x['id']: x['name'] for x in zones}
rounds = [('2025-01-15', 8, 132), ('2025-03-20', 17, 138), ('2025-05-10', 12, 61),
          ('2025-06-14', 18, 68), ('2025-07-04', 20, 161), ('2025-09-03', 8, 249),
          ('2025-10-31', 17, 132), ('2025-11-27', 12, 138), ('2025-12-24', 18, 74),
          ('2025-02-14', 2, 148), ('2025-04-05', 10, 230), ('2025-08-16', 22, 255),
          ('2025-11-28', 15, 132), ('2025-12-31', 21, 230), ('2025-06-22', 9, 92),
          ('2025-03-07', 7, 186), ('2025-09-21', 13, 211), ('2025-05-25', 16, 200),
          ('2025-10-12', 3, 79), ('2025-07-19', 11, 14)]
print()
print('20 round MAPE (nomzodlar):')
for name, fn in [('A', pA), ('B', pB), ('E', pE), ('G', pG), ('I*', pI), ('K', pK), ('L', pL)]:
    errs = []
    for ds, h, zid in rounds:
        dt = datetime.date.fromisoformat(ds)
        act = d25[ds[5:]][zid - 1][h]
        p = fn(dt, zid - 1, h)
        errs.append(abs(p - act) / act * 100 if act else 0.0)
    print(f'  {name}: MAPE {sum(errs)/len(errs):.1f}% | eng katta {max(errs):.1f}%')
print()
print('* H/I/J bias-tuzatish in-sample (shu backtestning o\'z biasidan olingan) —')
print('  jonli 2026/2027 da qo\'llashdan oldin biasni OLDINGI yil backtestidan')
print('  (2024 ni 2023 dan bashorat qilish) olish kerak, aks holda optimistik.')
