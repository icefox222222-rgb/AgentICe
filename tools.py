import datetime
import random


def use_tools(text):

    text = text.lower()


    # время

    if "время" in text:

        return (
            "⏰ Сейчас "
            + datetime.datetime.now()
            .strftime("%H:%M")
        )


    # дата

    if "дата" in text:

        return (
            "📅 Сегодня "
            + datetime.datetime.now()
            .strftime("%d.%m.%Y")
        )


    # рандом

    if "рандом" in text:

        return (
            "🎲 Твоё число: "
            + str(random.randint(1,100))
        )


    # калькулятор

    if text.startswith("calc "):

        try:

            expression = text.replace(
                "calc ",
                ""
            )

            result = eval(expression)

            return (
                "🧮 Ответ: "
                + str(result)
            )

        except:

            return "❌ Не смог посчитать"



    return None