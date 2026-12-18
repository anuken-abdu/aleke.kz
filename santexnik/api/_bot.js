// Встроенный консультант Aleke: бесплатно, без внешнего ИИ. Общий движок для трёх ниш (сантехник, электрик, сыпучие материалы).
// Факты только из KB (контент сайта). Цены, график и гарантии не выдумывает — отправляет к мастеру.
import { KB } from './_kb.js';

const CY = (s) => s.replace(/\\w/g, '[а-яёa-z0-9]');
const R = (s) => new RegExp(CY(s), 'i');
const RX = {
  hello: /^(привет|здравств|добр(ый|ое|ого)|салем|сәлем|ассалау|hello|hi\b)/i,
  thanks: /спасибо|благодар|рахмет|thank/i,
  bye: /до свидания|пока\b|сау бол/i,
  price: /цен|стоит|стоим|сколько|прайс|почем|почём|расценк|баға|қанша/i,
  urgent: /срочно|сейчас|быстро|сегодня|аварий|ночью|немедленно|шұғыл|қазір/i,
  hours: /график|часы работ|режим работ|выходн|праздн|круглосуточ|24\/?7/i,
  materials: /материал|запчаст|детал|купить сам|свои материал|комплектующ/i,
  guarantee: /гарант/i,
  pay: /оплат|kaspi|каспи|налич|картой|перевод|безнал/i,
  contact: /телефон|номер|контакт|whatsapp|ватсап|позвон|связат/i,
  where: /район|адрес|куда|где вы|выезжаете|выезд|приедете|доставляете|за город|пригород|област/i,
  addr: /(ул\.?|улиц|мкр|микрорайон|пр\.?|проспект|дом\s*\d|кв\.?\s*\d|\d+\s*мкр|жк\b|жилой комплекс|\bд\.\s*\d)/i,
  date: /\d{1,2}[./]\d{1,2}|\d{1,2}:\d{2}|сегодня|завтра|послезавтра|утром|вечером|днём|днем|в (понедельник|вторник|среду|четверг|пятницу|субботу|воскресенье)|бүгін|ертең|(^|\s)(в|к)\s*\d{1,2}(:\d{2})?\s*(час|ч\b|утра|вечера|дня|ночи|$)/i,
  phone: /(\+?7|8)[\s(-]*7\d{2}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}/,
  leak: /теч[её]т|течь|протеч|потоп|затопил|прорвал|лопнул|хлещет/i,
  gas: /пахнет газ|запах газа|утечк[а-яё]* газа|газ[а-яё]* пахнет/i,
  burn: /пахнет гор|запах гар|искрит|дым|горит|плавит|бь[её]т ток|ударило током/i,
  volume: /объ[её]м|рассчит|посчит|сколько (нужно|надо|кубов|тонн|машин)|куб|тонн|м3|м³/i,
};
const OTHER = {
  santexnik: /сантехник|засор|утечк[а-яё]* вод|кот[её]л|стояк|размороз|тепловизор|унитаз|смесител|бойлер|водонагрев|канализац|труб[аыу]|раковин|протеч/i,
  elektrik: /электрик|розетк|проводк|выключател|автомат(?!ически)|люстр|щиток|электрощит|свет(?!лый)|узо\b/i,
  perevozki: /песок|песк|щеб[её]н|щебн|отсев|пгс|гравий|керамзит|чернозем|чернозём|грунт|глин|самосвал|сыпуч/i,
};
const DIST = KB.districts.map(([n, loc]) => [n, loc, R(n.slice(0, 6).toLowerCase())]);

const svcBy = (slug) => KB.services.find((s) => s.slug === slug);
const lc = (s) => (s.slice(0, 2) === s.slice(0, 2).toUpperCase() ? s : s.charAt(0).toLowerCase() + s.slice(1));
const num = (s) => parseFloat(String(s).replace(',', '.'));
const f1 = (v) => (Math.round(v * 10) / 10).toLocaleString('ru-RU');

// подходящие услуги: сначала те, к которым подходит больше слов из вопроса
function matchServices(text) {
  return KB.services.map((s, i) => [s.slug, s.keys ? (text.match(new RegExp(CY(s.keys), 'gi')) || []).length : 0, i])
    .filter((x) => x[1] > 0).sort((a, b) => b[1] - a[1] || a[2] - b[2]).map((x) => x[0]);
}

