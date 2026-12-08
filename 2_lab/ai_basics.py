# Приклади від AI-асистента (Claude): основи Python для Jupyter Notebook
import sys
from pathlib import Path

HERE = Path(__file__).parent
log = open(HERE / "output_ai.txt", "w", encoding="utf-8")


def show(*args):
    print(*args)
    print(*args, file=log)


# 1. Змінні та типи
name, age, height, is_student = "Олег", 20, 1.80, True
show("1. Змінні:", name, age, height, is_student)
show("   Типи:", type(name).__name__, type(age).__name__, type(height).__name__, type(is_student).__name__)

# 2. Арифметика
show("2. Арифметика: 7 + 2 =", 7 + 2, "| 7 / 2 =", 7 / 2, "| 7 // 2 =", 7 // 2, "| 7 % 2 =", 7 % 2, "| 2 ** 10 =", 2 ** 10)

# 3. Рядки
s = "Python"
show("3. Рядки:", s.upper(), s.lower(), s[0], s[-1], s[::-1], len(s))

# 4. Списки
fruits = ["яблуко", "банан"]
fruits.append("вишня")
show("4. Список:", fruits, "| перший:", fruits[0], "| зріз [1:]:", fruits[1:])

# 5. Словник
phone = {"brand": "Samsung", "year": 2024}
phone["color"] = "black"
show("5. Словник:", phone, "| ключі:", list(phone.keys()))

# 6. Умови
show("6. Умова:", "повнолітній" if age >= 18 else "неповнолітній")

# 7. Цикл
show("7. Цикл:", [f"{i}^2={i * i}" for i in range(1, 6)])


# 8. Функція
def greet(person, lang="uk"):
    return f"Привіт, {person}!" if lang == "uk" else f"Hello, {person}!"


show("8. Функція:", greet("Stanislav"), "|", greet("Bob", "en"))

log.close()
