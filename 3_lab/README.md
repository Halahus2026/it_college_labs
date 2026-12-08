# Звіт до лабораторної роботи № 3

**Студент:** Галагус Станіслав, група КН-32
**Навчальний заклад:** ВСП «Фаховий коледж інформаційних технологій НУ «Львівська політехніка»

## Тема
Написання програм з використанням ООП. Знайомство з класами.

## Мета роботи
Навчитись використовувати основні принципи ООП, розглянути конструкції побудови класу, створення об'єктів та роботу з ними.

---

## 1. Виконання роботи

### Результати виконання завдання

1. Створено файли: Python-скрипт з класом і Jupyter-зошит [`lab3.ipynb`](./lab3.ipynb) з прикладами з лекції та відповідями.
2. Оригінальну програму [`my_name_original.py`](./my_name_original.py) запущено без змін.
3. Клас `MyName` доповнено у файлі [`my_name.py`](./my_name.py) згідно з індивідуальними завданнями.
4. Обидві програми запущено у VS Code на власному комп'ютері (Python 3.15.3) через [`run_lab3.py`](./run_lab3.py). Увесь вивід збережено в [`output.txt`](./output.txt).
5. Метод `save_to_file()` створив файл [`users.txt`](./users.txt).

> Примітка: зошит `lab3.ipynb` виконано в JupyterLite у браузері, бо ядро Jupyter у VS Code на цьому комп'ютері блокує «Безпека у Windows» (Smart App Control).

### 1.1 Результат оригінальної програми

```text
Розпочинаємо створювати обєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x000001723317DA90> 
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is <class 'method'> call: Bohdan@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000017232DBAFD0> 
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is <class 'method'> call: Marta@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000017232DBAC10> 
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is <class 'method'> call: Anonymous@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 4 names! ??? Why 4?
```

### 1.2 Модифікований клас `MyName`

```python
class MyName:
    """Клас, що описує користувача: ім'я, id та електронну пошту."""
    total_names = 0  # змінна класу: скільки об'єктів створено
    domain = "itcollege.lviv.ua"  # домен пошти за замовчуванням

    def __init__(self, name=None) -> None:
        """Ініціалізація об'єкта.
        None -> ім'я береться з anonymous_user() ("Anonymous").
        Ім'я перевіряється (лише літери) і завжди починається з великої літери.
        """
        if name is not None and not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
        name = name if name is not None else self.anonymous_user().name
        self.name = name.capitalize()          # "bohdan" -> "Bohdan"
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає рядок у форматі: User #<id>: <name> (<email>)"""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain=None) -> str:
        """Створює email; домен після @ можна змінити параметром domain."""
        return f"{self.name.lower()}@{domain or self.domain}"

    def name_length(self) -> int:
        """Кількість букв в імені."""
        return len(self.name)

    def save_to_file(self, filename="users.txt") -> None:
        """Додає рядок із записом про користувача у файл."""
        with open(HERE / filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        return f"You say: {message}"

```

Що змінено:

| Завдання | Як реалізовано |
|---|---|
| Додати своє ім'я в список | `names = ("Bohdan", "Marta", None, "Stanislav")` |
| Ім'я завжди з великої літери | `self.name = name.capitalize()` у `__init__` |
| Змінний домен після `@` | параметр `create_email(domain=None)` + змінна класу `MyName.domain` |
| Перевірка імені | `if not name.isalpha(): raise ValueError("Ім'я може містити лише літери!")` |
| Властивість `full_name` | `@property` повертає `"User #<id>: <name> (<email>)"` |
| `save_to_file(filename="users.txt")` | відкриває файл у режимі `"a"` і дописує `full_name` |
| Кількість букв імені | метод `name_length()` повертає `len(self.name)` |
| Інший текст привітання | `say_hello("Привіт, Stanislav!")` — передаємо свій `message` |

### 1.3 Результат модифікованої програми

