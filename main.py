import time
from threading import Thread


def calculate_sum_squares(n):
    print(sum(i**2 for i in range(1, n + 1)))


def sleep_a_bit(seconds):
    time.sleep(seconds)


def main():
    start_time = time.time()
    threads = []
    for i in range(1, 6):
        t = Thread(target=calculate_sum_squares, args=(i,))
        threads.append(t)
        print(f"Calculating sum of squares for {i}...")
        t.start()

    for t in threads:
        t.join()

    end_time = time.time()
    print(f"Total execution time: {end_time - start_time} seconds")

    sleep_start_time = time.time()

    for i in range(1, 6):
        print(f"Sleeping for {i} seconds...")
        sleep_a_bit(i)

    end_time = time.time()


    
    print(f"Total sleep time: {end_time - sleep_start_time} seconds")


if __name__ == "__main__":
    main()