from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# ضع التوكن هنا بين علامات التنصيص
TOKEN = '8625232273:AAGOinw_Fy9Vl5mAbpgJjMTZ4EsjvBVXJzw'

# قائمة الخدمات الرئيسية
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🌐 الترجمة", callback_data='translate')],
        [InlineKeyboardButton("📝 التلخيص", callback_data='summarize')],
        [InlineKeyboardButton("🎓 الشروحات", callback_data='explain')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("مرحباً بك في بوت الذكاء الاصطناعي الشامل!\nأنا جاهز لمساعدتك. اختر الخدمة:", reply_markup=reply_markup)

# التعامل مع الأزرار
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'translate':
        await query.edit_message_text("أهلاً بك في خدمة الترجمة. من فضلك أرسل لي الملف أو النص الذي تريد ترجمته.")
    elif query.data == 'summarize':
        await query.edit_message_text("أهلاً بك في خدمة التلخيص. أرسل لي النص وسأقوم بتلخيصه لك فوراً.")
    elif query.data == 'explain':
        await query.edit_message_text("أهلاً بك في خدمة الشروحات. ما هو الموضوع الذي تريد شرحه؟")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_click))
    
    print("البوت يعمل الآن...")
    application.run_polling()
