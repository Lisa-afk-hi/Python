# Easy

# Function to calculate area of rectangle
def area(a,b):
    return(a*b)

w=int(input("Enter the width: "))
l=int(input("Enter the length: "))
print("The area of the rectangle is: ", area(w,l))

# Function to check even/odd
def even_odd(num):
    if(num%2==0):
        return "Even"
    else:
        return "Odd"

num=int(input("Enter a number: "))
print("The number is: ", even_odd(num))

# Function with default username
def default(a="guest"):
    return a

print("Welcome ", default())
print("Welcome ", default("Alice"))

# Function that accepts unlimited numbers and returns max
def max_num(*args):
    return max(args)

print("The maximum number is: ", max_num(*map(int, input("Enter numbers separated by commas: ").split(","))))

# Medium

# Build calculator using functions
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def divide(a,b):
    if b==0:
        return "Error: Division by zero"
    else:
        return a/b

choice = input("Enter operation (add, subtract, multiply, divide): ")
if choice in ('add', 'subtract', 'multiply', 'divide'):
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    if choice=='add':
        print(f"The sum of {a} and {b} is: {add(a,b)}")
    elif choice=='subtract':
        print(f"The difference of {a} and {b} is: {subtract(a,b)}")
    elif choice=='multiply':
        print(f"The multiplication of {a} and {b} is: {area(a,b)}")
    elif choice=='divide':
        print(f"The division of {a} and {b} is: {divide(a,b)}")

# Password validation function
def validate_password(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long"
    elif not any(char.isdigit() for char in password):
        return "Password must contain at least one digit"
    elif not any(char.isupper() for char in password):
        return "Password must contain at least one uppercase letter"
    elif not any(char.islower() for char in password):
        return "Password must contain at least one lowercase letter"
    else:
        return "Password is valid"

while True:

    password = input("Enter a password: ")
    result = validate_password(password)
    print(result)
    if result == "Password is valid":
        break

# Function that returns vowels from string
def vowels(s):
    return [char for char in s if char.lower() in 'aeiou']

print("The vowels in the string are: ", vowels(input("Enter a string: ")))

# Student grading function
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

score = int(input("Enter the student's score: "))
print(f"The student's grade is: {grade(score)}")

# Realistic
# Stimulate login function
def login(username, password):
    if username == "admin" and password == "password123":
        return "Login successful"
    else:
        return "Invalid username or password"

username = input("Enter username: ")
password = input("Enter password: ")
print(login(username, password))

# Build ATM MENU using functions

balance = 500
pin = 1234

while True:
    choice = input("Enter operation (deposit, check amount, withdraw, change pin, exit):")
    if choice in ("deposit, check amount, withdraw, change pin, exit"):
        if choice == "deposit":
            c_pin = int(input("Enter the pin:"))
            if c_pin == pin:
                sum = int(input("Enter amount to deposit in the system:"))
                balance = add(balance, sum)
                print(f"{sum} amount deposited.")
            else:
                print("Wrong pin.")

        if choice == "check amount":
            c_pin = int(input("Enter the pin:"))
            if c_pin == pin:
                print(balance)
            else:
                print("Wrong pin.")

        if choice == "withdraw":
            c_pin = int(input("Enter the pin:"))
            if c_pin == pin:
                sum = int(input("Enter amount to withdraw from the system:"))
                if sum >= balance:
                    print("Insufficient balance.")
                else:
                    balance = subtract(balance, sum)
                    print(f"{sum} amount withdrawn.")
            else:
                print("Wrong pin.")

        if choice == "change pin":
            c_pin = int(input("Enter the pin:"))
            if c_pin == pin:
                new_pin = int(input("Enter the new pin:"))
                confirm_pin = int(input("Re-enter the new pin:"))
                if new_pin == confirm_pin:
                    print("New pin saved.")
                    pin = new_pin
                else:
                    print("Pins not matched.")
            else:
                print("Wrong pin.")

        if choice == "exit":
            print("Thank you")
            break