```text
Розпочинаємо створювати обєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
Об'єкт: User #1: Bohdan (bohdan@itcollege.lviv.ua)
whoami: My name is Bohdan
Email (за замовчуванням): bohdan@itcollege.lviv.ua
Email (інший домен): bohdan@gmail.com
Кількість букв в імені: 6
say_hello за замовчуванням: You say: Hello to everyone!
say_hello зі своїм текстом: You say: Привіт, Bohdan!
total_names: з класу 5 / з об'єкта 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
Об'єкт: User #2: Marta (marta@itcollege.lviv.ua)
whoami: My name is Marta
Email (за замовчуванням): marta@itcollege.lviv.ua
Email (інший домен): marta@gmail.com
Кількість букв в імені: 5
say_hello за замовчуванням: You say: Hello to everyone!
say_hello зі своїм текстом: You say: Привіт, Marta!
total_names: з класу 5 / з об'єкта 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
Об'єкт: User #4: Anonymous (anonymous@itcollege.lviv.ua)
whoami: My name is Anonymous
Email (за замовчуванням): anonymous@itcollege.lviv.ua
Email (інший домен): anonymous@gmail.com
Кількість букв в імені: 9
say_hello за замовчуванням: You say: Hello to everyone!
say_hello зі своїм текстом: You say: Привіт, Anonymous!
total_names: з класу 5 / з об'єкта 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
Об'єкт: User #5: Stanislav (stanislav@itcollege.lviv.ua)
whoami: My name is Stanislav
Email (за замовчуванням): stanislav@itcollege.lviv.ua
Email (інший домен): stanislav@gmail.com
Кількість букв в імені: 9
say_hello за замовчуванням: You say: Hello to everyone!
say_hello зі своїм текстом: You say: Привіт, Stanislav!
total_names: з класу 5 / з об'єкта 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

Імен у кортежі names: 4, а створено об'єктів: 5

Перевірка великої літери: Taras
Зміна домену для всіх об'єктів класу:
   User #5: Stanislav (stanislav@lpnu.ua)
Ім'я 'Stas123' -> ValueError: Ім'я може містити лише літери!
Ім'я 'Ivan!' -> ValueError: Ім'я може містити лише літери!

Вміст файлу users.txt:
User #1: Bohdan (bohdan@itcollege.lviv.ua)
User #2: Marta (marta@itcollege.lviv.ua)
User #4: Anonymous (anonymous@itcollege.lviv.ua)
User #5: Stanislav (stanislav@itcollege.lviv.ua)
```

Вміст файлу `users.txt`, який створив метод `save_to_file()`:

```text
User #1: Bohdan (bohdan@itcollege.lviv.ua)
User #2: Marta (marta@itcollege.lviv.ua)
User #4: Anonymous (anonymous@itcollege.lviv.ua)
User #5: Stanislav (stanislav@itcollege.lviv.ua)
```

### 1.4 Jupyter-зошит з прикладами з лекції

У [`lab3.ipynb`](./lab3.ipynb) розібрано: клас і об'єкт, змінні класу та екземпляра, магічні методи `__str__`/`__repr__`, декоратори `@property`, `@classmethod`, `@staticmethod`, інкапсуляцію з setter-валідацією та модифікований клас `MyName`. Кожен приклад виконано, результати збережено в самому зошиті.

---

## 2. Відповіді на запитання

**1. Чому коли передаємо `None`, створюється об'єкт з іменем `Anonymous`?**
У `__init__` є вираз `name if name is not None else self.anonymous_user().name`. Якщо ім'я `None`, викликається метод класу `anonymous_user()`, а він повертає `cls("Anonymous")`. Тобто спочатку створюється допоміжний об'єкт з іменем "Anonymous", і наш об'єкт бере в нього ім'я.

**2. Як змінити текст привітання `say_hello()`?**
У статичного методу є параметр зі значенням за замовчуванням `message="Hello to everyone!"`. Щоб змінити текст, треба передати свій аргумент: `me.say_hello(f"Привіт, {me.name}!")`.

**3. Функція, що рахує кількість букв імені:**
`name_length()` повертає `len(self.name)`. Наприклад, для `Stanislav` це 9.

**4. Чому кількість імен у `names` і виведена кількість відрізняються?**
У кортежі `names` 3 елементи, а програма каже, що створено 4 імені. Для `None` конструктор викликає `anonymous_user()`, і той створює ще один, допоміжний об'єкт. Його `__init__` теж збільшує лічильник `total_names`. Тому одне значення `None` дає два виклики конструктора, і в «анонімного» користувача `my_id = 4`, а не 3. У модифікованій версії так само: 4 імені, але 5 об'єктів.

---

## 3. Висновок

У роботі я познайомився з основами ООП у Python. Створив і запустив перший клас `MyName`, розібрав, навіщо потрібні змінна класу, змінні екземпляра, `@property`, `@classmethod` і `@staticmethod`. Доповнив клас: перевірка імені з `ValueError`, велика літера в імені, змінний домен пошти, властивість `full_name`, запис у файл і підрахунок літер. Відповів на всі запитання.

Мети роботи досягнуто, усі завдання виконано. Найцікавіше відкриття: виклик `anonymous_user()` усередині `__init__` створює додатковий об'єкт, і через це лічильник показує більше імен, ніж є в списку.

**Труднощі:** Jupyter у VS Code блокує захист Windows, тому зошит виконано в JupyterLite. Скрипти `.py` запущено у VS Code без проблем.

**Відгук і пропозиція:** формат зручний. Пропоную додати в завдання приклад наслідування класів, щоб наступна тема була логічним продовженням.
