import { json, clean, STATUSES } from '../../../lib/crm.js';

export async function onRequestGet({ env }) {
  const { results } = await env.DB.prepare('SELECT * FROM leads ORDER BY created_at DESC LIMIT 1000').all();
  return json({ ok: true, leads: results, statuses: STATUSES });
}

export async function onRequestPost({ request, env }) {
  const d = await request.json();
  const name = clean(d.name, 120);
  if (!name) return json({ ok: false, error: 'Name is required' }, 400);
  const status = STATUSES.includes(d.status) ? d.status : 'New';
  const r = await env.DB.prepare(
    'INSERT INTO leads (name, business, phone, email, link, service, source, status, value, next_followup, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id'
  ).bind(name, clean(d.business, 160), clean(d.phone, 30), clean(d.email, 160), clean(d.link, 300), clean(d.service, 80),
    clean(d.source, 40) || 'manual', status, d.value ? Number(d.value) || null : null, clean(d.next_followup, 10), clean(d.notes, 4000)).first();
  return json({ ok: true, id: r.id });
}
