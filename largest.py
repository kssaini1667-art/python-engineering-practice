def find_largest(numbers):
    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

    return largest


numbers = [12, 45, 23, 67, 10]

print("Largest element:", find_largest(numbers))

print(find_largest([]))