import time

try:
    num1 = float(input('Enter first number: '))
    num2 = float(input('Enter second number: '))
except ValueError:
    print("Please enter valid numbers.")
else:
    print('Wait 3 sec')
    time.sleep(3)
    if num1 == 0 or num2 == 0:
        print("You can't use 0 for multiplication")
    else:
        print('Your result of multiplication:', num1 * num2)
    if num1 == 0 or num2 == 0:
        print("You can't use 0 for division")
    else:
        print('Your result of division:', num1 / num2)
    print('Your result of addition:', num1 + num2)
    print('Your result of subtraction:', num1 - num2)
