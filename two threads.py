# Two threads – Even & Odd numbers (Synchronized - Short Version).

import threading
import time


def print_even(n):
    """Print even numbers."""
    for i in range(0, n + 1, 2):
        print(f"Even: {i}")
        time.sleep(0.2)


def print_odd(n):
    """Print odd numbers."""
    for i in range(1, n + 1, 2):
        print(f"Odd : {i}")
        time.sleep(0.2)


def main():
    """Run two threads concurrently."""
    t1 = threading.Thread(target=print_even, args=(10,))
    t2 = threading.Thread(target=print_odd, args=(10,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("✓ Done")


if __name__ == "__main__":
    main()
