"""Sum of squares of even numbers (short version)."""

nums = range(1, 11)
result = sum(x * x for x in nums if x % 2 == 0)
print("Sum of squares of even numbers =", result)