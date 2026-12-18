// Данные для панели статистики. ?site=all|santexnik|elektrik|perevozki|main, ?days=1..90, ?live=1 — радар.
// Пароль — переменная STATS_PASSWORD (или вход из Telegram), база — Upstash Redis.
import crypto from "node:crypto";
import { redis, chats, cors, hasDB, SITES, KEYS } from "./_stats.js";
import { tgUser } from "./_extra.js";
const tries = new Map();
function eq(a, b) { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); }
function days(n) {
  const out = [], now = Date.now();
  for (let i = n - 1; i >= 0; i--) out.push(new Date(now - i * 864e5).toLocaleDateString("sv-SE", { timeZone: "Asia/Almaty" }));
  return out;
}
const obj = (a) => { const o = {}; if (Array.isArray(a)) for (let i = 0; i < a.length; i += 2) o[a[i]] = +a[i + 1] || 0; else if (a) for (const k in a) o[k] = +a[k] || 0; return o; };
const parse = (x) => { try { return JSON.parse(x); } catch (e) { return null; } };
const F = ["pv", "call", "wa", "form", "chat", "lead", "app", "ret"];

export default async function handler(req, res) {
  if (cors(req, res)) return;
  res.setHeader("Cache-Control", "no-store"); res.setHeader("X-Robots-Tag", "noindex");
  const PASS = process.env.STATS_PASSWORD;
  if (!PASS) { res.status(503).json({ error: "no_password" }); return; }
  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "x";
  const tr = (tries.get(ip) || []).filter((t) => Date.now() - t < 900000);
  if (tr.length >= 10) { res.status(429).json({ error: "rate" }); return; }
  const given = req.headers["x-stats-key"] || "";
  const tgu = req.headers["x-tg-init"] ? tgUser(req.headers["x-tg-init"]) : null;
  const viaTg = tgu && (await chats()).includes(tgu);
  if (!viaTg && !eq(given, PASS)) { tr.push(Date.now()); tries.set(ip, tr); res.status(401).json({ error: "auth" }); return; }
  if (!hasDB()) { res.status(503).json({ error: "no_db" }); return; }
  const q = req.query || {};
  const site = SITES[q.site] ? q.site : "all";
  const sel = site === "all" ? KEYS : [site];
  const mine = (e) => e && (site === "all" || e.s === site);

  if (q.live) {
    const r = await redis([["LRANGE", "ev", 0, 399]]);
    if (!r) { res.status(502).json({ error: "db" }); return; }
    const ev = (r[0] || []).map(parse).filter((e) => mine(e) && Date.now() - e.ts < 864e5);
    const online = ev.filter((e) => Date.now() - e.ts < 5 * 60000).length;
    res.status(200).json({ ev, online, now: Date.now() }); return;
  }
  const n = Math.max(1, Math.min(90, parseInt(q.days || "7", 10) || 7));
  const ds = days(n), cmds = [];
  for (const s of sel) for (const d of ds) cmds.push(["HGETALL", s + ":d:" + d]);
  const TOPS = ["dev", "os", "src", "city", "page"];
  for (const k of TOPS) for (const s of sel) for (const d of ds) cmds.push(["HGETALL", s + ":" + k + ":" + d]);
  cmds.push(["LRANGE", "ev", 0, 399]);
  try {
    const raw = await redis(cmds);
    if (!raw) throw new Error("db");
    let i = 0;
    const daily = ds.map((d) => ({ d })), bySite = {};
    for (const s of sel) {
      bySite[s] = {};
      ds.forEach((d, j) => { const o = obj(raw[i++]); for (const k in o) { daily[j][k] = (daily[j][k] || 0) + o[k]; bySite[s][k] = (bySite[s][k] || 0) + o[k]; } });
    }
    const top = {};
    for (const k of TOPS) {
      const sum = {};
      for (const s of sel) for (let j = 0; j < ds.length; j++) {
        const o = obj(raw[i++]);
        // в общем виде страницы подписываем сайтом: «/» есть у каждого сайта
        for (const key in o) { const kk = k === "page" && site === "all" ? s + "|" + key : key; sum[kk] = (sum[kk] || 0) + o[key]; }
      }
      top[k] = Object.entries(sum).sort((a, b) => b[1] - a[1]).slice(0, 12);
    }
    const ev = ((raw[i]) || []).map(parse).filter(mine).slice(0, 60);
    const tot = {}; for (const r2 of daily) for (const k of F) tot[k] = (tot[k] || 0) + (r2[k] || 0);
    res.status(200).json({ site, days: n, daily, top, tot, bySite, ev });
  } catch (e) { res.status(502).json({ error: "db" }); }
}
