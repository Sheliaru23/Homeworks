print("program started")

print("Task 1")

num = int(input("enter a number - "))
fac = 1
for i in range(1, num + 1):
    fac = fac * i
    print(f"the factorial of {num} is", fac)

print("Task 2")

print("- multiplication table -")

for i in range(1,10):
    for k in range(1,10):
        print(i, "*", k, "=", i * k)

print("Task 3")

print("the amount to pay is 50 GEL")

s = 50
while s > 0:
    k = int(input("insert a banknote - "))

    if k == 5 or k == 10 or k == 20:
        s = s - k

        if s > 0:
            print(s, "GEL remains to be paid", s, "GEL")
        elif s < 0:
            print("payment is complete, here is your change,", k - (s +k), "GEL" )
        else:
            print("payment is complete")

    else:
        print("invalid banknote, enter only 5, 10 or 20 GEL banknote !")

print("program ended")

