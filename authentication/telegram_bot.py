import os
import secrets
import string

from django.conf import settings


def get_token():
    """Tokenni avval muhit o'zgaruvchisidan, bo'lmasa .env fayldan o'qiydi."""
    token = os.environ.get("BOT_TOKEN")
    if not token:
        env_file = settings.BASE_DIR / ".env"
        if env_file.exists():
            for line in env_file.read_text(encoding="utf-8-sig").splitlines():
                line = line.strip()
                if line.startswith("BOT_TOKEN="):
                    token = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
    if not token or "BU_YERGA" in token:
        return None
    return token


def create_bot(token):
    import telebot
    from telebot import types
    from django.contrib.auth import get_user_model
    from authentication.models import Profile

    User = get_user_model()
    bot = telebot.TeleBot(token)

    # ---------- Random username va parol ----------
    def random_username():
        while True:
            name = "user" + "".join(secrets.choice(string.digits) for _ in range(6))
            if not User.objects.filter(username=name).exists():
                return name

    def random_password(length=8):
        chars = string.ascii_letters + string.digits
        return "".join(secrets.choice(chars) for _ in range(length))

    # ---------- Menyu ----------
    def main_menu():
        kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
        kb.add("\U0001F4DD Ro'yxatdan o'tish")
        return kb

    @bot.message_handler(commands=["start"])
    def start(message):
        bot.send_message(message.chat.id, "Xush kelibsiz! Tanlang:", reply_markup=main_menu())

    # ---------- Ro'yxatdan o'tish ----------
    @bot.message_handler(func=lambda m: m.text == "\U0001F4DD Ro'yxatdan o'tish")
    def reg_start(message):
        kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        kb.add(types.KeyboardButton("\U0001F4F1 Raqamni yuborish", request_contact=True))
        bot.send_message(message.chat.id, "Telefon raqamingizni yuboring:", reply_markup=kb)
        bot.register_next_step_handler(message, reg_phone)

    def reg_phone(message):
        if not message.contact or message.contact.user_id != message.from_user.id:
            msg = bot.send_message(message.chat.id, "Iltimos, tugma orqali o'zingizning raqamingizni yuboring.")
            bot.register_next_step_handler(msg, reg_phone)
            return

        phone = message.contact.phone_number.lstrip("+")

        if Profile.objects.filter(phone=phone).exists():
            bot.send_message(message.chat.id,
                             "Bu raqam allaqachon ro'yxatdan o'tgan.",
                             reply_markup=main_menu())
            return

        username = random_username()
        password = random_password()

        user = User.objects.create_user(username=username, password=password)
        Profile.objects.create(user=user, phone=phone, telegram_id=message.from_user.id)

        bot.send_message(
            message.chat.id,
            f"\u2705 Ro'yxatdan o'tdingiz!\n\n"
            f"Username: `{username}`\n"
            f"Parol: `{password}`\n\n"
            f"Shu ma'lumotlar bilan saytga ham kira olasiz. Parolni saqlab qo'ying, u qayta ko'rsatilmaydi.",
            parse_mode="Markdown",
            reply_markup=main_menu(),
        )

    return bot


def run():
    """Botni ishga tushiradi (to'xtamaydi, shuning uchun alohida oqimda chaqiriladi)."""
    token = get_token()
    if not token:
        print("[BOT] BOT_TOKEN topilmadi. Bot ishga tushmadi. Sayt ishlayveradi. "
              ".env faylga BOT_TOKEN=... yozing.")
        return

    bot = create_bot(token)
    print("[BOT] Bot ishga tushdi...")
    bot.infinity_polling(skip_pending=True)