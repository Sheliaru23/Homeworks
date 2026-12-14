print("program started")

# lesson 10: task - 1

def sum_inputs(count = 5):
    total = 0

    for i in range(count):
        num = int(input(f"enter number N {i + 1}: "))
        total += num

    return total

ans = sum_inputs()
print("SUM: ", ans)

ans2 = sum_inputs(3)
print("SUM: ", ans2)

# lesson 10: task - 2

def odd_and_even(*numbers):
    odd = []
    even = []

    for i in numbers:
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)

    return odd, even

odd1, even1 = odd_and_even(1, 2, 3, 4, 5, 6, 7, 8, 9, )

print("even: ", even1)
print("odd: ", odd1)

# lesson 10: task - 3

def count_word(sentence):

    count = {}

    sentence1 = sentence.lower().split()

    for i in sentence1:
        i = i.strip(",./;'")

        if i == "":
            continue

        if i in count:
            count[i] += 1
        else:
            count[i] = 1
    return count

text = input("enter text: ")

result = count_word(text)

print(result)

# lesson 10: task - 4

from functools import reduce

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]
price_under_100 = list(filter(lambda p: p["price"] < 100, products))
print(price_under_100)

name_price = list(map(lambda p: f"{p['name']} - {p['price']}", products))
print(name_price)

sorted_products = sorted(products, key = lambda p: p["price"])
print(sorted_products)

sum = reduce(lambda total, p: total + p["price"], products, 0)
print(sum)

# lesson 10: task - 5

def sum_numbers(n):
    if n == 1:
        return 1

    return n + sum_numbers(n - 1)

print(sum_numbers(10))

print("program ended")