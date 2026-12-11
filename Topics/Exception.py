try:
    age = int(input("Enter your age: "))
    if age < 0:
     raise ValueError("Invalid Age")
except ValueError as e:
    if str(e) == "Invalid Age":
     print("Age must be posititve")
    else:
     print("Age must be a number")
else:
    print("Valid age")
finally:
    print("Program executed")