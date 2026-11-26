#parameter passing in thread
import threading
def greet(name,age):
    print("Hello",name)
    print("Age is",age)
t1=threading.Thread(target=greet,args=("Aarav",21)) #',' means it is excepting us to put the tuple
t1.start()
t1.join()