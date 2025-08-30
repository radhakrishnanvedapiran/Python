def add_numbers(a, b):
    """Adds two numbers and returns the sum."""
    return a + b

# Test cases using assert
assert add_numbers(2, 3) == 5, "Test Case 1 Failed: 2 + 3 should be 5"
assert add_numbers(-1, 1) == 0, "Test Case 2 Failed: -1 + 1 should be 0"
assert add_numbers(0, 0) == 0, "Test Case 3 Failed: 0 + 0 should be 0"

print("All simple assertions passed!")