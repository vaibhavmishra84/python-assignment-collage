# Replace word in file (short version).

def replace_word_in_file(filename="sample.txt", old=None, new=None):
    """Replace word in file."""
    # Create sample file if needed
    with open(filename, "w") as f:
        f.write("I like C++. C++ is fast. C++ rules.")

    # Get user input if not provided
    old = old or input("Word to replace: ")
    new = new or input("New word: ")

    # Replace and write
    with open(filename, "r+") as f:
        content = f.read().replace(old, new)
        f.seek(0)
        f.write(content)

    # Display result
    print("Updated content:")
    with open(filename) as f:
        print(f.read())


if __name__ == "__main__":
    replace_word_in_file("sample.txt", "C++", "Python")
