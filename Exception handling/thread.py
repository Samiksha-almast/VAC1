#thread()---create a thread obj.
#the target parameter tells the thread which function to execute.

import threading
def greet():
    print("Hello from the thread")

t1=threading.Thread(target=greet)
t1.start()


# threading----Module
# thread---class
#target---argument
#target=greet passes a function to the thread to execute
#threading.thread creates a thread object


