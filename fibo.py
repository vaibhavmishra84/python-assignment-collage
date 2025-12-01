# First n Fibonacci numbers using for and while loop.

def fibonacci_for(n):
	a, b = 0, 1
	for _ in range(n):
		print(a, end=" ")
		a, b = b, a + b

def fibonacci_while(n):
	a, b, i = 0, 1, 0
	while i < n:
		print(a, end=" ")
		a, b = b, a + b
		i += 1

def main():
	try:
		n = int(input("Enter number of terms: "))
		if n < 0:
			print("Please enter a non-negative integer.")
			return
	except ValueError:
		print("Invalid input. Please enter an integer.")
		return

	print("Fibonacci using for loop:")
	fibonacci_for(n)

	print("\nFibonacci using while loop:")
	fibonacci_while(n)
	print()

if __name__ == "__main__":
	main()
