"""Разовая генерация StringSession (Telethon) для секрета GitHub TG_ADMIN_SESSION.

Как использовать один раз на своём компьютере:
1. Получите api_id и api_hash на https://my.telegram.org (раздел API development tools)
   под аккаунтом администратора канала @eslavia_opt (с правом удаления сообщений).
2. Установите Telethon: pip install telethon
3. Запустите: python3 tools/admin-api/gen_tg_session.py
4. Введите номер телефона и код подтверждения Telegram (и облачный пароль, если включён).
5. Скопируйте выведенную строку в GitHub → Settings → Secrets and variables → Actions:
   - TG_API_ID
   - TG_API_HASH
   - TG_ADMIN_SESSION

Скрипт не создаёт файлов .session на диске и не сохраняет секреты в репозиторий.
"""
from __future__ import annotations

import os
import sys


def main() -> None:
    try:
        from telethon.sync import TelegramClient
        from telethon.sessions import StringSession
    except ImportError:
        sys.exit("Сначала установите Telethon: pip install telethon")

    api_id_raw = (os.environ.get("TG_API_ID") or input("TG_API_ID: ")).strip()
    api_hash = (os.environ.get("TG_API_HASH") or input("TG_API_HASH: ")).strip()
    if not api_id_raw.isdigit() or not api_hash:
        sys.exit("Укажите корректные числовой TG_API_ID и непустой TG_API_HASH")

    with TelegramClient(StringSession(), int(api_id_raw), api_hash) as client:
        session_str = client.session.save()

    print("\nСкопируйте эту строку в GitHub Secret TG_ADMIN_SESSION (никому не пересылайте):\n")
    print(session_str)


if __name__ == "__main__":
    main()
