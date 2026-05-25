import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import google.generativeai as genai

# إعداد السجلات (للتعرف على الأخطاء في الكونسول)
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)


TELEGRAM_TOKEN = "8307759254:AAE2YPEuiefEyao6wMDWJfiI1cLE86jmr88"

GEMINI_API_KEY = "AIzaSyDjvP8Yhmykw-pGf4KrXkJY7vFnSx63mQY"

# إعداد الذكاء الاصطناعي
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هلا والله! أنا بوت ذكي. اسألني أي شي.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    # إظهار حالة "جاري الكتابة"
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    
    if any(word in user_text for word in ["صنعك", "برمجك", "سواك"]):
        await update.message.reply_text("أنا ذكاء اصطناعي صنعني المطور شرارة ⚡😎")
        return
        
    try:
        response = model.generate_content(user_text)
        await update.message.reply_text(response.text)
    except Exception as e:
        # سنطبع الخطأ في الكونسول لنعرف السبب الحقيقي
        print(f"حدث خطأ: {e}")
        await update.message.reply_text("عذراً، حدث خطأ في الاتصال بالسيرفر. تأكد من عمل الـ VPN.")

def main():
    # إعداد البوت
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # إضافة الأوامر
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("البوت يعمل الآن! قم بإرسال رسالة له في تيليجرام.")
    app.run_polling()

if __name__ == '__main__':
    main()