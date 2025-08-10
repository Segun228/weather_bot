from aiogram.types import KeyboardButton
from aiogram.types import ReplyKeyboardMarkup

main = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Погода",), KeyboardButton(text="Котики")],
        [KeyboardButton(text="Помощь"), KeyboardButton(text="Контакты")]
    ],
    resize_keyboard=True,
)