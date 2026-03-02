# -*- coding: utf-8 -*-
import os
import logging
import asyncio
from datetime import datetime
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.middlewares.logging import LoggingMiddleware
from aiogram.utils import executor
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# --- Важные настройки для Render ---
# Токен берется из переменных окружения (это безопасно)
BOT_TOKEN = os.environ.get("8656846853:AAHJhB_vNWYxafR1ogTvnDbCgh05JorShFg") # Имя переменной, которую мы создадим в Render
if not BOT_TOKEN:
    logging.error("Ошибка: Токен не найден! Установите переменную окружения BOT_TOKEN в Render.")
    # Завершаем программу, если токена нет, чтобы Render показал ошибку
    exit(1)

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)
dp.middleware.setup(LoggingMiddleware())

# === 8 А СЫНЫБЫНЫҢ САБАҚ КЕСТЕСІ (қазақ тілінде) ===
SCHEDULE = {
    "monday": "📅 **ДҮЙСЕНБІ (8 А)**\n\n"
               "№ | Уақыты     | Сабақ\n"
               "──┼────────────┼──────────────────\n"
               "1  | 8:00-8:45  | Тәрбие сағаты\n"
               "2  | 8:50-9:35  | Қазақстан тарихы\n"
               "3  | 09:50-10:35 | Орыс тілі мен әдебиеті\n"
               "4  | 10:40-11:35 | Алгебра\n"
               "5  | 11:40-12:25 | География\n"
               "6  | 12:30-13:15 | Қазақ тілі\n"
               "7  | 13:20-14:05 | Информатика",
    
    "tuesday": "📅 **СЕЙСЕНБІ (8 А)**\n\n"
               "№ | Уақыты     | Сабақ\n"
               "──┼────────────┼──────────────────\n"
               "1  | 8:00-8:45  | Геометрия\n"
               "2  | 8:50-9:35  | Химия\n"
               "3  | 09:50-10:35 | Физика\n"
               "4  | 10:40-11:35 | Орыс тілі мен әдебиеті\n"
               "5  | 11:40-12:25 | Қазақ әдебиеті\n"
               "6  | 12:30-13:15 | Дене шынықтыру\n"
               "7  | 13:20-14:05 | Биология",
    
    "wednesday": "📅 **СӘРСЕНБІ (8 А)**\n\n"
                 "№ | Уақыты     | Сабақ\n"
                 "──┼────────────┼──────────────────\n"
                 "1  | 8:00-8:45  | Алгебра\n"
                 "2  | 8:50-9:35  | Орыс тілі мен әдебиеті\n"
                 "3  | 09:50-10:35 | Дүниежүзі тарихы\n"
                 "4  | 10:40-11:35 | Қазақ әдебиеті\n"
                 "5  | 11:40-12:25 | Ағылшын тілі\n"
                 "6  | 12:30-13:15 | География\n"
                 "7  | 13:20-14:05 | Сабақ жоқ",
    
    "thursday": "📅 **БЕЙСЕНБІ (8 А)**\n\n"
                "№ | Уақыты     | Сабақ\n"
                "──┼────────────┼──────────────────\n"
                "1  | 8:00-8:45  | Химия\n"
                "2  | 8:50-9:35  | Физика\n"
                "3  | 09:50-10:35 | Геометрия\n"
                "4  | 10:40-11:35 | Дене шынықтыру\n"
                "5  | 11:40-12:25 | Биология\n"
                "6  | 12:30-13:15 | Қазақ тілі\n"
                "7  | 13:20-14:05 | Ағылшын тілі",
    
    "friday": "📅 **ЖҰМА (8 А)**\n\n"
              "№ | Уақыты     | Сабақ\n"
              "──┼────────────┼──────────────────\n"
              "1  | 8:00-8:45  | Алгебра\n"
              "2  | 8:50-9:35  | Қазақстан тарихы\n"
              "3  | 09:50-10:35 | Қазақ әдебиеті\n"
              "4  | 10:40-11:35 | Көркем еңбек\n"
              "5  | 11:40-12:25 | Ағылшын тілі\n"
              "6  | 12:30-13:15 | Дене шынықтыру\n"
              "7  | 13:20-14:05 | Жаһандық құзіреттілік",
    
    "saturday": "📅 **СЕНБІ (8 А)**\n\n"
                "Бүгін демалыс күні! Демалыңыз 😊\n"
                "Келесі аптаға дайындалыңыз.",
    
    "sunday": "📅 **ЖЕКСЕНБІ (8 А)**\n\n"
              "Демалыс күні! 🎉\n"
              "Кітап оқып, демалыңыз."
}

# Қош келдіңіз мәтіні
WELCOME_TEXT = """
🇰🇿 **8 А сыныбының сабақ кестесі ботына қош келдіңіз!**

Мен сізге күнделікті сабақ кестесін көрсетемін.
Төмендегі батырмаларды басыңыз.

👤 Сынып: 8 А
"""

