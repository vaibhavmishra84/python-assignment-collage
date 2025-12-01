#  Multithreading with Lock – Shared Counter (Race Condition Fixed - Short Version).

import threading

counter = 0
lock = threading.Lock()


def increment():
    """Increment counter 100K times with thread-safe lock."""
    global counter
    for _ in range(100000):
        with lock:
            counter += 1


def main():
    """Run 3 threads concurrently incrementing shared counter."""
    threads = [threading.Thread(target=increment) for _ in range(3)]

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    print(f"✓ Final Counter: {counter} (Expected: 300000)")


if __name__ == "__main__":
    main()
