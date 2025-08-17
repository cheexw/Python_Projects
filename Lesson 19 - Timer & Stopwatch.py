#Lesson 19 - Timer & Stopwatch

'''import time

my_time = int(input("Please enter a time (in seconds):"))

# range (x, y, z); from x count to (y+-1); z=-1 indicates reverse
for x in range(my_time, -1, -1):
    print(x)
    time.sleep(1)

print("Time's up!")

# 00:00 form
my_time = int(input("Please enter a time (in seconds):"))

for x in range(my_time, -1, -1):
    seconds = x % 60
    # x/y will change to float; x//y will remain as int
    minutes = x // 60 % 60
    # x:02 means show 2 digits, with 0 in front
    print(f"{int(minutes):02}:{seconds:02}")
    time.sleep(1)

print("Time's up!")'''


#System Module
import time
print(time.ctime(0)) #System time
print(time.time()) #Seconds after system time

local_time = time.localtime()
print(local_time) #Dlsplayed as system object
#Convert to str
print(f"Formatted to str: {time.strftime("%Y-%m-%d %H:%M:%S", local_time)}")

time_str = "2024-12-07 18:13:40"
time_object = time.strptime(time_str,"%Y-%m-%d %H:%M:%S")
print(time_object) #Convert str to object

