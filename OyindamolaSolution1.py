print("====================================")
print("     MATHEMATICAL CALCULATOR (MC)")
print("====================================")

while True:

    print("\nChoose an operation")
    print("+ - Addition")
    print("-  - Subtraction")
    print("* - Multiplication")
    print("/ - Division")
    print("// - Integer Division")
    print("^  - Power")
    print("% - Modulus")
    print("C - Clear")
    print("OFF - Exit Calculator")

    choice_operation = input("\nEnter your choice: ").upper()

    if choice_operation == "OFF":
        print("Calculator Closed.")
        break

    elif choice_operation == "C":
        print("\nScreen Cleared!")
        continue

    elif choice_operation in ["+", "-", "*", "/", "//", "^", "%"]:

        value1 = float(input("Enter value 1: "))
        value2 = float(input("Enter value 2: "))

        if choice_operation == "+":
            answer = value1 + value2

        elif choice_operation == "-":
            answer = value1 - value2

        elif choice_operation == "*":
            answer = value1 * value2

        elif choice_operation == "/":
            if value2 != 0:
                answer = value1 / value2
            else:
                print("Error! Cannot divide by zero.")
                continue

        elif choice_operation == "//":
            if value2 != 0:
                answer = value1 // value2
            else:
                print("Error! Cannot divide by zero.")
                continue

        elif choice_operation == "^":
            answer = value1 ** value2

        elif choice_operation == "%":
            if value2 != 0:
                answer = value1 % valu2
            else:
                print("Error! Cannot divide by zero.")
                continue

        print("Answer =", answer)

    else:
        print("Invalid choice! Try again.")