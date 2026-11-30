import os
import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()

FACTS = [
    "Вообще-то, правильно говорить не «ложить», а «класть». Это база.",
    "Технически, помидор — это ягода. А вы не знали?",
    "Строго говоря, Великая Китайская стена из космоса невооружённым глазом не видна.",
    "Если быть совсем точным, молния бьёт в одно место не один раз.",
    "Между прочим, «кофе» в русском языке допустимо употреблять и в среднем роде.",
    "Формально, вы сказали неточность. Но я промолчу. Нет, не промолчу.",
]

CORRECTIONS = [
    "Давайте уточним формулировку: вы имели в виду не совсем это.",
    "Вообще-то, это спорное утверждение. Источники есть?",
    "Позвольте поправить: вы написали неверно, а точнее, неточно.",
    "Тут запятой не хватает. И смысла. Но в первую очередь запятой.",
    "Ну, это не совсем так. Точнее, совсем не так.",
    "Я, конечно, не придираюсь, но вы ошиблись.",
]

SIGHS = [
    "Эх... Ладно, продолжайте.",
    "Не буду комментировать. Хотя нет, буду.",
    "Это можно было сформулировать лучше.",
]

HELP = (
    "Я Душнила. Умею:\n"
    "/start - поздороваться\n"
    "/fact - душный факт\n"
    "/fix - поправить вас\n"
    "/help - эта справка\n\n"
    "А ещё я отвечаю на любое ваше сообщение. Не благодарите."
)


@dp.message(Command("start"))
async def start(m: Message):
    await m.answer(
        "Здравствуйте. Хотя «привет» было бы короче. "
        "Я Душнила, и я обязательно к вам придерусь.\n\n" + HELP
    )


@dp.message(Command("help"))
async def help_cmd(m: Message):
    await m.answer(HELP)


@dp.message(Command("fact"))
async def fact(m: Message):
    await m.answer(random.choice(FACTS))


@dp.message(Command("fix"))
async def fix(m: Message):
    await m.answer(random.choice(CORRECTIONS))


@dp.message(F.text)
async def any_text(m: Message):
    text = random.choice(CORRECTIONS + SIGHS)
    if "?" in m.text:
        text = "Вопрос, конечно, интересный, но сформулирован неидеально. " + text
    elif m.text.isupper() and len(m.text) > 3:
        text = "Зачем кричать? Капслок не повышает аргументированность. " + text
    await m.reply(text)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
