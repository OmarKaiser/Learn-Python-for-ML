# ==========================================
# Python Fundamentals
# Topic: Conditional Statements
# ==========================================


# ------------------------------------------
# 1. if Statement
# ------------------------------------------

age = 20

print("----- if Statement -----")

if age >= 18:
    print("You are an adult.")


# ------------------------------------------
# 2. if-else Statement
# ------------------------------------------

marks = 75

print("\n----- if-else Statement -----")

if marks >= 80:
    print("Excellent")
else:
    print("Keep practicing")


# ------------------------------------------
# 3. if-elif-else Statement
# ------------------------------------------

cgpa = 3.75

print("\n----- if-elif-else Statement -----")

if cgpa >= 3.80:
    print("Excellent")
elif cgpa >= 3.50:
    print("Very Good")
elif cgpa >= 3.00:
    print("Good")
else:
    print("Needs Improvement")


# ------------------------------------------
# 4. Nested if Statement
# ------------------------------------------

age = 20
has_id = True

print("\n----- Nested if Statement -----")

if age >= 18:
    if has_id:
        print("Entry allowed.")
    else:
        print("ID required.")
else:
    print("You must be at least 18 years old.")


# ------------------------------------------
# 5. Combining Conditions with and
# ------------------------------------------

age = 20
has_id = False

print("\n----- Using and -----")

if age >= 18 and has_id:
    print("Entry allowed.")
else:
    print("Entry denied.")


# ------------------------------------------
# 6. Combining Conditions with or
# ------------------------------------------

has_ticket = False
is_vip = True

print("\n----- Using or -----")

if has_ticket or is_vip:
    print("Entry allowed.")
else:
    print("Entry denied.")


# ------------------------------------------
# 7. Using not
# ------------------------------------------

is_logged_in = False

print("\n----- Using not -----")

if not is_logged_in:
    print("Please log in.")
else:
    print("Welcome!")