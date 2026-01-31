from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram import F

from fsm import ReservState
from bot import router
import database


@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    await message.answer("Привет! Как вас зовут?")
    await state.set_state(ReservState.first_name)


@router.message(ReservState.first_name)
async def process_name(message: Message, state: FSMContext):
    # Простая валидация имени
    if not message.text or len(message.text.strip()) < 2:
        await message.answer("Пожалуйста, введите корректное имя (минимум 2 символа)")
        return

    await state.update_data(first_name=message.text.strip())
    await message.answer("Какая у вас фамилия?")
    await state.set_state(ReservState.last_name)


@router.message(ReservState.last_name)
async def process_last_name(message: Message, state: FSMContext):
    # Простая валидация фамилии
    if not message.text or len(message.text.strip()) < 2:
        await message.answer("Пожалуйста, введите корректную фамилию (минимум 2 символа)")
        return

    await state.update_data(last_name=message.text.strip())
    await message.answer("Сколько вам лет?")
    await state.set_state(ReservState.age)


@router.message(ReservState.age)
async def process_age(message: Message, state: FSMContext):
    age_text = message.text.strip()

    try:
        age = int(age_text)
    except ValueError:
        await message.answer("Возраст должен быть числом! Введите еще раз:")
        return

    if age < 0 or age > 120:
        await message.answer("Возраст должен быть от 0 до 100! Введите еще раз:")
        return

    data = await state.get_data()
    first_name = data.get('first_name')
    last_name = data.get('last_name')

    database.save_user_data(first_name, last_name, age)

    await message.answer(
        f"✅ Данные успешно сохранены!\n\n"
        f"📋 Ваши данные:\n"
        f"• Имя: {first_name}\n"
        f"• Фамилия: {last_name}\n"
        f"• Возраст: {age}\n\n"
        f"💾 Сохранено в:\n"
        f"• users.db (SQLite база)\n"
        f"• users.json (JSON файл)\n"
        f"• users.csv (CSV таблица)"
    )

    await state.clear()