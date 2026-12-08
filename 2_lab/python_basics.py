# Лабораторна робота №2. Основи Python
# Автор: Галагус Станіслав, КН-32
import sys
from pathlib import Path

HERE = Path(__file__).parent


class Tee:
    """Виводить текст і в термінал, і у файл output_basics.txt."""
    def __init__(self, *streams):
        self.streams = streams

    def write(self, text):
        for s in self.streams:
            s.write(text)

    def flush(self):
        for s in self.streams:
            s.flush()


log = open(HERE / "output_basics.txt", "w", encoding="utf-8")
sys.stdout = Tee(sys.__stdout__, log)


def title(text):
    print("\n" + "=" * 50)
    print(text)
    print("=" * 50)


# ---------------------------------------------------------------
title("a. Типи даних")
a = "змінна з текстом"          # str
a1 = 'a'                        # str з одного символу
b = 1                           # int
b1 = 1.1                        # float
c = ["a", 1, 1.25, "Слово", a]  # list
d = {"a": "Слово", "b": 1, a: b}  # dict
e = ("a", a)                    # tuple
# Виправлено: у прикладі було a + b (рядок + число) -> TypeError.
# Перетворюємо число на рядок через str():
f = {"ss", a + str(b)}          # set

for name, value in [("a", a), ("a1", a1), ("b", b), ("b1", b1),
                    ("c", c), ("d", d), ("e", e), ("f", f)]:
    print(f"{name} = {value!r:<45} тип: {type(value).__name__}")

# Мої приклади
student = {"name": "Stanislav", "group": "КН-32", "college": "ФКІТ НУЛП"}
grades = [5, 4, 5, 3, 5]
unique_grades = set(grades)
print("\nМій словник:", student)
print("Оцінки (list):", grades, "-> унікальні (set):", unique_grades)
print("Середній бал:", round(sum(grades) / len(grades), 2))
print("Рядок великими літерами:", student["name"].upper())

# ---------------------------------------------------------------
title("b. Вбудовані константи та ключові слова")
print("Перша константа:", True)
print(f"Друга константа: {False}, а її протилежність: {not False}")
print("Третя константа:", None, "-> тип:", type(None).__name__)
import keyword
print(f"Зарезервованих слів у Python {sys.version.split()[0]}: {len(keyword.kwlist)}")
print(", ".join(keyword.kwlist))

# ---------------------------------------------------------------
title("c. Вбудовані функції")
print(abs(-12.5), f"є рівним {abs(12.5)}", "і якщо порівняти то:", abs(-12.5) == abs(12.5))
numbers = [7, 2, 9, 4]
print(f"len({numbers}) = {len(numbers)}")
print(f"max = {max(numbers)}, min = {min(numbers)}, sum = {sum(numbers)}")
print(f"sorted = {sorted(numbers)}, reversed = {list(reversed(numbers))}")
print("round(3.14159, 2) =", round(3.14159, 2))

# ---------------------------------------------------------------
title("d. Цикли")
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Цикл for завершився без break -> спрацював else")

print("\nЦикл while: зворотний відлік")
n = 3
while n > 0:
    print("  ", n)
    n -= 1
print("   Старт!")

print("\nfor + enumerate + break: шукаємо першу оцінку 3")
for idx, g in enumerate(grades):
    if g == 3:
        print(f"   Знайдено трійку на позиції {idx}")
        break

print("\nList comprehension: квадрати чисел 1..5 =", [x ** 2 for x in range(1, 6)])

# ---------------------------------------------------------------
title("e. Розгалуження (if)")
from random import randint
A = randint(0, 1)
print(f"Значить А={A}" if A else "Але може бути що А={}".format(A))

temperature = 3
if temperature < 0:
    print(f"{temperature}°C - мороз, вдягай шапку")
elif temperature < 15:
    print(f"{temperature}°C - прохолодно, візьми куртку")
else:
    print(f"{temperature}°C - тепло")

avg = sum(grades) / len(grades)
if avg >= 4.5 and 3 not in grades:
    print("Відмінник")
elif avg >= 4:
    print(f"Хороший результат: середній бал {avg}")
else:
    print("Треба підтягнути")

# ---------------------------------------------------------------
title("f. try / except / finally")
A = 0
try:
    print("Що буде якщо", 10 / A, "?")
except Exception as err:
    print("Невже це помилка >", err)
finally:
    print("Блок finally виконується завжди")

for raw in ["42", "сорок два"]:
    try:
        value = int(raw)
        print(f"'{raw}' -> перетворено в число {value}")
    except ValueError as err:
        print(f"'{raw}' -> ValueError: {err}")
    finally:
        print("   перевірку завершено")

try:
    print(student["age"])
except KeyError as err:
    print("KeyError: у словнику немає ключа", err)

# ---------------------------------------------------------------
title("g. Менеджер контексту with")
notes_file = HERE / "notes.txt"
with open(notes_file, "w", encoding="utf-8") as fw:
    fw.write("Python - мова програмування\n")
    fw.write("with сам закриває файл\n")
    fw.write("Навіть якщо станеться помилка\n")
print("Файл записано, закритий?", fw.closed)

with open(notes_file, "r", encoding="utf-8") as fr:
    for num, line in enumerate(fr, start=1):
        print(f"{num})> {line.rstrip()}")

# ---------------------------------------------------------------
title("h. Лямбда-функції")
def a_b_func(a, b):
    return a, b

this_is_lambda = lambda first, group: f'Цей код написав: {first}, група {group}'
print("Це просто функція:", a_b_func.__name__, "| а це лямбда:", this_is_lambda.__name__)
print("Виклик:", this_is_lambda("Stanislav", "КН-32"))
print(this_is_lambda(*a_b_func("Taras", "КН-31")))

square = lambda x: x * x
print("square(7) =", square(7))
students = [("Іван", 4.2), ("Оля", 4.9), ("Петро", 3.8)]
print("Сортування за балом:", sorted(students, key=lambda s: s[1], reverse=True))
print("Тільки парні:", list(filter(lambda x: x % 2 == 0, range(10))))

sys.stdout = sys.__stdout__
log.close()
print("\nВивід збережено у файл output_basics.txt")
