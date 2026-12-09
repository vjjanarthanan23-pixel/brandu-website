import { json, makeSession, safeEqual } from '../../lib/crm.js';

export async function onRequestPost({ request, env }) {
  let d; try { d = await request.json(); } catch { return json({ ok: false }, 400); }
  if (!env.CRM_PASSWORD || !safeEqual(String(d.password || ''), env.CRM_PASSWORD)) {
    await new Promise((r) => setTimeout(r, 800));
    return json({ ok: false, error: 'Wrong password' }, 401);
  }
  const token = await makeSession(env);
  return json({ ok: true }, 200, { 'Set-Cookie': `bu_s=${token}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=2592000` });
}
