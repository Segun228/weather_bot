from app.handlers.router import router
import datetime


from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram import F

from app.keyboards import inline as inline_keyboards
from app.keyboards import answer as answer_keyboards


from app.requests.get_cat_photo import get_cat_photo
from app.requests.get_weather import get_weather
from app.states.states import City
from aiogram.fsm.context import FSMContext

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.reply("Привет! 👋")
    await message.answer("Я много что умею 👇", reply_markup=inline_keyboards.main)

@router.callback_query(F.data == "main")
async def back(callback: CallbackQuery):
    await callback.answer('')
    await callback.message.answer(
        "Выберите нужную функцию 👇",
        reply_markup = inline_keyboards.main
    )


@router.message(F.text == "Котики")
async def get_cats(message: Message):
    img_data = await get_cat_photo()
    if not img_data or img_data is None:
        await message.answer(text="Извини, сейчас нет котика для тебя 😿", reply_markup=inline_keyboards.back)
    await message.answer_photo(photo=img_data, caption="Вот твой котик 😻", reply_markup=inline_keyboards.cats)


@router.callback_query(F.data == "get_cat")
async def callback_get_cats(callback: CallbackQuery):
    await callback.bot.send_chat_action(
        chat_id=callback.message.chat.id,
        action="upload_photo"
    )
    img_data = await get_cat_photo()
    if not img_data or img_data is None:
        await callback.message.answer(text="Извини, сейчас нет котика для тебя 😿", reply_markup=inline_keyboards.back)
    await callback.message.answer_photo(photo=img_data, caption="Вот твой котик 😻", reply_markup=inline_keyboards.cats)


@router.callback_query(F.data == "contacts")
async def callback_get_contacts(callback: CallbackQuery):
    await callback.message.answer(text="Наши контакты:\n @dianabol_metandienon_enjoyer \n\n https://github.com/Segun228", reply_markup=inline_keyboards.back)


@router.message(F.text == "contacts")
async def message_get_contacts(message: Message):
    await message.answer(text="Наши контакты:\n @dianabol_metandienon_enjoyer \n\n https://github.com/Segun228", reply_markup=inline_keyboards.back)


@router.message(F.text == "help")
async def message_get_contacts(message: Message):
    await message.answer(text="Можете написать менеджеру\n\n@dianabol_metandienon_enjoyer", reply_markup=inline_keyboards.back)


async def ask_city(message: Message, state: FSMContext):
    await message.answer("Введите название города на английском, в котором хотите узнать погоду 🏙️")
    await state.set_state(City.city)

@router.callback_query(F.data == "weather")
async def callback_get_weather(callback: CallbackQuery, state: FSMContext):
    await ask_city(callback.message, state)
    await callback.answer()

@router.message(F.text.lower() == "weather")
async def message_get_weather(message: Message, state: FSMContext):
    await ask_city(message, state)

@router.message(City.city)
async def cmd_get_city(message: Message, state: FSMContext):
    city_name = message.text.strip()
    await state.update_data(city=city_name)

    data = get_weather(city_name) 
    await state.clear()

    if not data:
        await message.answer("Ничего не найдено 🤷‍♂️", reply_markup=inline_keyboards.back)
        return

    city = data["name"]
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]
    wind_speed = data["wind"]["speed"]
    sunrise = datetime.datetime.fromtimestamp(data["sys"]["sunrise"])
    sunset = datetime.datetime.fromtimestamp(data["sys"]["sunset"])

    await message.answer(
        text=(
            f"Вот погода в {city}:\n\n"
            f"🌡️ Температура: {temp}°C\n"
            f"🌬️ Чувствуется как: {feels}°C\n"
            f"💧 Влажность: {humidity}%\n"
            f"💨 Давление: {pressure} гПа\n"
            f"🌪️ Скорость ветра: {wind_speed} м/с\n"
            f"☀️ Восход: {sunrise:%H:%M}\n"
            f"🌇 Закат: {sunset:%H:%M}\n\n"
            f"Хорошего дня! 😊"
        ),
        reply_markup=inline_keyboards.weather
    )


@router.message()
async def all_other_messages(message: Message):
    await message.answer("Неизвестная команда 🧐")