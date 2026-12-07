expense =[150, 250, 100, 300, 180, 220, 120]
total = sum(expense)
average = total/7
highest = max(expense)
print("===Weekly Expense===")
print("Total:", total)
print("Average:", average)
print("Highest:", highest)
i = 0
for expense in expense:
 if expense >200:
      i += 1
print("Days above $200:",i)
     
