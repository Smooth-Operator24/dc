import threading
import time


class ThreadDemo(threading.Thread):
    def __init__(self, name):
        threading.Thread.__init__(self)
        self.threadName = name
        print(f"Creating {self.threadName}")

    def run(self):
        print(f"Running {self.threadName}")
        try:
            for i in range(7, 0, -1):
                print(f"Thread: {self.threadName}, {i}")
                time.sleep(0.05)  # 50 ms
        except Exception as e:
            print(f"Thread {self.threadName} interrupted.")
        
        print(f"Thread {self.threadName} exiting.")


# Main
if __name__ == "__main__":
    T1 = ThreadDemo("Rohit")
    T2 = ThreadDemo("Raghu")
    T3 = ThreadDemo("Shivam")

    T1.start()
    T2.start()
    T3.start()

    T1.join()
    T2.join()
    T3.join()