// расчёт объёма для сыпучих: площадь × толщина, кубы → тонны
function calc(text, slug) {
  const s = svcBy(slug) || {};
  const dens = s.density || 1.5;
  let area = 0, thick = 0;
  const a = text.match(/(\d+(?:[.,]\d+)?)\s*(м2|м²|кв\.?\s*м|квадрат|метров кв)/i); if (a) area = num(a[1]);
  const so = text.match(/(\d+(?:[.,]\d+)?)\s*(сот(ок|ки|ка))/i); if (so) area = num(so[1]) * 100;
  const ab = text.match(/(\d+(?:[.,]\d+)?)\s*(?:на|x|х|×|\*)\s*(\d+(?:[.,]\d+)?)\s*(м\b|метр)/i); if (!area && ab) area = num(ab[1]) * num(ab[2]);
  const t = text.match(/(\d+(?:[.,]\d+)?)\s*(см|сантим)/i); if (t) thick = num(t[1]) / 100;
  if (area && thick) {
    const m3 = area * thick, m3z = m3 * 1.15;
    return `Расчёт: ${f1(area)} м² × ${f1(thick * 100)} см = ${f1(m3)} м³, с запасом на уплотнение около ${f1(m3z)} м³ — это примерно ${f1(m3z * dens)} т${s.name ? ' (' + lc(s.name) + ')' : ''}. Точный объём подтвердим по телефону.`;
  }
  const m = text.match(/(\d+(?:[.,]\d+)?)\s*(куб|м3|м³)/i);
  if (m) return `${f1(num(m[1]))} м³ — это примерно ${f1(num(m[1]) * dens)} т${s.name ? ' (' + lc(s.name) + ')' : ''}.`;
  const tn = text.match(/(\d+(?:[.,]\d+)?)\s*(тонн|т\b)/i);
  if (tn) return `${f1(num(tn[1]))} т — это примерно ${f1(num(tn[1]) / dens)} м³${s.name ? ' (' + lc(s.name) + ')' : ''}.`;
  return '';
}

