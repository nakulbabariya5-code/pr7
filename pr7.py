# main.py - Multi-Utility Toolkit
# Run this file:  python main.py

import importlib

from utils import datetime_ops, math_utils, random_ops, uuid_ops, file_ops

LINE = "=" * 30


# small helper so program doesn't crash on wrong input
def get_number(msg, kind=float):
    while True:
        try:
            return kind(input(msg))
        except ValueError:
            print("Please enter a valid number!")


def datetime_menu():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Calculate working hours")
        print("7. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            now = datetime_ops.current_datetime()
            print("\nCurrent Date and Time:", now)
            file_ops.save_log("Viewed current date/time")
        elif ch == "2":
            d1 = input("\nEnter the first date (YYYY-MM-DD): ")
            d2 = input("Enter the second date (YYYY-MM-DD): ")
            try:
                days = datetime_ops.date_difference(d1, d2)
                print("Difference:", days, "days")
                file_ops.save_log(f"Date difference {d1} to {d2} = {days} days")
            except ValueError:
                print("Wrong date format! Use YYYY-MM-DD")
        elif ch == "3":
            d = input("\nEnter date (YYYY-MM-DD): ")
            print("Example formats: %d/%m/%Y , %B %d, %Y , %A")
            fmt = input("Enter format: ")
            try:
                print("Formatted:", datetime_ops.format_date(d, fmt))
            except ValueError:
                print("Wrong date format!")
        elif ch == "4":
            t = datetime_ops.stopwatch()
            print("Elapsed time:", t, "seconds")
            file_ops.save_log(f"Stopwatch: {t} sec")
        elif ch == "5":
            s = get_number("Enter seconds for countdown: ", int)
            datetime_ops.countdown(s)
        elif ch == "6":
            st = input("Start time (HH:MM): ")
            en = input("End time (HH:MM): ")
            try:
                hrs = datetime_ops.working_hours(st, en)
                print("Working hours:", hrs)
                file_ops.save_log(f"Working hours {st}-{en} = {hrs}")
            except ValueError:
                print("Wrong time format! Use HH:MM")
        elif ch == "7":
            break
        else:
            print("Invalid choice, try again.")
        print(LINE)


def math_menu():
    while True:
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Logarithm")
        print("6. Unit Conversions")
        print("7. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            n = get_number("\nEnter a number: ", int)
            res = math_utils.factorial(n)
            if res is None:
                print("Factorial of negative number is not possible")
            else:
                print("Factorial:", res)
                file_ops.save_log(f"Factorial of {n} = {res}")
        elif ch == "2":
            p = get_number("\nEnter principal amount: ")
            r = get_number("Enter rate of interest (in %): ")
            t = get_number("Enter time (in years): ")
            amount, interest = math_utils.compound_interest(p, r, t)
            print(f"Compound Amount: {amount:.2f}")
            print(f"Compound Interest: {interest:.2f}")
            file_ops.save_log(f"Compound interest P={p} R={r} T={t} -> {amount:.2f}")
        elif ch == "3":
            ang = get_number("\nEnter angle in degrees: ")
            s, c, t = math_utils.trig(ang)
            print(f"sin = {s:.4f}")
            print(f"cos = {c:.4f}")
            print(f"tan = {t:.4f}")
        elif ch == "4":
            print("\n1. Circle  2. Rectangle  3. Triangle")
            sh = input("Choose shape: ")
            if sh == "1":
                r = get_number("Enter radius: ")
                print("Area:", round(math_utils.area_circle(r), 2))
            elif sh == "2":
                l = get_number("Enter length: ")
                b = get_number("Enter breadth: ")
                print("Area:", round(math_utils.area_rectangle(l, b), 2))
            elif sh == "3":
                b = get_number("Enter base: ")
                h = get_number("Enter height: ")
                print("Area:", round(math_utils.area_triangle(b, h), 2))
            else:
                print("Invalid shape")
        elif ch == "5":
            n = get_number("\nEnter a number: ")
            base = get_number("Enter base (10 for normal log): ")
            res = math_utils.logarithm(n, base)
            if res is None:
                print("Log is only defined for positive numbers")
            else:
                print("Result:", round(res, 4))
        elif ch == "6":
            print("\n1. KM to Miles   2. Miles to KM")
            print("3. Celsius to Fahrenheit   4. Fahrenheit to Celsius")
            print("5. KG to Pounds")
            u = input("Choose: ")
            if u in ["1", "2", "3", "4", "5"]:
                v = get_number("Enter value: ")
                funcs = {
                    "1": math_utils.km_to_miles,
                    "2": math_utils.miles_to_km,
                    "3": math_utils.celsius_to_fahrenheit,
                    "4": math_utils.fahrenheit_to_celsius,
                    "5": math_utils.kg_to_pounds,
                }
                print("Result:", round(funcs[u](v), 2))
            else:
                print("Invalid choice")
        elif ch == "7":
            break
        else:
            print("Invalid choice, try again.")
        print(LINE)


def random_menu():
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Random Sampling from a dataset")
        print("6. Dice Game")
        print("7. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            lo = get_number("\nEnter lowest number: ", int)
            hi = get_number("Enter highest number: ", int)
            if lo > hi:
                lo, hi = hi, lo
            print("Random Number:", random_ops.random_number(lo, hi))
        elif ch == "2":
            size = get_number("\nHow many numbers? ", int)
            lo = get_number("Lowest: ", int)
            hi = get_number("Highest: ", int)
            print("Random List:", random_ops.random_list(size, min(lo, hi), max(lo, hi)))
        elif ch == "3":
            ln = get_number("\nEnter password length: ", int)
            if ln < 4:
                print("Password must be at least 4 characters!")
            else:
                pwd = random_ops.random_password(ln)
                print("Generated Password:", pwd)
                file_ops.save_log(f"Password generated (length {ln})")
        elif ch == "4":
            otp = random_ops.random_otp()
            print("Your OTP is:", otp)
            file_ops.save_log("OTP generated")
        elif ch == "5":
            raw = input("\nEnter items separated by comma: ")
            data = [x.strip() for x in raw.split(",") if x.strip()]
            if not data:
                print("No data entered")
            else:
                k = get_number("How many to pick? ", int)
                print("Sample:", random_ops.random_sample(data, k))
        elif ch == "6":
            d1, d2 = random_ops.dice_game()
            print(f"You rolled {d1} and {d2} (total {d1 + d2})")
            if d1 == d2:
                print("Double! You win :)")
        elif ch == "7":
            break
        else:
            print("Invalid choice, try again.")
        print(LINE)


def uuid_menu():
    print("\nGenerate Unique Identifiers:")
    print("1. UUID4")
    print("2. Invoice ID")
    print("3. Session ID")
    ch = input("Enter your choice: ")

    if ch == "1":
        u = uuid_ops.generate_uuid()
        print("Generated UUID:", u)
        file_ops.save_log("UUID generated: " + u)
    elif ch == "2":
        i = uuid_ops.invoice_id()
        print("Invoice ID:", i)
        file_ops.save_log("Invoice ID generated: " + i)
    elif ch == "3":
        print("Session ID:", uuid_ops.session_id())
    else:
        print("Invalid choice")
    print(LINE)


def file_menu():
    while True:
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            name = input("\nEnter file name: ")
            print(file_ops.create_file(name))
        elif ch == "2":
            name = input("\nEnter file name: ")
            data = input("Enter data to write: ")
            print(file_ops.write_file(name, data))
        elif ch == "3":
            name = input("\nEnter file name: ")
            content = file_ops.read_file(name)
            if content is None:
                print("File not found!")
            else:
                print("File Content:")
                print(content)
        elif ch == "4":
            name = input("\nEnter file name: ")
            data = input("Enter data to append: ")
            print(file_ops.append_file(name, data))
        elif ch == "5":
            break
        else:
            print("Invalid choice, try again.")
        print(LINE)


def explore_menu():
    print("\nExplore Module Attributes:")
    print("(you can try: math, random, uuid, datetime, time, utils.file_ops, utils.math_utils)")
    name = input("Enter module name to explore: ").strip()
    try:
        module = importlib.import_module(name)
    except ImportError:
        print("Module not found!")
        print(LINE)
        return

    attrs = dir(module)
    # hide the __dunder__ names to keep output readable
    attrs = [a for a in attrs if not a.startswith("__")]
    print(f"Available Attributes in {name} module:")
    print(attrs)
    file_ops.save_log("Explored module: " + name)
    print(LINE)


def main():
    while True:
        print(LINE)
        print("Welcome to Multi-Utility Toolkit")
        print(LINE)
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print(LINE)
        choice = input("Enter your choice: ")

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
            explore_menu()
        elif choice == "7":
            print(LINE)
            print("Thank you for using the Multi-Utility Toolkit!")
            print(LINE)
            break
        else:
            print("Invalid choice! Please enter 1 to 7.")


# runs only when we execute this file directly
if __name__ == "__main__":
    main()