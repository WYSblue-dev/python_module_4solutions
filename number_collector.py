# Snippet 1

# print("The answer is: " + 42)

# Prediction
# This will produce a Type error 42 needs to be converted to a str

# Actual Error
#     print("The answer is: " + 42)
#           ~~~~~~~~~~~~~~~~~~^~~~
# TypeError: can only concatenate str (not "int") to str

# fix
print("The answer is: " + str(42))


# Snippet 2

# favorite = input("Favorite number: ")
# result = favorite + 10
# print(result)

# Prediction
# This will produce another type error. The str needs to be converted to an int
# for the variable rresult to print correctly as a additive result

# Actual Error
#     result = favorite + 10
#              ~~~~~~~~~^~~~
# TypeError: can only concatenate str (not "int") to str

# fix
favorite = input("Favorite number: ")
result = int(favorite) + 10
print(result)

# Snippet 3

# print("Hello World)

# Prediction
# this will produce a syntax error because there is an unterminated double quote

# Actual Error
#     print("Hello World)
#           ^
# SyntaxError: unterminated string literal (detected at line 26)

# fix
print("Hello World")


# Snippet 4

# age = int("twenty-five")

# Prediction
# This will produce a Value error when int tries to convert to a number from a
# str it cannot contain leters only numbers.

# Actual Error
#     age = int("twenty-five")
# ValueError: invalid literal for int() with base 10: 'twenty-five'

# fix
age = int("25")

# Snippet 5

# print(username)
# Prediction
# This will produce a NameError since no variable has been defined with the
# naming assignment.

# Actual Error
#     print(username)
#           ^^^^^^^^
# NameError: name 'username' is not defined

# fix
username = input("username: ")
print(username)

# use of docstr for reference
"""
Part 2: Crash-Proof Number Collector (15 minutes)

Create a file called number_collector.py that:

Asks the user to enter 3 numbers, one at a time
Wraps each input() + int() conversion in a try/except ValueError
If the user enters invalid input, prints a helpful message and sets that value to 0 as a default
After all 3 inputs, prints:
Each number entered
The sum
The average (as a float with 2 decimal places)
Example interaction (with one bad input):

Enter number 1: 10
Enter number 2: abc
That's not a valid number. Using 0 instead.
Enter number 3: 5

Your numbers: 10, 0, 5
Sum: 15
Average: 5.00



Deliverable: Your error predictions from Part 1 and a working number_collector.py.
"""
while True:
    total_numbers = 3
    try:
        number1 = int(input("Enter a number here: "))
    except:
        if ValueError:
            print("That's not a valid number. Using 0 instead.")
            number1 = 0
    try:
        number2 = int(input("Enter a number here: "))
    except:
        if ValueError:
            print("That's not a valid number. Using 0 instead.")
            number2 = 0
    try:
        number3 = int(input("Enter a number here: "))
    except:
        if ValueError:
            print("That's not a valid number. Using 0 instead.")
            number3 = 0
    print(f"Your numbers were as follows: {number1}, {number2}, {number3}")
    print(f"Sum: {number1 + number2 + number3}")
    print(f"Average: {(number1 + number2 + number3)/total_numbers}")
    replay = input("Try again?(y/n): ")
    if "y" in replay:
        continue
    else:
        break
