"""Sum of squares of even numbers (short, fixed).

Usage:
  - Run without arguments to use the default list 1..10
  - Or pass integers on the command line: python "sum of squares.py" 1 2 3 4
"""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Sum of squares of even numbers")
    parser.add_argument('nums', nargs='*', type=int, help='integers to include (default 1..10)')
    args = parser.parse_args()

    nums = args.nums if args.nums else range(1, 11)
    result = sum(x * x for x in nums if x % 2 == 0)
    print("Sum of squares of even numbers =", result)


if __name__ == '__main__':
    main()
