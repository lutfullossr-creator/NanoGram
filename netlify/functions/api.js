const crypto = require('crypto');

const PROJECT = 'tele-x-c5d7f';
const DB = 'https://tele-x-c5d7f-default-rtdb.firebaseio.com';
const API_KEY = 'AIzaSyAC_BJ5U8zfG8GA7yX8FmKu7GsmZnpjmfM';

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS'
};
const out = (code, obj) => ({
  statusCode: code,
  headers: { ...CORS, 'content-type': 'application/json' },
  body: JSON.stringify(obj || {})
});

const b64u = (s) => Buffer.from(s).toString('base64url');
const sha = (s) => crypto.createHash('sha256').update(s).digest('hex');
let cached = null;

async function accessToken() {
  if (cached && cached.exp > Date.now() + 60000) return cached.t;
  const sa = JSON.parse(process.env.FIREBASE_SERVICE_ACCOUNT);
  const now = Math.floor(Date.now() / 1000);
  const head = b64u(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const claim = b64u(JSON.stringify({
    iss: sa.client_email,
    scope: 'https://www.googleapis.com/auth/firebase.messaging https://www.googleapis.com/auth/firebase.database https://www.googleapis.com/auth/userinfo.email',
    aud: 'https://oauth2.googleapis.com/token',
    iat: now,
    exp: now + 3600
  }));
  const sig = crypto.createSign('RSA-SHA256').update(head + '.' + claim).sign(sa.private_key, 'base64url');
  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: 'grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer&assertion=' + head + '.' + claim + '.' + sig
  });
  const j = await r.json();
  if (!j.access_token) throw new Error('auth');
  cached = { t: j.access_token, exp: Date.now() + (j.expires_in || 3600) * 1000 };
  return cached.t;
}

async function dbGet(path, tok) {
  const r = await fetch(DB + '/' + path + '.json?access_token=' + tok);
  return r.ok ? r.json() : null;
}
async function dbPut(path, val, tok) {
  await fetch(DB + '/' + path + '.json?access_token=' + tok, { method: 'PUT', body: JSON.stringify(val) });
}
async function dbDel(path, tok) {
  await fetch(DB + '/' + path + '.json?access_token=' + tok, { method: 'DELETE' });
}

