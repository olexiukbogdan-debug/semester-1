# Лабораторна робота 7 — Telegram echo bot

Бот повторює текстові повідомлення, які отримує. Токен завантажується зі
.env-файлу та не зберігається в коді.

## Налаштування

1. Перейдіть у папку `lab7`.
2. Створіть `.env` на основі `.env.example` і вкажіть у ньому токен бота:

   ```dotenv
   BOT_TOKEN=your_telegram_bot_token_here
   ```

3. Встановіть залежності:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Запуск

Із кореня репозиторію запустіть:

```bash
python lab7/main.py
```
