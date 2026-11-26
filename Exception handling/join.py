import threading
import time

def task():
    print("Task started")
    time.sleep(2)
    print("Task completed")

t1.threading.Thread(target=task)
t1.start()
t1.join()
print("Main program ended")