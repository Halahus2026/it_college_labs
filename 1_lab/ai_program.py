# Перша програма, яку запропонував AI-асистент:
# вітання + скільки днів залишилось до Нового року
from datetime import date

name = "Stanislav"
today = date.today()
new_year = date(today.year + 1, 1, 1)
days_left = (new_year - today).days

print(f"Привіт, {name}! Сьогодні {today.strftime('%d.%m.%Y')}.")
print(f"До Нового {new_year.year} року залишилось днів: {days_left}")
