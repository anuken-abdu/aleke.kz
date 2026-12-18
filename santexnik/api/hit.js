// Отчёт о посетителях в Telegram и запись в статистику: новый посетитель и клики «Позвонить» / WhatsApp / чат.
// Переменные Vercel: TG_BOT_TOKEN, база Upstash Redis (KV_REST_API_URL, KV_REST_API_TOKEN). Без них часть молча пропускается.
import * as L from "./_stats.js";
import * as D from "./_device.js";
import * as X from "./_extra.js";
const { SITE, SITES, redis, chats, panelBtn } = L;

const BOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp|telegram|vkshare|headless|lighthouse|pingdom|uptime|python|curl|wget/i;
const hits = new Map();
function limited(ip) {
  const now = Date.now(), arr = (hits.get(ip) || []).filter((t) => now - t < 600000);
  arr.push(now); hits.set(ip, arr); if (hits.size > 5000) hits.clear();
  return arr.length > 20;
}
const s = (v, n) => String(v == null ? "" : v).replace(/[<>&]/g, "").slice(0, n);
function source(ref, q, own) {
  if (q.gclid || q.gbraid || q.wbraid) return "Google Реклама";
  if (q.utm_source) return "Метка: " + s(q.utm_source, 40) + (q.utm_campaign ? " / " + s(q.utm_campaign, 40) : "");
  if (q.source === "app") return "Приложение на телефоне";
  if (!ref) return "Прямой заход или закладка";
  let h = ""; try { h = new URL(ref).hostname.replace(/^www\./, ""); } catch (e) { return "Неизвестно"; }
  if (own && h === own) return "Прямой заход или закладка";
  // переход с другого сайта Aleke
  for (const k in SITES) if (h === SITES[k].host) return "Сайт Aleke: " + SITES[k].name;
  if (/google\./.test(h)) return "Поиск Google"; if (/yandex\./.test(h)) return "Поиск Яндекс"; if (/bing\./.test(h)) return "Поиск Bing";
  if (/chatgpt|openai|perplexity|claude|gemini|copilot/.test(h)) return "ИИ-поиск (" + h + ")";
  if (/2gis/.test(h)) return "2ГИС"; if (/instagram/.test(h)) return "Instagram"; if (/olx/.test(h)) return "OLX";
  if (/wa\.me|whatsapp/.test(h)) return "WhatsApp"; if (/t\.me|telegram/.test(h)) return "Telegram";
  return h;
}
const CITY_RU = { Almaty: "Алматы", Astana: "Астана", "Nur-Sultan": "Астана", Shymkent: "Шымкент", Karaganda: "Караганда", Qaraghandy: "Караганда", Pavlodar: "Павлодар", Kostanay: "Костанай", Aktobe: "Актобе", Atyrau: "Атырау", Oral: "Уральск", Uralsk: "Уральск", Aktau: "Актау", Taraz: "Тараз", Semey: "Семей", "Ust-Kamenogorsk": "Усть-Каменогорск", Oskemen: "Усть-Каменогорск", Petropavl: "Петропавловск", Kyzylorda: "Кызылорда", Turkistan: "Туркестан", Taldykorgan: "Талдыкорган", Kaskelen: "Каскелен", Talgar: "Талгар", Esik: "Есик", Issyk: "Есик", Konaev: "Конаев", Kapchagay: "Конаев", Uzynagash: "Узынагаш", Boralday: "Боралдай", Otegen: "Отеген батыр", Kokshetau: "Кокшетау", Moscow: "Москва", Bishkek: "Бишкек", Tashkent: "Ташкент" };
const LABEL = { pv: "Новый посетитель", call: "Нажал «Позвонить»", wa: "Нажал WhatsApp", form: "Отправил заявку в WhatsApp", chat: "Открыл ИИ-чат", app: "Установил приложение" };
function geo(req, k) { const v = parseFloat(req.headers["x-vercel-ip-" + k]); return isFinite(v) ? Math.round(v * 100) / 100 : undefined; }