# Батырмаларды жасау
def get_main_keyboard():
    """Негізгі батырмаларды құру"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    button1 = KeyboardButton("📅 Бүгінгі сабақ кестесі")
    button2 = KeyboardButton("📆 Апта кестесі")
    button3 = KeyboardButton("❓ Көмек")
    keyboard.add(button1, button2, button3)
    return keyboard

# Бүгінгі күннің кестесін алу
def get_today_schedule():
    today = datetime.now().weekday()
    days_map = {
        0: "monday", 1: "tuesday", 2: "wednesday",
        3: "thursday", 4: "friday", 5: "saturday", 6: "sunday"
    }
    day_key = days_map.get(today, "monday")
    return SCHEDULE.get(day_key, "Кесте табылмады 😢")

# Апталық кестені алу
def get_weekly_schedule():
    weekly = "📚 **8 А СЫНЫБЫНЫҢ АПТАЛЫҚ КЕСТЕСІ**\n\n"
    weekly += SCHEDULE["monday"] + "\n\n"
    weekly += SCHEDULE["tuesday"] + "\n\n"
    weekly += SCHEDULE["wednesday"] + "\n\n"
    weekly += SCHEDULE["thursday"] + "\n\n"
    weekly += SCHEDULE["friday"]
    return weekly

# === ОБРАБОТЧИК КОМАНДАЛАР ===
@dp.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    keyboard = get_main_keyboard()
    await message.answer(WELCOME_TEXT, reply_markup=keyboard, parse_mode="Markdown")

@dp.message_handler(commands=['help'])
async def cmd_help(message: types.Message):
    help_text = "📌 Қолдану: Төмендегі батырмаларды басыңыз."
    await message.answer(help_text, parse_mode="Markdown")

@dp.message_handler(lambda message: message.text == "📅 Бүгінгі сабақ кестесі")
async def show_today_schedule(message: types.Message):
    today_date = datetime.now().strftime("%d.%m.%Y")
    today_kz = ["Дүйсенбі", "Сейсенбі", "Сәрсенбі", "Бейсенбі", "Жұма", "Сенбі", "Жексенбі"]
    day_name = today_kz[datetime.now().weekday()]
    schedule = get_today_schedule()
    await message.answer(f"📆 **{day_name}, {today_date}**\n\n{schedule}", parse_mode="Markdown")

@dp.message_handler(lambda message: message.text == "📆 Апта кестесі")
async def show_weekly_schedule(message: types.Message):
    weekly = get_weekly_schedule()
    await message.answer(weekly, parse_mode="Markdown")

@dp.message_handler(lambda message: message.text == "❓ Көмек")
async def show_help(message: types.Message):
    await cmd_help(message)

@dp.message_handler()
async def handle_other_messages(message: types.Message):
    await message.answer(
        "❌ Түсінбедім. Батырмаларды қолданыңыз 👇",
        reply_markup=get_main_keyboard()
    )

# === ЭТОТ БЛОК НУЖЕН ДЛЯ RENDER (ВЕБ-СЕРВЕР) ===
from aiogram.utils.executor import start_webhook

# Настройки веб-сервера (Render сам даст нам номер порта)
HEROKU_APP_NAME = None # Не нужно для Render
# Получаем порт из переменной окружения, которую устанавливает Render
PORT = int(os.environ.get('PORT', 5000)) # По умолчанию 5000, если переменной нет

# Адрес, по которому Render будет обращаться к нашему боту
# Render автоматически создает переменную RENDER_EXTERNAL_URL
RENDER_EXTERNAL_URL = os.environ.get('RENDER_EXTERNAL_URL')
if not RENDER_EXTERNAL_URL:
    logging.error("RENDER_EXTERNAL_URL не найден. Бот может не отвечать на webhook.")
    # Но мы все равно запустим сервер

WEBHOOK_PATH = f"/webhook/{BOT_TOKEN}"
WEBHOOK_URL = f"{RENDER_EXTERNAL_URL}{WEBHOOK_PATH}" if RENDER_EXTERNAL_URL else None

async def on_startup(dp):
    """Действия при запуске бота на Render"""
    logging.info("Бот запускается...")
    if WEBHOOK_URL:
        await bot.set_webhook(WEBHOOK_URL)
        logging.info(f"Веб-хук установлен на {WEBHOOK_URL}")
    else:
        logging.warning("Веб-хук не установлен. Запускаем в режиме polling (может не работать на Render Free).")

async def on_shutdown(dp):
    """Действия при остановке бота"""
    logging.info("Бот останавливается...")
    await bot.delete_webhook()

if __name__ == '__main__':
    if RENDER_EXTERNAL_URL:
        # Запуск на Render через веб-хук
        start_webhook(
            dispatcher=dp,
            webhook_path=WEBHOOK_PATH,
            on_startup=on_startup,
            on_shutdown=on_shutdown,
            skip_updates=True,
            host="0.0.0.0",
            port=PORT
        )
    else:
        # Запуск локально (на вашем компьютере) через polling
        logging.info("Запуск в локальном режиме (polling)...")
        executor.start_polling(dp, skip_updates=True)
