import asyncio
import logging
from bot import bot, dp, router
from database import init_db

logging.basicConfig(level=logging.INFO)


async def main():
    import handlers

    init_db()

    dp.include_router(router)

    print('Бот запущен')

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())