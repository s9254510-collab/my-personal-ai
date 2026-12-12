
import os
import asyncio
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
from google import genai

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
GEMINI_KEY = os.environ["GEMINI_API_KEY"]
WEBHOOK_URL = os.environ["WEBHOOK_URL"].rstrip("/")

ai = genai.Client(api_key=GEMINI_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men sizning shaxsiy AI yordamchingizman. "
        "Menga istalgan savolingizni yozing!"
    )

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text

    try:
        response = await asyncio.to_thread(
            ai.models.generate_content,
            model="gemini-2.5-flash",
            contents=message
        )

        answer = response.text or "Javob olinmadi."
        await update.message.reply_text(answer[:4000])

    except Exception:
        await update.message.reply_text(
            "Kechirasiz, hozir javob olishda xatolik yuz berdi."
        )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, chat)
    )

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", 10000)),
        url_path="telegram",
        webhook_url=f"{WEBHOOK_URL}/telegram",
        drop_pending_updates=True
    )

if __name__ == "__main__":
    main()
