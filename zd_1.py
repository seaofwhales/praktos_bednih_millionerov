# zd_1.py
import threading
import time

def task_execution(task_id, semaphore):
    """Execute task with semaphore control"""
    with semaphore:
        print(f"Task {task_id} started")
        time.sleep(2)  # Simulate work
        print(f"Task {task_id} completed")

def main():
    semaphore = threading.Semaphore(5)  # Limit to 5 concurrent threads
    threads = []
    
    print("Starting 100 tasks with 5-thread limit")
    start_time = time.time()

    # Create and start threads
    for i in range(100):
        thread = threading.Thread(target=task_execution, args=(i, semaphore))
        threads.append(thread)
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()
        
    execution_time = time.time() - start_time
    print(f"\nAll tasks completed in {execution_time:.2f} seconds")

if __name__ == "__main__":
    main()