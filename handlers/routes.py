from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (Message,)
from aiogram import Bot
import asyncio

router = Router()


subscribers =set()  # Множество для хранения ID подписчиков

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Это уведомление для подписчиков!")
                except Exception:
                    pass  # Игнорируем ошибки отправки сообщений
        
        await asyncio.sleep(10)  # Отправляем уведомления каждые 10 секунд
@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет!\n"
        "Я могу помочь с рассылкой!\n\n"
        "Команды:\n"
        "/subscribe-подписаться на уведомления\n"
        "/unsubscribe-отписаться от уведомлений\n"
        "/subscribers-показать количество подписчиков"
    )

@router.message(Command("subscribe"))
async def subscribe(message: Message):
    user_id = message.from_user.id
    subscribers.add(user_id)
    await message.answer("Вы успешно подписались!")



@router.message(Command("unsubscribe"))
async def unsubscribe(message: Message):
    user_id = message.from_user.id
    subscribers.discard(user_id)
    await message.answer("Вы успешно отписались!")


@router.message(Command("subscribers"))
async def show_subscribers(message: Message):
    if not subscribers:
        await message.answer("Нет подписчиков.")
        return
    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"- {uid}\n"
    await message.answer(text)