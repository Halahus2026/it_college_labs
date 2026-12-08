"""Лабораторна робота №3. Перша програма з використанням ООП.
Модифікований клас MyName. Автор: Галагус Станіслав, КН-32
"""
from pathlib import Path

HERE = Path(__file__).parent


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


if __name__ == "__main__":
    (HERE / "users.txt").unlink(missing_ok=True)  # щоразу починаємо з чистого файлу

    print("Розпочинаємо створювати обєкти!")
    names = ("Bohdan", "Marta", None, "Stanislav")   # додано моє ім'я
    all_names = {name: MyName(name) for name in names}

    for name, me in all_names.items():
        print(f"""{">*<" * 20}
Об'єкт: {me.full_name}
whoami: {me.whoami}
Email (за замовчуванням): {me.my_email}
Email (інший домен): {me.create_email("gmail.com")}
Кількість букв в імені: {me.name_length()}
say_hello за замовчуванням: {me.say_hello()}
say_hello зі своїм текстом: {me.say_hello(f"Привіт, {me.name}!")}
total_names: з класу {MyName.total_names} / з об'єкта {me.total_names}
{"<*>" * 20}""")
        me.save_to_file()

    print(f"\nІмен у кортежі names: {len(names)}, а створено об'єктів: {MyName.total_names}")

    print("\nПеревірка великої літери:", MyName("taras").name)
    MyName.total_names -= 1  # не рахуємо тестовий об'єкт

    print("Зміна домену для всіх об'єктів класу:")
    MyName.domain = "lpnu.ua"
    print("  ", all_names["Stanislav"].full_name)
    MyName.domain = "itcollege.lviv.ua"

    for bad in ["Stas123", "Ivan!"]:
        try:
            MyName(bad)
        except ValueError as err:
            print(f"Ім'я '{bad}' -> ValueError: {err}")

    print("\nВміст файлу users.txt:")
    print((HERE / "users.txt").read_text(encoding="utf-8"))
