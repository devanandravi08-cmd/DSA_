numbers = [4, 7, 2, 7, 5]

unique_numbers = list(set(numbers))

unique_numbers.sort(reverse=True)

if len(unique_numbers) >= 2:
    print("Second largest number:", unique_numbers[1])
else:
    print("None")