import discord

from ..modal_windows import StudentDataModal


"""
Модуль що оброблює натискання кнопки "студент" на початку роботи користувача із ботом
На натискання цієї кнопки бот надсилає модальне вікно для входу до тесту в статусі студента
Також модальне вікно вимагає код підтвердження тесту, для входу до нього
"""


async def student_callback_handler(interaction: discord.Interaction):
    
    user_id = interaction.user.id
    
    student_modal = StudentDataModal(title = "Підключення студента", user_id = user_id)
    await interaction.response.send_modal(student_modal)
