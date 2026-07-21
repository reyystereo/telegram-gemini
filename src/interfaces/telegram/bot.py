from telegram import Update
from telegram.ext import (
    Application as TelegramApplication,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from src.agent.agent import Agent
from src.config.settings import settings


class TelegramBot:

    def __init__(self):

        self.agent = Agent()

        self.app = (
            TelegramApplication.builder()
            .token(settings.telegram_token)
            .build()
        )

        self.app.add_handler(
            CommandHandler(
                "start",
                self.start_command,
            )
        )

        self.app.add_handler(
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                self.chat,
            )
        )

    async def start_command(
        self,
        update: Update,
        context: ContextTypes.DEFAULT_TYPE,
    ):

        await update.message.reply_text(
            "🚀 Telegram AI Agent Framework is running!"
        )

    async def chat(
        self,
        update: Update,
        context: ContextTypes.DEFAULT_TYPE,
    ):

        user_message = update.message.text

        response = self.agent.ask(user_message)

        await update.message.reply_text(response.text)

    def run(self):

        print("Telegram Bot Online...")

        self.app.run_polling()
