from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


menu = ReplyKeyboardMarkup(
    keyboard=[

        [
            KeyboardButton(
                text="🧠 Чат"
            ),
            KeyboardButton(
                text="📚 Учёба"
            )
        ],

        [
            KeyboardButton(
                text="💻 Код"
            ),
            KeyboardButton(
                text="✍️ Текст"
            )
        ],

        [
            KeyboardButton(
                text="🧹 Очистить память"
            )
        ]

    ],

    resize_keyboard=True
)