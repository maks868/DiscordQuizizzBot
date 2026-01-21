import discord
import discord.ui as ui

import os

from utils import create_abspath
from .create_lobby_handler import create_lobby_callback_handler


"""
Цей модуль відповідальний за демонстрацію наявний тестів ментору, щоб він мав змогу їх запустити
Кожен тест відображується як кнопка у View-компоненті, тести отримуються зі static/json/quizzes/
"""


async def show_quizzes_callback_handler(interaction: discord.Interaction):
    
    view = ui.View()
    
    json_files_list = os.listdir(create_abspath("static/json/quizzes"))
    
    # Перебираємо усі файли з наявними тестами та створюємо кнопки, що дозволяють запустити кожен з них
    for filename in json_files_list:
        button = ui.Button(label = filename)
        button.callback = lambda interaction, filename = filename: create_lobby_callback_handler(interaction, filename)
        view.add_item(button)
    
    await interaction.response.send_message("Тести, що можна запустити: ", view = view)
