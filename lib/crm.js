// Shared helpers for BrandU CRM functions
export const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', ...headers } });

const enc = new TextEncoder();
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');

async function hmac(secret, msg) {
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return b64url(await crypto.subtle.sign('HMAC', key, enc.encode(msg)));
}

export async function makeSession(env, days = 30) {
  const exp = Date.now() + days * 864e5;
  return `${exp}.${await hmac(env.SESSION_SECRET, String(exp))}`;
}

export async function validSession(env, request) {
  const m = (request.headers.get('Cookie') || '').match(/(?:^|;\s*)bu_s=([^;]+)/);
  if (!m) return false;
  const [exp, sig] = m[1].split('.');
  if (!exp || !sig || Number(exp) < Date.now()) return false;
  const good = await hmac(env.SESSION_SECRET, exp);
  if (good.length !== sig.length) return false;
  let diff = 0; for (let i = 0; i < good.length; i++) diff |= good.charCodeAt(i) ^ sig.charCodeAt(i);
  return diff === 0;
}

export function safeEqual(a = '', b = '') {
  if (a.length !== b.length) return false;
  let diff = 0; for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

export const clean = (v, max = 500) => (v == null ? null : String(v).trim().slice(0, max) || null);
export const STATUSES = ['New', 'Contacted', 'Audit sent', 'Quoted', 'Won', 'Lost'];
