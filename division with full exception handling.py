#  Division with full exception handling (short version).


def safe_divide():
    """Perform division with full exception handling."""
    while True:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = a / b
            print(f"Result: {result}\n")
            break
        except ZeroDivisionError:
            print("Error: Cannot divide by zero! Please try again.\n")
        except ValueError:
            print("Error: Invalid input! Please enter numbers only.\n")
        except Exception as e:
            print(f"Unexpected error: {e}\n")


if __name__ == "__main__":
    safe_divide()
 