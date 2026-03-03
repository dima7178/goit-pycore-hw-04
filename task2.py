def get_cats_info(path):
    cats = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()  # прибираємо зайві пробіли та \n
                
                if not line:  # пропускаємо порожні рядки
                    continue
                
                parts = line.split(',')
                
                if len(parts) != 3:
                    print(f"Неправильний формат рядка: {line}")
                    continue
                
                cat_id, name, age = parts
                
                cat_dict = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }
                
                cats.append(cat_dict)
                
    except FileNotFoundError:
        print(f"Файл за шляхом '{path}' не знайдено.")
    except Exception as e:
        print(f"Сталася помилка при читанні файлу: {e}")
    
    return cats