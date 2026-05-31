from aiogram.fsm.state import State, StatesGroup


class PollState(StatesGroup):
    choosing_poll = State()
    answering = State()