from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import Command
from asyncio import run
from buttons import k_button
from buttons import e_button
from aiogram.types import CallbackQuery
TOKEN="8668840644:AAHfQ_7pFEixCl0TkchZVrAhU2hVKKYT0Rs"
bot=Bot(token=TOKEN)
dp=Dispatcher()
 
@dp.message(F.text=="Admin bilan bog'lanish")
async def adminga_boglanish(message:types.Message):
   await message.answer("Xurmatli foydalonuvchi adminga xabar yozish uchun buni boshing 👉 @E_227")
   await message.answer("Yana nimadir qilasizmi?",reply_markup=e_button)

@dp.callback_query(F.data=="ha")
async def ha_handler(callback: CallbackQuery):
    await callback.message.answer("Yaxshi unda bir nima qiling!")


@dp.callback_query(F.data=="yoq")
async def yoq_handler(callback: CallbackQuery):
    await callback.message.answer("Unda xayr👋")


@dp.message(F.text=="Admin telefon nomeri")
async def admin_telefon_raqami(message:types.Message):
    await message.answer("Adminning telefon raqami 👉 +998770631029")
    await message.answer("Yana nimadir qilasizmi?",reply_markup=e_button)

@dp.callback_query(F.data=="ha")
async def ha_handler(callback: CallbackQuery):
    await callback.message.answer("Yaxshi unda bir nima qiling!")


@dp.callback_query(F.data=="yoq")
async def yoq_handler(callback: CallbackQuery):
    await callback.message.answer("Unda xayr👋")


@dp.message(Command("start"))
async def start(message:types.Message):
    await message.answer(f"Salom {message.from_user.full_name}",reply_markup=k_button)



async def main():
    await dp.start_polling(bot)

run(main())    