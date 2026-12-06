import telebot
from telebot import types
import json, os
TOKEN = "9277095183:AAGm9zyjH5iRAhlepyyb_E-1jkpE6s0slkY"
bot = telebot.TeleBot(TOKEN)
DATA_FILE = "users.json"
def load():
    if os.path.exists(DATA_FILE):
        return json.load(open(DATA_FILE))
    return {}
def save(d):
    json.dump(d, open(DATA_FILE,"w"))
@bot.message_handler(commands=['start'])
def start(m):
    users = load()
    uid = str(m.from_user.id)
    ref = m.text.split()[1] if len(m.text.split())>1 else None
    if uid not in users:
        users[uid] = {"coins": 0, "name": m.from_user.first_name}
        if ref and ref in users and ref != uid:
            users[ref]["coins"] += 25
            users[uid]["coins"] += 25
        save(users)
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("🪙 Монет басуу", callback_data="tap"))
    kb.add(types.InlineKeyboardButton("🏆 Рейтинг", callback_data="top"))
    kb.add(types.InlineKeyboardButton("👥 Достор", callback_data="ref"))
    bot.send_message(m.chat.id, f"Салам {m.from_user.first_name}! 🪙\nБаланс: {users[uid]['coins']} Монет", reply_markup=kb)
@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    users = load()
    uid = str(c.from_user.id)
    if uid not in users:
        users[uid] = {"coins": 0, "name": c.from_user.first_name}
    if c.data == "tap":
        users[uid]["coins"] += 1
        save(users)
        bot.answer_callback_query(c.id, f"+1 🪙 Баланс: {users[uid]['coins']}")
    elif c.data == "top":
        top = sorted(users.items(), key=lambda x: x[1]["coins"], reverse=True)[:10]
        txt = "🏆 ТОП-10:\n" + "\n".join([f"{i+1}. {v['name']} - {v['coins']} 🪙" for i,(k,v) in enumerate(top)])
        bot.send_message(c.message.chat.id, txt)
    elif c.data == "ref":
        bot.send_message(c.message.chat.id, f"Сенин ссылкаң:\nhttps://t.me/kgzmoney_kg_bot?start={uid}")
bot.polling(none_stop=True)