export default async function handler(req, res) {
  if (L.cors(req, res)) return;
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") { res.status(405).end(); return; }
  const done = () => res.status(204).end();
  const token = process.env.TG_BOT_TOKEN;
  if (!token && !L.hasDB()) return done();
  const ua = String(req.headers["user-agent"] || "");
  if (!ua || BOT.test(ua)) return done();
  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "x";
  if (limited(ip)) return done();
  let b = req.body; if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  b = b || {};
  const t = LABEL[b.t] ? b.t : "pv";
  const q = typeof b.q === "object" && b.q ? b.q : {};
  let city = ""; try { city = decodeURIComponent(req.headers["x-vercel-ip-city"] || ""); } catch (e) {}
  city = CITY_RU[city] || city;
  const where = [city, req.headers["x-vercel-ip-country"] || ""].filter(Boolean).join(", ");
  const OWN = SITES[SITE].host;
  const kind = /iPad|Tablet/.test(ua) || (/Android/.test(ua) && !/Mobile/.test(ua)) ? "Планшет" : /Mobi|iPhone|Android/.test(ua) ? "Телефон" : "Компьютер";
  const mdl = D.model(ua, b);
  const time = new Date().toLocaleString("ru-RU", { timeZone: "Asia/Almaty", hour: "2-digit", minute: "2-digit", day: "2-digit", month: "2-digit" });
  const srcName = source(b.r, q, OWN), isAd = srcName === "Google Реклама";
  const aip = s(ip === "x" ? "" : ip, 45);
  const today = L.day(0), ttl = 60 * 60 * 24 * 400, S = SITE + ":";
  let adN = 0, banned = false;
  if (aip && L.hasDB()) {
    const rr = await redis(isAd ? [["SISMEMBER", "ban", aip], ["INCR", "adip:" + today + ":" + aip], ["EXPIRE", "adip:" + today + ":" + aip, 172800]] : [["SISMEMBER", "ban", aip]]);
    if (rr) { banned = +rr[0] === 1; adN = isAd ? +rr[1] || 0 : 0; }
  }
  const lines = [
    `<b>${LABEL[t]}</b> — ${s(SITES[SITE].name, 40)}`,
    `Устройство: ${kind}`,
    `Модель: ${s(mdl, 80)}`,
    `Система: ${s([D.osVer(ua, b.ov), D.browser(ua)].filter(Boolean).join(", "), 60)}`,
    where ? `Откуда: ${s(where, 60)}` : "",
    `Источник: ${s(srcName, 90)}`,
    `Страница: ${s(SITES[SITE].host + (b.p || "/"), 140)}`,
    b.n > 1 ? `Заходит уже ${Math.min(+b.n || 0, 999)}-й раз` : (t === "pv" ? "Первый визит" : ""),
    b.d ? `На сайте: ${Math.round(Math.min(+b.d || 0, 7200) / 6) / 10} мин` : "",
    `Время: ${time}`,
    aip ? `IP: <code>${aip}</code>` + (adN > 1 ? `, переходов с рекламы сегодня: ${adN}` : "") : "",
    isAd && adN >= 3 && t === "pv" ? "<b>Похоже на скликивание</b>: много переходов с рекламы с одного IP" : "",
    banned ? "Этот IP уже в списке блокировки" : "",
  ].filter(Boolean);
  const jobs = [];
  if (L.hasDB()) {
    const src = srcName.replace(/^Метка: .*/, "Рекламная метка");
    const cmds = [["HINCRBY", S + "d:" + today, t, 1], ["EXPIRE", S + "d:" + today, ttl]];
    if (t === "pv") {
      for (const [k, v] of [["dev", kind], ["os", s(mdl, 60)], ["src", s(src, 60)], ["city", s(city || "Неизвестно", 40)], ["page", s(b.p || "/", 100)]])
        cmds.push(["HINCRBY", S + k + ":" + today, v, 1], ["EXPIRE", S + k + ":" + today, ttl]);
      if (+b.n > 1) cmds.push(["HINCRBY", S + "d:" + today, "ret", 1]);
    }
    cmds.push(["LPUSH", "ev", JSON.stringify({ s: SITE, t, ts: Date.now(), dev: s(mdl + ", " + D.browser(ua), 90), city: s(where, 50), src: s(srcName, 80), p: s(b.p || "/", 100), n: Math.min(+b.n || 1, 999), la: geo(req, "latitude"), lo: geo(req, "longitude") })], ["LTRIM", "ev", 0, 599]);
    jobs.push(redis(cmds));
  }
  const list = token ? await chats(SITE) : [];
  for (const chat of list) jobs.push(L.tg("sendMessage", {
    chat_id: chat, text: lines.join("\n"), parse_mode: "HTML", disable_web_page_preview: true, disable_notification: t === "pv" || t === "chat",
    reply_markup: { inline_keyboard: [...(aip && !banned ? [[{ text: "Заблокировать IP в рекламе", callback_data: "ban:" + aip }]] : []), [panelBtn(chat)]] },
  }));
  await Promise.all(jobs);
  if (L.hasDB() && (t === "call" || t === "wa" || t === "form")) {
    // достижения и рекорды считаются по каждому сайту отдельно
    const scoped = { day: L.day, tg: L.tg, chats: () => chats(SITE), redis: (cmds) => redis(cmds.map((c) => [c[0], S + c[1], ...c.slice(2)])) };
    try { await X.achieve(scoped, SITES[SITE].name + " (" + SITES[SITE].host + ")", L.PANEL); } catch (e) {}
  }
  done();
}
