import { json } from '../../../lib/crm.js';

// GET: list chats that have messaged the bot (to find the chat id). POST: send a test alert.
export async function onRequestGet({ env }) {
  if (!env.TELEGRAM_BOT_TOKEN) return json({ ok: false, error: 'Telegram bot token not set yet' }, 400);
  const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/getUpdates`);
  const j = await r.json();
  const chats = {};
  for (const u of j.result || []) { const c = (u.message || u.channel_post || {}).chat; if (c) chats[c.id] = c.first_name || c.title || c.username || ''; }
  return json({ ok: true, configured_chat: env.TELEGRAM_CHAT_ID || null, chats });
}

export async function onRequestPost({ env }) {
  if (!env.TELEGRAM_BOT_TOKEN || !env.TELEGRAM_CHAT_ID) return json({ ok: false, error: 'Telegram not fully set up' }, 400);
  const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT_ID, text: '✅ BrandU CRM alerts are working.' }),
  });
  return json({ ok: r.ok });
}
