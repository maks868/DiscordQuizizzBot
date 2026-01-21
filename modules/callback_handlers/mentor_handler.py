import discord

from ..modal_windows import MentorModal
from .show_quizzes_handler import show_quizzes_callback_handler


"""
Модуль що оброблює натискання кнопки "ментор" на початку роботи користувача із ботом
На натискання цієї кнопки бот надсилає модальне вікно для входу в статусі ментора
"""


async def mentor_callback_handler(interaction: discord.Interaction):
    mentor_modal = MentorModal(title = "Вхід ментора", method = show_quizzes_callback_handler)
    
    await interaction.response.send_modal(mentor_modal)
