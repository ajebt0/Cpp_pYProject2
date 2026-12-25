# Постановщик заданий на Python.
# Не запускает C++: только записывает задания в tasks.txt.

from pathlib import Path

TASKS_FILE = Path("tasks.txt")

tasks = [
    "2 + 3",
    "10 * 5",
    "20 - 7",
    "100 / 4",
    "2 ** 8",
]

TASKS_FILE.write_text("\n".join(tasks) + "\n", encoding="utf-8")
print(f"Создан файл {TASKS_FILE} с {len(tasks)} заданиями.")
print("Теперь отдельно запустите программу C++: processor.exe")
