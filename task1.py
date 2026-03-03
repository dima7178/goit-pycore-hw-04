def total_salary(path: str) -> tuple:
    """
    Обчислює загальну та середню заробітну плату розробників з файлу.

    :param path: шлях до текстового файлу
    :return: кортеж (загальна_сума, середня_зарплата)
    """
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                name, salary = line.split(",")
                total += int(salary)
                count += 1

        if count == 0:
            return (0, 0)

        average = total / count
        return (total, average)

    except FileNotFoundError:
        print("Файл не знайдено.")
        return (0, 0)
    except ValueError:
        print("Помилка в форматі даних.")
        return (0, 0)