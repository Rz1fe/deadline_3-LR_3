def create_counter():
    """Создаёт замыкание-счётчик.

    Returns:
        Функцию, которая при каждом вызове увеличивает
        счётчик на 1 и возвращает текущее значение.
    """
    counter_value = 0

    def counter():
        nonlocal counter_value
        counter_value += 1
        return counter_value

    return counter


counter = create_counter()
print(counter())
print(counter())
print(counter())
