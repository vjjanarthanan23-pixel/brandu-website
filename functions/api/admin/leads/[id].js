import { json, clean, STATUSES } from '../../../../lib/crm.js';

const FIELDS = { name: 120, business: 160, phone: 30, email: 160, link: 300, service: 80, source: 40, next_followup: 10, notes: 4000 };

export async function onRequestPatch({ request, env, params }) {
  const id = Number(params.id); if (!id) return json({ ok: false }, 400);
  const d = await request.json();
  const sets = [], vals = [];
  for (const [k, max] of Object.entries(FIELDS)) if (k in d) { sets.push(`${k} = ?`); vals.push(clean(d[k], max)); }
  if ('status' in d) { if (!STATUSES.includes(d.status)) return json({ ok: false, error: 'Bad status' }, 400); sets.push('status = ?'); vals.push(d.status); }
  if ('value' in d) { sets.push('value = ?'); vals.push(d.value === '' || d.value == null ? null : Number(d.value) || null); }
  if (!sets.length) return json({ ok: true });
  sets.push("updated_at = datetime('now')");
  await env.DB.prepare(`UPDATE leads SET ${sets.join(', ')} WHERE id = ?`).bind(...vals, id).run();
  return json({ ok: true });
}

export async function onRequestDelete({ env, params }) {
  const id = Number(params.id); if (!id) return json({ ok: false }, 400);
  await env.DB.prepare('DELETE FROM leads WHERE id = ?').bind(id).run();
  return json({ ok: true });
}
