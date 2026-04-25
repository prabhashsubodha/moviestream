from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8639952027:AAElZMHVJRKyHlJvdILceM3muSLsRPYBLeI"
CHANNEL_ID = "@moviestreamTV_PS"
JOIN_CHANNEL = "@movie_stream_new"
JOIN_LINK = "https://t.me/movie_stream_new"

# FUNCTION: check user joined
async def is_joined(context, user_id):
    try:
        member = await context.bot.get_chat_member(JOIN_CHANNEL, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False


# START COMMAND
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if context.args:
        msg_id = context.args[0]

        if await is_joined(context, user_id):
            # ✅ send movie
            await context.bot.copy_message(
                chat_id=update.effective_chat.id,
                from_chat_id=CHANNEL_ID,
                message_id=int(msg_id)
            )
        else:
            # ❌ not joined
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
        await update.message.reply_text("Welcome to Movie Bot")


# CALLBACK (Try Again)
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    if query.data.startswith("check_"):
        msg_id = query.data.split("_")[1]

        if await is_joined(context, user_id):
            # ✅ joined → send movie
            await context.bot.copy_message(
                chat_id=query.message.chat.id,
                from_chat_id=CHANNEL_ID,
                message_id=int(msg_id)
            )

            # OPTIONAL: remove buttons after success
            await query.message.edit_reply_markup(reply_markup=None)

        else:
            # ❌ still not joined
            keyboard = [
                [InlineKeyboardButton("📢 Join Channel", url=JOIN_LINK)],
                [InlineKeyboardButton("🔄 Try Again", callback_data=f"check_{msg_id}")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.message.edit_text(
                "❌ You still haven't joined the channel.\n\nJoin and click TRY AGAIN.",
                reply_markup=reply_markup
            )


# APP
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("Bot Running...")
app.run_polling()