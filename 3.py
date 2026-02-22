import sys
from pathlib import Path

from colorama import Fore, Style, init


def print_tree(path: Path, prefix: str = "") -> None:
    """
    Рекурсивно друкує структуру директорії.
    Директорії — одним кольором, файли — іншим.
    """
    # Сортуємо: спочатку папки, потім файли; далі — за назвою
    entries = sorted(
        path.iterdir(),
        key=lambda p: (p.is_file(), p.name.lower())
    )

    for idx, entry in enumerate(entries):
        is_last = idx == len(entries) - 1
        branch = "└── " if is_last else "├── "

        if entry.is_dir():
            print(f"{prefix}{branch}{Fore.CYAN}{entry.name}{Style.RESET_ALL}/")
            extension = "    " if is_last else "│   "
            print_tree(entry, prefix + extension)
        else:
            print(f"{prefix}{branch}{Fore.GREEN}{entry.name}{Style.RESET_ALL}")


def main() -> int:
    init(autoreset=True)

    if len(sys.argv) < 2:
        print("Використання: python tree_view.py <шлях_до_директорії>")
        return 1

    target = Path(sys.argv[1]).expanduser().resolve()

    if not target.exists():
        print(f"{Fore.RED}Помилка: шлях не існує:{Style.RESET_ALL} {target}")
        return 1

    if not target.is_dir():
        print(f"{Fore.RED}Помилка: шлях не є директорією:{Style.RESET_ALL} {target}")
        return 1

    print(f"{Fore.YELLOW}{target}{Style.RESET_ALL}/")
    try:
        print_tree(target)
    except PermissionError:
        print(f"{Fore.RED}Помилка доступу: недостатньо прав для читання деяких директорій.{Style.RESET_ALL}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
