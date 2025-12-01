"""Module math_utils.py - Utility functions for mathematical operations."""


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b. Raises ValueError if b is 0."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    """Raise a to the power of b."""
    return a ** b


def square_root(a):
    """Return the square root of a. Raises ValueError if a is negative."""
    if a < 0:
        raise ValueError("Cannot take square root of negative number")
    return a ** 0.5


def factorial(n):
    """Return the factorial of n. Raises ValueError if n is negative."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def gcd(a, b):
    """Return the greatest common divisor of a and b using Euclidean algorithm."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Return the least common multiple of a and b."""
    return abs(a * b) // gcd(a, b)


def is_prime(n):
    """Check if n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def main():
    """Test and demonstrate all math utility functions."""
    print("=== Math Utils Module Demo ===\n")

    # Basic arithmetic
    print("Arithmetic Operations:")
    print(f"  add(10, 5) = {add(10, 5)}")
    print(f"  subtract(10, 5) = {subtract(10, 5)}")
    print(f"  multiply(10, 5) = {multiply(10, 5)}")
    print(f"  divide(10, 5) = {divide(10, 5)}")
    print(f"  power(2, 8) = {power(2, 8)}")

    # Advanced functions
    print("\nAdvanced Operations:")
    print(f"  square_root(16) = {square_root(16)}")
    print(f"  factorial(5) = {factorial(5)}")
    print(f"  gcd(48, 18) = {gcd(48, 18)}")
    print(f"  lcm(12, 18) = {lcm(12, 18)}")

    # Prime checking
    print("\nPrime Checking:")
    test_primes = [2, 7, 11, 15, 23, 25]
    for num in test_primes:
        print(f"  is_prime({num}) = {is_prime(num)}")


if __name__ == "__main__":
    main()
