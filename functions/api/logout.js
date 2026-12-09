import { json } from '../../lib/crm.js';
export const onRequestPost = () => json({ ok: true }, 200, { 'Set-Cookie': 'bu_s=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0' });
