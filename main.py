print("S T A R T E D  P R O G R A M")
try:
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter another number:"))

    print(num1 / num2)

except ValueError:
    print("enter a valid number")

except ZeroDivisionError:
    print("You cannot divide by zero")

except Exception as e:
    print(f"An error occurred: {e}")

else:
    print("No error occurred")

finally:
    print("F I N I S H E D  P R O G R A M")
