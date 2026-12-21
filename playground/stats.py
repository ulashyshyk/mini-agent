def average(numbers):
    """Return the average of a list of numbers."""
    if not numbers:
        return 0
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

def maximum(numbers):
    """Return the largest number in the list."""
    if not numbers:
        return None
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n
    return best

if __name__ == "__main__":
    data = [4, 8, 15, 16, 23, 42]
    print("average:", average(data))  # should be 18.0
    print("maximum:", maximum(data))  # should be 42
