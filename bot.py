from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio

from config import BOT_TOKEN, ADMIN_ID

from agent import ask_agent

from memory import (
    init_db,
    save_message,
    get_history,
    clear_memory,
    get_stats,
    get_users
)

from modes import set_mode

from keyboard import menu



# =====================
# CONFIG
# =====================

bot = Bot(
    token=BOT_TOKEN
)

dp = Dispatcher()



# =====================
# START
# =====================

@dp.message(Command("start"))
async def start(message: types.Message):

    await message.answer(
        "🦊 Привет! Я IceFox Agent\n\n"
        "Выбери режим 👇",
        reply_markup=menu
    )



# =====================
# HELP
# =====================

@dp.message(Command("help"))
async def help_cmd(message: types.Message):

    await message.answer(
        """
🦊 IceFox Agent

/start — запуск
/help — помощь
/clear — очистить память
/admin — админка

Примеры:

запомни мой проект FoxAI

calc 10*5

сколько времени
"""
    )



# =====================
# CLEAR
# =====================

@dp.message(Command("clear"))
@dp.message(lambda m: m.text == "🧹 Очистить память")
async def clear(message: types.Message):

    clear_memory(
        message.from_user.id
    )


    await message.answer(
        "🧹 Память очищена",
        reply_markup=menu
    )



# =====================
# ADMIN
# =====================

@dp.message(Command("admin"))
async def admin(message: types.Message):

    if message.from_user.id != int(ADMIN_ID):

        await message.answer(
            "🛡 Нет доступа"
        )

        return


    users, messages = get_stats()


    await message.answer(
        f"""
🦊 IceFox Admin

🟢 Online

👥 Пользователи: {users}

💬 Сообщения: {messages}

/users
/broadcast текст
"""
    )



# =====================
# USERS
# =====================

@dp.message(Command("users"))
async def users_cmd(message: types.Message):

    if message.from_user.id != int(ADMIN_ID):
        return


    users = get_users()


    text = "👥 Пользователи:\n\n"


    for user in users:

        text += f"{user}\n"


    await message.answer(text)



# =====================
# BROADCAST
# =====================

@dp.message(Command("broadcast"))
async def broadcast(message: types.Message):

    if message.from_user.id != int(ADMIN_ID):
        return


    text = message.text.replace(
        "/broadcast",
        ""
    ).strip()


    if not text:

        await message.answer(
            "Напиши текст после команды"
        )

        return


    count = 0


    for user in get_users():

        try:

            await bot.send_message(
                user,
                "📢 От админа:\n\n" + text
            )

            count += 1

        except:

            pass


    await message.answer(
        f"✅ Отправлено: {count}"
    )



# =====================
# MODES BUTTONS
# =====================

@dp.message(
    lambda m: m.text in [
        "🧠 Чат",
        "📚 Учёба",
        "💻 Код",
        "✍️ Текст"
    ]
)
async def change_mode(message: types.Message):

    set_mode(
        message.from_user.id,
        message.text
    )


    await message.answer(
        "✅ Режим включён:\n"
        + message.text,
        reply_markup=menu
    )



# =====================
# CHAT
# =====================

@dp.message()
async def chat(message: types.Message):

    if not message.text:
        return


    user_id = message.from_user.id


    try:

        history = get_history(
            user_id
        )


        answer = await ask_agent(
            history,
            message.text,
            user_id
        )


        save_message(
            user_id,
            "user",
            message.text
        )


        save_message(
            user_id,
            "assistant",
            answer
        )


        await message.answer(
            "🦊 " + answer,
            reply_markup=menu
        )


    except Exception as e:

        print(
            "ERROR:",
            e
        )


        await message.answer(
            "⚠️ Ошибка агента"
        )



# =====================
# RUN
# =====================

async def main():

    init_db()


    print(
        "🦊 IceFox Agent запущен"
    )


    await dp.start_polling(
        bot
    )



if __name__ == "__main__":

    asyncio.run(main())