/* ───────────── Maxsus kirish tokeni (kod to'g'ri bo'lsa, parolsiz kirish uchun) ───────────── */
function makeCustomToken(uid) {
  const sa = JSON.parse(process.env.FIREBASE_SERVICE_ACCOUNT);
  const now = Math.floor(Date.now() / 1000);
  const head = b64u(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const claim = b64u(JSON.stringify({
    iss: sa.client_email, sub: sa.client_email,
    aud: 'https://identitytoolkit.googleapis.com/google.identity.identitytoolkit.v1.IdentityToolkit',
    iat: now, exp: now + 3000, uid
  }));
  const sig = crypto.createSign('RSA-SHA256').update(head + '.' + claim).sign(sa.private_key, 'base64url');
  return head + '.' + claim + '.' + sig;
}

/* Shu email egasi: aniq bitta akkaunt bo'lsa uid qaytaradi. Admin akkauntlar parolsiz kirmaydi. */
async function uidByEmail(email, tok) {
  try {
    const r = await fetch(DB + '/tx_users.json?orderBy=%22email%22&equalTo=' +
      encodeURIComponent(JSON.stringify(email)) + '&access_token=' + tok);
    if (!r.ok) return null;
    const j = (await r.json()) || {};
    const ks = Object.keys(j);
    if (ks.length !== 1) return null;
    const u = j[ks[0]] || {};
    if (u.isAdmin === true || u.superAdmin === true) return null;
    return ks[0];
  } catch (e) { return null; }
}

/* ───────────── OTP: kod yuborish ───────────── */
async function sendOtp(b) {
  const email = String(b.email || '').trim().toLowerCase();
  const name = String(b.name || email.split('@')[0]).slice(0, 40);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 120) return out(400, { ok: false, error: 'email' });
  if (!process.env.BREVO_API_KEY || !process.env.SENDER_EMAIL || !process.env.FIREBASE_SERVICE_ACCOUNT)
    return out(500, { ok: false, error: 'config' });

  const tok = await accessToken();
  const key = sha(email).slice(0, 40);
  const path = 'tx_otp_srv/' + key;
  const rec = (await dbGet(path, tok)) || {};
  const now = Date.now();

  if (rec.blockedUntil && rec.blockedUntil > now) return out(429, { ok: false, error: 'blocked' });
  if (rec.sentAt && now - rec.sentAt < 45000) return out(429, { ok: false, error: 'wait' });

  let hs = rec.hourStart || 0, hc = rec.hourCount || 0;
  if (now - hs > 3600000) { hs = now; hc = 0; }
  if (hc >= 6) return out(429, { ok: false, error: 'limit' });

  const code = String(crypto.randomInt(100000, 1000000));
  const html = '<div style="font-family:Arial,sans-serif;max-width:420px;margin:auto;padding:24px">' +
    '<h2 style="color:#007aff;margin:0 0 12px">NanoGram</h2>' +
    '<p>Salom, ' + name.replace(/[<>&"]/g, '') + '!</p>' +
    '<p>Tasdiqlash kodingiz:</p>' +
    '<div style="font-size:34px;font-weight:700;letter-spacing:8px;background:#f2f2f7;padding:16px;text-align:center;border-radius:12px">' + code + '</div>' +
    '<p style="color:#666;font-size:13px">Kod 30 daqiqa amal qiladi. Uni hech kimga bermang.</p></div>';

  const r = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'api-key': String(process.env.BREVO_API_KEY).replace(/[^\x21-\x7e]/g, ''), accept: 'application/json' },
    body: JSON.stringify({
      sender: { name: 'NanoGram', email: String(process.env.SENDER_EMAIL).replace(/[^\x21-\x7e]/g, '') },
      to: [{ email, name }],
      subject: 'NanoGram tasdiqlash kodi: ' + code,
      htmlContent: html
    })
  });
  if (!r.ok) return out(502, { ok: false, error: 'send' });

  await dbPut(path, {
    h: sha(code + ':' + email), exp: now + 30 * 60000, used: false, tries: 0,
    sentAt: now, hourStart: hs, hourCount: hc + 1, blockedUntil: 0
  }, tok);
  return out(200, { ok: true });
}

/* ───────────── OTP: kodni tekshirish ───────────── */
async function verifyOtp(b) {
  const email = String(b.email || '').trim().toLowerCase();
  const code = String(b.code || '').trim();
  if (!email || !/^\d{6}$/.test(code)) return out(200, { ok: false, reason: 'notfound' });

  const tok = await accessToken();
  const path = 'tx_otp_srv/' + sha(email).slice(0, 40);
  const rec = await dbGet(path, tok);
  const now = Date.now();
  if (!rec || !rec.h) return out(200, { ok: false, reason: 'notfound' });
  if (rec.blockedUntil && rec.blockedUntil > now)
    return out(200, { ok: false, reason: 'blocked', minutes: Math.ceil((rec.blockedUntil - now) / 60000) });
  if (rec.used) return out(200, { ok: false, reason: 'used' });
  if (now > rec.exp) return out(200, { ok: false, reason: 'expired' });

  const a = Buffer.from(sha(code + ':' + email)), c = Buffer.from(rec.h);
  if (a.length === c.length && crypto.timingSafeEqual(a, c)) {
    rec.used = true;
    await dbPut(path, rec, tok);
    let token = null;
    try {
      const uid = await uidByEmail(email, tok);
      if (uid) token = makeCustomToken(uid);
    } catch (e) { token = null; }
    return out(200, token ? { ok: true, token } : { ok: true });
  }
  rec.tries = (rec.tries || 0) + 1;
  const left = Math.max(0, 5 - rec.tries);
  if (left === 0) rec.blockedUntil = now + 30 * 60000;
  await dbPut(path, rec, tok);
  return out(200, { ok: false, reason: 'wrong', left });
}

