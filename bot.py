import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

ADMIN_ID = 0  # راح نغيره بعدين

CHANNELS = ["@I3lzl", "@lL_It"]

users = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    keyboard = [
        [InlineKeyboardButton("اشترك بالقناة الأولى", url="https://t.me/I3lzl")],
        [InlineKeyboardButton("اشترك بالقناة الثانية", url="https://t.me/lL_It")],
        [InlineKeyboardButton("تم الاشتراك ✅", callback_data="check")]
    ]

    await update.message.reply_text(
        "حتى ترسل رسالتك، اشترك بالقنوات أولاً 🤍",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text(
        "تم التحقق ✅\n\nأرسل رسالتك الآن 🤍"
    )


async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message.text

    admin_text = (
        f"📩 رسالة جديدة\n\n"
        f"👤 الاسم: {user.full_name}\n"
        f"🔗 اليوزر: @{user.username if user.username else 'لا يوجد'}\n\n"
        f"💬 الرسالة:\n{message}"
    )

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=admin_text
    )

    users[user.id] = True

    await update.message.reply_text(
        "تم إرسال رسالتك بنجاح 🤍\nسأرد عليك في أقرب وقت ممكن 🌷"
    )async def reply_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    if len(context.args) < 2:
        await update.message.reply_text(
            "استخدمي الأمر هكذا:\n/reply رقم_المستخدم الرسالة"
        )
        return

    user_id = context.args[0]
    text = " ".join(context.args[1:])

    await context.bot.send_message(
        chat_id=user_id,
        text=f"💌 رد الإدارة:\n{text}"
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_subscription))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message))
    app.add_handler(CommandHandler("reply", reply_user))

    app.run_polling()


if __name__ == "__main__":
    main()
