import threading


class SquaredSumWorker(threading.Thread):
    def __init__(self, n,**kwargs):
        super().__init__(**kwargs)
        self.n = n
        self.start()

    def calculate_sum_of_squares(self):
        return sum(i**2 for i in range(1, self.n + 1))

    def run(self):
        result = self.calculate_sum_of_squares()
        print(f"Sum of squares for {self.n}: {result}")
