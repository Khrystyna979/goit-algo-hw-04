# Ваше завдання - розробити функцію get_cats_info(path), яка читає цей файл та повертає список словників з 
# інформацією про кожного кота.

from pathlib import Path

def get_cats_info(path: Path) -> list[dict]:
    """
    Function that read file and return information about each cat
    input: Path,
    output: list[dict] 
    """
    cats_info = []

    try:
        with open(path, encoding='utf-8') as file:
            for line in file.readlines():
                cat_ID, cat_name, cat_age = line.strip().split(',')
                cat_dict = {
                    'id': cat_ID,
                    'name': cat_name,
                    'age': cat_age
                }
                cats_info.append(cat_dict)
            return cats_info
    except FileNotFoundError:
        print('Error: File not found')
        return [{}]
    except Exception as e:
        print(f'Error: {e}')
        return [{}]


cats_info = get_cats_info('task_2/cats_info.txt')
print(cats_info)

