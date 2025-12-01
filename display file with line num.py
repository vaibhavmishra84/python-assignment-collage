# Display file with line numbers (short version).

def display_file_with_line_numbers(filename=None):
    """Display file content with line numbers."""
    filename = filename or input("Enter filename: ")
    try:
        with open(filename) as f:
            for i, line in enumerate(f, 1):
                print(f"{i}: {line.rstrip()}")
    except FileNotFoundError:
        print("File not found")


if __name__ == "__main__":
    display_file_with_line_numbers("sample.txt")
