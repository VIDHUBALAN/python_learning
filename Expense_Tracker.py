expenses = [150, 250, 100, 300, 180]
categories = ("Food", "Travel", "Food", "Shopping", "Travel")
uniqe = {"Food", "Travel", "Shopping"}
dict = {"Food": 250, "Travel":430, "Shopping":300}

#Add new expense
dict["Food"] += 120
expenses.append(120)
items = dict.items()

#total expense
total = 0
for i in expenses:
    total += i

#average expenses
average = total/len(expenses)

#highest individual spending
I_high = max(expenses)
for i in range(len(expenses)):
    if expenses[i] == I_high:
        i_high = (categories[i], I_high)
        break

#highest expense
high = max(dict,key=dict.get)
for category, expense in items:
   if expense == high:
      high = (category, expense)
       
#expense above 200
count = 0
for i in expenses:
   if i > 200:
     count += 1

#finaly report
print("====Expense_Tracker====")
print("Total expense              :", total)
print("Average expense            :", round(average,2))
print("Highest catogory expense   :", high,dict[high])
print("Highest indidvidual expense:", i_high[0],i_high[1])
print("expense above 200          :", count)
#category wise spending
for category, expense in items:
      table = (category, expense)
      print(category, ":", expense)
print("Unique categories")
for u in  uniqe:
     print(u)
