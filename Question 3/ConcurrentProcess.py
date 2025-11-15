import threading
import time
import math

# -------------------------------
# 1. Discussion: Concurrency vs Parallelism
# -------------------------------
# In Python, threads run concurrently (not truly parallel) due to the Global Interpreter Lock (GIL).
# Only one thread executes Python bytecode at a time, but I/O-bound tasks can still overlap.
# True parallelism needs multiprocessing (separate memory spaces).

# -------------------------------
# 2. Factorial Function + Big-O
# -------------------------------
def factorial(n):
    """Calculate factorial iteratively."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
# Big-O Analysis:
# The loop runs n times -> O(n) time complexity.

# -------------------------------
# 3. Multithreading Experiment
# -------------------------------

def calculate_factorial_thread(n, results, index):
    """Worker function to calculate factorial and store result."""
    start_time = time.time_ns()
    factorial(n)
    end_time = time.time_ns()
    results[index] = (start_time, end_time)

def multithreaded_factorials():
    print("\n=== Multithreading Experiment ===")
    total_times = []
    for round_num in range(1, 11):  # 10 rounds
        results = [None, None, None]
        threads = []

        nums = [50, 100, 200]

        # Record the start time of first thread
        t1 = time.time_ns()

        for i, n in enumerate(nums):
            thread = threading.Thread(target=calculate_factorial_thread, args=(n, results, i))
            threads.append(thread)
            thread.start()

        # Wait for all threads to finish
        for thread in threads:
            thread.join()

        # Find t2 = end time of thread that finished last
        t2 = max(result[1] for result in results)
        total_time = t2 - t1
        total_times.append(total_time)

        print(f"Round {round_num}: Time taken = {total_time} ns")

    avg_time = sum(total_times) / len(total_times)
    print(f"\nAverage Time (Multithreading): {avg_time:.0f} ns")

# -------------------------------
# 4. Sequential (No Threading)
# -------------------------------

def sequential_factorials():
    print("\n=== Sequential Experiment ===")
    total_times = []
    nums = [50, 100, 200]

    for round_num in range(1, 11):
        t1 = time.time_ns()
        for n in nums:
            factorial(n)
        t2 = time.time_ns()

        total_time = t2 - t1
        total_times.append(total_time)
        print(f"Round {round_num}: Time taken = {total_time} ns")

    avg_time = sum(total_times) / len(total_times)
    print(f"\nAverage Time (Sequential): {avg_time:.0f} ns")

# -------------------------------
# 5. Run Experiments
# -------------------------------

if __name__ == "__main__":
    multithreaded_factorials()
    sequential_factorials()
