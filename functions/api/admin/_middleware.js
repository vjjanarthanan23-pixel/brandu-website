import { json, validSession } from '../../../lib/crm.js';
export async function onRequest(ctx) {
  if (!(await validSession(ctx.env, ctx.request))) return json({ ok: false, error: 'Not signed in' }, 401);
  return ctx.next();
}
