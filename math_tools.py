import math


def factorial_value(number):
    if number < 0:
        raise ValueError("Negative number not allowed!")

    return math.factorial(number)


def compound_interest(principal, rate, time):
    if principal < 0 or time < 0:
        raise ValueError("Invalid values!")

    amount = principal * (1 + rate / 100) ** time
    return amount


def circle_area(radius):
    if radius < 0:
        raise ValueError("Invalid radius!")

    return math.pi * radius * radius


def rectangle_area(length, width):
    if length < 0 or width < 0:
        raise ValueError("Invalid values!")

    return length * width


def triangle_area(base, height):
    if base < 0 or height < 0:
        raise ValueError("Invalid values!")

    return 0.5 * base * height