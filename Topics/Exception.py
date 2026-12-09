try:
    a = int(input("Enter your age: "))
    if a <=0 :
        raise ValueError()
except  ValueError:
    print("Age not to be negative")
    
else:
    print("Age be a number")
finally:
    print("Age validation is completed")