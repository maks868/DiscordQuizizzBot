import os


def create_abspath(relative_path: str):
    try:
        # Розбиваємо відносний шлях на частини
        path_elements_list = relative_path.split()
        
        # Створюємо базовий шлях до папки проєкту
        base_path = os.path.join(__file__, "..", "..")
        
        # Обʼєднуємо базовий та частини відносного шляху
        for element in path_elements_list:
            base_path = os.path.join(base_path, element)
        
        # Переводимо отриманий шлях у вигляд правильного рядку
        final_path = os.path.abspath(base_path)
        
        return final_path
        
    except Exception as error:
        print("\n", f"Помилка під час побудови абсолютного шляху до файлу: {error}", "\n")
