"""Запускає обидві програми і зберігає весь вивід у output.txt"""
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).parent


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, text):
        for s in self.streams:
            s.write(text)

    def flush(self):
        for s in self.streams:
            s.flush()


with open(HERE / "output.txt", "w", encoding="utf-8") as log:
    sys.stdout = Tee(sys.__stdout__, log)
    print("#" * 60, "\n# 1. Оригінальна програма (my_name_original.py)\n" + "#" * 60)
    runpy.run_path(str(HERE / "my_name_original.py"), run_name="__main__")
    print("\n" + "#" * 60, "\n# 2. Модифікована програма (my_name.py)\n" + "#" * 60)
    runpy.run_path(str(HERE / "my_name.py"), run_name="__main__")
    sys.stdout = sys.__stdout__
print("Вивід збережено у файл output.txt")
