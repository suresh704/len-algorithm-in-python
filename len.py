def custom_len(iterable):
    count = 0
    for _ in iterable:
        count += 1
    return count

# Test Cases
print(custom_len("Hello"))         # Output: 5
print(custom_len([1, 2, 3, 4]))    # Output: 4
print(custom_len((10, 20, 30)))    # Output: 3
print(custom_len({"a": 1, "b": 2}))  # Output: 2
