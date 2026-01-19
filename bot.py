import re
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = "HIER_DEIN_NEUER_TOKEN_EINFÜGEN"

only_digits = re.compile(r"^[0-9]+$")

async def digits_only(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if not msg:
        return

    if msg.text is None:
        await msg.delete()
        return

    if not only_digits.fullmatch(msg.text.strip()):
        await msg.delete()

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, digits_only))
    app.run_polling()

if __name__ == "__main__":
    main()
