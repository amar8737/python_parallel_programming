import threading


class SquaredSumWorker(threading.Thread):
    def __init__(self, n):
        super().__init__()
        self.n = n

    def run(self):
        print(f"Calculating sum of squares for {self.n}...")
        result = sum(i**2 for i in range(1, self.n + 1))
        print(f"Sum of squares for {self.n}: {result}")