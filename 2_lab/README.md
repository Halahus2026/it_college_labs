# Звіт до лабораторної роботи № 2

**Студент:** Галагус Станіслав, група КН-32
**Навчальний заклад:** ВСП «Фаховий коледж інформаційних технологій НУ «Львівська політехніка»

## Тема
Основи Python.

## Мета роботи
Вивчити базові конструкції мови Python: типи даних, вбудовані константи та функції, цикли, розгалуження, обробку винятків, менеджер контексту `with` і лямбда-функції. Запустити приклади, написати власні та оформити результати у звіті.

---

## 1. Виконання роботи

### Результати виконання завдання

1. Створено папку `2_lab` і файл [`python_basics.py`](./python_basics.py) з прикладами з завдання та власними прикладами для кожної теми (пункти a–h).
2. Виправлено помилку `TypeError` у прикладі з типами даних.
3. Отримано від AI-асистента опис основ Python з прикладами коду ([`ai_basics.py`](./ai_basics.py)) і запущено їх.
4. Програми запущено у VS Code на власному комп'ютері (Python 3.15.3). Увесь вивід програми автоматично зберігає у файли [`output_basics.txt`](./output_basics.txt) і [`output_ai.txt`](./output_ai.txt).

> Примітка: замість Jupyter Notebook використано файли `.py`, бо на комп'ютері «Безпека у Windows» (Smart App Control) блокує ядро Jupyter (див. лабораторну роботу № 1). Завдання дозволяє обидва варіанти.

### 1.1 a. Типи даних

Розглянуто основні типи: `str`, `int`, `float`, `list`, `dict`, `tuple`, `set`. У прикладі з завдання рядок `f = {"ss", a + b}` викликав би `TypeError`, бо не можна додати рядок до числа. Виправлено через `str(b)`.

```python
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
```

Результат:

```text
a = 'змінна з текстом'                            тип: str
a1 = 'a'                                           тип: str
b = 1                                             тип: int
b1 = 1.1                                           тип: float
c = ['a', 1, 1.25, 'Слово', 'змінна з текстом']   тип: list
d = {'a': 'Слово', 'b': 1, 'змінна з текстом': 1} тип: dict
e = ('a', 'змінна з текстом')                     тип: tuple
f = {'ss', 'змінна з текстом1'}                   тип: set

Мій словник: {'name': 'Stanislav', 'group': 'КН-32', 'college': 'ФКІТ НУЛП'}
Оцінки (list): [5, 4, 5, 3, 5] -> унікальні (set): {3, 4, 5}
Середній бал: 4.4
Рядок великими літерами: STANISLAV
```

### 1.2 b. Вбудовані константи та ключові слова

Виведено константи `True`, `False`, `None` та список усіх зарезервованих слів через модуль `keyword` (замість `help("keywords")`, щоб список вийшов компактним).

```python
print("Перша константа:", True)
print(f"Друга константа: {False}, а її протилежність: {not False}")
print("Третя константа:", None, "-> тип:", type(None).__name__)
import keyword
print(f"Зарезервованих слів у Python {sys.version.split()[0]}: {len(keyword.kwlist)}")
print(", ".join(keyword.kwlist))
```

Результат:

```text
Перша константа: True
Друга константа: False, а її протилежність: True
Третя константа: None -> тип: NoneType
Зарезервованих слів у Python 3.15.3: 35
False, None, True, and, as, assert, async, await, break, class, continue, def, del, elif, else, except, finally, for, from, global, if, import, in, is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield
```

### 1.3 c. Вбудовані функції

Використано `abs`, `len`, `max`, `min`, `sum`, `sorted`, `reversed`, `round`.

```python
print(abs(-12.5), f"є рівним {abs(12.5)}", "і якщо порівняти то:", abs(-12.5) == abs(12.5))
numbers = [7, 2, 9, 4]
print(f"len({numbers}) = {len(numbers)}")
print(f"max = {max(numbers)}, min = {min(numbers)}, sum = {sum(numbers)}")
print(f"sorted = {sorted(numbers)}, reversed = {list(reversed(numbers))}")
print("round(3.14159, 2) =", round(3.14159, 2))
```

Результат:

```text
12.5 є рівним 12.5 і якщо порівняти то: True
len([7, 2, 9, 4]) = 4
max = 9, min = 2, sum = 22
sorted = [2, 4, 7, 9], reversed = [4, 9, 2, 7]
round(3.14159, 2) = 3.14
```

### 1.4 d. Цикли

Показано `for` з `else`, `while`, `for` з `enumerate` і `break`, а також генератор списку (list comprehension).

```python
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
```

Результат:

```text
На позиції 0 знаходиться буква a
На позиції 1 знаходиться буква b
На позиції 2 знаходиться буква c
Цикл for завершився без break -> спрацював else

Цикл while: зворотний відлік
   3
   2
   1
   Старт!

for + enumerate + break: шукаємо першу оцінку 3
   Знайдено трійку на позиції 3

List comprehension: квадрати чисел 1..5 = [1, 4, 9, 16, 25]
```

### 1.5 e. Розгалуження (if)

Показано тернарний оператор, конструкцію `if / elif / else` та складні умови з `and` і `not in`.

```python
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
```

Результат:

```text
Але може бути що А=0
3°C - прохолодно, візьми куртку
Хороший результат: середній бал 4.4
```

### 1.6 f. try / except / finally

