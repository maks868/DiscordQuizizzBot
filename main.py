from modules import *
from config import bot, TOKEN


def main():
    try:
        bot.run(TOKEN)
    except Exception as error:
        print("\n", f"Помилка під час запуску проекту: {error}", "\n")

if __name__ == "__main__":
    main()
