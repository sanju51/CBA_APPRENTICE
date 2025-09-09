# Simple if statement
age = 18
if age >= 18:
    print("You are eligible to vote!")


#### If-Else Statement

# If-else statement
temperature = 25
if temperature > 30:
    print("It's hot outside!")
else:
    print("It's pleasant outside!")


#### If-Elif-Else Statement

# If-elif-else statement
score = 85
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'
print(f"Your grade is {grade}")


### Loop Structures

#### For Loop

# For loop with range
for i in range(5):
    print(f"Iteration {i}")

# For loop with list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"I like {fruit}")

# For loop with enumerate
for index, fruit in enumerate(fruits):
    print(f"{index+1}. {fruit}")


#### While Loop

# While loop
count = 0
while count < 5:
    print(f"Count is {count}")
    count += 1

# While loop with user input
user_input = ""
while user_input != "quit":
    user_input = input("Enter 'quit' to exit: ")
    print(f"You entered: {user_input}")


#### Loop Control Statements

# Break statement
for i in range(10):
    if i == 5:
        break
    print(i)  # Prints 0, 1, 2, 3, 4

# Continue statement
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)  # Prints odd numbers: 1, 3, 5, 7, 9


### Nested Control Structures

# Nested loops
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")

# Nested conditionals
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive!")
    else:
        print("You need to get a license first!")
else:
    print("You are not old enough to drive!")