import { json, clean } from '../../../lib/crm.js';

const tg = (env, method, body) => fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
  method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body || {}),
}).then((r) => r.json());

// GET: connected chats + people who messaged the bot recently (so they can be connected)
export async function onRequestGet({ env }) {
  if (!env.TELEGRAM_BOT_TOKEN) return json({ ok: false, error: 'Telegram bot is not set up' }, 400);
  const { results: connected } = await env.DB.prepare('SELECT chat_id, name, added_at FROM alert_chats ORDER BY added_at').all();
  const upd = await tg(env, 'getUpdates', { limit: 100 });
  const seen = {};
  for (const u of upd.result || []) {
    const c = (u.message || {}).chat;
    if (c && c.type === 'private') seen[c.id] = [c.first_name, c.last_name].filter(Boolean).join(' ') || c.username || 'Telegram user';
  }
  const ids = new Set(connected.map((c) => c.chat_id));
  const waiting = Object.entries(seen).filter(([id]) => !ids.has(id)).map(([chat_id, name]) => ({ chat_id, name }));
  return json({ ok: true, connected, waiting });
}

// POST {chat_id, name}: connect a chat and send a test message
export async function onRequestPost({ request, env }) {
  const d = await request.json();
  const chat_id = clean(d.chat_id, 40);
  if (!chat_id || !/^-?\d+$/.test(chat_id)) return json({ ok: false, error: 'Bad chat id' }, 400);
  const r = await tg(env, 'sendMessage', { chat_id, text: '✅ Connected. New BrandU leads will be sent here.' });
  if (!r.ok) return json({ ok: false, error: 'Telegram could not message this chat. Send "hi" to the bot first.' }, 400);
  await env.DB.prepare('INSERT OR REPLACE INTO alert_chats (chat_id, name) VALUES (?, ?)').bind(chat_id, clean(d.name, 80)).run();
  return json({ ok: true });
}

// DELETE ?chat_id=: stop alerts to a chat
export async function onRequestDelete({ request, env }) {
  const chat_id = new URL(request.url).searchParams.get('chat_id');
  await env.DB.prepare('DELETE FROM alert_chats WHERE chat_id = ?').bind(chat_id).run();
  return json({ ok: true });
}
