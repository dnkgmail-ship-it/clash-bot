import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command

TOKEN = "8820841326:AAFsKef_DXo9MBda-xka--HlzSq1xP4s3nE"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- МЕНЮ ---
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🏆 Киберспорт"), KeyboardButton(text="⚡ Малый эликсир")],
        [KeyboardButton(text="🔋 Микро-эликсир"), KeyboardButton(text="⚖️ Средний эликсир")],
        [KeyboardButton(text="💣 Большой эликсир"), KeyboardButton(text="☠️ Огромный эликсир")],
        [KeyboardButton(text="😵 Душные"), KeyboardButton(text="🧠 Новичкам")],
        [KeyboardButton(text="🎯 По стилю")]
    ],
    resize_keyboard=True
)

# --- СИСТЕМА ЗАМЕН ---
replacements = {
    "Зап. дух": ["Электро-дух", "Скелеты"],
    "Лог": ["Стрелы", "Бочка с бочкой варваров"],
    "Хог райдер": ["Боевой баран", "Рам райдер"],
    "Мега-рыцарь": ["Мини ПЕККА", "Валькирия"],
}

# --- КОЛОДЫ (РУССКИЕ НАЗВАНИЯ) ---
decks = {
    "🏆 Киберспорт": [
        {
            "name": "РГ контроль (мета)",
            "cards": ["Королевский гигант","Охотник","Рыбак","Молния","Феникс","Электро-дух","Лог","Мать-ведьма"],
            "elixir": 4.0
        }
    ],
    "⚡ Малый эликсир": [
        {
            "name": "Хог цикл 2.6",
            "cards": ["Хог райдер","Скелеты","Ледяной дух","Пушка","Мушкетёр","Огненный шар","Лог","Ледяной голем"],
            "elixir": 2.6
        }
    ],
    "🔋 Микро-эликсир": [
        {
            "name": "Супер цикл",
            "cards": ["Скелеты","Ледяной дух","Электро-дух","Лучницы","Пушка","Лог","Бочка с гоблинами","Мини ПЕККА"],
            "elixir": 2.3
        }
    ],
    "⚖️ Средний эликсир": [
        {
            "name": "Шахтёр контроль",
            "cards": ["Шахтёр","Яд","Рыцарь","Лучницы","Тесла","Лог","Летучие мыши","Ледяной дух"],
            "elixir": 3.3
        }
    ],
    "💣 Большой эликсир": [
        {
            "name": "Голем пуш",
            "cards": ["Голем","Ночная ведьма","Дракончик","Молния","Торнадо","Лавочник эликсира","Лёгкий пекка","Мега миньон"],
            "elixir": 4.8
        }
    ],
    "☠️ Огромный эликсир": [
        {
            "name": "Лава Лунный пуш",
            "cards": ["Лава-хаунд","Шар","Дракончик","Миньоны","Молния","Торнадо","Стражи","Мега-миньон"],
            "elixir": 5.0
        }
    ],
    "😵 Душные": [
        {
            "name": "Кросс X-Bow контроль",
            "cards": ["Арбалет","Тесла","Рыцарь","Лучницы","Лог","Ледяной дух","Огненный шар","Скелеты"],
            "elixir": 3.0
        }
    ],
    "🧠 Новичкам": [
        {
            "name": "Гигант простой",
            "cards": ["Гигант","Мушкетёр","Мини ПЕККА","Рыцарь","Лучницы","Стрелы","Огненный шар","Пушка"],
            "elixir": 3.5
        }
    ]
}

# --- ФОРМАТ ---
def format_deck(d):
    return f"""🔥 {d['name']}

""" + "\n".join(d["cards"]) + f"""

⚡ Эликсир: {d['elixir']}"""

# --- СТАРТ ---
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Выбирай колоду 👇", reply_markup=menu)

# --- ЛОГИКА ---
@dp.message()
async def handler(message: types.Message):
    text = message.text

    if text in decks:
        await message.answer(format_deck(random.choice(decks[text])))

    else:
        await message.answer("Жми кнопки 👇 /start")

# --- ЗАПУСК ---
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())