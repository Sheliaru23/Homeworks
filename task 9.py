print("program started")
# Task 1
products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]

sum = 0

for i in products:
    for name, details in i.items():
        print(name)

        sum += details["price"] * details["quantity"]

print("the total cost is: ", sum)

# Task 2

def convert_text(text):
    uppercase_letter = 0

    for i in text:
        if i.isupper():
            uppercase_letter += 1

    uppercase_text = text.upper()

    return uppercase_letter, uppercase_text

user_text = input("enter text - ")

uppercase_letter, result = convert_text(user_text)

print("number of uppercase letters: ", uppercase_letter)

print("text in uppercase: ", result)

# # Task 3

def camel_to_snake(text):

    result = ""

    for i in text:
        if i.isupper():
            result += "_" + i.lower()
        else:
            result += i
    return result

user_text = input("enter text: ")

result = camel_to_snake(user_text)

print("snake case: ", result)