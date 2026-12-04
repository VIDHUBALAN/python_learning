marks = {"Python": 85, "Maths": 72, "English": 90, "DBMS": 78, "Java": 88}
marks.update({"AI": 95})
marks.update({"Maths": 80})
del marks["English"]

py = marks["Python"]
java = marks["Java"]
key = marks.keys()
v = (marks.values())
item = marks.items()

total = 0
i = 0
for i in v:
    total += i
average = total/5

h = max(v)
for subject, value in item:
   if value == h:
       high = (subject, value)

count =0 
for subject, value in item:
    if value > 80:
        count += 1

print("=====Student report=====")
print("Python       :",py)
print("Java         :",java)
print("Keys         :",key)
print("Values       :",v)
print("Items        :",item)
print("Total marks  :",total)
print("Average      :",average)
print("Highest marks:",high)
print("Above 80     :",count)
print("Marks        :",marks)

