"""
bot.py
------
Telegram bot with:
✔ Menu bar
✔ REAL clipboard copy (Telegram native)
"""

import os
from telegram import (
    Update,
    ReplyKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from tag_logic import generate_tags

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable not set")


# ---------- MENU ----------
MAIN_MENU = ReplyKeyboardMarkup(
    [
        ["🏷 Generate Tags"],
        ["ℹ Help"],
    ],
    resize_keyboard=True
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to *Tags Genre AI*\n\n"
        "Send any title/text and get\n"
        "SEO-friendly tags instantly 🚀",
        reply_markup=MAIN_MENU,
        parse_mode="Markdown"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 *How to Use*\n\n"
        "1️⃣ Tap *Generate Tags*\n"
        "2️⃣ Send your title\n"
        "3️⃣ Tap 📋 copy icon on tags\n\n"
        "Works for Instagram, YouTube, Reels, Shorts",
        parse_mode="Markdown"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "ℹ Help":
        await help_command(update, context)
        return

    if text == "🏷 Generate Tags":
        await update.message.reply_text("✍️ Send your title or text:")
        return

    if not text or len(text.strip()) < 2:
        await update.message.reply_text("❌ Please send valid text.")
        return

    tags = generate_tags(text)

    if not tags:
        await update.message.reply_text("⚠️ Could not generate tags.")
        return

    # 🔥 MAGIC: code block → Telegram shows COPY button automatically
    await update.message.reply_text(
        "✅ *Generated Tags*\n\n"
        f"```\n{tags}\n```",
        parse_mode="Markdown"
    )


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("🤖 Bot running (real copy enabled)...")
    app.run_polling()


if __name__ == "__main__":
    main()
