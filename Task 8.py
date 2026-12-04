print("started program")
print("Task 1")

my_dict = {}
for i in range(1,11):
    my_dict[i] = i ** 2
print(my_dict)

print("Task 2")

fruit_dict = {}
while True:
    fruit = input("enter your favourite fruit - ")
    if fruit == "stop":
        break
    if fruit in fruit_dict:
        fruit_dict[fruit] += 1
    else:
        fruit_dict[fruit] = 1
print(fruit_dict)
print("progran ended")