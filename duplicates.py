# Remove duplicates, sort ascending/descending, 2nd largest & smallest

def process_numbers(nums):
	unique = list(dict.fromkeys(nums))
	unique.sort()

	print("After removing duplicates:", unique)
	print("Ascending :", unique)
	print("Descending:", unique[::-1])

	if len(unique) >= 2:
		print("Second largest :", unique[-2])
		print("Second smallest:", unique[1])
	else:
		print("Not enough unique elements to determine second largest/smallest.")


def main():
	raw = input("Enter integers: ")
	if not raw.strip():
		print("No input provided.")
		return

	try:
		nums = list(map(int, raw.split()))
	except ValueError:
		print("Invalid input. Please enter space-separated integers.")
		return

	process_numbers(nums)


if __name__ == "__main__":
	main()