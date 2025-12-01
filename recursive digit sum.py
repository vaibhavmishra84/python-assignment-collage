# Recursive Digit Sum.

def digit_sum(n):
	n = abs(n)
	if n == 0:
		return 0
	return (n % 10) + digit_sum(n // 10)


def main():
	try:
		raw = input("Enter number: ")
		num = int(raw)
	except ValueError:
		print("Invalid input. Please enter an integer.")
		return

	print("Digit sum =", digit_sum(num))


if __name__ == "__main__":
	main()