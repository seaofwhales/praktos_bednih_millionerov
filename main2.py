from octagon import Octagon

def main():
    print(" _ДЕМОНСТРАЦИЯ ВОСЬМИУГОЛЬНИКА_")
    print("=" * 40)
    
    # Создаем восьмиугольник
    octagon = Octagon(10)
    
    # Показываем информацию
    octagon.show_info()
    
    # Подробный вывод
    print("\n  РАСЧЕТЫ:")
    print(f"• Длина стороны: {octagon.side}")
    print(f"• Коэффициент k: {octagon.k:.6f}")
    print(f"• Периметр: {octagon.perimeter():.4f}")
    print(f"• Площадь: {octagon.area():.4f}")
    print(f"• Радиус описанной окружности: {octagon.circumscribed_radius():.4f}")
    print(f"• Радиус вписанной окружности: {octagon.inscribed_radius():.4f}")
    print(f"• Площадь описанной окружности: {octagon.circumscribed_area():.4f}")
    print(f"• Площадь вписанной окружности: {octagon.inscribed_area():.4f}")
    
    # Показываем координаты вершин
    print("\n _КООРДИНАТЫ ВЕРШИН_:")
    coords = octagon.get_coordinates()
    for i, (x, y) in enumerate(coords, 1):
        print(f"Вершина {i}: ({x:.2f}, {y:.2f})")
    
    # Рисуем фигуру
    print("\n Отрисовываем фигуру...")
    octagon.draw()

def demo_different_sizes():
    """Демонстрация разных размеров"""
    print("\n" + "=" * 40)
    print("_РАЗНЫЕ РАЗМЕРЫ ВОСЬМИУГОЛЬНИКОВ_")
    print("=" * 40)
    
    sizes = [5, 10, 15, 20]
    
    for size in sizes:
        oct = Octagon(size)
        props = oct.get_all_properties()
        print(f"\nСторона {size}: Периметр = {props['perimeter']:.1f}, "
              f"Площадь = {props['area']:.1f}")

if __name__ == "__main__":
    main()
    demo_different_sizes()