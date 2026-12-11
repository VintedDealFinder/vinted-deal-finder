
import os
import json
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

with open("config.json", "r", encoding="utf-8") as file:
    CONFIG = json.load(file)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Benvenuto nel tuo Vinted Deal Finder!\n\n"
        "Il tuo bot è attivo.\n\n"
        "Marchi monitorati:\n"
        + ", ".join(CONFIG["brands"])
        + "\n\n"
        "Taglie abbigliamento: S, M, L, XL\n"
        "Taglie scarpe: 42–46"
        "\n\nIl sistema di ricerca è in fase di configurazione."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Il bot Telegram funziona correttamente!"
    )


def main():
    if not TOKEN:
        raise RuntimeError("Token Telegram non configurato")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))

    print("Bot avviato!")
    app.run_polling()


if __name__ == "__main__":
    main()
