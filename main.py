import time

from worker import SleepyWorker, SquaredSumWorker


def calculate_sum_squares(n):
    print(sum(i**2 for i in range(1, n + 1)))


def sleep_a_bit(seconds):
    time.sleep(seconds)


def main():
    start_time = time.time()
    threads = []
    for i in range(1, 6):
        t = SquaredSumWorker(n=i)
        threads.append(t)
        print(f"Calculating sum of squares for {i}...")

    for t in threads:
        t.join()

    end_time = time.time()
    print(f"Total execution time: {end_time - start_time} seconds")

    sleep_start_time = time.time()

    sleepy_threads = []

    for i in range(1, 6):
        sleepy_worker = SleepyWorker(seconds=i)
        sleepy_threads.append(sleepy_worker)

    for t in sleepy_threads:
        t.join()

    end_time = time.time()


    
    print(f"Total sleep time: {end_time - sleep_start_time} seconds")


if __name__ == "__main__":
    main()