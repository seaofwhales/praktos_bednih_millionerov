import asyncio
import time

async def async_task(name, delay):
    """Асинхронная задача с задержкой"""
    print(f"Задача '{name}' началась, задержка: {delay} сек")
    await asyncio.sleep(delay)
    print(f"Задача '{name}' завершена после {delay} сек")
    return f"Результат задачи '{name}'"

async def run_async_tasks():
    """Запуск асинхронных задач одновременно"""
    print("=== ЗАПУСК АСИНХРОННЫХ ЗАДАЧ (одновременно) ===")
    start_time = time.time()
    
    # Создаем задачи с разными задержками
    tasks = [
        async_task("Задача 1", 3),
        async_task("Задача 2", 1),
        async_task("Задача 3", 4),
        async_task("Задача 4", 2),
        async_task("Задача 5", 5)
    ]
    
    # Запускаем все задачи одновременно и ждем их завершения
    results = await asyncio.gather(*tasks)
    
    end_time = time.time()
    print(f"Все асинхронные задачи завершены за {end_time - start_time:.2f} секунд\n")
    return results, end_time - start_time

async def run_sequential_tasks():
    """Запуск задач последовательно"""
    print("=== ЗАПУСК ЗАДАЧ ПОСЛЕДОВАТЕЛЬНО ===")
    start_time = time.time()
    
    # Выполняем задачи последовательно
    result1 = await async_task("Задача 1", 3)
    result2 = await async_task("Задача 2", 1)
    result3 = await async_task("Задача 3", 4)
    result4 = await async_task("Задача 4", 2)
    result5 = await async_task("Задача 5", 5)
    
    results = [result1, result2, result3, result4, result5]
    end_time = time.time()
    print(f"Все последовательные задачи завершены за {end_time - start_time:.2f} секунд\n")
    return results, end_time - start_time

async def main():
    """Основная функция"""
    # Запуск асинхронных задач
    async_results, async_time = await run_async_tasks()
    
    # Небольшая пауза между запусками
    print("Ждем 2 секунды перед запуском последовательных задач...\n")
    await asyncio.sleep(2)
    
    # Запуск последовательных задач
    sequential_results, sequential_time = await run_sequential_tasks()
    
    # Сравнение результатов
    print("=== СРАВНЕНИЕ РЕЗУЛЬТАТОВ ===")
    print(f"Асинхронное выполнение: {async_time:.2f} секунд")
    print(f"Последовательное выполнение: {sequential_time:.2f} секунд")
    
    time_difference = sequential_time - async_time
    improvement = (time_difference / sequential_time) * 100
    
    print(f"\nАсинхронный подход быстрее на {time_difference:.2f} секунд")
    print(f"Это улучшение производительности на {improvement:.1f}%")
    
    # Проверка, что результаты одинаковые
    if async_results == sequential_results:
        print("\nРезультаты выполнения задач идентичны в обоих режимах")
    else:
        print("\nВнимание: результаты выполнения задач различаются!")

if __name__ == "__main__":
    # Запуск асинхронной программы
    asyncio.run(main())