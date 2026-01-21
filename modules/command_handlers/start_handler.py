import discord.ui as ui
import discord.ext.commands as commands

from config import bot
from ..callback_handlers import student_callback_handler, mentor_callback_handler


"""
Цей модуль відповідальний за стартову команду бот
У відповідь на неї бот пропонує обрати статус під яким користувач буде користуватись ботом - ментора або студент
Якщо ментор - користувач має знати логін та пароль від свого менторського акаунту
Якщо студент - користувач має вказати власне імʼя та код підтвердження для входу у тест, який він проходитиме як студент
"""


@bot.command("start")
async def start_command_handler(message: commands.Context):
    
    view = ui.View()
    
    student_button = ui.Button(label = "студент")
    mentor_button = ui.Button(label = "ментор")
    
    student_button.callback = student_callback_handler
    mentor_button.callback = mentor_callback_handler
    
    view.add_item(student_button)
    view.add_item(mentor_button)
    
    await message.send(
        content = "Вітаємо!"
        "\nЦе QuizizzBot студентів WorldIT Academy, що здатен проводити тести у самому чаті вашого Discord-серверу"
        "\n\nОберіть за кого хочете зайти:",
        view = view
    )

