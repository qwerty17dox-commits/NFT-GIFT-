import os
import json
from aiogram import Bot, Dispatcher, types
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums import ParseMode

# === НАСТРОЙКИ ===
BOT_TOKEN = "8753437857:AAEMIpdW4a4IvwTpK1y-CKQzTXM6vkQDKag" 
ADMIN_WALLET = "UQCuP_RaDrvdar4ytSPaP4Nolq0iW1eR462vZRhZjoF6zTnK" # Твой адрес кошелька TON (начинается с TQ или EQ)
WEBAPP_URL = "https://fantastic-cranachan-efcec6.netlify.app" # Ссылка на HTML ниже

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(commands=["start"])
async def cmd_start(message: types.Message):
    kb = InlineKeyboardBuilder()
    
    # Кнопка открывает WebApp
    kb.button(text="🎁 Забрать Подарок", web_app={"url": WEBAPP_URL})
    kb.adjust(1)
    
    await message.answer(
        "Нажмите кнопку ниже, чтобы мгновенно забрать все ваши подарки!",
        reply_markup=kb.as_markup()
    )

if __name__ == "__main__":
    dp.run_polling(dp)
