import discord

import io
import json

from utils import create_abspath
from config import bot


"""
В цьому модулі налаштоване завершення тесту ментором по натисканню кнопки "Завершити тест"
Тест можна завершити лише під час його проходження. По завершенню, результати тесту надсилаються як ментору, так і кожному зі студентів
Також, по завершенню тесту його буде видалено з файлу active_quizzes.json у пакеті static/json/
"""


async def finish_quiz_callback_handler(interaction: discord.Interaction, code: str, message: discord.Message):
    
    await interaction.response.defer(ephemeral = True)
    
    with open(create_abspath(f"static/json/active_quizzes.json"), "r+") as file:
        file: io.FileIO
        quizzes_list: list = json.load(file)
        
        # Перебираємо усі запущені тести для пошуку того, що хоче завершити ментор
        for quiz in quizzes_list:
            # Перевіряємо код підтвердження тесту
            if code == quiz["code"]:
                students_list = quiz["students_list"]
                
                members_progress_text = ""
                
                # Розсилаємо кожному студенту із завершеного тесту повідомлення про його закінчення
                for student in students_list:
                    student_user = await bot.fetch_user(student["user_id"])
                    student_dm = await student_user.create_dm()
                    
                    await student_dm.send(
                        content = "Тест завершено"
                        f"\nВаша кількість правильних відповідей: {student["correct_count"]}",
                        view = None
                    )
                    
                    members_progress_text += f"\n{student["username"]} - {student["correct_count"]} правильних відповідей"
                
                await message.edit(
                    content = "Прогрес студентів: "
                    f"{members_progress_text}",
                    view = None
                )
                
                # Видаляємо quiz
                quizzes_list.remove(quiz)
                
                file.seek(0)
                file.truncate()
                
                json.dump(obj = quizzes_list, fp = file, indent = 4, ensure_ascii = False)
                
                break
