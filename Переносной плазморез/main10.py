import time
print(time.time())
timer = time.time()
while True:
    if timer+0.05 < time.time():
        print('шаг двигателя')
        timer = time.time()