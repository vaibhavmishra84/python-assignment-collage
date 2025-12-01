# Recursive Factorial.

def factorial(n):
	if n == 0 or n == 1:
		return 1
	return n * factorial(n - 1)


def main():
	try:
		raw = input("Enter number: ")
		n = int(raw)
	except ValueError:
		print("Invalid input. Please enter a non-negative integer.")
		return

	if n < 0:
		print("Factorial is not defined for negative numbers.")
		return

	print(f"Factorial of {n} = {factorial(n)}")


if __name__ == "__main__":
	main()