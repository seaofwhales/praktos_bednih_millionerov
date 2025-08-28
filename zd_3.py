# zd_3.py
import asyncio

counter = 0  # Global counter

async def safe_increment(lock, increments, task_id):
    """Safely increment counter with lock"""
    global counter
    
    for _ in range(increments):
        async with lock:  # Acquire lock for atomic operation
            counter += 1
        await asyncio.sleep(0)  # Yield control to event loop
    
    print(f"Coroutine {task_id} completed")

async def main():
    global counter
    lock = asyncio.Lock()  # Synchronization lock
    tasks = []
    
    num_coroutines = 10
    increments_per_task = 100

    # Create coroutines
    for i in range(1, num_coroutines + 1):
        task = asyncio.create_task(
            safe_increment(lock, increments_per_task, i)
        )
        tasks.append(task)

    # Wait for all coroutines to complete
    await asyncio.gather(*tasks)
    
    expected_value = num_coroutines * increments_per_task
    print(f"\nFinal counter value: {counter}")
    print(f"Expected value: {expected_value}")
    print("Counter is correct!" if counter == expected_value else "Counter error!")

if __name__ == '__main__':
    asyncio.run(main())