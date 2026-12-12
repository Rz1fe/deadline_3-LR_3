import time


def timer(func):
    """Декоратор: измеряет и выводит время выполнения функции."""
    def wrapper():
        start = time.time()
        result = func()
        elapsed = time.time() - start
        print(f"Время выполнения функции {func.__name__}: {elapsed:.4f} сек")
        return result
    return wrapper


@timer
def slow_func():
    for _ in range(1000000):
        pass


slow_func()