Оброблено три типи помилок: `ZeroDivisionError`, `ValueError` і `KeyError`. Блок `finally` виконується завжди.

```python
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
```

Результат:

```text
Невже це помилка > division by zero
Блок finally виконується завжди
'42' -> перетворено в число 42
   перевірку завершено
'сорок два' -> ValueError: invalid literal for int() with base 10: 'сорок два'
   перевірку завершено
KeyError: у словнику немає ключа 'age'
```

### 1.7 g. Менеджер контексту with

`with` відкриває файл і автоматично закриває його після блоку, навіть якщо сталася помилка. Створено файл [`notes.txt`](./notes.txt), записано і прочитано його.

```python
notes_file = HERE / "notes.txt"
with open(notes_file, "w", encoding="utf-8") as fw:
    fw.write("Python - мова програмування\n")
    fw.write("with сам закриває файл\n")
    fw.write("Навіть якщо станеться помилка\n")
print("Файл записано, закритий?", fw.closed)

with open(notes_file, "r", encoding="utf-8") as fr:
    for num, line in enumerate(fr, start=1):
        print(f"{num})> {line.rstrip()}")
```

Результат:

```text
Файл записано, закритий? True
1)> Python - мова програмування
2)> with сам закриває файл
3)> Навіть якщо станеться помилка
```

### 1.8 h. Лямбда-функції

**Як я розумію лямбда-функції:** це маленька безіменна функція в один рядок. Вона записується як `lambda аргументи: вираз` і одразу повертає результат виразу без `return`. Її зручно використовувати там, де функція потрібна один раз: наприклад, як ключ для `sorted()` або умова для `filter()`. Для складної логіки краще писати звичайну функцію через `def`.

```python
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
```

Результат:

```text
Це просто функція: a_b_func | а це лямбда: <lambda>
Виклик: Цей код написав: Stanislav, група КН-32
Цей код написав: Taras, група КН-31
square(7) = 49
Сортування за балом: [('Оля', 4.9), ('Іван', 4.2), ('Петро', 3.8)]
Тільки парні: [0, 2, 4, 6, 8]
```

---

### 1.9 Основи Python від AI

**Запит до AI-асистента (Claude):**
> Я вивчаю Python за допомогою Jupyter Notebook. Опиши коротко основи Python і дай приклади коду, які я можу запустити.

**Відповідь AI (коротко):**
- **Змінні й типи.** Тип змінної визначається автоматично за значенням: `str`, `int`, `float`, `bool`.
- **Арифметика.** `/` дає дробове ділення, `//` цілочисельне, `%` залишок, `**` степінь.
- **Рядки.** Їх можна індексувати (`s[0]`, `s[-1]`), робити зрізи (`s[::-1]` перевертає рядок) і змінювати регістр методами.
- **Списки.** Це змінювані впорядковані колекції: `append()` додає елемент, зрізи повертають частину списку.
- **Словники.** Зберігають пари «ключ: значення», новий ключ додається простим присвоєнням.
- **Умови і цикли.** `if/else`, у тому числі в один рядок, і `for` разом з `range()` та генераторами списків.
- **Функції.** Оголошуються через `def`, можуть мати параметри зі значенням за замовчуванням.
- **Порада для Jupyter:** кожен блок коду зручно запускати в окремій комірці (`Shift+Enter`), а результат останнього виразу комірка показує автоматично.

Код від AI ([`ai_basics.py`](./ai_basics.py)):

```python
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
```

Результат виконання на власному комп'ютері:

```text
1. Змінні: Олег 20 1.8 True
   Типи: str int float bool
2. Арифметика: 7 + 2 = 9 | 7 / 2 = 3.5 | 7 // 2 = 3 | 7 % 2 = 1 | 2 ** 10 = 1024
3. Рядки: PYTHON python P n nohtyP 6
4. Список: ['яблуко', 'банан', 'вишня'] | перший: яблуко | зріз [1:]: ['банан', 'вишня']
5. Словник: {'brand': 'Samsung', 'year': 2024, 'color': 'black'} | ключі: ['brand', 'year', 'color']
6. Умова: повнолітній
7. Цикл: ['1^2=1', '2^2=4', '3^2=9', '4^2=16', '5^2=25']
8. Функція: Привіт, Stanislav! | Hello, Bob!
```

---

## 2. Висновок

У роботі я вивчив базові конструкції Python: типи даних (`str`, `int`, `float`, `list`, `dict`, `tuple`, `set`), вбудовані константи і функції, цикли `for` і `while`, розгалуження `if/elif/else`, обробку помилок `try/except/finally`, менеджер контексту `with` та лямбда-функції. Для кожної теми запустив приклад із завдання і написав власні приклади. Також отримав від AI короткий опис основ Python і запустив його приклади.

Мети роботи досягнуто, усі завдання виконано. Нове для мене: як працює `else` у циклі `for`, чому не можна додати рядок до числа і як це виправити, як `with` сам закриває файл і як використовувати `lambda` разом із `sorted()` та `filter()`.

**Труднощі:** у прикладі з типами даних була помилка `TypeError` (рядок + число), її виправлено через `str()`. Jupyter у VS Code блокується захистом Windows, тому робота виконана у файлах `.py`.

**Відгук про формат здачі:** зручно, що весь код і результати зібрані в одному README на GitHub.

**Пропозиція:** додати до завдання кілька задач для самостійного розв'язання, щоб закріпити кожну тему.
