Study_time = int(input("How much time do you have to study? (in hours) " ))

class_1 = input("What is your first class? ")
class_2 = input("What is your second class? ")
class_3 = input("What is your third class? ")
class_4 = input("What is your fourth class? ")
class_5 = input("What is your fifth class? ")


class_1g = int(input(" what is your grade for " + class_1 + " (should be a number 1-100)"))
class_2g = int(input(" what is your grade for " + class_2 + "(should be a number 1-100)"))
class_3g = int(input(" what is your grade for " + class_3 + "(should be a number 1-100)"))
class_4g = int(input(" what is your grade for " + class_4 + "(should be a number 1-100)"))
class_5g = int(input(" what is your grade for " + class_5 + "(should be a number 1-100)"))

grades = [class_1g, class_2g, class_3g, class_4g, class_5g]


low_1 = grades[0]
low_2 = float("inf")
high_1 = grades[0]
high_2 = float("-inf")
mid = float("inf")

for a in range(1, len(grades)):
    if low_1 > grades[a]:
        mid = low_2
        low_2 = low_1
        low_1 = grades[a]
    elif low_2 > grades[a] and grades[a] >= low_1:
        low_2 = grades[a]
    elif mid > grades[a] and grades[a] >= low_2:
        mid = grades[a]

for b in range(1, len(grades)):
    if high_1 < grades[b]:
        high_2 = high_1
        high_1 = grades[b]
    elif high_2 < grades[b] and grades[b] <= high_1:
        high_2 = grades[b]









        
"""
print(str(low_1))
print(str(low_2))
print(str(mid))
print(str(high_2))
print(str(high_1))
"""