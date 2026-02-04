from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext
from flask import Flask
from threading import Thread

TOKEN = "8583724272:AAGT9LTxHIiMJxU-jGGpe2NioubAKg1hLtE"
CHANNEL = "@Misaaxprediction"

app = Flask('')


@app.route('/')
def home():
    return "Bot is running"


def run():
    app.run(host='0.0.0.0', port=8080)


def keep_alive():
    Thread(target=run).start()


def start(update: Update, context: CallbackContext):
    user_id = update.effective_user.id
    try:
        member = context.bot.get_chat_member(CHANNEL, user_id)
        if member.status in ["member", "administrator", "creator"]:
            update.message.reply_text(
                "✅ Welcome! You have joined the channel.")
        else:
            raise Exception
    except:
        btn = [[
            InlineKeyboardButton("📢 Join Channel",
                                 url="https://t.me/Misaaxprediction")
        ]]
        update.message.reply_text("❌ Please join the channel first:",
                                  reply_markup=InlineKeyboardMarkup(btn))


keep_alive()
updater = Updater(TOKEN)
updater.dispatcher.add_handler(CommandHandler("start", start))
updater.start_polling()
updater.idle()
