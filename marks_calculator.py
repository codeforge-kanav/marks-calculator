name = input("Enter your name: ")

while True:
    mat = float(input("Enter your marks in Maths (out of 100): "))
    if 0 <= mat <= 100:
        break
    print("Marks must be between 0 and 100. Try again.")

while True:
    sci = float(input("Enter your marks in Science (out of 100): "))
    if 0 <= sci <= 100:
        break
    print("Marks must be between 0 and 100. Try again.")

while True:
    ssc = float(input("Enter your marks in Social Science (out of 100): "))
    if 0 <= ssc <= 100:
        break
    print("Marks must be between 0 and 100. Try again.")

while True:
    eng = float(input("Enter your marks in English (out of 100): "))
    if 0 <= eng <= 100:
        break
    print("Marks must be between 0 and 100. Try again.")

while True:
    hin = float(input("Enter your marks in Hindi (out of 100): "))
    if 0 <= hin <= 100:
        break
    print("Marks must be between 0 and 100. Try again.")

while True:
    ai = float(input("Enter your marks in AI (out of 100): "))
    if 0 <= ai <= 100:
        break
    print("Marks must be between 0 and 100. Try again.")

total = mat+sci+ssc+eng+hin+ai
perc = (total*100)/600

print("Marks received for",name)
print("Total Marks:",total,"/ 600")
print("Percentage:",perc,"%")

if perc >= 91:
    grade = "A1"
elif perc >= 81:
    grade = "A2"
elif perc >= 71:
    grade = "B1"
elif perc >= 61:
    grade = "B2"
elif perc >= 51:
    grade = "C1"
elif perc >= 41:
    grade = "C2"
elif perc >= 33:
    grade = "D"
elif perc >= 21:
    grade = "E1"
else:
    grade = "E2"

print("Grade:",grade)
