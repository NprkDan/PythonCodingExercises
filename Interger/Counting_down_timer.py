#Count down timer while using integer input from user
import time

timer = int(input("Please enter time in seconds: "))
while timer >= 0:
    print("time left:", timer, "seconds")
    time.sleep(1)
    timer = timer - 1
else:
    print("Time's up!")
