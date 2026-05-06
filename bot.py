import telebot
from telebot import types
import yt_dlp

# التوكن بتاعك
TOKEN = '8569718816:AAHl49_wl4op3zRETgOLz8ydb3tzt1aT9U4'
bot = telebot.TeleBot(TOKEN)

# إعدادات استخراج الرابط فقط (بدون تحميل)
ydl_opts = {
    'format': 'best',
    'quiet': True,
    'no_warnings': True,
}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "أهلاً بك! 👋\nابعت الرابط وهبعتهولك فيديو مباشرة بدون ما استهلك نت السيرفر.")

@bot.message_handler(func=lambda message: True)
def handle_url(message):
    url = message.text
    if "http" in url:
        msg = bot.reply_to(message, "⏳ جاري تجهيز الرابط المباشر...")
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # استخراج معلومات الفيديو بدون تحميله
                info = ydl.extract_info(url, download=False)
                # الحصول على الرابط المباشر (Direct Link)
                direct_link = info.get('url') or info.get('formats')[0].get('url')
                
            # إرسال الفيديو للمستخدم عن طريق الرابط مباشرة
            # تليجرام هو اللي هيحمل الفيديو ويبعته
            bot.send_video(message.chat.id, direct_link, caption="✅ تم التحميل مباشرة عبر تليجرام\n\nالمطور: @S7_BI")
            bot.delete_message(message.chat.id, msg.message_id)

        except Exception as e:
            bot.edit_message_text("❌ الرابط ده محمي أو حجمه أكبر من 20 ميجا (حد تليجرام للإرسال المباشر).", message.chat.id, msg.message_id)
    else:
        bot.send_message(message.chat.id, "⚠️ ابعت رابط صحيح يا وحش.")

bot.infinity_polling()