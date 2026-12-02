expenses = (150, 250, 100, 300, 180, 220, 120)
day1 = expenses[0]
day7 = expenses[-1]
total = len(expenses)
i= 0
for expense in expenses:
    i += expense
j = 0  
for expense in expenses:
        if expense > 200:
              j += 1
    
average = i/7
Highest = max(expenses)

print("===WEEKLY EXPENSE REPORT===")
print("day 1 expense:", day1)
print("Day 7 expense:",day7)
print("Total no. of expense: ", total)
print("Total expense: ", i)
print("Average expense: ", round(average,2))
print("Days above 200:", j)
print("Highest expense: ", Highest)
