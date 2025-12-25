from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8327782571:AAHp5FsU96OxQ_HvBxPyeRouPu8T9I7f9uQ"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Բարև 👋 Ես քո առաջին Telegram բոտն եմ")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Բոտը աշխատում է...")
app.run_polling()
