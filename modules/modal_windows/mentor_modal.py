import discord
import discord.ui as ui

import json

from utils import create_abspath


"""
Цей модуль відповідальний за створення та налаштування модального вікна для входу користувача у статусі ментора
"""


class MentorModal(ui.Modal):
    def __init__(self, title: str, method):
        ui.Modal.__init__(self, title = title)
        
        self.start_test_callback_handler = method
        
        self.LOGIN_INPUT = ui.TextInput(label = "Введіть логін: ")
        self.PASSWORD_INPUT = ui.TextInput(label = "Введіть пароль: ")
        
        self.add_item(self.LOGIN_INPUT)
        self.add_item(self.PASSWORD_INPUT)
    
    
    async def on_submit(self, interaction: discord.Interaction):
        
        login = self.LOGIN_INPUT.value
        password = self.PASSWORD_INPUT.value
        
        # Відкриваємо файл з даними менторів, аби перевірити введені користувачем дані
        with open(create_abspath("static/json/mentors.json")) as file:
            mentors_list = json.load(file)
            
            view = ui.View()
            
            for mentor in mentors_list:
                # Якщо логін та пароль співпадають з одним із менторів, тоді користувача авторизовано
                if mentor["login"] == login and mentor["password"] == password:
                    
                    start_test_button = ui.Button(label = "Почати тест")
                    create_test_button = ui.Button(label = "Створити тест")
                    
                    start_test_button.callback = self.start_test_callback_handler
                    
                    view.add_item(start_test_button)
                    view.add_item(create_test_button)
                    
                    text = "Всі доступні тести подані нижче:"
                    
                    break
                else:
                    text = "Авторизація неуспішна"
            
            await interaction.response.send_message(text, view = view)
