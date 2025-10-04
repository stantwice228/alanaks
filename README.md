# Telegram Mini App Starter

This project demonstrates a basic Telegram Mini App (Web App) and a sample Telegram bot using Python (aiogram).

## Structure
- `index.html`, `style.css`, `app.js`: The web app shown inside Telegram.
- `bot_example.py`: Example Python bot that sends a button to open the web app.

## Steps to Use

### 1. Register a Telegram Bot
- Talk to [@BotFather](https://t.me/BotFather) in Telegram.
- Create a new bot and get the token.

### 2. Deploy the Web App
- Host the contents of this folder (`index.html`, `style.css`, `app.js`) on a public server (e.g., Vercel, Netlify, GitHub Pages).
- Update `WEB_APP_URL` in `bot_example.py` with your deployed web app URL.

### 3. Run the Bot
- Install dependencies: `pip install aiogram`
- Set your bot token as an environment variable or replace `YOUR_BOT_TOKEN_HERE` in `bot_example.py`.
- Run: `python bot_example.py`

### 4. Test
- Open your bot in Telegram, send `/start`, and click the button to open the Mini App.

## Resources
- [Telegram Web Apps Docs](https://core.telegram.org/bots/webapps)
- [aiogram Docs](https://docs.aiogram.dev/en/latest/)
