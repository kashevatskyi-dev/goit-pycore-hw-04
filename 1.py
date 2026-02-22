from typing import Tuple

def total_salary(path: str) -> Tuple[float, float]:
    """
    Обчислює загальну та середню зарплату розробників з файлу.

    :param path: шлях до текстового файлу
    :return: (загальна_сума, середня_зарплата)
    """
    total = 0.0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    name, salary = line.split(",")
                    total += float(salary)
                    count += 1
                except ValueError:
                    # Якщо рядок пошкоджений — пропускаємо
                    continue

        if count == 0:
            return 0.0, 0.0

        average = total / count
        return total, average

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return 0.0, 0.0
    except OSError as e:
        print(f"Помилка читання файлу: {e}")
        return 0.0, 0.0

total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
