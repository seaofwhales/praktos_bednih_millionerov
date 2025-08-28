import multiprocessing
import random
import time

def number_generator(conn, count=1000):
    """Процесс-генератор случайных чисел"""
    print(f"Генератор: начал генерацию {count} чисел...")
    
    for i in range(count):
        # Генерация случайного числа в заданном диапазоне
        num = random.randint(-1_000_000, 1_000_000)
        # Отправка числа через Pipe
        conn.send(num)
        # Небольшая задержка для наглядности
        time.sleep(0.001)
    
    # Объявление о завершении генерации
    conn.send(None)
    print("Генератор: завершил генерацию чисел")
    conn.close()

def square_calculator(conn):
    """Процесс-вычислитель квадратов чисел"""
    print("Вычислитель: начал вычисление квадратов...")
    results = []
    
    while True:
        # Получение числа из Pipe
        num = conn.recv()
        
        # Проверка сигнала о завершении
        if num is None:
            break
        
        # Вычисление квадрата числа
        square = num * num
        results.append((num, square))
        
        # Вывод первых 5 и последних 5 результатов для демонстрации
        if len(results) <= 5 or len(results) >= 995:
            print(f"Вычислитель: {num}² = {square}")
    
    print("Вычислитель: завершил вычисления")
    print(f"Вычислитель: обработано {len(results)} чисел")
    
    # Вывод статистики
    if results:
        first_five = results[:5]
        last_five = results[-5:]
        print("\nПервые 5 результатов:")
        for num, square in first_five:
            print(f"  {num}^2 = {square}")
        
        print("\nПоследние 5 результатов:")
        for num, square in last_five:
            print(f"  {num}^2 = {square}")

if __name__ == "__main__":
    # Создание Pipe для обмена данными между процессами
    parent_conn, child_conn = multiprocessing.Pipe()
    
    # Создание процессов
    generator_process = multiprocessing.Process(
        target=number_generator, 
        args=(child_conn, 1000)
    )
    
    calculator_process = multiprocessing.Process(
        target=square_calculator, 
        args=(parent_conn,)
    )
    
    # Вычисление времени выполнения
    start_time = time.time()
    
    # Запуск процессов
    generator_process.start()
    calculator_process.start()
    
    # Ожидание завершения процессов
    generator_process.join()
    calculator_process.join()
    
    end_time = time.time()
    
    print(f"\nОбщее время выполнения: {end_time - start_time:.3f} секунд")