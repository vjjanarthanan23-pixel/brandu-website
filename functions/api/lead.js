// Public endpoint: website forms post new leads here
import { json, clean } from '../../lib/crm.js';

export async function onRequestPost({ request, env }) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: 'Bad request' }, 400); }
  if (d.website_url) return json({ ok: true }); // honeypot: bots fill hidden field
  const name = clean(d.name, 120), phone = clean(d.phone, 30);
  if (!name || !phone) return json({ ok: false, error: 'Name and phone are required' }, 400);
  await env.DB.prepare(
    'INSERT INTO leads (name, business, phone, email, link, service, source, page) VALUES (?, ?, ?, ?, ?, ?, ?, ?)'
  ).bind(name, clean(d.business, 160), phone, clean(d.email, 160), clean(d.link, 300), clean(d.service, 80),
    clean(d.source, 40) || 'website', clean(d.page, 200)).run();
  return json({ ok: true });
}