export function localReply({ page, messages }) {
  const users = messages.filter((m) => m.role === 'user').map((m) => m.content);
  const last = users[users.length - 1] || '';
  const all = users.join('\n');
  const isMat = KB.key === 'perevozki';
  const is = (k, t = last) => RX[k].test(t);
  const parts = [];
  const add = (s) => { if (s && !parts.includes(s)) parts.push(s); };

  if (is('thanks') && last.length < 40) return 'Пожалуйста! Если понадобится, звоните или пишите: ' + KB.phone + '.';
  if (is('bye') && last.length < 30) return 'Всего доброго! Будем рады помочь.';
  if (is('hello') && last.trim().length < 25 && users.length === 1) {
    return isMat ? 'Здравствуйте! Какой материал нужен, сколько и куда привезти? Могу посчитать объём по площади и толщине слоя.'
                 : `Здравствуйте! Что случилось и в каком районе Алматы? Подскажу и передам заявку ${KB.who === 'электрик' ? 'электрику' : 'мастеру'}.`;
  }

  // другая ниша — отправляем на соседний сайт Aleke
  for (const o of KB.other) {
    if (OTHER[o.key] && OTHER[o.key].test(last) && !matchServices(last).length) {
      return `Это к нашим коллегам: ${lc(o.name)} — ${o.url}. Там тот же номер: ${KB.phone}.\n[[svc:]]`.replace('\n[[svc:]]', '');
    }
  }

  const now = matchServices(last);
  const before = now.length ? now : matchServices(all);
  const pageSvc = KB.services.find((s) => page && page.includes(s.url));
  let focus = now.length ? now : pageSvc ? [pageSvc.slug] : [];
  if (is('leak') && focus.includes('ustranenie-protechek')) focus = ['ustranenie-protechek'];
  if (is('burn') && focus.includes('poisk-neispravnostey')) focus = ['poisk-neispravnostey', ...focus.filter((x) => x !== 'poisk-neispravnostey')];
  const dist = DIST.find(([, , rx]) => rx.test(all));

  // безопасность: срочные ситуации
  if (!isMat && is('leak')) add('Сначала перекройте вентиль на вводе воды в квартиру, при угрозе проводке отключите электричество в щитке и предупредите соседей снизу. Мастер заменит повреждённый участок.');
  if (is('gas')) return 'Если пахнет газом: не включайте и не выключайте свет и приборы, не пользуйтесь огнём, перекройте газовый кран, откройте окна, выйдите из помещения и звоните в аварийную газовую службу 104. Котёл после этого можем осмотреть и отремонтировать: ' + KB.phone + '.';
  if (!isMat && is('burn')) add('Сразу отключите эту линию или всю квартиру в щитке и не пользуйтесь розеткой или прибором до приезда электрика. При открытом огне звоните 101 или 112.');

  // услуги / материалы
  focus.slice(0, 2).forEach((slug, i) => {
    const s = svcBy(slug);
    if (i === 0) add(`${s.name}: ${lc(s.intro)}`);
    // если вопрос похож на вопрос из FAQ услуги — добавим ответ
    const q = s.faq.find(([qq]) => qq.toLowerCase().split(/\s+/).filter((w) => w.length > 4 && last.toLowerCase().includes(w.slice(0, 5))).length >= 2);
    if (q) add(q[1]);
  });

  if (isMat && (is('volume') || /\d/.test(last))) add(calc(last, (focus[0] || before[0])));
  if (is('price')) add(isMat ? 'Цена зависит от материала, объёма и адреса доставки — назовём сразу по телефону или в WhatsApp ' + KB.phone + '.'
                             : 'Стоимость зависит от объёма работ. Назовём цену до начала работ: опишите задачу или пришлите фото в WhatsApp ' + KB.phone + '.');
  if (is('urgent')) add(isMat ? 'Позвоните — скажем, когда самосвал сможет быть у вас.' : 'Позвоните — сразу скажем, когда мастер сможет приехать.');
  if (is('hours')) add('График и ближайшее время уточняйте по телефону ' + KB.phone + '.');
  if (!isMat && is('materials')) add('Материалы можно купить самостоятельно или договориться, чтобы мастер привёз нужные детали.');
  if (is('guarantee')) add('Условия гарантии уточните у мастера при вызове.');
  if (is('pay')) add('Способ оплаты уточните при вызове.');
  if (is('contact')) add(`Телефон и WhatsApp: ${KB.phone}.`);
  if (is('where') || dist) add(dist ? `${isMat ? 'Доставляем' : 'Выезжаем'} в ${dist[0]} район Алматы.` : `${isMat ? 'Доставляем' : 'Выезжаем'} во все районы Алматы. За город — уточняйте по телефону.`);

  // ничего не поняли — предложим популярное
  let cards = focus.slice(0, 3);
  if (!parts.length) {
    cards = KB.services.slice(0, 3).map((s) => s.slug);
    return (isMat ? 'Подскажу по материалам: песок, щебень, отсев, ПГС, гравий, керамзит, чернозём, грунт. Напишите, что нужно, объём и адрес — или позвоните ' + KB.phone + '.'
                  : `Опишите, что нужно сделать, — подскажу и передам заявку. Или позвоните ${KB.phone}.`) + '\n' + cards.map((s) => `[[svc:${s}]]`).join('\n');
  }

  // заявка: знаем услугу и место/время/телефон
  const known = before.length || pageSvc;
  const hasPlace = dist || is('addr', all);
  const hasWhen = is('date', all) || is('urgent', all);
  let lead = '';
  if (known && (hasPlace || hasWhen || is('phone', all))) {
    const names = (now.length ? focus : before.length ? before : [pageSvc.slug]).slice(0, 2).map((s) => lc(svcBy(s).name)).join(', ');
    lead = `<lead>Здравствуйте! Заявка с сайта ${KB.url.replace('https://', '')}: ${names}. ${users.slice(-4).join('; ').replace(/\s+/g, ' ').slice(0, 400)}</lead>`;
    add('Нажмите кнопку ниже — заявка с вашим описанием уйдёт в WhatsApp, ' + (isMat ? 'мы подтвердим цену и время доставки.' : 'мастер подтвердит цену и время.'));
  } else if (known && !hasPlace) {
    add(isMat ? 'Куда привезти и какой объём нужен?' : 'В каком районе или по какому адресу нужен ' + (KB.who === 'электрик' ? 'электрик' : 'мастер') + ' и когда удобно?');
  } else if (!known) {
    add(isMat ? 'Какой материал нужен?' : 'Опишите, что именно нужно сделать?');
  }

  return parts.join(' ') + (cards.length ? '\n' + cards.map((s) => `[[svc:${s}]]`).join('\n') : '') + (lead ? '\n' + lead : '');
}
