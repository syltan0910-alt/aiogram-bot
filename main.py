from os import getenv
import asyncio
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from handlers.routes import router , notifier


load_dotenv()


TOKEN = getenv("BOT_TOKEN")


dp = Dispatcher()
dp.include_router(router)

async def main():
    bot = Bot(token = TOKEN)

    asyncio.create_task(notifier(bot))  # Запускаем задачу уведомлений
     
    print("Starting bot...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main())   



