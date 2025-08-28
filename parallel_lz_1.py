import requests
import threading
import time

# Список URL-адресов для скачивания
urls = [
    'https://www.google.com',
    'https://www.youtube.com',
    'https://www.facebook.com',
    'https://www.soundcloud.com',
    'https://www.reddit.com',
    'https://www.instagram.com',
    'https://www.linkedin.com',
    'https://www.twitter.com',
    'https://www.github.com',
    'https://stackoverflow.com'
]

def download_content(url):
    """Функция для скачивания содержимого веб-страницы"""
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        print(f"Скачано {url} (размер: {len(response.content)} байт)")
    except Exception as e:
        print(f"Ошибка при скачивании {url}: {str(e)}")

def sequential_download():
    """Последовательное скачивание"""
    start_time = time.time()
    for url in urls:
        download_content(url)
    return time.time() - start_time

def threaded_download():
    """Многопоточное скачивание"""
    threads = []
    start_time = time.time()
    
    # Создание и запуск потоков
    for url in urls:
        thread = threading.Thread(target=download_content, args=(url,))
        threads.append(thread)
        thread.start()
    
    # Ожидание завершения всех потоков
    for thread in threads:
        thread.join()
    
    return time.time() - start_time

if __name__ == "__main__":
    print("Начинаем последовательное скачивание...")
    seq_time = sequential_download()
    print(f"Последовательное скачивание заняло: {seq_time:.2f} секунд\n")
    
    print("Начинаем многопоточное скачивание...")
    thread_time = threaded_download()
    print(f"Многопоточное скачивание заняло: {thread_time:.2f} секунд\n")
    
    # Сравнение результатов
    speed_diff = seq_time - thread_time
    if speed_diff > 0:
        print(f"Многопоточный подход быстрее на {speed_diff:.2f} секунд ({speed_diff/seq_time*100:.1f}%)")
    else:
        print(f"Последовательный подход быстрее на {abs(speed_diff):.2f} секунд")