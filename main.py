import telebot
from googletrans import Translator
from gtts import gTTS
import os

# Bot tokenini shu yerga yoz
TOKEN = "7671323648:AAHZD8vM4flnrEspVFc8K6UveZgakXzufKE"

bot = telebot.TeleBot(TOKEN)
translator = Translator()

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, f"👋 Assalomu alaykum, {message.from_user.first_name}!\n"
                          "Men tarjima va ovozli botman 🎧\n"
                          "Menga so‘z yoz — men uni ingliz tiliga tarjima qilib, ovozda aytaman 💬🔊.")

@bot.message_handler(func=lambda message: True)
def translate_and_voice(message):
    text = message.text
    try:
        # O'zbekchani inglizchaga tarjima qiladi
        translated = translator.translate(text, src='uz', dest='en').text
        
        # Tarjima natijasini yuboradi
        bot.reply_to(message, f"🇺🇿 {text}\n🇬🇧 {translated}")
        
        # Ovoz yaratadi
        tts = gTTS(translated, lang='en')
        voice_path = f"{message.chat.id}.mp3"
        tts.save(voice_path)

        with open(voice_path, 'rb') as voice:
            bot.send_audio(message.chat.id, voice)
        os.remove(voice_path)
    except Exception as e:
        bot.reply_to(message, f"Xato yuz berdi: {e}")

bot.polling()
