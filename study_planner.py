Study_time = int(input("How much time do you have to study? (in hours) "))
class_1 = int(input(" what is your grade for your first class (should be a number 1-100)"))
class_2 = int(input(" what is your grade for your second class (should be a number 1-100)"))
class_3 = int(input(" what is your grade for your third class (should be a number 1-100)"))
class_4 = int(input(" what is your grade for your fourth class (should be a number 1-100)"))
class_5 = int(input(" what is your grade for your fifth class (should be a number 1-100)"))

grades = [class_1, class_2, class_3, class_4, class_5]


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

print(str(low_1))
print(str(low_2))
print(str(mid))
print(str(high_2))
print(str(high_1))

