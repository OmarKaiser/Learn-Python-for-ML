# ==========================================
# Python Fundamentals
# Topic: Operators
# ==========================================


# ------------------------------------------
# 1. Arithmetic Operators
# ------------------------------------------

a = 10
b = 3

print("----- Arithmetic Operators -----")

print(f"{a} + {b} = {a + b}")    # Addition
print(f"{a} - {b} = {a - b}")    # Subtraction
print(f"{a} * {b} = {a * b}")    # Multiplication
print(f"{a} / {b} = {a / b}")    # Division
print(f"{a} // {b} = {a // b}")  # Floor Division
print(f"{a} % {b} = {a % b}")    # Modulus
print(f"{a} ** {b} = {a ** b}")  # Exponentiation


# ------------------------------------------
# 2. Comparison Operators
# ------------------------------------------

print("\n----- Comparison Operators -----")

print(f"{a} == {b}: {a == b}")  # Equal to
print(f"{a} != {b}: {a != b}")  # Not equal to
print(f"{a} > {b}: {a > b}")    # Greater than
print(f"{a} < {b}: {a < b}")    # Less than
print(f"{a} >= {b}: {a >= b}")  # Greater than or equal to
print(f"{a} <= {b}: {a <= b}")  # Less than or equal to


# ------------------------------------------
# 3. Logical Operators
# ------------------------------------------

age = 28
cgpa = 3.5
is_student = True

print("\n----- Logical Operators -----")

print(f"age > 18 and cgpa >= 3.0: {age > 18 and cgpa >= 3.0}")
print(f"age < 20 or cgpa >= 4.0: {age < 20 or cgpa >= 4.0}")
print(f"age > 30 or is_student: {age > 30 or is_student}")
print(f"not is_student: {not is_student}")


# ------------------------------------------
# 4. Assignment Operators
# ------------------------------------------

x = 10

print("\n----- Assignment Operators -----")

print(f"Initial value of x: {x}")

x += 5
print(f"After x += 5: {x}")

x -= 3
print(f"After x -= 3: {x}")

x *= 2
print(f"After x *= 2: {x}")

x /= 4
print(f"After x /= 4: {x}")


# ------------------------------------------
# 5. Membership Operators
# ------------------------------------------

skills = ["Python", "NumPy", "Pandas"]

print("\n----- Membership Operators -----")

print(f"'NumPy' in skills: {'NumPy' in skills}")
print(f"'Java' in skills: {'Java' in skills}")
print(f"'Python' not in skills: {'Python' not in skills}")
print(f"'Java' not in skills: {'Java' not in skills}")


# ------------------------------------------
# 6. Identity Operators
# ------------------------------------------

list_a = [10, 20]
list_b = list_a
list_c = [10, 20]

print("\n----- Identity Operators -----")

print(f"list_a is list_b: {list_a is list_b}")
print(f"list_a is list_c: {list_a is list_c}")
print(f"list_a == list_c: {list_a == list_c}")
print(f"list_b is not list_c: {list_b is not list_c}")