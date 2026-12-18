// Отчёты Aleke: общая база Upstash Redis для всех сайтов и список чатов Telegram, куда идут отчёты.
// Один бот на все сайты: в каждом событии указан сайт, а каждый чат может отключить уведомления по отдельным сайтам.
import { SITE } from "./_site.js";

const KVU = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const KVT = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const hasDB = () => Boolean(KVU && KVT);
// своя приставка ключей: базу можно делить с другими проектами, данные не смешиваются
const P = process.env.STATS_PREFIX || "al:";

const SITES = {
  santexnik: { name: "Сантехник", short: "Сантехник", host: "santexnik.aleke.kz" },
  elektrik: { name: "Электрик", short: "Электрик", host: "elektrik.aleke.kz" },
  perevozki: { name: "Сыпучие материалы", short: "Материалы", host: "perevozki.aleke.kz" },
  main: { name: "aleke.kz", short: "aleke.kz", host: "aleke.kz" },
};
const KEYS = Object.keys(SITES);
// панель и вебхук бота живут на сайте сантехника, пока aleke.kz не подключён к Vercel
const BASE = (process.env.STATS_BASE || "https://santexnik.aleke.kz").replace(/\/$/, "");
const PANEL = BASE + "/stats/";

async function redis(cmds) {
  if (!hasDB()) return null;
  try {
    const r = await fetch(KVU.replace(/\/$/, "") + "/pipeline", {
      method: "POST", headers: { Authorization: "Bearer " + KVT, "content-type": "application/json" },
      body: JSON.stringify(cmds.map((c) => [c[0], P + c[1], ...c.slice(2)])),
    });
    if (!r.ok) return null;
    return (await r.json()).map((x) => x.result);
  } catch (e) { return null; }
}

// Чаты-получатели: TG_CHAT_ID (через запятую) + чаты, подтвердившие пароль в боте.
// site — оставить только тех, кто не отключил уведомления этого сайта.
const mem = new Set();
async function chats(site) {
  const out = new Set(mem);
  String(process.env.TG_CHAT_ID || "").split(",").map((x) => x.trim()).filter(Boolean).forEach((x) => out.add(x));
  const r = await redis([["SMEMBERS", "tgchats"], ["HGETALL", "mute"]]);
  let mute = {};
  if (r) {
    (Array.isArray(r[0]) ? r[0] : []).forEach((x) => out.add(String(x)));
    const a = r[1];
    if (Array.isArray(a)) for (let i = 0; i < a.length; i += 2) mute[a[i]] = String(a[i + 1] || "");
    else if (a) mute = a;
  }
  const list = [...out];
  if (!site) return list;
  return list.filter((c) => !String(mute[c] || "").split(",").includes(site));
}
async function muted(chat) {
  const r = await redis([["HGET", "mute", String(chat)]]);
  return String((r && r[0]) || "").split(",").filter((k) => SITES[k]);
}
async function setMuted(chat, list) {
  const v = list.filter((k) => SITES[k]).join(",");
  await redis(v ? [["HSET", "mute", String(chat), v]] : [["HDEL", "mute", String(chat)]]);
}
async function addChat(id) { mem.add(String(id)); await redis([["SADD", "tgchats", String(id)]]); }
async function delChat(id) { mem.delete(String(id)); await redis([["SREM", "tgchats", String(id)], ["HDEL", "mute", String(id)]]); }

function tg(method, body) {
  if (!process.env.TG_BOT_TOKEN) return Promise.resolve({ ok: false });
  return fetch(`https://api.telegram.org/bot${process.env.TG_BOT_TOKEN}/${method}`, {
    method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body),
  }).then((r) => r.json()).catch(() => ({ ok: false }));
}

const day = (offset = 0) => new Date(Date.now() - offset * 864e5).toLocaleDateString("sv-SE", { timeZone: "Asia/Almaty" });

// панель на одном поддомене читает данные этого же сайта; запросы с других сайтов Aleke тоже разрешены
function cors(req, res) {
  const o = req.headers.origin || "";
  let ok = false; try { const h = new URL(o).hostname; ok = h === "aleke.kz" || h.endsWith(".aleke.kz"); } catch (e) {}
  if (ok) { res.setHeader("Access-Control-Allow-Origin", o); res.setHeader("Vary", "Origin"); }
  res.setHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "content-type, x-stats-key, x-tg-init");
  res.setHeader("Access-Control-Max-Age", "86400");
  if (req.method === "OPTIONS") { res.status(204).end(); return true; }
  return false;
}

// клавиатура под уведомлением: в личном чате панель открывается прямо в Telegram
const panelBtn = (chat) => (+chat > 0 ? { text: "Панель статистики", web_app: { url: PANEL } } : { text: "Панель статистики", url: PANEL });

export { SITE, SITES, KEYS, PANEL, BASE, cors, hasDB, redis, chats, muted, setMuted, addChat, delChat, tg, day, panelBtn };
