print("program started")

print("Task 1")

num_lst = [1, 2, 3, 4, 5]
s = 0
c = 0
for i in num_lst:
    s = s + i
    c = c + 1
average = s / c

print("sum of numbers is -", s, "and the average of numbers is -", average)

print("Task 2")

lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
unique_lst = []
for i in lst:
    if i not in unique_lst:
        unique_lst.append(i)
print(unique_lst)

print("Task 3")

import random

lst = [random.randint(-50,50) for i in range(20)]
int_lst = [i for i in lst if i % 2 == 0]
print("first list:",lst)
print("list of even numbers:", int_lst)

print("Task 4")

persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]
while True:
    name = input("enter your name: ").capitalize()
    if name.lower() == "stop":
        break
    a = False
    for i in persons:
        if i[0] == name:
            a = True
            break
    if a:
        surname = input("enter your surname: ").capitalize()
        if surname.lower() == "stop":
            break
        a_i = False
        for i in persons:
            if i[0] == name and i[1] == surname:
                print("age is ", i[2])
                a_i = True
                break
        if not a_i:
             print("invalid surname")
    else:
        print("invalid name")