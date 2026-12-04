import asyncio
from aiogram import Bot

async def main():
    bot = Bot(token="8947599510:AAEciMhh0FvJT8jA0H5l5u9P5t9p6X7Y8Z9a")  # @An_exe_bot ka token
    await bot.delete_webhook(drop_pending_updates=True)
    print("✅ Webhook deleted!")
    await bot.session.close()

asyncio.run(main())
