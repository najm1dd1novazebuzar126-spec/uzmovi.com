import os
import sys
import threading

from django.apps import AppConfig


class AuthenticationConfig(AppConfig):
    name = 'authentication'

    def ready(self):
        # Bot faqat "python manage.py runserver" paytida ishga tushadi
        # (migrate, makemigrations, shell va boshqa buyruqlarda ishlamaydi).
        if 'runserver' not in sys.argv:
            return

        # runserver o'zini ikki marta ishga tushiradi (autoreloader).
        # Botni faqat asosiy (ishchi) jarayonda ishga tushiramiz.
        if os.environ.get('RUN_MAIN') != 'true' and '--noreload' not in sys.argv:
            return

        from .telegram_bot import run
        threading.Thread(target=run, name='telegram-bot', daemon=True).start()
