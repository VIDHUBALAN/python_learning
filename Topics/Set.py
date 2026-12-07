set = {101, 102, 103, 104, 105, 102, 103, 106, 107, 101}
print("====Attendance report=====")
print(len(set))
print(105 in set)
print(110 in set)
set.add(108)
print(set)
set.remove(104)
print(set)
set.add(102)
print(set)
late_students = {103, 106, 109, 110}
print(set & late_students)
print(set.union(late_students))
print(set - late_students)

