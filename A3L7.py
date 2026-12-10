print("Enter Marks of 5 subjects:")
m1 = int(input())
m2 = int(input())
m3 = int(input())   
m4 = int(input())
m5 = int(input())
total = m1 + m2 + m3 + m4 + m5
avg = int(total / 5)
validrange = range(0, 101)
if avg not in validrange:
    print("Invalid Marks")
elif avg in range(91, 101):
    print("Your grade is A1")
elif avg in range(81, 91):
    print("Your grade is A2")
elif avg in range(71, 81):
    print("Your grade is B1")
elif avg in range(61, 71):
    print("Your grade is B2")
elif avg in range(51, 61):
    print("Your grade is C1")
elif avg in range(41, 51):
    print("Your grade is C2")