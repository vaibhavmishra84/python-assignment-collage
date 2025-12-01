# Count odd numbers in CSV file (short version).

import csv


def count_odd_numbers(filename="numbers.csv"):
    """Count odd numbers in CSV file."""
    # Create sample CSV
    with open(filename, "w") as f:
        f.write("12\n25\n34\n47\n56\n89\n")

    # Count odd numbers
    count = sum(1 for line in open(filename) if int(line.strip()) % 2 == 1)
    print("Number of odd numbers:", count)


if __name__ == "__main__":
    count_odd_numbers()
