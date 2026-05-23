from aiogram.types import ReplyKeyboardMarkup,InlineKeyboardMarkup,KeyboardButton,InlineKeyboardButton

k_button=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Admin bilan bog'lanish")
        ,KeyboardButton(text="Admin telefon nomeri")]
    ],
    resize_keyboard=True
)
e_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Ha✅", callback_data="ha")],
        [InlineKeyboardButton(text="Yo'q❌", callback_data="yoq")]
    ]
)
    



