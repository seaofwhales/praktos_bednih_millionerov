from octogon import Octagon

def main():
    """
    Главная функция для демонстрации работы с восьмиугольником
    """
    print("==ДЕМОНСТРАЦИЯ РАБОТЫ С ВОСЬМИУГОЛЬНИКОМ==")
    print("=" * 50)
    
    try:
        # Создаем восьмиугольник со стороной 10
        octagon = Octagon(10)
        
        # Выводим информацию
        octagon.display_info()
        
        # Подробный вывод всех параметров
        print("ПОДРОБНЫЕ ВЫЧИСЛЕНИЯ:")
        print(f"Длина стороны: {octagon.side}")
        print(f"Радиус описанной окружности: {octagon.get_circumscribed_radius():.4f}")
        print(f"Радиус вписанной окружности: {octagon.get_inscribed_radius():.4f}")
        print(f"Площадь описанной окружности: {octagon.get_circumscribed_area():.4f}")
        print(f"Площадь вписанной окружности: {octagon.get_inscribed_area():.4f}")
        print(f"Периметр восьмиугольника: {octagon.get_perimeter():.4f}")
        print(f"Площадь восьмиугольника: {octagon.get_area():.4f}")
        
        # Отрисовываем фигуру
        print("\nОтрисовка фигуры...")
        octagon.draw()
        
    except ValueError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")

def demonstrate_different_sizes():
    """
    Демонстрация работы с разными размерами восьмиугольников
    """
    print("\n" + "=" * 50)
    print("==РАЗНЫЕ РАЗМЕРОВ==")
    print("=" * 50)
    
    sizes = [5, 10, 15]
    
    for size in sizes:
        print(f"\nВосьмиугольник со стороной {size}:")
        octagon = Octagon(size)
        print(f"Площадь: {octagon.get_area():.2f}")
        print(f"Периметр: {octagon.get_perimeter():.2f}")

if __name__ == '__main__':
    main()
    demonstrate_different_sizes()