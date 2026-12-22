from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, filters, ContextTypes
from deep_translator import MyMemoryTranslator

from config  import TOKEN


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привіт! Напиши мені текст, і я переведу його на італійську."
    )


async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    result = MyMemoryTranslator(source="uk-UA", target="it-IT").translate(text)
    await update.message.reply_text(result)


app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate))

print("Бот працює...")
app.run_polling()