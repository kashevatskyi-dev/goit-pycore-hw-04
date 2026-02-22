from typing import List, Dict


def get_cats_info(path: str) -> List[Dict[str, object]]:
    """
    Зчитує інформацію про котів із файлу та повертає список словників.

    :param path: шлях до текстового файлу
    :return: список словників виду:
             [{"id": str, "name": str, "age": int}, ...]
    """
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    cat_id, name, age = line.split(",")
                    cats.append({
                        "id": cat_id,
                        "name": name,
                        "age": int(age)
                    })
                except ValueError:
                    # Якщо рядок некоректний — пропускаємо
                    continue

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
    except OSError as e:
        print(f"Помилка читання файлу: {e}")

    return cats

cats_info = get_cats_info("cats_file.txt")
print(cats_info)
