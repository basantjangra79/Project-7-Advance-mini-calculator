# Mini Calculator

import time
import math
from colorama import init, Fore
init()

print("\nLoading Calculator", end="")

for i in range(5):
    print(".", end="", flush=True)
    time.sleep(0.5)

print("\n")

print(Fore.CYAN + "="* 56 + Fore.RESET)
print(Fore.CYAN + " " * 12 + " WELCOME TO ADVANCE CALCULATOR! " + " " * 12 + Fore.RESET)
print(Fore.CYAN + "="* 56 + Fore.RESET + "\n")

while True:
    try:

        operation = [
            "Addition",
            "Substraction",
            "Multiplication",
            "Division",
            "Remainder Finder",
            "Quotient Finder",
            "Power",
            "Square",
            "Cube",
            "Square Root",
            "Cube Root",
            "Trigonometry",
            "Factorial",
            "Exit",
        ]

        for num, operators in enumerate(operation, start=1):
            print(f"{num} - {operators}")

        operate = int(input("Choose a Number to Proceed: "))

        if operate in (1, 2, 3, 4, 5, 6, 7):

            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Second Number: "))

            if operate == 1:
                sum = num1 + num2
                print("Answer: ", sum)

            elif operate == 2:
                sub = num1 - num2
                print("Answer: ", sub)

            elif operate == 3:
                multi = num1 * num2
                print("Answer: ", multi)

            elif operate == 4:

                if num2 == 0:
                    print("\nDivision by Zero is Not Possible.")

                else:
                    div = num1 / num2
                    print("Answer: ", div)

            elif operate == 5:
                remainder = num1 % num2
                print("Remainder: ", remainder)

            elif operate == 6:
                quotient = num1 // num2
                print("Quotient: ", quotient)

            elif operate == 7:
                power = num1**num2
                print("Answer: ", power)

        elif operate in (8, 9, 10, 11, 13):

            num1 = float(input("Enter Number: "))

            if operate == 8:
                square = num1**2
                print("Square is: ", square)

            elif operate == 9:
                cube = num1**3
                print("Cube is: ", cube)

            elif operate == 10:
                if num1 < 0:
                    print("Square Root of Negative Number is Not Real.")
                else:
                    sqrt = math.sqrt(num1)
                    print("Square Root is: ", sqrt)

            elif operate == 11:
                cbrt = math.copysign(abs(num1) ** (1/3), num1) or num1 ** (1 / 3)
                print("Cube Root is: ", cbrt)

            elif operate == 13:
                if num1 < 0:
                    print("Factorial not defined for negative numbers.")
                else:
                    fact = math.factorial(int(num1))
                    print("Factorial: ", fact)

        elif operate == 12:

            t_ratio = ["Sine", "Cosine", "Tangent", "Cosecant", "Secant", "Co-Tangent"]

            for i, ratios in enumerate(t_ratio, start=1):
                print(f"{i} - {ratios}")

            ask_t_ratio = int(input("Select a T-Ratio Number: "))

            ask_angle = int(input("Enter Angle: "))
            radian_angle = math.radians(ask_angle)

            sin_val = math.sin(radian_angle)
            cos_val = math.cos(radian_angle)
            tan_val = math.tan(radian_angle) or sin_val / cos_val

            if ask_t_ratio == 1:
                print("Answer: ", sin_val)

            elif ask_t_ratio == 2:
                print("Answer: ", cos_val)

            elif ask_t_ratio == 3:
                print("Answer: ", tan_val)

            elif ask_t_ratio == 4:
                if abs(sin_val) < 1e-10:
                    print("Cosecant is Undefined.")
                else:
                    print("Answer:", 1 / sin_val)

            elif ask_t_ratio == 5:
                if abs(cos_val) < 1e-10:
                    print("Secant is Undefined.")
                else:
                    print("Answer:", 1 / cos_val)

            elif ask_t_ratio == 6:
                if abs(tan_val) < 1e-10:
                    print("Cotangent is Undefined.")
                else:
                    print("Answer:", 1 / tan_val)

            else:
                print("Invalid Choice.")

        elif operate == 14:
            print("\n\nSee You Next Time!, Good Bye")
            exit()

        else:
            print("\nOnly Enter Number from 1 to 5.")

        print("\n" + Fore.RED + "=" * 15 + " Coded by : Basant Jangra " + "=" * 15 + Fore.RESET + "\n")

    except KeyboardInterrupt:
        print("\n\nProgram Closed By User.")
        break

    except ValueError:
        print("\nOnly Number are Allowed.")
        continue