/* ───────────── Push bildirishnoma ───────────── */
/* ───────────── PUSH v2: xabar, guruh, bildirishnoma, qo'ng'iroq ───────────── */
const NOTIF_TEXT = {
  follow: 'sizni kuzata boshladi',
  like: 'savolingizni yoqtirdi',
  ans_like: 'javobingizni yoqtirdi',
  answer: 'savolingizga javob berdi',
  comment: 'izoh qoldirdi',
  reply: 'izohingizga javob berdi',
  mention: 'sizni eslatdi',
  reaction: 'reaksiya bildirdi'
};
const MEDIA_TEXT = { image: '🖼️ Rasm', video: '🎬 Video', voice: '🎙️ Ovozli xabar',
                     audio: '🎵 Musiqa', file: '📎 Fayl' };

async function sendToUid(to, data, tok, high) {
  const tokens = (await dbGet('tx_fcm/' + encodeURIComponent(to), tok)) || {};
  const payload = {};
  for (const k of Object.keys(data)) payload[k] = String(data[k] == null ? '' : data[k]);
  await Promise.all(Object.entries(tokens).map(async ([k, t]) => {
    if (!t || !t.t) return;
    const r = await fetch('https://fcm.googleapis.com/v1/projects/' + PROJECT + '/messages:send', {
      method: 'POST',
      headers: { 'content-type': 'application/json', authorization: 'Bearer ' + tok },
      body: JSON.stringify({ message: {
        token: t.t,
        data: payload,
        android: { priority: 'HIGH', ttl: high ? '60s' : '86400s' }
      } })
    });
    if (r.status === 404 || r.status === 400) await dbDel('tx_fcm/' + encodeURIComponent(to) + '/' + k, tok);
  }));
}

