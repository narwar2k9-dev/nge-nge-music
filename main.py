import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "မင်္ဂလာပါ ❤️ NGE NGE MUSIC Bot မှ ကြိုဆိုပါတယ်"
    )

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "သီချင်းဖွင့်စနစ်ကို ပြင်ဆင်နေပါတယ်"
    )

def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN မတွေ့ပါ")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("play", play))

    app.run_polling()

if __name__ == "__main__":
    main()
