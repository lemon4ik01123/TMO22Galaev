# Задание 1. Область видимости

x = 13
def show():
    x = 3
    print(x)
show()
print(x)

# Вывод:
# 3
# 13
# Внутри функции используется локальная переменная x со значением 3.
# Снаружи функции используется x со значением 13.
# Локальная переменная не изменяет внешнюю.

# Задание 2. Сумма аргументов

def total(*args):
    return sum(args)
print(total(3, 4, 5))

# Задание 3. Именованные данные

def person(**kwargs):
    name = kwargs.get('name', 'Гость')
    age = kwargs.get('age', 0)
    return name, age
print(person(name='Олег', age=19))

# Задание 4. Передача функции

def increase(x):
    return x + 3
def apply(func, value):
    return func(value)
print(apply(increase, 4))

# Задание 5. Рекурсивный отчёт

def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)

countdown(4)
