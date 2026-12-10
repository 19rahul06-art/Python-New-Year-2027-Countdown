# Print the countdown before samething "exciting " has happens 
# (like"lauching)  #Happy new year 2027
import time
count = int(input ("enter counter timing: "))

print("\n countedown Start Now: ")
for i in range(count,0,-1):
    print(i)
    time.sleep(1)

print("\n WOHOO ! HAPPY NEW YEAR 2027")