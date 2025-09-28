import telebot
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = telebot.TeleBot(BOT_TOKEN)

# أزرار تحكم
from telebot import types

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("💡 تشغيل", "❌ إطفاء")
    bot.send_message(message.chat.id, "اختر الأمر:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def control(message):
    if message.text == "💡 تشغيل":
        bot.send_message(message.chat.id, "تم تشغيل الليد ✅")
        # هنا تقدر ترسل أمر للـ ESP32 (مثلاً عبر HTTP أو MQTT)
    elif message.text == "❌ إطفاء":
        bot.send_message(message.chat.id, "تم إطفاء الليد ⛔")
        # نفس الشيء هنا للـ ESP32
    else:
        bot.send_message(message.chat.id, "اختر من الأزرار ⬇️")

print("🤖 البوت شغال ...")
bot.infinity_polling()
