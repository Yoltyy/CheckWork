import os
from aiogram import Bot, Dispatcher, Router
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv

load_dotenv()

API = os.getenv('API')

bot = Bot(token=API)
dp = Dispatcher(storage=MemoryStorage())
router = Router()