import os
import json
import re
from geometry_utils import is_point_in_rectangle, translate_text

def parse_coordinates(input_str):
    """Парсити координати з різних форматів: (x, y), (x,y), x, y, x y, Q(x,y) тощо"""
    cleaned = input_str.strip()
    
    # Видалити літери на початку (Q, A, B тощо)
    cleaned = re.sub(r'^[A-Za-zА-Яа-яЁё]+\s*', '', cleaned)
    
    # Видалити дужки
    cleaned = cleaned.replace('(', ' ').replace(')', ' ')
    
    # Замінити коми на пробіли
    cleaned = cleaned.replace(',', ' ')
    
    # Розділити на числа
    parts = cleaned.split()
    
    # Витягти два числа
    numbers = []
    for part in parts:
        try:
            numbers.append(float(part))
        except ValueError:
            continue
    
    if len(numbers) >= 2:
        return numbers[0], numbers[1]
    elif len(numbers) == 1:
        raise ValueError("Введено тільки одну координату. Потрібно дві координати.")
    else:
        raise ValueError("Не вдалося розпізнати координати. Спробуйте формат: (x, y) або x y")

def read_data_from_file(filename):
    """Спроба прочитати дані з файлу"""
    try:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Перевірити наявність всіх необхідних ключів
                required_keys = ['x1', 'y1', 'x2', 'y2', 'x', 'y', 'language']
                if all(key in data for key in required_keys):
                    return data
    except (json.JSONDecodeError, KeyError, FileNotFoundError, ValueError):
        pass
    return None

def save_data_to_file(filename, data):
    """Зберегти дані у файл"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_input_data():
    """Отримати дані від користувача"""
    print("Введіть координати вершин прямокутної області:")
    
    while True:
        try:
            input_str = input("A(x1, y1): ")
            x1, y1 = parse_coordinates(input_str)
            break
        except ValueError as e:
            print(f"Помилка: {e}. Спробуйте ще раз.")
    
    while True:
        try:
            input_str = input("B(x2, y2): ")
            x2, y2 = parse_coordinates(input_str)
            break
        except ValueError as e:
            print(f"Помилка: {e}. Спробуйте ще раз.")
    
    while True:
        try:
            input_str = input("Введіть координати точки Q(x, y): ")
            x, y = parse_coordinates(input_str)
            break
        except ValueError as e:
            print(f"Помилка: {e}. Спробуйте ще раз.")
    
    language = input("Введіть мову інтерфейсу: ").strip().lower()
    
    return {
        'x1': x1, 'y1': y1,
        'x2': x2, 'y2': y2,
        'x': x, 'y': y,
        'language': language if language in ['uk', 'en'] else 'uk'
    }

def format_number(num):
    """Форматувати число без .0 для цілих"""
    if num == int(num):
        return int(num)
    return num

def display_results(data):
    """Відобразити результати"""
    x1, y1 = data['x1'], data['y1']
    x2, y2 = data['x2'], data['y2']
    x, y = data['x'], data['y']
    language = data.get('language', 'uk')
    
    # Використовуємо функцію перекладу
    print(translate_text('language', language))
    print(translate_text('coordinates_vertices', language))
    print(f"A(x1, y1): {format_number(x1)}, {format_number(y1)}")
    print(f"B(x2, y2): {format_number(x2)}, {format_number(y2)}")
    print(f"{translate_text('coordinates_point', language)}: {format_number(x)} {format_number(y)}")
    
    # Перевіряємо належність точки прямокутнику
    if is_point_in_rectangle(x, y, x1, y1, x2, y2):
        result_text = translate_text('point_belongs', language).format(
            format_number(x), format_number(y),
            format_number(x1), format_number(y1),
            format_number(x2), format_number(y2)
        )
        print(result_text, flush=True)
    else:
        result_text = translate_text('point_not_belongs', language).format(
            format_number(x), format_number(y),
            format_number(x1), format_number(y1),
            format_number(x2), format_number(y2)
        )
        print(result_text, flush=True)

def main():
    filename = "MyData"
    data = read_data_from_file(filename)
    
    if data is None:
        # Дані відсутні або некоректні - запитуємо у користувача
        data = get_input_data()
        save_data_to_file(filename, data)
        print(f"Дані збережено в файл {filename}")
        # Завершуємо роботу програми (як зазначено в схемі)
        return
    else:
        # Дані успішно прочитані з файлу - виконуємо основну логіку
        display_results(data)

if __name__ == "__main__":
    main()
