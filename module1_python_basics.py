"""
Module 1 - Introduction to AI & Python
Beginner Python practice: variables, loops, functions, lists
"""

# ---------- 1. VARIABLES ----------
name = "Alex"
age = 21
height_m = 1.75
is_student = True

print("---- Variables ----")
print(f"Name: {name}, Age: {age}, Height: {height_m}m, Student: {is_student}")


# ---------- 2. LISTS ----------
fruits = ["apple", "banana", "mango", "grape"]
numbers = [4, 8, 15, 16, 23, 42]

print("\n---- Lists ----")
print("Fruits:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
fruits.append("orange")
print("After adding orange:", fruits)


# ---------- 3. LOOPS ----------
print("\n---- Loops ----")
print("For loop over fruits:")
for fruit in fruits:
    print(f"  - {fruit}")

print("While loop counting to 5:")
count = 1
while count <= 5:
    print(f"  count = {count}")
    count += 1


# ---------- 4. FUNCTIONS ----------
def greet(person_name):
    """Return a greeting string."""
    return f"Hello, {person_name}! Welcome to AI & Python."


def average(nums):
    """Return the average of a list of numbers."""
    return sum(nums) / len(nums)


def is_even(n):
    """Return True if n is even."""
    return n % 2 == 0


print("\n---- Functions ----")
print(greet(name))
print("Average of numbers list:", average(numbers))

print("Even numbers in the list:")
for n in numbers:
    if is_even(n):
        print(f"  {n} is even")
    else:
        print(f"  {n} is odd")


# ---------- 5. MINI PROGRAM: Simple grade classifier ----------
def classify_grade(score):
    """Classify a score into a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"


print("\n---- Mini Program: Grade Classifier ----")
scores = [95, 82, 67, 40, 100]
for s in scores:
    print(f"Score {s} -> Grade {classify_grade(s)}")
