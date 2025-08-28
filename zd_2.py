# zd_2.py
import time
import multiprocessing

def process_file(file_id):
    """Simulate file processing"""
    print(f"File {file_id} processing started")
    time.sleep(2)  # Simulate processing time
    print(f"File {file_id} processing completed")
    return file_id

def parallel_processing(file_list, max_processes=10):
    """Process files in parallel"""
    print("\n=== Parallel Processing ===")
    start_time = time.time()

    with multiprocessing.Pool(processes=max_processes) as pool:
        pool.map(process_file, file_list)
        
    execution_time = time.time() - start_time
    print(f"Parallel processing completed in {execution_time:.2f} seconds")

def sequential_processing(file_list):
    """Process files sequentially"""
    print("\n=== Sequential Processing ===")
    start_time = time.time()

    for file_id in file_list:
        process_file(file_id)
        
    execution_time = time.time() - start_time
    print(f"Sequential processing completed in {execution_time:.2f} seconds")

def main():
    print("=== File Processing: Parallel vs Sequential ===")
    files = [1, 2, 3, 4, 5]
    max_processes = min(10, len(files))

    parallel_processing(files, max_processes)
    sequential_processing(files)

if __name__ == '__main__':
    main()