# Проверка ответов и сравнение с вычислением на чистом Python.

from pathlib import Path

TASKS_FILE = Path("tasks.txt")
ANSWERS_FILE = Path("answers.txt")


def solve_python(expression: str):
    """Вычисляет простое арифметическое выражение из нашего набора."""
    return eval(expression, {"__builtins__": {}}, {})


if not TASKS_FILE.exists():
    print("Файл tasks.txt не найден. Сначала запустите postavshchik.py")
    raise SystemExit(1)

if not ANSWERS_FILE.exists():
    print("Файл answers.txt не найден. Сначала запустите processor.exe")
    raise SystemExit(1)

tasks = [line.strip() for line in TASKS_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
answers = [line.strip() for line in ANSWERS_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]

# Берём последние N ответов, чтобы повторный запуск C++ не мешал проверке.
answers = answers[-len(tasks):] if tasks else []

print("=== Результаты обмена через файл ===")
for index, task in enumerate(tasks):
    if index < len(answers):
        answer = answers[index]
        print(f"Задание: {task}")
        print(f"Ответ C++: {answer}")
        try:
            python_result = solve_python(task)
            print(f"Ответ Python: {python_result}")
            print("Совпадает:", "да" if abs(float(answer.split("=", 1)[1].strip()) - float(python_result)) < 1e-9 else "нет")
        except Exception:
            print("Не удалось сравнить результат.")
    else:
        print(f"Задание: {task}")
        print("Ответ C++: отсутствует")
    print("-" * 35)

if len(answers) == len(tasks):
    print("ИТОГ: для каждого задания найден ответ.")
else:
    print(f"ИТОГ: ответов {len(answers)} из {len(tasks)}.")
