#coubnting down from a float number
import time
start = float(input('Enter a Float number to start countdown: '))
while start > 0:
    print(start)
    time.sleep(1)
    start -= 0.5
print("Countdown finished!")
