from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# BOT TOKEN
TOKEN = "8675108417:AAFIrkLl-fit8GGMXmjrOrfGkhaQHRwEXts"

# Movie channel (files තියෙන channel)
CHANNEL_ID = "@moviestream_PS"

# Join කරන්න ඕන channel
JOIN_CHANNEL = "@movie_stream_new"
JOIN_LINK = "https://t.me/movie_stream_new"


# 🔹 JOIN CHECK FUNCTION
async def is_joined(context, user_id):
    try:
        member = await context.bot.get_chat_member(JOIN_CHANNEL, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False


# 🔹 START COMMAND
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    try:
        if context.args:
            msg_id = int(context.args[0])

            # ✅ join wela nam movie send
            if await is_joined(context, user_id):
                await context.bot.copy_message(
                    chat_id=update.effective_chat.id,
                    from_chat_id=CHANNEL_ID,
                    message_id=msg_id
                )

            # ❌ join wela nathnam buttons
            else:
                keyboard = [
                    [InlineKeyboardButton("📢 Join Channel", url=JOIN_LINK)],
                    [InlineKeyboardButton("✅ Try Again", callback_data=f"check_{msg_id}")]
                ]
                reply_markup = InlineKeyboardMarkup(keyboard)

                await update.message.reply_text(
                    "❌ First join the channel, then click TRY AGAIN.",
                    reply_markup=reply_markup
                )

        else:
            await update.message.reply_text(
                "🎬 Welcome to Movie Stream Bot\n\nSend movie link to watch."
            )

    except:
        await update.message.reply_text("❌ Movie not found.")


# 🔹 TRY AGAIN BUTTON
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    if query.data.startswith("check_"):
        msg_id = int(query.data.split("_")[1])

        # ✅ join wela nam movie send
        if await is_joined(context, user_id):
            await context.bot.copy_message(
                chat_id=query.message.chat.id,
                from_chat_id=CHANNEL_ID,
                message_id=msg_id
            )

            # buttons remove
            await query.message.edit_reply_markup(reply_markup=None)

        # ❌ join wela nathnam
        else:
            keyboard = [
                [InlineKeyboardButton("📢 Join Channel", url=JOIN_LINK)],
                [InlineKeyboardButton("🔄 Try Again", callback_data=f"check_{msg_id}")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.message.edit_text(
                "❌ You still haven't joined the channel.\n\nJoin and click TRY AGAIN.",
                reply_markup=reply_markup
            )


# 🔹 APP
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("🤖 Bot Running...")

app.run_polling()