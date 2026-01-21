import discord
import discord.ext.commands as commands


TOKEN = ""

# Налаштовуємо можливості боту та створюємо його обʼєкт
intent = discord.Intents()
all_intents = intent.all()
bot = commands.Bot(command_prefix = "/", intents = all_intents)
