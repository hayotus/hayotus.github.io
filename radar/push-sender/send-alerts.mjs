// TLC Radar push sender (v4.97)
// GitHub Actions da har 15 daqiqada ishlaydi: Firestore dagi Personal alert
// qoidalarini ilovadagi checkGrowthAlerts() bilan bir xil hisoblab, shart
// bajarilsa FCM push yuboradi (ilova yopiq bo'lsa ham keladi).
// Env: FIREBASE_SA (service account JSON), DRY_RUN=1 (yubormasdan log).
// firebase-admin faqat main() ichida yuklanadi — testlar depsiz ishlaydi

const BASE = 'https://hayotus.github.io/radar/';
const G_AP = { JFK: 131, LGA: 137, EWR: 0 };
const REC_TRAFFIC = [0.85, 0.85, 0.85, 0.85, 0.85, 0.95, 1.1, 1.45, 1.55, 1.45, 1.2, 1.15, 1.15, 1.15, 1.2, 1.3, 1.45, 1.55, 1.5, 1.35, 1.15, 1.0, 0.95, 0.9];

// --- ilovadagi formulalar bilan aynan bir xil (index.html) ---
export function recTraffic(hour) { return (REC_TRAFFIC[((hour % 24) + 24) % 24] || 1) / 1.15; }
export function recTripRate(pickups, tripMin, hour) {
  const p = pickups || 0;
  if (p < 2) return 0;
  const tr = recTraffic(hour || 0);
  const wait = Math.max(2, Math.min(18, 18 * (40 / (40 + p))));
  const pickup = Math.max(2, Math.min(6, 6 * (30 / (30 + p)))) * tr;
  const cycle = (tripMin || 20) * tr + wait + pickup;
  return Math.min(3, 60 / cycle);
}
export function apWaitRange(rawNow, peak) {
  if (rawNow == null || !peak) return null;
  const r = Math.min(1, rawNow / peak);
  if (r >= 0.5) return [10, 25];
  const hi = Math.max(30, Math.min(120, Math.round(120 - 90 * r)));
  return [Math.max(15, hi - 20), hi];
}
export function buildZEarn(rpt) { // ensureZoneEarn bilan bir xil
  const fallbackPay = (rpt && rpt.totals && rpt.totals.avgPay) || 20.81;
  const gAvgMins = (rpt && rpt.totals && rpt.totals.avgMins) || 20;
  const gAvgFare = (rpt && rpt.totals && rpt.totals.avgFare) || 27;
  const pay = new Array(263).fill(fallbackPay);
  const tripMin = new Array(263).fill(gAvgMins);
  if (rpt && Array.isArray(rpt.zones)) rpt.zones.forEach(z => {
    if (z.id >= 1 && z.id <= 263 && z.payAvg) pay[z.id - 1] = z.payAvg;
    if (z.id >= 1 && z.id <= 263 && z.fareAvg) tripMin[z.id - 1] = Math.max(10, Math.min(75, gAvgMins * z.fareAvg / gAvgFare));
  });
  return { pay, tripMin };
}
export function zoneEarnPerHour(zearn, idx, pickups, hour) {
  if (!zearn) return 0;
  return recTripRate(pickups, zearn.tripMin[idx], hour) * (zearn.pay[idx] || 0);
}
const fmtN = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ');

// Qoidalarni baholash — checkGrowthAlerts bilan bir xil mantiq.
// dayArr: daily[MM-DD] (263 zona x 24 soat), hour: NY soati, now: ms.
// Qaytaradi: [{rule, msg}] — cooldown (30 daq) ichidagilar o'tkazib yuboriladi.
export function evaluateRules(rules, dayArr, hour, zearn, zoneName, now) {
  const out = [];
  if (!dayArr) return out;
  for (const r of rules || []) {
    if (!r.on || now - (r.last || 0) < 1800000) continue;
    let fire = false, msg = '';
    if (r.type === 'apWait') {
      const row = dayArr[G_AP[r.target]] || [];
      const peak = Math.max(...row, 1);
      const w = apWaitRange(row[hour] || 0, peak);
      if (w && w[1] < r.value) { fire = true; msg = `🔔 ${r.target} kutishi ~${w[0]}–${w[1]} daq (chegara: ${r.value})`; }
    } else if (r.type === 'zoneEarn') {
      const row = dayArr[r.target];
      const e = row ? zoneEarnPerHour(zearn, r.target, row[hour] || 0, hour) : 0;
      if (e > r.value) { fire = true; msg = `🔔 ${zoneName(r.target)}: ~$${Math.round(e)}/soat (chegara: $${r.value})`; }
    } else if (r.type === 'zoneDem') {
      const row = dayArr[r.target];
      const p = row ? (row[hour] || 0) : 0;
      if (p > r.value) { fire = true; msg = `🔔 ${zoneName(r.target)}: ${fmtN(p)} pikap/soat (chegara: ${r.value})`; }
    }
    if (fire) out.push({ rule: r, msg });
  }
  return out;
}

