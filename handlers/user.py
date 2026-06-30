from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from keyboards.reply import main_menu
from keyboards.inline import courses_keyboard, register_keyboard
from aiogram import F
from config import ADMIN_ID

from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

# import database.requests as rq
router = Router()

class Registration(StatesGroup):
    name = State()
    age = State()
    course = State()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Добро пожаловать в Intellect Academy!",
        reply_markup=main_menu
    )
    
@router.message(F.text.lower() == "📞 контакты")
async def reply_contacts(message: Message):
    await message.reply("""
        👨🏼 Менеджер: +996556969896\n                
        📍Адрес: ул Ж Бакиева 16 Кайнар БЦ 2 этаж                
                        """)

@router.message(F.text.lower() == "📚 курсы")
async def reply_courses(message:Message):
    await message.answer("Наши курсы:", reply_markup=courses_keyboard)

courses_info = {
    "course_english": {
        "id": 1,
        "name": "📚 Английский язык",
        "description": "Изучение английского языка для детей и взрослых от начального до продвинутого уровня.",
        "price": 3000,
        "duration": 3
    },
    "course_python": {
        "id": 2,
        "name": "🐍 Python-разработка",
        "description": "Изучение программирования на Python: основы, ООП, работа с базами данных и создание проектов.",
        "price": 4000,
        "duration": 4
    },
    "course_frontend": {
        "id": 3,
        "name": "💻 Frontend-разработка",
        "description": "Создание современных веб-сайтов с использованием HTML, CSS, JavaScript и React.",
        "price": 4000,
        "duration": 4
    },
    "course_backend": {
        "id": 4,
        "name": "⚙️ Backend-разработка",
        "description": "Разработка серверной части приложений на Python и Django, работа с API и базами данных.",
        "price": 4500,
        "duration": 5
    },
    "course_math": {
        "id": 5,
        "name": "🧮 Математика",
        "description": "Подготовка по школьной программе, ОРТ и олимпиадной математике.",
        "price": 2500,
        "duration": 3
    },
    "course_school": {
        "id": 6,
        "name": "🎒 Подготовка к школе",
        "description": "Обучение чтению, письму, математике и развитие логического мышления для дошкольников.",
        "price": 2500,
        "duration": 3
    },
    "course_kyrgyz": {
        "id": 7,
        "name": "🇰🇬 Кыргызский язык",
        "description": "Изучение кыргызского языка для школьников и взрослых.",
        "price": 2500,
        "duration": 3
    },
    "course_russian": {
        "id": 8,
        "name": "🇷🇺 Русский язык",
        "description": "Изучение русского языка, грамматики и подготовка к экзаменам.",
        "price": 2500,
        "duration": 3
    }
}

@router.callback_query(F.data.startswith("course_"))
async def course_handler(callback: CallbackQuery):
    for i in courses_info:
        if i == callback.data:
            price = courses_info[i]["price"]
            descr = courses_info[i]["description"]
            duration = courses_info[i]["duration"]
            await callback.message.reply(text=f"Курс длится: {duration}\nОписание: {descr}\nСтоимость: {price} сом", reply_markup=register_keyboard(i))
            

@router.callback_query(F.data.startswith("register_"))
async def register(callback: CallbackQuery, state: FSMContext):
    
    print(callback.data)
    await state.set_state(Registration.name)
    await callback.message.reply("Введите ваше ФИО")

@router.message(Registration.name)
async def register_second(message: Message, state: FSMContext):
    await state.update_data(name = message.text)
    await state.set_state(Registration.age)
    await message.answer("Введите ваш возраст")
    
@router.message(Registration.age)
async def register_third(message: Message, state: FSMContext):
    await state.update_data(age = message.text)
    await state.set_state(Registration.course)
    await message.answer("Введите курс")
    
@router.message(Registration.course)
async def register_fourth(message: Message, state: FSMContext):
    await state.update_data(course = message.text)
    data = await state.get_data()
    text = f"ФИО: {data['name']}\nВозраст: {data['age']}\nЗаписаны на куср: {data['course']}"
    await message.bot.send_message(chat_id=ADMIN_ID, text=text)
    await message.answer(text)   

    await state.clear()