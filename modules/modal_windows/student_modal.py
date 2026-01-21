import discord
import discord.ui as ui

import json

from utils import create_abspath
from config import bot


"""
Цей модуль відповідальний за створення та налаштування модального вікна для входу користувача до тесту у статусі студента
"""


class StudentDataModal(ui.Modal):
    def __init__(self, title: str, user_id: int):
        ui.Modal.__init__(self, title = title)
        
        self.USER_ID = user_id
        
        self.NAME_INPUT = ui.TextInput(label = "Введіть імʼя: ")
        self.CODE_INPUT = ui.TextInput(label = "Введіть код підтвердження: ")
        
        self.add_item(self.NAME_INPUT)
        self.add_item(self.CODE_INPUT)
    
    
    async def on_submit(self, interaction: discord.Interaction):
        
        name = self.NAME_INPUT.value
        code = self.CODE_INPUT.value
        
        try:
            # Отримуємо список активних тестів
            with open(create_abspath("static/json/active_quizzes.json"), "r") as file:
                active_quizzes_list = json.load(file)
            
            # Перебираємо тести з усіх активних, щоб отримати тест до якого підключився студент
            for quiz in active_quizzes_list:
                # Перевіряємо код підтвердження
                if code == quiz["code"]:
                    
                    students_list: list = quiz["students_list"]
                    students_list.append({
                        "username": name, 
                        "user_id": str(self.USER_ID),
                        "correct_count": 0
                    })
                    
                    title = quiz["title"]
                    code = quiz["code"]
                    mentor_id = quiz["mentor_id"]
                    message_id = quiz["message_id"]
                    
                    message_text = (
                        "Ви увійшли до тесту!"
                        "\nЧекайте на його початок"
                    )
                    
                    student_names_list = []
                    
                    for student in students_list:
                        student_names_list.append(student["username"])
                    
                    # Відкриваємо файл з активними тестами для того щоб зберегти студента в тесті, до якого він приєднався
                    with open(create_abspath("static/json/active_quizzes.json"), "w") as file:
                        
                        json.dump(
                            obj = active_quizzes_list,
                            fp = file,
                            indent = 4,
                            ensure_ascii = False
                        )
                    
                    # Получаем объект пользователя ментора, который запустил тот тест, в который вошел по коду студент
                    mentor = await bot.fetch_user(mentor_id)
                    
                    # Получаем DMChannel (Direct Message Channel) - личку с ментором
                    mentor_dm = await mentor.create_dm()
                    
                    try:
                        # С помощью объекта канала (лички) с ментором получаем нужное сообщение в нём
                        message = await mentor_dm.fetch_message(message_id)
                        
                        members_text = ""
                        
                        for st_name in student_names_list:
                            members_text += f"\n{st_name}"
                        
                        # Редактируем полученное сообщение, обновив его и добавив вошедшего студента
                        await message.edit(
                            content = f"Запущено тест: {title}"
                            f"\nКод входу до тесту: {code}"
                            "\n\nУчасники тесту:"
                            f"{members_text}"
                        )
                    except Exception as error:
                        print("\n", f"Помилка під час оновлення списку учасників запущеного тесту: {error}", "\n")
                    
                    break
                else:
                    message_text = "Вхід до тесту неуспішний"
                    
                    continue
            
            await interaction.response.send_message(message_text)
        
        except Exception as error:
            print("\n", f"Помилка під час роботи із JSON файлом активних тестів: {error}", "\n")
