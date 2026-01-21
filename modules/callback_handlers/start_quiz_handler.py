import discord
import discord.ui as ui

import io
import json

from utils import create_abspath
from config import bot

from .finish_quiz_handler import finish_quiz_callback_handler


"""
Цей модуль відповідає за запуск обраного тесту ментором
Також тут прописана логіка проходження тесту студентами, більша частина якої міститься у класі AnswerButton
"""


class AnswerButton(ui.Button):
    def __init__(self, label: str, quiz_filename: str, question_id: int, code: str, mentor_id: int, mentor_message_id: int):
        super().__init__(label = label)
        
        
        self.ANSWER = label
        self.QUIZ_FILENAME = quiz_filename
        self.QUESTION_ID = question_id
        self.CODE = code
        
        self.MENTOR_ID = mentor_id
        self.MENTOR_MESSAGE_ID = mentor_message_id
        
        self.STUDENT_COUNT = 0
    
    
    async def callback(self, interaction: discord.Interaction):
        
        self.MESSAGE_ID = interaction.message.id
        self.STUDENT_ID = interaction.user.id
        
        try:
            # Відкриваємо файл з тестом, що зараз проходить студент. Аби отримати текст та відповіді наступного питання
            with open(create_abspath(f"static/json/quizzes/{self.QUIZ_FILENAME}")) as file:
                
                await interaction.response.defer(ephemeral = True)
                
                quiz_dict = json.load(file)
                question = quiz_dict["questions"][f"{self.QUESTION_ID}"]
                
                # Перевірка правильності наданої студентом відповіді
                if self.ANSWER == question["correct"]:
                    # Відкриваємо файл з активними тестами, щоб у тесті який студент проходить зберегти його правильну відповідь
                    with open(create_abspath(f"static/json/active_quizzes.json"), "r+") as file:
                        file: io.FileIO
                        quizzes_list = json.load(file)
                        
                        for quiz in quizzes_list:
                            # Перевіряємо код підтвердження тесту щоб отримати саме той що потрібен
                            if self.CODE == quiz["code"]:
                                students_list = quiz["students_list"]
                                
                                for student in students_list:
                                    # Перевіряємо id студента, щоб зарахувати правильну відповідь потрібному студенту
                                    if str(self.STUDENT_ID) == student["user_id"]:
                                        student["correct_count"] += 1
                                        
                                        file.seek(0)
                                        file.truncate()
                                        
                                        json.dump(obj = quizzes_list, fp = file, indent = 4, ensure_ascii = False)
                else:
                    print("Неправильно")
                
                # Отримання наступного питання
                next_question_id = int(self.QUESTION_ID) + 1
                
                last_key = next(reversed(quiz_dict["questions"]))
                
                # Отримання повідомлення з текстом питань та їх відповідями
                try:
                    student = await bot.fetch_user(self.STUDENT_ID)
                    student_dm = await student.create_dm()
                    
                    message = await student_dm.fetch_message(self.MESSAGE_ID)
                except Exception as error:
                    print("\n", f"Помилка під час переходу до наступного питання: {error}", "\n")
                
                
                if next_question_id <= int(last_key):
                    next_question = quiz_dict["questions"][str(next_question_id)]
                    
                    # Створення View для клавіатури із варіантами відповіді на наступне питання
                    answers_view = ui.View()
                    answers_list = next_question["answers"]
                    
                    # Створюємо кнопки для кожної відповіді та додаємо їх до View
                    for answer in answers_list:
                        answer_btn = AnswerButton(
                            label = answer,
                            quiz_filename = self.QUIZ_FILENAME,
                            question_id = next_question_id,
                            code = self.CODE,
                            mentor_id = self.MENTOR_ID,
                            mentor_message_id = self.MENTOR_MESSAGE_ID
                        )
                        answers_view.add_item(answer_btn)
                    
                    # Оновлення повідомлення студента текстом наступного питання
                    if message:
                        await message.edit(
                            content = f"{next_question["text"]}",
                            view = answers_view
                        )
                    
                    mentor = await bot.fetch_user(self.MENTOR_ID)
                    
                    # Перевіряємо чи було отримано ментора
                    if mentor:
                        mentor_dm = await bot.create_dm(mentor)
                        mentor_message = await mentor_dm.fetch_message(self.MENTOR_MESSAGE_ID)
                        
                        if mentor_message:
                            # Відкриваємо файл з активними тестами щоб отримати кількість правильних відповідей в студентів, що проходять тест
                            with open(create_abspath(f"static/json/active_quizzes.json"), "r+") as file:
                                file: io.FileIO
                                quizzes_list = json.load(file)
                                
                                for quiz in quizzes_list:
                                    if self.CODE == quiz["code"]:
                                        students_list = quiz["students_list"]
                                        
                                        members_progress_text = ""
                                        
                                        # Отримуємо правильні відповіді кожного студента та зберігаємо їх у змінній в потрібному форматі
                                        for student in students_list:
                                            members_progress_text += f"\n{student["username"]} - {student["correct_count"]} правильних відповідей"
                                        
                                        finish_quiz_view = ui.View()
                                        finish_quiz_button = ui.Button(label = "Завершити тест")
                                        finish_quiz_button.callback = lambda interaction = interaction, code = self.CODE, message = mentor_message: finish_quiz_callback_handler(interaction = interaction, code = code, message = message)
                                        finish_quiz_view.add_item(finish_quiz_button)
                                        
                                        # Надсилаємо ментору правильні відповіді студентів
                                        await mentor_message.edit(
                                            content = "Прогрес студентів: "
                                            f"{members_progress_text}",
                                            view = finish_quiz_view
                                        )
                else:
                    if message:
                        # У випадку закінчення тесту студентом, отримуємо його статистику по тесту з файлу із активними тестами
                        with open(create_abspath(f"static/json/active_quizzes.json"), "r") as file:
                            quizzes_list = json.load(file)
                            
                            for quiz in quizzes_list:
                                if self.CODE == quiz["code"]:
                                    students_list = quiz["students_list"]
                                    
                                    for student in students_list:
                                        if str(self.STUDENT_ID) == student["user_id"]:
                                            await message.edit(
                                                content = "Тест завершено"
                                                f"\nВаша кількість правильних відповідей: {student["correct_count"]}",
                                                view = None
                                            )
        except Exception as error:
            print("\n", f"Помилка під час перевірки відповіді студента чи переходу до наступного питанння: {error}", "\n")



