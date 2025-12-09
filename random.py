import random


def choice_from_range(text, start, end):
    """
    Возвращает случайный символ из строки text в диапазоне индексов [start, end] включительно.
    
    Args:
        text (str): строка-набор символов
        start (int): начальный индекс диапазона (включительно)
        end (int): конечный индекс диапазона (включительно)
    
    Returns:
        str: случайный символ из указанного диапазона индексов
    """
    print("Ваш результат")
    return text[random.randint(start, end)]
