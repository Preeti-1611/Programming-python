year = 2024

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")



for i in range(1,6):
    for j in range(1,6):
        print("*",end=" ")
    print()