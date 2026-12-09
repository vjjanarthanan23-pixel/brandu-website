// Public endpoint: website forms post new leads here
import { json, clean } from '../../lib/crm.js';

export async function onRequestPost({ request, env, waitUntil }) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: 'Bad request' }, 400); }
  if (d.website_url) return json({ ok: true }); // honeypot: bots fill hidden field
  const name = clean(d.name, 120), phone = clean(d.phone, 30);
  if (!name || !phone) return json({ ok: false, error: 'Name and phone are required' }, 400);
  await env.DB.prepare(
    'INSERT INTO leads (name, business, phone, email, link, service, source, page) VALUES (?, ?, ?, ?, ?, ?, ?, ?)'
  ).bind(name, clean(d.business, 160), phone, clean(d.email, 160), clean(d.link, 300), clean(d.service, 80),
    clean(d.source, 40) || 'website', clean(d.page, 200)).run();
  if (env.TELEGRAM_BOT_TOKEN) {
    const text = [
      '🔔 New BrandU lead',
      `Name: ${name}`,
      d.business ? `Business: ${clean(d.business, 160)}` : null,
      `Phone: ${phone}`,
      d.service ? `Interested in: ${clean(d.service, 80)}` : null,
      d.link ? `Link: ${clean(d.link, 300)}` : null,
      `Page: ${clean(d.page, 200) || '-'}`,
      '',
      'Open CRM: https://brandu.co.in/crm/',
    ].filter((x) => x !== null).join('\n');
    waitUntil((async () => {
      const { results } = await env.DB.prepare('SELECT chat_id FROM alert_chats').all();
      await Promise.all(results.map((c) => fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ chat_id: c.chat_id, text, disable_web_page_preview: true }),
      })));
    })().catch(() => {}));
  }
  return json({ ok: true });
}
