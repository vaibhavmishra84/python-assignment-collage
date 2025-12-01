# Word frequency → save to file.

from collections import Counter
import os


def write_sample_input(filename="input.txt"):
    """Write sample text to input file."""
    with open(filename, "w") as f:
        f.write("hello python hello world python java hello")
    print(f"Sample input written to {filename}")


def calculate_word_frequency(input_file="input.txt", output_file="frequency.txt"):
    """Calculate word frequency and save to output file."""
    try:
        # Read input file
        with open(input_file, "r") as f:
            words = f.read().lower().split()

        if not words:
            print("No words found in input file.")
            return

        # Calculate frequency
        freq = Counter(words)

        # Write to output file
        with open(output_file, "w") as f:
            f.write("Word Frequency Analysis\n")
            f.write("=" * 30 + "\n")
            for word, count in sorted(freq.items(), key=lambda x: x[1], reverse=True):
                f.write(f"{word}: {count}\n")

        print(f"Frequency analysis saved to {output_file}\n")

        # Display results
        print("Word Frequency Results:")
        print("=" * 30)
        with open(output_file) as f:
            print(f.read())

    except FileNotFoundError as e:
        print(f"Error: {e}")


def main():
    """Main function to orchestrate the word frequency analysis."""
    write_sample_input()
    calculate_word_frequency()


if __name__ == "__main__":
    main()
