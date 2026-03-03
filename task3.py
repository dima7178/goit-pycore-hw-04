import sys
from pathlib import Path
from colorama import init, Fore, Style

# ініціалізація colorama
init(autoreset=True)


def print_directory_structure(path: Path, indent: str = ""):
    try:
        for item in path.iterdir():
            if item.is_dir():
                # Синій колір для папок
                print(indent + Fore.BLUE + f"📂 {item.name}")
                # Рекурсивний виклик для підпапок
                print_directory_structure(item, indent + "    ")
            else:
                # Зелений колір для файлів
                print(indent + Fore.GREEN + f"📜 {item.name}")
    except PermissionError:
        print(indent + Fore.RED + "⛔ Немає доступу")


def main():
    # Перевірка аргументів
    if len(sys.argv) != 2:
        print(Fore.RED + "Будь ласка, вкажіть шлях до директорії.")
        sys.exit(1)

    directory_path = Path(sys.argv[1])

    # Перевірка існування шляху
    if not directory_path.exists():
        print(Fore.RED + "Вказаний шлях не існує.")
        sys.exit(1)

    # Перевірка, чи це директорія
    if not directory_path.is_dir():
        print(Fore.RED + "Вказаний шлях не є директорією.")
        sys.exit(1)

    print(Fore.YELLOW + f"📦 {directory_path.name}")
    print_directory_structure(directory_path)


if __name__ == "__main__":
    main()