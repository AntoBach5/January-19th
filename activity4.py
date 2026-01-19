speed_cyclist1 = 10
speed_cyclist2 = 20
speed_cyclist3 = 30

avg_speed = (speed_cyclist1+speed_cyclist2+speed_cyclist3)/3

print(f"The average speed is {avg_speed}")

if speed_cyclist1 < avg_speed:
    print("Cyclist 1 is slower than average")
elif speed_cyclist2 < avg_speed:
    print("Cyclist 2 is slower than average")
elif speed_cyclist3 < avg_speed:
    print("Cyclist 3 is slower than average")
else:
    print("More than 1 cyclist is smaller than average")