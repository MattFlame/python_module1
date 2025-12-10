"""
Модуль з функціями для роботи з геометрією та перекладами
"""

def is_point_in_rectangle(x, y, x1, y1, x2, y2):
    """
    Перевірити, чи належить точка Q прямокутній області.
    
    Параметри:
    x, y - координати точки Q
    x1, y1 - координати першої вершини прямокутника (діагональ)
    x2, y2 - координати другої вершини прямокутника (діагональ)
    
    Повертає:
    True, якщо точка належить прямокутнику, False - інакше
    """
    min_x = min(x1, x2)
    max_x = max(x1, x2)
    min_y = min(y1, y2)
    max_y = max(y1, y2)
    
    return min_x <= x <= max_x and min_y <= y <= max_y


def translate_text(key, language='uk'):
    """
    Перекласти текст на вказану мову.
    
    Параметри:
    key - ключ тексту для перекладу
    language - код мови ('uk' для української, 'en' для англійської)
    
    Повертає:
    Перекладений текст (рядок з плейсхолдерами для format())
    """
    translations = {
        'uk': {
            'language': 'Мова: Українська',
            'coordinates_vertices': 'Координати вершин прямокутної області:',
            'coordinates_point': 'Координати точки Q(x, y)',
            'point_belongs': 'Точка Q({}, {}) належить прямокутній області з вершинами А({}, {}), В({},{}).',
            'point_not_belongs': 'Точка Q({}, {}) не належить прямокутній області з вершинами А({}, {}), В({},{}).'
        },
        'en': {
            'language': 'Language: English',
            'coordinates_vertices': 'Coordinates of rectangle vertices:',
            'coordinates_point': 'Coordinates of point Q(x, y)',
            'point_belongs': 'Point Q({}, {}) belongs to the rectangular area with vertices A({}, {}), B({},{}).',
            'point_not_belongs': 'Point Q({}, {}) does not belong to the rectangular area with vertices A({}, {}), B({},{}).'
        }
    }
    
    # Якщо мова не підтримується, використовуємо українську
    if language not in translations:
        language = 'uk'
    
    return translations.get(language, translations['uk']).get(key, key)

