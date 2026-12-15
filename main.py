import datetime
import time
import math
import random
import uuid
import file_tools
import math_tools



def datetime_menu():
    while True:
        print("\n Datetime and Time Operations ")
        print("1. Display Current Date and Time")
        print("2. Calculate Difference Between Dates")
        print("3. Format Date")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current Date and Time:",
                  datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        elif choice == "2":
            try:
                date1 = datetime.datetime.strptime(
                    input("Enter first date (YYYY-MM-DD): "),
                    "%Y-%m-%d"
                )
                date2 = datetime.datetime.strptime(
                    input("Enter second date (YYYY-MM-DD): "),
                    "%Y-%m-%d"
                )
                print("Difference:", abs((date2 - date1).days), "days")
            except ValueError:
                print("Invalid date format!")

        elif choice == "3":
            try:
                date = datetime.datetime.strptime(
                    input("Enter date (YYYY-MM-DD): "),
                    "%Y-%m-%d"
                )
                print(date.strftime("%d-%m-%Y"))
            except ValueError:
                print("Invalid date!")

        elif choice == "4":
            input("Press Enter to start stopwatch...")
            start = time.time()
            input("Press Enter to stop stopwatch...")
            print("Elapsed time:", round(time.time() - start, 2), "seconds")

        elif choice == "5":
            try:
                seconds = int(input("Enter seconds: "))
                if seconds < 0:
                    print("Enter a positive number!")
                    continue

                while seconds > 0:
                    print(seconds)
                    time.sleep(1)
                    seconds -= 1

                print("Time is up!")

            except ValueError:
                print("Enter a valid number!")

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


def math_menu():
    while True:
        print("\n Mathematical Operations ")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                n = int(input("Enter a number: "))
                print("Factorial:", math_tools.factorial_value(n))
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            try:
                p = float(input("Enter principal amount: "))
                r = float(input("Enter rate of interest (%): "))
                t = float(input("Enter time (years): "))

                amount = math_tools.compound_interest(p, r, t)
                print("Compound Interest:", round(amount - p, 2))
                print("Total Amount:", round(amount, 2))
            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            try:
                angle = float(input("Enter angle in degrees: "))
                radian = math.radians(angle)

                print("Sin:", round(math.sin(radian), 4))
                print("Cos:", round(math.cos(radian), 4))
                print("Tan:", round(math.tan(radian), 4))
                print("Log:", math.log10(angle) if angle > 0 else "Not possible")
            except ValueError:
                print("Enter a valid angle!")

        elif choice == "4":
            print("\n1. Circle")
            print("2. Rectangle")
            print("3. Triangle")

            shape = input("Choose shape: ")

            try:
                if shape == "1":
                    r = float(input("Enter radius: "))
                    print("Area:", math_tools.circle_area(r))

                elif shape == "2":
                    l = float(input("Enter length: "))
                    w = float(input("Enter width: "))
                    print("Area:", math_tools.rectangle_area(l, w))

                elif shape == "3":
                    b = float(input("Enter base: "))
                    h = float(input("Enter height: "))
                    print("Area:", math_tools.triangle_area(b, h))

                else:
                    print("Invalid choice!")

            except ValueError as error:
                print("Error:", error)

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


def random_menu():
    while True:
        print("\nRandom Data Generation ")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Random Sampling")
        print("6. Game Simulation")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Random Number:", random.randint(1, 100))

        elif choice == "2":
            try:
                n = int(input("Enter list size: "))
                if n <= 0:
                    print("Enter a positive size!")
                    continue
                print("Random List:", random.sample(range(1, 1001), n))
            except ValueError:
                print("Invalid input or list size too large!")

        elif choice == "3":
            import string

            try:
                n = int(input("Enter password length: "))
                if n <= 0:
                    print("Enter a positive length!")
                    continue

                characters = string.ascii_letters + string.digits + "!@#$%"
                password = "".join(random.choice(characters) for i in range(n))
                print("Generated Password:", password)
            except ValueError:
                print("Invalid length!")

        elif choice == "4":
            otp = random.randint(100000, 999999)
            print("Generated OTP:", otp)

        elif choice == "5":
            data = [10, 20, 30, 40, 50, 60, 70]
            print("Dataset:", data)

            try:
                n = int(input("Enter sample size: "))
                if 0 < n <= len(data):
                    print("Random Sample:", random.sample(data, n))
                else:
                    print("Invalid sample size!")
            except ValueError:
                print("Enter a valid number!")

        elif choice == "6":
            number = random.randint(1, 6)
            print("Dice Result:", number)

        elif choice == "7":
            break

        else:
            print("Invalid choice!")


def uuid_menu():
    print("\n Generate Unique Identifiers")
    print("Generated UUID:", uuid.uuid4())


def file_menu():
    while True:
        print("\n File Operations")
        print("1. Create a New File")
        print("2. Write to a File")
        print("3. Read from a File")
        print("4. Append to a File")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter file name: ")
            print(file_tools.create_file(name))

        elif choice == "2":
            name = input("Enter file name: ")
            data = input("Enter data to write: ")
            print(file_tools.write_file(name, data))

        elif choice == "3":
            name = input("Enter file name: ")
            print("File Content:")
            print(file_tools.read_file(name))

        elif choice == "4":
            name = input("Enter file name: ")
            data = input("Enter data to append: ")
            print(file_tools.append_file(name, data))

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


def explore_modules():
    module_name = input("Enter module name (math, random, datetime, time, uuid): ")

    modules = {
        "math": math,
        "random": random,
        "datetime": datetime,
        "time": time,
        "uuid": uuid
    }

    if module_name in modules:
        print("\nAvailable Module Attributes:")
        print(dir(modules[module_name]))
    else:
        print("Module not available!")


def main():
    while True:
        print("   WELCOME TO MULTI-UTILITY TOOLKIT")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations ")
        print("6. Explore Module Attributes")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            datetime_menu()

        elif choice == "2":
            math_menu()

        elif choice == "3":
            random_menu()

        elif choice == "4":
            uuid_menu()

        elif choice == "5":
            file_menu()

        elif choice == "6":
            explore_modules()

        elif choice == "7":
            print("Thank you for using Multi-Utility Toolkit!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()