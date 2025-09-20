
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
elif age >= 16:
    print("You are eligible to drive (with restrictions).")
else:
    print("You are not yet eligible to vote or drive.")