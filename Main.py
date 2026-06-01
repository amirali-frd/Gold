from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)
import requests


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! روی دکمه کلیک کن:",
        reply_markup=get_keyboard()
    )


async def gold_price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = "https://api.tgju.org/v1/market/price"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        gold_18 = data.get("price_18", "در دسترس نیست")
        gold_24 = data.get("price_24", "در دسترس نیست")
        gold_ounce = data.get("ounce", "در دسترس نیست")

        text = f"""📊 قیمت طلا:

• طلای ۱۸ عیار: {gold_18}
• طلای ۲۴ عیار: {gold_24}
• انس طلا: {gold_ounce}
"""

        keyboard = [
            [InlineKeyboardButton("🔄 بروزرسانی", callback_data="refresh")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        if update.callback_query:
            await update.callback_query.answer()
            await update.callback_query.edit_message_text(
                text,
                reply_markup=reply_markup
            )
        else:
            await update.message.reply_text(
                text,
                reply_markup=reply_markup
            )

    except Exception:
        error_text = "❌ خطا در دریافت قیمت طلا"

        if update.callback_query:
            await update.callback_query.answer()
            await update.callback_query.edit_message_text(error_text)
        else:
            await update.message.reply_text(error_text)


def get_keyboard():
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("💰 قیمت طلا", callback_data="gold")]]
    )


TOKEN = "8962014117:AAEq1HUBb93D7kBjICE6H1cFFmvokmTSn2Y"

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(gold_price, pattern="^(gold|refresh)$"))

app.run_polling()
