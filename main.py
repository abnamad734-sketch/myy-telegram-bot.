import os
from telegram.ext import ApplicationBuilder, CommandHandler

# جلب التوكن من إعدادات Railway
TOKEN = os.getenv('TOKEN')

async def start(update, context):
    await update.message.reply_text("مرحباً بك في بوت الذكاء الاصطناعي الشامل! أنا جاهز لمساعدتك في الترجمة، التلخيص، والشروحات.")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.run_polling()
  
