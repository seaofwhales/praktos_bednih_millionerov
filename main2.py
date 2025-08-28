# main2.py
from inherit import Vehicle, Car

def main():
    # Создаем объекты
    vehicle = Vehicle('Audi', 'A4B5', '1997')
    car = Car('Audi', 'A4B5', '1997', 'Дизель', 200, 1.9, 4500, 2.3)
    
    # Выводим информацию
    print("=== Информация о транспортном средстве ===")
    vehicle.information()
    print("\n=== Информация об автомобиле ===")
    car.information()
    print("\n=== Расчет мощности двигателя ===")
    car.engine_power_calc()

if __name__ == '__main__':
    main()