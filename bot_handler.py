import time
import requests
import telebot
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

from config import TOKEN, CHANNEL_NAME, BANNER_URL, OWNER_LINK, REFERENCIAS_LINK

bot = telebot.TeleBot(TOKEN)

def create_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("𝐎𝐰𝐧𝐞𝐫", url=OWNER_LINK), 
        InlineKeyboardButton("𝐑𝐞𝐟𝐞𝐫𝐞𝐧𝐜𝐢𝐚𝐬", url=REFERENCIAS_LINK)
    )
    return keyboard

def send_to_channel(message, keyboard):
    try:
        response = requests.get(BANNER_URL)
        if response.status_code == 200:
            bot.send_photo(
                CHANNEL_NAME,
                response.content,
                caption=message,
                parse_mode="html",
                reply_markup=keyboard
            )
        else:
            bot.send_message(
                CHANNEL_NAME,
                message,
                parse_mode="html",
                reply_markup=keyboard
            )
    except Exception:
        bot.send_message(
            CHANNEL_NAME,
            message,
            parse_mode="html",
            reply_markup=keyboard
        )