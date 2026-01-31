from aiogram.fsm.state import State, StatesGroup

class ReservState(StatesGroup):
    first_name = State()
    last_name = State()
    age = State()