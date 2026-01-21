import discord
import discord.ui as ui

import io
import json

from utils import create_abspath, create_code
from .start_quiz_handler import start_quiz_callback_handler


"""
В цьому модулі прописане обрання тесту для його подальшого запуску
Саме на цьому етапі створюється "лобі" для студентів що підключаються до тесту
Саме тут збираються студенти для подальшого проходження ними тесту
"""


async def create_lobby_callback_handler(interaction: discord.Interaction, filename: str):
    
    view = ui.View()
    
    try:
        # Відкриваємо файл з тестом, що було обрано ментором
        with open(create_abspath(f"static/json/quizzes/{filename}")) as quiz_file:
            content = json.load(quiz_file)
            
            quiz_title = content["title"]
            code = create_code()
            
            start_quiz_button = ui.Button(label = "Почати тест")
            start_quiz_button.callback = lambda interaction, filename = filename, code = code: start_quiz_callback_handler(interaction, filename, code)
            
            view.add_item(start_quiz_button)
            
            try:
                # Відкриваємо файл з активними тестами, щоб додати туди запущений тест
                with open(create_abspath("static/json/active_quizzes.json"), "r+") as active_quizzes_file:
                    active_quizzes_file: io.FileIO
                    active_quizzes_list: list = json.load(active_quizzes_file)
                    
                    await interaction.response.send_message(
                        f"Запущено тест: {quiz_title}"
                        f"\nКод входу до тесту: {code}",
                        view = view
                    )
                    
                    # Отримуємо обʼєкт повідомлення, шо буле надіслано у відповідь на обрання тесту
                    # Так як interaction.response дозволяє надіслати лише 1 повідомлення, 
                    # метод .original_response() дозволяє отримати це повідомлення
                    message = await interaction.original_response()
                    
                    quiz_obj = {
                        "title": quiz_title,
                        "code": code,
                        "mentor_id": interaction.user.id,
                        "message_id": message.id,
                        "students_list": []
                    }
                    
                    active_quizzes_list.append(quiz_obj)
                    
                    active_quizzes_file.seek(0)
                    active_quizzes_file.truncate()
                    
                    json.dump(
                        obj = active_quizzes_list,
                        fp = active_quizzes_file,
                        indent = 4,
                        ensure_ascii = False
                    )
            except Exception as error:
                print("\n", f"Помилка під час запуску тесту: {error}", "\n")
                
                await interaction.response.send_message(
                    f"Тест {quiz_title} не вдалося запустити"
                    "\nВиникла помилка"
                )
    
    except Exception as error:
        print("\n", f"Помилка під час читання контенту файлу із тестом: {filename}: {error}", "\n")
        
        await interaction.response.send_message(
            "Упс! Виникла помилка"
            "\nМожливо, проблема у тому що файл нічого не містить всередині"
        )
