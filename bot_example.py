from aiogram import Bot, Dispatcher, types, executor
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
import os

API_TOKEN = '8216572184:AAG-5bkn-_25yJ5pODESYYP6lh_bcm4q4YQ'
WEB_APP_URL = 'https://your-deployed-webapp-url.com'  # Replace with your deployed web app URL

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Open Mini App", web_app=WebAppInfo(url=WEB_APP_URL))]],
        resize_keyboard=True
    )
    await message.answer("Welcome! Click below to open the Mini App:", reply_markup=keyboard)

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