async function sendPush(b) {
  const { idToken } = b;
  const ev = b.ev || 'msg';
  const name = String(b.name || 'NanoGram').slice(0, 40);
  if (!idToken) return out(400, { ok: false, error: 'bad' });

  const v = await fetch('https://identitytoolkit.googleapis.com/v1/accounts:lookup?key=' + API_KEY, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ idToken })
  });
  const vj = await v.json();
  const uid = vj.users && vj.users[0] && vj.users[0].localId;
  if (!uid) return out(401, { ok: false });
  const tok = await accessToken();

  /* 1) Shaxsiy xabar */
  if (ev === 'msg') {
    const { to, chatKey, msgId, kind } = b;
    if (!to || !chatKey || !msgId) return out(400, { ok: false, error: 'bad' });
    if (!chatKey.includes(uid) || !chatKey.includes(to)) return out(403, { ok: false });
    const m = await dbGet('tx_msgs/' + encodeURIComponent(chatKey) + '/' + encodeURIComponent(msgId), tok);
    if (!m || m.from !== uid) return out(403, { ok: false });
    await sendToUid(to, { type: 'msg', chatKey, from: uid, name,
      body: MEDIA_TEXT[kind] || 'Yangi xabar', msgId, ts: Date.now() }, tok);
    return out(200, { ok: true });
  }

  /* 2) Guruh xabari */
  if (ev === 'group') {
    const { gid, msgId, kind } = b;
    if (!gid || !msgId) return out(400, { ok: false, error: 'bad' });
    const m = await dbGet('tx_gmsgs/' + encodeURIComponent(gid) + '/' + encodeURIComponent(msgId), tok);
    if (!m || m.from !== uid) return out(403, { ok: false });
    const g = await dbGet('tx_groups/' + encodeURIComponent(gid), tok);
    if (!g || !Array.isArray(g.members) || !g.members.includes(uid)) return out(403, { ok: false });
    const gname = String(g.name || 'Guruh').slice(0, 40);
    const text = MEDIA_TEXT[kind] || 'Yangi xabar';
    await Promise.all(g.members.filter((u) => u && u !== uid).slice(0, 200).map((u) =>
      sendToUid(u, { type: 'gmsg', chatKey: 'g_' + gid, gid, from: '', name: gname,
        body: name + ': ' + text, msgId, ts: Date.now() }, tok)));
    return out(200, { ok: true });
  }

  /* 3) Bildirishnoma: obuna, layk, javob, izoh... */
  if (ev === 'notif') {
    const { to, nid } = b;
    if (!to || !nid || to === uid) return out(400, { ok: false, error: 'bad' });
    const raw = await dbGet('tx_notifs/' + encodeURIComponent(to), tok);
    const list = Array.isArray(raw) ? raw : Object.values(raw || {});
    const n = list.find((x) => x && x.id === nid && x.fromId === uid);
    if (!n) return out(403, { ok: false });
    const text = NOTIF_TEXT[n.type] || 'yangi bildirishnoma';
    await sendToUid(to, { type: 'notif', chatKey: 'n_' + n.type + '_' + uid, from: '',
      name: 'NanoGram', body: name + ' ' + text, nid, ts: Date.now() }, tok);
    return out(200, { ok: true });
  }

  /* 4) Kiruvchi qo'ng'iroq */
  if (ev === 'call') {
    const { to, callId } = b;
    if (!to || !callId || to === uid) return out(400, { ok: false, error: 'bad' });
    const c = await dbGet('calls/' + encodeURIComponent(to) + '/' + encodeURIComponent(callId), tok);
    if (!c || c.from !== uid || c.cState !== 'ringing') return out(403, { ok: false });
    await sendToUid(to, { type: 'call', chatKey: 'call_' + callId, from: uid, name,
      body: c.type === 'video' ? '📹 Video qo\'ng\'iroq' : '📞 Qo\'ng\'iroq qilyapti',
      callId, ts: Date.now() }, tok, true);
    return out(200, { ok: true });
  }

  /* 5) Sinov: o'z qurilmalarimga push, FCM javobi bilan */
  if (ev === 'test') {
    const tokens = (await dbGet('tx_fcm/' + encodeURIComponent(uid), tok)) || {};
    const list = Object.entries(tokens).filter(([k, t]) => t && t.t);
    if (!list.length) return out(200, { ok: false, error: 'notoken', devices: 0 });
    const res = [];
    for (const [k, t] of list) {
      const r = await fetch('https://fcm.googleapis.com/v1/projects/' + PROJECT + '/messages:send', {
        method: 'POST',
        headers: { 'content-type': 'application/json', authorization: 'Bearer ' + tok },
        body: JSON.stringify({ message: { token: t.t,
          data: { type: 'msg', chatKey: 'test_' + Date.now(), from: '', name: 'NanoGram', body: '🔔 Sinov bildirishnomasi', ts: String(Date.now()) },
          android: { priority: 'HIGH', ttl: '120s' } } })
      });
      let msg = '';
      if (!r.ok) { try { const j = await r.json(); msg = String((j.error && (j.error.status || j.error.message)) || '').slice(0, 120); } catch (e) {} }
      res.push({ status: r.status, msg });
    }
    const sent = res.filter((x) => x.status === 200).length;
    return out(200, { ok: sent > 0, devices: list.length, sent, res });
  }

  return out(400, { ok: false, error: 'ev' });
}

exports.handler = async (event) => {
  if (event.httpMethod === 'OPTIONS') return { statusCode: 204, headers: CORS };
  if (event.httpMethod === 'GET' && String(event.path || '').endsWith('/ping')) {
    // Sozlamalar tekshiruvi: faqat bor/yo'qligi, qiymatlari ko'rsatilmaydi
    let sa = false;
    try { const j = JSON.parse(process.env.FIREBASE_SERVICE_ACCOUNT || ''); sa = !!(j.client_email && j.private_key); } catch (e) {}
    return out(200, { ok: true, v: 3, config: { firebase: sa, brevo: !!process.env.BREVO_API_KEY, sender: !!process.env.SENDER_EMAIL } });
  }
  if (event.httpMethod !== 'POST') return out(405, { ok: false });
  try {
    const b = JSON.parse(event.body || '{}');
    const p = String(event.path || '');
    if (p.endsWith('/send-otp')) return await sendOtp(b);
    if (p.endsWith('/verify-otp')) return await verifyOtp(b);
    if (p.endsWith('/send-push')) return await sendPush(b);
    return out(404, { ok: false });
  } catch (e) {
    return out(500, { ok: false, error: 'server', detail: String(e && e.message || e).slice(0, 80) });
  }
};
    
