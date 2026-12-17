// Чат Aleke: бесплатно. Если задан GROQ_API_KEY или GEMINI_API_KEY (бесплатные ключи без карты) — отвечает ИИ,
// иначе и при исчерпании лимита — встроенный консультант (_bot.js). Заявки при наличии TG_BOT_TOKEN + TG_CHAT_ID дублируются в Telegram.
import { KB } from './_kb.js';
import { localReply } from './_bot.js';

const hits = new Map();
function allowed(o) {
  if (!o) return false;
  try { const h = new URL(o).hostname; return h.endsWith('aleke.kz') || h.endsWith('.vercel.app') || h === 'localhost' || h === '127.0.0.1'; } catch { return false; }
}
function limited(ip) {
  const now = Date.now(), arr = (hits.get(ip) || []).filter((t) => now - t < 600000);
  arr.push(now); hits.set(ip, arr); if (hits.size > 5000) hits.clear();
  return arr.length > 40;
}

function providers() {
  const l = [];
  if (process.env.GROQ_API_KEY) for (const m of (process.env.GROQ_MODEL || 'openai/gpt-oss-120b,llama-3.3-70b-versatile').split(','))
    l.push({ url: 'https://api.groq.com/openai/v1/chat/completions', key: process.env.GROQ_API_KEY, model: m.trim(), extra: m.includes('gpt-oss') ? { reasoning_effort: 'low' } : {} });
  if (process.env.GEMINI_API_KEY)
    l.push({ url: 'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions', key: process.env.GEMINI_API_KEY, model: process.env.GEMINI_MODEL || 'gemini-flash-lite-latest', extra: {} });
  return l;
}

function system(page) {
  const svc = KB.services.map((s) => `- [[svc:${s.slug}]] ${s.name}: ${s.intro} Работы: ${s.works.join(', ')}. Страница: ${KB.url}${s.url}`).join('\n');
  const faq = KB.faq.map(([q, a]) => `- ${q} ${a}`).join('\n');
  return `Ты — консультант сайта ${KB.url} (${KB.brand}, Алматы). ${KB.about}
Телефон и WhatsApp: ${KB.phone}. Районы выезда: ${KB.districts.map((d) => d[0]).join(', ')}.
Услуги:
${svc}
Вопросы и ответы:
${faq}
Соседние сайты Aleke (тот же телефон): ${KB.other.map((o) => `${o.name} — ${o.url}`).join('; ')}.
Клиент сейчас на странице ${page}.

Правила: отвечай на языке клиента, коротко (1–4 предложения), без markdown-заголовков и эмодзи. Помогай разобраться с проблемой и давай безопасные советы (при протечке — перекрыть воду; при запахе гари или искрах — отключить линию в щитке). Не называй цены, сроки, график работы, гарантии и способы оплаты — их нет на сайте: говори, что мастер назовёт до начала работ. Не выдумывай ничего сверх данных выше.
Когда называешь подходящие услуги, в конце ответа ставь метки [[svc:slug]] (до 3, каждая с новой строки). Когда известны услуга и район/адрес или время, добавь в самом конце блок <lead>Здравствуйте! Заявка с сайта: [услуга], [район или адрес], [когда], [описание]</lead> — клиент увидит кнопку отправки в WhatsApp. Не упоминай этот тег. Вопросы не по теме вежливо возвращай к задаче клиента.`;
}

async function tg(lead) {
  const t = process.env.TG_BOT_TOKEN, c = process.env.TG_CHAT_ID;
  if (!t || !c) return;
  try {
    await fetch(`https://api.telegram.org/bot${t}/sendMessage`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: AbortSignal.timeout(4000),
      body: JSON.stringify({ chat_id: c, text: `Заявка из чата ${KB.url.replace('https://', '')}\n\n${lead}` }) });
  } catch (e) { console.warn('tg', e.message); }
}

export async function POST(request) {
  if (!allowed(request.headers.get('origin'))) return new Response('forbidden', { status: 403 });
  const ip = (request.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'x';
  if (limited(ip)) return new Response('too many requests', { status: 429 });
  let body; try { body = await request.json(); } catch { return new Response('bad json', { status: 400 }); }
  const page = typeof body.page === 'string' ? body.page.slice(0, 120) : '/';
  const msgs = (Array.isArray(body.messages) ? body.messages : []).slice(-16)
    .filter((m) => m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string' && m.content.trim())
    .map((m) => ({ role: m.role, content: m.content.slice(0, 1500) }));
  if (!msgs.length || msgs[msgs.length - 1].role !== 'user') return new Response('no message', { status: 400 });
  const headers = { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' };

  let up = null;
  for (const p of providers()) {
    try {
      const r = await fetch(p.url, { method: 'POST', signal: AbortSignal.timeout(15000), headers: { Authorization: `Bearer ${p.key}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({ model: p.model, stream: true, max_tokens: 800, temperature: 0.4, ...p.extra, messages: [{ role: 'system', content: system(page) }, ...msgs] }) });
      if (r.ok && r.body) { up = r; break; }
      console.warn('ai', p.model, r.status);
    } catch (e) { console.warn('ai', p.model, e.message); }
  }
  if (!up) {
    const text = localReply({ page, messages: msgs });
    const m = text.match(/<lead>([\s\S]*?)<\/lead>/); if (m) await tg(m[1]);
    return new Response(text, { headers });
  }
  const enc = new TextEncoder();
  const stream = new ReadableStream({
    async start(ctl) {
      const rd = up.body.getReader(), dec = new TextDecoder(); let buf = '', full = '';
      try {
        for (;;) {
          const { done, value } = await rd.read(); if (done) break;
          buf += dec.decode(value, { stream: true }); let i;
          while ((i = buf.indexOf('\n')) > -1) {
            const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
            if (!line.startsWith('data:')) continue; const d = line.slice(5).trim(); if (d === '[DONE]') continue;
            try { const x = JSON.parse(d).choices?.[0]?.delta?.content; if (x) { full += x; ctl.enqueue(enc.encode(x)); } } catch {}
          }
        }
        if (!full.trim()) { full = localReply({ page, messages: msgs }); ctl.enqueue(enc.encode(full)); }
        const m = full.match(/<lead>([\s\S]*?)<\/lead>/); if (m) await tg(m[1]);
      } catch (e) { console.error(e.message); } finally { ctl.close(); }
    },
  });
  return new Response(stream, { headers });
}
