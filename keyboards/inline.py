from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

hello_btn = InlineKeyboardMarkup(
    inline_keyboard = [
        [InlineKeyboardButton(text="Привет", callback_data="hello")],
        [InlineKeyboardButton(text="Пока", callback_data="bye")],
    ]
)


courses = {
    "course_english": "📚 Английский язык",
    "course_python": "🐍 Python-разработка",
    "course_frontend": "💻 Frontend-разработка",
    "course_backend": "⚙️ Backend-разработка",
    "course_math": "🧮 Математика",
    "course_school": "🎒 Подготовка к школе",
    "course_kyrgyz": "🇰🇬 Кыргызский язык",
    "course_russian": "🇷🇺 Русский язык"
}
inline_keyboards = []

for key in courses:
    btn = [
        InlineKeyboardButton(
            text=courses[key],
            callback_data=key
        ),
    ]
    inline_keyboards.append(btn)


courses_keyboard = InlineKeyboardMarkup(
    inline_keyboard=inline_keyboards
)

def register_keyboard(course):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📝 Записаться",
                    callback_data=f"register_{course}"
                )
            ]
        ]
)