# parallel_generator.py
import concurrent.futures
import time
from tasks import task1_generator
import threading


def parallel_generator(num_threads=4, total=1_000_000):
    """
    Многопоточный генератор строк.
    """
    chunk_size = total // num_threads

    def generate_chunk(size):
        import random
        from string import ascii_lowercase
        return [''.join(random.choice(ascii_lowercase) for _ in range(10)) for _ in range(size)]

    with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
        futures = [executor.submit(generate_chunk, chunk_size) for _ in range(num_threads)]
        results = []
        for future in concurrent.futures.as_completed(futures):
            results.extend(future.result())
        return results


def compare_performance():
    print("Сравнение производительности:")
    print("="*50)

    # Однопоточная версия
    start = time.time()
    gen = task1_generator()
    for _ in range(10000):
        next(gen)
    single_time = time.time() - start
    print(f"Однопоточная версия (10к строк): {single_time:.4f} сек")

    # Многопоточная версия
    start = time.time()
    parallel_generator(num_threads=4, total=10000)
    multi_time = time.time() - start
    print(f"Многопоточная версия (10к строк, 4 потока): {multi_time:.4f} сек")

    print(f"Ускорение: {single_time/multi_time:.2f}x")


if __name__ == "__main__":
    compare_performance()