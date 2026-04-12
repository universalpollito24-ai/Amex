import json
import requests
import telebot

from config import TOKEN, CHANNEL_NAME, BANNER_URL, OWNER_LINK, REFERENCIAS_LINK

bot = telebot.TeleBot(TOKEN)
API_BASE = f"https://api.telegram.org/bot{TOKEN}"

def build_keyboard_json():
    """Teclado inline con colores nativos (Bot API 9.4) enviado como JSON raw."""
    return {
        "inline_keyboard": [[
            {"text": "Owner",      "url": OWNER_LINK,      "style": "danger"},
            {"text": "Referencias","url": REFERENCIAS_LINK, "style": "success"}
        ]]
    }

def send_to_channel(message, _keyboard=None):
    keyboard = build_keyboard_json()

    try:
        img = requests.get(BANNER_URL, timeout=10)
        if img.status_code == 200:
            resp = requests.post(
                f"{API_BASE}/sendPhoto",
                data={
                    "chat_id":    CHANNEL_NAME,
                    "caption":    message,
                    "parse_mode": "HTML",
                    "reply_markup": json.dumps(keyboard)
                },
                files={"photo": ("banner.jpg", img.content, "image/jpeg")},
                timeout=15
            )
        else:
            raise Exception("Banner no disponible")
    except Exception:
        requests.post(
            f"{API_BASE}/sendMessage",
            json={
                "chat_id":      CHANNEL_NAME,
                "text":         message,
                "parse_mode":   "HTML",
                "reply_markup": keyboard
            },
            timeout=15
        )

def create_keyboard():
    """Mantenido por compatibilidad con main.py (no se usa realmente)."""
    return None
    )
