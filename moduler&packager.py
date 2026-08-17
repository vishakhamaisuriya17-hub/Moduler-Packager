import datetime
import math
import random
import string
import uuid
import os


def datetime_operations():
    while True:
        print("\n========================")
        print("Datetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            now = datetime.datetime.now()
            print("\nCurrent Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))

        elif choice == "2":
            date1 = input("\nEnter the first date (YYYY-MM-DD): ")
            date2 = input("Enter the second date (YYYY-MM-DD): ")

            d1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
            d2 = datetime.datetime.strptime(date2, "%Y-%m-%d")

            difference = abs((d2 - d1).days)

            print("========================")
            print("Difference:", difference, "days")
            print("========================")

        elif choice == "3":
            date = input("\nEnter date (YYYY-MM-DD): ")

            d = datetime.datetime.strptime(date, "%Y-%m-%d")

            print("Formatted Date:", d.strftime("%d-%m-%Y"))

        elif choice == "4":
            import time

            print("\nStopwatch started...")
            input("Press Enter to stop...")

            print("Stopwatch stopped.")

        elif choice == "5":
            import time

            seconds = int(input("\nEnter countdown seconds: "))

            while seconds > 0:
                print("Time remaining:", seconds)
                time.sleep(1)
                seconds -= 1

            print("Countdown finished!")

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


def mathematical_operations():
    while True:
        print("\n========================")
        print("Mathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            number = int(input("\nEnter a number: "))
            print("Factorial:", math.factorial(number))
            print("========================")

        elif choice == "2":
            principal = float(input("\nEnter principal amount: "))
            rate = float(input("Enter rate of interest (in %): "))
            time = float(input("Enter time (in years): "))

            interest = principal * (1 + rate / 100) ** time - principal

            print("Compound Interest:", round(interest, 2))

        elif choice == "3":
            angle = float(input("\nEnter angle in degrees: "))

            radians = math.radians(angle)

            print("Sin:", round(math.sin(radians), 4))
            print("Cos:", round(math.cos(radians), 4))
            print("Tan:", round(math.tan(radians), 4))

        elif choice == "4":
            print("\n1. Circle")
            print("2. Rectangle")
            print("3. Triangle")

            shape = input("Enter your choice: ")

            if shape == "1":
                radius = float(input("Enter radius: "))
                area = math.pi * radius * radius
                print("Area of Circle:", round(area, 2))

            elif shape == "2":
                length = float(input("Enter length: "))
                width = float(input("Enter width: "))
                area = length * width
                print("Area of Rectangle:", area)

            elif shape == "3":
                base = float(input("Enter base: "))
                height = float(input("Enter height: "))
                area = 0.5 * base * height
                print("Area of Triangle:", area)

            else:
                print("Invalid choice!")

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


def random_data_generation():
    while True:
        print("\n========================")
        print("Random Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            number = random.randint(1, 100)
            print("\nRandom Number:", number)

        elif choice == "2":
            numbers = [random.randint(1, 100) for i in range(10)]
            print("\nRandom List:", numbers)

        elif choice == "3":
            length = int(input("\nEnter password length: "))

            characters = string.ascii_letters + string.digits + "!@#$%"

            password = ""

            for i in range(length):
                password += random.choice(characters)

            print("Generated Password:", password)

        elif choice == "4":
            otp = random.randint(100000, 999999)
            print("\nGenerated OTP:", otp)

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


def generate_uuid():
    print("\nGenerate Unique Identifiers:")
    print("============================")

    unique_id = uuid.uuid4()

    print("Generated UUID:", unique_id)


def file_operations():
    while True:
        print("\n========================")
        print("File Operations (Custom Module):")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            filename = input("\nEnter file name: ")

            try:
                open(filename, "x").close()
                print("File created successfully!")
            except FileExistsError:
                print("File already exists!")

        elif choice == "2":
            filename = input("\nEnter file name: ")
            data = input("Enter data to write: ")

            with open(filename, "w") as file:
                file.write(data)

            print("Data written successfully!")

        elif choice == "3":
            filename = input("\nEnter file name: ")

            try:
                with open(filename, "r") as file:
                    data = file.read()

                print("\nFile Content:")
                print(data)
                print("========================")

            except FileNotFoundError:
                print("File not found!")

        elif choice == "4":
            filename = input("\nEnter file name: ")
            data = input("Enter data to append: ")

            with open(filename, "a") as file:
                file.write(data)

            print("Data appended successfully!")

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


def explore_module():
    print("\n========================")
    print("Explore Module Attributes (dir())")

    module_name = input("Enter module name to explore: ")

    modules = {
        "math": math,
        "random": random,
        "datetime": datetime,
        "os": os,
        "string": string
    }

    if module_name in modules:
        module = modules[module_name]

        print("\nAvailable Items in module:")
        print(dir(module))
    else:
        print("Module not available in this program.")


while True:
    print("\n========================")
    print("Welcome to Multi-Utility Toolkit")
    print("========================")
    print("Choose an option:")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")
    print("========================")

    choice = input("Enter your choice: ")

    if choice == "1":
        datetime_operations()

    elif choice == "2":
        mathematical_operations()

    elif choice == "3":
        random_data_generation()

    elif choice == "4":
        generate_uuid()

    elif choice == "5":
        file_operations()

    elif choice == "6":
        explore_module()

    elif choice == "7":
        print("\n========================")
        print("Thank you for using the Multi-Utility Toolkit!")
        print("========================")
        break

    else:
        print("Invalid choice! Please try again.")