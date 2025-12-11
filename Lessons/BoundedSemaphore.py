from threading import Thread, BoundedSemaphore, current_thread
import time
import random
max_connections = 5
pool = BoundedSemaphore(value=max_connections)




def test():
    
    with pool:
        slp = random.randint(1, 6)
        print(current_thread().name)
        time.sleep(slp)
            


for i in range(10):
    Thread(target=test, name=f'thr-{i}').start()
    