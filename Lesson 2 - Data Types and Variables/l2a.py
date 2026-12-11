# print("We have a right triangle, tell me positive lengths of A and B and I will calculate the area.")
# a = int(input("Enter length of A: "))
# b = int(input("Enter length of B: "))

# Area = (a * b) / 2 

# print(f"The area is: {Area}")

print("Tell me a number of seconds and I will tell you how many hours, minutes and seconds it is.")
a = int(input("Enter a number: "))

hours = a // 3600
minutes = (a - hours * 3600) // 60
seconds = (a - hours * 3600 - minutes* 60) 

print(f"{a} seconds are {hours} hours, {minutes} minutes, {seconds} seconds.")