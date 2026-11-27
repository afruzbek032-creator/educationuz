import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from database import init_db
from handlers import admin, parent, start, teacher
from services.notifications import resend_unsent_notifications


async def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    await init_db()

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(start.router)
    dp.include_router(admin.router)
    dp.include_router(teacher.router)
    dp.include_router(parent.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await resend_unsent_notifications(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
