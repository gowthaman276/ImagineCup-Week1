# Microsoft Imagine Cup - Day 4
# Conditional and Loop Exercises

# Exercise 1: Positive, Negative or Zero

print("\nExercise 1: Positive, Negative or Zero")

n = int(input("Enter a number: "))

if n > 0:
    print("Positive number")
elif n < 0:
    print("Negative number")
else:
    print("Zero")


# Exercise 2: Even or Odd

print("\nExercise 2: Even or Odd")

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Exercise 3: Largest of Three Numbers

print("\nExercise 3: Largest of Three Numbers")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 4: Multiplication Table

print("\nExercise 4: Multiplication Table")

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# Exercise 5: Factorial

print("\nExercise 5: Factorial")

n = int(input("Enter a non-negative number: "))

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial:", fact)