import json, datetime, calendar, random, statistics

def load(year):
    out = {}
    for m in range(1, 13):
        out.update(json.load(open(f'daily-{year}-{m:02d}.json'))['daily'])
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

d23, d24, d25 = load(2023), load(2024), load(2025)
F = 239460997 / 232479150  # global factor

# Per-hour factor 2023->2024 (totals per hour)
h23 = [0]*24; h24 = [0]*24
for dk, day in d24.items():
    for zi in range(263):
        for h in range(24): h24[h] += day[zi][h]
for dk, day in d23.items():
    for zi in range(263):
    for h in range(24): h23[h] += day[zi][h]
hf = [h24[h]/h23[h] for h in range(24)]
print('Soatlik faktorlar 2023->2024: min %.4f (soat %d), max %.4f (soat %d)' % (
    min(hf), hf.index(min(hf)), max(hf), hf.index(max(hf))))
print('  tungi (0-5) ortacha: %.4f | kunduzgi (6-23): %.4f' % (
    sum(hf[:6])/6, sum(hf[6:])/18))

# Holiday factor 2023->2024 vs oddiy kunlar
HOL24 = set(holidays(2024).values()); HOL23 = set(holidays(2023).values())
def tot(data, dates):
    return sum(sum(sum(z) for z in data[dt.strftime('%m-%d')]) for dt in dates)
hol24 = tot(d24, HOL24); hol23 = tot(d23, [src_date(dt, 2023) for dt in HOL24])
print('Bayram kunlari faktor 2023->2024: %.4f (global %.4f)' % (hol24/hol23, F))

# Sample: 1000 tasodifiy katak, bir xil seed — 4 usul
random.seed(42)
keys = list(d25.keys())
sample = []
for _ in range(1000):
    dk = random.choice(keys); zi = random.randrange(263); h = random.randrange(24)
    sample.append((dk, zi, h))

def pred_A(dk, zi, h):  # hozirgi usul: 2024 x global
    t = datetime.date(2025, int(dk[:2]), int(dk[3:])); s = src_date(t, 2024)
    return int(round(d24[s.strftime('%m-%d')][zi][h] * F))
def pred_B(dk, zi, h):  # 2 yil ortachasi (2023+2024) x global
    t = datetime.date(2025, int(dk[:2]), int(dk[3:])); s24 = src_date(t, 2024); s23 = src_date(t, 2023)
    return int(round((d24[s24.strftime('%m-%d')][zi][h] + d23[s23.strftime('%m-%d')][zi][h]) / 2 * F))
def pred_C(dk, zi, h):  # soatlik faktor
    t = datetime.date(2025, int(dk[:2]), int(dk[3:])); s = src_date(t, 2024)
    return int(round(d24[s.strftime('%m-%d')][zi][h] * hf[h]))
def pred_D(dk, zi, h):  # 2 yil ortachasi + soatlik faktor
    t = datetime.date(2025, int(dk[:2]), int(dk[3:])); s24 = src_date(t, 2024); s23 = src_date(t, 2023)
    return int(round((d24[s24.strftime('%m-%d')][zi][h] + d23[s23.strftime('%m-%d')][zi][h]) / 2 * hf[h]))

for name, fn in (('A hozirgi (1 yil x global)', pred_A),
                 ('B 2 yil ortachasi x global', pred_B),
                 ('C 1 yil x soatlik faktor', pred_C),
                 ('D 2 yil ortachasi x soatlik', pred_D)):
    apes, signed = [], []
    for dk, zi, h in sample:
        act = d25[dk][zi][h]
        if act == 0: continue
        p = fn(dk, zi, h)
        apes.append(abs(p-act)/act*100); signed.append((p-act)/act*100)
    apes.sort()
    print(f'{name}: MAPE {sum(apes)/len(apes):.1f}% | median {apes[len(apes)//2]:.1f}% | ortacha imzo (bias) {sum(signed)/len(signed):+.1f}% | 90% < {apes[int(len(apes)*0.9)]:.1f}%')

# Xato qayerda katta: soat va hajm bo'yicha (usul A)
by_hour = {h: [] for h in range(24)}
big, small = [], []
for dk, zi, h in sample:
    act = d25[dk][zi][h]
    if act == 0: continue
    p = pred_A(dk, zi, h)
    e = abs(p-act)/act*100
    by_hour[h].append(e)
    (big if act >= 100 else small).append(e)
print('Soat 0-5 ortacha xato: %.1f%% | soat 6-23: %.1f%%' % (
    sum(sum(by_hour[h]) for h in range(6))/sum(len(by_hour[h]) for h in range(6)),
    sum(sum(by_hour[h]) for h in range(6,24))/sum(len(by_hour[h]) for h in range(6,24))))
print('Katta kataklar (>=100): MAPE %.1f%% | kichik (<100): MAPE %.1f%%' % (sum(big)/len(big), sum(small)/len(small)))
