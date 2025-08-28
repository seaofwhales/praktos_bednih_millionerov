# inherit.py
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def information(self):
        print("Автомобиль")
        print(f"Бренд: {self.brand}")
        print(f"Модель: {self.model}")
        print(f"Год выпуска: {self.year}")


class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type, max_speed, engine_capacity, rotation_speed, pressure):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
        self.engine_capacity = engine_capacity
        self.max_speed = max_speed
        self.rotation_speed = rotation_speed
        self.pressure = pressure
    
    def engine_power_calc(self):
        engine_power = self.engine_capacity * self.pressure * self.pressure * 1000 / 120 / 0.735
        print(f"Мощность ДВС равна: {engine_power:.2f} лс")
        return engine_power

    def information(self):
        super().information()
        print(f"Вид топлива: {self.fuel_type}")
        print(f"Максимальная скорость: {self.max_speed} км/ч")
        print(f"Объем двигателя: {self.engine_capacity} TDI")
        print(f"Количество оборотов ДВС в минуту: {self.rotation_speed} об/мин")
        print(f"Среднее давление масла в ДВС: {self.pressure} кПа")