numbers = [10, 10, 5, 20, 15]

def second_largest(numbers):
    largest = numbers[0]
    second_largest = numbers[1]

    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num

        elif largest > num > second_largest:
            second_largest = num

    return second_largest

print(second_largest(numbers))