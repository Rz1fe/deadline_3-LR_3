def make_bold(func):
    """Декоратор, оборачивающий результат функции в HTML-теги <b></b>."""
    def wrapper():
        return f"<b>{func()}</b>"
    return wrapper


@make_bold
def get_text():
    return "Hello, World!"


print(get_text())