async def start_quiz_callback_handler(interaction: discord.Interaction, filename: str, code: str):
    
    await interaction.response.edit_message(
        content = "Тест розпочато",
        view = None
    )
    
    try:
        # Отримуємо список студентів запущеного тесту, щоб надіслати ним 1-ше питання
        with open(create_abspath("static/json/active_quizzes.json"), "r") as file:
            quizzes_list = json.load(file)
            
            for quiz in quizzes_list:
                if code == quiz["code"]:
                    students_list = quiz["students_list"]
        
    except Exception as error:
        print(f": {error}")
    
    try:
        # Отримуємо дані запущеного тесту з його json файлу
        with open(create_abspath(f"static/json/quizzes/{filename}"), "r") as file:
            content = json.load(file)
            questions_dict = content["questions"]
            
            question = questions_dict["1"]
            
            answers_view = ui.View()
            
            # Створюємо кнопки для кожної відповіді 1-го питання
            for answer in question["answers"]:
                answer_btn = AnswerButton(
                    label = answer,
                    quiz_filename = filename,
                    question_id = 1,
                    code = code,
                    mentor_id = interaction.user.id,
                    mentor_message_id = interaction.message.id
                )
                answers_view.add_item(answer_btn)
            
            # Перевіряємо, чи було отримано список студентів
            if students_list:
                for student in students_list:
                    user_id = student["user_id"]
                    
                    user = await bot.fetch_user(user_id)
                    
                    await user.send(
                        content = question["text"],
                        view = answers_view
                    )
    
    except Exception as error:
        print("\n", f"Помилка під час запуску тесту: {error}", "\n")
