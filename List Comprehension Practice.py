# 1. Basic Transformation: Square every number in a range
squares = [x**2 for x in range(10)]
print(f"Squares: {squares}")

# 2. Basic Transformation: Cube every number in a range
cubes = [x**3 for x in range(10)]
print(f"Cubes: {cubes}")

# 3. Filtering: Get only even numbers
evens = [x for x in range(20) if x % 2 == 0]
print(f"Evens: {evens}")

# 4. Filtering: Get only odd numbers
odds = [x for x in range(20) if x % 2 != 0]
print(f"Odds: {odds}")

# 5. String Processing: Convert a list of strings to uppercase
fruits = ["apple", "banana", "cherry", "blueberry", "plum", "strawberry", "peach"]
upper_fruits = [fruit.upper() for fruit in fruits]
print(f"Uppercase Fruits: {upper_fruits}")

# 6. String Processing: Convert a list of strings to lowercase
fruits = ["MANGO", "GRAPES", "NAARTJIE", "kIWI", "PINEAPPLE", "WATERMELON", "PEAR"]
lower_fruits = [fruit.lower() for fruit in fruits]
print(f"Lowercase Fruits: {lower_fruits}")

# 7. Conditional Expression: Label numbers as even or odd
labels = ["even" if x % 2 == 0 else "odd" for x in range(10)]
print(f"Labels: {labels}")