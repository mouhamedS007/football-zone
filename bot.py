import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
MONETAG_LINK = "https://uplcm.com/4/12556549"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📰 Actualités football", callback_data="news")],
        [InlineKeyboardButton("📊 Résultats & statistiques", callback_data="stats")],
        [InlineKeyboardButton("🐐 Cristiano Ronaldo", callback_data="ronaldo")],
        [InlineKeyboardButton("📢 Voir le contenu sponsorisé", url=MONETAG_LINK)],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "⚽ Bienvenue sur FOOTBALL ZONE !\\n\\n"
        "Choisis une rubrique. Le dernier bouton est un lien publicitaire sponsorisé.",
        reply_markup=menu()
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text("/start — ouvrir le menu\\n/help — afficher cette aide")

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    messages = {
        "news": "📰 Rubrique actualités prête. Une source fiable devra être connectée pour publier des nouvelles vérifiées.",
        "stats": "📊 Rubrique statistiques prête. Une source de scores devra être connectée pour afficher les données en direct.",
        "ronaldo": "🐐 Rubrique Cristiano Ronaldo prête pour ses actualités, statistiques et records vérifiés."
    }
    await q.message.reply_text(messages.get(q.data, "Choisis une rubrique."), reply_markup=menu())

def main():
    if not TOKEN:
        raise RuntimeError("Définis TELEGRAM_BOT_TOKEN avec ton nouveau token BotFather.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(buttons))
    logger.info("FOOTBALL ZONE démarre...")
    app.run_polling()

if __name__ == "__main__":
    main()
