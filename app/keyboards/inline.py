from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def create_main_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Погода 🌦️", callback_data="weather"))
    builder.add(InlineKeyboardButton(text="Котики 🐱", callback_data="get_cat"))
    builder.add(InlineKeyboardButton(text="Контакты 📞", callback_data="contacts"))
    builder.add(InlineKeyboardButton(text="Помощь ❓", callback_data="help"))
    builder.adjust(2)
    return builder.as_markup()

def create_back_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Главное меню 🏠", callback_data="main"))
    return builder.as_markup()

def create_cats_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Ещё котика! 😻", callback_data="get_cat"))
    builder.add(InlineKeyboardButton(text="Главное меню 🏠", callback_data="main"))
    builder.adjust(1)
    return builder.as_markup()

def create_weather_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Выбрать другой город 🏙️", callback_data="weather"))
    builder.add(InlineKeyboardButton(text="Главное меню 🏠", callback_data="main"))
    builder.adjust(1)
    return builder.as_markup()

main = create_main_keyboard()
back = create_back_keyboard()
cats = create_cats_keyboard()
weather = create_weather_keyboard()