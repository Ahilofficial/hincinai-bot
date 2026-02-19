import requests
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
OPENROUTER_API_KEY = os.getenv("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")
BOT_TOKEN = os.getenv("8478193973:AAGKjc9A0XDXqMWdldL4lHc_nlEo7wh_jyE")

OPENROUTER_API_KEY = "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"
BOT_TOKEN = "8478193973:AAGKjc9A0XDXqMWdldL4lHc_nlEo7wh_jyE"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    # GET USER MESSAGE
    user_message = update.message.text

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "stepfun/step-3.5-flash:free",
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful AI assistant for Indian IT students."
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=data
    )

    result = response.json()

    ai_reply = result["choices"][0]["message"]["content"]

    await update.message.reply_text(ai_reply)


app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot running...")
app.run_polling()