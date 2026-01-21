import random


def create_code():
    code = ""
    
    # Створюємо код підтвердження на 6 символів за допомогою циклу
    for number in range(6):
        random_number = random.randint(0, 9)
        code += str(random_number)
    
    return code
