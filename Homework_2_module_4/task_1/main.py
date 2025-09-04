
from pathlib import Path

def total_salary(path: Path) -> tuple:
    """
    Function for searching total and average salary of all developers
    input: path
    output: tuple that contain total and average salary of all developers
    """

    salary_of_all_developers = 0
    name_of_workers = []

    try:
        with open(path, encoding='utf-8') as file:
            for line in file:
                name, salary = line.strip().split(',')
                salary_of_all_developers += int(salary)
                name_of_workers.append(name)
        average_salary = salary_of_all_developers / len(name_of_workers)
    except FileNotFoundError:
        print('Error: File not found')
        return 0, 0
    except Exception as e:
        print(f'Error: {e}')
        return 0, 0

    return salary_of_all_developers, average_salary

path_to_file = Path('task_1/salaries.txt')

total, average = total_salary(path_to_file)
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")