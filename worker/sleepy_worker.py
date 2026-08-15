import threading
import time


class SleepyWorker(threading.Thread):
    def __init__(self, seconds,**kwargs):
        super().__init__(**kwargs)
        self.seconds = seconds
        self.start()

    def run(self):
        print(f"Sleeping for {self.seconds} seconds...")
        time.sleep(self.seconds)