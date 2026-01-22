def largest_number(numbers):
#    return max(numbers)
    maximum=numbers[0]
    for number in numbers:
        if number>maximum:
            maximum=number
    return maximum
