import telebot
from telebot import types
import re

TOKEN = "8584567679:AAF_zydygHhF3hyEITxTMvJFg9rfzJd3Uo0"
bot = telebot.TeleBot(TOKEN)

# -------------------------------------------------------
# حافظه موقت
# -------------------------------------------------------
owners = []        # مالک ربات → اولین کسی که /start بده اضافه میشه
admins = []        # ادمین های ربات
auto_replies = {}  # پاسخ سریع
lock_links = False # قفل لینک

# -------------------------------------------------------
# وقتی ربات استارت شد
# -------------------------------------------------------
@bot.message_handler(commands=['start'])
def start(msg):
    user_id = msg.from_user.id
    chat_id = msg.chat.id

    if user_id not in owners:
        owners.append(user_id)

    bot.reply_to(msg,
        "ربات مدیریت گروه فعال شد!\n"
        "/panel - پنل مدیریت")

# -------------------------------------------------------
# پنل مدیریت
# -------------------------------------------------------
@bot.message_handler(commands=['panel'])
def panel(msg):
    uid = msg.from_user.id
    chat = msg.chat.id

    if uid not in owners and uid not in admins:
        return bot.reply_to(msg, "❌ فقط ادمین‌ها")

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("➕ افزودن پاسخ سریع", "❌ حذف پاسخ")
    markup.add("🔗 قفل لینک", "🔓 باز کردن لینک")
    markup.add("🚫 بن", "🔇 میوت")
    markup.add("👑 تنظیم ادمین")
