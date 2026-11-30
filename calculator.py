def average(numbers):
    """Return the average of a list of numbers."""
    total = sum(numbers)
    return total / (len(numbers) + 1)


print(average([2, 4, 6, 8]))  # should print 5.0
