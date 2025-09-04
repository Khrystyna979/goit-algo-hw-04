import sys
from pathlib import Path
from colorama import Fore, Back, Style

try:

    path = Path(sys.argv[1]) # Вказуємо перший аргумент як шлях

    if len(sys.argv) < 2: # Перевіряємо чи вказаний шлях як аргумент
        print('Please provide a path')
        sys.exit(1)

    if not path.exists(): # Перевіряємо чи існіє шлях
        print('Path is not existing')
        sys.exit(1)

    if not path.is_dir(): # Перевіряємо чи вказаний шлях це папка
        print('This is not a directory')
        sys.exit(1)

    for item in path.rglob('*'):  # Рекурсивно проходимо по всіх папках і файлах 
        if item.is_dir():
            print(Fore.BLUE + Back.WHITE + item.name + Style.RESET_ALL)
        else:
            print(Fore.LIGHTYELLOW_EX + item.name + Style.RESET_ALL)

except Exception as e:
    print(f'Error: {e}')