export function nyNow(date = new Date()) {
  const parts = new Intl.DateTimeFormat('en-US', {
    timeZone: 'America/New_York', month: '2-digit', day: '2-digit', hour: '2-digit', hourCycle: 'h23'
  }).formatToParts(date);
  const get = t => parts.find(p => p.type === t).value;
  return { mm: get('month'), dd: get('day'), hour: parseInt(get('hour'), 10) % 24 };
}

async function fetchJson(name) {
  const r = await fetch(BASE + name);
  if (!r.ok) throw new Error(name + ' HTTP ' + r.status);
  return r.json();
}

async function main() {
  const dry = process.env.DRY_RUN === '1';
  if (!process.env.FIREBASE_SA) { console.error('FIREBASE_SA env yoq'); process.exit(1); }
  const { initializeApp, cert } = await import('firebase-admin/app');
  const { getFirestore } = await import('firebase-admin/firestore');
  const { getMessaging } = await import('firebase-admin/messaging');
  initializeApp({ credential: cert(JSON.parse(process.env.FIREBASE_SA)) });
  const db = getFirestore();
  const messaging = getMessaging();

  const { mm, dd, hour } = nyNow();
  const dk = `${mm}-${dd}`;
  const [daily, zonesAll, reports] = await Promise.all([
    fetchJson(`daily-2026-${mm}.json`),       // ilova ham 2025 daily ishlatadi (vaqtYearKey)
    fetchJson('zones-all.json'),
    fetchJson('reports-2025.json')
  ]);
  const dayArr = daily.daily && daily.daily[dk];
  if (!dayArr) { console.log('daily da', dk, 'yoq'); return; }
  const zearn = buildZEarn(reports);
  const names = {};
  (zonesAll || []).forEach(z => { names[z.id - 1] = z.name; });
  const zoneName = i => names[i] || ('Zona ' + (i + 1));
  const now = Date.now();

  const snap = await db.collection('users').get();
  let sent = 0;
  for (const doc of snap.docs) {
    const d = doc.data();
    const rules = Array.isArray(d.alerts) ? d.alerts : [];
    const tokens = Array.isArray(d.pushTokens) ? d.pushTokens.filter(Boolean) : [];
    if (!rules.length || !tokens.length) continue;
    const fired = evaluateRules(rules, dayArr, hour, zearn, zoneName, now);
    if (!fired.length) continue;

    let liveTokens = tokens;
    for (const f of fired) {
      console.log(doc.id, f.msg, dry ? '(dry-run)' : '');
      if (dry) continue;
      const res = await messaging.sendEachForMulticast({
        tokens: liveTokens,
        notification: { title: 'TLC Radar', body: f.msg },
        webpush: { fcmOptions: { link: BASE } }
      });
      sent += res.successCount;
      const bad = [];
      res.responses.forEach((resp, i) => {
        const code = resp.error && resp.error.code;
        if (code === 'messaging/registration-token-not-registered' ||
            code === 'messaging/invalid-registration-token' ||
            code === 'messaging/invalid-argument') bad.push(liveTokens[i]);
      });
      if (bad.length) liveTokens = liveTokens.filter(t => !bad.includes(t));
    }
    if (!dry) {
      fired.forEach(f => { f.rule.last = now; });
      await doc.ref.set({ alerts: rules, pushTokens: liveTokens, pushUpdatedAt: now }, { merge: true });
    }
  }
  console.log('tayyor. yuborildi:', sent, dry ? '(dry-run)' : '');
}

if (import.meta.url === `file://${process.argv[1]}`) {
  main().catch(e => { console.error(e); process.exit(1); });
}
